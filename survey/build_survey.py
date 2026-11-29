"""Coverage survey builder: old era-1 digest -> new canon.

Reads ONLY Summary.md on the old side (statements, no prose).
Writes old_statements.json, new_blocks.json, coverage.json in this directory.
Scoring lives in matcher.py.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = "/home/dsh/genspace/qubitick_db"
OLD = "/home/dsh/genspace/qubitick_corpus/era1/canon/Summary.md"
NEW = os.path.join(DB, "data/corpus/qubitick_source.md")

sys.path.insert(0, DB)
sys.path.insert(0, HERE)
from qcorpus.corpus import parse            # noqa: E402
from matcher import Matcher, tokens_of      # noqa: E402

HDR = re.compile(r"^### (\S+) — (.+?)\s*$")
PRIMARY = re.compile(r"^\*\*(Thm|Def|Verdict|Anchors|Dictionary)\.\*\*\s*(.*)$")
SUBHEAD = re.compile(r"^\*\*[^*]+\*\*\s*$")
TAGPAT = re.compile(r"^(?:Def[- ])?[A-Z][A-Za-z]*(?:[.-]?\d+[a-z]?)*$")
CITE_ATOM = re.compile(r"^(?:Def[- ])?[A-Z][A-Za-z]*(?:[.-]?\d+[a-z]?)+$")


# ---------------------------------------------------------------- old side

def _primary_body(lines):
    """Body of the first statement block (Thm, else Def/Verdict/...)."""
    for i, l in enumerate(lines):
        m = PRIMARY.match(l)
        if not m:
            continue
        out = [m.group(2)] if m.group(2).strip() else []
        for nxt in lines[i + 1:]:
            if nxt.strip() == "---" or nxt.startswith("### ") or SUBHEAD.match(nxt):
                break
            out.append(nxt)
        return "\n".join(out)
    return ""


def _flatten(s):
    s = re.sub(r"\\(?:[Bb]ig{0,3}g?|[Ll]eft|[Rr]ight|[Mm]iddle)\s*([\[\]])", r"\1", s)
    return s.replace("\\text{-}", "-").replace("\\mathrm{-}", "-")


def _arg(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            d += 1
        elif s[j] == "}":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
    return None, len(s)


_ATOM_CALL = re.compile(r"\\(?:mathrm|text|textbf|mathcal|mathbb)\{")


def _atoms_in(span):
    out, i = [], 0
    while i < len(span):
        m = _ATOM_CALL.match(span, i)
        if not m:
            i += 1
            continue
        c, end = _arg(span, m.end() - 1)
        if c is not None:
            out.append(c)
        i = end
    return out


def cites_of(body):
    """Tags named inside [] spans of a statement."""
    seen, out = set(), []
    for span in re.finditer(r"\[([^\[\]]*)\]", _flatten(body)):
        for raw in _atoms_in(span.group(1)):
            for piece in re.split(r"[;,]", raw):
                p = re.sub(r"\s+", " ", piece.strip()).strip()
                p = re.sub(r"\(\s*(?:\d+|[ivx]+)\s*\)$", "", p).strip()
                p = re.sub(r"^Census\s+", "", p)
                if not p or not TAGPAT.match(p) or p in seen:
                    continue
                seen.add(p)
                out.append(p)
    return out


def body_of(body):
    """Statement with citation spans removed.

    A [] span is a citation list when a `\\mathrm{}` atom in it is tag-shaped
    with a digit; a maths bracket such as [E_{\\mathrm{crit}}] is kept.  The
    corpus's own tag ids would otherwise dominate the rare-atom ranking.
    """
    out, last = [], 0
    flat = _flatten(body)
    for m in re.finditer(r"\[([^\[\]]*)\]", flat):
        inner = m.group(1)
        iscite = any(CITE_ATOM.match(re.sub(r"\s+", " ", a.strip()))
                     for a in _atoms_in(inner))
        if iscite and not re.search(r"[=]|\\frac|\\sum|\\int|\\prod", inner):
            out.append(flat[last:m.start()])
            last = m.end()
    out.append(flat[last:])
    return "".join(out)


def parse_old():
    txt = open(OLD, encoding="utf-8").read()
    recs = []
    for ch in re.split(r"(?m)^### ", txt)[1:]:
        head, _, rest = ch.partition("\n")
        m = HDR.match("### " + head)
        if not m:
            continue
        tag, title = m.group(1), m.group(2)
        body = _primary_body(rest.split("\n"))
        recs.append({"tag": tag, "title": title, "statement": body,
                     "cites": cites_of(body), "body": body_of(body)})
    return recs


# ------------------------------------------------------------------ build

def main():
    old = parse_old()
    blocks = []
    for b in parse(open(NEW, encoding="utf-8").read()):
        blocks.append({"id": b.id, "kind": b.kind, "strata": b.strata,
                       "tier": b.tier, "symbol": b.symbol,
                       "fields": {k: v for k, v in b.fields}})

    def new_text(b):
        return " ".join([str(b["symbol"])] +
                        [str(v) for k, v in b["fields"].items()
                         if k in ("Stmt", "Type", "Sema")])

    mt = Matcher(blocks, new_text, header_of=lambda b: str(b["symbol"]))

    coverage = []
    for rec in old:
        toks = tokens_of(rec["body"])
        coverage.append({"tag": rec["tag"], "title": rec["title"],
                         "n_atoms": len(toks), "cites": rec["cites"],
                         "rare_atoms": mt.rare_atoms(toks, n=12),
                         "candidates": mt.score_tiers(toks)})

    def dump(name, obj):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            json.dump(obj, fh, ensure_ascii=False, indent=1)
            fh.write("\n")

    dump("old_statements.json",
         [{"tag": r["tag"], "title": r["title"],
           "statement": r["statement"], "cites": r["cites"]} for r in old])
    dump("new_blocks.json", blocks)
    dump("coverage.json", coverage)

    tops = [c["candidates"][0]["score"] if c["candidates"] else 0.0 for c in coverage]
    s = sorted(tops)
    q = [s[int(len(s) * p)] for p in (0.25, 0.5, 0.75)]
    print("old", len(old), "new", len(blocks))
    print("quartiles", [round(x, 3) for x in q],
          "above0.5", sum(1 for x in tops if x > 0.5),
          "below0.25", sum(1 for x in tops if x < 0.25),
          "empty", sum(1 for c in coverage if not c["candidates"]))

    print("statement empty", sum(1 for r in old if not r["statement"].strip()))
    for c in coverage:
        if c["tag"] in ("BM.148", "BM.149", "BM.150", "BM.151", "BM.152"):
            print("==", c["tag"], "| rare:", c["rare_atoms"][:8])
            for cand in c["candidates"]:
                print("   ", cand["id"], cand["score"], "n=", cand["n_shared"],
                      "sharp=", [e["atom"] for e in cand["sharp"][:6]])


if __name__ == "__main__":
    main()
