#!/usr/bin/env python3
"""Apply the corpus's own capacity law to the corpus's citation DAG.

The law and the encoding live in `qcorpus/ledger.py`; this prints the ledger.

Run from the repo root: python3 tools/dag_ledger.py
"""
import sys

sys.path.insert(0, ".")
from qcorpus import db, ledger as ledger_lib, store

SRC = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"
CQ = ledger_lib.CQ


def main():
    conn = db.create()
    store.ingest(conn, [SRC], ANN)
    blocks = [(r["id"], r["strata"]) for r in
              conn.execute("SELECT id, strata FROM block ORDER BY ord")]
    edges = [(r["block_id"], r["target"]) for r in
             conn.execute("SELECT block_id, target FROM citation WHERE kind='block'")]
    L = ledger_lib.ledger(blocks, edges)
    deg, tick, over = L["degree"], L["tick"], L["overflows"]

    print(f"blocks {L['blocks']}  citation edges {L['distinct_edges']}  "
          f"max tick {L['max_tick']}")
    print(f"ledger Godel number  log2 G = {L['log2_G']:.0f} bits  "
          f"({L['log2_G'] / L['blocks']:.0f} bits per block; capacity {CQ})")
    print(f"adjacency pattern    log2 C(n^2, m) = {L['log2_C']:.0f} bits  "
          f"({L['log2_C'] / L['blocks']:.0f} bits per block)")

    print("\n  stratum  blocks  edges  max deg  max tick  overflow sites")
    for row in L["per_stratum"]:
        print(f"  {row['stratum']:>7}  {row['blocks']:6d}  {row['edges']:5d}  "
              f"{row['max_degree']:7d}  {row['max_tick']:8d}  {row['overflows']:14d}")

    print(f"\nsites above the cap (degree >= 4): {len(over)} of {L['blocks']}")
    for bid in over[:12]:
        print(f"  {bid:12s} n={deg[bid]:2d}  D_tau={2 ** (deg[bid] + 1):6d}  "
              f"O={max(0, 2 ** (deg[bid] + 1) - CQ):6d}  tick={tick[bid]}")
    if len(over) > 12:
        print(f"  ... {len(over) - 12} more")
    print(f"\nworst site: n={L['worst']}, D_tau={2 ** (L['worst'] + 1)}")


if __name__ == "__main__":
    main()
