#!/usr/bin/env python3
"""Verify the corpus: ingest the aggregate, emit it, and print the DAG verdict.

The aggregate markdown is both the source and the emitted artifact, so this
asserts the database round-trips it byte for byte and then reports the
dependency structure. It never writes the aggregate: if ingest and emit ever
disagree, the file on disk is the one to trust.
"""
import collections
import sys

sys.path.insert(0, ".")
import qcorpus.dag as dag
from qcorpus import db, store
from qcorpus.corpus import parse

SRC = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"

text = open(SRC, encoding="utf-8").read()
conn = db.create()
print("source:", SRC)
print("ingest:", store.ingest(conn, [SRC], ANN))

aggregate = store.emit(conn)
if aggregate.rstrip("\n") != text.rstrip("\n"):
    print("MISMATCH: emit(db) is not the tracked markdown")
    sys.exit(1)
print("fixed point: emit(db) is the tracked markdown")

blocks = parse(aggregate)
by_block = collections.defaultdict(list)
for r in conn.execute("SELECT block_id, field, row, target FROM citation WHERE kind='block'"):
    by_block[r["block_id"]].append({"cited": r["target"], "row": r["row"]})

dangling, forward = dag.violations(blocks, by_block)
try:
    topo = dag.topological(blocks, by_block)
    print(f"topological: {len(topo)} blocks, cycle-free")
except ValueError as e:
    print("CYCLE:", e)
print(f"dangling {len(dangling)}: {dangling[:12]}")
print(f"forward  {len(forward)}: {forward[:8]}")