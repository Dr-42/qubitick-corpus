"""The dependency graph the corpus implies, which is larger than its citations.

A citation is written where a proof uses something: `[\\text{T.BO.4.3}]` inside a
`Proof:` row. Nothing else writes one, and definitions have no `Proof:`, so a
definition can never emit a citation edge -- the citation graph therefore ends at
every axiom and every definition, the only blocks with no `Proof:` to cite from.

The blocks declare their own symbols in the header (`D.BT.1.1 [\\mathbb{Z},\\mathbb{Q}]`),
so the missing edges are recoverable: a block whose field contains an earlier block's
declared symbol is using that block. This module derives those edges.

Three rules, all stated rather than tuned:

* **an axiom or a definition declares; a theorem or a method states.** A header lists
  the symbols a block is written in, but only kind `A` and kind `D` introduce an
  object, so only they are declarers. Otherwise a later use of `\tau_0` would depend
  on the first theorem that happens to mention it rather than on the block that
  defines it.
* **token-exact, contiguous.** A symbol matches when its token sequence occurs
  verbatim in a field's token sequence. No length threshold, no string prefix: `\le`
  matches `\le` and `\le` alone, and the `\le` inside `\leftarrow` is not a match.
* **nearest earlier declarer wins.** A symbol redeclared later is resolved to the most
  recent block that declares it and reads earlier, which is what a redefinition means.

The two edge sets are not nested -- a proof can cite a block without naming its
symbol, and a definition names symbols no proof brackets -- so the dependency graph
is their union, and that union is what the grounding invariants are stated over.
"""

import collections

from qcorpus.tokenize import tokenize

__all__ = ["DECLARES", "declared", "symbol_edges", "pairs", "roots", "reaching",
           "grounding"]

# the kinds that introduce an object; a theorem or a method only names one
DECLARES = ("A", "D")


def _split_top(text):
    """Split a symbol list at the commas that are outside every brace."""
    out, depth, cur = [], 0, []
    for ch in text or "":
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if ch == "," and depth == 0:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    out.append("".join(cur).strip())
    return [s for s in out if s]


def declared(block):
    """The symbols a block declares in its header, in header order."""
    return _split_top(block.symbol)


def _tokens(text):
    return tuple(t.text for t in tokenize(text))


def _field_tokens(block):
    return {name: _tokens(raw) for name, raw in block.fields}


def symbol_edges(blocks):
    """Every symbol edge, as `(src, field, target, symbol)`.

    One row per symbol a block's field uses. A symbol that some later block
    redeclares resolves to the nearest earlier declarer, which is what a
    redefinition means: the edge points at the definition in force.
    """
    order = sorted(blocks, key=lambda b: b.sort_key)
    index = {b.id: i for i, b in enumerate(order)}
    tokens = {b.id: _field_tokens(b) for b in order}
    declarers = collections.defaultdict(list)      # token sequence -> [(i, id, symbol)]
    by_first = collections.defaultdict(list)       # first token -> [token sequence]
    for i, b in enumerate(order):
        if b.kind not in DECLARES:
            continue
        for sym in declared(b):
            seq = _tokens(sym)
            if not seq:
                continue
            declarers[seq].append((i, b.id, sym))
            if seq not in by_first[seq[0]]:
                by_first[seq[0]].append(seq)

    edges = set()
    for b in order:
        i = index[b.id]
        for name, toks in tokens[b.id].items():
            n = len(toks)
            for pos, first in enumerate(toks):
                for seq in by_first.get(first, ()):
                    k = len(seq)
                    if pos + k > n or toks[pos:pos + k] != seq:
                        continue
                    earlier = [(j, bid, sym) for j, bid, sym in declarers[seq] if j < i]
                    if not earlier:
                        continue
                    _, target, sym = max(earlier, key=lambda d: d[0])
                    edges.add((b.id, name, target, sym))
    return sorted(edges, key=lambda e: (index[e[0]], index[e[2]], e[1], e[3]))


def pairs(edges):
    """The distinct `(src, target)` pairs of an edge list.

    An edge is a `(src, target)` pair or a dict carrying `src` and `target`; a
    symbol edge is a 4-tuple whose first and third entries are the pair.
    """
    out = set()
    for e in edges:
        if isinstance(e, dict):
            src, target = e.get("src"), e.get("target")
        elif len(e) == 4:
            src, target = e[0], e[2]
        else:
            src, target = e[0], e[1]
        if src and target and src != target:
            out.add((src, target))
    return out


def roots(blocks, edges):
    """Blocks with no outgoing edge, in reading order: the graph's atoms."""
    order = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    have = {src for src, _ in pairs(edges)}
    return [bid for bid in order if bid not in have]


def reaching(blocks, edges):
    """Ids that reach a block of kind `A` by following edges forward."""
    by_id = {b.id: b for b in blocks}
    succ = collections.defaultdict(set)
    for src, target in pairs(edges):
        succ[src].add(target)
    atoms = {b.id for b in blocks if b.kind == "A"}
    out, stack = set(atoms), list(atoms)
    while stack:                              # walk the reverse edges once
        cur = stack.pop()
        for src, targets in succ.items():
            if cur in targets and src not in out:
                out.add(src)
                stack.append(src)
    return {bid for bid in by_id if bid in out}


def grounding(blocks, cites):
    """The grounding summary: both graphs, their union, and what the union reaches.

    `cites` is the citation edge list, in any of the shapes `pairs` accepts.
    """
    syms = symbol_edges(blocks)
    cite_pairs = pairs(cites)
    sym_pairs = {(src, target) for src, _, target, _ in syms}
    union = cite_pairs | sym_pairs
    order = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    by_id = {b.id: b for b in blocks}
    reach = reaching(blocks, union)
    defs = [bid for bid in order if by_id[bid].kind == "D"]
    return {
        "blocks": len(order),
        "symbol_edges": len(syms),
        "symbol_pairs": len(sym_pairs),
        "citation_pairs": len(cite_pairs),
        "union_pairs": len(union),
        "symbol_only": len(sym_pairs - cite_pairs),
        "citation_only": len(cite_pairs - sym_pairs),
        "roots": roots(blocks, union),
        "reaching": sorted(reach),
        "unreached": [bid for bid in order if bid not in reach],
        "definitions": len(defs),
        "definitions_with_edge": sum(1 for bid in defs if any(
            src == bid for src, _ in union)),
    }