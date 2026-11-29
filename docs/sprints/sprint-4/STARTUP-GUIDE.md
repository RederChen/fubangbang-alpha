# CampusLink Alpha Delivery

This directory contains both the Vue frontend and FastAPI backend. Use the current source and build rather than the historical prototype files.

## Git repository checkout

For this repository, follow [the source startup instructions](../../../source/README.md). After cloning and installing dependencies in `source/CampusLink/`, run `npm run build:release` before `npm run start:delivery`. Rebuild after a Git update or source change. The historical compiled release in Git is retained as an earlier artifact.

The remaining instructions describe the separately verified standalone application ZIP, which already includes its matching compiled site and source export manifest.

## Requirements and installation

Verified Windows tools: Node.js 24.19.0, npm 11.17.0, Python 3.13.12 and Microsoft Edge for browser tests. Install Node.js and Python, extract the delivery ZIP into its own directory, then open PowerShell there:

```powershell
npm ci --no-audit --no-fund
npm run setup:backend
```

The setup creates a new backend virtual environment and installs `requirements.lock.txt`. Dependencies, private settings and databases are not distributed. If the Python executable has another name, set `$env:PYTHON` to its path before setup.

## Development startup

```powershell
npm start
```

Frontend: `http://127.0.0.1:5173/`. API health: `http://127.0.0.1:8000/api/health`. Both ports must be free. The local entry creates private settings only if absent. Register a new account when testing a fresh delivery. Use Ctrl+C to stop the services.

## Run the compiled local delivery

The delivery ZIP includes the selected compiled site and its manifest. No Vite development server is required for this entry:

```powershell
npm run start:delivery
```

Open `http://127.0.0.1:8080/`. The API, compiled pages and uploaded covers share this origin. This entry uses local SQLite and binds to the loopback interface. It is suitable for local verification and classroom demonstration. The separate `start:release` entry retains its production PostgreSQL requirements.

Data is stored in `backend/data/campuslink.db` and uploads in `backend/data/uploads/`. Stop and restart with the same directory to retain your data. Do not delete that directory to refresh the program. Keep private `.env` settings local.

For a different local port:

```powershell
$env:CAMPUSLINK_RELEASE_PORT='8081'
npm run start:delivery
```

## Rebuild and package

From the application directory inside the repository, or from an unchanged verified source export:

```powershell
npm run typecheck
npm run build:release
npm run package:release
```

The release directory and ZIP are written under `.releases/`. The ZIP contains current source, one current compiled site, `SOURCE-MANIFEST.json`, the build manifest and startup instructions. A sibling `.zip.sha256` file records the ZIP checksum.

The build records the parent repository commit and SHA-256 of the actual selected source. An uncommitted working-tree snapshot is identified explicitly; it is not represented as committed code. Packaging rejects source or compiled assets that differ from the build manifest. A source export works without Git, but editing its source invalidates its manifest; develop and export a new selected version from the repository.

## Verification

```powershell
npm run test:titles
npm run test:e2e
Push-Location backend
.\.venv\Scripts\python.exe -m pytest -ra
Pop-Location
.\backend\.venv\Scripts\python.exe -m pytest scripts/test_delivery_source.py deploy/test_start.py -ra
```

Windows Edge is the browser default. Browser tests use isolated test data. SQLite regression results do not certify PostgreSQL concurrency or public hosting.
