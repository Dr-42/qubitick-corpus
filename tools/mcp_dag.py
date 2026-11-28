#!/usr/bin/env python3
"""An MCP server over the corpus citation DAG.

The corpus is a graph before it is a document: `citation` holds one row per edge,
typed by the field and the aligned row it sits on, so an edge says not only that
`T.BO.4.4` rests on `T.BO.4.3` but that *row 2 of its proof* does. `qcorpus/dag.py`
already reads that graph, `qcorpus/ledger.py` applies the corpus's own capacity law
to it, and `qcorpus/checkers.py` says which check verifies which id. This server
puts those three behind the Model Context Protocol, so a model can walk the corpus
instead of grepping it.

Transport is stdio, one JSON-RPC 2.0 message per line, implemented here rather than
imported: no MCP SDK is installed in either interpreter in this workspace. The
documented methods are `initialize`, `ping`, `tools/list` and `tools/call`;
notifications are accepted and ignored.

The server is **read-only**. The corpus is edited in the database -- ingest, change
the rows, emit, run the tests -- and an edit over the wire would skip the gate that
keeps `emit(db)` byte-identical to the tracked markdown.

Run it:  python3 tools/mcp_dag.py            (stdio, for an MCP client)
         python3 tools/mcp_dag.py --call qbit_validate
         python3 tools/mcp_dag.py --list
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict, deque

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from qcorpus import db, ledger as ledger_lib, store, symbols
from qcorpus.checkers import registrations
from qcorpus.corpus import census_cells, parse
from qcorpus.dag import topological, violations

SRC = os.path.join(HERE, "data", "corpus", "qubitick_source.md")
ANN = os.path.join(HERE, "data", "corpus", "qubitick_annotations.md")
CENSUS = os.path.join(HERE, "data", "corpus", "qubitick_census.md")
PROTOCOL = "2024-11-05"
SERVER_INFO = {"name": "qubitick-dag", "version": "1.0.0"}
KIND = {"A": "axiom", "M": "method", "D": "definition", "T": "theorem"}


class ToolError(Exception):
    """A lookup that failed: the id is not one the corpus has, or the argument is
    not one the tool accepts. Reported to the client as `isError`."""


class Corpus:
    """The corpus, read once and kept in memory.

    Everything the tools answer from is here: the blocks in reading order, each
    field's text, the aligned rows of a proof, the citation rows, the ledger and
    the checker table. Loading is the 5s `store.ingest`; no tool touches disk.
    """

    def __init__(self):
        self.conn = db.create()
        self.stats = store.ingest(self.conn, SRC, ANN)
        self.block = {}
        self.order = []
        for r in self.conn.execute(
                "SELECT id, kind, strata, tier, symbol, ord, name, field_kind, annotation"
                " FROM block ORDER BY ord"):
            self.block[r["id"]] = dict(r)
            self.order.append(r["id"])
        self.index = {bid: i for i, bid in enumerate(self.order)}
        self.fields = {}
        self.rows = {}
        for bid in self.order:
            fields = []
            for f in self.conn.execute(
                    "SELECT name FROM field WHERE block_id = ? ORDER BY pos", (bid,)):
                text = self.field_text(bid, f["name"])
                fields.append((f["name"], text))
                self.rows[(bid, f["name"])] = split_rows(text)
            self.fields[bid] = fields
        self.cites = defaultdict(list)
        for r in self.conn.execute(
                "SELECT block_id, field, row, ord, target FROM citation"
                " WHERE kind = 'block' ORDER BY block_id, field, row, ord"):
            self.cites[r["block_id"]].append(
                (r["field"], r["row"], r["target"]))
        self.edges = [(src, f, row, tgt) for src, cs in self.cites.items()
                      for (f, row, tgt) in cs]
        # the parsed blocks carry the reading order the DAG is checked against
        self.blocks = parse(open(SRC, encoding="utf-8").read())
        self.cites_by_block = defaultdict(list)
        for src, field, row, tgt in self.edges:
            self.cites_by_block[src].append(
                {"cited": tgt, "row": row, "field": field})
        # the dependency graph is the union: proofs cite, definitions name symbols
        self.syms = symbols.symbol_edges(self.blocks)
        self.sym_pairs = {(src, tgt) for src, _, tgt, _ in self.syms}
        self.cite_pairs = {(src, tgt) for src, _, _, tgt in self.edges}
        self.grounding = symbols.grounding(self.blocks, [
            (src, tgt) for src, _, _, tgt in self.edges])
        self.graph = {}
        for via, pairs in (("citation", self.cite_pairs), ("symbol", self.sym_pairs),
                           ("both", self.cite_pairs | self.sym_pairs)):
            succ, pred = defaultdict(set), defaultdict(set)
            for src, tgt in pairs:
                succ[src].add(tgt)
                pred[tgt].add(src)
            self.graph[via] = (succ, pred)
        self.checks = registrations()
        self.cells = census_cells(open(CENSUS, encoding="utf-8").read())
        self.references = self._references()
        self.L = ledger_lib.ledger(
            [(bid, self.block[bid]["strata"]) for bid in self.order],
            [(src, tgt) for src, _, _, tgt in self.edges])

    def _references(self):
        path = os.path.join(HERE, "tools", "references.json")
        if not os.path.exists(path):
            return {}
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def field_text(self, bid, name):
        toks = self.conn.execute(
            "SELECT t.text AS text, ft.sp AS sp, ft.nl AS nl FROM field_token ft"
            " JOIN token t ON t.id = ft.token_id"
            " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos",
            (bid, name)).fetchall()
        return "".join(("\n" if r["nl"] and k else " " if r["sp"] and k else "") + r["text"]
                       for k, r in enumerate(toks))

    # ---------------------------------------------------------------- the DAG
    def uses(self, bid, row=None, via="both"):
        """Citation rows (field, row, target) for one block, plus its symbol edges."""
        cites = [c for c in self.cites.get(bid, []) if row is None or c[1] == row]
        syms = [(field, target, sym) for src, field, target, sym in self.syms
                if src == bid]
        return cites, syms

    def used_by(self, bid, via="both"):
        """Citation rows that cite the block, and the symbol edges that name it."""
        cites = [(src, f, row) for src, f, row, tgt in self.edges if tgt == bid]
        syms = [(src, field, sym) for src, field, target, sym in self.syms
                if target == bid]
        return cites, syms

    def closure(self, bid, direction="down", via="both"):
        """Reachable ids: down is what the block rests on, up is what rests on it."""
        succ, pred = self.graph[via]
        step = succ if direction == "down" else pred
        seen, queue = set(), deque([bid])
        while queue:
            for nxt in step.get(queue.popleft(), ()):
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return sorted(seen, key=lambda b: self.index.get(b, 0))

    def chain(self, a, b, via="both"):
        """The shortest chain from `a` down to `b` over the chosen edges."""
        succ, _ = self.graph[via]
        prev, queue = {a: None}, deque([a])
        while queue:
            cur = queue.popleft()
            if cur == b:
                out = []
                while cur is not None:
                    out.append(cur)
                    cur = prev[cur]
                return list(reversed(out))
            for tgt in sorted(succ.get(cur, ()), key=lambda i: self.index.get(i, 0)):
                if tgt not in prev:
                    prev[tgt] = cur
                    queue.append(tgt)
        return []

    def why(self, src, tgt):
        """How `src` reaches `tgt` in one step: the proof rows and the symbols."""
        rows = [(f, r) for f, r, t in self.cites.get(src, []) if t == tgt]
        syms = [sym for s, _, t, sym in self.syms if s == src and t == tgt]
        return rows, syms

    def row_text(self, bid, field, row):
        """The math of one aligned row, without its citation cell."""
        rs = self.rows.get((bid, field))
        if rs is None or row >= len(rs):
            return ""
        return rs[row]

    def who_checks(self, bid):
        return [name for _, name, ids in self.checks if bid in ids]

    def describe(self, bid):
        b = self.block[bid]
        kind = KIND.get(b["kind"], b["kind"])
        tail = f" · {b['name']}" if b["name"] else ""
        return f"{bid} [{kind}, {b['strata']} tier {b['tier']}] {b['symbol']}{tail}"


def split_rows(text):
    """Rows of an aligned display, split at depth-0 `\\\\`.

    A proof is one aligned block; its rows are the separators, and the row index is
    what a citation is recorded against. A field that is not a display is one row.
    """
    m = re.search(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", text, re.S)
    if not m:
        return [text.strip()] if text.strip() else []
    rows, buf, brace, env = [], "", 0, 0
    i = 0
    inner = m.group(1)
    while i < len(inner):
        if inner.startswith("\\\\", i) and brace == 0 and env == 0:
            rows.append(buf.strip())
            buf = ""
            i += 2
            continue
        ch = inner[i]
        if ch == "{":
            brace += 1
        elif ch == "}":
            brace -= 1
        elif ch == "\\":
            word = re.match(r"\\[A-Za-z]+", inner[i:])
            if word:
                if word.group(0) == r"\begin":
                    env += 1
                elif word.group(0) == r"\end":
                    env -= 1
                buf += word.group(0)
                i += len(word.group(0))
                continue
        buf += ch
        i += 1
    if buf.strip():
        rows.append(buf.strip())
    return rows


def _row_cite(row_text):
    """A row's math and its citation cell, split at the depth-0 `&&`."""
    i = row_text.find("&&")
    if i < 0:
        return row_text.strip(), ""
    return row_text[:i].replace("&", "").strip(), row_text[i + 2:].strip()


