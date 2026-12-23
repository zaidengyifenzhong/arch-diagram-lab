import re
import json
import unittest
import tempfile
from unittest.mock import patch
from copy import deepcopy
from pathlib import Path
from scripts.build_object_navigation import ROOT, render, anchor, SUPPLEMENTAL_LINKS, experimental_links, design_links
from scripts.report_catalog_access import load_access
from scripts.build_design_navigation import routes
from scripts.build_experimental_navigation import EXPERIMENTAL_FILES, routes as experimental_routes


class ObjectNavigationTests(unittest.TestCase):
    def test_generated_and_complete(self):
        text = render()
        self.assertEqual((ROOT / 'catalog/by-object.md').read_text(), text)
        data = load_access()
        ids = re.findall(r'<br>`([^`]+)`', text)
        self.assertEqual(len(ids), 100)
        self.assertEqual(set(ids), set(data['by_id']))
        groups = {p['object_group'] for p in data['papers']}
        self.assertEqual(len(groups), 19)
        for group in groups:
            self.assertEqual(text.count(f'id="{anchor(group)}"'), 1)
        a, b = data['originals'], data['guided']
        self.assertEqual((len(a), len(b), len(a & b), len(a | b), len(data['fixed_entries'])), (39, 64, 5, 98, 183))
        sim = {p['paper_id'] for p in data['papers'] if p['object_group'] == '模拟器与仿真平台'}
        self.assertEqual((len(sim), len(sim & a), len(sim & b), len(sim & a & b), len(sim & (a | b))), (12, 5, 12, 5, 12))
        self.assertEqual(sum(f['paper_id'] in sim for f in data['fixed_entries']), 29)
        dice = next(pid for pid in sim if 'dice' in pid)
        self.assertIn(dice, a)
        self.assertIn(dice, b)
        self.assertEqual(data['missing'], {'dac-2025-chord', 'isca-2026-dejavu'})

    def test_object_fragment_matches_github_case(self):
        rendered = render()
        for fragment in re.findall(r'\]\(#((?:experimental-)?object-[^)]+)\)', rendered):
            self.assertEqual(fragment, fragment.lower())
        self.assertIn('](#experimental-object-缓存、地址转换与dram系统)', rendered)

    def test_relative_links_and_anchors(self):
        for target in re.findall(r'\]\(([^)]+)\)', render()):
            if '://' in target:
                continue
            name, _, fragment = target.partition('#')
            path = ROOT / 'catalog' / (name or 'by-object.md')
            self.assertTrue(path.is_file(), target)
            if fragment:
                text = path.read_text()
                headings = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+ (.+)$', text, re.M)]
                self.assertTrue(fragment in headings or f'id="{fragment}"' in text, target)

    def test_supplemental_links_stay_outside_fixed_rows(self):
        data = load_access()
        text = render()
        self.assertEqual(text.count('### 样本外原图（不计入固定样本统计）'), 3)
        selected = {pid for papers in SUPPLEMENTAL_LINKS.values() for pid in papers}
        self.assertEqual(selected, {'ics-2025-fused3s', 'socc-2025-hmfs', 'eurosys-2026-ldc', 'taco-2026-looppoint'})
        self.assertTrue(selected <= data['supplemental_ids'])
        self.assertFalse(selected & data['by_id'].keys())
        # These four supplemental paper entries enumerate their published
        # mechanism figures; additions must not vanish from the direct entry.
        for papers in SUPPLEMENTAL_LINKS.values():
            for pid, numbers in papers.items():
                self.assertEqual(set(numbers), {
                    f['figure_number'] for f in data['assets']
                    if f['paper_id'] == pid}, pid)
        for group, papers in SUPPLEMENTAL_LINKS.items():
            section = text.split(f'## {group}\n', 1)[1].split('\n## ', 1)[0]
            for pid, figures in papers.items():
                for number in figures:
                    self.assertIn(f'../gallery/papers/{pid}.md#f{number}', section)

    def test_experiments_use_published_exact_ids_and_versions(self):
        data = load_access()
        manifest = json.loads((ROOT / 'experimental/figures.json').read_text())
        indexed = experimental_links(data)
        rows = {pid: row for group in indexed.values() for pid, row in group.items()}
        self.assertEqual(set(rows), {f['source_id'] for f in manifest['figures']})
        self.assertEqual(sum(len(row['links']) for row in rows.values()), len(manifest['figures']))
        self.assertFalse(set(rows) & data['by_id'].keys())
        text = render()
        self.assertEqual(text.count('### 样本外实验原图（不计入固定样本统计）'), len(indexed))
        for group, papers in indexed.items():
            section = text.split(f'## {group}\n', 1)[1].split('\n## ', 1)[0]
            for pid, row in papers.items():
                self.assertIn(row['source']['version'], section)
                self.assertIn(f'唯一 ID：`{pid}`', section)
                for link in row['links']:
                    self.assertIn(link, section)
                table_row = next(line for line in section.splitlines()
                                 if f'唯一 ID：`{pid}`' in line)
                mechanism_cell = table_row.split(' | ')[-1].removesuffix(' |')
                expected = {
                    f"../gallery/papers/{pid}.md#f{str(f['figure_number']).lower()}"
                    for f in data['assets']
                    if f['paper_id'] == pid and f['source_url'] == row['source']['url']}
                self.assertTrue(expected)
                actual = set(re.findall(r'\]\(([^)]+)\)', mechanism_cell))
                self.assertEqual(actual, expected)

    def test_direct_experimental_group_navigation(self):
        data = load_access()
        groups = experimental_links(data)
        text = render()
        top = text.split('<a id="experimental-by-object"></a>')[1].split('## 全部固定样本与双轨入口')[0]
        self.assertEqual(top.count('](#experimental-object-'), len(groups))
        total = 0
        for group, rows in groups.items():
            target = 'experimental-' + anchor(group)
            self.assertEqual(text.count(f'id="{target}"'), 1)
            section = text.split(f'<a id="{target}"></a>')[1].split('\n## ', 1)[0]
            for row in rows.values():
                for link in row['links']:
                    self.assertIn(link, section)
            fixed = [r for pid, r in rows.items() if pid in data['by_id']]
            extra = [r for pid, r in rows.items() if pid not in data['by_id']]
            counts = f"| {len(fixed)}／{sum(len(r['links']) for r in fixed)} | {len(extra)}／{sum(len(r['links']) for r in extra)} |"
            line = next(line for line in top.splitlines() if f'](#{target})' in line)
            self.assertIn(counts, line)
            total += sum(len(row['links']) for row in rows.values())
        manifest = json.loads((ROOT / 'experimental/figures.json').read_text())
        self.assertEqual(total, len(manifest['figures']))


