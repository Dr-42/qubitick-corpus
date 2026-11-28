"""Every checker names the ids it verifies, and every id it names exists.

A check's id has always *looked* like it points at a block ("T.HD.2.3 [three
ceilings, ...]"), but nothing enforced it: rename the block and the check rots
silently, still passing, still pointing at nothing. `check(name, fn, blocks=[...])`
binds the name to the corpus, and this test holds that binding: each check names
at least one id, and every id it names is one the corpus defines -- a block of
`qubitick_source.md` or a cell of the `qubitick_census.md` annex.

The registrations are read with `ast` rather than executed: the checker modules
import numpy and sympy, which exist only in the corpus venv, while this suite runs
under the system interpreter.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
CHECKS = os.path.join(ROOT, "checks")
sys.path.insert(0, ROOT)

from qcorpus.corpus import census_cells, parse

MODULES = ["00_axioms", "03_methods", "04_import_proofs", "05_bt0", "10_bt", "20_qb", "30_bo", "35_fr0",
           "40_fr", "40_fr_ext", "50_hd", "60_at", "70_it", "55_census"]


def collect_registrations():
    """Read every `check(...)` call out of the checker sources, without importing them."""
    import ast
    out = []
    for mod in MODULES:
        path = os.path.join(CHECKS, mod + ".py")
        with open(path, encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=path)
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
        source = open(os.path.join(ROOT, "data", "corpus", "qubitick_source.md"),
                      encoding="utf-8").read()
        census = open(os.path.join(ROOT, "data", "corpus", "qubitick_census.md"),
                      encoding="utf-8").read()
        cls.blocks = {b.id for b in parse(source)}
        cls.cells = set(census_cells(census))
        cls.universe = cls.blocks | cls.cells
        cls.regs = collect_registrations()

    def test_every_module_loads(self):
        broken = [n for n, _ in self.regs if n.startswith("<")]
        self.assertEqual(broken, [], "a checker module failed to load, so its checks are not running")

    def test_named_ids_exist(self):
        named = {b for _, bs in self.regs for b in bs}
        self.assertTrue(named, "no check names an id, so the wiring is empty")
        unknown = sorted(named - self.universe)
        self.assertEqual(unknown, [], "a check names an id the corpus and annex do not define")

    def test_every_check_names_the_id_it_verifies(self):
        unnamed = [n for n, bs in self.regs if not bs]
        self.assertEqual(unnamed, [], "a check names no id, so nothing catches its block being renamed")

    def test_the_method_tranche_is_fully_wired(self):
        wired = {b for _, bs in self.regs for b in bs}
        methods = sorted(b for b in self.blocks if b.startswith("M."))
        self.assertEqual(len(methods), 18, "the corpus no longer has eighteen method blocks")
        self.assertEqual([m for m in methods if m not in wired], [],
                         "a method block has no checker naming it")

    def test_the_census_checks_name_annex_cells(self):
        wired = {b for _, bs in self.regs for b in bs}
        self.assertTrue(wired & self.cells, "no check names a census cell")


if __name__ == "__main__":
    unittest.main(verbosity=2)
