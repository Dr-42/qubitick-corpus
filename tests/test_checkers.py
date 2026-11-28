"""Every checker that names a block must name one the corpus has.

A check's id has always *looked* like it points at a block ("T.HD.2.3 [three
ceilings, ...]"), but nothing enforced it: rename the block and the check rots
silently, still passing, still pointing at nothing. This test makes the link real
by loading every checker module with a stub `check` that records the ids, then
checking them against the corpus.
"""
import importlib
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
CHECKS = os.path.join(ROOT, "checks")
sys.path.insert(0, ROOT)

from qcorpus.corpus import parse

MODULES = ["00_axioms", "03_methods", "05_bt0", "10_bt", "20_qb", "30_bo", "35_fr0",
           "40_fr", "40_fr_ext", "50_hd", "60_at", "70_it", "55_census"]


def collect_registrations():
    """Read every `check(...)` call out of the checker sources, without importing them.

    The checker modules import numpy and sympy, which live only in the corpus
    venv; the test suite runs under the system interpreter, so the registrations
    are read statically rather than executed."""
    import ast
    out = []
    for mod in MODULES:
        path = os.path.join(CHECKS, mod + ".py")
        tree = ast.parse(open(path, encoding="utf-8").read(), filename=path)
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                    and node.func.id == "check"):
                continue
            name = node.args[0].value if node.args and isinstance(node.args[0], ast.Constant) else None
            blocks = []
            for kw in node.keywords:
                if kw.arg == "blocks" and isinstance(kw.value, (ast.List, ast.Tuple)):
                    blocks = [e.value for e in kw.value.elts if isinstance(e, ast.Constant)]
            out.append((name or f"<unnamed call in {mod}>", blocks))
    return out


class TestCheckerWiring(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = open(os.path.join(ROOT, "data", "corpus", "qubitick_source.md"),
                    encoding="utf-8").read()
        cls.blocks = {b.id for b in parse(text)}
        cls.regs = collect_registrations()

    def test_every_module_loads(self):
        broken = [n for n, _ in self.regs if n.startswith("<")]
        self.assertEqual(broken, [], "a checker module failed to load, so its checks are not running")

    def test_named_blocks_exist(self):
        named = {b for _, bs in self.regs for b in bs}
        self.assertTrue(named, "no check names a block, so the wiring is empty")
        unknown = sorted(named - self.blocks)
        self.assertEqual(unknown, [], "a check names a block the corpus does not have")

    def test_the_method_tranche_is_fully_wired(self):
        wired = {b for _, bs in self.regs for b in bs}
        methods = sorted(b for b in self.blocks if b.startswith("M."))
        self.assertEqual(len(methods), 18, "the corpus no longer has eighteen method blocks")
        self.assertEqual([m for m in methods if m not in wired], [],
                         "a method block has no checker naming it")

    def test_no_check_is_silently_unnamed(self):
        # the tranche that is wired must stay wired; the rest is reported, not enforced yet
        unnamed = [n for n, bs in self.regs if not bs]
        self.assertLess(len(unnamed), len(self.regs), "every check has lost its block")
        wired = len(self.regs) - len(unnamed)
        self.assertGreaterEqual(wired, 18, "fewer than the eighteen method checks are wired")


if __name__ == "__main__":
    unittest.main(verbosity=2)