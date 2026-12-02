"""Ingest markdown into the database, and emit it back.

Ingest is the only place that reads markdown. Emit is the only place that writes
it. Between them the corpus exists as blocks, fields, tokens and citations, and
nothing else.
"""

import os
import re
import sys
import sqlite3

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qcorpus.corpus import parse, FIELD_ORDER
from qcorpus.tokenize import tokenize
from qcorpus.classify import classify
from qcorpus.citations import resolve_span
from qcorpus.symbols import _split_top, DECLARES

__all__ = ["ingest", "emit", "read_annotations"]

_ANN = re.compile(r"^\*\*([ADTM]\.(?:[A-Z]{2}\.)?\d+\.\d+)\*\*\s*\$([^$]+)\$\s*—\s*\*\*([^*]+)\*\*\s*·\s*(Phys|Math)\.",
                  re.M)
_ANN_AXIOM = re.compile(r"^\*\*(A\.\d+) — ([^*]+)\*\*\s*·\s*(Phys|Math)\.", re.M)


def read_annotations(path):
    """Map block id to (name, field_kind, prose). Two writer shapes are accepted."""
    if not path or not os.path.exists(path):
        return {}
    text = open(path, encoding="utf-8").read()
    marks = []
    for rx in (_ANN, _ANN_AXIOM):
        for m in rx.finditer(text):
            marks.append((m.start(), m.group(1), m.group(m.lastindex - 1).strip(),
                          m.group(m.lastindex)))
    marks.sort()
    out = {}
    for k, (start, bid, name, kind) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(text)
        body = text[text.index("\n", start) + 1:end]
        body = body.split("\n---")[0]
        para = [ln.strip() for ln in body.strip().split("\n") if ln.strip()]
        out[bid] = (name, kind, " ".join(para))
    return out


def _token_id(conn, cache, text, kind):
    key = (text, kind)
    if key in cache:
        return cache[key]
    cur = conn.execute("INSERT OR IGNORE INTO token (text, kind) VALUES (?, ?)", (text, kind))
    tid = conn.execute("SELECT id FROM token WHERE text = ?", (text,)).fetchone()[0]
    cache[key] = tid
    return tid


def load_parts(paths):
    """Parse part files into one block list.

    Ids are unique by construction: a repeat whose content matches is dropped as a
    duplicate, and one whose content differs is reported as a conflict and the
    first is kept. Returns (blocks, report).
    """
    seen, blocks = {}, []
    stats = {"parts": list(paths), "duplicate_identical": 0, "conflicts": []}
    for path in paths:
        for b in parse(open(path, encoding="utf-8").read()):
            prior = seen.get(b.id)
            if prior is None:
                seen[b.id] = b
                blocks.append(b)
            elif prior.fields == b.fields and prior.symbol == b.symbol:
                stats["duplicate_identical"] += 1
            else:
                stats["conflicts"].append(b.id)
    return blocks, stats