class DesignSelectionTests(unittest.TestCase):
    def test_selection_exactly_matches_cards(self):
        data = load_access()
        groups = design_links(data)
        rows = [row for group in groups.values() for row in group]
        self.assertTrue(any(f['paper_id'] == 'micro-2025-atr' and f['figure_number'] == 3 and fixed
                            for f, _, fixed in groups['CPU/GPU处理器与执行构件']))
        self.assertTrue(any(f['paper_id'] == 'micro-2025-streamtensor' and f['figure_number'] == 5 and fixed
                            for f, _, fixed in groups['编译器、语言与中间表示']))
        self.assertTrue(any(f['paper_id'] == 'micro-2025-netsparse' and f['figure_number'] == 4 and fixed
                            for f, _, fixed in groups['互连、网络接口与数据通路']))
        self.assertTrue(any(f['paper_id'] == 'dac-2026-trace' and f['figure_number'] == 2 and fixed
                            for f, _, fixed in groups['EDA工具与电路设计表示']))
        self.assertTrue(any(f['paper_id'] == 'asplos-2026-naylor' and f['figure_number'] == 8 and fixed
                            for f, _, fixed in groups['内存保护与资源隔离构件']))
        self.assertTrue(any(f['paper_id'] == 'asplos-2026-cxlmodel' and f['figure_number'] == 1 and fixed
                            for f, _, fixed in groups['并发与故障语义模型']))
        self.assertTrue(any(f['paper_id'] == 'dac-2026-sandwich' and f['figure_number'] == 5 and fixed
                            for f, _, fixed in groups['机器学习训练与推理系统']))
        self.assertTrue(any(f['paper_id'] == 'ipdps2026-uctrace' and f['figure_number'] == 2 and fixed
                            for f, _, fixed in groups['程序与网络分析、测试、追踪工具']))
        self.assertTrue(any(f['paper_id'] == 'isca-2025-assassyn' and f['figure_number'] == 2 and not fixed for f, _, fixed in rows))
        self.assertTrue(any(f['paper_id'] == 'eurosys-2026-fix' and f['figure_number'] == 4 and not fixed for f, _, fixed in rows))
        self.assertEqual(len(rows), 145)
        self.assertEqual(len({f['id'] for f, _, _ in rows}), 145)
        rendered = render().split('<a id="design-by-object"></a>')[1].split('<a id="experimental-by-object"></a>')[0]
        self.assertEqual(rendered.count('<img '), len(groups))
        for f, target, fixed in rows:
            self.assertIn(f"{f['paper_short']} F{f['figure_number']}](../{routes()[target]})", rendered)
            self.assertEqual(fixed, f['paper_id'] in data['by_id'])
            self.assertIn(f'id="{target}"', (ROOT / 'docs/design-figures.md').read_text())


