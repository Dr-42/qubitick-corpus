#!/usr/bin/env python3
"""Token census after citation classification, plus the DAG check."""
import sys, collections
sys.path.insert(0, ".")
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize
from qcorpus.classify import classify, CITE, TAG, TEXT, unresolved
import qcorpus.dag as dag

SRC = "data/corpus/qubitick_source.md"
blocks = parse(open(SRC, encoding="utf-8").read())

kinds = collections.Counter()
texts = collections.Counter()
tags = collections.Counter()
cited = collections.Counter()
by_block = {}
bad = []
for b in blocks:
    rows = []
    for name, raw in b.fields:
        toks, cites, tagrows = classify(tokenize(raw))
        for t in toks:
            kinds[t.kind] += 1
            if t.kind == TEXT:
                texts[t.inner] += 1
        for tr in tagrows:
            tags[tr["tag"]] += 1
        for c in cites:
            if c["cited"]:
                cited[c["cited"]] += 1
            else:
                bad.append((b.id, c["literal"]))
        rows.extend(cites)
    by_block[b.id] = rows

print(f"blocks {len(blocks)}  fields {sum(len(b.fields) for b in blocks)}")
print(f"kinds  {dict(kinds)}")
print(f"unresolved ranges {len(bad)}: {bad}")
print(f"citation occurrences {sum(cited.values())}  distinct cited {len(cited)}")
print(f"distinct tags {len(tags)}: {', '.join(f'{k}({v})' for k, v in tags.most_common())}")
print(f"\nLANGUAGE residue: {len(texts)} distinct, {sum(texts.values())} occurrences")
for t, c in texts.most_common():
    print(f"  {c:3d}  {t!r}")

dang, fwd = dag.violations(blocks, by_block)
ids, index = dag.order(blocks)
print(f"\ndangling {len(dang)}: {dang}")
print(f"forward  {len(fwd)}: {fwd[:5]}")
topo = dag.topological(blocks, by_block)
print(f"topological order: {len(topo)} blocks, cycle-free")
