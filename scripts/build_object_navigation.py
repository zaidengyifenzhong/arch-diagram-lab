"""Generate GitHub-native navigation from canonical catalog groups and access data."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from scripts.report_catalog_access import ROOT, load_access, MISSING_REASONS, same_source_mechanisms
from scripts.build_design_navigation import combined_text, routes
from scripts.build_experimental_navigation import combined_text as experimental_text, routes as experimental_routes


# Selected supplemental reading links only; never part of fixed-sample coverage.
SUPPLEMENTAL_LINKS = {
    '光学模型训练与逆设计系统': {'arxiv-2025-laser-onn-training': (17, 18, 19)},
    '专用加速器与可重构/存内计算平台': {'arxiv-2022-photofourier': (3, 4, 5, 9), 'arxiv-2022-optical-sensing': (1,)},
    '互连、网络接口与数据通路': {'arxiv-2025-sdr-rdma': (1, 7), 'arxiv-2026-openrdma': (1, 2), 'arxiv-2026-pcm': (3, 4)},
    '缓存、地址转换与DRAM系统': {'arxiv-2023-coaxial': (4,)},
    'EDA工具与电路设计表示': {'tcad-2025-thermal': (2, 4)},
    '机器学习训练与推理系统': {'arxiv-2026-beyond-binary': (1, 4), 'arxiv-2024-keyformer': (2, 6), 'atc-2025-deepserve': (1, 2), 'grades-nda-2025-gnn-stream': (3,), 'arxiv-2024-blockllm': (1, 6), 'arxiv-2024-caraserve': (6, 7, 8), 'arxiv-2026-evolving-workloads': (2, 3)},
    '矩阵与张量计算内核': {'ics-2025-fused3s': (1, 2, 3, 4)},
    '文件、存储与缓存软件': {'arxiv-2025-straw': (6, 7), 'socc-2025-hmfs': (1, 3, 4, 5, 6), 'eurosys-2026-ldc': (1, 4, 5)},
    '模拟器与仿真平台': {'arxiv-2025-kis-s': (1,), 'arxiv-2026-uniference': (1,), 'arxiv-2026-itersim': (2, 4), 'arxiv-2026-hbf-eventlab': (1, 2), 'taco-2026-looppoint': (2, 4), 'ispass-2026-gem5-reproducible': (2,), 'iiswc-2026-cxlclustersim': (1, 3, 4), 'mascots-2025-opencxd': (1, 7), 'ispass-2024-muchisim': (1,)},
}


# Supplemental IDs have no canonical fixed-sample row. These are browsing
# associations only, not additions to catalog/papers.json or coverage totals.
EXPERIMENTAL_SUPPLEMENTAL_GROUPS = {
    'parma-ditam-2026-fpga-runtime': '运行时与调度系统',
    'ecrts-2025-mmo': '缓存、地址转换与DRAM系统',
    'ecrts-2026-mpora': '操作系统、内存分配与硬件管理层',
    'arxiv-2025-mqns': '模拟器与仿真平台',
    'arxiv-2026-tokensim-v3': '模拟器与仿真平台',
    'arxiv-2026-foldsim': '模拟器与仿真平台',
    'arxiv-2026-gpu-locality': '模拟器与仿真平台',
    'arxiv-2023-dram-cache': '模拟器与仿真平台',
    'arxiv-2026-verti-channel-hbm': '缓存、地址转换与DRAM系统',
    'arxiv-2026-duet': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-rill': '操作系统、内存分配与硬件管理层',
    'arxiv-2026-nexkv': '机器学习训练与推理系统',
    'arxiv-2026-fedsim': '模拟器与仿真平台',
    'arxiv-2026-qtss': '运行时与调度系统',
    'arxiv-2026-tensorbridge': '矩阵与张量计算内核',
    'arxiv-2026-agentfs': '文件、存储与缓存软件',
    'arxiv-2026-coverpipe': '机器学习训练与推理系统',
    'arxiv-2026-page-parcels': '缓存、地址转换与DRAM系统',
    'arxiv-2026-rpc-accel-sched': '运行时与调度系统',
    'arxiv-2026-archeval': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-mocha': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-bulkcommit': '互连、网络接口与数据通路',
    'arxiv-2026-unison': '机器学习训练与推理系统',
    'arxiv-2026-lutram': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-blackwell-study': 'CPU/GPU处理器与执行构件',
    'arxiv-2026-llm-codec': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-brace': '机器学习训练与推理系统',
    'arxiv-2026-reflex': '分布式协议与协调构件',
    'arxiv-2026-checkmatertl': 'RTL验证、生成与修复工具',
    'arxiv-2026-amx-xmx': 'CPU/GPU处理器与执行构件',
    'arxiv-2026-ndguard': '机器学习训练与推理系统',
    'arxiv-2026-stimforge': 'RTL验证、生成与修复工具',
    'arxiv-2026-heterogeneity': '模拟器与仿真平台',
    'arxiv-2026-grace-mn5': 'CPU/GPU处理器与执行构件',
    'arxiv-2026-dertl': 'RTL验证、生成与修复工具',
    'arxiv-2026-plateautree': '机器学习训练与推理系统',
    'arxiv-2026-tensix-pragmas': '编译器、语言与中间表示',
    'arxiv-2026-epyc-power': 'CPU/GPU处理器与执行构件',
    'arxiv-2026-gyres': '文件、存储与缓存软件',
    'arxiv-2026-snapweave': '文件、存储与缓存软件',
    'arxiv-2026-heterogeneous-diloco': '机器学习训练与推理系统',
    'arxiv-2026-moe-suika': '机器学习训练与推理系统',
    'arxiv-2026-perfguard': '操作系统、内存分配与硬件管理层',
    'arxiv-2026-self-sampling-gvr': 'CPU/GPU处理器与执行构件',
    'arxiv-2026-mia-advisor': '机器学习训练与推理系统',
    'arxiv-2026-rampmeter': '机器学习训练与推理系统',
    'arxiv-2026-fpga-tangent': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-short-prompts': '机器学习训练与推理系统',
    'arxiv-2026-rushhour': '运行时与调度系统',
    'arxiv-2026-lpfid': '操作系统、内存分配与硬件管理层',
    'arxiv-2026-root-rtl': 'RTL验证、生成与修复工具',
    'arxiv-2026-sffs': '矩阵与张量计算内核',
    'arxiv-2026-hiva-grpo': 'RTL验证、生成与修复工具',
    'arxiv-2026-subcubic-llm': '矩阵与张量计算内核',
    'arxiv-2026-spikes-needed': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-macs-ssd': '文件、存储与缓存软件',
    'arxiv-2026-sisyphus': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-topk-vector': '矩阵与张量计算内核',
    'arxiv-2026-loop-xpu': '机器学习训练与推理系统',
    'arxiv-2026-edge-loop-spec': '机器学习训练与推理系统',
    'arxiv-2026-scoreplace': 'EDA工具与电路设计表示',
    'arxiv-2026-lightspeed': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-shine': '运行时与调度系统',
    'arxiv-2026-endure': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-coordflow': '互连、网络接口与数据通路',
    'arxiv-2026-kan-tables': '矩阵与张量计算内核',
    'arxiv-2026-starinfer': '机器学习训练与推理系统',
    'arxiv-2026-sandglass': '运行时与调度系统',
    'arxiv-2026-ops-stencil': '运行时与调度系统',
    'arxiv-2026-hepscore-energy': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-mobidraft': '机器学习训练与推理系统',
    'arxiv-2026-copack-agents': '机器学习训练与推理系统',
    'arxiv-2026-pallasbench': '矩阵与张量计算内核',
    'arxiv-2026-symbiosys': '机器学习训练与推理系统',
    'arxiv-2026-lmsysdojo': '机器学习训练与推理系统',
    'arxiv-2026-portbench': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-cubesat-dpu': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-openmp-offloading': '运行时与调度系统',
    'arxiv-2026-spinnaker2-chip': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-minos': '程序与网络分析、测试、追踪工具',
    'arxiv-2026-unseen-delta': '程序与网络分析、测试、追踪工具',
    'carrv-2024-gem5-riscv-h': '模拟器与仿真平台',
    'arxiv-2025-concorde': '模拟器与仿真平台',
    'parma-ditam-2026-gpgpu-parallel': '模拟器与仿真平台',
    'parma-ditam-2026-vectorized-cgra': '专用加速器与可重构/存内计算平台',
    'ecrts-2026-wcet-hls': '模拟器与仿真平台',
    'ecrts-2025-gpu-wcet': '模拟器与仿真平台',
    'ecrts-2025-dama': '缓存、地址转换与DRAM系统',
    'ecrts-2026-daat-mcs': '缓存、地址转换与DRAM系统',
    'ecrts-2026-cacheflow': '缓存、地址转换与DRAM系统',
    'nines-2026-accio': '互连、网络接口与数据通路',
    'ecrts-2026-dysm': '运行时与调度系统',
    'frontiers-2025-procsim': '模拟器与仿真平台',
    'nines-2026-dcsim': '互连、网络接口与数据通路',
    'parma-ditam-2025-cc4cs': 'EDA工具与电路设计表示',
    'samos-2025-openvadl-qemu': '模拟器与仿真平台',
    'asplos-2025-parendi': '模拟器与仿真平台',
    'ispass-2026-mess-reassessment': '模拟器与仿真平台',
    'arxiv-2026-retention-axi': '缓存、地址转换与DRAM系统',
    'arxiv-2026-juqcs50': '模拟器与仿真平台',
    'ell-2025-punxa': '模拟器与仿真平台',
    'parma-ditam-2026-lamina': '编译器、语言与中间表示',
    'parma-ditam-2024-bwma': '专用加速器与可重构/存内计算平台',
    'ecrts-2023-grrof': '缓存、地址转换与DRAM系统',
    'ecrts-2022-duepco': '缓存、地址转换与DRAM系统',
    'ecrts-2022-pcc': '缓存、地址转换与DRAM系统',
    'parma-ditam-2023-adjacent-lstm': '缓存、地址转换与DRAM系统',
    'ecrts-2023-mlddr': '缓存、地址转换与DRAM系统',
    'parma-ditam-2023-montm': 'CPU/GPU处理器与执行构件',
    'parma-ditam-2024-fpga-graph': '专用加速器与可重构/存内计算平台',
    'parma-ditam-2024-zero-copy-vm': '操作系统、内存分配与硬件管理层',
    'parma-ditam-2025-gpu-memalloc': '操作系统、内存分配与硬件管理层',
    'parma-ditam-2025-truefloat-ode': 'EDA工具与电路设计表示',
    'parma-ditam-2025-gpu-reliability': '编译器、语言与中间表示',
    'parma-ditam-2025-hipart': '运行时与调度系统',
    'arxiv-2026-decompresso': '专用加速器与可重构/存内计算平台',
    'arxiv-2026-amisim': '模拟器与仿真平台',
    'arxiv-2026-sbox': '内存保护与资源隔离构件',
    'arxiv-2026-naviq': '模拟器与仿真平台',
    'arxiv-2026-gem5-cimd': '模拟器与仿真平台',
    'arxiv-2025-mass-ladder': '互连、网络接口与数据通路',
    'iiswc-2026-memory-integration': '模拟器与仿真平台',
    'arxiv-2025-chipsim': '模拟器与仿真平台',
    'arxiv-2026-acalsim': '模拟器与仿真平台',
    'arxiv-2026-terapool': 'CPU/GPU处理器与执行构件',
    'arxiv-2025-occamy-offload': '专用加速器与可重构/存内计算平台',
    'arxiv-2024-serverlessllm': '机器学习训练与推理系统',
    'arxiv-2026-hydra': '缓存、地址转换与DRAM系统',
    'arxiv-2025-parallel-gpu': '模拟器与仿真平台',
    'dac-2026-gpower': '模拟器与仿真平台',
    'arxiv-2026-scalesim-tpu': '模拟器与仿真平台',
    'wcet-2023-processor-timing': '模拟器与仿真平台',
    'ecoop-2025-pydrofoil': '模拟器与仿真平台',
    'arxiv-2026-ossim': '模拟器与仿真平台',
    'arxiv-2025-scalesim-v3': '模拟器与仿真平台',
    'arxiv-2020-gem5-20': '模拟器与仿真平台',
    'arxiv-2023-ramulator2': '模拟器与仿真平台',
    'arxiv-2023-obnocs': '互连、网络接口与数据通路',
    'arxiv-2023-dcra': '专用加速器与可重构/存内计算平台',
    'arxiv-2024-chiplet-gym': 'EDA工具与电路设计表示',
    'arxiv-2023-hi-carbon': 'EDA工具与电路设计表示',
    'arxiv-2023-ras-cache': '缓存、地址转换与DRAM系统',
    'arxiv-2025-kis-s': '模拟器与仿真平台',
    'arxiv-2026-uniference': '模拟器与仿真平台',
    'arxiv-2026-itersim': '模拟器与仿真平台',
    'arxiv-2026-hbf-eventlab': '模拟器与仿真平台',
    'arxiv-2025-laser-onn-training': '光学模型训练与逆设计系统',
    'arxiv-2026-pcm': '互连、网络接口与数据通路',
    'arxiv-2026-openrdma': '互连、网络接口与数据通路',
    'arxiv-2022-photofourier': '专用加速器与可重构/存内计算平台',
    'arxiv-2022-optical-sensing': '专用加速器与可重构/存内计算平台',
    'arxiv-2025-straw': '文件、存储与缓存软件',
    'arxiv-2025-sdr-rdma': '互连、网络接口与数据通路',
    'arxiv-2026-beyond-binary': '机器学习训练与推理系统',
    'arxiv-2024-keyformer': '机器学习训练与推理系统',
    'arxiv-2024-blockllm': '机器学习训练与推理系统',
    'arxiv-2024-caraserve': '机器学习训练与推理系统',
    'arxiv-2026-evolving-workloads': '机器学习训练与推理系统',
    'tcad-2025-thermal': 'EDA工具与电路设计表示',
    'grades-nda-2025-gnn-stream': '机器学习训练与推理系统',
    'ispass-2024-muchisim': '模拟器与仿真平台',
    'ispass-2026-gem5-reproducible': '模拟器与仿真平台',
    'iiswc-2026-cxlclustersim': '模拟器与仿真平台',
    'mascots-2025-opencxd': '模拟器与仿真平台',
    'atc-2025-deepserve': '机器学习训练与推理系统',
    'asplos-2026-isamore': '编译器、语言与中间表示',
    'dac-2026-hypas': 'EDA工具与电路设计表示',
    'todaes-2026-redon': '专用加速器与可重构/存内计算平台',
    'isca-2025-assassyn': '编译器、语言与中间表示',
    'asplos-2026-vcxlgen': 'RTL验证、生成与修复工具',
    'taco-2026-looppoint': '模拟器与仿真平台',
    'asplos-2026-pipm': '缓存、地址转换与DRAM系统',
    'arxiv-2023-coaxial': '缓存、地址转换与DRAM系统',
    'asplos-2026-crest': '分布式协议与协调构件',
    'ics-2025-fused3s': '矩阵与张量计算内核',
    'eurosys-2026-ldc': '文件、存储与缓存软件',
    'socc-2025-hmfs': '文件、存储与缓存软件',
    'eurosys-2026-fix': '运行时与调度系统',
    'sosp-2026-xtra': '分布式协议与协调构件',
}


def experimental_links(data):
    manifest = json.loads((ROOT / 'experimental/figures.json').read_text())
    cards = experimental_text(ROOT)
    route_map = experimental_routes(ROOT)
    targets = {}
    for fragment, body in re.findall(r'<a id="([^"]+)"></a>\n## 原图卡：(.*?)(?=<a id=|\Z)', cards, re.S):
        assets = re.findall(r'!\[[^\]]*\]\(../experimental/([^)]*)\)', body)
        for asset in assets:
            assert asset not in targets, asset
            targets[asset] = fragment
    groups = {p['object_group'] for p in data['papers']}
    result = defaultdict(dict)
    for figure in manifest['figures']:
        pid = figure['source_id']
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', pid), pid
        source = manifest['sources'][pid]
        if pid in data['by_id']:
            group = data['by_id'][pid]['object_group']
        else:
            # An experimental-only paper need not occur in the mechanism library.
            assert pid in EXPERIMENTAL_SUPPLEMENTAL_GROUPS, pid
            group = EXPERIMENTAL_SUPPLEMENTAL_GROUPS[pid]
        assert group in groups, group
        assert (ROOT / 'experimental' / figure['asset']).is_file()
        target = targets[figure['asset']]
        row = result[group].setdefault(pid, dict(source=source, links=[]))
        row['links'].append(f"[{figure['figure']}](../{route_map[target]})")
    return result


def design_links(data):
    """Derive selections from actual full cards, not a second curated list."""
    text = combined_text()
    assets = {f['asset']: f for f in data['assets']}
    result = defaultdict(list)
    seen = set()
    for match in re.finditer(r'!\[[^\]]*\]\(../gallery/([^)]*)\)', text):
        asset = match[1]
        assert asset not in seen, asset
        seen.add(asset)
        figure = assets[asset]
        pid = figure['paper_id']
        group = (data['by_id'][pid]['object_group'] if pid in data['by_id']
                 else EXPERIMENTAL_SUPPLEMENTAL_GROUPS[pid])
        fragment = re.findall(r'<a id="([^"]+)"></a>', text[:match.start()])[-1]
        result[group].append((figure, fragment, pid in data['by_id']))
    return result


def anchor(group):
    return 'object-' + group.replace('/', '-').lower()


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
    experiments = experimental_links(data)
    a, b = data['originals'], data['guided']
    lines = ['# 按研究对象找论文和图', '',
             '[返回主页](../README.md) · [完整来源目录](README.md) · [覆盖口径与缺口](../docs/catalog-access-coverage.md)', '',
             'GitHub 原生 Markdown 导航，无需运行 HTML。由 `python -m scripts.build_object_navigation` 生成；分类与具体对象取自 catalog/papers.json，入口复用覆盖报告的数据。', '',
             f"固定样本 {len(data['by_id'])} 个唯一 ID、{len(groups)} 个原始研究对象组：{len(a)} 篇有原图（{len(data['fixed_entries'])} 条），{len(b)} 篇有专门图号导读，重叠 {len(a & b)} 篇，至少一种入口 {len(a | b)} 篇。", '',
             '原图链接在 GitHub 图页直接展示已发布资产；专门导读链接提供原文图号／页码及解读，不等于已收图或全篇完成。样本外补充不进入本页计数。', '',
             '实验原图按精确论文 ID 和版本接入各组下方，图号直达含图片的读法与署名。样本外实验图单列；不计入上方固定样本原图／导读数字，也不收录仅有原文链接的案例。[两轨去重覆盖及同源对读统计](../docs/catalog-access-coverage.md#dual-track-coverage)。', '',
             ]
    designs = design_links(data)
    design_routes = routes()
    lines += ['<a id="design-by-object"></a>', '## 按研究对象直达设计精选', '',
              f"精选 {sum(map(len, designs.values()))} 张既有原图，不是全库 {len(data['assets'])} 条的完整列表，也不新增覆盖。缩略图打开原图页（含来源许可），图号链接进入精选读法；固定样本与样本外逐项标明。", '',
              '| 研究对象／一张精选预览 | 本类全部精选图卡 |', '|---|---|']
    for group in groups:
        rows = designs.get(group, [])
        if not rows:
            continue
        first = rows[0][0]
        preview = (f"[<img src=\"../gallery/{first['asset']}\" alt=\"{cell(first['paper_short'])} F{first['figure_number']}\" width=\"180\">]"
                   f"(../gallery/papers/{first['paper_id']}.md#f{first['figure_number']})")
        links = ' · '.join(
            f"[{cell(f['paper_short'])} F{f['figure_number']}](../{design_routes[target]})（{'固定样本' if fixed else '样本外'}）"
            for f, target, fixed in rows)
        lines.append(f"| **{group}**<br>{preview} | {links} |")
    lines += ['']
    # Direct experimental entry: skip the fixed-sample tables, reuse the same
    # exact-ID groups and image-backed cards rendered below.
    lines += ['<a id="experimental-by-object"></a>', '## 按研究对象直达实验原图', '',
              '只列已发布图片，链接直接进入对应图卡；固定样本与样本外分别计数，不计入上方非实验覆盖。', '',
              '| 研究对象 | 固定样本：篇／图 | 样本外：篇／图 | 第一张真实图卡 |',
              '|---|---|---|---|']
    for group in groups:
        rows = experiments.get(group, {})
        if not rows:
            continue
        fixed = [r for pid, r in rows.items() if pid in data['by_id']]
        extra = [r for pid, r in rows.items() if pid not in data['by_id']]
        first = next(iter(rows.values()))
        lines.append(f"| [{group}](#experimental-{anchor(group)}) | {len(fixed)}／{sum(len(r['links']) for r in fixed)} | {len(extra)}／{sum(len(r['links']) for r in extra)} | {cell(first['source']['title'])} · {first['links'][0]} |")
    lines += ['', '## 全部固定样本与双轨入口', '']
    for group, papers in groups.items():
        suffix = ' · 含实验原图' if group in experiments else ''
        lines.append(f'- [{group}（{len(papers)} 篇）](#{anchor(group)}){suffix}')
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
        if group in experiments:
            lines += ['', f'<a id="experimental-{anchor(group)}"></a>']
        for is_fixed, label in ((True, '固定样本实验原图（独立轨道，不改变覆盖口径）'),
                                (False, '样本外实验原图（不计入固定样本统计）')):
            rows = {pid: row for pid, row in experiments.get(group, {}).items()
                    if (pid in data['by_id']) == is_fixed}
            if not rows:
                continue
            lines += ['', '### ' + label, '',
                      '| 论文与精确版本 | 可直接看实验原图及读法 | 同文机制原图 |',
                      '|---|---|---|']
            for pid, row in rows.items():
                source = row['source']
                links = ' · '.join(row['links'])
                # Derive figure-level links from the same published source version.
                # New mechanism assets become discoverable without another number list.
                mechanisms = same_source_mechanisms(data, pid, source)
                mechanism_links = ' · '.join(
                    f"[F{f['figure_number']}](../gallery/papers/{pid}.md#f{str(f['figure_number']).lower()})"
                    for f in mechanisms)
                mechanism_links = mechanism_links or '未收录同版机制原图'
                lines.append(f"| **{cell(source['title'])}**<br>唯一 ID：`{pid}`<br>{cell(source['version'])} | {links} | {mechanism_links} |")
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