def ingest(conn, markdown_path, annotations_path=None):
    """Load one or more corpus files into the database."""
    paths = [markdown_path] if isinstance(markdown_path, str) else list(markdown_path)
    blocks, part_stats = load_parts(paths)
    ranked = sorted(blocks, key=lambda b: b.sort_key)
    ordered = [b.id for b in ranked]
    strata_of = {b.id: b.strata for b in blocks}
    ann = read_annotations(annotations_path)

    cache = {}
    ntok = ncite = ntag = 0
    for ord_, b in enumerate(ranked):
        name, kind, prose = ann.get(b.id, (None, None, None))
        conn.execute(
            "INSERT INTO block (id, kind, strata, tier, seq, symbol, ord, name, field_kind, annotation)"
            " VALUES (?,?,?,?,?,?,?,?,?,?)",
            (b.id, b.kind, b.strata, b.tier, b.seq, b.symbol, ord_, name, kind, prose))
        for pos, (fname, raw) in enumerate(b.fields):
            toks, cites, tags = classify(tokenize(raw))
            conn.execute("INSERT INTO field (block_id, name, pos, ntok) VALUES (?,?,?,?)",
                         (b.id, fname, pos, len(toks)))
            for tp, t in enumerate(toks):
                conn.execute(
                    "INSERT INTO field_token (block_id, field, pos, token_id, sp, nl) VALUES (?,?,?,?,?,?)",
                    (b.id, fname, tp, _token_id(conn, cache, t.text, t.kind),
                     1 if t.sp else 0, 1 if t.nl else 0))
                ntok += 1
            slot = {}          # row -> next ord, so range members do not collide
            for c in cites:
                targets = [c["cited"]] if c["cited"] else resolve_span(c["literal"], ordered, strata_of)
                for tid in targets:
                    k = slot.get(c["row"], 0)
                    slot[c["row"]] = k + 1
                    conn.execute(
                        "INSERT OR IGNORE INTO citation (block_id, field, row, ord, kind, target, literal)"
                        " VALUES (?,?,?,?,?,?,?)",
                        (b.id, fname, c["row"], k, "block", tid, c["literal"]))
                    ncite += 1
            for t in tags:
                k = slot.get(t["row"], 0)
                slot[t["row"]] = k + 1
                conn.execute(
                    "INSERT OR IGNORE INTO citation (block_id, field, row, ord, kind, target, literal)"
                    " VALUES (?,?,?,?,?,?,?)",
                    (b.id, fname, t["row"], k, "tag", t["tag"], t["tag"]))
                ntag += 1
    nsym = ingest_symbols(conn, ordered, ranked, ann)
    conn.commit()
    return {"blocks": len(ranked), "tokens": ntok, "citations": ncite, "tags": ntag,
            "symbols": nsym, "annotated": len(ann), "parts": len(paths),
            "duplicate_identical": part_stats["duplicate_identical"],
            "conflicts": part_stats["conflicts"]}


def ingest_symbols(conn, ordered, ranked, ann):
    """Fill symbol_master: one row per distinct declared symbol.

    An axiom or a definition declares a symbol; a theorem or a method only names
    one. A redeclaration does not re-enter — the earliest declarer is the entry,
    and its annotation name is the symbol's plain meaning, so the table is the
    master list of what each symbol means.
    """
    conn.execute("DELETE FROM symbol_master")
    seen = {}
    for ord_, b in enumerate(ranked):
        if b.kind not in DECLARES:
            continue
        name = ann.get(b.id, (None, None, None))[0] or ""
        for s in _split_top(b.symbol):
            key = tuple(t.text for t in tokenize(s))
            if key in seen:
                continue
            seen[key] = (s, b.id, name, b.strata or "AX", ord_)
    for s, bid, name, strata, ord_ in seen.values():
        conn.execute(
            "INSERT OR IGNORE INTO symbol_master (symbol, declarer, meaning, strata, ord)"
            " VALUES (?,?,?,?,?)", (s, bid, name, strata, ord_))
    return len(seen)


def emit(conn):
    """Reconstruct the markdown from tokens alone."""
    out = []
    rows = conn.execute("SELECT id, symbol FROM block ORDER BY ord").fetchall()
    for row in rows:
        out.append(f"{row['id']} [{row['symbol']}]")
        fields = conn.execute(
            "SELECT name FROM field WHERE block_id = ? ORDER BY pos", (row["id"],)).fetchall()
        for f in fields:
            fname = f["name"]
            toks = conn.execute(
                "SELECT t.text AS text, ft.sp AS sp, ft.nl AS nl FROM field_token ft"
                " JOIN token t ON t.id = ft.token_id"
                " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos",
                (row["id"], fname)).fetchall()
            text = "".join(("\n" if r["nl"] and k else " " if r["sp"] and k else "") + r["text"]
                           for k, r in enumerate(toks))
            if "\n" in text:
                out.append(f"{fname}:")
                out.append(text)
            else:
                out.append(f"{fname}: {text}" if text else f"{fname}:")
        out.append("")
    return "\n".join(out)