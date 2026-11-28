#!/usr/bin/env python3
"""Emit the corpus as a LaTeX specification, and compile it with tectonic.

The corpus states its mathematics as LaTeX already, so the document is the corpus:
one entry per block in corpus order, its fields set as display math, its id a
hyperlink target. Nothing is translated -- a block that will not compile is a
block whose statement is not valid LaTeX.

Math does not wrap. A corpus field is one long expression, and set whole it runs
off the page: the proof rows average 224 characters and the worst is 733. So each
display is broken at its top-level operators and packed to the measure -- and the
measure is not guessed. A first pass typesets every candidate segment with
`\\settowidth` and reports its width, the second packs lines from those widths.
That pass is cached in `build/widths.json`, keyed by the segment text.

Two idioms make the breaks honest: a break inside `\\Bigl(...\\Bigr)` becomes
`\\left(...\\right.` on one line and `\\left....\\right)` on the next, and a break
is never taken inside a brace group, an environment, or a superscript.

    python3 tools/emit_pdf.py [--no-pdf] [--remeasure] [--out DIR]
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from qcorpus import db, store

TECTONIC = os.path.join(HERE, "tools", "tectonic.sh")
MEASURE_PT = 450.0        # the text measure is 470pt: 12pt of indent, 8pt of glue

KIND = {
    "A": ("Axiom", "axmc"),
    "M": ("Method", "mthc"),
    "D": ("Definition", "defc"),
    "T": ("Theorem", "thmc"),
}
ERA = {
    "BT": ("Era 0 — Informational", "Bitic"),
    "QB": ("Era 0 — Informational", "Qubitic"),
    "BO": ("Era 1 — Subatomic", "Bosonic"),
    "FR": ("Era 1 — Subatomic", "Fermionic"),
    "HD": ("Era 1 — Subatomic", "Hadronic"),
    "AT": ("Era 2 — Chemical", "Atomic"),
    "IT": ("Era 2 — Chemical", "Isotopic"),
    "MO": ("Era 2 — Chemical", "Molecular"),
    "AR": ("Era 3 — Macroscopic", "Anthropic"),
    "ST": ("Era 3 — Macroscopic", "Stellar"),
    "HZ": ("Era 3 — Macroscopic", "Horizmic"),
    "GL": ("Era 4 — Extragalactic", "Galactic"),
    "SY": ("Era 4 — Extragalactic", "Syngalactic"),
    "SG": ("Era 4 — Extragalactic", "Supergalactic"),
    "CR": ("Era 5 — Cosmological", "Cosmoretic"),
    "U": ("Era 5 — Cosmological", "Universal"),
}
FIELD_LABEL = {"Stmt": "Statement", "Type": "Type", "Sema": "Semantics",
               "Proof": "Proof", "DOI": "DOI"}

PREAMBLE = r"""\documentclass[10pt,twoside,fleqn,openany]{book}
\usepackage[a4paper,top=20mm,bottom=22mm,left=21mm,right=21mm,headheight=14pt]{geometry}
\usepackage{amsmath,amssymb,mathtools}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage{needspace}
\usepackage[hidelinks,bookmarks=true,bookmarksnumbered=false]{hyperref}
\allowdisplaybreaks[2]
\allowdisplaybreaks[2]

\definecolor{axmc}{HTML}{B3455E}
\definecolor{mthc}{HTML}{8163A8}
\definecolor{defc}{HTML}{3B6EA5}
\definecolor{thmc}{HTML}{2F7D4F}
\colorlet{blkc}{thmc}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE,RO]{\sffamily\scriptsize\thepage}
\fancyhead[LO]{\sffamily\scriptsize\nouppercase{\rightmark}}
\fancyhead[RE]{\sffamily\scriptsize\nouppercase{\leftmark}}
\renewcommand{\headrulewidth}{0.3pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.6mm}
\setlength{\mathindent}{4mm}
\setlength{\abovedisplayskip}{1.2mm}
\setlength{\belowdisplayskip}{1.6mm}
\setlength{\abovedisplayshortskip}{0.6mm}
\setlength{\belowdisplayshortskip}{1mm}

