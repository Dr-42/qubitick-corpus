"""Classify `text` tokens into citations, judgement tags, and language.

Every `\\text{...}` span is one of three things:

    cite  a block id, optionally a range -- resolvable against `block`
    tag   a judgement label (LA, AN, CM, GT, DG, ZFC, ...) -- not a block
    text  language -- the residue we intend to drive to zero

Citations close an aligned row, so a citation's row index (the count of
top-level `\\\\` before it) is its position in the proof, which is what the DAG
records.

Ranges expand to their members. Two written forms occur:

    A.S.N.lo-hi        the tail repeats the tier, e.g. T.QB.0.4-0.7
    A.S.N.lo-A.S.N.hi  both ends explicit

A span that looks like a range but cannot be resolved is still classified as a
citation and carries `unresolved`, so nothing is silently dropped and the
anomaly is visible in the report.
"""

import re

__all__ = ["classify", "citations", "unresolved", "CITE", "TAG", "TEXT"]

CITE, TAG, TEXT = "cite", "tag", "text"

ROW_BREAK = "\\\\"
BLOCK_ID = re.compile(r"^([ADTM])\.(\d+)$|^([ADTM])\.([A-Z]{2})\.(\d+)\.(\d+)$")
RANGE_SEP = re.compile(r"\s*[\u2013\u2014-]\s*")
TAG_SHAPE = re.compile(r"^[A-Z][A-Z0-9]{1,5}$")

_ATOM = re.compile(r"^([ADT]\.(?:[A-Z]{2}\.)?\d+\.)(\d+)$")     # X.S.N.seq or X.N.seq
# a single id, including the dotted axiom form A.1
_SINGLE = re.compile(r"^[ADTM]\.(?:\d+|[A-Z]{2}\.\d+\.\d+)$")


def _atom(s):
    m = _ATOM.match(s)
    if not m:
        return None
    return m.group(1), int(m.group(2))


def _tail(s, prefix):
    """A range tail: either a bare seq, or the tier repeated then the seq."""
    if re.fullmatch(r"\d+", s):
        return int(s)
    tier = prefix.rstrip(".").rsplit(".", 1)[-1]
    m = re.fullmatch(r"(\d+)\.(\d+)", s)
    if m and m.group(1) == tier:
        return int(m.group(2))
    return None


def _expand(inner):
    """Map a span's inner text to (kind, [ids], unresolved_flag)."""
    if _SINGLE.match(inner):
        return CITE, [inner], False

    a = _atom(inner)
    if a:
        return CITE, [a[0] + str(a[1])], False

    parts = RANGE_SEP.split(inner)
    if len(parts) == 2:
        lo, hi = _atom(parts[0]), None
        if lo:
            hi = _tail(parts[1], lo[0])
            if hi is not None:
                step = 1 if hi >= lo[1] else -1
                return CITE, [lo[0] + str(k) for k in range(lo[1], hi + step, step)], False
        # both ends explicit
        h = _atom(parts[1])
        if lo and h and lo[0] == h[0]:
            step = 1 if h[1] >= lo[1] else -1
            return CITE, [lo[0] + str(k) for k in range(lo[1], h[1] + step, step)], False
        if re.match(r"^[ADTM]\.", parts[0]) or re.match(r"^[ADTM]\.", parts[1]):
            return CITE, [], True          # range-shaped but not resolvable
        return TEXT, [], False

    if TAG_SHAPE.match(inner):
        return TAG, [], False
    return TEXT, [], False


def classify(toks):
    """Re-kind a copy of the tokens. Returns (tokens, cite_rows, tag_rows) and sets
    `unresolved` on range-shaped spans that could not be expanded."""
    out, cites, tags = [], [], []
    row = 0
    for pos, t in enumerate(toks):
        if t.kind == "cmd" and t.text == ROW_BREAK:
            row += 1
        if t.kind != "text":
            out.append(t)
            continue
        kind, ids, bad = _expand(t.inner)
        out.append(type(t)(t.text, kind, t.sp, t.nl))
        if kind == CITE:
            if not ids:
                cites.append({"pos": pos, "row": row, "ord": 0, "cited": None,
                              "literal": t.inner, "unresolved": True})
            for ord_, cid in enumerate(ids):
                cites.append({"pos": pos, "row": row, "ord": ord_, "cited": cid,
                              "literal": t.inner, "unresolved": False})
        elif kind == TAG:
            tags.append({"pos": pos, "row": row, "ord": 0, "tag": t.inner})
    return out, cites, tags


def citations(toks):
    return classify(toks)[1]


def unresolved(cites):
    """Citation rows that are range-shaped but carry no expansion."""
    return [c for c in cites if c.get("unresolved")]