# ------------------------------------------------------------------- the tools

def qbit_block(c, args):
    bid = args["id"]
    if bid not in c.block:
        raise ToolError(f"unknown block id: {bid}")
    b = c.block[bid]
    out = [c.describe(bid)]
    if b["annotation"]:
        out.append(f"\nPROSE  {b['annotation']}")
    for name, text in c.fields[bid]:
        body = text if name == "DOI" else _plain(text)
        out.append(f"\n{name.upper()}\n  {body}")
        if name == "DOI" and text in c.references:
            rec = c.references[text]
            out.append(f"  -> {rec.get('author', '')}. {rec.get('title', '')} "
                       f"{rec.get('container', '')} {rec.get('volume', '')} "
                       f"({rec.get('year', '')}). doi:{text}")
    cites, syms = c.uses(bid)
    by_cite, by_sym = c.used_by(bid)
    out.append(f"\ncites {len(cites)} rows over {len({t for _, _, t in cites})} blocks;"
               f" named by {len({t for _, t, _ in syms})} blocks' symbols;"
               f" cited by {len(by_cite)} rows, named by {len(by_sym)} symbols")
    return "\n".join(out)


def qbit_uses(c, args):
    bid = args["id"]
    if bid not in c.block:
        raise ToolError(f"unknown block id: {bid}")
    row = args.get("row")
    via = _via(args)
    cs, syms = c.uses(bid, row)
    if via == "symbol":
        cs = []
    if via == "citation":
        syms = []
    if not cs and not syms:
        return f"{bid} uses nothing" + (f" in row {row}" if row is not None else "")
    out = []
    if cs:
        out.append(f"{bid} cites, one line per row:")
        by_row = defaultdict(list)
        for field, r, tgt in cs:
            by_row[(field, r)].append(tgt)
        for (field, r) in sorted(by_row, key=lambda k: (k[0], k[1])):
            math, cite = _row_cite(c.row_text(bid, field, r))
            out.append(f"\n{field} row {r}  ->  {', '.join(sorted(by_row[(field, r)]))}")
            if cite:
                out.append(f"  cell   {cite}")
            if math:
                out.append(f"  row    {math[:220]}")
            for tgt in sorted(by_row[(field, r)]):
                if tgt in c.block:
                    out.append(f"    {c.describe(tgt)}")
                else:
                    out.append(f"    {tgt} (not a block)")
    if syms:
        out.append(f"\n{bid} names the symbol of, by field:")
        by_field = defaultdict(list)
        for field, tgt, sym in syms:
            by_field[field].append((sym, tgt))
        for field in sorted(by_field):
            pairs = sorted(by_field[field], key=lambda p: c.index.get(p[1], 0))
            out.append(f"\n{field}")
            for sym, tgt in pairs:
                out.append(f"  {sym}  ->  {c.describe(tgt)}")
    return "\n".join(out)


