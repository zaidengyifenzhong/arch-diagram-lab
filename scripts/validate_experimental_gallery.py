"""Validate the independent experimental image collection, never gallery counts."""
import hashlib
import json
import re
from urllib.parse import urlsplit
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]


def check():
    folder = ROOT / 'experimental'
    data = json.loads((folder / 'figures.json').read_text())
    assert data['schema_version'] == 2
    for source in data['sources'].values():
        for key in ('authors', 'version', 'url', 'bytes', 'sha256', 'license_evidence', 'modifications'):
            assert source[key], key
        # A workshop PDF may have no printed DOI; preserve the exact source and explicit note.
        assert source.get('doi') or (source.get('provenance_type') in ('author_pdf', 'publisher_pdf') and source.get('doi_note')), 'doi or documented absence'
        assert len(source['sha256']) == 64
        if source.get('provenance_type') == 'arxiv_pdf':
            assert re.fullmatch(r'https://arxiv\.org/pdf/\d{4}\.\d{4,5}v[1-9]\d*', source['url'])
            assert source['license_url'] in ('https://creativecommons.org/licenses/by/4.0/', 'https://creativecommons.org/licenses/by/2.5/', 'https://creativecommons.org/licenses/by-sa/4.0/', 'https://creativecommons.org/licenses/by-nc-sa/4.0/', 'https://creativecommons.org/publicdomain/zero/1.0/')
            if source['license_url'] == 'https://creativecommons.org/licenses/by-sa/4.0/':
                assert source['adaptation_license_url'] == source['license_url']
                assert source['license_evidence_url'] == source['url'].replace('/pdf/', '/abs/')
            if source['license_url'] == 'https://creativecommons.org/licenses/by/2.5/':
                assert urlsplit(source['license_evidence_url']).scheme == 'https'
            assert 'git_blob' not in source
        elif source.get('provenance_type') == 'author_arxiv_pdf':
            parsed = urlsplit(source['url'])
            assert parsed.scheme == 'https' and parsed.hostname and parsed.path.endswith('.pdf') and not parsed.fragment
            assert re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{4,5}v[1-9]\d*', source['license_evidence_url'])
            assert source['license_url'] == 'https://creativecommons.org/licenses/by/4.0/'
            assert re.fullmatch(r'[0-9a-f]{64}', source['sha256']) and 'git_blob' not in source
        elif source.get('provenance_type') in ('author_pdf', 'publisher_pdf'):
            parsed = urlsplit(source['url'])
            frontiers_pdf = (source.get('provenance_type') == 'publisher_pdf'
                             and parsed.hostname == 'www.frontiersin.org'
                             and re.fullmatch(r'/journals/[a-z0-9-]+/articles/10\.3389/[a-z0-9.]+/pdf', parsed.path))
            assert parsed.scheme == 'https' and parsed.hostname and (parsed.path.endswith('.pdf') or frontiers_pdf)
            if frontiers_pdf:
                assert source['license_evidence_url'] == 'https://www.frontiersin.org/legal/copyright-statement'
            assert not parsed.fragment and source['license_url'] in (
                'https://creativecommons.org/licenses/by/4.0/',
                'https://creativecommons.org/licenses/by-nc-sa/4.0/',
            )
            if source['license_url'] == 'https://creativecommons.org/licenses/by-nc-sa/4.0/':
                assert source['adaptation_license_url'] == source['license_url']
            assert source['license_evidence_page'] > 0 and 'git_blob' not in source
            assert re.fullmatch(r'[0-9a-f]{64}', source['sha256'])
        else:
            assert len(source['git_blob']) == 40
    # Bind each public source-page link to the figure's own paper credit page.
    public_pages = {}
    for source_id in data['sources']:
        page = folder / f'credits-{source_id}.md'
        public_pages[source_id] = re.split(r'^## ', page.read_text(), flags=re.M)
    expected_pages = {folder / f'credits-{source_id}.md' for source_id in data['sources']}
    assert set(folder.glob('credits-*.md')) == expected_pages
    all_public_assets = [
        asset for sections in public_pages.values() for section in sections
        for asset in re.findall(r'!\[[^\]]*\]\((assets/[^)]+)\)', section)
    ]
    assert sorted(all_public_assets) == sorted(f['asset'] for f in data['figures'])
    import sys
    sys.path.insert(0, str(ROOT))
    from scripts.build_experimental_credits import index
    assert (folder / 'README.md').read_text() == index(), 'Credits index is stale'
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
        assert f['review']
        expected_license = {
            'https://creativecommons.org/licenses/by/4.0/': 'CC-BY-4.0',
            'https://creativecommons.org/licenses/by/2.5/': 'CC-BY-2.5',
            'https://creativecommons.org/licenses/by-sa/4.0/': 'CC-BY-SA-4.0',
            'https://creativecommons.org/licenses/by-nc-sa/4.0/': 'CC-BY-NC-SA-4.0',
            'https://creativecommons.org/publicdomain/zero/1.0/': 'CC0-1.0',
        }.get(data['sources'][f['source_id']].get('license_url'), 'CC-BY-4.0')
        assert f['license'] == expected_license
        if expected_license == 'CC-BY-SA-4.0' or (expected_license == 'CC-BY-NC-SA-4.0' and data['sources'][f['source_id']].get('provenance_type') in ('author_pdf', 'publisher_pdf')):
            assert f['adaptation_license_url'] == data['sources'][f['source_id']]['license_url']
        assert f['physical_page'] > 0 and f['dpi'] > 0
        x0, y0, x1, y1 = f['crop_box_pdf_points']
        assert 0 <= x0 < x1 and 0 <= y0 < y1
        image_pattern = r'!\[[^\]]*\]\(' + re.escape(f['asset']) + r'\)'
        cards = [section for section in public_pages[f['source_id']] if re.search(image_pattern, section)]
        assert len(cards) == 1, f"{f['id']}: expected one public image section"
        urls = re.findall(r'\]\((https://[^)]+)\)', cards[0])
        page_links = [url for url in urls if urlsplit(url).fragment.startswith('page=')]
        assert page_links and all(
            urlsplit(url).fragment == f"page={f['physical_page']}" for url in page_links
        ), f"{f['id']}: public source page must match physical_page"
    assert paths == set((folder / 'assets').glob('*.png'))
    print(f'Experimental gallery: {len(seen)} images; hashes, decode, dimensions, attribution and isolated asset paths valid.')


if __name__ == '__main__':
    check()
