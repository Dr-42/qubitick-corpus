#!/usr/bin/env python3
"""Rebuild the tracked markdown from a fresh database.

The database is renewable: this reads data/corpus, ingests, and writes the
emitted text back. If it differs from what is on disk, the two sources were out
of step -- which is exactly what the parity tests exist to prevent.
"""
import sys, difflib
sys.path.insert(0, ".")
from qcorpus import db, store

SRC = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"

conn = db.create()
store.ingest(conn, SRC, ANN)
emitted = store.emit(conn)
current = open(SRC, encoding="utf-8").read()

if emitted == current:
    print("in step: emit(db) == tracked markdown")
    sys.exit(0)

print("OUT OF STEP -- diff follows")
for line in list(difflib.unified_diff(current.split("\n"), emitted.split("\n"),
                                     "tracked", "emitted", lineterm=""))[:60]:
    print(line)
sys.exit(1)
