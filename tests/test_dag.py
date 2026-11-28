"""Dependency tests: the graph must be acyclic, closed, and forward-free."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qcorpus.corpus import parse
from qcorpus.citations import collect
from qcorpus.classify import classify
from qcorpus.tokenize import tokenize
import qcorpus.dag as dag

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "data", "corpus", "qubitick_source.md")

# the language residue, pinned at empty: any English inside a field fails this test
RESIDUE = set()   # empty: no English remains inside a field; only ids and tags do


class TestDependencies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(SRC, encoding="utf-8") as f:
            cls.blocks = parse(f.read())
        cls.rows, cls.ordered = collect(cls.blocks)
        cls.internal = [r for r in cls.rows if r["kind"] == "block"]

    def test_no_dangling_citations(self):
        by_block = {}
        for r in self.internal:
            by_block.setdefault(r["src"], []).append({"cited": r["target"], "row": r["row"]})
        dangling, _ = dag.violations(self.blocks, by_block)
        self.assertEqual(dangling, [])

    def test_no_forward_references(self):
        by_block = {}
        for r in self.internal:
            by_block.setdefault(r["src"], []).append({"cited": r["target"], "row": r["row"]})
        _, fwd = dag.violations(self.blocks, by_block)
        self.assertEqual(fwd, [])

    def test_graph_is_acyclic(self):
        by_block = {}
        for r in self.internal:
            by_block.setdefault(r["src"], []).append({"cited": r["target"], "row": r["row"]})
        topo = dag.topological(self.blocks, by_block)
        self.assertEqual(len(topo), len(self.blocks))

    def test_no_citation_is_a_span(self):
        """A citation names its members one by one.

        A span literal expands against reading order, so a block inserted between
        its endpoints joins the citation without anyone writing it down -- the
        count moves and no diff shows it. The corpus states every member instead.
        """
        for r in self.rows:
            self.assertNotIn("\u2013", r["literal"], r)
            self.assertNotIn("\u2014", r["literal"], r)

    def test_the_whole_cited_unit_is_written_out(self):
        """T.BO.4.4's closure cites the eleven tiers of BT..BO one block at a time."""
        by_row = {}
        for r in self.internal:
            if r["src"] == "T.BO.4.4":
                by_row.setdefault(r["row"], []).append(r["target"])
        longest = max(by_row.values(), key=len)
        for bid in ("T.BO.0.8", "T.BO.0.12", "M.BO.1.1", "D.BO.2.4", "T.BO.3.4",
                    "M.BO.4.2", "T.BO.4.3"):
            self.assertIn(bid, longest)
        # 37 members of the span it used to name, plus T.QB.0.15 carrying an operand
        self.assertEqual(len(longest), 38)

    def test_tags_are_not_block_citations(self):
        self.assertTrue(all(r["target"].count(".") >= 1 for r in self.internal))

    def test_language_residue_is_pinned(self):
        found = set()
        for b in self.blocks:
            for name, raw in b.fields:
                toks, _, _ = classify(tokenize(raw))
                for t in toks:
                    if t.kind == "text":
                        found.add(t.inner)
        self.assertEqual(found, RESIDUE)


if __name__ == "__main__":
    unittest.main(verbosity=2)
