"""Verify every public browser download using the byte counts and SHA-256 digests in downloads.csv."""
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, ProxyHandler, Request


class PublicRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        url = urlsplit(newurl)
        if url.scheme != "https" or not (url.hostname == "github.com" or (url.hostname or "").endswith(".githubusercontent.com")):
            raise ValueError("Unexpected release download redirect host")
        return super().redirect_request(request, fp, code, msg, headers, newurl)


def verify(row):
    expected_bytes = int(row["bytes"])
    expected_sha = row["sha256"]
    base = "https://github.com/pz1004/n-imagenet-capture-selection-data/releases/download"
    tag = quote(row["tag"], safe="")
    filename = quote(row["filename"], safe="")
    if row["url"] != f"{base}/{tag}/{filename}" or expected_bytes <= 0 or not re.fullmatch("[0-9a-f]{64}", expected_sha):
        raise ValueError("Invalid manifest entry")
    for attempt in range(4):
        try:
            digest = hashlib.sha256()
            count = 0
            # No cookies, proxy credentials, Authorization headers or GitHub API tokens.
            client = build_opener(ProxyHandler({}), PublicRedirects())
            request = Request(row["url"], headers={"User-Agent": "n-imagenet-public-download-check", "Accept-Encoding": "identity"})
            with client.open(request, timeout=180) as response:
                if response.status != 200:
                    raise ValueError(f"Unexpected HTTP {response.status}")
                while chunk := response.read(2 * 1024 * 1024):
                    digest.update(chunk)
                    count += len(chunk)
            actual_sha = digest.hexdigest()
            if count != expected_bytes or actual_sha != expected_sha:
                raise ValueError(f"Mismatch: {count} bytes, SHA-256 {actual_sha}")
            return count, actual_sha
        except (OSError, URLError, ValueError) as err:
            if attempt == 3 or (isinstance(err, HTTPError) and err.code in {401, 403, 404}):
                raise
            time.sleep(2 ** (attempt + 1))


with open("downloads.csv", newline="", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
if not rows or len({(r["tag"], r["filename"]) for r in rows}) != len(rows):
    raise ValueError("Empty inventory or duplicate asset identities")

# Starting with the largest assets avoids leaving one long download until the end.
rows.sort(key=lambda r: -int(r["bytes"]))
checked = []
failed = []
with open("verified-downloads.csv", "w", newline="", encoding="utf-8") as output:
    writer = csv.DictWriter(output, fieldnames=["tag", "filename", "bytes", "sha256", "url"])
    writer.writeheader()
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {pool.submit(verify, row): row for row in rows}
        for job in as_completed(jobs):
            entry = jobs[job]
            key = entry["tag"] + "/" + entry["filename"]
            try:
                count, actual_sha = job.result()
            except Exception as exc:
                failed.append(key)
                print(f"FAILED {key}: {exc}", flush=True)
                continue
            writer.writerow(dict(entry, bytes=count, sha256=actual_sha))
            output.flush()
            checked.append((key, count, actual_sha))
            print(f"VERIFIED {key}  {count} bytes  SHA-256 {actual_sha}", flush=True)

total = sum(count for _, count, _ in checked)
summary = f"Verified {len(checked)} of {len(rows)} public downloads ({total:,} bytes)."
print(summary)
if "GITHUB_STEP_SUMMARY" in os.environ:
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as summary_file:
        print(summary, file=summary_file)
        if failed:
            print("Failed assets: " + ", ".join(failed), file=summary_file)
if failed:
    raise SystemExit(1)

