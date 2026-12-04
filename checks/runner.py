#!/usr/bin/env python3
"""Checker suite for the qubitick formal corpus, organized by the corpus DAG.

DAG order (each stratum depends only on earlier ones):
  00_axioms → 10_bt → 20_qb → 30_bo → 40_fr → 50_hd → 60_at → 70_it

Each checkers/<era>.py module registers checks via check(name, fn) from this
runner. Run:  venv/bin/python run_checks.py
"""
import numpy as np
import sympy as sp
import importlib, json, math, sys, os, traceback

np.set_printoptions(precision=6, suppress=True)
TOL = 1e-12
RESULTS = []
CURRENT = {"module": None}

def check(name, fn, blocks=None):
    """Register a checker.

    `blocks` names the ids the check verifies -- corpus blocks, or census annex
    cells where the check covers the annex. It is what turns the id inside a
    check's name from a convention into a link: tools/check_table.py builds the
    checker table from it, and tests/test_checkers.py fails if a check names no id
    or names one that neither the corpus nor the annex defines.
    """
    try:
        ok, detail = fn()
        ok = bool(ok)  # numpy.bool_ is not a bool subclass; normalize
    except Exception as e:
        ok, detail = False, f"EXCEPTION {type(e).__name__}: {e}"
    RESULTS.append({
        "id": name,
        "module": CURRENT["module"],
        "blocks": list(blocks or []),
        "ok": bool(ok),
        "detail": detail if not ok else "",
    })
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail if not ok else ''}")

# shared helpers (importable from checker modules as `from runner import ...`)
def pauli():
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0,1],[1,0]], dtype=complex)
    s2 = np.array([[0,-1j],[1j,0]], dtype=complex)
    s3 = np.array([[1,0],[0,-1]], dtype=complex)
    return [s0, s1, s2, s3]

def T(A):  # corpus trace \mathfrak{T}
    return np.trace(A)

def corpus_generators():
    """E_0, Sigma, W_i, J_i, K_i exactly as D.QB.0.2 defines them.

    W_i is the *diagonal* action (sigma_0 (x) sigma_i + sigma_i (x) sigma_0)/2,
    not the single-factor sigma_i/2 (x) I that D.AT.10.1 calls W_i^ext.  Reading
    the two as one symbol is the mistake to avoid here.
    """
    P = pauli()                       # [sigma_0, sigma_1, sigma_2, sigma_3]
    s0 = P[0]
    E0 = np.kron(s0, s0)
    Sig = sum(np.kron(P[i], P[i]) for i in (1, 2, 3))
    W = [0.5 * (np.kron(s0, P[i]) + np.kron(P[i], s0)) for i in (1, 2, 3)]
    K = [0.5 * (np.kron(s0, P[i]) - np.kron(P[i], s0)) for i in (1, 2, 3)]
    cyc = {(1, 2): (3, 1), (2, 1): (3, -1), (2, 3): (1, 1),
           (3, 2): (1, -1), (3, 1): (2, 1), (1, 3): (2, -1)}
    J = []
    for i in (1, 2, 3):
        M = np.zeros((4, 4), dtype=complex)
        for (a, b), (c, sg) in cyc.items():
            if c == i:
                M = M + sg * 0.5 * np.kron(P[a], P[b])
        J.append(M)
    return E0, Sig, W, J, K

MODULES = ["00_axioms", "03_methods", "04_import_proofs", "05_bt0", "10_bt", "20_qb", "30_bo", "35_fr0", "40_fr", "40_fr_ext",
           "50_hd", "52_hd_window", "60_at", "70_it", "75_it7", "76_it23", "77_it8", "78_it9", "79_it9b", "55_census"]

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    os.chdir(here)
    sys.path.insert(0, here)
    # Re-import ourselves as module 'runner': the checker modules do
    # `from runner import check`, which binds to the *module instance* named
    # 'runner', not this __main__ instance. Accumulate results there.
    import runner as R
    for mod in MODULES:
        R.CURRENT["module"] = mod
        print(f"\n--- {mod} ---")
        try:
            importlib.import_module(mod)
        except Exception:
            traceback.print_exc()
            print(f"MODULE {mod} FAILED TO LOAD")
    RESULTS = R.RESULTS
    json.dump(RESULTS, open("check_results.json", "w"), indent=1)
    npass = sum(1 for r in RESULTS if r["ok"])
    print(f"\n==== {npass}/{len(RESULTS)} checkers PASS ====")
    # per-module summary
    from collections import Counter
    mods = Counter()
    for r in RESULTS:
        mods[r["module"]] += (1 if r["ok"] else 0)
    for m in MODULES:
        print(f"  {m}: {mods.get(m, 0)} checks")
    sys.exit(0 if npass == len(RESULTS) else 1)
