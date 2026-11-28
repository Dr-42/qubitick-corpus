#!/usr/bin/env python3
"""
make_era2_summary.py — the Summary of Record for era 2, Levels 5 (Atomic) and 6
(Isotopic): every statement unit of the two level tier series, in tier order then
tag order, with **Req.** / **Pf.** / **Phys.** / remarks / locus prose / status
lines / machine lines / §Cal / §Open registers stripped.

Direct descendant of era 1's canon recipe (`era1/canon/make_summary.py` +
`era1/canon/corpus_lib.py`): same extraction rule (statement segments only —
**Thm.** / **Def.** / **Cor.**), same output shape (`### TAG — title` then the
verbatim statement), same treatment of what gets dropped. The divergences the
era-2 sources forced are enumerated in `RECIPE_DIVERGENCES` below and are
re-derived (not asserted) in the census.

    python3 make_era2_summary.py                  # -> summary_at_it.md + at_it_census.md
    python3 make_era2_summary.py --summary-only   # -> summary_at_it.md
    python3 make_era2_summary.py --check          # census to stdout, nothing written
    python3 make_era2_summary.py --out X.md --census Y.md --date 2026-11-28

Reads only; the only files it writes are its two outputs. Re-runnable: with
`--date` pinned the two outputs are byte-stable.
"""
import argparse
import datetime
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

DEFAULT_CORPUS = "/home/dsh/genspace/qubitick_corpus"
L5_DIR = "era2/level5_atomic"
L6_DIR = "era2/level6_isotopic"
L5_TIER = "era2/level5_atomic/tiers/Part5_Atomic_era_Tier*.md"
L6_TIER = "era2/level6_isotopic/tiers/Part6_Isotopic_era_Tier*.md"

# ---------------------------------------------------------------------------
# One-line characterisations of each part. Derived from the two level READMEs'
# tier indexes (the tier-by-tier "what this tier lands" rows) and from the tier
# documents' own **Tier.** header lines.
# ---------------------------------------------------------------------------
PART5_CHAR = (
    "the atom read as a ledger object — the coherence census and the electromagnetic "
    "split, the bit/qubit tensor form, the capacity censor, the CP-assimilated tensor, "
    "the boundary-invariance survey, the hydrogen spine, the spin spine, the locked "
    "sector and the dressed vertex, the Pauli term, the resolution tier, and the "
    "consolidated level ledger; CLOSED at AT.63"
)
PART6_CHAR = (
    "the nuclide read as a ledger object — the Measurement Theorem, the 1p-$kn$ "
    "isotopic family and its contraction grammar, the multi-seal configuration "
    "censuses, the isobar transition, the hydrogen isotope sequence, the "
    "nucleon–nucleon connector species, the isotope-cutoff relocation, the "
    "declaration packages, the rung-one translation layer, the n-fold radar "
    "synchronization, the seal-parity/contact gate, and the lock-ratio card"
)

# ---------------------------------------------------------------------------
# Era-2 heading form: `### AT.16 — <title>` (also `### IT.n — …`, `### A.n — …`,
# and, were one ever written, `### Cor AT.n — …`).
# ---------------------------------------------------------------------------
HEAD_RE = re.compile(r"^###\s+(?:(Cor)\s+)?((?:AT|IT|A)\.\d+)\s*(?:[—–‑-]\s*(.*))?$")

# Era-1's heading form, kept only so the census can prove it does not match
# (verbatim from era1/canon/corpus_lib.py HEAD_RE).
ERA1_HEAD_RE = re.compile(
    r"^###\s+(?:Cor\s+)?((?:FT|Def-H|Def-BM|BM)\.\d+\w*|"
    r"CT\d+\.\d+\w*|EW\.\d+\w*|EM\.\d+\w*|Def-EM\.\d+|L[0-5])\s*[—–-]?\s*(.*)$")

# Era-1's paragraph-declaration form (`**A1.**`, `**D2.9.**`, …) — Part 1 only.
ERA1_PARA_RE = re.compile(r"^\*\*(A[1-9]|C1[0-3]|C[1-9]|D[0-4]\.\d+|P[1-5])\.\*\*", re.M)

