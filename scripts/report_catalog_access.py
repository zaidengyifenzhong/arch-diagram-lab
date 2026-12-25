"""Report ID-based access coverage, not paper completion or redistribution rights."""
from collections import Counter
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Existing cross-paper/standalone guides not marked by the catalog prefix.
EXTRA_GUIDES = {
    'isca-2026-dicephy': 'docs/reading-dicephy-figures.md',
    'hpca-2025-concord': 'docs/reading-storage-figures.md',
    'atc2025-hotrap': 'docs/reading-storage-figures.md',
    'atc2025-solfs': 'docs/reading-storage-figures.md',
    'asplos-2025-virtuoso': 'docs/reading-virtuoso-figures.md',
    'ipdps2026-vla-quantum': 'docs/tracing-data-across-figures.md',
    'asplos-2026-rteaal': 'docs/tracing-data-across-figures.md',
}


MISSING_REASONS = {
    'dac-2025-chord': '既有链接是 MDR-HDONN 前身稿，尚不能核定为 CHORD 的相应图。[正式 DOI](https://doi.org/10.1109/DAC63849.2025.11133168)提供检索入口；同作者的[DAC 2025 会议议程](https://62dac.conference-program.com/presentation/?id=RESEARCH147&sess=sess110)沿用 MDR-HDONN 标题，仅作演讲别名（talk alias），不能证明 arXiv 前序版与正式论文图相同，不转用前身图号。',
    'isca-2026-dejavu': '此前正式论文网页读取因文件长度16087357字节超过工具上限而失败，未换路线获取。[作者 ISCA 演讲物理p5](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=5)介绍普通 DRAM 单元与行，[演讲p6](https://people.inf.ethz.ch/omutlu/pub/DejaVu-isca26-talk.pdf#page=6)介绍访问命令及时序背景；只作背景检索入口，不涉及攻击细节，也不计为正式论文图号级导读或补齐覆盖。',
}


def load_access():
    papers = json.loads((ROOT / 'catalog/papers.json').read_text())['papers']
    by_id = {p['paper_id']: p for p in papers}
    assert len(by_id) == len(papers) == 100
    assets = json.loads((ROOT / 'gallery/figures.json').read_text())['items']
    licenses = json.loads((ROOT / 'gallery/licenses.json').read_text())['items']
    assert len({f['id'] for f in licenses}) == len(licenses) == len(assets)
    assert {f['id']: f['license_name'] for f in assets} == {f['id']: f['license_name'] for f in licenses}
    license_counts = Counter(f['license_name'] for f in licenses)
    originals = {f['paper_id'] for f in assets} & by_id.keys()
    fixed_entries = [f for f in assets if f['paper_id'] in by_id]
    supplemental = [f for f in assets if f['paper_id'] not in by_id]
    supplemental_ids = {f['paper_id'] for f in supplemental}
    guides = {p['paper_id']: 'catalog/README.md#reading-guide-' + p['paper_id']
              for p in papers if p.get('source_note', '').startswith('原文链接读图指南')}
    guides.update(EXTRA_GUIDES)
    for pid, path in guides.items():
        assert pid in by_id and (ROOT / path.split('#')[0]).is_file()
    guided = set(guides)
    missing = set(by_id) - originals - guided
    return dict(papers=papers, by_id=by_id, assets=assets, originals=originals,
                fixed_entries=fixed_entries, supplemental=supplemental,
                supplemental_ids=supplemental_ids, guides=guides, guided=guided,
                missing=missing, license_counts=license_counts,
                source_hashes={f['id']: f.get('source_pdf_sha256') for f in licenses})


