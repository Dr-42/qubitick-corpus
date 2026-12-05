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
AUTHOR = "Dr. Spandan Roy"
BOOK_TITLE = "The formal corpus"

# A proof is set in two columns: its derivation on the left, and its citations in a
# block on the right that every row is aligned to and whose right edge is the margin.
# The block is 140pt of the 476pt measure -- 29% of the printed width -- which is why
# a proof row packs to 326pt rather than to the full measure.
PROOF_MATH_PT = 326.0
PROOF_CITE_PT = 140.0
PROOF_GUTTER_PT = 10.0
# a continuation line of a packed display is indented 1.2em, and a break inside a
# delimiter re-sets it as \left..\right, which is wider than \bigl..\bigr was; both
# belong to the column, so the packing budget is the column less 20pt
PROOF_PACK_PT = PROOF_MATH_PT - 20.0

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
               "Proof": "Proof", "DOI": "DOI", "Basis": "Basis"}

PREAMBLE = r"""\documentclass[10pt,twoside,fleqn,openany]{book}
\usepackage[a4paper,top=20mm,bottom=22mm,left=21mm,right=21mm,headheight=14pt]{geometry}
\usepackage{amsmath,amssymb,mathtools}
\usepackage{array}
\usepackage[table]{xcolor}
\usepackage{fancyhdr}
\usepackage{needspace}
\usepackage{longtable}
\usepackage[hidelinks,bookmarks=true,bookmarksnumbered=false]{hyperref}
\usepackage{graphicx}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, decorations.pathmorphing, positioning, calc, matrix}
\usepackage{dsfont}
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

# A chain of sums, products or pairs has no operator `_BREAK` knows, so a row whose
# left and right sides are long chains offers no place to break. These are the
# fallback: they are used only where a primary segment does not fit the column, so a
# display still breaks at its own operators wherever one is available.
_SOFT = {"+", "-", r"\pm", r"\mp", r"\cup", r"\sqcup", r"\setminus", r"\cdot",
         r"\times", ",", r"\oplus"}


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

    def cuts(self, extended=False):
        """Token indices a line may break before: a top-level operator.

        `extended` adds the arithmetic separators `_SOFT` names, which is what a row
        made of one long chain has instead of operators."""
        ops = _BREAK | _SOFT if extended else _BREAK
        return [i for i, t in enumerate(self.toks)
                if i and t in ops and not self.blocked[i]]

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


def plan_lines(scan, prim, ext, cut_width, full_width, cite, cite_width, budget):
    """Pack a display into lines that fit `budget` points.

    `cut_width` holds the measured width from the display's start to each extended
    cut, so a segment costs the difference. A line takes the furthest primary cut
    that fits; where none does -- the segment is one long chain -- it takes a chain
    separator instead, and only failing that does it overrun. The citation rides the
    last line and is charged to it, which is what decides whether one more break is
    needed."""
    n = scan.n
    width = dict(zip(ext, cut_width))
    pos, cum = [0] + list(ext), [0.0] + list(cut_width)

    def furthest(cuts, s, room):
        """The last cut of `cuts` at or before n whose width from s fits `room`."""
        best = 0
        for c in cuts:
            if c <= s:
                continue
            if c > n or width[c] - (width.get(s, 0.0) if s else 0.0) > room:
                break
            best = c
        return best

    def rest(s):
        """The width from token `s` to the end of the display."""
        return full_width - (width.get(s, 0.0) if s else 0.0)

    lines, s = [], 0
    while True:
        if rest(s) + cite_width <= budget or s == n:
            e = n
        else:
            e = furthest(prim, s, budget) or furthest(ext, s, budget)
            if not e:
                nxt = [c for c in ext if c > s]
                e = nxt[0] if nxt else n
        line = scan.text(s, e)
        if s:
            line = r"\hspace*{1.2em}" + line    # a continuation, not a new row
        lines.append(line)
        s = e
        if s >= n:
            break
    if cite:
        lines[-1] += r"\qquad " + cite
    return lines


def measure_segments(segments, out_dir):
    """Typeset each segment once and read its width out of the log."""
    if not segments:
        return {}, 0
    doc = [r"\documentclass{article}", r"\nonstopmode",
           r"\usepackage{amsmath,amssymb,mathtools}",
           r"\usepackage{xcolor}",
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


QED = re.compile(r"(?:\\quad\s*)?\\blacksquare\s*$")


def proof_displays(text):
    """A proof as a list of (math, citation) displays: its aligned rows.

    A proof ends with `\\quad \\blacksquare` after the last row's citation. The graph
    square closes the derivation, not the list of blocks the row rests on, so it moves
    to the end of that row's mathematics and is set in the column the derivation is
    set in."""
    m = re.search(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", text, re.S)
    if not m:
        return [(" ".join(text.split()), "")]
    displays = []
    for row in split_rows(m.group(1)):
        math, cite = split_cite(row)
        q = QED.search(cite)
        if q:
            displays.append(((math + " " + q.group(0).strip()).strip(),
                             cite[:q.start()].strip()))
        else:
            displays.append((math, cite))
    return displays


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
                for c in scan.cuts(extended=True):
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


CITE_STACK = 8            # ids a single line of citation may carry before wrapping


def _cite_cells(cite):
    """The rendered citation split into its cells.

    A cell is one `\\text{\\hyperlink{blk:X}{X}}`, so the split runs at the commas that
    sit outside every brace: a regex would stop at the first `}`, which is the
    hyperlink's, not the citation's."""
    body = re.sub(r"^\\qquad\s*", "", cite.strip())
    if body.startswith("[") and body.endswith("]"):
        body = body[1:-1]
    cells, depth, cur = [], 0, []
    for ch in body:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if ch == "," and depth == 0:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    cells.append("".join(cur).strip())
    return [c for c in cells if c]


def _cite_lines(cells, widths, budget):
    """The citation cells packed into lines that fit the block.

    The citations are a list, so they may be broken anywhere between them: a row that
    rests on fifteen blocks gets a taller block, not a wider one. A bracket opens on
    the first line and closes on the last, and the lines between hang under the first
    cell."""
    rows, cur, w = [], [], 0.0
    for cell in cells:
        tw = widths.get(_md5(cell), _estimate(cell))
        if cur and w + tw + 4.0 > budget:
            rows.append(cur)
            cur, w = [], 0.0
        cur.append(cell)
        w += tw + 4.0
    if cur:
        rows.append(cur)
    if len(rows) == 1:
        return ["[%s]" % ", ".join(rows[0])]
    lines = []
    for k, row in enumerate(rows):
        hang = "" if k == 0 else r"\hphantom{[}"
        close = "]" if k == len(rows) - 1 else ","
        lines.append(hang + ", ".join(row) + close)
    return lines


def display_lines(math, cite, widths, budget=MEASURE_PT):
    """The lines one display is set as, packed to the measured width."""
    if len(_cite_cells(cite)) > CITE_STACK:
        lines = display_lines(math, "", widths, budget)
        return lines + [r"\qquad " + c for c in _cite_lines(_cite_cells(cite), widths, budget)]
    scan = Scan(math)
    ext = scan.cuts(extended=True)
    prim = [c for c in ext if scan.toks[c] in _BREAK]
    cut_width = [widths.get(_md5(scan.text(0, c)), _estimate(scan.text(0, c)))
                 for c in ext]
    full = scan.text(0, scan.n)
    full_width = widths.get(_md5(full), _estimate(full))
    cite_width = (widths.get(_md5(cite), _estimate(cite)) + 18) if cite else 0.0
    return plan_lines(scan, prim, ext, cut_width, full_width, cite, cite_width, budget)


def render_display(math, cite, widths):
    lines = display_lines(math, cite, widths)
    if len(lines) == 1:
        return "\\[\n  " + lines[0] + "\n\\]\n"
    return "\\begin{gather*}\n  " + " \\\\\n  ".join(lines) + "\n\\end{gather*}\n"


def render_proof(displays, widths):
    """A proof as one derivation, each row aligned with its own citations.

    The row is a line of two boxes: the derivation, packed to the narrower measure,
    and the block of citations it rests on. Both are top-aligned, so a citation sits
    level with the row that makes it, and a row is as tall as the taller of the two
    -- which is what keeps a wrapped citation from running into the row below."""
    chunks = [r"\begingroup\setlength{\parindent}{0pt}\setlength{\abovedisplayskip}{0pt}"]
    for math, cite in displays:
        lines = display_lines(math, "", widths, budget=PROOF_PACK_PT) or [math]
        left = r"\parbox[t]{%gpt}{\raggedright %s}" % (
            PROOF_MATH_PT, r"\\[1.0mm]".join("$\displaystyle %s$" % line for line in lines))
        cells = _cite_lines(_cite_cells(cite), widths, PROOF_CITE_PT) if cite else []
        right = (r"\parbox[t]{%gpt}{\raggedright\scriptsize\setlength{\baselineskip}{7.6pt}%s}"
                 % (PROOF_CITE_PT, r"\\".join("$%s$" % c for c in cells))) if cells else ""
        chunks.append(r"\noindent %s\hspace{%gpt}%s\par\vspace{1.8mm}" % (
            left, PROOF_GUTTER_PT, right))
    chunks.append(r"\endgroup")
    return "\n".join(chunks)


# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# interlude pages: era-boundary reading frames in corpus-native style — a top
# <id> block header ("I.0 Interlude 0 — Genesis"), then a "Fig" field holding
# the numbered figures (I.0.1, I.0.2, ...), then a "Math/Phys" field with the
# prose. Each entry is (era title to precede, filename); the ingest loop stays
# exactly the (era_title -> render_interlude(path) -> pop) mechanism below.
# Dialects: a .tex file carries "% ID:", "% TITLE:", "% FIG: <id> <mode> | <subtitle>"
# markers and a final "% MATH/PHYS" section; a .md file carries the '# I.1 — …'
# title, '```tikz <caption>' figure fences (rendered as numbered figures in a
# FIG field) and the interlude markdown prose as its MATH/PHYS field.

INTERLUDES = [
    ("Era 1 — Subatomic", "data/corpus/qubitick_era01_panel.tex"),
    ("Era 2 — Chemical", "data/corpus/qubitick_interlude.md"),
]

_ID_HYPERLINK = re.compile(r"(\[([ADTM])\.[A-Z0-9]+\.[0-9]+(?:\.[0-9]+)?\])")
_VERB_CHARS = r"\\{}_$&#%^~"
_INLINE_TOK = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\$[^$]*\$|\[[ADTM]\.[A-Z0-9]+\.[0-9]+(?:\.[0-9]+)?\])")


def _verb_escape(s):
    return (s.replace("\\", r"\textbackslash{}").replace("{", r"\{").replace("}", r"\}")
             .replace("$", r"\$").replace("&", r"\&").replace("#", r"\#")
             .replace("%", r"\%").replace("_", r"\_").replace("^", r"\^{}")
             .replace("~", r"\textasciitilde{}"))


def _interlude_inline(text):
    """One prose line: **b** -> textbf, *i* -> emph, `x` -> texttt, $..$ kept
    as LaTeX, [ID] -> hyperlink to the block target, else escaped."""
    out, pos = [], 0
    for m in _INLINE_TOK.finditer(text):
        out.append(tex_escape(text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("**"):
            out.append(r"\textbf{%s}" % tex_escape(tok[2:-2]))
        elif tok.startswith("*"):
            out.append(r"\emph{%s}" % tex_escape(tok[1:-1]))
        elif tok.startswith("`"):
            out.append(r"{\ttfamily\scriptsize %s}" % tex_escape(tok[1:-1]))
        elif tok.startswith("$"):
            out.append(tok)
        else:
            out.append(r"\hyperlink{blk:%s}{%s}" % (tok[1:-1], tok[1:-1]))
        pos = m.end()
    out.append(tex_escape(text[pos:]))
    return "".join(out)


def _interlude_table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    ncol = max(len(c) for c in cells)
    head, body = None, []
    for c in cells:
        if all(re.fullmatch(r":?-{2,}:?", x) for x in c):
            continue
        if head is None:
            head = (c + [""] * ncol)[:ncol]
        else:
            body.append((c + [""] * ncol)[:ncol])
    tex = [r"\par\vspace{1.2mm}{\scriptsize\renewcommand\arraystretch{1.25}",
           r"\begin{tabular}{%s}" % ("l" * max(0, ncol - 1)
             + r"p{\dimexpr\linewidth-52mm\relax}"), r"\hline"]
    tex.append(" & ".join(_interlude_inline(h) for h in head) + r" \\ \hline")
    for r in body:
        tex.append(" & ".join(_interlude_inline(x) for x in r) + r" \\")
    tex.append(r"\hline\end{tabular}}\par\vspace{1.6mm}")
    return "\n".join(tex)


_FIG_RX = re.compile(r"^%\s*FIG:\s*([A-Z0-9.]+)\s+(\w+)(?:\s*\|\s*(.*))?$")
_PROSE_RX = re.compile(r"^%\s*(MATH|PHYS|MATH/PHYS)\s*$")


def _parse_tex_entry(path):
    """Split a raw-TikZ interlude entry (a .tex file) into its parts.

    Markers, each on its own line as a comment:
      % ID: I.0
      % TITLE: Interlude 0 — Genesis
      % FIG: I.0.1 width | Graph $\\Gamma$ at A1      (one per picture;
      % MATH / % PHYS / % MATH/PHYS                   raw TeX prose; sections
                                                      may interleave with the
                                                      % FIG blocks, one field
                                                      label per block)
    Everything before the first % FIG marker (colour palette, custom macros)
    is kept verbatim. mode: width -> scale to the line width, height -> scale
    to the text height (the book's text block is 168mm wide and ~25cm tall).
    """
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines(keepends=True)
    ent = {"id": None, "title": None, "prefix": [], "secs": []}
    state, cur = "head", None
    for ln in lines:
        s = ln.strip()
        m = re.match(r"^%\s*ID:\s*(.+)$", s)
        if m and state == "head":
            ent["id"] = m.group(1).strip()
            continue
        m = re.match(r"^%\s*TITLE:\s*(.+)$", s)
        if m and state == "head":
            ent["title"] = m.group(1).strip()
            continue
        m = _FIG_RX.match(s)
        if m:
            if cur:
                ent["secs"].append(cur)
            cur = ("fig", {"id": m.group(1), "mode": m.group(2),
                           "sub": (m.group(3) or "").strip(), "body": []})
            state = "secs"
            continue
        m = _PROSE_RX.match(s)
        if m:
            if cur:
                ent["secs"].append(cur)
            cur = ("prose", m.group(1), [])
            state = "secs"
            continue
        if state == "head":
            ent["prefix"].append(ln)
        elif cur and cur[0] == "fig":
            cur[1]["body"].append(ln)
        elif cur and cur[0] == "prose":
            cur[2].append(ln)
    if cur:
        ent["secs"].append(cur)
    return ent


def _interlude_head(ent_id, title):
    """The corpus-style block head: big <id>, title, rule, reading-frame note."""
    label = (ent_id + " " + title) if title else (ent_id or "Interlude")
    return ("\n\\clearpage\n\\enlargethispage{2\\baselineskip}\n\\chapter*{%s}\n"
            % tex_escape(label)
            + "\n\\addcontentsline{toc}{chapter}{%s}\n"
            % tex_escape((ent_id + " — " + title) if (ent_id and title) else label)
            + "\n\\markboth{%s}{%s}\n" % (tex_escape(label), tex_escape(label))
            + r"\par{\sffamily\small\itshape\color{black!55}"
              r"a reading frame between the eras — not a block}\par\vspace{2.2mm}"
            + r"{\sffamily\bfseries\Large\color{mthc}%s}" % tex_escape(ent_id or "")
            + r"\hspace{2.6mm}{\sffamily\bfseries\Large %s}\par" % tex_escape(title or "")
            + r"{\color{mthc!45!white}\rule{\linewidth}{0.5pt}}\par\vspace{0.8mm}"
            + "\n")


def _fig_field_label():
    return _field_label("FIG")


def _field_label(txt):
    return (r"\par\vspace{2.4mm}{\sffamily\scriptsize\color{black!55}%s}"
            r"\par\vspace{-0.4mm}{\color{mthc!40!white}\rule{\linewidth}{0.4pt}}"
            r"\par\vspace{0.8mm}" % txt)


def _mathphys_field_label():
    return _field_label("MATH/PHYS")


def _fig_pic(subid, subtitle, mode, body):
    """One corpus-style numbered figure: sub-id header, the picture, caption.
    mode: width -> scale to the line width, height -> scale to the text
    height, native -> no scaling (matrix-of-nodes pictures cannot live inside
    \\resizebox — the |[cell options]| catcode trick breaks when graphicx
    reads its argument). The header and the picture live in one minipage so
    the figure never splits across pages with its title stranded."""
    if mode == "height":
        scale = r"\resizebox{!}{\dimexpr\textheight-32mm\relax}{"
        close = "}"
    elif mode == "width":
        scale = r"\resizebox{\linewidth}{!}{"
        close = "}"
    else:
        scale, close = "", ""
    head = (r"{\sffamily\bfseries\color{mthc}%s}" % tex_escape(subid) +
            (r"\hspace{2.4mm}{\sffamily\bfseries\small %s}" % subtitle
             if subtitle else "") +
            r"\par" +
            r"{\color{mthc!40!white}\rule{\linewidth}{0.4pt}}\par\vspace{1.0mm}")
    k = body.find(r"\begin{tikzpicture}")
    if k >= 0:
        pre, pic = body[:k], body[k:]
    else:
        pre, pic = "", body
    return ("\n\\par\\vspace{2.2mm}\n" + pre
            + "\n\\noindent\\begin{minipage}{\\linewidth}\n"
            + head
            + "\n\\begin{center}\n"
            + pic.replace(r"\begin{tikzpicture}", scale + r"\begin{tikzpicture}")
                 .replace(r"\end{tikzpicture}", r"\end{tikzpicture}" + close)
            + "\n\\end{center}\n\\end{minipage}\\par\n")

def render_interlude(path):
    """Render one interlude file to a reading frame before the next era.
    A .tex file is a raw-TikZ entry with % ID/% TITLE/% FIG/% MATH/PHYS
    markers; a .md file is the markdown dialect below, whose '```tikz
    <caption>' fences become the numbered figures of the FIG field.
    One numbered item per page: each figure (and its own MATH/PHYS field)
    starts on a fresh page; a trailing \\clearpage closes the entry."""
    if path.endswith(".tex"):
        ent = _parse_tex_entry(path)
        out = [_interlude_head(ent["id"], ent["title"]),
               "".join(ent["prefix"])]
        fig_n = 0
        for sec in ent["secs"]:
            if sec[0] == "fig":
                fig_n += 1
                fg = sec[1]
                if fig_n > 1:
                    out.append("\n\\clearpage\n")
                out.append(_fig_pic(fg["id"], fg["sub"], fg["mode"],
                                    "".join(fg["body"])))
            else:
                out.append(_field_label(sec[1]))
                paras = [p for p in "".join(sec[2]).split("\n\n") if p.strip()]
                out.append(_prose_group_open())
                for p in paras:
                    out.append(p.strip() + r"\par")
                out.append(r"\endgroup")
        return "\n".join(out) + "\n\n\\clearpage\n"
    return render_md_entry(path)


def _prose_group_open():
    return (r"\begingroup\scriptsize\linespread{0.98}\selectfont"
            r"\setlength{\parskip}{0.5mm}\setlength{\parindent}{0pt}"
            r"\setlength{\abovedisplayskip}{0.7mm}\setlength{\belowdisplayskip}{0.9mm}"
            r"\setlength{\abovedisplayshortskip}{0.2mm}\setlength{\belowdisplayshortskip}{0.4mm}")


_FIELD_MARK_RX = re.compile(r"^(MATH|PHYS|MATH/PHYS):\s*$")


def render_md_entry(path):
    """Render a markdown interlude file in the interlude dialect.

    The '# I.1 — Interlude 1 — ...' heading is the block id and title; the
    '```tikz <caption>' / '```latex <caption>' fences become the numbered
    figures of the FIG field (ids I.1.1, I.1.2, ...), one FIG label before
    each; a standalone 'MATH:' / 'PHYS:' line opens that field for the prose
    that follows, so figures and fields interleave block by block."""
    with open(path, encoding="utf-8") as f:
        raw = f.read().splitlines()
    head, out = None, []
    in_verb, verb = False, []
    in_disp, disp = False, []
    table, i = [], 0
    sub_n = 0
    phase = "intro"                 # intro | figs | prose
    open_prose = None               # label of the open prose group (None = closed)
    seen_marker = False
    while i < len(raw):
        line = raw[i]
        if line.startswith("<!--"):                       # file header comment
            while i < len(raw) and "-->" not in raw[i]:
                i += 1
            i += 1
            continue
        if in_verb:
            if line.startswith("```"):
                body = "\n".join(verb)
                if open_prose:
                    out.append(r"\endgroup")
                    open_prose = None
                phase = "figs"
                if fk == "tikz":
                    sub_n += 1
                    if sub_n > 1:                # one numbered item per page
                        out.append(r"\clearpage")
                    ent_id = (head or "I").split()[0]
                    out.append(_fig_pic("%s.%d" % (ent_id, sub_n), cap or "",
                                        "native", body))
                elif fk == "latex":
                    # raw LaTeX: defines/macros before the first environment
                    # stay at top level (begin{center} is a group), the matrix
                    # body is centred unframed. Used for the clean force/
                    # particle matrices: a math array
                    #   $\left[\begin{array}...\end{array}\right]$
                    # (bracketed matrix, perfect column alignment).
                    sub_n += 1
                    if sub_n > 1:                # one numbered item per page
                        out.append(r"\clearpage")
                    ent_id = (head or "I").split()[0]
                    k = body.find(r"$\left[")
                    if k < 0:
                        k = body.find(r"\begin{tabular}")
                        if k >= 0 and body[max(0, k - 6):k] == r"\left[":
                            k -= 6      # keep the bracket with the table
                    pre = body[:k] if k >= 0 else ""
                    tab = body[k:] if k >= 0 else body
                    out.append("\n\\par\\vspace{2.2mm}\n" + pre
                               + "\n\\noindent\\begin{minipage}{\\linewidth}\n"
                               + r"{\sffamily\bfseries\color{mthc}%s}"
                                 % tex_escape("%s.%d" % (ent_id, sub_n))
                               + (r"\hspace{2.4mm}{\sffamily\bfseries\small %s}"
                                  % cap if cap else "")
                               + r"\par{\color{mthc!40!white}\rule{\linewidth}{0.4pt}}\par\vspace{1.0mm}"
                               + "\n\\begin{center}\\footnotesize\n" + tab
                               + "\n\\end{center}\n\\end{minipage}\\par\n")
                else:
                    out.append(r"\par\vspace{1.2mm}\begin{center}\small\fbox{"
                               r"\begin{minipage}{\dimexpr\linewidth-8mm\relax}"
                               r"\ttfamily\scriptsize\setlength\baselineskip{8.4pt}\raggedright "
                               + _verb_escape(body)
                               + r"\end{minipage}}\end{center}\par\vspace{1.6mm}")
                in_verb, verb = False, []
            else:
                verb.append(line)
            i += 1
            continue
        m = re.match(r"^```(\w*)\s*(.*)$", line)
        if m:
            fk, cap = m.group(1), m.group(2).strip()
            in_verb = True
            i += 1
            continue
        m = _FIELD_MARK_RX.match(line.strip())
        if m:
            if open_prose:
                out.append(r"\endgroup")
                open_prose = None
            seen_marker = True
            out.append(_field_label(m.group(1)))
            out.append(_prose_group_open())
            open_prose = m.group(1)
            phase = "prose"
            i += 1
            continue
        if in_disp:
            k = line.find("$$")
            if k >= 0:
                disp.append(line[:k].strip())
                out.append("\\[\n" + "\n".join(disp) + "\n\\]\n")
                in_disp, disp = False, []
                if line[k + 2:].strip():
                    tail = line[k + 2:].strip()
                    if tail.startswith("$$"):
                        in_disp, disp = True, [tail[2:].strip()]
                    else:
                        out.append(_interlude_inline(tail) + r"\par")
            else:
                disp.append(line)
            i += 1
            continue
        if line.strip().startswith("\\"):
            # raw TeX passthrough line (markdown dialect escape hatch,
            # e.g. \\enlargethispage) — taken verbatim, never escaped
            out.append(line.strip() + r"\par")
            i += 1
            continue
        if line.startswith("$$"):
            rest = line[2:].strip()
            k = rest.find("$$")
            if k >= 0:                                  # display closes on this line
                out.append("\\[\n" + rest[:k].strip() + "\n\\]\n")
                tail = rest[k + 2:].strip()
                if tail.startswith("$$"):
                    in_disp, disp = True, [tail[2:].strip()]
                elif tail:
                    out.append(_interlude_inline(tail) + r"\par")
            else:
                in_disp, disp = True, [rest]
            i += 1
            continue
        if line.startswith("# "):
            head = line[2:].strip()
            i += 1
            continue
        if line.startswith("## "):
            out.append(r"\par\vspace{1.4mm}{\sffamily\bfseries\small %s}\par\vspace{0.6mm}"
                       % _interlude_inline(line[3:].strip()))
            i += 1
            continue
        if line.startswith("|"):
            table.append(line)
            i += 1
            continue
        if table:
            out.append(_interlude_table(table))
            table = []
            continue
        if line.startswith("> "):
            out.append(r"\par\begin{quote}%s\end{quote}\par\vspace{1.0mm}"
                       % _interlude_inline(line[2:].strip()))
            i += 1
            continue
        if not line.strip():
            if phase == "prose":
                out.append(r"\par\vspace{1.4mm}")
            i += 1
            continue
        # ordinary prose
        if phase == "figs" and not seen_marker and not open_prose:
            # backwards compatibility: unmarked prose after the figures
            # becomes the MATH/PHYS field
            seen_marker = True
            out.append(_field_label("MATH/PHYS"))
            out.append(_prose_group_open())
            open_prose = "MATH/PHYS"
            phase = "prose"
        out.append(_interlude_inline(line.strip()) + r"\par")
        i += 1
    if table:
        out.append(_interlude_table(table))
    if open_prose:
        out.append(r"\endgroup")
    ent_id, title = (head or "Interlude").split(None, 1) if head else ("I", "")
    return _interlude_head(ent_id, title) + "\n" + "\n".join(out) + "\n\n\\clearpage\n"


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

    out = [PREAMBLE,
           r"\hypersetup{pdfauthor={%s}, pdftitle={qu(b(i(t|t)ick)) — %s}}"
           % (AUTHOR, BOOK_TITLE),
           r"\begin{document}", r"\frontmatter", r"\thispagestyle{empty}",
           r"\begin{center}", r"\vspace*{28mm}",
           r"{\sffamily\Huge\bfseries $\langle$qu(b(i(t|t)ick))$\rangle$}\par",
           r"\vspace{4mm}{\sffamily\large %s}\par" % BOOK_TITLE,
           r"\vspace{2mm}{\small\itshape Every block, its statement, and its proof,"
           r" set from the database}\par",
           r"\vspace{10mm}{\sffamily\large %s}\par" % tex_escape(AUTHOR),
           r"\vspace{14mm}", r"{\small",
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
    interludes = {}
    for era_title, fname in INTERLUDES:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), fname)
        if os.path.exists(path):
            interludes[era_title] = render_interlude(path)
    for b in blocks:
        key = b["strata"] or "AX"
        if key != cur:
            cur = key
            era, name = (("Foundations", "Axioms") if key == "AX"
                         else ERA.get(b["strata"], ("", b["strata"] or "")))
            frame = interludes.pop(era, "") if era in interludes else ""
            out.append(frame + "\n\\stratum{%s}{%s}\n" % (tex_escape(era), tex_escape(name)))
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

    out.append(symbol_master_tex(conn))

    out.append("\n\\end{document}\n")
    return "\n".join(out)


def symbol_master_tex(conn):
    """The Symbol Master Table: every declared symbol, what it means, and who
    declares it, set as a long table grouped by stratum, after the references."""
    rows = conn.execute(
        "SELECT symbol, declarer, meaning, strata FROM symbol_master"
        " ORDER BY ord").fetchall()
    if not rows:
        return ""

    lines = [
        "\n\\clearpage\\chapter*{Symbol Master Table}\n",
        r"\addcontentsline{toc}{chapter}{Symbol Master Table}",
        r"\markboth{Symbol Master Table}{Symbol Master Table}",
        r"\vspace{-2mm}{\sffamily\scriptsize\color{black!55}"
        r"every symbol an axiom or a definition declares, with its meaning —"
        r" the declarer's annotation name}"
        r"\par\vspace{3.5mm}",
        r"\begingroup\scriptsize\setlength{\tabcolsep}{6pt}",
        r"\begin{longtable}{@{}>{\raggedright}p{0.28\linewidth}>{\raggedright}p{0.15\linewidth}p{0.50\linewidth}@{}}",
        r"\hline",
        r"\textbf{Symbol} & \textbf{Declarer} & \textbf{Meaning}\\",
        r"\hline",
        r"\endhead",
        r"\endlastfoot",
    ]
    cur = None
    for sym, dec, meaning, strata in rows:
        if strata != cur:
            cur = strata
            label = {"AX": "Axioms"}.get(strata, strata)
            lines.append(r"\multicolumn{3}{l}{\sffamily\bfseries %s}\\[1.2mm]\hline"
                         % tex_escape(label))
        lines.append("$%s$ & \\texttt{%s} & %s\\\\" % (sym, dec, tex_escape(meaning or "")))
        lines.append(r"\hline")
    lines.append(r"\end{longtable}\endgroup")
    return "\n".join(lines)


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
    report(args.out)


def report(out_dir):
    """The compiled page count and the boxes that ran past a margin.

    Both come out of the log tectonic keeps beside the PDF: the page count is its
    last line, and an overfull box is the one layout fault the widths cannot see."""
    log = os.path.join(out_dir, "corpus.log")
    if not os.path.exists(log):
        return
    text = open(log, encoding="utf-8", errors="replace").read()
    m = re.findall(r"Output written on \S+ \((\d+) pages", text)
    over = [l for l in text.split("\n") if l.startswith("Overfull")]
    print(f"  {m[-1] if m else '?'} pages, {len(over)} overfull boxes")
    for line in over[:10]:
        print("   ", line)


if __name__ == "__main__":
    main()