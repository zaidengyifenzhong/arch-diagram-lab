"""Build the short design landing page and stable routes from editable chapter pages.

Edit the browse/chapter Markdown, then run this module and build_object_navigation.
Never maintain a second copy of the full cards in the landing page.
"""
import argparse
import json
import re
from pathlib import Path
from scripts.reading_navigation import page_routes, combine_pages, verify_routes

ROOT = Path(__file__).resolve().parents[1]
DESIGN_FILES = (
    'docs/design-browse.md',
    'docs/design-browse-structure-continued.md',
    'docs/design-browse-state-continued.md',
    'docs/design-browse-runtime-continued.md',
    'docs/design-browse-runtime.md',
    'docs/design-systems.md',
    'docs/design-systems-continued.md',
    'docs/design-systems-continued-2.md',
    'docs/design-systems-continued-3.md',
    'docs/design-systems-continued-4.md',
    'docs/design-organization.md',
    'docs/design-execution.md',
    'docs/design-specialized.md',
    'docs/design-specialized-continued.md',
    'docs/design-data-paths.md',
    'docs/design-simulators.md',
)
TITLES = ('硬件、资源与数据流缩略图', '硬件资源与系统边界缩略图（续）', '协议与状态缩略图（续）', '软件与仿真缩略图（续）', '软件、协议与仿真缩略图', '系统边界、协议与资源表示', '系统边界、协议与资源表示（续）', '系统边界、协议与资源表示（第三册）', '系统边界、协议与资源表示（第四册）', '系统边界、协议与资源表示（第五册）',
          '硬件组织、接口与工作划分', '执行、表示与工具流程',
          '数据域、专用系统与验证', '数据域、专用系统与验证（续）', '数据表示、存储层次与处理路径', '仿真框架、目标模型与执行平台')
GROUPS = ('browse-hardware-tool', 'browse-structure', 'browse-flow',
          'browse-software-cards', 'browse-state-cards', 'browse-simulation-cards')
GROUP_TITLES = ('硬件还是工具', '资源与系统边界', '数据流与任务映射',
                '软件接口与运行时', '协议与状态表示', '仿真与执行工作流')
MAX_PAGE_BYTES = 100 * 1024


def routes():
    return page_routes(ROOT, DESIGN_FILES)


def combined_text():
    return combine_pages(ROOT, DESIGN_FILES)


def render():
    mapping = routes()
    legacy = json.loads((ROOT / 'scripts/design_legacy_anchors.json').read_text())
    assert set(legacy) <= mapping.keys(), 'A legacy design anchor was removed'
    text = combined_text()
    cards = len(re.findall(r'!\[', text))
    cases = len(re.findall(r'^## \d+\.', text, re.M))
    lines = ['# 架构与机制图：怎样把系统讲清楚？', '',
             '[首页](../README.md) · [实验数据图](experimental-figures.md) · [按研究对象找图](../catalog/by-object.md#design-by-object)', '',
             f'精选 **{cases} 个案例、{cards} 张原图卡**，复用非实验图库已发布资产，不增加原图或固定样本覆盖。各页保留完整图片、读法、精确版本与署名许可。', '',
             '## 先按问题看图', '',
             '点击预览进入对应缩略图组，再沿“读法”进入完整案例。', '',
             '| 问题入口 | 一张原图预览 |', '|---|---|']
    browse = re.sub(r'<a id="[^"]+"></a><!-- legacy heading -->\n', '', combine_pages(ROOT, DESIGN_FILES[:5]))
    for group, title in zip(GROUPS, GROUP_TITLES):
        section = browse.split(f'<a id="{group}"></a>')[1].split('<a id=')[0]
        image = re.search(r'<img src="([^"]+)" alt="([^"]+)" width="\d+">', section)
        assert image, group
        target = mapping[group].removeprefix('docs/')
        lines.append(f'| [{title}]({target}) | [<img src="{image[1]}" alt="{image[2]}" width="240">]({target}) |')
    lines += ['', '## 完整案例分册', '']
    for name, title in zip(DESIGN_FILES[5:], TITLES[5:]):
        count = len(re.findall(r'!\[', (ROOT / name).read_text()))
        lines.append(f'- [{title}]({Path(name).name})：{count} 张完整原图卡。')
    lines += ['', '[硬件、资源与数据流缩略图](design-browse.md) · [硬件资源与系统边界（续）](design-browse-structure-continued.md) · [软件、协议与仿真缩略图及按名称导航](design-browse-runtime.md) · [软件与仿真（续）](design-browse-runtime-continued.md) · [协议状态（续）](design-browse-state-continued.md) · [读图练习](exercises.md)', '',
              '[单列技术资料：CloudSim Plus 工具模块／模拟对象对读](../technical/README.md#cloudsimplus-f1)（作者白皮书原图；不计论文图库或设计精选）', '',
              '## 旧链接兼容入口', '',
              '既有书签仍定位到下面的原 ID；点击对应链接进入新页。GitHub Markdown 不执行自动重定向。', '']
    for anchor, target in mapping.items():
        # Explicit IDs also preserve the original automatically generated heading fragments.
        lines += [f'<a id="{anchor}"></a>', f'[{anchor}]({target.removeprefix("docs/")})', '']
    return '\n'.join(lines).rstrip() + '\n'


def check_routes():
    return verify_routes(ROOT, DESIGN_FILES, 'docs/design-figures.md',
                         'scripts/design_legacy_anchors.json')


def build(check=False):
    outputs = {'docs/design-figures.md': render(),
               'docs/design-routes.json': json.dumps(routes(), ensure_ascii=False, indent=2) + '\n'}
    for name in DESIGN_FILES:
        assert (ROOT / name).stat().st_size < MAX_PAGE_BYTES, name
    assert len(outputs['docs/design-figures.md'].encode()) < MAX_PAGE_BYTES
    for name, value in outputs.items():
        path = ROOT / name
        if check:
            assert path.read_text() == value, f'Regenerate {name}'
        else:
            path.write_text(value)
    check_routes()
    print('Design navigation: routes and legacy anchors current; every reading page <100 KiB.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