% a block: id, its name, and what kind of statement it is, ruled in its colour
\newcommand{\blockhead}[3]{%
  \par\needspace{6\baselineskip}\vspace{3.2mm}%
  \hypertarget{blk:#1}{}%
  {\sffamily\bfseries\color{blkc}#1}%
  \ifx\relax#2\relax\else\hspace{2.4mm}{\sffamily\bfseries #2}\fi
  \hfill{\sffamily\scriptsize\color{blkc!65!black}#3}\par\vspace{0.4mm}%
  {\color{blkc!45!white}\rule{\linewidth}{0.4pt}}\par\vspace{0.9mm}%
}
\newcommand{\fldlabel}[1]{%
  \par{\sffamily\scriptsize\color{black!55}\MakeUppercase{#1}}\par\vspace{-0.4mm}%
}
\newcommand{\doi}[1]{%
  \par\vspace{0.4mm}{\sffamily\scriptsize\color{black!55}DOI}\hspace{1.6mm}%
  {\small\ttfamily\href{https://doi.org/#1}{#1}}\par%
}
\newcommand{\annot}[1]{\par{\small\itshape\color{black!72}#1}\par\vspace{0.4mm}}
\newcommand{\refentry}[2]{%
  \par\vspace{0.6mm}{\sffamily\scriptsize\color{black!55}REFERENCE}\hspace{1.6mm}%
  {\scriptsize\raggedright\hypertarget{ref#1}{}[#1]\hspace{2.2mm}#2\par}%
}
\newcommand{\bibentry}[2]{%
  \par\vspace{1.6mm}\noindent{\small[#1]}\hspace{2.6mm}%
  \parbox[t]{\dimexpr\linewidth-9mm\relax}{\small\raggedright #2\par}%
}
\newcommand{\entry}[4]{%
  \colorlet{blkc}{#1}%
  \blockhead{#2}{#3}{#4}%
}
\newcommand{\stratum}[2]{%
  \chapter*{#2}%
  \addcontentsline{toc}{chapter}{#2}%
  \markboth{#2}{#2}%
  \vspace{-2mm}{\sffamily\scriptsize\color{black!55}#1}\par\vspace{2mm}%
}
"""

# ---------------------------------------------------------------------------
# tokenising and breaking

_TOKEN = re.compile(r"\\[A-Za-z]+|\\.|[{}]|.", re.S)
_OPEN = {r"\left", r"\Bigl", r"\bigl", r"\Biggl", r"\biggl", r"\langle", r"\lfloor",
         r"\lceil", r"\lvert", r"\lVert", r"\lbrack", r"\lbrace"}
_CLOSE = {r"\right", r"\Bigr", r"\bigr", r"\Biggr", r"\biggr", r"\rangle", r"\rfloor",
          r"\rceil", r"\rvert", r"\rVert", r"\rbrack", r"\rbrace"}
_SYM_OPEN = {r"\langle": r"\langle", r"\lfloor": r"\lfloor", r"\lceil": r"\lceil",
             r"\lvert": r"|", r"\lVert": r"\|", r"\lbrack": r"[", r"\lbrace": r"\{"}
_SYM_CLOSE = {r"\rangle": r"\rangle", r"\rfloor": r"\rfloor", r"\rceil": r"\rceil",
              r"\rvert": r"|", r"\rVert": r"\|", r"\rbrack": r"]", r"\rbrace": r"\}"}
_BREAK = {r"\implies", r"\iff", r"\Longleftrightarrow", r"\Longrightarrow", r"\Rightarrow",
          r"\to", r"\wedge", r"\vee", r":=", r"\coloneqq", r"=", r"\le", r"\ge",
          r"\subset", r"\sim", r"\approx"}


class Scan:
    """A display's tokens, with the structure a line break has to respect.

    `by_open` maps an opening delimiter to its closing one, tracking
    `\left(...\right)` and `\Bigl(...\Bigr)` alike, so a break inside a group can
    close it with `\right.` and reopen it with `\left.`. A sized delimiter is two
    tokens -- the control word and the character it sizes -- and `open_end`/
    `close_end` say how many tokens that is, because a converted delimiter
    replaces both."""

    def __init__(self, text):
        self.toks = _TOKEN.findall(text)
        n = self.n = len(self.toks)
        self.blocked = [True] * (n + 1)
        self.by_open = {}         # open index -> [close index, open_end, char, close_end, end_char]
        self.close_of = {}        # close index -> open index
        brace = env = 0
        stack = []
        for i, t in enumerate(self.toks):
            # a break inside a brace group or an environment is misplaced; so is
            # one that would separate a script from its argument or start a line
            # with `_` or `^`
            self.blocked[i] = (brace > 0 or env > 0 or t in ("_", "^")
                               or (i > 0 and self.toks[i - 1] in ("_", "^")))
            if t == r"\begin":
                env += 1
            elif t == r"\end":
                env -= 1
            elif t == "{":
                brace += 1
            elif t == "}":
                brace -= 1
            elif t in _OPEN:
                if t in _SYM_OPEN:
                    stack.append([i, i + 1, _SYM_OPEN[t]])
                else:
                    stack.append([i, i + 2, self.toks[i + 1] if i + 1 < n else ""])
            elif t in _CLOSE and stack:
                o = stack.pop()
                end_char = _SYM_CLOSE.get(t, None)
                close_end = i + 1 if end_char is not None else i + 2
                self.close_of[i] = o[0]
                self.by_open[o[0]] = [i, o[1], o[2], close_end,
                                      end_char if end_char is not None
                                      else (self.toks[i + 1] if i + 1 < n else "")]
        self.blocked[n] = brace > 0 or env > 0

    def cuts(self):
        """Token indices a line may break before: a top-level operator."""
        return [i for i, t in enumerate(self.toks)
                if i and t in _BREAK and not self.blocked[i]]

    def text(self, a, b):
        """Tokens [a, b) as LaTeX, closed and reopened where the cut falls.

        A group the cut lands inside is written `\\left(...\\right.` on this line
        and `\\left....\\right)` on the next, which is how a bracketed expression
        is split without leaving a dangling delimiter."""
        out, i = [], a
        while i < b:
            g = self.by_open.get(i)
            if g and g[0] >= b:
                out.append("\\left" + g[2])
                i = g[1]
                continue
            o = self.close_of.get(i)
            if o is not None and o < a:
                og = self.by_open[o]
                out.append("\\right" + og[4])
                i = og[3]
                continue
            out.append(self.toks[i])
            i += 1
        # every group open at the cut is closed here and reopened on the next
        # line, wherever it was opened: the lead below is what reopens them
        for i, g in self.by_open.items():
            if i < b <= g[0]:
                out.append("\\right.")
        lead = "".join("\\left." for i, g in self.by_open.items() if i < a <= g[0])
        body = "".join(out)
        if a < b and self.toks[a] in _BREAK:
            # an operator at the head of a line would be set as an ordinary atom;
            # an empty group restores its binary spacing
            body = "{}" + body
        return lead + body


def _md5(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()[:16]


_LEFT_WORD = re.compile(r"\\left(?![A-Za-z])")
_RIGHT_WORD = re.compile(r"\\right(?![A-Za-z])")


def _sanitize(seg):
    """For measuring: an unpaired \\left will not typeset, so set sizes instead.

    The match must stop at a control-word boundary: `\\leftarrow` is not `\\left`."""
    seg = _RIGHT_WORD.sub(r"\\bigr", _LEFT_WORD.sub(r"\\bigl", seg))
    # a link has no width of its own, and hyperref is not loaded to measure it
    return re.sub(r"\\hyperlink\{[^}]*\}", "", seg)


def _estimate(seg):
    """Before a segment has been measured: about 5.4pt per rendered symbol."""
    return 5.4 * len(re.sub(r"\\[A-Za-z]+|\\.", "X", seg))


def plan_lines(scan, cut_width, full_width, cite, cite_width, budget):
    """Pack a display into lines that fit `budget` points.

    `cut_width[i]` is the measured width from the display's start to cut i, so a
    segment costs the difference. The citation rides the last line and is charged
    to it, which is what decides whether one more break is needed."""
    cuts = scan.cuts()
    if not cuts:
        line = scan.text(0, scan.n)
        return [line + (r"\qquad " + cite if cite else "")]
    cum = [0.0] + cut_width + [full_width]
    positions = [0] + cuts + [scan.n]
    last = len(positions) - 1
    bounds, s = [], 0
    while s < last:
        if cum[last] - cum[s] + cite_width <= budget:
            s = last
            break
        t = s + 1
        while t + 1 <= last:
            nxt = t + 1
            # the last segment carries the citation, so it has less room
            if cum[nxt] - cum[s] <= budget - (cite_width if nxt == last else 0):
                t = nxt
            else:
                break
        if t == s:
            t = s + 1        # nothing fits: one operator stays on this line
        bounds.append(t)
        s = t
    bounds.append(last) if not bounds or bounds[-1] != last else None
    lines, prev = [], 0
    for b in bounds:
        line = scan.text(positions[prev], positions[b])
        if prev:
            line = r"\hspace*{1.2em}" + line    # a continuation, not a new row
        lines.append(line)
        prev = b
    if cite:
        lines[-1] += r"\qquad " + cite
    return lines


def measure_segments(segments, out_dir):
    """Typeset each segment once and read its width out of the log."""
    if not segments:
        return {}, 0
    doc = [r"\documentclass{article}", r"\nonstopmode",
           r"\usepackage{amsmath,amssymb,mathtools}",
           r"\newlength{\w}", r"\begin{document}"]
    for seg in segments:
        doc.append(r"\settowidth{\w}{$\displaystyle " + _sanitize(seg) + r"$}")
        doc.append(r"\typeout{SEGW " + _md5(seg) + r" \the\w}")
    doc.append(r"\end{document}")
    path = os.path.join(out_dir, "measure.tex")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(doc))
    log = os.path.join(out_dir, "measure.log")
    r = subprocess.run(["sh", TECTONIC, "-X", "compile", path,
                        "--outdir", out_dir, "--keep-logs"],
                       capture_output=True, text=True)
    if not os.path.exists(log):
        raise SystemExit("measurement run failed:\n" + (r.stdout + r.stderr)[-3000:])
    out = {}
    for m in re.finditer(r"SEGW ([0-9a-f]{16}) ([\d.]+)pt",
                         open(log, encoding="utf-8", errors="replace").read()):
        out[m.group(1)] = float(m.group(2))
    return out, len(segments)


# ---------------------------------------------------------------------------
# rendering

def tex_escape(s):
    out = []
    for ch in s:
        out.append({
            "\\": r"\textbackslash{}",
            "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
            "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
            "·": r"\textperiodcentered{}", "–": "--", "—": "---",
        }.get(ch, ch))
    return "".join(out)


# a citation in a field is written [\text{A.1}] or [\text{A.2, D.BT.3.1}]; the ids
# are what the DAG records, so they are what the page links to
_CITE = re.compile(r"\[\s*\\text\{([^{}]*)\}\s*\]")
_ID = re.compile(r"^[ADTM]\.(?:\d+|[A-Z]{2}\.\d+\.\d+)$")


def link_citations(text):
    """Point every citation at the entry it names."""
    def repl(m):
        parts = [p.strip() for p in m.group(1).split(",") if p.strip()]
        if not parts or not all(_ID.match(p) for p in parts):
            return m.group(0)
        linked = ", ".join(r"\hyperlink{blk:%s}{%s}" % (p, p) for p in parts)
        return "[\\text{%s}]" % linked
    return _CITE.sub(repl, text)


def tex_prose(s):
    out, i = [], 0
    while i < len(s):
        a = s.find("$", i)
        if a < 0:
            out.append(tex_escape(s[i:]))
            break
        b = s.find("$", a + 1)
        if b < 0:
            out.append(tex_escape(s[i:]))
            break
        out.append(tex_escape(s[i:a]) + s[a:b + 1])
        i = b + 1
    return "".join(out)


def split_rows(inner):
    """Rows of an aligned body, split at depth-0 `\\\\`."""
    rows, buf, brace, env = [], "", 0, 0
    for t in _TOKEN.findall(inner):
        if t == r"\\" and brace == 0 and env == 0:
            rows.append(buf)
            buf = ""
            continue
        if t == r"\begin":
            env += 1
        elif t == r"\end":
            env -= 1
        elif t == "{":
            brace += 1
        elif t == "}":
            brace -= 1
        buf += t
    if buf.strip():
        rows.append(buf)
    return [r.strip() for r in rows if r.strip()]


def split_cite(row):
    """A row's mathematics and the citation cell it ends with (`&& [\\text{...}]`)."""
    s = Scan(row)
    for i, t in enumerate(s.toks):
        if (t == "&" and i + 1 < len(s.toks) and s.toks[i + 1] == "&"
                and not s.blocked[i]):
            left = row[:len("".join(s.toks[:i]))]
            right = "".join(s.toks[i + 2:]).strip()
            return left.replace("&", "").strip(), right
    return row.replace("&", "").strip(), ""


def proof_displays(text):
    """A proof as a list of (math, citation) displays: its aligned rows."""
    m = re.search(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", text, re.S)
    if not m:
        return [(" ".join(text.split()), "")]
    return [split_cite(r) for r in split_rows(m.group(1))]


def display_source(text, name):
    """The (math, citation) displays a field is set from."""
    if name == "Proof":
        return proof_displays(text)
    return [(" ".join(text.split()), "")]


# ---------------------------------------------------------------- references
# The corpus field holds a DOI and nothing else, so what a reader sees beside an
# import is built here, from the record `tools/doi_resolve.py` took off Crossref.
# The style is the one mathematics and physics use -- author, italic title, journal
# abbreviated, volume in bold, year in parentheses, pages, then the DOI -- and the
# numbered list at the back is the same record once more.

JOURNAL = {
    "Mathematische Annalen": "Math. Ann.",
    "Transactions of the American Mathematical Society": "Trans. Amer. Math. Soc.",
    "The Annals of Mathematics": "Ann. of Math.",
    "Zeitschrift für Physik": "Z. Phys.",
    "Acta Mathematica": "Acta Math.",
    "Journal of Mathematical Physics": "J. Math. Phys.",
    "An Introduction To The Theory Of Numbers": "An Introduction to the Theory of Numbers",
}

_GREEK = {"\u00e4": r'\"a', "\u00f6": r'\"o', "\u00fc": r'\"u', "\u00c4": r'\"A',
          "\u00d6": r'\"O', "\u00dc": r'\"U', "\u00df": r"\ss{}",
          "\u00e9": r"\'e", "\u00e8": r"\`e", "\u00ea": r"\^e", "\u00e0": r"\`a",
          "\u00e7": r"\c{c}", "\u00f1": r"\~n", "\u00f8": r"\o{}", "\u00e5": r"\aa{}"}


def tex_ref(s):
    """Reference text: corpus escaping, plus the accented letters a title may carry."""
    out = []
    for ch in s:
        if ch in _GREEK:
            out.append(_GREEK[ch])
        elif ch == "\ufffd":
            out.append("")
        else:
            out.append(tex_escape(ch))
    return "".join(out)


def load_references():
    path = os.path.join(HERE, "tools", "references.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _undoubled(name):
    """`Oxford University PressOxford` -> `Oxford University Press`.

    Some Crossref records repeat the front of the publisher at the end, so the tail
    is dropped while it still matches the head. Nothing is guessed: the test is that
    the trailing characters are literally the leading ones."""
    while len(name) > 3:
        hit = False
        for n in range(len(name) // 2, 3, -1):
            if name[-n:] == name[:n]:
                name = name[:-n]
                hit = True
                break
        if not hit:
            break
    return name


def _pages(page):
    return tex_ref(page.replace("-", "\u2013").replace("\u2013\u2013", "\u2013"))


def format_reference(rec):
    """One record as a citation: mathematician's order, DOI last, always present."""
    authors = rec.get("authors") or []
    if len(authors) == 1:
        who = tex_ref(authors[0])
    elif len(authors) == 2:
        who = "%s and %s" % (tex_ref(authors[0]), tex_ref(authors[1]))
    elif authors:
        who = "%s, and %s" % (", ".join(tex_ref(a) for a in authors[:-1]),
                              tex_ref(authors[-1]))
    else:
        who = ""
    title = tex_ref(rec.get("title", ""))
    container = JOURNAL.get(rec.get("container", ""), tex_ref(rec.get("container", "")))
    year = tex_ref(rec.get("year", ""))
    volume = tex_ref(rec.get("volume", ""))
    issue = tex_ref(rec.get("issue", ""))
    pages = _pages(rec.get("page", ""))
    publisher = tex_ref(_undoubled(rec.get("publisher", "")))
    doi = rec.get("doi", "")
    kind = rec.get("type", "")

    parts = []
    if who:
        parts.append(who)
    if kind in ("book", "monograph", "edited-book") or not container:
        if title:
            parts.append(r"\emph{%s}" % title)
        if publisher and year:
            parts.append("%s, %s" % (publisher, year))
        elif year:
            parts.append(year)
    elif kind == "book-chapter":
        if title:
            parts.append(r"\emph{%s}" % title)
        parts.append(r"in \emph{%s}" % container)
        if publisher and year:
            parts.append("%s, %s" % (publisher, year))
        elif year:
            parts.append(year)
        if pages:
            parts.append("pp.~%s" % pages)
    else:
        if title:
            parts.append(r"\emph{%s}" % title)
        journal = container + (r" \textbf{%s}" % volume if volume else "")
        if year:
            journal += " (%s)" % year
        if issue:
            journal += ", no.~%s" % issue
        if pages:
            journal += ", %s" % pages
        parts.append(journal)
    text = ", ".join(parts)
    text += r". \href{https://doi.org/%s}{\texttt{doi:%s}}" % (doi, tex_escape(doi))
    return text


def collect_segments(conn):
    """Every segment a packing decision could need, for the measurement pass."""
    segs = set()
    for b in conn.execute("SELECT id FROM block ORDER BY ord").fetchall():
        for f in conn.execute("SELECT name FROM field WHERE block_id = ? ORDER BY pos",
                              (b["id"],)).fetchall():
            text = field_text(conn, b["id"], f["name"])
            if f["name"] == "DOI":
                continue
            for math, cite in display_source(text, f["name"]):
                scan = Scan(math)
                for c in scan.cuts():
                    segs.add(scan.text(0, c))
                segs.add(scan.text(0, scan.n))
                if cite:
                    segs.add(cite)
    return segs


def field_text(conn, bid, name):
    toks = conn.execute(
        "SELECT t.text AS text, ft.sp AS sp, ft.nl AS nl FROM field_token ft"
        " JOIN token t ON t.id = ft.token_id"
        " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos", (bid, name)).fetchall()
    joined = "".join(("\n" if r["nl"] and k else " " if r["sp"] and k else "") + r["text"]
                     for k, r in enumerate(toks))
    return link_citations(joined)


CITE_IDS = re.compile(r"\\text\{[^}]*\}")
CITE_STACK = 8            # ids a single line of citation may carry before wrapping


def _cite_lines(cite, widths, budget):
    """A citation list as continuation lines, each charged to the measure.

    The list is a list of ids, so it may be broken anywhere between them: a display
    whose citation names fifteen blocks is wrapped rather than run off the page."""
    rows, cur, w = [], [], widths.get(_md5(r"\qquad "), 40.0)
    cells = CITE_IDS.findall(cite)
    for cell in cells:
        tw = widths.get(_md5(cell), _estimate(cell))
        if cur and w + tw + 3.0 > budget:
            rows.append(cur)
            cur, w = [], widths.get(_md5(r"\qquad "), 40.0)
        cur.append(cell)
        w += tw + 3.0
    if cur:
        rows.append(cur)
    out = []
    for k, row in enumerate(rows):
        out.append(r"\qquad [%s%s]" % (", ".join(row), "," if k < len(rows) - 1 else ""))
    return out


def display_lines(math, cite, widths):
    """The lines one display is set as, packed to the measured width."""
    if len(CITE_IDS.findall(cite)) > CITE_STACK:
        lines = display_lines(math, "", widths)
        return lines + _cite_lines(cite, widths, MEASURE_PT)
    scan = Scan(math)
    cut_width = [widths.get(_md5(scan.text(0, c)), _estimate(scan.text(0, c)))
                 for c in scan.cuts()]
    full = scan.text(0, scan.n)
    full_width = widths.get(_md5(full), _estimate(full))
    cite_width = (widths.get(_md5(cite), _estimate(cite)) + 18) if cite else 0.0
    return plan_lines(scan, cut_width, full_width, cite, cite_width, MEASURE_PT)


def render_display(math, cite, widths):
    lines = display_lines(math, cite, widths)
    if len(lines) == 1:
        return "\\[\n  " + lines[0] + "\n\\]\n"
    return "\\begin{gather*}\n  " + " \\\\\n  ".join(lines) + "\n\\end{gather*}\n"


def render_proof(displays, widths):
    """A proof as one derivation: its rows share a display, spaced apart."""
    rows = [display_lines(math, cite, widths) for math, cite in displays]
    if all(len(r) == 1 for r in rows) and len(rows) == 1:
        return "\\[\n  " + rows[0][0] + "\n\\]\n"
    chunks = []
    for i, row in enumerate(rows):
        sep = " \\\\\n  " if i == 0 else " \\\\[2.2mm]\n  "
        chunks.append((sep if i else "") + " \\\\\n  ".join(row))
    return ("\\begin{gather*}\n  " + "".join(chunks) +
            "\n\\end{gather*}\n")


def build_tex(conn, widths):
    blocks = conn.execute(
        "SELECT id, kind, strata, tier, seq, symbol, ord, name, field_kind, annotation"
        " FROM block ORDER BY ord").fetchall()
    counts = {k: 0 for k in KIND}
    for b in blocks:
        counts[b["kind"]] = counts.get(b["kind"], 0) + 1
    ncite = conn.execute("SELECT count(*) FROM citation WHERE kind='block'").fetchone()[0]
    ndoi = conn.execute("SELECT count(*) FROM field WHERE name='DOI'").fetchone()[0]

    # one number per source, in the order the corpus first borrows it
    refs = load_references()
    ref_number = {}
    for b in blocks:
        if conn.execute("SELECT 1 FROM field WHERE block_id = ? AND name = 'DOI'",
                        (b["id"],)).fetchone():
            doi = field_text(conn, b["id"], "DOI").strip()
            if doi in refs and doi not in ref_number:
                ref_number[doi] = len(ref_number) + 1

    out = [PREAMBLE, r"\begin{document}", r"\frontmatter", r"\thispagestyle{empty}",
           r"\begin{center}", r"\vspace*{28mm}",
           r"{\sffamily\Huge\bfseries $\langle$qu(b(i(t|t)ick))$\rangle$}\par",
           r"\vspace{4mm}{\sffamily\large The formal corpus}\par",
           r"\vspace{2mm}{\small\itshape Every block, its statement, and its proof,"
           r" set from the database}\par", r"\vspace{18mm}", r"{\small",
           r"%d blocks \textperiodcentered{} %d axioms, %d methods, %d definitions, %d theorems\par"
           % (len(blocks), counts["A"], counts["M"], counts["D"], counts["T"]),
           r"\vspace{1mm}",
           r"%d internal citations \textperiodcentered{} %d statements with a DOI\par"
           % (ncite, ndoi), r"}", r"\end{center}", r"\vfill",
           r"\begin{center}{\footnotesize\color{black!60}",
           r"Each entry is numbered by its id. \texttt{Stmt} is what the block asserts,"
           r" \texttt{Type} fixes its symbols, \texttt{Sema} writes its meaning,"
           r" \texttt{Proof} derives it, and a \texttt{Method} entry carries the reference"
           r" it borrows, resolved from its DOI and listed at the back.",
           r"}\end{center}", r"\vspace*{12mm}", r"\tableofcontents", r"\mainmatter"]

    cur = object()
    for b in blocks:
        key = b["strata"] or "AX"
        if key != cur:
            cur = key
            era, name = (("Foundations", "Axioms") if key == "AX"
                         else ERA.get(b["strata"], ("", b["strata"] or "")))
            out.append("\n\\stratum{%s}{%s}\n" % (tex_escape(era), tex_escape(name)))
        kind_name, colour = KIND[b["kind"]]
        body = []
        if b["annotation"]:
            body.append("\\annot{%s}" % tex_prose(b["annotation"]))
        for f in conn.execute("SELECT name FROM field WHERE block_id = ? ORDER BY pos",
                              (b["id"],)).fetchall():
            text = field_text(conn, b["id"], f["name"])
            if f["name"] == "DOI":
                doi = text.strip()
                n = ref_number.get(doi)
                body.append("\\refentry{%d}{%s}" % (n, format_reference(refs[doi]))
                            if n else "\\doi{%s}" % tex_ref(doi))
                continue
            body.append("\\fldlabel{%s}" % FIELD_LABEL.get(f["name"], f["name"]))
            displays = display_source(text, f["name"])
            if f["name"] == "Proof":
                body.append(render_proof(displays, widths))
            else:
                for math, cite in displays:
                    body.append(render_display(math, cite, widths))
        head_extra = kind_name + ((" · " + b["field_kind"]) if b["field_kind"] else "")
        out.append("\\entry{%s}{%s}{%s}{%s}\n%%\n%s\n"
                   % (colour, b["id"], tex_escape(b["name"] or ""),
                      tex_escape(head_extra), "\n".join(body)))
    if ref_number:
        out.append("\n\\clearpage\\chapter*{References}\n")
        out.append(r"\addcontentsline{toc}{chapter}{References}")
        out.append(r"\markboth{References}{References}")
        out.append(r"\vspace{-2mm}{\sffamily\scriptsize\color{black!55}"
                   r"the standard mathematics each Method entry borrows, resolved from its DOI}"
                   r"\par\vspace{3.5mm}")
        for doi, n in sorted(ref_number.items(), key=lambda kv: kv[1]):
            out.append("\\bibentry{%d}{%s}" % (n, format_reference(refs[doi])))

    out.append("\n\\end{document}\n")
    return "\n".join(out)


def compile_pdf(tex_path, out_dir):
    log = os.path.join(out_dir, "corpus.log")
    r = subprocess.run(["sh", TECTONIC, "-X", "compile", tex_path,
                        "--outdir", out_dir, "--keep-logs"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("tectonic failed:")
        for line in (r.stdout + r.stderr).strip().split("\n")[-30:]:
            print("   ", line)
        if os.path.exists(log):
            for line in [l for l in open(log, encoding="utf-8", errors="replace")
                         if l.startswith("!")][:20]:
                print("   log:", line.rstrip())
        return None
    pdf = os.path.join(out_dir, "corpus.pdf")
    return pdf if os.path.exists(pdf) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "build"))
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--remeasure", action="store_true")
    ap.add_argument("--tex-only", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    conn = db.create()
    store.ingest(conn, os.path.join(HERE, "data/corpus/qubitick_source.md"),
                 os.path.join(HERE, "data/corpus/qubitick_annotations.md"))

    cache_path = os.path.join(args.out, "widths.json")
    widths = {}
    if os.path.exists(cache_path) and not args.remeasure:
        widths = json.load(open(cache_path, encoding="utf-8"))

    segments = collect_segments(conn)
    missing = [s for s in segments if _md5(s) not in widths]
    if missing:
        print(f"measuring {len(missing)} of {len(segments)} segments")
        got, n = measure_segments(missing, args.out)
        widths.update(got)
        json.dump(widths, open(cache_path, "w"), indent=0)
        print(f"  measured {len(got)} of {n}")
    else:
        print(f"widths: {len(widths)} segments from cache")

    tex = build_tex(conn, widths)
    tex_path = os.path.join(args.out, "corpus.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex)
    print(f"wrote {tex_path}  ({len(tex)/1024:.0f} KB)")
    if args.no_pdf or args.tex_only:
        return
    pdf = compile_pdf(tex_path, args.out)
    if not pdf:
        raise SystemExit(1)
    print(f"wrote {pdf}  ({os.path.getsize(pdf)/1024:.0f} KB)")


if __name__ == "__main__":
    main()