"""Build the experimental landing page using the same short-page routing as design."""
import argparse
import json
import re
from pathlib import Path
from scripts.reading_navigation import page_routes, combine_pages, verify_routes

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTAL_FILES = tuple('docs/experimental-' + name + '.md' for name in (
    'browse', 'browse-sensitivity', 'browse-analysis', 'browse-analysis-continued', 'browse-cost', 'browse-sensitivity-continued', 'browse-cost-continued', 'browse-time-validation-continued', 'browse-sensitivity-continued-2', 'selection', 'selection-examples', 'selection-examples-continued', 'selection-examples-continued-2', 'time', 'validation', 'sensitivity', 'components', 'cost', 'sensitivity-continued', 'sensitivity-reliability', 'cost-continued', 'components-continued', 'tradeoffs', 'system-performance', 'system-performance-continued', 'simulator-validation', 'network-interconnect', 'specialized-performance', 'specialized-performance-continued', 'inference-serving', 'inference-serving-continued', 'inference-serving-continued-2', 'distributed-verification', 'hpc-energy', 'memory-arbitration', 'cache-coherence', 'memory-placement', 'memory-distributions', 'thermal-management', 'fpga-graph', 'vm-migration', 'gpu-memalloc', 'hls-precision', 'gpu-reliability', 'gpu-scheduling', 'simulator-profiling', 'fpga-orchestration', 'network-transport-validation', 'rtl-scaling', 'sources'))
TITLES = ('缩略图：时间与验证', '缩略图：参数、规模与负载', '缩略图：分解、消融', '缩略图：分解、消融（续）', '缩略图：性能、成本', '缩略图：参数、规模与负载（续）', '缩略图：性能、成本（续）', '缩略图：时间与验证（续）', '缩略图：参数、规模与负载（第三册）', '选图矩阵与对读练习', '选图矩阵：更多原图范例', '选图矩阵：更多原图范例（续）', '选图矩阵：更多原图范例（第三册）', '时间序列', '预测、验证与工作量',
          '参数、规模与负载扫描', '分解、消融与内部指标', '性能、成本与多指标', '参数、规模与负载扫描（续）', '可靠性与噪声扫描', '性能、成本与多指标（续）', '分解、消融与内部指标（续）', '参数、性能与资源取舍', '系统性能、通信与硬件开销', '系统性能、通信与硬件开销（续）', 'LLM推理仿真与多层验证', '互连、通信与能耗取舍', '专用硬件、封装与系统性能', '专用硬件、封装与系统性能（续）', '推理服务与质量—成本取舍', '推理服务与质量—成本取舍（续）', '推理服务与质量—成本取舍（第三册）', '分布式系统验证与性能', 'HPC 实机性能、功率与能效', '内存仲裁、预取与延迟预算', '缓存一致性：仲裁分析界、逐核观测与性能', '异构内存放置：预测、命中与能耗', '访存分布与概率式实时约束', '热管理、目标功耗模型与任务耗时', '图计算加速：单卡实测、集群预测与分区失衡', '虚拟机迁移：客户机性能与宿主机开销', 'GPU内存分配：API、kernel与数据移动', 'HLS定制精度：数值正确性与综合QoR', 'GPU编译与可靠性：结果比例及离散点', 'GPU调度、资源分配与闭环控制', '仿真器事件计数、时间分箱与性能诊断', 'FPGA部分重配置与运行时调度', '数据中心传输协议：负载、拓扑、机制与敏感性验证', '并行 RTL 仿真：宿主开销、强弱扩展与成本', '仅原文链接的实验读法')
GROUPS = (
    ('time', '时间序列', 'experimental-browse.md', 'browse-time'),
    ('validation', '预测、验证与工作量', 'experimental-browse.md', 'browse-validation'),
    ('sensitivity', '参数、规模与负载扫描', 'experimental-browse-sensitivity.md', 'browse-sensitivity-cards'),
    ('components', '分解、消融与内部指标', 'experimental-browse-analysis.md', 'browse-components-cards'),
    ('cost', '性能、成本与多指标', 'experimental-browse-cost.md', 'browse-cost-cards'),
)
MAX_PAGE_BYTES = 100 * 1024


def routes(root=ROOT):
    return page_routes(root, EXPERIMENTAL_FILES)


def combined_text(root=ROOT):
    return combine_pages(root, EXPERIMENTAL_FILES)


def check_routes():
    return verify_routes(ROOT, EXPERIMENTAL_FILES, 'docs/experimental-figures.md',
                         'scripts/experimental_legacy_anchors.json', legacy_only=True)


def render():
    manifest = json.loads((ROOT / 'experimental/figures.json').read_text())
    count = len(manifest['figures'])
    papers = len({f['source_id'] for f in manifest['figures']})
    text = combined_text()
    sources = len(re.findall(r'^## \d+\.', text, re.M))
    lines = ['# 实验数据图：什么数据用什么图？', '',
             '[首页](../README.md) · [设计图鉴](design-figures.md) · [按论文与研究对象找图](../catalog/by-object.md#experimental-by-object) · [来源与署名](../experimental/README.md)', '',
             f'当前展示 **{count} 张实验原图（{papers} 篇论文）**，另保留 **{sources} 类原文链接练习**。实验、非实验与固定样本覆盖分别统计；仅链接不计原图。各分册保留完整图、设置、读法和署名入口。', '',
             '## 先看图，再选数据问题', '',
             '| 数据问题 | 一张原图预览 |', '|---|---|']
    for key, title, page, anchor in GROUPS:
        section = text.split(f'<a id="{anchor}"></a>')[1].split('<a id=')[0]
        image = re.search(r'<img src="([^"]+)" alt="([^"]+)" width="\d+">', section)
        assert image, key
        target = page + '#' + anchor
        lines.append(f'| [{title}]({target}) | [<img src="{image[1]}" alt="{image[2]}" width="240">]({target}) |')
    lines += ['', '## 完整选读', '']
    for name, title in zip(EXPERIMENTAL_FILES, TITLES):
        count = len(re.findall(r'!\[', (ROOT / name).read_text()))
        suffix = f'：{count} 张完整原图。' if count else '。'
        lines.append(f'- [{title}]({Path(name).name}){suffix}')
    lines += ['', '## 旧链接兼容入口', '',
              '保留已发布的原书签；点击链接进入分册。新增图卡直接链接至分册，不再扩张此兼容区。GitHub Markdown 不执行自动重定向。', '']
    legacy = set(json.loads((ROOT / 'scripts/experimental_legacy_anchors.json').read_text()))
    for anchor, target in routes().items():
        if anchor not in legacy:
            continue
        lines += [f'<a id="{anchor}"></a>', f'[{anchor}]({target.removeprefix("docs/")})', '']
    return '\n'.join(lines).rstrip() + '\n'


def build(check=False):
    outputs = {'docs/experimental-figures.md': render(),
               'docs/experimental-routes.json': json.dumps(routes(), ensure_ascii=False, indent=2) + '\n'}
    for name in EXPERIMENTAL_FILES:
        assert (ROOT / name).stat().st_size < MAX_PAGE_BYTES, name
    assert len(outputs['docs/experimental-figures.md'].encode()) < MAX_PAGE_BYTES
    for name, value in outputs.items():
        path = ROOT / name
        if check:
            assert path.read_text() == value, f'Regenerate {name}'
        else:
            path.write_text(value)
    check_routes()
    print('Experimental navigation: routes and legacy anchors current; every reading page <100 KiB.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
