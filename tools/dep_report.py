#!/usr/bin/env python3
"""Dependency census: internal citations, external tags, and the DAG verdict."""
import sys, collections
sys.path.insert(0, ".")
from qcorpus.corpus import parse
from qcorpus.citations import collect, block_edges
from qcorpus.tags import describe
import qcorpus.dag as dag

blocks = parse(open("data/corpus/qubitick_source.md", encoding="utf-8").read())
rows, ordered = collect(blocks)

internal = [r for r in rows if r["kind"] == "block"]
external = [r for r in rows if r["kind"] == "tag"]

print(f"blocks {len(blocks)}   ordering {len(ordered)}")
print(f"internal citation rows {len(internal)} over {len({r['src'] for r in internal})} citing blocks")
print(f"distinct cited blocks  {len({r['target'] for r in internal})}")
print(f"external tag rows      {len(external)} over {len({r['src'] for r in external})} blocks")
print(f"distinct tags          {len({r['target'] for r in external})}")

print("\nexternal-methods register:")
cnt = collections.Counter(r["target"] for r in external)
for tag, c in cnt.most_common():
    d = describe(tag)
    print(f"  {c:5d}  {tag:5s}  {d if d else '(meaning not established)'}")

# DAG verdict from internal rows only
by_block = collections.defaultdict(list)
for r in internal:
    by_block[r["src"]].append({"cited": r["target"], "row": r["row"]})
dang, fwd = dag.violations(blocks, by_block)
topo = dag.topological(blocks, by_block)
print(f"\ndangling {len(dang)}: {dang}")
print(f"forward  {len(fwd)}: {fwd[:5]}")
print(f"topological: {len(topo)} blocks, cycle-free")

# fan-in / fan-out shape
out = collections.Counter(r["src"] for r in internal)
inn = collections.Counter(r["target"] for r in internal)
print(f"\nmax fan-out {out.most_common(3)}")
print(f"max fan-in  {inn.most_common(3)}")
