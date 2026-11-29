"""Numbers for the batch-3 report: verdicts, era accounting, lists."""

import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ERA = {"BT": "era0", "QB": "era0", "BO": "era1", "FR": "era1",
       "HD": "era1", "AT": "era2", "IT": "era2"}
ERA_OF = {"era0": "Era 0", "era1": "Era 1", "era2": "Era 2"}


def main():
    rows = json.load(open(os.path.join(HERE, "_full_table.json")))
    blocks = json.load(open(os.path.join(HERE, "new_blocks.json")))
    cov = {c["tag"]: c for c in json.load(open(os.path.join(HERE, "coverage.json")))}

    accounted = set()
    for r in rows:
        if r["verdict"] in ("carried", "folded", "superseded"):
            accounted |= set(r["_all_loci"])
    print("verdicts:", dict(Counter(r["verdict"] for r in rows)))
    print("carried:", [r["tag"] for r in rows if r["verdict"] == "carried"])
    print("superseded:", [r["tag"] for r in rows if r["verdict"] == "superseded"])
    print("unmatched:", [r["tag"] for r in rows if r["verdict"] == "unmatched"])

    per_era = defaultdict(lambda: [0, 0])
    per_strata = defaultdict(lambda: [0, 0])
    newonly = defaultdict(list)
    for b in blocks:
        e = ERA.get(str(b["strata"]), "none")
        a = b["id"] in accounted
        per_era[e][0] += 1
        per_strata[str(b["strata"])][0] += 1
        if a:
            per_era[e][1] += 1
            per_strata[str(b["strata"])][1] += 1
        else:
            newonly[e].append(b["id"])
    print("per era:", {k: f"{v[1]}/{v[0]} accounted" for k, v in sorted(per_era.items())})
    print("per strata:", {k: f"{v[1]}/{v[0]}" for k, v in sorted(per_strata.items())})
    print("new-only outside BT:", sorted(x for k, v in newonly.items() if k != "era0"
                                         for x in v if not x.startswith(("D.BT", "T.BT", "M.BT"))))
    print("new-only BT:", sorted(x for x in newonly["era0"] if x[2:4] == "BT"))

    by_part = defaultdict(lambda: [0, 0])
    for r in rows:
        by_part[r["part"]][0] += 1
        if r["verdict"] in ("carried", "folded", "superseded"):
            by_part[r["part"]][1] += 1
    print("by part accounted:", {k: f"{v[1]}/{v[0]}" for k, v in by_part.items()})

    absent = [r for r in rows if r["verdict"] in ("absent", "unmatched")]
    frame = [r for r in absent if r["part"] in ("Policy", "Ledger")
             or r["verdict"] == "unmatched"]
    math_ = [r for r in absent if r not in frame]
    print("absent maths", len(math_), [r["tag"] for r in math_])
    print("absent framing", len(frame), [r["tag"] for r in frame])

    susp = []
    for r in rows:
        if r["verdict"] in ("carried", "folded") and r["_sharp"]:
            c = cov[r["tag"]]
            ts = c["candidates"][0]["score"] if c["candidates"] else 0.0
            if ts < 0.40:
                susp.append((len(r["_sharp"]), r["tag"], round(ts, 3),
                             r["loci"][0]["id"] if r["loci"] else None,
                             r["_sharp"][:3]))
    susp.sort(reverse=True)
    print("SUSPECT low-score-but-located:", susp[:10])
    for r in rows:
        if r["verdict"] == "absent":
            n = r["nearest"]
            head = ""
            for b in blocks:
                if b["id"] == n:
                    head = " ".join(str(v) for k, v in b["fields"].items()
                                    if k in ("Stmt", "Sema"))[:150]
            r["_near_head"] = head
    json.dump(rows, open(os.path.join(HERE, "_full_table.json"), "w"),
              ensure_ascii=False, indent=1)
    print("wrote _full_table.json with nearest heads")


if __name__ == "__main__":
    main()
