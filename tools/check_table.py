#!/usr/bin/env python3
"""The checker table: which check verifies which id, and which ids nothing checks.

`check(name, fn, blocks=[...])` binds a checker to the corpus blocks and census
cells it verifies. This prints that table and the coverage it gives: how many of
the corpus's blocks are named by at least one checker, and which are not.

Run from the repo root: python3 tools/check_table.py [--uncovered]
"""
import ast
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, ".")
from qcorpus.corpus import census_cells, parse

CHECKS = "checks"
SRC = "data/corpus/qubitick_source.md"
CENSUS = "data/corpus/qubitick_census.md"
# the runner lists its modules; reading that list keeps this tool from owning a
# second copy of it that can drift
RUNNER = os.path.join(CHECKS, "runner.py")


def modules():
    src = open(RUNNER, encoding="utf-8").read()
    m = re.search(r"^MODULES\s*=\s*\[(.*?)\]", src, re.M | re.S)
    return re.findall(r'"([^"]+)"', m.group(1))


def registrations():
    """Every `check(...)` registration as (module, name, ids), read statically."""
    out = []
    for mod in modules():
        path = os.path.join(CHECKS, mod + ".py")
        with open(path, encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=path)
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                    and node.func.id == "check"):
                continue
            name = node.args[0].value
            ids = []
            for kw in node.keywords:
                if kw.arg == "blocks" and isinstance(kw.value, (ast.List, ast.Tuple)):
                    ids = [e.value for e in kw.value.elts if isinstance(e, ast.Constant)]
            out.append((mod, name, ids))
    return out


def main():
    blocks = [b.id for b in parse(open(SRC, encoding="utf-8").read())]
    cells = census_cells(open(CENSUS, encoding="utf-8").read())
    regs = registrations()

    per_module = Counter(m for m, _, _ in regs)
    named = Counter(i for _, _, ids in regs for i in ids)
    unnamed = [n for _, n, ids in regs if not ids]

    print(f"checks {len(regs)}  modules {len(per_module)}")
    for mod in modules():
        print(f"  {per_module.get(mod, 0):3d}  {mod}")

    print(f"\nids named by a check: {len(named)} of {len(blocks) + len(cells)}"
          f"  ({len(set(blocks) & set(named))} blocks, {len(set(cells) & set(named))} cells)")
    print(f"checks naming no id: {len(unnamed)}")
    for n in unnamed:
        print(f"  {n}")

    over = [(i, c) for i, c in named.items() if c > 1]
    print(f"ids named by more than one check: {len(over)}")

    by_id = defaultdict(list)
    for mod, name, ids in regs:
        for i in ids:
            by_id[i].append(name)
    uncovered_blocks = [b for b in blocks if b not in by_id]
    uncovered_cells = [c for c in cells if c not in by_id]
    print(f"\nblocks with no checker: {len(uncovered_blocks)} of {len(blocks)}")
    print(f"cells with no checker: {len(uncovered_cells)} of {len(cells)}")

    if "--uncovered" in sys.argv:
        for b in uncovered_blocks:
            print(f"  block {b}")
        for c in uncovered_cells:
            print(f"  cell  {c}")
    else:
        print("  (--uncovered lists them)")


if __name__ == "__main__":
    main()
