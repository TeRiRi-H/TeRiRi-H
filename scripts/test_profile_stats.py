import tempfile
import unittest
from collections import Counter
from datetime import date
from pathlib import Path
from unittest.mock import patch

import profile_stats as profile


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.stats = profile.Stats(
            date(2026, 12, 25), Counter(dict(zip(profile.REPOS, (28, 7, 1)))),
            Counter(), Counter({"teriri-h": 28, "peer": 20}), 28)

    def test_window_and_ranking(self):
        self.assertEqual(self.stats.start, date(2026, 11, 26))
        self.assertEqual(self.stats.rank, 1)
        self.stats.commits["peer"] = 28
        self.assertEqual(self.stats.rank_text, "并列第 1 名")
        self.stats.commits["peer"] = 29
        self.assertEqual(self.stats.rank, 2)
        for mobile in (True, False):
            svg = profile.card(self.stats, mobile)
            self.assertIn(">#2<", svg)
            self.assertIn(">历史最佳 #1<", svg)
        self.assertIn("历史最佳 #1", profile.section(self.stats))

    def test_no_activity_keeps_record(self):
        self.stats.commits.clear()
        self.stats.plugin_prs = 0
        self.assertIsNone(self.stats.rank)
        self.assertIn("暂无排名", profile.section(self.stats))
        svg = profile.card(self.stats, True)
        self.assertIn(">历史最佳 #1<", svg)
        self.assertNotIn(">#1<", svg)
        self.assertIn('cy="166.0"', svg)

    @patch("profile_stats.api")
    def test_bad_search_pages(self, api):
        for incomplete in (True, False):
            api.return_value = dict(incomplete_results=incomplete, total_count=1, items=[])
            with self.assertRaises(ValueError):
                profile.merged_prs(self.stats.start, self.stats.end)

    @patch("profile_stats.api")
    def test_commit_pagination(self, api):
        rows = [dict(sha=str(i), author={"login": "TeRiRi-H"},
                     commit={"committer": {"date": "2026-12-25T08:40:00Z"}})
                for i in range(101)]
        api.side_effect = [rows[:100], rows[100:]]
        counts = profile.commit_counts(self.stats.start, self.stats.end)
        self.assertEqual(counts["teriri-h"], 101)
        api.side_effect = [rows[:100], rows[:1]]
        with self.assertRaises(ValueError):
            profile.commit_counts(self.stats.start, self.stats.end)

    def test_update_is_bounded_and_repeatable(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "assets").mkdir()
            readme = root / "README.md"
            readme.write_text("intro", encoding="utf-8")
            with self.assertRaises(ValueError):
                profile.update(self.stats, root)
            self.assertFalse(list((root / "assets").iterdir()))
            readme.write_text(f"intro{profile.BEGIN}old{profile.END}other", encoding="utf-8")
            profile.update(self.stats, root)
            before = readme.read_bytes()
            self.assertTrue(before.startswith(b"intro") and before.endswith(b"other"))
            profile.update(self.stats, root)
            self.assertEqual(before, readme.read_bytes())
