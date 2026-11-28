"""The corpus's own capacity law, applied to the corpus's own citation DAG.

Reading order is the tick order: a block's tick is its depth in the DAG, one more
than the deepest block it cites. Each block is a site; its degree `n` is the number
of distinct blocks it cites plus the number that cite it. The law the corpus states
then applies to it unchanged:

    D_tau(n) = 2^(n+1),  C_q = 16,  O(n) = max(0, D_tau(n) - C_q)

so a site touching four or more other blocks overflows, exactly as a vertex of
degree four overflows in `T.QB.0.15` / `T.BT.3.2`.

The ledger is also Godel-encoded: with blocks in reading order, the edge set is the
squarefree product of the primes at the indices it occupies, so its information
content is `sum log2 p` over the edges, and the adjacency pattern alone carries
`log2 C(n^2, m)` bits. `G` itself is never materialised.
"""

import collections
import math

__all__ = ["CQ", "primes", "ledger"]

CQ = 16


def primes(n):
    """First n primes, by sieve."""
    if n < 1:
        return []
    limit = 20 if n < 8 else int(n * (math.log(n) + math.log(math.log(n)))) + 10
    while True:
        sieve = bytearray([1]) * limit
        sieve[0:2] = b"\x00\x00"
        for i in range(2, int(limit ** 0.5) + 1):
            if sieve[i]:
                sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
        out = [i for i in range(limit) if sieve[i]]
        if len(out) >= n:
            return out[:n]
        limit *= 2


def ledger(blocks, edges):
    """The ledger of a citation DAG.

    `blocks` is `[(id, strata)]` in reading order, `edges` is `[(src, target)]` over
    distinct targets. Returns the tick and degree of every site, the sites above the
    cap, the per-stratum summary, and the two information counts.
    """
    ids = [bid for bid, _ in blocks]
    index = {bid: i for i, bid in enumerate(ids)}
    strata = dict(blocks)

    out = collections.defaultdict(set)
    into = collections.defaultdict(set)
    for src, target in edges:
        if src != target:
            out[src].add(target)
            into[target].add(src)

    # reading order is already topological, so one pass gives the depth
    tick = {}
    for bid in ids:
        tick[bid] = 1 + max((tick[c] for c in out[bid]), default=-1)

    deg = {bid: len(out[bid]) + len(into[bid]) for bid in ids}
    over = sorted((bid for bid in deg if deg[bid] >= 4), key=lambda b: (-deg[b], b))

    n = len(ids)
    ps = primes(n * n)
    log2G = 0.0
    for bid in ids:
        for c in out[bid]:
            i, j = index[bid], index[c]
            # the pair (i, j) with the earlier block first: reading order is
            # topological, so a citation always runs from the lower index up
            log2G += math.log2(ps[i * n + j] if i < j else ps[j * n + i])
    log2G = log2G / 2                      # each edge counted from both ends
    m = sum(len(v) for v in out.values())
    log2C = (math.lgamma(n * n + 1) - math.lgamma(m + 1)
             - math.lgamma(n * n - m + 1)) / math.log(2)

    per_stratum = []
    for st in ("AX", "BT", "QB", "BO", "FR", "HD", "AT", "IT"):
        got = [b for b in ids if strata.get(b) == st or (st == "AX" and b.startswith("A."))]
        if not got:
            continue
        per_stratum.append({
            "stratum": st, "blocks": len(got),
            "edges": sum(len(out[b]) for b in got),
            "max_degree": max(deg[b] for b in got),
            "max_tick": max(tick[b] for b in got),
            "overflows": sum(1 for b in got if deg[b] >= 4),
        })

    return {
        "blocks": n, "edges": len(edges), "distinct_edges": m,
        "max_tick": max(tick.values()) if tick else 0,
        "tick": tick, "degree": deg, "out": {k: sorted(v) for k, v in out.items()},
        "into": {k: sorted(v) for k, v in into.items()},
        "overflows": over,
        "log2_G": log2G, "log2_C": float(log2C),
        "per_stratum": per_stratum,
        "worst": max(deg.values()) if deg else 0,
    }
