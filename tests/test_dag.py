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

# the language residue, pinned: adding English must fail this test on purpose
RESIDUE = {
    " invariant", "type", " at ", "irred. under ", "-cycle", "-block ", " ways",
    "unique total order", "-irr.", "Dyck", "exact", "increasing on", "at fixed ",
    "const. on each cycle of", " uniquely at ", "triv. ", "orth. proj. onto ", "on ",
    "equality", "open", "literal cover ", " contains a directed ", "alternation on ",
    "centres", "hubs", "each off-cycle centre covers", "hub extras", "hub with",
    "extras", "has centres ", "and hubs ", "of degree ", "-sector",
    "single open chain", "single closed chain", " odd", "open chain ", "seed-only lift",
    "element ", " in ", "sealed EM-active ", "-even", "is a linear chain",
    "is Galois-invariant", "odd",
}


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

    def test_cross_tier_range_expands(self):
        span = {r["target"] for r in self.internal
                if r["src"] == "T.BO.4.4" and r["literal"] == "T.BO.0.8\u20134.3"}
        self.assertIn("T.BO.0.8", span)
        self.assertIn("T.BO.4.3", span)
        self.assertIn("T.BO.2.5", span)
        self.assertEqual(len(span), 33)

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