def qbit_usedby(c, args):
    bid = args["id"]
    if bid not in c.block:
        raise ToolError(f"unknown block id: {bid}")
    via = _via(args)
    hits, syms = c.used_by(bid)
    if via == "symbol":
        hits = []
    if via == "citation":
        syms = []
    if not hits and not syms:
        return f"nothing cites {bid} and no block names its symbols"
    out = []
    if hits:
        out.append(f"{len(hits)} rows cite {bid}:")
        for src, field, row in sorted(hits,
                                      key=lambda h: (c.index.get(h[0], 0), h[1], h[2])):
            math, _ = _row_cite(c.row_text(src, field, row))
            out.append(f"\n{src}  {field} row {row}")
            if math:
                out.append(f"  row    {math[:220]}")
    if syms:
        out.append(f"\n{len(syms)} blocks name its symbols:")
        for src, field, sym in sorted(syms, key=lambda h: (c.index.get(h[0], 0), h[1])):
            out.append(f"  {src}  {field}  {sym}")
    return "\n".join(out)


def qbit_closure(c, args):
    bid = args["id"]
    if bid not in c.block:
        raise ToolError(f"unknown block id: {bid}")
    direction = args.get("direction", "down")
    if direction not in ("down", "up"):
        raise ToolError("direction must be 'down' (what it rests on) "
                        "or 'up' (what rests on it)")
    ids = c.closure(bid, direction, _via(args))
    kinds = defaultdict(int)
    for b in ids:
        kinds[KIND.get(c.block[b]["kind"], "?")] += 1
    head = ("rests on" if direction == "down" else "is used by")
    out = [f"{bid} {head} {_n(len(ids), 'block')} ({_tally(kinds)})"]
    if bid in ids:
        out.append(f"  (including itself: its own proof cites {bid})")
    seen = defaultdict(list)
    for b in ids:
        seen[_stratum(c, b)].append(b)
    for strata in sorted(seen, key=lambda s: c.index.get(seen[s][0], 0)):
        out.append(f"  {strata}: {', '.join(seen[strata])}")
    return "\n".join(out)


