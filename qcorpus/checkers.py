"""Which check verifies which id.

`check(name, fn, blocks=[...])` in `checks/` binds a checker to the corpus blocks
and census cells it verifies. The registration is read statically, with `ast`,
because the checker modules import numpy and sympy while a reader of this table
needs neither.
"""

import ast
import os
import re

__all__ = ["modules", "registrations"]

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = os.path.join(HERE, "checks")
# the runner lists its own modules; reading that list keeps this from owning a
# second copy of it that can drift
RUNNER = os.path.join(CHECKS, "runner.py")


def modules():
    """The checker modules, in the order the runner imports them."""
    src = open(RUNNER, encoding="utf-8").read()
    m = re.search(r"^MODULES\s*=\s*\[(.*?)\]", src, re.M | re.S)
    if not m:
        return []
    return re.findall(r'"([^"]+)"', m.group(1))


def registrations():
    """Every `check(...)` registration as (module, name, ids)."""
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
                    ids = [e.value for e in kw.value.elts
                           if isinstance(e, ast.Constant)]
            out.append((mod, name, ids))
    return out
