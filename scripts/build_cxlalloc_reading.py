"""Synchronize Cxlalloc figure descriptions from the published manifest."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def outputs():
    data = json.loads((ROOT / 'gallery/figures.json').read_text())
    path = ROOT / 'gallery/papers/asplos-2026-cxlalloc.md'
    text = path.read_text()
    for f in data['items']:
        if f['paper_id'] != 'asplos-2026-cxlalloc' or f['figure_number'] not in (4, 5):
            continue
        pattern = rf"(## F{f['figure_number']}\n)(.*?)(?=\n## F|\Z)"
        match = re.search(pattern, text, re.S)
        assert match
        body = match[2]
        body = re.sub(r'\*\*非实验图 · .*?\*\*', f"**非实验图 · {f['figure_type']}**", body, count=1)
        body = re.sub(r'!\[[^\]]*\]\([^)]*\)', f"![{f['alt_text']}](../{f['asset']})", body, count=1)
        body = re.sub(r'\n读图说明：[^\n]*\n', '\n', body)
        body = body.rstrip() + '\n\n读图说明：' + f['source_note'] + '\n'
        text = text[:match.start(2)] + body + text[match.end(2):]
    index = ROOT / 'gallery/index.html'
    html, n = re.subn(r'(<script id="gallery-data" type="application/json">).*?(</script>)',
                      lambda m: m[1] + json.dumps(data, ensure_ascii=False) + m[2],
                      index.read_text(), flags=re.S)
    assert n == 1
    return {path: text, index: html}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for path, text in outputs().items():
        if args.check:
            assert path.read_text() == text, f'Stale: {path}'
        else:
            path.write_text(text)


if __name__ == '__main__':
    main()
