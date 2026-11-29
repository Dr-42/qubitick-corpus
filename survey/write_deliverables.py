"""Write the batch-3 deliverables.

verdicts.json      539 objects: {tag, verdict, loci:[{id,score}], era, evidence, nearest}
verdicts.md        the full table, grouped by old Part, then by verdict
coverage_by_era.md the reverse direction: per new era and stratum
holes.md           every absent tag, lost mathematics vs lost framing/ledger
"""

import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/dsh/genspace/qubitick_db")

ERA = {"BT": "era0", "QB": "era0", "BO": "era1", "FR": "era1",
       "HD": "era1", "AT": "era2", "IT": "era2"}
ERA_LABEL = {"era0": "Era 0 Informational", "era1": "Era 1 Subatomic",
             "era2": "Era 2 Chemical", "none": "—"}
PART_ORDER = ["Qubit", "Bosonic", "Fermion", "Baryomesonic", "Census", "Policy"]
VERDICT_ORDER = ["carried", "folded", "superseded", "absent", "unmatched"]
BT_OVERLAP = {}          # coincidence note per BT-block claimant, filled below

# hand-assigned supersessions, verified by reading (audit/verification rows whose
# derived row now stands in a later-era block, with no home of their own)
SUPERSEDED_EXTRA = {}


def labels():
    """tag -> the digest's own block label (Thm / Def / Verdict / ...)."""
    import re
    txt = open("/home/dsh/genspace/qubitick_corpus/era1/canon/Summary.md",
               encoding="utf-8").read()
    out = {}
    for ch in re.split(r"(?m)^### ", txt)[1:]:
        head, _, rest = ch.partition("\n")
        m = re.match(r"(\S+) — ", head)
        if not m:
            continue
        lab = re.search(r"^\*\*([A-Za-z ]+)\.\*\*", rest, re.M)
        out[m.group(1)] = lab.group(1) if lab else "—"
    return out