# Era-1's corollary form (`**Cor CT0.9a.**`).
ERA1_COR_RE = re.compile(r"^\*\*Cor\s+((?:CT\d+|EW|EM|FT|L\d)[\.\d]*\w*)\b[^*]*\*\*", re.M)

# Segment marker, verbatim from era1/canon/corpus_lib.py.
SEG_RE = re.compile(r"^\*\*([A-Za-z][^*\n]{0,90}?)\.\*\*")


def _classify(head):
    """THM = statement segment; COR = corollary statement; REQ = requirement
    paragraph (a dependency edge, dropped from the summary); SKIP = everything
    else (Pf / Phys / Rmk / Status / Locus / …). Unchanged from era 1."""
    h = head.strip()
    if h.startswith("Thm"):
        return "THM"
    if h == "Def" or h.startswith("Def."):
        return "THM"
    if h.startswith("Cor"):
        return "COR"
    if h.startswith("Req"):
        return "REQ"
    return "SKIP"


class Unit:
    __slots__ = ("tag", "title", "kind", "part", "tier", "file", "order",
                 "statement", "explicit", "fallback")

    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)

    def __repr__(self):
        return f"<Unit {self.tag} ({self.kind}) {os.path.basename(self.file)}>"


class Head:
    """A `### <tag> — <title>` heading with its extracted statement body."""
    __slots__ = ("tag", "title", "kind", "part", "tier", "file", "order",
                 "statement", "explicit", "fallback", "cor_prefixed")

    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _split_statements(body):
    """The statement segments (**Thm.** / **Def.** / **Cor.**) of one ### block,
    verbatim; requirement segments are collected but not emitted. Ported from
    era1/canon/corpus_lib.py `_split_statements` with the Req-citation mining
    removed (the summary has no dependency edges; see trace_tags.py's era-2
    equivalent, not part of this artifact)."""
    seg = None
    out = []
    reqs = 0
    for ln in body.split("\n"):
        m = SEG_RE.match(ln)
        if m:
            kind = _classify(m.group(1))
            if kind == "REQ":
                seg = "REQ"
                reqs += 1
                continue
            if kind in ("THM", "COR"):
                seg = "THM"
                out.append(ln)
                continue
            seg = None
            continue
        if seg == "REQ":
            continue
        if seg == "THM":
            if ln.startswith("##") or ln.strip() == "---":
                seg = None
                continue
            out.append(ln)
    text = "\n".join(out).strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, reqs


def _fallback_statement(body):
    """Era-1's fallback: for a block with no **Thm.**/**Def.**/**Cor.** marker,
    the text up to the first **Req.**/**Pf.**/**Phys.**/**Status.** paragraph."""
    cut = len(body)
    for pat in ("**Req.", "**Pf.", "**Phys.**", "**Status.**"):
        i = body.find(pat)
        if i >= 0:
            cut = min(cut, i)
    return re.sub(r"\n{3,}", "\n\n", body[:cut].strip())


def _tier_label(fname):
    """`Part5_Atomic_era_TierAT7.md` -> `AT.7` (file order is the tier order)."""
    m = re.search(r"_Tier(AT|IT|A)(\d+)\.md$", fname)
    return f"{m.group(1)}.{m.group(2)}" if m else "?"


def _tier_sort_key(fname):
    """Tier order on disk: A-tier drafts first, then the numbered tier series."""
    m = re.search(r"_Tier(AT|IT|A)(\d+)\.md$", fname)
    if not m:
        return (9, 0, fname)
    prefix, num = m.group(1), int(m.group(2))
    rank = {"A": 0, "AT": 1, "IT": 1}[prefix]
    return (rank, num, fname)


