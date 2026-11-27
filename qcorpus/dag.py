"""Build the corpus DAG from parsed citations.

Edges come only from `cite` tokens, so the graph is deterministic: no naming
convention is guessed at, and ranges expand to their members. Two conditions are
checked, both of which have bitten this corpus before:

    dangling   a cited id that is not a block
    forward    a citation to a block that reads later than the citing one

Reading order is `Block.sort_key`: axioms first, then strata, then tier, then
definitions before theorems at the same point.
"""

import collections

__all__ = ["edges", "order", "violations", "topological"]


def order(blocks):
    """Reading order as a list of ids, with each block's index."""
    ranked = sorted(blocks, key=lambda b: b.sort_key)
    return [b.id for b in ranked], {b.id: i for i, b in enumerate(ranked)}


def edges(blocks, citations_by_block):
    """(src, dst) pairs. `citations_by_block` maps block id to cite rows."""
    out = []
    for b in blocks:
        for c in citations_by_block.get(b.id, []):
            if c["cited"]:
                out.append((b.id, c["cited"], c["row"]))
    return out


def violations(blocks, citations_by_block):
    """Dangling ids and forward references, as two sorted lists."""
    known = {b.id for b in blocks}
    ids, index = order(blocks)
    dangling, forward = set(), set()
    for b in blocks:
        for c in citations_by_block.get(b.id, []):
            cid = c["cited"]
            if not cid:
                continue                      # unresolved range, reported separately
            if cid not in known:
                dangling.add(cid)
            elif index[cid] > index[b.id]:
                forward.add((b.id, cid))
    return sorted(dangling), sorted(forward)


def topological(blocks, citations_by_block):
    """Kahn's algorithm in reading order. Raises on a cycle."""
    known = {b.id for b in blocks}
    ids, index = order(blocks)
    succ = collections.defaultdict(set)
    indeg = collections.Counter()
    for b in blocks:
        for c in citations_by_block.get(b.id, []):
            if c["cited"] in known and c["cited"] != b.id:
                if b.id not in succ[c["cited"]]:
                    succ[c["cited"]].add(b.id)
                    indeg[b.id] += 1
    ready = [i for i in ids if indeg[i] == 0]
    ready.sort(key=lambda i: index[i])
    out = []
    while ready:
        n = ready.pop(0)
        out.append(n)
        for m in sorted(succ[n], key=lambda i: index[i]):
            indeg[m] -= 1
            if indeg[m] == 0:
                ready.append(m)
        ready.sort(key=lambda i: index[i])
    if len(out) != len(ids):
        stuck = sorted(set(ids) - set(out))
        raise ValueError(f"cycle among: {stuck[:10]}")
    return out