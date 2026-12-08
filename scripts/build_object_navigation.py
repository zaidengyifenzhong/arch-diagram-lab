"""Generate GitHub-native navigation from canonical catalog groups and access data."""
import argparse
from collections import defaultdict
from pathlib import Path
from scripts.report_catalog_access import ROOT, load_access, MISSING_REASONS


# Selected supplemental reading links only; never part of fixed-sample coverage.
SUPPLEMENTAL_LINKS = {
    '矩阵与张量计算内核': {'ics-2025-fused3s': (3, 4)},
    '文件、存储与缓存软件': {'socc-2025-hmfs': (1, 3), 'eurosys-2026-ldc': (1, 4)},
    '模拟器与仿真平台': {'taco-2026-looppoint': (2, 4)},
}


def anchor(group):
    return 'object-' + group.replace('/', '-')


def cell(value):
    return str(value).replace('|', '&#124;').replace('\n', ' ')


def render():
    data = load_access()
    groups = defaultdict(list)
    figures = defaultdict(list)
    for paper in data['papers']:
        groups[paper['object_group']].append(paper)
    for figure in data['fixed_entries']:
        figures[figure['paper_id']].append(figure)
    a, b = data['originals'], data['guided']
    lines = ['# 按研究对象找论文和图', '',
             '[返回主页](../README.md) · [完整来源目录](README.md) · [覆盖口径与缺口](../docs/catalog-access-coverage.md)', '',
             'GitHub 原生 Markdown 导航，无需运行 HTML。由 `python -m scripts.build_object_navigation` 生成；分类与具体对象取自 catalog/papers.json，入口复用覆盖报告的数据。', '',
             f"固定样本 {len(data['by_id'])} 个唯一 ID、{len(groups)} 个原始研究对象组：{len(a)} 篇有原图（{len(data['fixed_entries'])} 条），{len(b)} 篇有专门图号导读，重叠 {len(a & b)} 篇，至少一种入口 {len(a | b)} 篇。", '',
             '原图链接在 GitHub 图页直接展示已发布资产；专门导读链接提供原文图号／页码及解读，不等于已收图或全篇完成。样本外补充不进入本页计数。', '',
             '## 选择研究对象', '']
    for group, papers in groups.items():
        lines.append(f'- [{group}（{len(papers)} 篇）](#{anchor(group)})')
    for group, papers in groups.items():
        ids = {p['paper_id'] for p in papers}
        n = sum(len(figures[pid]) for pid in ids)
        lines += ['', f'<a id="{anchor(group)}"></a>', '', f'## {group}', '',
                  f'{len(ids)} 篇；有入口 {len(ids & (a | b))}/{len(ids)}；原图 {len(ids & a)} 篇／{n} 条；专门导读 {len(ids & b)} 篇；重叠 {len(ids & a & b)} 篇。', '',
                  '| 论文（唯一 ID） | 具体研究对象 | GitHub 原图 | 专门图号导读 |', '|---|---|---|---|']
        for p in papers:
            pid = p['paper_id']
            image_links = ' · '.join(f"[F{f['figure_number']}](../gallery/papers/{pid}.md#f{str(f['figure_number']).lower()})" for f in figures[pid]) or '未收录'
            guide = f"[图号级导读](../{data['guides'][pid]})" if pid in b else '无独立导读'
            lines.append(f"| {cell(p['title'])}<br>`{pid}` | {cell(p.get('specific_object') or '目录未提供')} | {image_links} | {guide} |")
            if pid in data['missing']:
                lines += [f"| ↳ 来源状态：{cell(MISSING_REASONS[pid])} | — | — | — |"]
        selected = SUPPLEMENTAL_LINKS.get(group, {})
        if selected:
            lines += ['', '### 样本外原图（不计入固定样本统计）', '']
            for pid, numbers in selected.items():
                assert pid in data['supplemental_ids'] and pid not in data['by_id'], pid
                entries = {f['figure_number']: f for f in data['supplemental'] if f['paper_id'] == pid}
                assert set(numbers) <= entries.keys(), pid
                links = ' · '.join(f'[F{number}](../gallery/papers/{pid}.md#f{number})' for number in numbers)
                lines.append(f"- **{cell(entries[numbers[0]]['paper_short'])}**：{links}")
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'catalog/by-object.md'
    text = render()
    if args.check:
        if not path.exists() or path.read_text() != text:
            raise SystemExit('Object navigation is stale')
        print('Object navigation is current.')
    else:
        path.write_text(text)


if __name__ == '__main__':
    main()