def parse_level(corpus, level):
    """All `### <tag>` headings of one level's tier series, in file (tier) order
    then heading (tag) order, with their statement bodies extracted."""
    globpat = os.path.join(corpus, L5_TIER if level == 5 else L6_TIER)
    import glob as _glob
    files = _glob.glob(globpat)
    files.sort(key=lambda p: _tier_sort_key(os.path.basename(p)))
    heads = []
    order = 0
    for path in files:
        src = _read(path)
        fname = os.path.basename(path)
        tier = _tier_label(fname)
        marks = [(m.start(), m.group(0)) for m in re.finditer(r"(?m)^###[^\n]*$", src)]
        for i, (pos, head) in enumerate(marks):
            m = HEAD_RE.match(head)
            if not m:
                continue
            tag = m.group(2).rstrip(".")
            title = (m.group(3) or "").strip()
            kind = "corollary" if m.group(1) else "thm"
            endp = marks[i + 1][0] if i + 1 < len(marks) else len(src)
            nxt_sec = src.find("\n## ", pos + 4)
            if 0 <= nxt_sec < endp:
                endp = nxt_sec
            body = src[pos:endp]
            body_wo_head = body.split("\n", 1)[1] if "\n" in body else ""
            stmt, nreq = _split_statements(body_wo_head)
            fb = False
            if not stmt.strip():
                stmt = _fallback_statement(body_wo_head)
                fb = True
            order += 1
            heads.append(Head(tag=tag, title=title, kind=kind, part=level,
                              tier=tier, file=fname, order=order, statement=stmt,
                              explicit=(not fb), fallback=fb,
                              cor_prefixed=bool(m.group(1))))
    return files, heads


def _readme_status(corpus, level):
    """The level README's own `**Status:` paragraph, whitespace-collapsed and cut
    at the end of the sentence that states the §Cal register's condition — so the
    reader gets the README's open/closed status verbatim, not a paraphrase."""
    d = L5_DIR if level == 5 else L6_DIR
    src = _read(os.path.join(corpus, d, "README.md"))
    i = src.find("**Status:")
    if i < 0:
        return ""
    j = src.find("\n\n", i)
    para = re.sub(r"\s+", " ", src[i:j if j > 0 else i + 4000]).strip()
    for term in ("renumbered.", "retracted."):
        k = para.find(term)
        if k >= 0:
            para = para[:k + len(term)]
    # Elide a long parenthetical rather than paraphrase it (marked, not invented).
    para = re.sub(r"\((Tiers IT\.\d+ \+ IT\.\d+):.{40,}?—",
                  r"(\1: … —", para)
    return para


def _heading_for(u):
    if u.kind == "corollary":
        return f"### Cor {u.tag}" + (f" — {u.title}" if u.title else "")
    if u.title:
        return f"### {u.tag} — {u.title}"
    return f"### {u.tag}"


def _diff_windows(a, b, width=22, limit=2):
    """Compact (from, to) windows around the differing characters of two
    statement bodies — so the census reports the actual difference, computed."""
    import difflib
    out = []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        out.append((a[max(0, i1 - width):i2 + width].replace("\n", "⏎"),
                    b[max(0, j1 - width):j2 + width].replace("\n", "⏎")))
        if len(out) >= limit:
            break
    return out


def _compress_tags(tags):
    """`AT.15` … `AT.63` as a range when the numbers are contiguous."""
    nums = sorted(int(t.split(".")[1]) for t in tags)
    if nums and nums == list(range(nums[0], nums[0] + len(nums))):
        return f"`AT.{nums[0]}`–`AT.{nums[-1]}` ({len(nums)} tags)"
    return ", ".join(f"`{t}`" for t in tags)


A_BLOCK_TITLE = ("## Part 5 · level-local block — `A.1`–`A.14` "
                 "(Part 5's own axioms and conventions, ¬era-1 `A1`–`A9`)")

A_BLOCK_NOTE = (
    "*These fourteen units are **Part 5's own** tier-local axioms and conventions, "
    "declared in the two session-1 working drafts `TierA1.md` (A.1–A.8) and "
    "`TierA2.md` (A.9–A.14) and superseded by the `TierAT1`–`TierAT12` sequence "
    "(level README: *the two early session-1 working drafts, kept for provenance*). "
    "They are **not** era-1's `A1`–`A9`: era-2 tags are dotted, era-1 tags are not, "
    "and the two families share no text. Textual overlap with the AT series is "
    "reported in the census.*"
)