class IndependentExperimentalNavigationTests(unittest.TestCase):
    """Fixtures never enter the published manifests or asset directories."""

    def fixture_render(self, *, standalone=False, different_source=False, group=None):
        import scripts.build_object_navigation as nav
        data = load_access()
        designs = design_links(data)
        manifest = json.loads((ROOT / 'experimental/figures.json').read_text())
        pid = 'asplos-2026-pipm'
        source = deepcopy(manifest['sources'][pid])
        figure = deepcopy(next(f for f in manifest['figures'] if f['source_id'] == pid))
        if standalone:
            pid = 'test-2026-independent'
            figure['source_id'] = pid
        if different_source:
            source['url'] = 'https://example.org/another-exact-version.pdf'
        manifest = dict(sources={pid: source}, figures=[figure])
        mapping = dict(nav.EXPERIMENTAL_SUPPLEMENTAL_GROUPS)
        mapping[pid] = group or '缓存、地址转换与DRAM系统'
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'experimental').mkdir()
            (root / 'experimental/assets').symlink_to(ROOT / 'experimental/assets', target_is_directory=True)
            (root / 'experimental/figures.json').write_text(json.dumps(manifest))
            (root / 'docs').mkdir()
            for name in EXPERIMENTAL_FILES:
                (root / name).write_text((ROOT / name).read_text())
            with patch.object(nav, 'ROOT', root), patch.object(nav, 'load_access', return_value=data), patch.object(nav, 'design_links', return_value=designs), patch.object(nav, 'EXPERIMENTAL_SUPPLEMENTAL_GROUPS', mapping):
                text = nav.render()
        return next(line for line in text.splitlines() if f'唯一 ID：`{pid}`' in line)

    def test_standalone_experiment_without_mechanism(self):
        row = self.fixture_render(standalone=True)
        self.assertIn('../' + experimental_routes()['pipm-f15'], row)
        self.assertIn('未收录同版机制原图', row)
        self.assertNotIn('../gallery/papers/', row)

    def test_same_id_different_source_does_not_link(self):
        row = self.fixture_render(different_source=True)
        self.assertIn('未收录同版机制原图', row)
        self.assertNotIn('../gallery/papers/', row)

    def test_same_id_and_source_still_link(self):
        row = self.fixture_render()
        self.assertIn('../gallery/papers/asplos-2026-pipm.md#f6', row)
        self.assertNotIn('未收录同版机制原图', row)

    def test_unknown_object_rejected(self):
        with self.assertRaises(AssertionError):
            self.fixture_render(standalone=True, group='unknown-object')

    def test_published_index_unchanged(self):
        self.assertEqual(render(), (ROOT / 'catalog/by-object.md').read_text())
