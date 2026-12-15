import unittest
from scripts.check_reading_tracks import check


class ReadingTracksTests(unittest.TestCase):
    def test_entry_links_and_asset_boundaries(self):
        check()