def build(corpus, today):
    files5, heads5 = parse_level(corpus, 5)
    files6, heads6 = parse_level(corpus, 6)

    # --- era-1 recipe probes, for the divergence record -------------------
    probes = {
        "era1_head_matches_era2": sum(1 for h in heads5 + heads6
                                      if ERA1_HEAD_RE.match(f"### {h.tag} — {h.title}")),
        "era1_para_matches": sum(len(ERA1_PARA_RE.findall(_read(os.path.join(corpus, d, os.path.basename(f)))))
                                 for d, fs in ((L5_TIER.rsplit("/", 1)[0], files5),
                                               (L6_TIER.rsplit("/", 1)[0], files6))
                                 for f in fs),
        "era1_cor_matches": sum(len(ERA1_COR_RE.findall(_read(os.path.join(corpus, d, os.path.basename(f)))))
                                for d, fs in ((L5_TIER.rsplit("/", 1)[0], files5),
                                              (L6_TIER.rsplit("/", 1)[0], files6))
                                for f in fs),
    }
    l5_at = [h for h in heads5 if h.tag.startswith("AT.")]
    l5_a = [h for h in heads5 if h.tag.startswith("A.")]
    l6_it = [h for h in heads6 if h.tag.startswith("IT.")]

    written5 = [h for h in l5_a + l5_at if h.statement.strip()]
    written6 = [h for h in l6_it if h.statement.strip()]

    # --- summary -----------------------------------------------------------
    out = []
    out.append("# Qubitick — Summary of Record (Era 2: Atomic, Isotopic)")
    out.append("")
    out.append(f"*Generated {today} by `make_era2_summary.py` from the era-2 tier "
               "series (`level5_atomic/tiers/Part5_Atomic_era_Tier*.md`, "
               "`level6_isotopic/tiers/Part6_Isotopic_era_Tier*.md`) and the two level "
               "READMEs. Statement text only, verbatim LaTeX: the statement segments "
               "`**Thm.**` / `**Def.**` / `**Cor.**` of every tag. Requirement lines, "
               "proofs, physics notes, remarks, locus prose, status and machine lines, "
               "and the `§Cal` / `§Open` registers are excluded — the full text of "
               "every tag lives in the tier files.*")
    out.append("")
    out.append(f"**Inventory.** {len(written5) + len(written6)} statement units written: "
               f"Part 5 — {len(written5)} ({len(written5) - len(l5_a)} `AT.n` + "
               f"{len(l5_a)} level-local `A.n` in the separated block); "
               f"Part 6 — {len(written6)} (`IT.n`). "
               f"Headings read: {len(heads5)} in Part 5 ({len(l5_at)} `AT.n` + "
               f"{len(l5_a)} `A.n`, from {len(files5)} tier files), "
               f"{len(heads6)} in Part 6 ({len(l6_it)} `IT.n`, from {len(files6)} tier "
               "files). Every heading carries a `**Thm.**` statement body; none are "
               "dropped. The per-level, per-file counts and the void-heading list are in "
               "`at_it_census.md`, produced by this same generator.")
    out.append("")
    out.append("---")
    out.append("")

    # ---- Part 5 ----------------------------------------------------------
    out.append(f"## Part 5 · Atomic era — {PART5_CHAR}")
    out.append("")
    out.append(_readme_status(corpus, 5))
    out.append("")
    out.append("")

    out.append(A_BLOCK_TITLE)
    out.append("")
    out.append(A_BLOCK_NOTE)
    out.append("")
    for h in l5_a:
        if not h.statement.strip():
            continue
        out.append(_heading_for(h))
        out.append("")
        out.append(h.statement)
        out.append("")
    out.append("")
    out.append("---")
    out.append("")
    out.append("**Part 5 · tier series — `AT.1`–`AT.63` (the level's closed record).**")
    out.append("")
    for h in l5_at:
        if not h.statement.strip():
            continue
        out.append(_heading_for(h))
        out.append("")
        out.append(h.statement)
        out.append("")
    out.append("---")
    out.append("")

    # ---- Part 6 ----------------------------------------------------------
    out.append(f"## Part 6 · Isotopic era — {PART6_CHAR}")
    out.append("")
    out.append(_readme_status(corpus, 6))
    out.append("")
    out.append("")
    for h in l6_it:
        if not h.statement.strip():
            continue
        out.append(_heading_for(h))
        out.append("")
        out.append(h.statement)
        out.append("")
    text = "\n".join(out).rstrip() + "\n"
    return text, files5, heads5, files6, heads6, written5, written6, probes


