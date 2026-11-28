#!/usr/bin/env python3
"""Dependency census: internal citations, the borrowed-method blocks, and the DAG verdict."""
import sys, collections
sys.path.insert(0, ".")
from qcorpus.corpus import parse
from qcorpus.citations import collect, block_edges
import qcorpus.dag as dag
import qcorpus.symbols as symbols

blocks = parse(open("data/corpus/qubitick_source.md", encoding="utf-8").read())
rows, ordered = collect(blocks)

internal = [r for r in rows if r["kind"] == "block"]
external = [r for r in rows if r["kind"] == "tag"]   # none: every tag is now an M block

print(f"blocks {len(blocks)}   ordering {len(ordered)}")
print(f"internal citation rows {len(internal)} over {len({r['src'] for r in internal})} citing blocks")
print(f"distinct cited blocks  {len({r['target'] for r in internal})}")
print(f"external tag rows      {len(external)} over {len({r['src'] for r in external})} blocks")
print(f"distinct tags          {len({r['target'] for r in external})}")

methods = [b for b in blocks if b.kind == "M"]
print(f"method blocks          {len(methods)}")
for b in methods:
    print(f"  {b.id:11s} {b.symbol:16s} {b.field('DOI')}")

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

# the union graph: a citation is written only in proofs, so definitions have none
g = symbols.grounding(blocks, [(r["src"], r["target"]) for r in internal])
print(f"\ndependency graph: {g['citation_pairs']} citation + {g['symbol_pairs']} symbol"
      f" pairs = {g['union_pairs']}"
      f"  ({g['citation_only']} citation-only, {g['symbol_only']} symbol-only)")
print(f"roots {', '.join(g['roots'])}  |  reaching an atom {len(g['reaching'])}"
      f" of {g['blocks']}  |  definitions with an edge {g['definitions_with_edge']}"
      f" of {g['definitions']}")
