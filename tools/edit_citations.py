"""Edits to the citation list of one row, named one id at a time.

A citation is a list, so a row's dependencies are edited by saying which ids go. No
rule is applied here on the reader's behalf -- dropping every import, or every
definition, would be wrong in the general case, because whether a row uses one is a
statement about that row.

The first edit is the row `T.BO.4.4` closes its proof with. That row defines Ψ as the
conjunction of the tier's conclusions, so what it uses is the theorem stating each
conjunct; the definitions and imports its list also carried arrived there because the
span `T.BO.0.8-4.3` swept in every block between its endpoints, and each of those
theorems already cites what it leans on. Keeping them would assert that this row uses
Lagrange's theorem, which it does not -- it uses `T.BO.4.2`, which does.

Edits go through the database: ingest, retokenise the field, record the citations it
now makes, emit, write back.
"""

import os
import re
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

# (block, field, row) -> ids that leave the row's citation list
EDITS = {
    ("T.BO.4.4", "Proof", 2): [
        "M.BO.1.1", "M.BO.1.2", "M.BO.4.1", "M.BO.4.2",
        "D.BO.1.1", "D.BO.1.2", "D.BO.1.3",
        "D.BO.2.1", "D.BO.2.2", "D.BO.2.3", "D.BO.2.4",
        "D.BO.3.1", "D.BO.3.2", "D.BO.4.1", "D.BO.4.2",
    ],
}

_DISPLAY = re.compile(r"(\\\[\\begin\{aligned\})(.*?)(\\end\{aligned\}\\])", re.S)
_CITE = re.compile(r"\[((?:\\text\{[^}]*\}(?:,\s*)?)+)\]")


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


def edit_row(text, row_index, drop):
    """Remove ids from one aligned row's citation list, keeping the row order."""
    m = _DISPLAY.search(text)
    if not m:
        raise SystemExit("no aligned block in the field")
    rows = m.group(2).split("\\\\")
    row = rows[row_index]
    hits = list(_CITE.finditer(row))
    if not hits:
        raise SystemExit(f"row {row_index} carries no citation list")
    span = hits[-1]
    ids = re.findall(r"\\text\{([^}]*)\}", span.group(1))
    missing = [d for d in drop if d not in ids]
    if missing:
        raise SystemExit(f"not in this row: {missing}")
    kept = [d for d in ids if d not in drop]
    rewritten = "[" + ", ".join(f"\\text{{{d}}}" for d in kept) + "]"
    rows[row_index] = row[:span.start()] + rewritten + row[span.end():]
    return text[:m.start(2)] + "\\\\".join(rows) + text[m.end(2):], len(ids), len(kept)


def main(argv):
    check = "--check" in argv
    conn = db.create()
    stats = store.ingest(conn, SRC, ANN)

    blocks = parse(open(SRC, encoding="utf-8").read())
    ordered = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    strata_of = {b.id: b.strata for b in blocks}

    cache, done = {}, []
    for (bid, fname, row), drop in EDITS.items():
        text = _field_text(conn, bid, fname)
        new, before, after = edit_row(text, row, drop)
        done.append((bid, fname, row, before, after))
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

    for bid, fname, row, before, after in done:
        print(f"  {bid:10} {fname:6} row {row}: {before} ids -> {after}")
    if check:
        return 0
    open(SRC, "w", encoding="utf-8").write(store.emit(conn))
    print(f"ingest: {stats}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))