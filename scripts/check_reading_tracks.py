"""Check GitHub reading entry links and image-backed vs source-only track boundaries."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ['README.md', 'CONTRIBUTING.md', 'docs/experimental-figures.md', 'docs/design-figures.md', 'experimental/README.md']


def check():
    links = 0
    for name in FILES:
        path = ROOT / name
        text = path.read_text()
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in target:
                continue
            rel, _, fragment = target.partition('#')
            dest = (path.parent / rel) if rel else path
            assert dest.exists(), (name, target)
            if fragment:
                content = dest.read_text()
                headings = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+ (.+)$', content, re.M)]
                assert fragment in headings or f'id="{fragment}"' in content, (name, target)
            links += 1
    exp = (ROOT / FILES[2]).read_text()
    design = (ROOT / FILES[3]).read_text()
    import json
    figures = json.loads((ROOT / 'experimental/figures.json').read_text())['figures']
    assert len(re.findall(r'!\[', exp)) == len(figures)
    for figure in figures:
        assert '../experimental/' + figure['asset'] in exp
    import sys
    sys.path.insert(0, str(ROOT))
    from scripts.validate_experimental_gallery import check as check_experiments
    check_experiments()
    experimental_thumbnails = re.findall(r'<img src="([^"]+)" alt="([^"]+)" width="(\d+)">', exp)
    expected = {'../experimental/' + f['asset'] for f in figures}
    assert {x[0] for x in experimental_thumbnails} == expected
    assert len(experimental_thumbnails) == len(expected)
    assert all(alt.strip() and width == '260' for _, alt, width in experimental_thumbnails)
    before, after = exp.split('<a id="source-only-cases"></a>')
    assert len(re.findall(r'!\[', before)) == len(figures)
    assert not re.search(r'!\[|<img ', after), 'Source-only cases must not imply local images'
    thumbnails = re.findall(r'<img src="([^"]+)" alt="([^"]+)" width="(\d+)">', design)
    assert len(thumbnails) == 9
    from PIL import Image
    for src, alt, width in thumbnails:
        assert alt.strip() and int(width) == 240
        dest = (ROOT / 'docs' / src).resolve()
        assert dest.parent == (ROOT / 'gallery/assets').resolve()
        assert f']({src})' in design, 'Thumbnail must reuse a full card image'
        with Image.open(dest) as im:
            im.verify()
    assert len(re.findall(r'!\[', design)) == 11
    assert len(re.findall(r'^## \d+\.', exp, re.M)) == 7
    assert len(re.findall(r'^## \d+\.', design, re.M)) == 9
    print(f'Reading tracks: {links} local links/anchors valid; {len(figures)} experimental images + 7 source-only cases; 11 existing-image design cards across 9 cases; 9 decodable linked thumbnails.')


if __name__ == '__main__':
    check()