def qbit_path(c, args):
    a, b = args["from"], args["to"]
    for bid in (a, b):
        if bid not in c.block:
            raise ToolError(f"unknown block id: {bid}")
    chain = c.chain(a, b, _via(args))
    if not chain:
        return f"no citation chain from {a} down to {b} over {_via(args)} edges"
    out = [f"{a} rests on {b} through {len(chain) - 1} steps over {_via(args)} edges:"]
    for i, bid in enumerate(chain[1:], 1):
        src = chain[i - 1]
        rows, syms = c.why(src, bid)
        where = ", ".join([f"{f} row {r}" for f, r in sorted(set(rows))]
                          + [f"symbol {s}" for s in sorted(set(syms))])
        out.append(f"  {src} -> {bid}   ({where})")
    return "\n".join(out)


def qbit_impact(c, args):
    bid = args["id"]
    if bid not in c.block:
        raise ToolError(f"unknown block id: {bid}")
    up = c.closure(bid, "up", _via(args))
    kinds = defaultdict(int)
    for b in up:
        kinds[KIND.get(c.block[b]["kind"], "?")] += 1
    out = [f"{_n(len(up), 'block')} rest on {bid}, directly or through others"
           f" ({_tally(kinds)})"]
    strata = defaultdict(int)
    for b in up:
        strata[_stratum(c, b)] += 1
    out.append("  by stratum: " + ", ".join(f"{s} {n}" for s, n in
                                            sorted(strata.items(), key=lambda kv: kv[0])))
    checks = sorted({name for b in up for name in c.who_checks(b)})
    out.append(f"  checks that would need re-running: {len(checks)}")
    for name in checks[:8]:
        out.append(f"    {name}")
    if len(checks) > 8:
        out.append(f"    ... {len(checks) - 8} more")
    return "\n".join(out)


