#!/usr/bin/env python3
"""Emit the corpus as a PDF, straight from the database.

There is no TeX engine on this machine, so the route is
    database -> HTML (KaTeX rendered server-side) -> chromium --print-to-pdf

Rendering happens in one node process for the whole corpus, so the output does
not depend on the page finishing its own JavaScript before the print starts.

    python3 tools/emit_pdf.py [--no-pdf] [--out DIR]
"""

import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from qcorpus import db, store

KATEX_JS = "/home/dsh/genspace/qubitick_formal/katex/node_modules/katex/dist/katex.min.css"
BATCH = os.path.join(HERE, "tools", "katex_batch.js")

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
KIND = {"A": ("Axiom", "axm"), "D": ("Definition", "def"), "T": ("Theorem", "thm")}

PAGE_CSS = """
@page { size: A4; margin: 16mm 14mm 18mm 14mm; }
@page :first { margin: 0; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Serif", Georgia, serif; font-size: 9.6pt; line-height: 1.42;
       color: #111; margin: 0 auto; width: 182mm; }
h1 { font-size: 26pt; margin: 0 0 6mm 0; font-weight: 600; }
.cover { page-break-after: always; padding: 0 0 8mm 0; min-height: 100vh; }
body { overflow-x: hidden; }
.sub { color: #555; font-size: 11pt; }
.stats { margin-top: 24mm; font-size: 10pt; color: #333; }
.stats b { font-size: 15pt; }
h2 { font-size: 13pt; margin: 10mm 0 3mm; border-bottom: 0.6pt solid #999; padding-bottom: 1.4mm; }
h2 .era { color: #666; font-size: 8.5pt; display: block; font-weight: 400; letter-spacing: .2px; }
.block { break-inside: avoid; margin: 0 0 4.2mm 0; padding: 2.2mm 0 2.2mm 3mm;
         border-left: 2.2pt solid #bbb; }
.block.axm { border-left-color: #b3455e; } .block.def { border-left-color: #3b6ea5; }
.block.thm { border-left-color: #2f7d4f; }
.hd { display: flex; align-items: baseline; gap: 2.2mm; flex-wrap: wrap; }
.bid { font-family: "DejaVu Sans Mono", monospace; font-weight: 700; font-size: 9pt; }
.axm .bid { color: #b3455e; } .def .bid { color: #3b6ea5; } .thm .bid { color: #2f7d4f; }
.nm { font-weight: 600; font-size: 9.6pt; }
.kd { font-size: 7pt; text-transform: uppercase; letter-spacing: .6px; color: #666; }
.fld { font-size: 7pt; text-transform: uppercase; letter-spacing: .6px; color: #888;
       margin: 1.6mm 0 0.4mm; }
.prose { font-size: 9pt; color: #333; margin: 1mm 0 1.6mm; }
.tex { overflow: hidden; }
.tex .katex-display { margin: 0.6mm 0; }
.katex { font-size: 1em; }
.katex-display { margin: 0.8mm 0; text-align: left; }
.katex-display > .katex { text-align: left; }
.katex-error { color: #b00; font-family: monospace; font-size: 8pt; }
.nav { break-after: page; }
.nav a { color: #111; text-decoration: none; }
.nav li { margin: 1mm 0; font-size: 10pt; }
.nav .c { color: #666; font-size: 8.5pt; }
"""


