"""Shared routing and compatibility checks for short Markdown reading guides."""
import json
import re
from pathlib import Path

def page_routes(root, files):
    result = {}
    for name in files:
        text = (root / name).read_text()
        for anchor in re.findall(r'<a id="([^"]+)"></a>', text):
            assert anchor not in result, f'Duplicate reading anchor: {anchor}'
            result[anchor] = name + '#' + anchor
    return result


def combine_pages(root, files):
    """Virtual old document for card counting and existing group checks only."""
    text = '\n'.join((root / name).read_text() for name in files)
    text = re.sub(r'<a id="[^"]+"></a><!-- legacy heading -->\n', '', text)
    for name in files:
        text = text.replace('](' + Path(name).name + '#', '](#')
    return text


def verify_routes(root, files, landing_name, legacy_name, *, legacy_only=False):
    """Check every legacy route and every repository Markdown link into the split guide."""
    mapping = page_routes(root, files)
    legacy = json.loads((root / legacy_name).read_text())
    assert set(legacy) <= mapping.keys()
    landing = (root / landing_name).read_text()
    for anchor, target in mapping.items():
        path, fragment = target.split('#', 1)
        assert f'id="{fragment}"' in (root / path).read_text()
        if not legacy_only or anchor in legacy:
            assert f'<a id="{anchor}"></a>' in landing
            assert '](' + target.removeprefix('docs/') + ')' in landing
    destinations = {(root / name).resolve() for name in (*files, landing_name)}
    checked = 0
    for path in root.rglob('*.md'):
        if '.git' in path.parts:
            continue
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if '://' in target:
                continue
            rel, _, fragment = target.partition('#')
            dest = (path.parent / rel).resolve() if rel else path.resolve()
            if dest not in destinations:
                continue
            assert dest.exists(), (path, target)
            if fragment:
                content = dest.read_text()
                assert f'id="{fragment}"' in content, (path, target)
            checked += 1
    return checked