def qbit_search(c, args):
    q = args["q"]
    limit = int(args.get("limit", 20))
    needle = q.lower()
    hits = []
    for bid in c.order:
        b = c.block[bid]
        blob = " ".join([bid, b["symbol"] or "", b["name"] or "",
                         b["annotation"] or ""] + [t for _, t in c.fields[bid]]).lower()
        if needle in blob:
            where = "id" if needle in bid.lower() else (
                "prose" if needle in (b["annotation"] or "").lower() else "field")
            hits.append((bid, where))
    out = [f"{len(hits)} blocks match {q!r}" + (f", showing {limit}" if len(hits) > limit else "")]
    for bid, where in hits[:limit]:
        out.append(f"  {c.describe(bid)}   [{where}]")
    if len(hits) > limit:
        out.append(f"  ... {len(hits) - limit} more")
    return "\n".join(out)


def qbit_checks(c, args):
    bid = args.get("id")
    if bid is None:
        per = defaultdict(int)
        for _, _, ids in c.checks:
            for i in ids:
                per[i] += 1
        out = [f"{len(c.checks)} checks name {len(per)} ids "
               f"({len(set(c.order) & set(per))} of {len(c.order)} blocks, "
               f"{len(set(c.cells) & set(per))} of {len(c.cells)} cells)"]
        for mod in sorted({m for m, _, _ in c.checks}):
            n = sum(1 for m, _, _ in c.checks if m == mod)
            out.append(f"  {mod:20s} {n:3d}")
        return "\n".join(out)
    names = c.who_checks(bid)
    if not names:
        return f"no check names {bid}"
    return f"{len(names)} checks name {bid}:\n" + "\n".join(f"  {n}" for n in names)


def qbit_ledger(c, args):
    L = c.L
    out = [f"blocks {L['blocks']}  citation edges {L['distinct_edges']}  "
           f"max tick {L['max_tick']}",
           f"capacity law D_tau(n) = 2^(n+1) <= C_q = {ledger_lib.CQ}, so n >= 4 overflows",
           f"ledger Godel number  log2 G = {L['log2_G']:.0f} bits "
           f"({L['log2_G'] / L['blocks']:.0f} per block)",
           f"adjacency pattern    log2 C(n^2, m) = {L['log2_C']:.0f} bits "
           f"({L['log2_C'] / L['blocks']:.0f} per block)"]
    stratum = args.get("stratum")
    if stratum:
        row = next((r for r in L["per_stratum"] if r["stratum"] == stratum.upper()), None)
        if not row:
            raise ToolError(f"unknown stratum {stratum}; try " + ", ".join(
                r["stratum"] for r in L["per_stratum"]))
        out.append(f"\n{row['stratum']}: {row['blocks']} blocks, {row['edges']} edges, "
                   f"max degree {row['max_degree']}, max tick {row['max_tick']}, "
                   f"{row['overflows']} above the cap")
        return "\n".join(out)
    top = int(args.get("top", 10))
    hit = args.get("id")
    if hit:
        n = L["degree"].get(hit)
        if n is None:
            raise ToolError(f"unknown block id: {hit}")
        out.append(f"\n{hit}: n={n}  D_tau={2 ** (n + 1)}  "
                   f"O={max(0, 2 ** (n + 1) - ledger_lib.CQ)}  tick={L['tick'][hit]}  "
                   f"cites {len(L['out'].get(hit, []))}  cited by {len(L['into'].get(hit, []))}")
        return "\n".join(out)
    out.append(f"\nsites above the cap: {len(L['overflows'])} of {L['blocks']} "
               f"(a hub is cited by many, so the count is not a defect list)")
    for bid in L["overflows"][:top]:
        n = L["degree"][bid]
        out.append(f"  {bid:12s} n={n:3d}  tick={L['tick'][bid]:2d}  "
                   f"cites {len(L['out'].get(bid, [])):3d}  "
                   f"cited by {len(L['into'].get(bid, [])):3d}")
    return "\n".join(out)


