"""Delivery integrity checks independent of installed frontend/backend services."""
import importlib.util
import json
from pathlib import Path
import pytest

spec = importlib.util.spec_from_file_location('delivery_source', Path(__file__).with_name('delivery_source.py'))
delivery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(delivery)


@pytest.fixture
def exported(tmp_path):
    (tmp_path / 'package.json').write_text('{"name":"delivery-test"}', encoding='utf-8')
    (tmp_path / 'backend').mkdir()
    (tmp_path / 'backend/main.py').write_text('# source', encoding='utf-8')
    files = {name: delivery.file_hash(tmp_path / name) for name in ['package.json', 'backend/main.py']}
    source = {'schema_version': 1, 'origin': 'git-working-tree', 'repository_commit': 'a' * 40,
              'source_dirty': True, 'files': files, 'snapshot_sha256': delivery.snapshot_hash(files)}
    (tmp_path / delivery.EXPORT_MANIFEST).write_text(json.dumps(source), encoding='utf-8')
    return tmp_path, source


def test_export_works_without_git_and_excludes_runtime_files(exported):
    root, source = exported
    (root / '.env').write_text('LOCAL_SETTING=test', encoding='utf-8')
    (root / 'node_modules').mkdir()
    (root / 'node_modules/runtime.js').write_text('runtime', encoding='utf-8')
    actual = delivery.source_snapshot(root)
    assert actual['files'] == source['files']
    assert actual['repository_commit'] == 'a' * 40
    assert actual['origin'] == 'source-export'
    assert actual['source_dirty'] is True


@pytest.mark.parametrize('operation', ['modify', 'add', 'delete'])
def test_changed_export_is_rejected(exported, operation):
    root, _ = exported
    if operation == 'modify':
        (root / 'backend/main.py').write_text('# changed', encoding='utf-8')
    elif operation == 'add':
        (root / 'unexpected.py').write_text('# extra', encoding='utf-8')
    else:
        (root / 'backend/main.py').unlink()
    with pytest.raises(RuntimeError, match='Source export changed'):
        delivery.source_snapshot(root)


@pytest.mark.parametrize('name', ['../outside.py', '/absolute.py', 'C:/absolute.py', 'backend\\main.py'])
def test_manifest_paths_cannot_escape_root(tmp_path, name):
    with pytest.raises(RuntimeError, match='Invalid delivery manifest path'):
        delivery.safe_path(tmp_path, name)


def test_private_settings_are_rejected_from_git_source_selection():
    with pytest.raises(RuntimeError, match='Private environment'):
        delivery.included('backend/.env.production')
    assert delivery.included('backend/.env.example')
    assert not delivery.included('backend/data/campuslink.db')
    assert not delivery.included('.releases/old/site/index.html')


def test_export_manifest_inconsistency_is_rejected(exported):
    root, source = exported
    source['files']['package.json'] = '0' * 64
    (root / delivery.EXPORT_MANIFEST).write_text(json.dumps(source), encoding='utf-8')
    with pytest.raises(RuntimeError, match='checksum is inconsistent'):
        delivery.source_snapshot(root)


def test_release_rejects_changed_compiled_assets(exported):
    root, source = exported
    folder = root / '.releases/release-test'
    site = folder / 'site'
    site.mkdir(parents=True)
    (site / 'index.html').write_text('<html>selected build</html>', encoding='utf-8')
    manifest = {'source': source, 'files': {'site/index.html': delivery.file_hash(site / 'index.html')}}
    (folder / 'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
    assert delivery.verify_release(folder, root)['source'] == source
    (site / 'index.html').write_text('<html>different build</html>', encoding='utf-8')
    with pytest.raises(RuntimeError, match='Compiled release files'):
        delivery.verify_release(folder, root)


def test_release_rejects_different_source_snapshot(exported):
    root, source = exported
    folder = root / '.releases/release-test'
    folder.mkdir(parents=True)
    wrong = {**source, 'snapshot_sha256': '0' * 64}
    (folder / 'manifest.json').write_text(json.dumps({'source': wrong, 'files': {}}), encoding='utf-8')
    with pytest.raises(RuntimeError, match='Release source no longer matches'):
        delivery.verify_release(folder, root)
