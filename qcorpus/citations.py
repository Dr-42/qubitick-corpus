"""Assemble every dependency edge, internal and external, into one relation.

A citation row is:

    kind    'block' or 'tag'
    src     the citing block id
    field   which field of it ('Proof', 'Stmt', ...)
    row     the aligned-row index inside that field
    ord     position within the row's citation list
    target  a block id, or a tag name
    literal the literal as written

The corpus writes one id per `\\text{}`, so `literal` is always that id. A span
literal is refused by `tests/test_dag.py` because it expands against reading order,
and `resolve_span` is what such a span would mean: its tail may name only a tier, so
`T.BO.0.8-4.3` is completed from the left endpoint's stratum. `store.ingest` calls it
whenever a literal is a range, which keeps a span a readable input and a recorded
`literal` even though the corpus holds none.
"""

import re
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize
from qcorpus.classify import classify, CITE, TAG, TEXT

__all__ = ["collect", "resolve_span", "block_edges", "fields_of"]

_SEP = re.compile(r"\s*[\u2013\u2014-]\s*")


def _index(ordered):
    return {bid: i for i, bid in enumerate(ordered)}


def resolve_span(literal, ordered, strata_of):
    """Expand a range literal to ids, using reading order. Returns [] if not resolvable."""
    parts = _SEP.split(literal)
    if len(parts) != 2:
        return []
    lhs, rhs = parts
    idx = _index(ordered)
    if lhs not in idx:
        return []
    i = idx[lhs]
    if rhs in idx:
        j = idx[rhs]
    else:
        # the tail repeats only tier and seq: complete it from the left endpoint
        m = re.fullmatch(r"(\d+)\.(\d+)", rhs)
        if not m:
            return []
        s = strata_of.get(lhs)
        cand = f"{lhs[0]}.{s}.{m.group(1)}.{m.group(2)}" if s else None
        if cand not in idx:
            return []
        j = idx[cand]
    lo, hi = (i, j) if i <= j else (j, i)
    return ordered[lo:hi + 1]


def collect(blocks):
    """Every citation row for the corpus. `blocks` is the parsed block list."""
    ordered = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    strata_of = {b.id: b.strata for b in blocks}
    rows = []
    for b in blocks:
        for name, raw in b.fields:
            toks, cites, tags = classify(tokenize(raw))
            for c in cites:
                targets = [c["cited"]] if c["cited"] else resolve_span(
                    c["literal"], ordered, strata_of)
                for k, tid in enumerate(targets):
                    rows.append({"kind": "block", "src": b.id, "field": name,
                                 "row": c["row"], "ord": k, "target": tid,
                                 "literal": c["literal"]})
            for t in tags:
                rows.append({"kind": "tag", "src": b.id, "field": name,
                             "row": t["row"], "ord": t["ord"], "target": t["tag"],
                             "literal": t["tag"]})
    return rows, ordered


def block_edges(rows):
    """(src, target, row) for internal citations only, expanded."""
    return [(r["src"], r["target"], r["row"]) for r in rows if r["kind"] == "block"]


def fields_of(blocks):
    return {b.id: [k for k, _ in b.fields] for b in blocks}