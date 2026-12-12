"""Tests for word_stats.count_text."""

import unittest

from word_stats import count_text


class CountTextTests(unittest.TestCase):
    def test_counts_words_lines_and_characters(self):
        text = "alpha beta\ngamma\n"
        counts = count_text(text)
        self.assertEqual(counts["words"], 3)
        self.assertEqual(counts["lines"], 2)
        self.assertEqual(counts["characters"], len(text))

    def test_empty_text(self):
        counts = count_text("")
        self.assertEqual(counts, {"characters": 0, "words": 0, "lines": 0})


if __name__ == "__main__":
    unittest.main()
