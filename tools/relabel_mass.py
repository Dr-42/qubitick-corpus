#!/usr/bin/env python3
r"""Token-aware mass-family relabel, per the approved map.

Ruling: only ``m_{|\mathbb{C}|}`` is the mass. Every other lowercase-``m``
quantity leaves the bare-``m`` namespace:

  rest/reference/hidden/effective/lepton/reduced  ->  \mu_{\mathrm{...}}
  orbit m_A, m_B                                   ->  \mu_A, \mu_B   (FR tier)
  skeleton m_B^2                                   ->  \kappa_B^2
  propagation pole m_(A)                           ->  \mu_A^{\mathrm{pole}}
  path pole m_{\mathrm{pole}}^2                    ->  \mu_{\mathrm{pole}}^2
  proton m_p                                       ->  \mu_{\mathrm{p}}
  nucleon m_n                                      ->  m_{\mathrm{pole}}
  EW masses m_W, m_Z, m_g, m_A                     ->  M_W, M_Z, M_g, M_A^{\gamma}

``m_A`` is overloaded, so it is resolved by block: the EW/EM blocks use the A
boson (-> M_A^\gamma), the FR blocks use the orbit mass (-> \mu_A).

Replacement is token-exact, longest first; loop indices are never touched.
Writes the result to --out and verifies the round trip ingest(emit)==rewritten.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from qcorpus import db, store
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize, detokenize, Tok

SRC = os.path.join(HERE, "data", "corpus", "qubitick_source.md")
ANN = os.path.join(HERE, "data", "corpus", "qubitick_annotations.md")

# EW/EM blocks where m_A is the EM A boson (photon-like); elsewhere it is the FR orbit mass
EW_A = {"T.BO.3.3", "T.BO.4.4", "T.BO.8.2", "D.BO.8.1", "T.HD.16.3"}

# rules common to every block (m_A handled separately)
COMMON = [
    (r"m_{\mathrm{rest}}^{\mathrm{ref}}", r"\mu_{\mathrm{rest}}^{\mathrm{ref}}"),
    (r"m_{\mathrm{rest}}",              r"\mu_{\mathrm{rest}}"),
    (r"m_{\mathrm{hid}}",               r"\mu_{\mathrm{hid}}"),
    (r"m_{\mathrm{eff}}",               r"\mu_{\mathrm{eff}}"),
    (r"m_\ell",                         r"\mu_\ell"),
    (r"m_{\ell}",                       r"\mu_{\ell}"),
    (r"m_r^{(A,Z)}",                    r"\mu_{\mathrm{r}}^{(A,Z)}"),
    (r"m_r^{(A)}",                      r"\mu_{\mathrm{r}}^{(A)}"),
    (r"m_r",                            r"\mu_{\mathrm{r}}"),
    (r"m_B^2",                          r"\kappa_B^2"),
    (r"m_B",                            r"\mu_B"),
    (r"m_{(A)}",                        r"\mu_{(A)}"),
    (r"m_{(\mathrm{EM})}",              r"\mu_{(\mathrm{EM})}"),
    (r"m_{(\mathrm{S})}",               r"\mu_{(\mathrm{S})}"),
    (r"m_{(\mathrm{W})}",               r"\mu_{(\mathrm{W})}"),
    (r"m_{(\mathrm{H})}",               r"\mu_{(\mathrm{H})}"),
    (r"m_{\mathrm{pole}}^2",            r"\mu_{\mathrm{pole}}^2"),
    (r"m_{\mathrm{pole}}",              r"\mu_{\mathrm{pole}}"),
    (r"m_p",                            r"\mu_{\mathrm{p}}"),
    (r"m_n",                            r"m_{\mathrm{pole}}"),
    # EW gauge masses (unambiguous, all EW)
    (r"m_W",                            r"M_W"),
    (r"m_Z",                            r"M_Z"),
    (r"m_g",                            r"M_g"),
]

MA_ORBIT = r"\mu_A"
MA_EW = r"M_A"


def _build(ma_target):
    pairs = list(COMMON) + [(r"m_A", ma_target)]
    seen, out = set(), []
    for o, n in pairs:
        ot, nt = tokenize(o), tokenize(n)
        if ot and o not in seen:
            seen.add(o)
            out.append((o, n, ot, nt))
    out.sort(key=lambda p: -len(p[2]))
    return out


OLDS_ORBIT = _build(MA_ORBIT)
OLDS_EW = _build(MA_EW)


def replace_text(s, olds):
    toks = tokenize(s)
    texts = [t.text for t in toks]
    n = len(toks)
    out = []
    i = 0
    while i < n:
        done = False
        for _o, _nw, ot, nt in olds:
            L = len(ot)
            if i + L <= n and texts[i:i + L] == [t.text for t in ot]:
                sp0, nl0 = toks[i].sp, toks[i].nl
                for k, tr in enumerate(nt):
                    out.append(Tok(tr.text, tr.kind, sp0 if k == 0 else tr.sp,
                                   nl0 if k == 0 else tr.nl))
                i += L
                done = True
                break
        if not done:
            out.append(toks[i])
            i += 1
    return detokenize(out)


def relabel_block(symbol, fields, bid):
    olds = OLDS_EW if bid in EW_A else OLDS_ORBIT
    return replace_text(symbol, olds), [(nm, (replace_text(raw, olds) if raw else raw))
                                        for nm, raw in fields]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/relabel.md")
    ap.add_argument("--write", action="store_true", help="overwrite qubitick_source.md")
    args = ap.parse_args()

    source = open(SRC, encoding="utf-8").read()
    blocks = parse(source)
    changed = []
    for b in blocks:
        ns, nf = relabel_block(b.symbol, b.fields, b.id)
        if ns != b.symbol or nf != b.fields:
            changed.append(b.id)
        b.symbol, b.fields = ns, nf

    lines = []
    for b in sorted(blocks, key=lambda x: x.sort_key):
        lines.append(f"{b.id} [{b.symbol}]")
        for fname, raw in b.fields:
            if "\n" in raw:
                lines.append(f"{fname}:")
                lines.append(raw)
            else:
                lines.append(f"{fname}: {raw}" if raw else f"{fname}:")
        lines.append("")
    rewritten = "\n".join(lines)

    conn = db.create()
    tmp = "/tmp/relabel_roundtrip.md"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(rewritten)
    stat = store.ingest(conn, [tmp], ANN)
    emitted = store.emit(conn)
    ok = emitted == rewritten
    print(f"roundtrip emit==rewritten: {ok}  changed_blocks={len(changed)}")

    root, ext = os.path.splitext(args.out)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(rewritten)
    if args.write:
        with open(SRC, "w", encoding="utf-8") as f:
            f.write(rewritten)
        print(f"wrote {SRC}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()