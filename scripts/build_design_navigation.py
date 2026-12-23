"""Build the short design landing page and stable routes from editable chapter pages.

Edit the browse/chapter Markdown, then run this module and build_object_navigation.
Never maintain a second copy of the full cards in the landing page.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESIGN_FILES = (
    'docs/design-browse.md',
    'docs/design-systems.md',
    'docs/design-organization.md',
    'docs/design-execution.md',
    'docs/design-specialized.md',
)
TITLES = ('按问题浏览全部精选', '系统边界、协议与资源表示',
          '硬件组织、接口与工作划分', '执行、表示与工具流程',
          '数据域、专用系统与验证')
GROUPS = ('browse-hardware-tool', 'browse-structure', 'browse-flow',
          'browse-software', 'browse-state', 'browse-simulation')
GROUP_TITLES = ('硬件还是工具', '资源与系统边界', '数据流与任务映射',
                '软件接口与运行时', '协议与状态表示', '仿真与执行工作流')
MAX_PAGE_BYTES = 100 * 1024


def routes():
    result = {}
    for name in DESIGN_FILES:
        text = (ROOT / name).read_text()
        for anchor in re.findall(r'<a id="([^"]+)"></a>', text):
            assert anchor not in result, f'Duplicate design anchor: {anchor}'
            result[anchor] = name + '#' + anchor
    return result


def combined_text():
    """Virtual old document for card counting and existing group checks only."""
    text = '\n'.join((ROOT / name).read_text() for name in DESIGN_FILES)
    text = re.sub(r'<a id="[^"]+"></a><!-- legacy heading -->\n', '', text)
    for name in DESIGN_FILES:
        text = text.replace('](' + Path(name).name + '#', '](#')
    return text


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
    browse = re.sub(r'<a id="[^"]+"></a><!-- legacy heading -->\n', '', (ROOT / DESIGN_FILES[0]).read_text())
    for group, title in zip(GROUPS, GROUP_TITLES):
        section = browse.split(f'<a id="{group}"></a>')[1].split('<a id=')[0]
        image = re.search(r'<img src="([^"]+)" alt="([^"]+)" width="\d+">', section)
        assert image, group
        target = 'design-browse.md#' + group
        lines.append(f'| [{title}]({target}) | [<img src="{image[1]}" alt="{image[2]}" width="240">]({target}) |')
    lines += ['', '## 完整案例分册', '']
    for name, title in zip(DESIGN_FILES[1:], TITLES[1:]):
        count = len(re.findall(r'!\[', (ROOT / name).read_text()))
        lines.append(f'- [{title}]({Path(name).name})：{count} 张完整原图卡。')
    lines += ['', '[全部缩略图与按名称导航](design-browse.md) · [读图练习](exercises.md)', '',
              '## 旧链接兼容入口', '',
              '既有书签仍定位到下面的原 ID；点击对应链接进入新页。GitHub Markdown 不执行自动重定向。', '']
    for anchor, target in mapping.items():
        # Explicit IDs also preserve the original automatically generated heading fragments.
        lines += [f'<a id="{anchor}"></a>', f'[{anchor}]({target.removeprefix("docs/")})', '']
    return '\n'.join(lines).rstrip() + '\n'


def check_routes():
    """Check every legacy route and every repository Markdown link into the split guide."""
    mapping = routes()
    legacy = json.loads((ROOT / 'scripts/design_legacy_anchors.json').read_text())
    assert set(legacy) <= mapping.keys()
    landing = (ROOT / 'docs/design-figures.md').read_text()
    for anchor, target in mapping.items():
        path, fragment = target.split('#', 1)
        assert f'id="{fragment}"' in (ROOT / path).read_text()
        assert f'<a id="{anchor}"></a>' in landing
        assert '](' + target.removeprefix('docs/') + ')' in landing
    destinations = {(ROOT / name).resolve() for name in (*DESIGN_FILES, 'docs/design-figures.md')}
    checked = 0
    for path in ROOT.rglob('*.md'):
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
