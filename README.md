# N-ImageNet capture selection data

This repository hosts 65 downloadable files for the [N-ImageNet capture selection study](https://github.com/pz1004/n-imagenet-capture-selection). The study repository contains the analysis code and reproduction instructions. The downloads include paired predictions, calibration and test results, bootstrap draws, and replay bundles.

The [download index](downloads.csv) lists the release, filename, byte count, SHA-256 checksum, and direct URL for every file. When saving multiple files, use a directory for each release because some filenames recur. To verify a complete local copy, run `sha256sum -c SHA256SUMS` from the directory containing the release folders and the [checksum manifest](SHA256SUMS).

An [anonymous download check](https://github.com/pz1004/n-imagenet-capture-selection-data/actions/runs/48082622365) verified the SHA-256 checksums of all 65 files (23,067,937,964 bytes) against the original release records.

Some archived files cite download links under the study repository. Use the same release label and filename in this repository. The [download index](downloads.csv) gives the full URLs.

| Release | Analysis | Files |
| --- | --- | ---: |
| [v1.17.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.17.0) | Switching thresholds and equal acquisition deadlines | 2 |
| [v1.16.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.16.0) | Block placement and acquisition deadlines in event-camera recognition | 5 |
| [v1.15.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.15.0) | Continued acquisition, paired errors and saccade timing | 3 |
| [v1.14.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.14.0) | Saccade phase, event activity and class-sampling precision | 3 |
| [v1.13.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.13.0) | Paired replay of second observations and continued acquisition | 3 |
| [v1.12.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.12.0) | Same-axis recordings, event-count controls and calibration budgets | 14 |
| [v1.11.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.11.0) | Equal-event and equal-time replay of a second N-ImageNet scan | 7 |
| [v1.10.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.10.0) | Alternate starts, request budgets, fusion and averaging counts | 4 |
| [v1.9.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.9.0) | Keeping the first observation in event-camera trajectory comparisons | 4 |
| [v1.8.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.8.0) | Reference adaptation and calibrated follow-up forecasts | 6 |
| [v1.7.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.7.0) | Replicating the follow-up path comparison across classifiers | 2 |
| [v1.6.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.6.0) | Continuing a vertical scan or changing trajectory | 3 |
| [v1.5.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.5.0) | ConvNeXt-Base replication of confidence-directed square scans | 2 |
| [v1.4.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.4.0) | Directed versus random requests in chronological replay | 2 |
| [v1.3.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.3.0) | Paired acquisition, DiST and score fusion | 2 |
| [v1.2.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.2.0) | N-ImageNet capture selection: scan order, motion settings and continuation | 1 |
| [v1.1.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.1.0) | N-ImageNet capture selection: adaptation and second-scan paths | 1 |
| [v1.0.0](https://github.com/pz1004/n-imagenet-capture-selection-data/releases/tag/v1.0.0) | N-ImageNet capture selection and second-scan allocation | 1 |
