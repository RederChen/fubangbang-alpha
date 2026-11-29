"""Fingerprint a monorepo working tree or a verified source export."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parent.parent
EXPORT_MANIFEST = 'SOURCE-MANIFEST.json'
EXCLUDED = {'.git', 'node_modules', '.venv', '.cache', '.pytest_cache', '__pycache__',
            '.releases', '.local', '.handoff-backups', '.integration', 'dist', 'dist-ssr',
            '.vite', 'coverage', '.nyc_output', '.idea', '.vscode', '.backups', 'htmlcov'}


def safe_path(root, name):
    relative = PurePosixPath(name)
    if not name or '\\' in name or relative.is_absolute() or '..' in relative.parts or ':' in name:
        raise RuntimeError('Invalid delivery manifest path')
    target = root.joinpath(*relative.parts)
    if target.is_symlink() or any(p.is_symlink() for p in target.parents if p != root.parent):
        raise RuntimeError('Delivery files must not use symlinks')
    if not target.resolve().is_relative_to(root.resolve()):
        raise RuntimeError('Delivery path escapes the source directory')
    return target


def included(name):
    p = PurePosixPath(name)
    if set(p.parts) & EXCLUDED or p.parts[:2] == ('backend', 'data'):
        return False
    if p.name == EXPORT_MANIFEST or p.name in {'.DS_Store', 'Thumbs.db', 'desktop.ini'}:
        return False
    if p.name.startswith('.env') and p.name != '.env.example':
        raise RuntimeError('Private environment files cannot enter a delivery')
    return p.suffix.lower() not in {'.db', '.sqlite', '.sqlite3', '.zip', '.log', '.pyc', '.pyo', '.pem', '.key', '.p12'}


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot_hash(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, stderr=subprocess.DEVNULL)


def source_snapshot(root=ROOT):
    root = Path(root).resolve()
    export = root / EXPORT_MANIFEST
    if export.exists():
        source = json.loads(export.read_text(encoding='utf-8'))
        expected = source['files']
        if snapshot_hash(expected) != source['snapshot_sha256']:
            raise RuntimeError('Source export manifest checksum is inconsistent')
        actual = {}
        for directory, folders, names in os.walk(root, followlinks=False):
            base = Path(directory)
            folders[:] = [n for n in folders if n not in EXCLUDED and not (base == root / 'backend' and n == 'data')]
            for name in names:
                relative = (base / name).relative_to(root).as_posix()
                # Local runtime settings are never part of exported source.
                if name.startswith('.env') and name != '.env.example':
                    continue
                if included(relative):
                    actual[relative] = file_hash(safe_path(root, relative))
        if actual != expected:
            raise RuntimeError('Source export changed; rebuild/export the selected source before delivery')
        return {**source, 'origin': 'source-export'}
    try:
        top = Path(git(root, 'rev-parse', '--show-toplevel').decode().strip()).resolve()
        tracked = git(root, 'ls-files', '-z', '--cached', '--', '.').decode().split('\0')
        if 'package.json' not in tracked or 'backend/src/main.py' not in tracked:
            raise RuntimeError('The parent repository does not track this application')
        other = git(root, 'ls-files', '-z', '--others', '--exclude-standard', '--', '.').decode().split('\0')
        changed = git(root, 'diff', '--name-only', '-z', 'HEAD', '--', '.').decode().split('\0')
        files = {}
        for name in sorted(set(tracked + other) - {''}):
            if included(name):
                target = safe_path(root, name)
                if target.is_file():
                    files[name] = file_hash(target)
        dirty = any(included(n) for n in changed + other if n)
        return {'schema_version': 1, 'origin': 'git-working-tree',
                'repository_commit': git(root, 'rev-parse', 'HEAD').decode().strip(),
                'application_path': root.relative_to(top).as_posix(),
                'source_dirty': dirty, 'snapshot_sha256': snapshot_hash(files), 'files': files}
    except subprocess.CalledProcessError as error:
        raise RuntimeError('Build from the application repository or a verified source export') from error


def release_root(root=ROOT):
    return Path(os.environ.get('CAMPUSLINK_RELEASE_ROOT', str(Path(root) / '.releases'))).resolve()


def selected_release(root=ROOT):
    base = release_root(root)
    latest = json.loads((base / 'latest.json').read_text(encoding='utf-8'))
    folder = safe_path(base, latest['directory'])
    if folder.parent != base:
        raise RuntimeError('Release directory must be a direct child of the release root')
    return folder


def verify_release(folder, root=ROOT):
    folder = Path(folder).resolve()
    manifest = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
    current = source_snapshot(root)
    built = manifest['source']
    if (built['files'] != current['files'] or built['snapshot_sha256'] != current['snapshot_sha256']
            or built['repository_commit'] != current['repository_commit']):
        raise RuntimeError('Release source no longer matches; run npm run build:release again')
    actual = {}
    for p in (folder / 'site').rglob('*'):
        if p.is_file():
            name = p.relative_to(folder).as_posix()
            actual[name] = file_hash(safe_path(folder, name))
    if 'site/index.html' not in manifest['files'] or actual != manifest['files']:
        raise RuntimeError('Compiled release files do not match the build manifest')
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify-release', type=Path)
    args = parser.parse_args()
    result = verify_release(args.verify_release) if args.verify_release else source_snapshot()
    print(json.dumps(result, ensure_ascii=True))


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, KeyError, OSError, ValueError) as error:
        raise SystemExit(str(error))