def render_math(exprs):
    """Render (tex, display) pairs through one node process."""
    payload = json.dumps({"exprs": exprs})
    out = subprocess.run(["node", BATCH], input=payload, capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(f"katex batch failed: {out.stderr[:500]}")
    return json.loads(out.stdout)


FIT = """
<script>
(function () {
  function fitOne(el) {
    var inner = el.querySelector('.katex-display') || el;
    var size = 1.0, guard = 0;
    while (inner.scrollWidth > el.clientWidth + 1 && size > 0.34 && guard < 40) {
      size -= 0.05;
      el.style.fontSize = size + 'em';
      guard++;
    }
    if (inner.scrollWidth > el.clientWidth + 1) { el.classList.add('still-over'); }
  }
  function fitAll() {
    var els = document.querySelectorAll('.tex');
    for (var i = 0; i < els.length; i++) { fitOne(els[i]); }
    document.body.setAttribute('data-fitted', '1');
  }
  if (document.readyState === 'complete') { fitAll(); }
  else { window.addEventListener('load', fitAll); }
})();
</script>
"""



def split_top(text, sep="\\wedge", maxlen=300):
    """Split at depth-0 `\\wedge`, keeping the operator as a prefix so each piece is
    valid LaTeX. Long statements then stack as display lines instead of shrinking
    to an unreadable size or being clipped.

    Never applied to a Proof: those are aligned environments, and cutting one at a
    binary operator leaves dangling alignment markers.
    """
    marks, depth, i, n = [], 0, 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            if depth == 0 and text.startswith(sep, i):
                marks.append(i)
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        i += 1
    if not marks:
        return [text]

    pieces, buf, last = [], "", 0
    for m in marks:
        seg = text[last:m]
        if buf and len(buf) + len(seg) > maxlen:
            pieces.append(buf)
            buf = sep + " " + seg.lstrip()
        else:
            buf = (buf + seg) if buf else seg
        last = m + len(sep)
    tail = text[last:]
    if buf and len(buf) + len(tail) > maxlen:
        pieces.append(buf)
        buf = sep + " " + tail.lstrip()
    else:
        buf = (buf + tail) if buf else tail
    if buf:
        pieces.append(buf)
    return pieces or [text]


def _prose(txt, push):
    """Annotation prose carries $...$ math: swap each span for a placeholder."""
    out, i = [], 0
    while True:
        a = txt.find("$", i)
        if a < 0:
            out.append(txt[i:])
            break
        b = txt.find("$", a + 1)
        if b < 0:
            out.append(txt[i:])
            break
        out.append(txt[i:a])
        out.append(push(txt[a + 1:b], False))
        i = b + 1
    return "".join(out)


def build_html(conn):
    blocks = conn.execute(
        "SELECT id, kind, strata, tier, seq, symbol, ord, name, field_kind, annotation"
        " FROM block ORDER BY ord").fetchall()

    exprs = []

    def push(tex, display=True):
        exprs.append({"tex": tex, "display": display})
        return "{{E%d}}" % (len(exprs) - 1)

    body, sections, cur = [], [], object()
    for b in blocks:
        key = b["strata"] or "AX"
        if key != cur:
            cur = key
            era, name = ("Foundations", "Axioms") if key == "AX" else ERA.get(
                b["strata"], ("", b["strata"] or ""))
            label = "A.1–A.6" if key == "AX" else key
            body.append(f'<h2 id="sec-{key}"><span class="era">{era}</span>{name} '
                        f'<span class="kd">{label}</span></h2>')
            sections.append((key, era, name,
                             sum(1 for x in blocks if (x["strata"] or "AX") == key)))

        kind_name, kind_cls = KIND[b["kind"]]
        sym_html = push(b["symbol"].strip(), False) if b["symbol"].strip() else ""
        parts = [f'<div class="block {kind_cls}" id="b-{b["id"].replace(".", "-")}">',
                 '<div class="hd">',
                 f'<span class="bid">{b["id"]}</span>',
                 f'<span class="nm">{b["name"] or ""}</span>',
                 f'<span class="kd">{kind_name} · {b["field_kind"] or ""}'
                 + (f' · {sym_html}' if sym_html else '') + '</span>',
                 '</div>']
        if b["annotation"]:
            parts.append(f'<div class="prose">{_prose(b["annotation"], push)}</div>')
        fields = conn.execute(
            "SELECT name, ntok FROM field WHERE block_id = ? ORDER BY pos", (b["id"],)).fetchall()
        for f in fields:
            toks = conn.execute(
                "SELECT t.text AS text, ft.sp AS sp, ft.nl AS nl FROM field_token ft"
                " JOIN token t ON t.id = ft.token_id"
                " WHERE ft.block_id = ? AND ft.field = ? ORDER BY ft.pos",
                (b["id"], f["name"])).fetchall()
            text = "".join(("\n" if r["nl"] and k else " " if r["sp"] and k else "") + r["text"]
                           for k, r in enumerate(toks))
            label = {"Stmt": "Statement", "Type": "Type", "Sema": "Semantics",
                     "Proof": "Proof"}.get(f["name"], f["name"])
            inner = text.replace("\\[", "").replace("\\]", "") if f["name"] == "Proof" else text
            pieces = split_top(inner) if (f["name"] != "Proof" and len(inner) > 300) else [inner]
            parts.append(f'<div class="fld">{label}</div>')
            for piece in pieces:
                parts.append(f'<div class="tex">{push(piece, True)}</div>')
        parts.append("</div>")
        body.append("\n".join(parts))

    rendered = render_math(exprs)
    main_html = "\n".join(body)
    stream = rendered["html"]
    for k in range(len(exprs) - 1, -1, -1):
        main_html = main_html.replace("{{E%d}}" % k, stream[k])

    nA = conn.execute("SELECT count(*) FROM block WHERE kind='A'").fetchone()[0]
    nD = conn.execute("SELECT count(*) FROM block WHERE kind='D'").fetchone()[0]
    nT = conn.execute("SELECT count(*) FROM block WHERE kind='T'").fetchone()[0]
    ncite = conn.execute("SELECT count(*) FROM citation WHERE kind='block'").fetchone()[0]
    ntag = conn.execute("SELECT count(*) FROM citation WHERE kind='tag'").fetchone()[0]

    nav = ["<div class='nav cover'><h1>⟨qu(b(i(t|t)ick))⟩</h1>",
           "<div class='sub'>The formal corpus, rendered from the database</div>",
           "<div class='stats'>",
           f"<b>{len(blocks)}</b> blocks &nbsp;·&nbsp; {nA} axioms, {nD} definitions, {nT} theorems<br>",
           f"{ncite} internal citations &nbsp;·&nbsp; {ntag} external-method citations<br>",
           "<br><ol style='list-style:none;padding:0'>"]
    for key, era, name, count in sections:
        nav.append(f"<li><a href='#sec-{key}'>{name}</a> "
                   f"<span class='c'>{era} · {count} blocks</span></li>")
    nav.append("</ol></div>")

    katex_css = open(KATEX_JS, encoding="utf-8").read() if os.path.exists(KATEX_JS) else ""
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'>"
            f"<title>qubitick corpus</title>"
            f"<style>{PAGE_CSS}</style><style>{katex_css}</style></head><body>"
            + "\n".join(nav) + main_html + FIT + "</body></html>")
    return html, rendered["errors"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "build"))
    ap.add_argument("--no-pdf", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    conn = db.create()
    store.ingest(conn, os.path.join(HERE, "data/corpus/qubitick_source.md"),
                 os.path.join(HERE, "data/corpus/qubitick_annotations.md"))
    html, errors = build_html(conn)
    html_path = os.path.join(args.out, "corpus.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {html_path}  ({len(html)/1024:.0f} KB)")
    if errors:
        print(f"katex errors: {len(errors)}")
        for e in errors[:5]:
            print("   ", e["message"][:120], "|", e["tex"][:80])
    if args.no_pdf:
        return
    pdf_path = os.path.join(args.out, "corpus.pdf")
    profile = os.path.join(args.out, "chrome-profile")
    work = os.path.join(args.out, "tmp")
    for d in (profile, work):
        os.makedirs(d, exist_ok=True)
    env = dict(os.environ, TMPDIR=work, HOME=os.path.join(args.out, "home"))
    os.makedirs(env["HOME"], exist_ok=True)
    cmd = ["chromium", "--headless=new", "--single-process", "--disable-gpu",
           "--no-sandbox", "--disable-dev-shm-usage",
           f"--user-data-dir={profile}", "--virtual-time-budget=30000",
           "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}",
           f"file://{html_path}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if r.returncode != 0 or not os.path.exists(pdf_path):
        raise SystemExit(f"chromium failed: {r.stderr[-400:]}")
    print(f"wrote {pdf_path}  ({os.path.getsize(pdf_path)/1024:.0f} KB)")


if __name__ == "__main__":
    main()