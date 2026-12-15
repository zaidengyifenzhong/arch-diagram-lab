"""Validate the independent experimental image collection, never gallery counts."""
import hashlib
import json
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]


def check():
    folder = ROOT / 'experimental'
    data = json.loads((folder / 'figures.json').read_text())
    assert data['schema_version'] == 2
    for source in data['sources'].values():
        for key in ('authors', 'version', 'doi', 'url', 'git_blob', 'bytes', 'sha256', 'license_evidence', 'modifications'):
            assert source[key], key
        assert len(source['sha256']) == 64 and len(source['git_blob']) == 40
    seen = set()
    paths = set()
    for f in data['figures']:
        assert f['source_id'] in data['sources']
        assert f['id'] not in seen
        seen.add(f['id'])
        path = (folder / f['asset']).resolve()
        assert path.parent == (folder / 'assets').resolve()
        paths.add(path)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == f['sha256']
        with Image.open(path) as im:
            im.load()
            assert im.format == 'PNG' and im.size == (f['width'], f['height'])
        assert f['license'] == 'CC-BY-4.0' and f['review']
        assert f['physical_page'] > 0 and f['dpi'] > 0
        x0, y0, x1, y1 = f['crop_box_pdf_points']
        assert 0 <= x0 < x1 and 0 <= y0 < y1
        assert f['asset'] in (folder / 'README.md').read_text()
    assert paths == set((folder / 'assets').glob('*.png'))
    print(f'Experimental gallery: {len(seen)} images; hashes, decode, dimensions, attribution and isolated asset paths valid.')


if __name__ == '__main__':
    check()