def qbit_validate(c, args):
    """The invariants the test suite enforces, read off the loaded corpus."""
    dangling, forward = violations(c.blocks, c.cites_by_block)
    try:
        walked = topological(c.blocks, c.cites_by_block)
    except ValueError as exc:
        walked, cycle = [], str(exc)
    else:
        cycle = ""
    tracked = open(SRC, encoding="utf-8").read()
    emitted = store.emit(c.conn)
    rows = sum(len(v) for v in c.cites.values())
    tags = c.conn.execute(
        "SELECT count(*) FROM citation WHERE kind = 'tag'").fetchone()[0]
    tokens = c.conn.execute("SELECT count(*) FROM token").fetchone()[0]
    g = c.grounding
    out = [f"blocks              {len(c.order)}  (ingest saw {c.stats['blocks']})",
           f"citation rows       {rows}",
           f"tag rows            {tags}",
           f"vocabulary tokens   {tokens}",
           f"reading order       {'topological, ' + str(len(walked)) + ' blocks' if not cycle else cycle}",
           f"dangling citations  {len(dangling)}" + (f"  {dangling[:5]}" if dangling else ""),
           f"forward citations   {len(forward)}" + (f"  {forward[:5]}" if forward else ""),
           f"emit(db) == markdown  {emitted == tracked}",
           "",
           f"dependency graph    {g['citation_pairs']} citation + "
           f"{g['symbol_pairs']} symbol pairs = {g['union_pairs']} "
           f"({g['citation_only']} citation-only, {g['symbol_only']} symbol-only)",
           f"roots               {', '.join(g['roots'])} "
           f"({len(g['roots'])} of {g['blocks']} blocks)",
           f"reaching an atom    {len(g['reaching'])} of {g['blocks']}",
           f"definitions with an edge  {g['definitions_with_edge']} of "
           f"{g['definitions']}"]
    bad = [name for name, n in (("dangling", len(dangling)), ("forward", len(forward)))
           if n] + (["cycle"] if cycle else []) + (
        ["grounding"] if g["unreached"] or len(g["roots"]) != 2 else [])
    out.append("\nverdict: " + ("clean" if not bad and emitted == tracked
                                else "FAILED on " + ", ".join(bad or ["fixed point"])))
    return "\n".join(out)


VIA = ("both", "citation", "symbol")


def _via(args):
    """Which edge set a traversal uses: the union by default."""
    via = args.get("via") or "both"
    if via not in VIA:
        raise ToolError(f"via must be one of {', '.join(VIA)}")
    return via


def _stratum(c, bid):
    """A block's stratum; the six axioms carry none of their own."""
    s = c.block[bid]["strata"]
    return s if s else ("AX" if bid.startswith("A.") else "?")


def _n(count, noun):
    return f"{count} {noun}" + ("s" if count != 1 else "")


def _tally(kinds):
    """A kind census as `7 theorems, 3 methods`."""
    return ", ".join(f"{n} {k}" + ("s" if n > 1 else "")
                     for k, n in sorted(kinds.items()))


def _plain(text):
    """A field as one line, LaTeX-intact but with citation cells kept."""
    return " ".join(text.split())


VIA_SCHEMA = {"type": "string", "enum": list(VIA),
              "description": "edge set: both (the union, default), citation, or symbol"}

