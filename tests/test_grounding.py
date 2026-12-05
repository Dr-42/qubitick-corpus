"""The dependency graph is the citation graph plus the symbol graph.

A citation is written only inside a proof, so the citation graph ends at every
definition and under-reports grounding. `qcorpus/symbols.py` recovers the edges a
definition makes by using an earlier block's declared symbol. These tests hold the
grounding invariants over the union, pinned like the counts in `test_store.py`:

* an axiom or a definition declares a symbol; a theorem or a method only names one
* the only blocks with no outgoing edge are the two atoms, `A.1` and `A.2`
* every block reaches an atom
* all 125 definitions have an edge, and no definition emits a citation
* the two edge sets are not nested, so the union is neither one alone
* the union is forward-only, so it stays acyclic
* a styled capital used in a formal field is declared by some header
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)

from qcorpus import symbols
from qcorpus.citations import collect
from qcorpus.corpus import parse

SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")


class TestGrounding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(SRC, encoding="utf-8") as f:
            cls.blocks = parse(f.read())
        cls.rows, cls.order = collect(cls.blocks)
        cls.by_id = {b.id: b for b in cls.blocks}
        cls.index = {bid: i for i, bid in enumerate(cls.order)}
        cls.cites = [(r["src"], r["target"]) for r in cls.rows if r["kind"] == "block"]
        cls.syms = symbols.symbol_edges(cls.blocks)
        cls.ground = symbols.grounding(cls.blocks, cls.cites)
        cls.union = symbols.pairs(cls.cites) | {(s, t) for s, _, t, _ in cls.syms}

    # ------------------------------------------------------------------ shapes
    def test_the_citation_graph_ends_at_every_definition(self):
        """Every definition carries a Basis field naming the blocks it composes,
        so the citation DAG alone anchors the whole corpus."""
        defs = [bid for bid in self.order if self.by_id[bid].kind == "D"]
        self.assertEqual(len(defs), 148)
        citing = {r["src"] for r in self.rows if r["kind"] == "block"}
        self.assertEqual([d for d in defs if d not in citing], [])

    def test_the_union_is_forward_only(self):
        """Both edge sets point at a block that reads earlier, so no cycle can exist."""
        backwards = [(src, tgt) for src, tgt in self.union
                     if self.index[tgt] >= self.index[src]]
        self.assertEqual(backwards, [])

    def test_the_two_edge_sets_are_not_nested(self):
        self.assertEqual(self.ground["symbol_only"], 2640)
        self.assertEqual(self.ground["citation_only"], 1091)
        self.assertEqual(self.ground["symbol_pairs"], 4444)
        self.assertEqual(self.ground["citation_pairs"], 2895)
        self.assertEqual(self.ground["union_pairs"], 5535)
        self.assertEqual(len(self.syms), 9409)

    # -------------------------------------------------------------- invariants
    def test_the_only_roots_are_the_two_atoms(self):
        self.assertEqual(self.ground["roots"], ["A.1", "A.2"])

    def test_no_definition_is_a_hole(self):
        self.assertEqual(self.ground["definitions_with_edge"], 148)
        hollow = [bid for bid in self.order
                  if self.by_id[bid].kind == "D"
                  and not any(src == bid for src, _ in self.union)]
        self.assertEqual(hollow, [])

    def test_every_block_reaches_an_atom(self):
        self.assertEqual(self.ground["unreached"], [])
        self.assertEqual(len(self.ground["reaching"]), 463)

    def test_a_symbol_resolves_to_the_nearest_earlier_declarer(self):
        """A redeclared symbol points at the definition in force, not the first one."""
        declarers = {}
        for i, bid in enumerate(self.order):
            if self.by_id[bid].kind not in symbols.DECLARES:
                continue
            for sym in symbols.declared(self.by_id[bid]):
                declarers.setdefault(tuple(t.text for t in
                                           symbols.tokenize(sym)), []).append((i, bid))
        wrong = []
        for src, _, target, sym in self.syms:
            seq = tuple(t.text for t in symbols.tokenize(sym))
            earlier = [(i, bid) for i, bid in declarers[seq] if i < self.index[src]]
            if not earlier or max(earlier)[1] != target:
                wrong.append((src, target, sym))
        self.assertEqual(wrong, [])

    # ------------------------------------------------------------- the report
    def test_the_chains_the_note_reported(self):
        """`T.IT.6.2` was called axiom-free; it is grounded through definitions."""
        succ = {}
        for src, tgt in self.union:
            succ.setdefault(src, set()).add(tgt)

        def reaches(start, goal):
            seen, stack = set(), [start]
            while stack:
                cur = stack.pop()
                if cur == goal:
                    return True
                for nxt in succ.get(cur, ()):
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            return False

        for atom in ("A.1", "A.2"):
            self.assertTrue(reaches("T.IT.6.2", atom), atom)
        cited_only = {}
        for src, tgt in self.cites:
            cited_only.setdefault(src, set()).add(tgt)
        self.assertFalse("A.2" in cited_only.get("T.IT.6.2", ()))

    # --------------------------------------------------- named, and never declared
    # The edge set makes an edge only where some declarer claims the token, so a
    # symbol the corpus names and no header introduces is grounded nowhere -- and
    # nothing fails, because the missing edge is silence, not an error. That is
    # how `\mathsf{K}` survived: T.BO.9.3's last proof row asserts
    # `\mathsf{U} = \exp(\theta\mathsf{K})` and cites D.BO.6.1, which stated
    # neither the symbol nor the equation, and every invariant stayed green.
    #
    # The check is a ratchet. The set below is debt older than the check: styled
    # capitals used in a formal field that no header declares. It is frozen rather
    # than fixed, and it may only shrink -- a symbol declared since must be deleted
    # from it, and a new one fails.
    UNDECLARED_CAPITALS = frozenset({
        r"\mathbf{S}", r"\mathsf{E}",
        r"\mathcal{O}", r"\mathcal{Q}", r"\mathcal{X}", r"\mathcal{Y}", r"\mathcal{Z}",
        r"\mathfrak{I}", r"\mathfrak{S}", r"\mathfrak{T}",
        r"\mathbb{E}", r"\mathbb{I}", r"\mathbb{N}", r"\mathbb{P}", r"\mathbb{S}",
        r"\mathbb{T}", r"\mathbb{V}",
    })

    def test_no_new_undeclared_styled_capital(self):
        """A name the corpus uses must be a name some header introduces."""
        und = symbols.undeclared_capitals(self.blocks)
        got = frozenset(und)
        self.assertEqual(sorted(got - self.UNDECLARED_CAPITALS), [],
                         "named in a field, declared by no header")
        self.assertEqual(sorted(self.UNDECLARED_CAPITALS - got), [],
                         "declared since; shrink UNDECLARED_CAPITALS")

    def test_the_generator_is_declared(self):
        """The defect this check was written for: K is introduced by D.BO.6.1."""
        und = symbols.undeclared_capitals(self.blocks)
        self.assertNotIn(r"\mathsf{K}", und)
        self.assertNotIn(r"\mathsf{A}", und)
        self.assertNotIn(r"\mathsf{Q}", und)
        decl = {tuple(t.text for t in symbols.tokenize(s))
                for s in symbols.declared(self.by_id["D.BO.6.1"])}
        self.assertIn((r"\mathsf", "{", "K", "}"), decl)
        sema = dict(self.by_id["D.BO.6.1"].fields)["Sema"]
        self.assertIn(r"\mathsf{U} := \exp\bigl(\theta\,\mathsf{K}\bigr)", sema)
        self.assertIn(r"\bigl[\mathsf{K}, \mathbf{F}\bigr] \neq 0", sema)


if __name__ == "__main__":
    unittest.main(verbosity=2)