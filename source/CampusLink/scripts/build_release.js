import { mkdir, writeFile, readdir, readFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { root, python, run, finished } from './local_runtime.js';

function sourceSnapshot() {
  return JSON.parse(execFileSync(python, [path.join(root, 'scripts/delivery_source.py')], {
    cwd: root, encoding: 'utf8', windowsHide: true,
  }));
}
const source = sourceSnapshot();
const releaseRoot = path.resolve(process.env.CAMPUSLINK_RELEASE_ROOT || path.join(root, '.releases'));

const name = 'release-' + new Date().toISOString().replace(/[-:.]/g, '');
const folder = path.join(releaseRoot, name);
await mkdir(folder, { recursive: true });
await finished(run(process.execPath, [path.join(root, 'node_modules/vite/bin/vite.js'), 'build', '--outDir', path.join(folder, 'site')], {
  env: { ...process.env, VITE_API_BASE_URL: '/api' },
}));
const after = sourceSnapshot();
if (source.snapshot_sha256 !== after.snapshot_sha256 || source.repository_commit !== after.repository_commit) {
  throw new Error('Source changed during the build; rebuild the selected version.');
}
const files = {};
async function hashFiles(directory) {
  for (const item of await readdir(directory, { withFileTypes: true })) {
    const target = path.join(directory, item.name);
    if (item.isSymbolicLink()) throw new Error('Compiled assets must not be symlinks.');
    if (item.isDirectory()) await hashFiles(target);
    else if (item.isFile()) files[path.relative(folder, target).replaceAll('\\', '/')] = createHash('sha256').update(await readFile(target)).digest('hex');
  }
}
await hashFiles(path.join(folder, 'site'));
const manifest = {
  schema_version: 2, created_at_utc: new Date().toISOString(),
  frontend_commit: source.repository_commit, backend_commit: source.repository_commit,
  source_dirty: source.source_dirty, source,
  files,
};
await writeFile(path.join(folder, 'manifest.json'), JSON.stringify(manifest, null, 2));
await writeFile(path.join(releaseRoot, 'latest.json'), JSON.stringify({ directory: name }, null, 2));
console.log(`Release built: ${folder}`);
console.log(`Source snapshot: ${source.snapshot_sha256}${source.source_dirty ? ' (includes uncommitted source)' : ''}`);
