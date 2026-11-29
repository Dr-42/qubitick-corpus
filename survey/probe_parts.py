"""Part-level probe for the batch tags.

Splits a batch tag's statement at its numbered $$(n) markers, scores every
part against the new corpus with the same matcher as build_survey.py, and
prints the loci plus the sharp atoms behind each hit.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/dsh/genspace/qubitick_db")
sys.path.insert(0, HERE)
from matcher import Matcher, tokens_of          # noqa: E402
from build_survey import parse_old, body_of     # noqa: E402

BATCH = ["BM.148", "BM.149", "BM.150", "BM.151", "BM.152"]
# a numbered part of a digest statement: $$(1)\quad ... $$(2)\quad ...
PART = re.compile(r"\$\$\(\s*(\d+)\s*\)")
SUB = re.compile(r"\(\\mathrm\s*\{?\s*(i{1,3}|iv|v|vi)\s*\}?\s*\)")


def main():
    old = {r["tag"]: r for r in parse_old()}
    blocks = json.load(open(os.path.join(HERE, "new_blocks.json")))

    def ntext(b):
        return " ".join([str(b["symbol"])] +
                        [str(v) for k, v in b["fields"].items()
                         if k in ("Stmt", "Type", "Sema")])
    mt = Matcher(blocks, ntext)

    for tag in BATCH:
        body = body_of(old[tag]["statement"])
        marks = list(PART.finditer(body))
        chunks = []
        if not marks:
            chunks.append(("whole", body))
        else:
            for i, m in enumerate(marks):
                end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
                chunks.append((m.group(1), body[m.end():end]))
            chunks.insert(0, ("0", body[:marks[0].start()]))
        print("#" * 72)
        print("TAG", tag, "atoms", len(tokens_of(body)), "parts", len(chunks))
        agg = {}
        for label, chunk in chunks:
            toks = tokens_of(chunk)
            if len(toks) < 4:
                continue
            hits = mt.score_tiers(toks, topn=3)
            if not hits:
                print(f"  ({label}) no-hit atoms={len(toks)}")
                continue
            for h in hits:
                agg[h["id"]] = agg.get(h["id"], 0) + h["score"]
            line = "   ".join(
                f"{h['id']} {h['score']:.2f} n={h['n_shared']} "
                f"{[e['atom'] for e in h['sharp'][:4]]}" for h in hits)
            print(f"  ({label}) atoms={len(toks)} -> {line}")
        top = sorted(agg.items(), key=lambda x: -x[1])[:8]
        print("  AGG:", [(k, round(v, 2)) for k, v in top])
        if tag in ("BM.148", "BM.149", "BM.150", "BM.151", "BM.152"):



if __name__ == "__main__":
    main()
