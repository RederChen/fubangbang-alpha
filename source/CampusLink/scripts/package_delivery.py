"""Package matching source + compiled site from a monorepo or source export."""
import hashlib
import json
import sys
import zipfile

from delivery_source import ROOT, EXPORT_MANIFEST, file_hash, safe_path, selected_release, verify_release


def main():
    release = selected_release()
    manifest = verify_release(release)
    source = manifest['source']
    output = release.parent / f'CampusLink-{release.name}.zip'
    expected = {}
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, checksum in source['files'].items():
            data = safe_path(ROOT, name).read_bytes()
            if hashlib.sha256(data).hexdigest() != checksum:
                raise RuntimeError('Source changed while packaging; rebuild before packaging')
            archive.writestr(name, data)
            expected[name] = checksum
        export = (json.dumps(source, indent=2, ensure_ascii=True) + '\n').encode()
        archive.writestr(EXPORT_MANIFEST, export)
        expected[EXPORT_MANIFEST] = hashlib.sha256(export).hexdigest()
        latest = (json.dumps({'directory': release.name}, indent=2) + '\n').encode()
        archive.writestr('.releases/latest.json', latest)
        expected['.releases/latest.json'] = hashlib.sha256(latest).hexdigest()
        build_files = {**manifest['files'], 'manifest.json': file_hash(release / 'manifest.json')}
        for name, checksum in build_files.items():
            data = safe_path(release, name).read_bytes()
            if hashlib.sha256(data).hexdigest() != checksum:
                raise RuntimeError('Build changed while packaging')
            target = f'.releases/{release.name}/{name}'
            archive.writestr(target, data)
            expected[target] = checksum
    verify_release(release)
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(expected):
            raise RuntimeError('Delivery ZIP verification failed')
        for name, checksum in expected.items():
            if hashlib.sha256(archive.read(name)).hexdigest() != checksum:
                raise RuntimeError('Delivery ZIP content does not match its manifest')
    checksum = file_hash(output)
    output.with_suffix('.zip.sha256').write_text(f'{checksum}  {output.name}\n', encoding='utf-8')
    print(f'Delivery ZIP created: {output}')
    print(f'Verified {len(expected)} files; SHA-256: {checksum}')


if __name__ == '__main__':
    try: main()
    except (RuntimeError, KeyError, OSError, ValueError, zipfile.BadZipFile) as error:
        print(str(error), file=sys.stderr); sys.exit(1)
