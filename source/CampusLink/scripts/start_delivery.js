import { readFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { createServer } from 'node:net';
import path from 'node:path';
import { root, backend, python, run, waitFor, stop, ensureLocalSettings } from './local_runtime.js';

const releaseRoot = path.resolve(process.env.CAMPUSLINK_RELEASE_ROOT || path.join(root, '.releases'));
const latest = JSON.parse(await readFile(path.join(releaseRoot, 'latest.json'), 'utf8'));
const folder = path.resolve(releaseRoot, latest.directory);
if (path.dirname(folder) !== releaseRoot) throw new Error('Invalid release directory.');
execFileSync(python, [path.join(root, 'scripts/delivery_source.py'), '--verify-release', folder], {
  cwd: root, stdio: ['ignore', 'ignore', 'pipe'], windowsHide: true,
});
const port = Number(process.env.CAMPUSLINK_RELEASE_PORT || 8080);
if (!Number.isInteger(port) || port < 1 || port > 65535) throw new Error('Invalid delivery port.');
await new Promise((resolve, reject) => {
  const check = createServer(); check.once('error', reject);
  check.listen(port, '127.0.0.1', () => check.close(resolve));
});
const database = process.env.CAMPUSLINK_DATABASE_URL || `sqlite:///${path.join(backend, 'data/campuslink.db').replaceAll('\\', '/')}`;
if (!database.startsWith('sqlite:')) throw new Error('Local delivery uses SQLite; use start:release for PostgreSQL.');
await ensureLocalSettings();
const env = {
  ...process.env, CAMPUSLINK_APP_ENV: 'development', CAMPUSLINK_DEBUG: 'false',
  CAMPUSLINK_DATABASE_URL: database, CAMPUSLINK_SEED_DEMO_DATA: 'false', CAMPUSLINK_AUTO_CREATE_TABLES: 'true',
  CAMPUSLINK_UPLOAD_STORAGE: 'local', CAMPUSLINK_UPLOAD_DIR: process.env.CAMPUSLINK_UPLOAD_DIR || path.join(backend, 'data/uploads'),
  CAMPUSLINK_FRONTEND_DIST: path.join(folder, 'site'),
};
const api = run(python, ['-m', 'uvicorn', 'src.main:app', '--host', '127.0.0.1', '--port', String(port)], { cwd: backend, env });
let stopping = false;
async function shutdown(code) { if (stopping) return; stopping = true; await stop(api); process.exit(code); }
process.once('SIGINT', () => void shutdown(0)); process.once('SIGTERM', () => void shutdown(0));
try {
  await waitFor(`http://127.0.0.1:${port}/api/health`, api);
  console.log(`Local compiled delivery + SQLite: http://127.0.0.1:${port}/ (Ctrl+C stops the service)`);
  api.once('exit', code => { if (!stopping) void shutdown(code || 1); });
} catch (error) { console.error(error.message); await shutdown(1); }
