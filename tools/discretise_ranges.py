"""Replace every range citation with the members it names, written out.

A range literal is position-dependent: `T.BO.0.8–4.3` expands against reading
order, so a block inserted inside the span joins the citation without anyone
writing it down. The corpus states its dependencies discretely instead: one
`\text{id}` per member, comma separated, in reading order — the same edge set,
stated rather than computed.

Edits go through the database: ingest, splice the tokens of the affected field,
record the citations it makes, emit, write back. Re-running is a no-op once no
range literal is left.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from qcorpus import db, store
from qcorpus.classify import classify
from qcorpus.citations import resolve_span
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize

SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")
ANN = os.path.join(ROOT, "data", "corpus", "qubitick_annotations.md")


def _token_id(conn, cache, text, kind):
    key = (text, kind)
    if key not in cache:
        conn.execute("INSERT OR IGNORE INTO token (text, kind) VALUES (?, ?)", (text, kind))
        cache[key] = conn.execute("SELECT id FROM token WHERE text = ?", (text,)).fetchone()[0]
    return cache[key]


def _is_range(text):
    """A `\\text{...}` token whose inside carries a range separator."""
    if not (text.startswith("\\text{") and text.endswith("}")):
        return False
    inner = text[6:-1]
    return "\u2013" in inner or "\u2014" in inner


def _inner(text):
    return text[6:-1]


def main(argv):
    check = "--check" in argv
    conn = db.create()
    stats = store.ingest(conn, SRC, ANN)

    blocks = parse(open(SRC, encoding="utf-8").read())
    ordered = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    strata_of = {b.id: b.strata for b in blocks}

    cache, rewritten = {}, []
    fields = conn.execute(
        "SELECT block_id, name FROM field ORDER BY block_id, pos").fetchall()
    for row in fields:
        bid, fname = row["block_id"], row["name"]
        toks = conn.execute(
            "SELECT t.text AS text, t.kind AS kind, ft.sp AS sp, ft.nl AS nl"
            " FROM field_token ft JOIN token t ON t.id = ft.token_id"
            " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos",
            (bid, fname)).fetchall()
        hits = [t for t in toks if _is_range(t["text"])]
        if not hits:
            continue

        out = []                                   # (text, kind, sp, nl) after the splice
        for t in toks:
            if not _is_range(t["text"]):
                out.append((t["text"], t["kind"], t["sp"], t["nl"]))
                continue
            members = resolve_span(_inner(t["text"]), ordered, strata_of)
            if not members:
                raise SystemExit(f"{bid}/{fname}: {t['text']} does not resolve")
            for k, tk in enumerate(tokenize(", ".join(f"\\text{{{m}}}" for m in members))):
                sp = bool(t["sp"]) if k == 0 else tk.sp
                out.append((tk.text, tk.kind, 1 if sp else 0, 1 if tk.nl else 0))
            rewritten.append((bid, fname, _inner(t["text"]), members))

        if check:
            continue
        conn.execute("DELETE FROM field_token WHERE block_id = ? AND field = ?", (bid, fname))
        for pos, (text, kind, sp, nl) in enumerate(out):
            conn.execute(
                "INSERT INTO field_token (block_id, field, pos, token_id, sp, nl)"
                " VALUES (?,?,?,?,?,?)",
                (bid, fname, pos, _token_id(conn, cache, text, kind), sp, nl))
        conn.execute("UPDATE field SET ntok = ? WHERE block_id = ? AND name = ?",
                     (len(out), bid, fname))

        # the citation rows of this field now come from the spliced list
        conn.execute("DELETE FROM citation WHERE block_id = ? AND field = ?", (bid, fname))
        raw = "".join(("\n" if nl and k else " " if sp and k else "") + text
                      for k, (text, _kind, sp, nl) in enumerate(out))
        _toks, cites, tags = classify(tokenize(raw))
        slot = {}
        for c in cites:
            targets = [c["cited"]] if c["cited"] else resolve_span(
                c["literal"], ordered, strata_of)
            for tid in targets:
                k = slot.get(c["row"], 0)
                slot[c["row"]] = k + 1
                conn.execute(
                    "INSERT INTO citation (block_id, field, row, ord, kind, target, literal)"
                    " VALUES (?,?,?,?, 'block', ?, ?)",
                    (bid, fname, c["row"], k, tid, c["literal"]))
        if tags:
            raise SystemExit(f"{bid}/{fname}: a range splice produced a tag")
    conn.commit()

    md = store.emit(conn)
    for bid, fname, literal, members in rewritten:
        print(f"  {bid:12} {fname:6} {literal:14} -> {len(members)} discrete ids")
    if check:
        print(f"would rewrite {len(rewritten)} literals")
        return 0
    open(SRC, "w", encoding="utf-8").write(md)
    print(f"ingest: {stats}")
    print(f"rewrote {len(rewritten)} range literals")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))