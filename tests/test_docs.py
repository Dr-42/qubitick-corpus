"""The numbers README states are the numbers the tree has.

README said 325 blocks and 116 checks while the corpus held 346 and the suite ran
136: a count written by hand drifts, and nothing noticed. These tests re-derive
each stated number from the source, so a count that no longer holds fails here
instead of sitting in the documentation.
"""
import ast
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)

from qcorpus.corpus import census_cells, parse

README = os.path.join(ROOT, "README.md")


def stated(pattern):
    """The number README states in the given phrasing, e.g. '**346** blocks'."""
    with open(README, encoding="utf-8") as f:
        m = re.search(pattern, f.read())
    assert m, f"README no longer states a count matching {pattern!r}"
    return int(m.group(1))


def check_registrations():
    """Every check(...) registration in checks/, counted without importing numpy."""
    checks = os.path.join(ROOT, "checks")
    n = 0
    for name in sorted(os.listdir(checks)):
        if not name.endswith(".py"):
            continue
        path = os.path.join(checks, name)
        with open(path, encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=path)
        n += sum(1 for node in ast.walk(tree)
                 if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                 and node.func.id == "check")
    return n


class TestReadmeCounts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "data", "corpus", "qubitick_source.md"),
                  encoding="utf-8") as f:
            cls.blocks = parse(f.read())
        with open(os.path.join(ROOT, "data", "corpus", "qubitick_census.md"),
                  encoding="utf-8") as f:
            cls.cells = census_cells(f.read())

    def test_block_count(self):
        self.assertEqual(stated(r"\*\*(\d+)\*\*\s+blocks"), len(self.blocks))

    def test_method_block_count(self):
        methods = [b for b in self.blocks if b.kind == "M"]
        self.assertEqual(stated(r"(\d+) method blocks"), len(methods))

    def test_axiom_count(self):
        # the sentence accounts for all of them: six axioms, 322 theorems and
        # definitions, and the method blocks
        self.assertEqual(len([b for b in self.blocks if b.kind == "A"]), 6)
        with open(README, encoding="utf-8") as f:
            self.assertIn("six axioms", f.read())

    def test_census_cell_count(self):
        self.assertEqual(stated(r"\*\*(\d+)\*\*\s+cells"), len(self.cells))

    def test_checker_count(self):
        self.assertEqual(stated(r"(\d+) corpus checks"), check_registrations())


if __name__ == "__main__":
    unittest.main(verbosity=2)