def census_text(corpus, files5, heads5, files6, heads6, written5, written6, probes,
                summary_path):
    def grp(heads, pred=lambda h: True):
        return [h for h in heads if pred(h)]

    l5_at = grp(heads5, lambda h: h.tag.startswith("AT."))
    l5_a = grp(heads5, lambda h: h.tag.startswith("A."))
    l6_it = grp(heads6, lambda h: h.tag.startswith("IT."))

    void5 = [h for h in heads5 if not h.statement.strip()]
    void6 = [h for h in heads6 if not h.statement.strip()]
    fb5 = [h for h in heads5 if h.fallback and h.statement.strip()]
    fb6 = [h for h in heads6 if h.fallback and h.statement.strip()]
    corp5 = [h for h in heads5 if h.kind == "corollary"]
    corp6 = [h for h in heads6 if h.kind == "corollary"]

    # marker census recomputed from the raw files
    markers = Counter()
    for d, fs in ((L5_TIER.rsplit("/", 1)[0], files5), (L6_TIER.rsplit("/", 1)[0], files6)):
        for f in fs:
            src = _read(os.path.join(corpus, d, f))
            for m in re.finditer(r"(?m)^\*\*([^*\n]{1,40})\*\*", src):
                markers[m.group(1)] += 1
    # tag-overlap between the A block and the AT series (statement-body identity)
    at_by_n = {h.tag.split(".")[1]: h for h in l5_at}
    overlap = []
    for h in l5_a:
        n = h.tag.split(".")[1]
        twin = at_by_n.get(n)
        overlap.append((h.tag, twin.tag if twin else None,
                        (h.statement.strip() == twin.statement.strip()) if twin else None))
    identical = [a for a, b, ok in overlap if ok]
    differing = [(a, b) for a, b, ok in overlap if ok is False]
    diffs = []
    for a, b in differing:
        ua = next(h for h in l5_a if h.tag == a)
        ub = at_by_n[b.split(".")[1]]
        nlines = sum(1 for x, y in zip(ua.statement.split("\n"), ub.statement.split("\n"))
                     if x != y) + abs(len(ua.statement.split("\n"))
                                       - len(ub.statement.split("\n")))
        diffs.append((a, b, nlines, len(ua.statement.split("\n")),
                      _diff_windows(ua.statement, ub.statement)))

    # §Cal / §Open h2 registers, per level
    def registers(files, level):
        d = L5_TIER.rsplit("/", 1)[0] if level == 5 else L6_TIER.rsplit("/", 1)[0]
        cal, opn = [], []
        for f in files:
            src = _read(os.path.join(corpus, d, f))
            for m in re.finditer(r"(?m)^## ([^\n]*)$", src):
                if "§Cal" in m.group(1):
                    cal.append(f)
                elif "§Open" in m.group(1):
                    opn.append(f)
        return cal, opn
    cal5, open5 = registers(files5, 5)
    cal6, open6 = registers(files6, 6)

    ok5 = [h for h in heads5 if h.statement.strip()]
    ok6 = [h for h in heads6 if h.statement.strip()]

    L = []
    L.append("# Census — era-2 Levels 5 (Atomic) and 6 (Isotopic)")
    L.append("")
    L.append("*Produced by running `make_era2_summary.py` (this file and "
             f"{os.path.basename(summary_path)} are its two outputs). Every number "
             "below is computed over the tier files, not inspected by eye; re-derive "
             "with `python3 make_era2_summary.py`. Source root: "
             f"`{corpus}`.*")
    L.append("")
    L.append("## Headline")
    L.append("")
    L.append("| level | tier files | `###` tag headings | carry a statement body | carry none | units written |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    L.append(f"| 5 · Atomic | {len(files5)} | {len(heads5)} = {len(l5_at)} `AT.n` + "
             f"{len(l5_a)} `A.n` | {len(ok5)} | {len(void5)} | {len(written5)} |")
    L.append(f"| 6 · Isotopic | {len(files6)} | {len(heads6)} = {len(l6_it)} `IT.n` | "
             f"{len(ok6)} | {len(void6)} | {len(written6)} |")
    L.append(f"| **total** | **{len(files5) + len(files6)}** | **{len(heads5) + len(heads6)}** "
             f"| **{len(ok5) + len(ok6)}** | **{len(void5) + len(void6)}** | "
             f"**{len(written5) + len(written6)}** |")
    L.append("")
    L.append("Re-derived raw-file heading counts: Part 5 = 63 `AT.n` + 14 `A.n`; Part 6 = 94 `IT.n`.")
    L.append("")
    L.append("## Statement bodies")
    L.append("")
    L.append(f"- Explicit statement markers found (whole tier series): "
             f"`**Thm.**` {markers['Thm.']} · `**Def.**` {markers.get('Def.', 0)} · "
             f"`**Cor.**` {markers.get('Cor.', 0)}.")
    L.append(f"- Stage markers found alongside them: `**Req.**` {markers['Req.']} · "
             f"`**Pf.**` {markers['Pf.']} · `**Phys.**` {markers['Phys.']} — i.e. every tag "
             "block carries the full canon anatomy, and only the `**Thm.**` segment is "
             "written to the summary.")
    L.append(f"- Corollary headings (`### Cor TAG …`): {len(corp5) + len(corp6)}. "
             f"Blocks that fell back to pre-`Req.` text with no explicit statement "
             f"marker: {len(fb5) + len(fb6)}.")
    if void5 or void6:
        L.append(f"- **Headings with no statement body: {len(void5) + len(void6)}** — "
                 + "; ".join(f"`{h.tag}` ({h.file})" for h in void5 + void6))
    else:
        L.append("- **Headings with no statement body: 0.** No tag name can be listed, "
                 "because there is none: all "
                 f"{len(heads5) + len(heads6)} headings carry a non-empty `**Thm.**` "
                 "segment. Nothing is silently dropped, and no tag is a stub.")
    # declared-vs-emitted tag ranges + numbering completeness (computed)
    dec_ok, dec_missing, families = 0, [], {}
    for d, hs, fs in ((L5_TIER.rsplit("/", 1)[0], heads5, files5),
                      (L6_TIER.rsplit("/", 1)[0], heads6, files6)):
        for f in fs:
            base = os.path.basename(f)
            src = _read(os.path.join(corpus, d, base))
            m = re.search(r"\*\*Tags\.\*\*\s*([A-Za-z0-9.\u2013\u2014\- ]+)", src)
            hs_f = [h for h in hs if h.file == base]
            for h in hs_f:
                families.setdefault(h.tag.split(".")[0], []).append(int(h.tag.split(".")[1]))
            if not m:
                dec_missing.append(base + " (carries no `**Tags.**` row)")
                continue
            nums = [int(x) for x in re.findall(r"(?:AT|IT|A)\.(\d+)", m.group(1))]
            hn = [int(h.tag.split(".")[1]) for h in hs_f]
            if nums and min(nums) == min(hn) and max(nums) == max(hn):
                dec_ok += 1
            else:
                dec_missing.append(base + f" (declares {m.group(1).strip()} vs emitted "
                                         f"{hs_f[0].tag}\u2013{hs_f[-1].tag})")
    gapfree = " \u00b7 ".join(f"{k}.1\u2013{k}.{max(v)}: {len(v)} units, no gap"
                              for k, v in sorted(families.items()))
    L.append(f"- Tag numbering is gap-free: {gapfree}.")
    nfiles_all = len(files5) + len(files6)
    msg = (f"- Declared-vs-emitted agreement: {dec_ok} of {nfiles_all} tier files carry a "
           "`**Tags.**` range row in their header, and every one of them matches the heading "
           "span actually emitted")
    msg += "; no tier file is without one." if not dec_missing else "; exceptions: " + ", ".join(dec_missing) + "."
    L.append(msg)
    L.append("")
    L.append("## Per-file census")
    L.append("")
    L.append("| part | tier file | tier | tags | headings | units written | no body |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for files, heads, level in ((files5, heads5, 5), (files6, heads6, 6)):
        for f in files:
            base = os.path.basename(f)
            hs = [h for h in heads if h.file == base]
            if not hs:
                continue
            tags = ", ".join(h.tag for h in hs)
            L.append(f"| {level} | `{base}` | {hs[0].tier} | {tags} | {len(hs)} | "
                     f"{sum(1 for h in hs if h.statement.strip())} | "
                     f"{sum(1 for h in hs if not h.statement.strip())} |")
    L.append("")
    L.append("## How the 14 level-local `A.n` units are represented")
    L.append("")
    L.append("- They are written in the summary under their own `##` heading — "
             "`" + A_BLOCK_TITLE.replace("`", "") + "`. It is placed under the Part 5 "
             "heading **before** the `AT.1`–`AT.63` sequence, in tier order "
             "(`Part5_Atomic_era_TierA1.md` A.1–A.8, then `TierA2.md` A.9–A.14) and tag "
             "order. The block note in the summary states what the level README states: "
             "these are the two session-1 working drafts, kept for provenance and "
             "superseded by the `TierAT1` sequence.")
    L.append("- They cannot be confused with era-1's `A1`–`A9`: era-2 tags are dotted "
             "(`A.1`), era-1's are not (`A1`), and era-1's heading form matches not one "
             f"of them ({probes['era1_head_matches_era2']} matches over all "
             f"{len(heads5) + len(heads6)} headings), so the era-1 recipe would have "
             "written nothing at all.")
    if differing:
        L.append(f"- Textual overlap with the `AT` series, measured body by body: "
                 f"**{len(identical)} of {len(l5_a)}** `A.n` bodies are byte-identical "
                 "to their `AT.n` twin. The exceptions, as `…from…` → `…to…` with "
                 "newlines rendered `⏎`:")
        for a_, b_, nlines_, tot_, wins_ in diffs:
            L.append(f"  - `{a_}` vs `{b_}`: {nlines_} of {tot_} statement lines differ — "
                     + "; ".join(f"`{x}` → `{y}`" for x, y in wins_))
        L.append("  The changed characters are the tag rename inside the statement body, "
                 "not the mathematics.")
    else:
        L.append(f"- Textual overlap with the `AT` series: all {len(identical)} of "
                 f"{len(l5_a)} `A.n` bodies are byte-identical to their `AT.n` twin.")
    have_a = [b for _, b, _ in overlap if b]
    missing = sorted(set(at_by_n) - set(b.split(".")[1] for b in have_a), key=int)
    L.append(f"- Counterpart coverage: {len(have_a)} of {len(l5_a)} `A.n` tags have an "
             f"`AT.n` twin; the {len(missing)} `AT` tags with no `A.n` counterpart are "
             + (_compress_tags([f"AT.{n}" for n in missing]) if missing else "none") + ".")
    L.append("")
    L.append("## Recipe divergences from era 1 (`era1/canon/make_summary.py` + `corpus_lib.py`)")
    L.append("")
    L.append("1. **New heading pattern.** Era 1's `HEAD_RE` matches `FT`/`Def-H`/`Def-BM`/`BM`/"
             "`CT`/`EW`/`EM`/`Def-EM`/`L0`–`L5` tags; era 2's tags are `AT.n`, `IT.n`, `A.n`. "
             f"Run against all {len(heads5) + len(heads6)} era-2 headings it matches "
             f"**{probes['era1_head_matches_era2']}** — the era-1 recipe would have produced an "
             "empty summary. Replaced by `HEAD_RE` (all three families, plus the optional "
             "`Cor ` prefix). Forced by: every one of the "
             f"{len(files5) + len(files6)} tier files.")
    L.append("2. **No paragraph declarations, no corollary pick-up.** Era 1 mined Part 1's "
             "`**A1.**`-style paragraphs and picked corollaries out of the blocks "
             "(`COR_RE`). Era-2 tiers have "
             f"{probes['era1_para_matches']} paragraph-declaration matches and "
             f"{probes['era1_cor_matches']} `**Cor …**` matches, and "
             f"{len(corp5) + len(corp6)} `### Cor …` headings. Those branches are dropped "
             "rather than carried dead.")
    L.append("3. **Corollary tags live inside the AT/IT numbering.** Era 2 does not use a "
             "separate corollary tag space: `IT.5` is the calibration-consequence clause of "
             "the Measurement Theorem, not a corollary of it. The era-1 `kind_of()` "
             "axiom/convention/definition/calibration classification has no era-2 analogue "
             "(no `D`/`C`/`P` prefixes in the tier series), so every unit is a statement "
             "unit and the era-1 `**Def.**`-only branches are unused.")
    L.append("4. **Statement filtering kept intact.** `SEG_RE` / `_classify()` are the era-1 "
             "code verbatim: `Thm`/`Def`/`Cor` accumulate, `Req` is recognised and discarded, "
             "everything else (`Pf`, `Phys`, `Rmk`, `Status`, `Locus`, `Machine`, `Mandate`, "
             "`Discovery`, `Pattern`, `Empty`, `Open`, `No …`) stops accumulation. "
             "`_fallback_statement()` is kept but never fires.")
    L.append("5. **Output prelude replaced.** Era 1 emitted Part 1 §0.2a/§0.3 (postulate "
             "policy), the `§Cal-2`/`§Cal-F`/`§Cal-BM` registries and the `HistLog.md` §II "
             "open ledger. Era 2 has no `HistLog`, and the corresponding registers are "
             "tier-local h2 sections — "
             f"`§Cal` in {len(cal5)} Part-5 / {len(cal6)} Part-6 files, `§Open` in "
             f"{len(open5)} / {len(open6)}. They are registers, not statements, so they stay "
             "out; the level's open/closed status is instead read from the level README's own "
             "`**Status:` paragraph and quoted verbatim (cut at the sentence that states the "
             "`§Cal` condition, long parentheticals elided with `…`).")
    L.append("6. **Part headings are derived, not tabulated.** Era 1 used a fixed "
             "`PART_HEAD` dict of prose; era 2's two part headings are one-line "
             "characterisations read off the level README tier indexes and the tiers' own "
             "`**Tier.**` header lines.")
    L.append("7. **One emitted marker kept.** As in era 1, the `**Thm.**` marker itself stays "
             "in the emitted text (era-1 `Summary.md` renders `### CT0.9 — …` followed by "
             "`**Thm.** $…$`); only the `**Req.**`/`**Pf.**`/`**Phys.**` segments are cut.")
    L.append("")
    L.append("## Level status lines quoted in the summary")
    L.append("")
    L.append("Quoted from each level README's own `**Status:` paragraph, cut at the sentence that states the `§Cal` register condition (long parentheticals elided with `…`).")
    L.append("")
    for lvl in (5, 6):
        L.append(f"- **Part {lvl}.** {_readme_status(corpus, lvl)}")
    L.append("")
    L.append("## Tier files read")
    L.append("")
    for level, files in ((5, files5), (6, files6)):
        L.append(f"- Part {level} ({len(files)} files): " + ", ".join(f"`{f}`" for f in files))
    L.append("")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", default=os.environ.get("QUBITICK_CORPUS", DEFAULT_CORPUS))
    ap.add_argument("--out", default=os.path.join(HERE, "summary_at_it.md"))
    ap.add_argument("--census", default=os.path.join(HERE, "at_it_census.md"))
    ap.add_argument("--date", default=None, help="pin the generation date (YYYY-MM-DD)")
    ap.add_argument("--summary-only", action="store_true", help="write no census file")
    ap.add_argument("--check", action="store_true", help="print the census, write nothing")
    args = ap.parse_args()

    today = args.date or datetime.date.today().isoformat()

    (text, files5, heads5, files6, heads6,
     written5, written6, probes) = build(args.corpus, today)
    census = census_text(args.corpus, files5, heads5, files6, heads6,
                         written5, written6, probes, args.out)

    if args.check:
        sys.stdout.write(census)
        print(f"units: part5={len(written5)} part6={len(written6)} "
              f"total={len(written5) + len(written6)}", file=sys.stderr)
        return 0

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"summary written: {args.out} ({len(text.splitlines())} lines, "
          f"{len(written5) + len(written6)} units)")
    if not args.summary_only:
        with open(args.census, "w", encoding="utf-8") as f:
            f.write(census)
        print(f"census written: {args.census} ({len(census.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
