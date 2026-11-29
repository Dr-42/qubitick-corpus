"""A header's symbol list is well formed, so a declaration cannot vanish silently.

`D.QB.1.1` once read `[[g_{\\mu\\nu},\\Upsilon,\\mathfrak{h},\\mathfrak{h}_0,\\Omega,N_i]]`
-- one bracket too many. Nothing failed: the split is at commas outside braces, so
the list became `[g_{\\mu\\nu}` and `N_i]`, neither of which is a symbol any block
writes, and six declarations left the graph with no diff to show for it. The metric,
the tick scale, the lapse and the shift simply stopped being declared, and every
block that uses them drew no edge.

These tests hold the shape of the list rather than its contents: the entries, the
braces inside an entry, and the fact that a bracket never survives outside a brace
group. `\\mathfrak{m}_{[2]}` is legal because its bracket sits inside braces; a
bracket at the top level of an entry is a stray from the list itself.

The count is not pinned. A corpus that grows changes it, and the point here is the
shape, which does not depend on how many blocks there are.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)

from qcorpus import symbols
from qcorpus.corpus import parse

SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")


def strip_groups(entry):
    """The entry with every brace group removed, so its top level is visible."""
    out, depth = [], 0
    for ch in entry:
        if ch == "{":
            depth += 1
            continue
        if ch == "}":
            depth -= 1
            continue
        if depth == 0:
            out.append(ch)
    return "".join(out)


class TestHeaderShape(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(SRC, encoding="utf-8") as f:
            cls.blocks = parse(f.read())

    def test_every_block_declares_at_least_one_symbol(self):
        for b in self.blocks:
            self.assertTrue(symbols.declared(b), f"{b.id} declares nothing")

    def test_no_entry_is_empty(self):
        for b in self.blocks:
            for s in symbols.declared(b):
                self.assertTrue(s.strip(), f"{b.id} has an empty entry: {b.symbol!r}")

    def test_braces_balance_inside_an_entry(self):
        for b in self.blocks:
            for s in symbols.declared(b):
                self.assertEqual(s.count("{"), s.count("}"),
                                 f"{b.id}: unbalanced braces in {s!r}")
                depth = 0
                for ch in s:
                    depth += ch == "{"
                    depth -= ch == "}"
                    self.assertGreaterEqual(depth, 0,
                                            f"{b.id}: a closing brace closes nothing in {s!r}")
                self.assertEqual(depth, 0, f"{b.id}: unbalanced braces in {s!r}")

    def test_no_bracket_survives_outside_a_brace_group(self):
        """This is the check the doubled bracket failed: it left `N_i]`."""
        for b in self.blocks:
            for s in symbols.declared(b):
                top = strip_groups(s)
                self.assertNotIn("[", top, f"{b.id}: stray [ in {s!r}")
                self.assertNotIn("]", top, f"{b.id}: stray ] in {s!r}")

    def test_no_entry_repeats_within_its_own_header(self):
        for b in self.blocks:
            syms = symbols.declared(b)
            dupes = sorted({s for s in syms if syms.count(s) > 1})
            self.assertEqual(dupes, [], f"{b.id} declares {dupes} twice")

    def test_no_entry_spans_a_line_break(self):
        """A header is one line in the source; a wrapped entry would split at emit."""
        for b in self.blocks:
            for s in symbols.declared(b):
                self.assertNotIn("\n", s, f"{b.id}: an entry wraps {s!r}")


if __name__ == "__main__":
    unittest.main(verbosity=2)