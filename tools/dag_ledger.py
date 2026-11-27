#!/usr/bin/env python3
"""Apply the corpus's own capacity law to the corpus's citation DAG.

Reading order is the tick order: a block's tick is its depth in the DAG, one more
than the deepest block it cites. Each block is a site; its degree n is the number
of distinct blocks it cites plus the number that cite it. The corpus's own law
then applies to it unchanged:

    D_tau(n) = 2^(n+1),  C_q = 16,  O(n) = max(0, D_tau(n) - C_q)

so a site carrying four or more citations overflows the capacity exactly as a
vertex of degree four overflows it in T.QB.0.15 / T.BT.3.2.

The ledger is also Godel-encoded: with blocks in reading order, block i's
out-neighbour set is a bitmask a_i, and the ledger's number is G = prod p_i^a_i.
G is not materialised -- it has astronomically many bits -- so its information
content, log2 G = sum a_i log2 p_i, is reported instead, the same quantity the
corpus counts in everywhere else.
"""
import collections
import math
import sys


sys.path.insert(0, ".")
from qcorpus import db, store

SRC = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"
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


def main():
    conn = db.create()
    store.ingest(conn, [SRC], ANN)
    blocks = [(r["id"], r["strata"]) for r in
              conn.execute("SELECT id, strata FROM block ORDER BY ord")]
    index = {bid: i for i, (bid, _) in enumerate(blocks)}
    strata = dict(blocks)

    out = collections.defaultdict(set)
    into = collections.defaultdict(set)
    for r in conn.execute("SELECT block_id, target FROM citation WHERE kind='block'"):
        if r["block_id"] != r["target"]:
            out[r["block_id"]].add(r["target"])
            into[r["target"]].add(r["block_id"])

    # tick order: depth in the DAG. Reading order is already topological, so one pass.
    tick = {}
    for bid, _ in blocks:
        tick[bid] = 1 + max((tick[c] for c in out[bid]), default=-1)

    deg = {bid: len(out[bid]) + len(into[bid]) for bid, _ in blocks}
    over = sorted((bid for bid in deg if deg[bid] >= 4), key=lambda b: (-deg[b], b))

    # Godel encoding: linearise the ordered pairs (i, j), i < j, and encode the edge
    # set as the squarefree product of the primes at the indices it occupies. The
    # exponent is 1 per edge, so the number grows with the ledger's info, not with
    # a bitmask sitting in an exponent.
    n = len(blocks)
    ps = primes(n * n)
    log2G = 0.0
    for bid, _ in blocks:
        for c in out[bid]:
            i, j = index[bid], index[c]
            if i < j:
                log2G += math.log2(ps[i * n + j])
            else:
                log2G += math.log2(ps[j * n + i])
    log2G = log2G / 2                      # each edge counted from both ends
    m = sum(len(v) for v in out.values())
    # the pattern's own counting content: how many ways to place m edges among n^2 slots
    log2C = (math.lgamma(n * n + 1) - math.lgamma(m + 1)
             - math.lgamma(n * n - m + 1)) / math.log(2)

    print(f"blocks {len(blocks)}  citation edges {sum(len(v) for v in out.values())}  "
          f"max tick {max(tick.values())}")
    print(f"ledger Godel number  log2 G = {log2G:.0f} bits  "
          f"({log2G / len(blocks):.0f} bits per block; capacity {CQ})")
    print(f"adjacency pattern    log2 C(n^2, m) = {float(log2C):.0f} bits  "
          f"({float(log2C) / len(blocks):.0f} bits per block)")

    print("\n  stratum  blocks  edges  max deg  max tick  overflow sites")
    for st in ("AX", "BT", "QB", "BO", "FR", "HD", "AT", "IT"):
        ids = [b for b, s in blocks if (s == st) or (st == "AX" and b.startswith("A."))]
        if not ids:
            continue
        edges = sum(len(out[b]) for b in ids)
        mx = max(deg[b] for b in ids)
        mt = max(tick[b] for b in ids)
        ov = sum(1 for b in ids if deg[b] >= 4)
        print(f"  {st:>7}  {len(ids):6d}  {edges:5d}  {mx:7d}  {mt:8d}  {ov:14d}")

    print(f"\nsites above the cap (degree >= 4): {len(over)} of {len(blocks)}")
    for bid in over[:12]:
        print(f"  {bid:12s} n={deg[bid]:2d}  D_tau={2 ** (deg[bid] + 1):6d}  "
              f"O={max(0, 2 ** (deg[bid] + 1) - CQ):6d}  tick={tick[bid]}")
    if len(over) > 12:
        print(f"  ... {len(over) - 12} more")
    print(f"\nworst site: n={max(deg.values())}, D_tau={2 ** (max(deg.values()) + 1)}")


if __name__ == "__main__":
    main()