#!/usr/bin/env python3
"""Add a `Basis:` field to every D block: the earlier blocks it composes.

For each definitional block the ingredient set is the set of declarer
blocks of the symbols its Type / Sema / Stmt name (nearest earlier
declarer resolution, the corpus symbol rule), minus its own block.
The Basis line is written in reading order:

    Basis: \text{D.QB.1.2}, \text{D.QB.1.3}, \text{D.QB.1.4}

With this every definition carries an explicit citation trace, so the
citation DAG alone spans the whole corpus (A roots -> D chain -> T), and
the certificate can assert acyclicity over the full corpus.

Usage: python3 tools/add_basis.py            (edits the tracked markdown)
       python3 tools/add_basis.py --dry      (report only)
"""
import sys, collections

sys.path.insert(0, ".")
from qcorpus.corpus import parse
from qcorpus.symbols import declared, symbol_edges

SRC = "data/corpus/qubitick_source.md"


def reading_index(blocks):
    ranked = sorted(blocks, key=lambda b: b.sort_key)
    return {b.id: i for i, b in enumerate(ranked)}


def main():
    dry = "--dry" in sys.argv
    text = open(SRC, encoding="utf-8").read()
    blocks = parse(text)
    index = reading_index(blocks)
    by_id = {b.id: b for b in blocks}
    edges = symbol_edges(blocks)          # (src_block, field, declarer_block, symbol)

    used_by = collections.defaultdict(list)
    for _src, _f, _dec, _sym in edges:
        pass
    # group: for each D block, declarers of symbols used in its own fields
    decl_map = collections.defaultdict(set)
    for src, f, dec, _sym in edges:
        if src in by_id and by_id[src].kind == "D" and f in ("Type", "Sema", "Stmt"):
            if dec is not None and dec != src:
                decl_map[src].add(dec)

    total_new = 0
    for b in blocks:
        if b.kind != "D":
            continue
        if b.field("Basis") is not None:
            print(f"skip {b.id}: Basis already present")
            continue
        ing = decl_map.get(b.id, set())
        if not ing:
            print(f"skip {b.id}: no earlier ingredient declarers")
            continue
        ordered = sorted(ing, key=lambda d: index.get(d, 10 ** 9))
        basis = ", ".join(r"\text{%s}" % d for d in ordered)
        pos = len(b.fields)
        for k, (name, _t) in enumerate(b.fields):
            if name in ("Proof", "DOI"):
                pos = k
                break
        b.fields.insert(pos, ("Basis", basis))
        total_new += 1

    if dry:
        print(f"would add Basis to {total_new} D blocks")
        return
    out = []
    for b in sorted(blocks, key=lambda x: index[x.id]):
        out.append(f"{b.id} [{b.symbol}]")
        for name, t in b.fields:
            if "\n" in t:
                out.append(f"{name}:")
                out.append(t)
            elif t:
                out.append(f"{name}: {t}")
            else:
                out.append(f"{name}:")
        out.append("")
    open(SRC, "w", encoding="utf-8").write("\n".join(out))
    print(f"wrote Basis to {total_new} D blocks -> {SRC}")


if __name__ == "__main__":
    main()