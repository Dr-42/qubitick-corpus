#!/usr/bin/env python3
"""Rebuild the aggregate markdown and the database from the part files."""
import glob, os, sys
sys.path.insert(0, ".")
from qcorpus import db, store
from qcorpus.corpus import parse
import qcorpus.dag as dag
import collections

PARTS = sorted(glob.glob("data/corpus/parts/*.md"))
AGG = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"

conn = db.create()
rep = store.ingest(conn, PARTS, ANN)
print("parts:", [os.path.basename(p) for p in PARTS])
print("ingest:", rep)

aggregate = store.emit(conn)
with open(AGG, "w", encoding="utf-8") as f:
    f.write(aggregate if aggregate.endswith("\n") else aggregate + "\n")
print(f"wrote {AGG} ({len(aggregate)/1024:.0f} KB)")

# DAG verdict on the combined corpus
blocks = parse(aggregate)
by_block = collections.defaultdict(list)
for r in conn.execute("SELECT block_id, field, row, target FROM citation WHERE kind='block'"):
    by_block[r["block_id"]].append({"cited": r["target"], "row": r["row"]})
dang, fwd = dag.violations(blocks, by_block)
try:
    topo = dag.topological(blocks, by_block)
    print(f"topological: {len(topo)} blocks, cycle-free")
except ValueError as e:
    print("CYCLE:", e)
print(f"dangling {len(dang)}: {dang[:12]}")
print(f"forward  {len(fwd)}: {fwd[:8]}")
