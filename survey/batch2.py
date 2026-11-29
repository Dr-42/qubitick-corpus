"""Batch-2 brief v2: declaration-grade identifier loci.

A tag's *rare identifiers* (living in <= RARE_FRAC of the new blocks) are its
names; generic indices (k_1, T_0, log_2) are not allowed to create a locus.
Verdict rule, applied mechanically and then reviewed:

  absent      no new block carries any of the tag's rare identifiers
  carried     one locus holds >= CARRIED of the rare-identifier weight
  folded      2+ loci hold rare identifiers and together >= 2/5 of the weight
  superseded  a locus states a different claim about the same rare names

Prints, per tag, the loci with the rare identifiers that produced them, and for
a tag with no locus the nearest token-level block with its statement head.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/dsh/genspace/qubitick_db")
sys.path.insert(0, HERE)
import idents as I                     # noqa: E402
from matcher import identifiers        # noqa: E402
from build_survey import parse_old, body_of   # noqa: E402

CUT, LIMIT = 0.40, 60
CARRIED = 0.60
FOLDED = 0.40
RARE = 0.10


def rare_rank(Id, ids):
    """idf-weighted recall over the tag's rare identifiers only."""
    want = {t: Id.idf[t] for t in set(ids)
            if Id.df.get(t, 10 ** 9) <= RARE * Id.N}
    tot = sum(want.values())
    if not tot:
        return [], {}
    rows = []
    for b in Id.blocks:
        bid = b["id"]
        have = (set(Id.ids[bid]) | set(Id.hdr[bid])) & set(want)
        if not have:
            continue
        hit = sorted(have, key=lambda t: (-want[t], t))
        rows.append({"id": bid, "recall": round(sum(want[t] for t in have) / tot, 4),
                     "n": len(have), "matched": hit,
                     "hdr": sorted(set(Id.hdr[bid]) & set(want),
                                   key=lambda t: (-want[t], t))})
    rows.sort(key=lambda r: (-r["recall"], -r["n"], r["id"]))
    return rows, want


def main():
    cov = {c["tag"]: c for c in json.load(open(os.path.join(HERE, "coverage.json")))}
    blocks = json.load(open(os.path.join(HERE, "new_blocks.json")))
    btext = {b["id"]: " ".join([str(b["symbol"])] +
                               [str(v) for k, v in b["fields"].items()
                                if k in ("Stmt", "Type", "Sema")]) for b in blocks}
    scored = sorted(cov.items(), key=lambda kv: (
        (kv[1]["candidates"][0]["score"] if kv[1]["candidates"] else 0.0), kv[0]))
    low = [(t, c) for t, c in scored if
           (c["candidates"][0]["score"] if c["candidates"] else 0.0) < CUT]
    sel = low[:LIMIT]
    Id = I.load()
    old = {r["tag"]: r for r in parse_old()}

    out = []
    for tag, c in sel:
        body = body_of(old[tag]["statement"])
        ids = identifiers(body)
        rare = Id.rare_ids(ids, n=12)
        rows, want = rare_rank(Id, ids)
        top = rows[:3]
        tot_cov = sum(r["recall"] for r in top)
        if not rows:
            verdict = "absent"
        elif top[0]["recall"] >= CARRIED:
            verdict = "carried"
        elif len(rows) == 1:
            verdict = "carried" if top[0]["recall"] >= FOLDED else "absent"
        else:
            verdict = "folded" if tot_cov >= FOLDED else "absent"
        near = c["candidates"][0]["id"] if c["candidates"] else None
        out.append({
            "tag": tag, "title": c["title"],
            "tok_score": round(c["candidates"][0]["score"], 4) if c["candidates"] else 0.0,
            "n_ids": len(set(ids)), "rare_ids": rare,
            "n_rare": len([t for t in set(ids)
                           if Id.df.get(t, 10 ** 9) <= RARE * Id.N]),
            "rare_with_df": [[t, Id.df.get(t)] for t in rare],
            "loci": top, "tok_nearest": near,
            "nearest_head": (btext[near][:260] if near else None),
            "provisional": verdict,
        })

    json.dump(out, open(os.path.join(HERE, "batch2_brief.json"), "w"),
              ensure_ascii=False, indent=1)
    print("selected", len(sel), "of", len(low))
    for r in out:
        head = (f"{r['tag']:10s} {r['provisional']:8s} tok={r['tok_score']:.3f} "
                f"rarenames={r['n_rare']:2d} {r['rare_ids'][:4]}")
        print(head)
        for L in r["loci"]:
            print(f"      -> {L['id']:12s} rec={L['recall']:.2f} n={L['n']} " +
                  " ".join(f"{x}[{Id.df.get(x)}]" for x in L['matched'][:6]) +
                  ("  HDR:" + ",".join(L['hdr'][:4]) if L['hdr'] else ""))
        if not r["loci"]:
            print(f"      == nearest {r['tok_nearest']}: {(r['nearest_head'] or '')[:150]}")


if __name__ == "__main__":
    main()
