"""Generate a compact credits index from per-paper original source pages.

The README keeps each legacy figure anchor while the complete figure, attribution,
source version and license remain together in the same-directory source page.
"""
import argparse
import json
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1] / 'experimental'
MARKER = '<!-- credits-index -->'
LIMIT = 100 * 1024
LEGACY = Path(__file__).with_name('experimental_credits_legacy_anchors.json')


def index(check=True):
    data = json.loads((ROOT / 'figures.json').read_text())
    figures = defaultdict(list)
    for figure in data['figures']:
        figures[figure['source_id']].append(figure)
    groups = []
    routes = {}
    for source_id, items in figures.items():
        path = ROOT / f'credits-{source_id}.md'
        text = path.read_text()
        assert path.stat().st_size < LIMIT, f'Credit page is too long: {path}'
        rows = []
        for f in items:
            image = r'!\[[^\]]*\]\(' + re.escape(f['asset']) + r'\)'
            sections = re.split(r'(?=^## )|(?=^<a id="[^"]+"></a>$)', text, flags=re.M)
            hits = [i for i, block in enumerate(sections) if re.search(image, block)]
            assert len(hits) == 1, f['id']
            i = hits[0]
            heading = re.match(r'## (.+)', sections[i])
            assert heading, f['id']
            prior = re.fullmatch(r'<a id="([^"]+)"></a>\s*', sections[i-1]) if i else None
            anchor = prior[1] if prior else heading[1].lower()
            assert re.fullmatch(r'[a-z0-9-]+', anchor), (f['id'], anchor)
            assert anchor not in routes, anchor
            routes[anchor] = f'{path.name}#{anchor}'
            rows.append((anchor, heading[1], f['figure'], f['physical_page']))
        groups.append((source_id, data['sources'][source_id]['title'], rows))
    existing = (ROOT / 'README.md').read_text()
    head, marker, _ = existing.partition(MARKER)
    assert marker, 'Missing index marker'
    lines = [head.rstrip(), '', MARKER, '',
             '## 按论文查阅原图、来源与署名', '',
             '每篇论文的完整原图、逐图许可及精确来源集中在独立短页。旧图号链接保留为跳转入口；新增阅读链接应直接指向相应论文的署名页。', '',
             '[打开论文与原图来源完整目录](papers.md)', '']
    papers = ['# 实验原图 · 按论文查来源', '',
              '[返回实验原图来源与署名](README.md) · [实验图鉴](../docs/experimental-figures.md)', '',
              f'当前 {len(groups)} 篇论文。按论文标题进入完整原图及署名页。', '',
              '| 论文 | 原图数 |', '|---|---:|']
    for source_id, title, rows in groups:
        papers.append(f'| [{title}](credits-{source_id}.md) | {len(rows)} |')
    paper_index = '\n'.join(papers) + '\n'
    assert len(paper_index.encode()) < LIMIT, 'Split paper directory into short volumes'
    paper_path = ROOT / 'papers.md'
    if check:
        assert paper_path.read_text() == paper_index, 'Paper directory is stale'
    else:
        paper_path.write_text(paper_index)
    legacy = set(json.loads(LEGACY.read_text()))
    assert legacy <= set(routes) | {'looppointf5--f8'}, 'Legacy credits route missing'
    lines += ['', '## 图号索引（兼容原有链接）', '', '旧书签跳转保留；新论文直接从上表进入完整署名页。', '']
    for source_id, title, rows in groups:
        rows = [row for row in rows if row[0] in legacy]
        if not rows:
            continue
        lines += [f'### [{source_id}](credits-{source_id}.md)', '']
        for anchor, heading, figure, page in rows:
            lines += [f'<a id="{anchor}"></a>', f'- [{figure} · 物理 p{page}]({routes[anchor]})', '']
        if source_id == 'taco-2026-looppoint':
            lines += ['<a id="looppointf5--f8"></a>', '- [LoopPoint F5/F8 共同来源与署名](credits-taco-2026-looppoint.md)', '']
    result = '\n'.join(lines).rstrip() + '\n'
    assert len(result.encode()) < LIMIT, 'Split index before it reaches the limit'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = index(check=args.check)
    path = ROOT / 'README.md'
    if args.check:
        assert path.read_text() == result, 'Experimental credits index is stale'
    else:
        path.write_text(result)
    print('Experimental credits index: per-paper source pages and legacy anchors current.')


if __name__ == '__main__':
    main()
