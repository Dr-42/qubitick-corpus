"""The annotation layer's one structural invariant.

Card prose runs from a card marker to the next one, and `store.read_annotations`
stops it at a line beginning with `---`. So a `## sec — ...` heading with no
`---` in front of it does not stay a heading: the previous card's prose swallows
it, and it prints inside the card, in the PDF.

The invariant is therefore: every `## ` heading in the annotations file is
preceded by a `---` line (blank lines between them are fine).
"""

import os
import re
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANN = os.path.join(HERE, "data/corpus/qubitick_annotations.md")


class TestAnnotationStructure(unittest.TestCase):
    def setUp(self):
        with open(ANN, encoding="utf-8") as fh:
            self.lines = [l.rstrip("\n") for l in fh]

    def test_every_section_heading_has_a_separator(self):
        bad = []
        for i, line in enumerate(self.lines):
            if not line.startswith("## "):
                continue
            j = i - 1
            while j >= 0 and not self.lines[j].strip():
                j -= 1
            if j < 0 or self.lines[j].strip() != "---":
                bad.append(f"line {i + 1}: {line[:60]}")
        self.assertEqual(bad, [], "heading with no --- before it")

    def test_no_card_swallows_a_heading(self):
        from qcorpus.store import read_annotations
        ann = read_annotations(ANN)
        self.assertTrue(ann, "no cards read")
        bad = [k for k, v in ann.items() if "## " in v[2]]
        self.assertEqual(bad, [], "card prose runs through a section heading")

    def test_card_ids_are_unique(self):
        ids = re.findall(r"^\*\*([ADTM]\.(?:[A-Z]{2}\.)?\d+\.\d+)\*\*", "\n".join(self.lines), re.M)
        dupes = {i for i in ids if ids.count(i) > 1}
        self.assertEqual(dupes, set(), "duplicate cards")


if __name__ == "__main__":
    unittest.main(verbosity=2)