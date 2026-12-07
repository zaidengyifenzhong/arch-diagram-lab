import re
import unittest
from pathlib import Path
from scripts.build_object_navigation import ROOT, render, anchor
from scripts.report_catalog_access import load_access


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
        self.assertEqual((len(a), len(b), len(a & b), len(a | b), len(data['fixed_entries'])), (39, 63, 4, 98, 183))
        sim = {p['paper_id'] for p in data['papers'] if p['object_group'] == '模拟器与仿真平台'}
        self.assertEqual((len(sim), len(sim & a), len(sim & b), len(sim & a & b), len(sim & (a | b))), (12, 5, 11, 4, 12))
        self.assertEqual(sum(f['paper_id'] in sim for f in data['fixed_entries']), 29)
        dice = next(pid for pid in sim if 'dice' in pid)
        self.assertIn(dice, a)
        self.assertNotIn(dice, b)
        self.assertEqual(data['missing'], {'dac-2025-chord', 'isca-2026-dejavu'})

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
