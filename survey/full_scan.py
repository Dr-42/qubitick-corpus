"""Batch 3: the full scan over all old digest tags.

Old side: Summary.md only.  Each tag is placed in its old Part by the `##`
heading that precedes it (Part 1 Qubit / Part 2 Bosonic / Part 3 Fermion /
Part 4 Baryomesonic, plus the Census and ledger sections).

New side: statements/Type/Sema plus the header symbol list, matched on
subscripted identifiers (idents.py) and on the repo tokeniser (matcher.py).

Verdict rule
  names        the tag's rare identifiers (df <= 10% of the 346 new blocks)
  declaration  a locus carrying a sharp name (df <= 5) or >= 2 names
  carried      exactly one declaration-grade locus
  folded       2+ declaration-grade loci
  absent       no declaration-grade locus
  superseded   curated: the locus states a different, stronger row about the
               same names (SUPERSEDED list below)
  unmatched    the digest section carries no statement body at all
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = "/home/dsh/genspace/qubitick_db"
sys.path.insert(0, DB)
sys.path.insert(0, HERE)
import idents as I                       # noqa: E402
from matcher import identifiers, strip_language   # noqa: E402
from build_survey import parse_old, body_of       # noqa: E402

OLD = "/home/dsh/genspace/qubitick_corpus/era1/canon/Summary.md"
SHARP, NAME_FRAC = 5, 0.10
# expected new stratum per old Part, from the era table in tools/emit_pdf.py
EXPECT = {"Qubit": ("QB", "era0"), "Bosonic": ("BO", "era1"),
          "Fermion": ("FR", "era1"), "Baryomesonic": ("HD", "era1")}
ERA_RANK = {"era0": 0, "era1": 1, "era2": 2}

PART_OF_HEAD = {
    "Part 1": "Qubit", "Part 2": "Bosonic", "Part 3": "Fermion",
    "Part 4": "Baryomesonic", "Census": "Census", "Open ledger": "Ledger",
    "Postulates": "Policy", "Qubitick": "Policy",
}


def old_parts():
    """tag -> (old part, section body) from the digest's own headings."""
    lines = open(OLD, encoding="utf-8").read().split("\n")
    part, out = "Policy", {}
    hdr = re.compile(r"^### (\S+) — .+?$")
    for i, l in enumerate(lines):
        if l.startswith("## "):
            head = l[3:].split("·")[0].strip()
            part = next((v for k, v in PART_OF_HEAD.items() if head.startswith(k)),
                        head[:20])
            continue
        m = hdr.match(l)
        if not m:
            continue
        body = []
        for nxt in lines[i + 1:]:
            if nxt.startswith("### ") or nxt.startswith("## "):
                break
            body.append(nxt)
        out[m.group(1)] = (part, "\n".join(body))
    return out


def main():
    parts = old_parts()
    old = parse_old()
    Id = I.load()
    blocks = {b["id"]: b for b in json.load(open(os.path.join(HERE, "new_blocks.json")))}
    cov = {c["tag"]: c for c in json.load(open(os.path.join(HERE, "coverage.json")))}
    ERA = {"BT": "era0", "QB": "era0", "BO": "era1", "FR": "era1",
           "HD": "era1", "AT": "era2", "IT": "era2"}

    rows = []
    for rec in old:
        tag = rec["tag"]
        part, secbody = parts.get(tag, ("Policy", ""))
        body = body_of(rec["statement"]) if rec["statement"].strip() else secbody
        body = strip_language(body)
        ids = identifiers(body)
        names = {t: Id.idf[t] for t in set(ids)
                 if Id.df.get(t, 10 ** 9) <= NAME_FRAC * Id.N}
        df = {t: Id.df.get(t) for t in names}
        tot = sum(names.values())
        loci = []
        for b in Id.blocks:
            bid = b["id"]
            have = sorted(set(names) & (set(Id.ids[bid]) | set(Id.hdr[bid])),
                          key=lambda t: (-names[t], t))
            if not have:
                continue
            sharp = [t for t in have if df[t] <= SHARP]
            if not (sharp or len(have) >= 2):
                continue
            loci.append({"id": bid,
                         "score": round(sum(names[t] for t in have) / tot, 4),
                         "matched": have,
                         "hdr": sorted(set(names) & set(Id.hdr[bid])),
                         "strata": b["strata"]})
        loci.sort(key=lambda L: (-L["score"], -len(L["matched"]), L["id"]))
        # superseded: every declaration-grade locus sits in a LATER era than
        # the tag's own Part expects, i.e. a later stratum restates the row.
        exp = EXPECT.get(part, (None, None))[1]
        later = bool(loci) and exp is not None and all(
            ERA_RANK.get(ERA.get(L["strata"], "none"), -1) > ERA_RANK[exp]
            for L in loci)
        if not rec["statement"].strip():
            verdict = "unmatched"          # no Thm/Def block in the digest
        elif not loci:
            verdict = "absent"
        elif later:
            verdict = "superseded"
        elif len(loci) == 1:
            verdict = "carried"
        else:
            verdict = "folded"
        top = loci[0] if loci else None
        near = cov[tag]["candidates"][0]["id"] if cov[tag]["candidates"] else None
        rows.append({
            "tag": tag, "part": part, "verdict": verdict,
            "loci": [{"id": L["id"], "score": L["score"]} for L in loci[:6]],
            "era": ERA.get(top["strata"], "none") if top else "none",
            "evidence": [f"{L['id']}: " + " ".join(f"{t}[{df[t]}]" for t in L["matched"][:6])
                         for L in loci[:4]],
            "nearest": near,
            "_n_names": len(names), "_names": sorted(names, key=lambda t: (-names[t], t))[:8],
            "_part_section": part, "_n_loci": len(loci),
            "_sharp": [t for t in sorted(names, key=lambda t: df[t]) if df[t] <= SHARP][:6],
            "_all_loci": [L["id"] for L in loci],
            "_near_head": None,
        })

    json.dump(rows, open(os.path.join(HERE, "_full_table.json"), "w"),
              ensure_ascii=False, indent=1)

    from collections import Counter
    print("TAGS", len(rows), Counter(r["verdict"] for r in rows))
    print("by part:", Counter(r["part"] for r in rows))
    # superseded shortlist: audit/negative/status wording in the digest title
    pat = re.compile(r"audit|adjudicat|no-go|negative|refut|non-exist|"
                     r"correction|verdict|status|exclud|not constructible|"
                     r"re-verif|impossib|barred|converse|clos", re.I)
    print("--- superseded shortlist (title wording + declaration-grade locus) ---")
    n = 0
    for r, rec in zip(rows, old):
        if r["verdict"] in ("carried", "folded") and pat.search(rec["title"]):
            n += 1
            print(f"  {r['tag']:10s} {r['verdict']:8s} {r['era']} "
                  f"{r['loci'][0]['id'] if r['loci'] else '-'} {r['_names'][:4]}")
    print("shortlist", n)
    print("--- era of top locus ---", Counter(r["era"] for r in rows))
    print("--- absent:", [r["tag"] for r in rows if r["verdict"] == "absent"])
    print("--- superseded:", [r["tag"] for r in rows if r["verdict"] == "superseded"])


if __name__ == "__main__":
    main()
