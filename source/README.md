# Fubangbang Application Source

`CampusLink/` contains the Vue 3/TypeScript frontend, FastAPI backend, startup scripts and tests. Both application parts are maintained in this repository. The initial 263-file handoff was imported at commit `504e8021d1ab32fd5ea210bd75cd40a5ca7d1460`; the current version includes Sprint 2 title validation, Sprint 3 cover extraction and Sprint 4 delivery integrity/startup scripts.

## Reproduce the Development Environment

Verified Windows tools: Node.js 24.19.0, npm 11.17.0 and Python 3.13.12. From the repository root:

```powershell
cd source/CampusLink
npm ci --no-audit --no-fund
npm run setup:backend
npm start
```

The frontend uses `http://127.0.0.1:5173/`; backend health is `http://127.0.0.1:8000/api/health`. The local development entry point uses SQLite. Register a local account as needed.

## Build and Run the Current Compiled Application

From `source/CampusLink/`, after dependency installation:

```powershell
npm run typecheck
npm run build:release
npm run start:delivery
```

Open `http://127.0.0.1:8080/`. Pages, API and uploaded covers share this local origin. Stop with Ctrl+C. Retain `backend/data/` when restarting to preserve accounts, products and uploaded images.

Rebuild after a Git update or source change. The checked-in historical `.releases/` outputs belong to the original import; they are not the final Alpha build. `npm run package:release` packages the current matching source/build into a verified standalone ZIP. Its `SOURCE-MANIFEST.json` supports use without Git. A downloaded GitHub source ZIP has no Git metadata or verified export manifest; clone the repository to build, or use a verified application export.

## Checks and Evidence

From `source/CampusLink/`, run `npm run typecheck`, `npm run test:titles` and `npm run test:e2e`. From `source/CampusLink/backend/`, run `.\.venv\Scripts\python.exe -m pytest -ra`. From the application directory, run `.\backend\.venv\Scripts\python.exe -m pytest scripts/test_delivery_source.py deploy/test_start.py -ra` for the focused delivery checks. Browser scripts use Windows Edge by default; `EDGE_PATH` can select an installed compatible browser.

[Sprint 4 records](../docs/sprints/sprint-4/README.md) contain detailed results, logs and running images. [Delivery instructions](CampusLink/DELIVERY.md) cover the verified application ZIP and packaging. Dependencies, private settings, runtime databases and test caches remain local.
