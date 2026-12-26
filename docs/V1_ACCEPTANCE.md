# V1.0 acceptance record

The default software runs offline with Python 3.11+ and a browser. The actual independent-directory installation, HTTP workflow and restart persistence were exercised locally. The CI test and release jobs passed. Chromium UI acceptance tested all business flows plus one actual JSON import, saved history, and downloaded reports. All screenshot artifact bytes were verified by SHA-256.

- Tested source commit: 382e7624f7dd7b08e6377457ffb9d62928a66da7
- CI: https://github.com/jambestwick/buildvision-intelligence/actions/runs/51871582792
- Screenshot artifact: 17882146446
- SHA-256: sha256:05efd21c19a386dc1c69158381d3d48274cc51f41bfe2bfc84553d50139ccab5
- Local tests: two unittest cases (domain mode coverage and install/run/persistence scenario).
- Registration application field draft: prepared, applicant-specific fields blank.

A code freeze is an immutable source commitment; the release branch will point to this source plus documentary updates. Default mode does not require external datasets. The sample scenarios are simulated. The user interface and database are real; no claim of industry calibration is made.