TOOLS = [
    ("qbit_block", qbit_block,
     "One block: kind, stratum, symbol, every field verbatim, its prose, and the DOI"
     " record when it is an import.",
     {"id": {"type": "string", "description": "block id, e.g. T.BO.4.4"}},
     ["id"]),
    ("qbit_uses", qbit_uses,
     "What one block uses: every citation row it makes, with the row's own math, so a"
     " citation can be read in the step that makes it.",
     {"id": {"type": "string"}, "via": VIA_SCHEMA,
      "row": {"type": "integer",
              "description": "restrict to one aligned-row index"}}, ["id"]),
    ("qbit_usedby", qbit_usedby,
     "Every row that cites one block, with the citing row's math, and every block"
     " that names one of its symbols.",
     {"id": {"type": "string"}, "via": VIA_SCHEMA}, ["id"]),
    ("qbit_closure", qbit_closure,
     "Transitive closure: everything a block rests on (down) or everything that rests"
     " on it (up), grouped by stratum.",
     {"id": {"type": "string"}, "via": VIA_SCHEMA,
      "direction": {"type": "string", "enum": ["down", "up"]}}, ["id"]),
    ("qbit_path", qbit_path,
     "A shortest citation chain from one block down to another, naming the row each"
     " step is made in.",
     {"from": {"type": "string"}, "to": {"type": "string"},
      "via": VIA_SCHEMA}, ["from", "to"]),
    ("qbit_impact", qbit_impact,
     "What a change to this block reaches: its reverse closure, its strata, and the"
     " checkers that would need re-running.",
     {"id": {"type": "string"}, "via": VIA_SCHEMA}, ["id"]),
    ("qbit_search", qbit_search,
     "Substring search over ids, symbols, names, prose, field text and DOIs.",
     {"q": {"type": "string"}, "limit": {"type": "integer"}}, ["q"]),
    ("qbit_checks", qbit_checks,
     "Which checks name a block, or the whole check-to-id table when no id is given.",
     {"id": {"type": "string", "description": "omit for the table"}}, []),
    ("qbit_ledger", qbit_ledger,
     "The corpus's own capacity law applied to its citation DAG: tick, degree, the"
     " sites above the cap, and the Godel information content.",
     {"id": {"type": "string", "description": "one block's line"},
      "stratum": {"type": "string", "description": "one stratum's row"},
      "top": {"type": "integer"}}, []),
    ("qbit_validate", qbit_validate,
     "The invariants: fixed point, dangling and forward citations, cycles, and the"
     " pinned row, tag and token counts.",
     {}, []),
]

HANDLERS = {name: fn for name, fn, *_ in TOOLS}
REQUIRED = {name: required for name, _, _, _, required in TOOLS}


def tool_spec(name, fn, description, props, required):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": props, "required": required,
                            "additionalProperties": False}}


def call(name, args):
    """Run one tool. Returns (text, is_error)."""
    if name not in HANDLERS:
        return f"unknown tool: {name}", True
    missing = [r for r in REQUIRED[name] if r not in args]
    if missing:
        return f"{name}: missing argument(s) {', '.join(missing)}", True
    try:
        return HANDLERS[name](CORPUS, args), False
    except ToolError as exc:
        return str(exc), True
    except Exception as exc:                                  # a tool must not kill the server
        return f"{name} failed: {type(exc).__name__}: {exc}", True


CORPUS = None


def respond(msg):
    """One JSON-RPC message in, one response out (or None for a notification)."""
    method, mid, params = msg.get("method"), msg.get("id"), msg.get("params") or {}
    if mid is None:
        return None                                   # notification: accepted, ignored
    if method == "initialize":
        result = {"protocolVersion": PROTOCOL,
                  "capabilities": {"tools": {"listChanged": False}},
                  "serverInfo": SERVER_INFO,
                  "instructions": "The qubitick corpus as a citation DAG. Read-only: "
                                  "edits go through the database and its tests."}
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [tool_spec(*t) for t in TOOLS]}
    elif method == "tools/call":
        name = params.get("name")
        text, is_error = call(name, params.get("arguments") or {})
        result = {"content": [{"type": "text", "text": text}], "isError": is_error}
    else:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def serve():
    global CORPUS
    CORPUS = Corpus()
    print(f"qubitick-dag: {CORPUS.stats['blocks']} blocks, "
          f"{CORPUS.stats['citations']} citation rows, ready on stdio", file=sys.stderr)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError as exc:
            print(json.dumps({"jsonrpc": "2.0", "id": None,
                              "error": {"code": -32700, "message": str(exc)}}),
                  flush=True)
            continue
        out = respond(msg)
        if out is not None:
            print(json.dumps(out), flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--list", action="store_true", help="print the tool table and exit")
    ap.add_argument("--call", metavar="TOOL", help="call one tool from the command line")
    ap.add_argument("--json", metavar="ARGS", default="{}",
                    help="arguments for --call, as JSON")
    args = ap.parse_args(argv)

    global CORPUS
    if args.list:
        for name, _, description, props, required in TOOLS:
            print(f"{name}({', '.join(required)})\n    {description}")
        return 0
    if args.call:
        CORPUS = Corpus()
        text, is_error = call(args.call, json.loads(args.json))
        print(text, file=sys.stderr if is_error else sys.stdout)
        return 1 if is_error else 0
    serve()
    return 0


if __name__ == "__main__":
    sys.exit(main())
