"""COLLISIONS.md must be the render of the current annotation cards.

The report is generated, so it goes stale silently whenever a card changes. This
test is what makes staleness fail instead of accumulate.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))

import track_collisions as tc

ANN = os.path.join(ROOT, "data", "corpus", "qubitick_annotations.md")
TRACKED = os.path.join(ROOT, "COLLISIONS.md")


class TestCollisions(unittest.TestCase):
    def test_tracked_report_is_current(self):
        cards = open(ANN, encoding="utf-8").read()
        tracked = open(TRACKED, encoding="utf-8").read()
        self.assertEqual(tc.render(cards), tracked,
                         "COLLISIONS.md is stale: run python3 tools/track_collisions.py")

    def test_every_card_is_counted(self):
        cards = open(ANN, encoding="utf-8").read()
        rows = tc.cards(cards)
        self.assertEqual(len(rows), 326)
        self.assertEqual(len({r["id"] for r in rows}), 326, "a card is parsed twice")
        self.assertEqual(sum(1 for r in rows if r["sym"] is None), 6, "six axiom cards")


if __name__ == "__main__":
    unittest.main(verbosity=2)