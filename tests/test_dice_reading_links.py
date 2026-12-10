import re
import unittest
from scripts.build_dice_reading_links import ROOT, render


class DiceReadingLinksTests(unittest.TestCase):
    def test_generated_and_repeatable(self):
        text = (ROOT / 'gallery/papers/isca-2026-dicephy.md').read_text()
        self.assertEqual(render(text), text)
        self.assertEqual(render(render(text)), text)
        self.assertNotIn('108 B', text.split('## 图号导航')[0])
        for number in (6, 11):
            self.assertEqual(text.count(f'<!-- dice-reading-f{number}:start -->'), 1)
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if target.startswith('#'):
                self.assertIn('## ' + target[1:].upper() + '\n', text)