def main():
    rows = json.load(open(os.path.join(HERE, "_full_table.json")))
    labs = labels()
    for r in rows:
        r["_label"] = labs.get(r["tag"], "—")
    blocks = json.load(open(os.path.join(HERE, "new_blocks.json")))
    bmap = {b["id"]: b for b in blocks}
    for r in rows:
        if r["tag"] in SUPERSEDED_EXTRA:
            r["verdict"] = "superseded"
            r["_superseded_by"] = SUPERSEDED_EXTRA[r["tag"]]

    def is_bt(bid):
        return bmap[bid]["strata"] == "BT"

    # a BT locus is a coincidental symbol overlap, not a home
    def homeloci(r):
        return [L for L in r["_all_loci"] if not is_bt(L)]

    for r in rows:
        # drop BT loci from the record: an overlap is not a home
        if r["verdict"] in ("carried", "folded"):
            r["loci"] = [L for L in r["loci"] if not is_bt(L["id"])]
        cas = [L for L in r["_all_loci"] if is_bt(L)]
        if cas and r["verdict"] in ("carried", "folded", "superseded"):
            BT_OVERLAP.setdefault(r["tag"], cas)
    # recompute verdicts on the overlap-free locus set
    for r in rows:
        if r["verdict"] == "unmatched":
            continue
        home = homeloci(r)
        if r["verdict"] == "superseded":
            continue
        if not home:
            r["verdict"] = "absent"
            r["loci"] = []
        elif len(home) == 1:
            r["verdict"] = "carried"
            r["loci"] = [L for L in r["loci"] if L["id"] in home]
        else:
            r["verdict"] = "folded"
            r["loci"] = [L for L in r["loci"] if L["id"] in home] or \
                [{"id": L, "score": 0.0} for L in home]

    # ---------------- verdicts.json
    out = []
    for r in rows:
        out.append({
            "tag": r["tag"],
            "verdict": r["verdict"],
            "loci": [{"id": L["id"], "score": L["score"]} for L in r["loci"]],
            "era": r["era"] if r["loci"] else "none",
            "evidence": r["evidence"],
            "nearest": r["nearest"],
        })
    json.dump(out, open(os.path.join(HERE, "verdicts.json"), "w"),
              ensure_ascii=False, indent=1)

    cnt = Counter(r["verdict"] for r in rows)
    print("final verdicts:", dict(cnt))

    # ---------------- verdicts.md
    with open(os.path.join(HERE, "verdicts.md"), "w") as fh:
        fh.write("# Verdicts — all 539 old digest tags\n\n")
        fh.write("Rule: names = the tag's rare subscripted identifiers "
                 "(df <= 10% of the 346 new blocks); a locus is declaration-grade "
                 "when it carries a sharp name (df <= 5) or >= 2 names. "
                 "carried = one such locus; folded = 2+; absent = none; "
                 "superseded = every locus in a later era than the tag's Part; "
                 "unmatched = the digest section carries no statement block.\n"
                 "A `BT` hit is reported as an overlap, never as a home.\n\n")
        fh.write("| tag | verdict | era | loci (score) | evidence (names[df]) |\n")
        fh.write("|---|---|---|---|---|\n")
        for part in PART_ORDER:
            fh.write(f"\n## {part}\n\n")
            for v in VERDICT_ORDER:
                sel = [r for r in rows if r["part"] == part and r["verdict"] == v]
                if not sel:
                    continue
                fh.write(f"### {part} · {v} ({len(sel)})\n\n")
                for r in sorted(sel, key=lambda x: x["tag"]):
                    loci = "; ".join(f"{L['id']} {L['score']:.2f}"
                                     for L in r["loci"]) or "—"
                    ev = " | ".join(r["evidence"]) or "—"
                    fh.write(f"| {r['tag']} | {v} | {r['era']} | {loci} | {ev} |\n")
                fh.write("\n")

    # ---------------- coverage_by_era.md
    accounted = set()
    claimers = defaultdict(list)
    for r in rows:
        if r["verdict"] in ("carried", "folded", "superseded"):
            for L in r["loci"]:
                accounted.add(L["id"])
                claimers[L["id"]].append(r["tag"])
    per = defaultdict(lambda: [0, 0])
    newonly = defaultdict(list)
    for b in blocks:
        e = ERA.get(str(b["strata"]), "none")
        per[e][0] += 1
        if b["id"] in accounted:
            per[e][1] += 1
        else:
            newonly[e].append(b["id"])
    per_st = defaultdict(lambda: [0, 0])
    for b in blocks:
        st = str(b["strata"])
        per_st[st][0] += 1
        if b["id"] in accounted:
            per_st[st][1] += 1
    with open(os.path.join(HERE, "coverage_by_era.md"), "w") as fh:
        fh.write("# Coverage by new era (reverse direction)\n\n")
        fh.write("accounted = the block is a declaration-grade locus of at least "
                 "one old tag with verdict carried/folded/superseded.\n\n")
        fh.write("| era | blocks | accounted | new-only |\n|---|---|---|---|\n")
        for e in ("era0", "era1", "era2", "none"):
            n, a = per[e]
            fh.write(f"| {ERA_LABEL[e]} | {n} | {a} | {n - a} |\n")
        fh.write("\n## Era 0 split\n\n| stratum | blocks | accounted | new-only |\n|---|---|---|---|\n")
        for st in ("BT", "QB"):
            n, a = per_st[st]
            fh.write(f"| {st} | {n} | {a} | {n - a} |\n")
        fh.write("\n## Other strata\n\n| stratum | era | blocks | accounted | new-only |\n"
                 "|---|---|---|---|---|\n")
        for st in ("BO", "FR", "HD", "AT", "IT"):
            n, a = per_st[st]
            fh.write(f"| {st} | {ERA[st]} | {n} | {a} | {n - a} |\n")
        fh.write("\n## New-only blocks outside BT\n\n")
        ids = sorted(x for e, v in newonly.items() if e != "era0" for x in v)
        for bid in ids:
            b = bmap[bid]
            fh.write(f"- `{bid}` ({b['kind']}, {b['strata']}) `{b['symbol']}`\n")
        fh.write(f"\ncount: {len(ids)}\n")
        fh.write("\n## BT overlap claims (coincidental symbol overlap, not homes)\n\n")
        for tag, cas in sorted(BT_OVERLAP.items()):
            r = next(x for x in rows if x["tag"] == tag)
            ev = [e for e in r["evidence"] if e.split(":")[0] in cas]
            fh.write(f"- `{tag}` -> {', '.join(cas)} | overlap on: "
                     f"{'; '.join(ev) or '—'} (scored low, not a home)\n")
        fh.write(f"\ncount: {len(BT_OVERLAP)}\n")

    # ---------------- holes.md
    holes = [r for r in rows if r["verdict"] in ("absent", "unmatched")]
    # framing/ledger = the tag states a convention, definition, verdict or
    # ledger row: no equation of its own is lost.  mathematics = a Thm row.
    conv = lambda t: t.startswith("CT0.")        # the digest's own conventions
    frames = [r for r in holes if r["part"] in ("Policy", "Ledger")
              or r["verdict"] == "unmatched" or r["_label"] != "Thm"
              or conv(r["tag"])]
    maths = [r for r in holes if r not in frames]
    with open(os.path.join(HERE, "holes.md"), "w") as fh:
        fh.write("# Holes — old tags with no declaration-grade home\n\n")
        fh.write("Each line: tag ; the names that identify it ; the nearest new "
                 "block and what that block states instead.\n\n")
        fh.write(f"## Lost mathematics, Thm rows ({len(maths)})\n\n")
        for r in sorted(maths, key=lambda x: x["tag"]):
            near = r["nearest"] or "—"
            head = (r["_near_head"] or "").strip()
            fh.write(f"- `{r['tag']}` | need: {' '.join(r['_names'][:5])} | "
                     f"nearest `{near}` states: {head[:150]}\n")
        fh.write(f"\n## Lost framing / ledger, convention/definition/verdict "
                 f"rows ({len(frames)})\n\n")
        for r in sorted(frames, key=lambda x: x["tag"]):
            near = r["nearest"] or "—"
            head = (r["_near_head"] or "").strip()
            fh.write(f"- `{r['tag']}` | need: {' '.join(r['_names'][:5])} | "
                     f"nearest `{near}` states: {head[:150]}\n")

    print("accounted blocks:", len(accounted), "new-only:", 346 - len(accounted))
    print("eras:", {k: f"{v[1]}/{v[0]}" for k, v in sorted(per.items())})
    print("BT", per_st["BT"], "QB", per_st["QB"])
    print("new-only outside BT:", len([x for e, v in newonly.items() if e != "era0" for x in v]))
    print("holes: maths", len(maths), "framing", len(frames))
    print("by part accounted:", {k: f"{v[1]}/{v[0]}" for k, v in
          sorted(defaultdict(lambda: [0, 0]).items())} if False else
          {p: f"{sum(1 for r in rows if r['part'] == p and r['verdict'] in ('carried','folded','superseded'))}/{sum(1 for r in rows if r['part'] == p)}"
           for p in PART_ORDER})


if __name__ == "__main__":
    main()
