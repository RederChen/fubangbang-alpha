# Sprint 4 Delivery Implementation

## Changes Accepted

| File | Final behavior |
| --- | --- |
| scripts/delivery_source.py | Select source from the parent repository or a verified export; hash actual files and validate matching compiled assets. |
| scripts/build_release.js | Record the parent commit, actual source snapshot and compiled-file hashes; reject a source change during build. |
| scripts/package_delivery.py | Package one matching source/build set and verify all ZIP files; support the current single repository and Git-free export. |
| scripts/start_delivery.js | Serve a verified compiled site and API on one local SQLite origin. |
| package.json | Add npm run start:delivery. |
| scripts/test_delivery_source.py | Twelve checks for changed exports, invalid paths, private-setting selection and stale/mismatched builds. |
| DELIVERY.md | Reproducible installation, startup, persistence and packaging instructions. |
| README.md | Point to the current delivery guide and correct the packaging description. |

These are four modified and four added delivery-related files. Frontend views, backend application source, dependency versions and lock files are unchanged from the final regression. The Sprint 3 cover extraction remains included.

## Version and Artifact Identity

The selected application contains 207 source files and 61 compiled files. Its source snapshot is `aaeae59792448dc8168b30f1ce511f3e50e068de226780926ef5e2b92295ee5c`. Both frontend/backend version fields identify the actual parent repository commit `38912740e22f20d3b4e718bff6ef814c08050da2`; the manifest explicitly records uncommitted source. No new commit is invented to prepare a local delivery.

Repository and independent-directory rebuilds produced identical compiled-file hashes. Packaging rejects source changes or compiled assets that differ from the build manifest. SOURCE-MANIFEST.json supports verification after extracting without Git. Dependencies, private settings, databases, caches and older releases are excluded from the application delivery.

The original production PostgreSQL entry is preserved. The new compiled SQLite entry is for local demonstration, with the frontend and API at http://127.0.0.1:8080/. See [the startup guide](STARTUP-GUIDE.md).
