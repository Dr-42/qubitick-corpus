"""Finalise batch 2: strict declaration-grade rule over the brief.

A locus is declaration-grade when it carries a *sharp* name (df <= SHARP) or
two or more of the tag's rare names.  carried = exactly one such locus;
folded = two or more; absent = none.  Hand adjudication then overrides single
entries after reading (see the OVERRIDES table).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/dsh/genspace/qubitick_db")
sys.path.insert(0, HERE)
import idents as I                      # noqa: E402

SHARP = 5
CARRIED_SHARE = 0.55

# hand verdicts, set after reading the loci (empty until then)
OVERRIDES = {}


def df_of(Id, name):
    return Id.df.get(name)


def grade(L, want_names, df):
    """(is declaration-grade, sharp names, counts) for one locus row."""
    names = [n for n in L["matched"] if n in want_names]
    sharp = [n for n in names if df.get(n, 99) <= SHARP]
    return (bool(sharp) or len(names) >= 2), sharp, names


def main():
    brief = json.load(open(os.path.join(HERE, "batch2_brief.json")))
    Id = I.load()
    init = json.load(open(os.path.join(HERE, "new_blocks.json")))
    ntex = {b["id"]: str(b["symbol"]) for b in init}
    out = []
    for r in brief:
        want = set(r["rare_ids"])
        df = {t: df_of(Id, t) for t in want}
        loci = [L for L in r["loci"]
                if (bool([n for n in L["matched"] if df.get(n, 99) <= SHARP])
                    or len([n for n in L["matched"] if n in want]) >= 2)]
        verdict = ("absent" if not loci else
                   "carried" if len(loci) == 1 else "folded")
        if r["tag"] in OVERRIDES:
            verdict = OVERRIDES[r["tag"]][0]
        out.append({
            "tag": r["tag"], "title": r["title"], "tok_score": r["tok_score"],
            "verdict": verdict,
            "loci": [L["id"] for L in loci[:4]],
            "loci_detail": [{"id": L["id"], "recall": L["recall"],
                             "matched": [f"{n}[{df.get(n)}]" for n in L["matched"][:8]],
                             "hdr": L["matched"] and L["hdr"]}
                            for L in loci[:4]],
            "nearest": r["tok_nearest"],
            "n_rare_names": r["n_rare"],
            "rarest": r["rare_ids"][:6],
            "provisional": r["provisional"],
            "override": OVERRIDES.get(r["tag"]),
        })
    json.dump(out, open(os.path.join(HERE, "_batch2_table.json"), "w"),
              ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter(o["verdict"] for o in out))
    for o in out:
        mark = "!" if o["override"] else " "
        print(f"{mark}{o['tag']:10s} {o['verdict']:9s} n={o['n_rare_names']:2d} "
              f"{o['rarest'][:4]} -> {o['loci'][:3] if o['loci'] else 'near='+str(o['nearest'])}")


if __name__ == "__main__":
    main()
