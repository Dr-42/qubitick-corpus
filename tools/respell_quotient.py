"""Respell a nested pair set so the grouping prints.

`\mathbb{Q}` is built as `(\mathbb{Z} \times (\mathbb{Z} \setminus \{0\}))`: a product
of two groups, quotiented by `\sim_{\mathbb{Q}}`, so the row ends `{0}))` and both pairs
are set at the same size. A reader has no way to tell that the second `)` closes the
product rather than repeating the first, and the fragment reads as a stray paren.

The fix is the one the statement of the same block already uses: the outer pair becomes
`\bigl( ... \bigr)`. The inner group keeps its small delimiters, so the nesting is
visible, and no token of meaning changes -- the id list, the rows and the arithmetic are
untouched.

Edits go through the database: ingest, replace the spelling in the field text,
retokenise the field, record the citations it still makes, emit, write back.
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

OLD = r"(\mathbb{Z} \times (\mathbb{Z} \setminus \{0\}))"
NEW = r"\bigl( \mathbb{Z} \times (\mathbb{Z} \setminus \{0\}) \bigr)"

# (block, field) -> how many times the old spelling must appear there
EDITS = {
    ("D.BT.1.1", "Sema"): 1,
    ("T.BT.1.1", "Proof"): 1,
}


def _token_id(conn, cache, text, kind):
    key = (text, kind)
    if key not in cache:
        conn.execute("INSERT OR IGNORE INTO token (text, kind) VALUES (?, ?)", (text, kind))
        cache[key] = conn.execute("SELECT id FROM token WHERE text = ?", (text,)).fetchone()[0]
    return cache[key]


def _field_text(conn, bid, name):
    toks = conn.execute(
        "SELECT t.text AS text, ft.sp AS sp, ft.nl AS nl FROM field_token ft"
        " JOIN token t ON t.id = ft.token_id"
        " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos", (bid, name)).fetchall()
    return "".join(("\n" if r["nl"] and k else " " if r["sp"] and k else "") + r["text"]
                   for k, r in enumerate(toks))


def main(argv):
    check = "--check" in argv
    conn = db.create()
    stats = store.ingest(conn, SRC, ANN)

    blocks = parse(open(SRC, encoding="utf-8").read())
    ordered = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    strata_of = {b.id: b.strata for b in blocks}

    cache, done = {}, []
    for (bid, fname), want in EDITS.items():
        text = _field_text(conn, bid, fname)
        got = text.count(OLD)
        if got != want:
            raise SystemExit(f"{bid} {fname}: expected {want} of the old spelling, found {got}")
        new = text.replace(OLD, NEW)
        done.append((bid, fname, got))
        if check:
            continue
        toks, cites, tags = classify(tokenize(new))
        if any(t.kind == "text" for t in toks):
            raise SystemExit(f"{bid}: the edit produced language")
        conn.execute("DELETE FROM field_token WHERE block_id = ? AND field = ?", (bid, fname))
        for pos, t in enumerate(toks):
            conn.execute(
                "INSERT INTO field_token (block_id, field, pos, token_id, sp, nl)"
                " VALUES (?,?,?,?,?,?)",
                (bid, fname, pos, _token_id(conn, cache, t.text, t.kind),
                 1 if t.sp else 0, 1 if t.nl else 0))
        conn.execute("UPDATE field SET ntok = ? WHERE block_id = ? AND name = ?",
                     (len(toks), bid, fname))
        conn.execute("DELETE FROM citation WHERE block_id = ? AND field = ?", (bid, fname))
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
    conn.commit()

    for bid, fname, n in done:
        print(f"  {bid:10} {fname:6} {n} respelled")
    if check:
        return 0
    open(SRC, "w", encoding="utf-8").write(store.emit(conn))
    print(f"ingest: {stats}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))