def render():
    data = load_access()
    papers, by_id, assets = (data[k] for k in ('papers', 'by_id', 'assets'))
    originals, fixed_entries, supplemental = (data[k] for k in ('originals', 'fixed_entries', 'supplemental'))
    supplemental_ids, guides, guided, missing, license_counts = (
        data[k] for k in ('supplemental_ids', 'guides', 'guided', 'missing', 'license_counts'))
    years = Counter(int(re.search(r'20\d{2}', pid).group()) for pid in by_id)
    usenix = {pid for pid in by_id if pid.startswith(('osdi', 'atc'))}
    lines = ['# 固定100篇：原图与图号级导读入口盘点', '',
             '由 `python scripts/report_catalog_access.py` 按唯一 paper_id 生成；可用 `--check` 检查。', '',
             '本报告的非实验原图口径：gallery/figures.json 中至少有一个已发布条目（沿用项目条目口径，含明确标注的机制子区域）。导读口径：有图号及物理页／官方图锚点的专门原文指南，或下表明确登记的独立／跨论文练习。原图页自身的常规图注不重复算成专门导读。仅有论文首页链接、初读数量或题名不算导读。', '',
             '这些都是入口覆盖，不是全篇深读、完整视觉审核、科学复现或授权完成率；导读引用的混合／实验图不计入本报告的非实验原图覆盖。已发布实验原图另见[独立实验来源与数量](../experimental/README.md)，不包含在下表中。样本外补充论文不进入固定100篇分母。', '',
             '| 口径 | 篇数 |', '|---|---:|',
             f'| 至少一个原图条目 A | {len(originals)} |',
             f'| 至少一个图号级专门导读 B | {len(guided)} |',
             f'| 两者重叠 A∩B | {len(originals & guided)} |',
             f'| 只有原图 | {len(originals - guided)} |',
             f'| 只有导读 | {len(guided - originals)} |',
             f'| 至少一种入口 A∪B | {len(originals | guided)} |',
             f'| 两者均无 | {len(missing)} |', '',
             '## 样本构成与解读边界', '',
             '目录名义范围为 2022–2026；按固定样本唯一 paper_id 的年份核算（不是下载或预印本上传年份）：', '',
             '| 样本年份 | 篇数 |', '|---|---:|',
             *[f'| {year} | {years[year]} |' for year in range(2022, 2027)], '',
             f'样本集中在 2025–2026，不能据此概括五年演化规律。{len(originals | guided)}/100 表示至少有一种入口，不表示完成读图或取得全篇／全部图像授权。', '',
             f'OSDI＋ATC 的固定样本共 {len(usenix)} 篇，其中 {len(usenix & guided)} 篇有专门导读、{len(usenix & originals)} 篇有本报告口径的非实验原图。入口和可再分发素材的选择会影响读者看到的图，不能据这组覆盖数字推断会议论文的图形特征或图型比例。固定样本保持不变。', '',
             '<a id="gallery-summary"></a>', '',

             '## 非实验图库数量与许可汇总', '',
             '数量按 gallery/figures.json 的唯一条目及论文ID核算，许可分布取自 gallery/licenses.json；两份清单的条目ID和许可必须一致。这里统计图示条目，包含明确标注的机制子区域，不表示全篇完成。', '',
             '| 范围 | 论文数 | 图示条目数 |', '|---|---:|---:|',
             f'| 非实验图库合计 | {len(originals) + len(supplemental_ids)} | {len(assets)} |',
             f'| 固定100篇样本内 | {len(originals)} | {len(fixed_entries)} |',
             f'| 样本外补充 | {len(supplemental_ids)} | {len(supplemental)} |', '',
             '| 单条许可 | 条目数 |', '|---|---:|',
             *[f'| {name} | {count} |' for name, count in sorted(license_counts.items())], '',
             '单图许可与署名仍以[逐图清单](../gallery/licenses.json)为准，许可汇总不改变任何条目的适用条件。样本外论文不计入固定100篇入口覆盖。', '',
             '样本外图页：' + ' · '.join(f'[{pid}](../gallery/papers/{pid}.md)' for pid in sorted(supplemental_ids)) + '。', '',
             '## 最近一次入口扩充', '',
             '本批将 Modern GPU 作者预印本 arXiv:2503.20481v1 的 F2/F3（物理p5）升级为核验原图入口；F1仍只链接原文。Nugget的F2–F11仅计实验轨，F1仍为图号级链接；固定样本不变。', '',
             '该次入口扩充前：A=39、B=61、交集4、并集96、两者均无4。当前入口与图库数量见上述自动汇总；入口覆盖不表示全篇完成。', '',
             '## 仍无两类入口：精确缺口', '',
             '以下只表示仓库尚无所定义的入口，不表示论文没有非实验图或禁止转载；未核实的仍留作未完成。以下分别记录本轮读取阻碍与沿用的既有缺口，未重试此前被拒绝的下载。', '']
    for pid in sorted(missing):
        lines.append(f'- `{pid}` — {by_id[pid]["title"]}：{MISSING_REASONS[pid]}')
    lines += ['', '## 逐 ID 明细', '', '| 固定样本 ID | 原图入口 | 专门导读入口 |', '|---|---|---|']
    for pid in sorted(by_id):
        a = f'[已发布](../gallery/papers/{pid}.md)' if pid in originals else '—'
        b = f'[图号级导读](../{guides[pid]})' if pid in guided else '—'
        lines.append(f'| `{pid}` | {a} | {b} |')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--check', action='store_true')
    args = parser.parse_args(); path = ROOT / 'docs/catalog-access-coverage.md'; text = render()
    if args.check:
        if path.read_text() != text: raise SystemExit('Coverage report is stale')
        print('Coverage report is current.')
    else:
        path.write_text(text)
