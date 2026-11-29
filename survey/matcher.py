"""Shared matcher: rare-atom scoring of old-digest statements against the new canon.

Token source: `qcorpus.tokenize` on both sides (the repo's own tokeniser).
Both sides drop `text` spans (the only place language lives) and drop char
tokens carrying no alphanumeric (braces, punctuation, `\\\\`, `&`, `\\.` ..),
so what is compared is symbols.

idf is measured on the new side, over 346 blocks.  A token is *rare* when it
lives in at most RARE_FRAC of them; a token in more than MID_FRAC of them is
never treated as evidence at all.  Two tiers are reported so that a tag whose
rare atoms were all renamed still gets a candidate list, with the tier named.
"""

import math
import re

from qcorpus.tokenize import tokenize

RARE_FRAC = 0.10          # <= 34 new blocks
MID_FRAC = 0.40           # <= 138 new blocks

# language wrappers: their argument is prose, not symbols, and the old digest
# wraps every structural label in one of these (the new canon uses none).
LANG_WRAP = ("\\text", "\\textbf", "\\emph", "\\mbox", "\\textrm",
             "\\textit", "\\textnormal", "\\textsf", "\\texttt")
# layout commands: no name, no content
LAYOUT = {"\\ ", "\\,", "\\;", "\\:", "\\!", "\\quad", "\\qquad", "\\enspace",
          "\\hspace", "\\vspace", "\\displaystyle", "\\textstyle"}


def strip_language(s):
    """Delete every language-wrapper call (balanced braces) from a field."""
    out, i, n = [], 0, len(s or "")
    while i < n:
        hit = None
        for w in LANG_WRAP:
            if s.startswith(w + "{", i):
                hit = w
                break
        if hit is None:
            out.append(s[i])
            i += 1
            continue
        j = i + len(hit) + 1
        d = 1
        while j < n and d:
            if s[j] == "{":
                d += 1
            elif s[j] == "}":
                d -= 1
            j += 1
        i = j
    return "".join(out)


# subscripted symbols: E_{crit}, f_{adm}, S_{L}, T^{(D^-)}, Delta_{B}
_SUB = re.compile(r"(\\?[A-Za-z]+|[A-Za-z])_\{?([A-Za-z0-9\\^+\-]{1,12})\}?")
_UNWRAP = re.compile(r"\\(?:mathrm|mathfrak|mathcal|mathbb|mathsf|mathit|operatorname|mathbf)"
                     r"\{([^{}]*)\}")


def _clean(s):
    prev = None
    while prev != s:
        prev = s
        s = _UNWRAP.sub(r"\1", s)
    return s.replace("\\", "")


def identifiers(text):
    """Subscripted identifier atoms of a field, prose stripped."""
    s = _clean(strip_language(text or ""))
    out = []
    for m in _SUB.finditer(s):
        base, sub = m.group(1), m.group(2)
        sub = sub.strip("^")
        if not sub or not sub[0].isalnum():
            continue
        out.append(f"{base.lstrip(chr(92))}_{sub}")
    return out


def tokens_of(text):
    """Ordered atom list: named cmd tokens, alphanumeric char tokens."""
    out = []
    for t in tokenize(strip_language(text)):
        if t.kind == "text":
            continue
        if not any(c.isalpha() for c in t.text):
            continue
        if t.kind == "cmd" and t.text in LAYOUT:
            continue
        out.append(t.text)
    return out


class Matcher:
    def __init__(self, blocks, text_of, header_of=None):
        self.blocks = blocks
        self.text_of = text_of
        self.tok = {b["id"]: tokens_of(text_of(b)) for b in blocks}
        # the header symbol list names the objects the block declares or states
        self.hdr = ({b["id"]: set(tokens_of(header_of(b))) for b in blocks}
                    if header_of else {})
        self.N = len(blocks)
        df = {}
        for toks in self.tok.values():
            for t in set(toks):
                df[t] = df.get(t, 0) + 1
        self.df = df
        self.idf = {t: math.log((self.N + 1.0) / (d + 0.5)) for t, d in df.items()}

    def vec(self, toks, frac):
        """Symbol-vocabulary vector: one idf weight per distinct atom.

        No term frequency: a command the old statement repeats (\neg, =) must
        not outweigh the atoms that name the content.  A token living in more
        than frac*N new blocks is not evidence at all.
        """
        cut = frac * self.N
        v = {}
        for t in set(toks):
            d = self.df.get(t)
            if d is None or d > cut or t not in self.idf:
                continue
            v[t] = self.idf[t]
        return v

    def rare_atoms(self, toks, n=None, frac=RARE_FRAC):
        """Distinct atoms by rarity (idf desc), then occurrence (tf desc)."""
        tf = {}
        for t in toks:
            tf[t] = tf.get(t, 0) + 1
        scored = [(self.idf[t], tf[t], t) for t in tf if t in self.idf
                  and self.df[t] <= frac * self.N]
        scored.sort(key=lambda x: (-x[0], -x[1], x[2]))
        return [t for _, _, t in (scored if n is None else scored[:n])]

    def score_tiers(self, toks, topn=3):
        """Nominate loci: rank by weighted recall of the old tag's atoms.

        `score` is that recall over the discriminating band (a token living in
        more than MID_FRAC of the new blocks is not evidence at all).  Sharp
        atoms (df <= RARE_FRAC*N) are listed separately: they are what makes a
        nomination auditable when the whole-tag recall is diluted.
        """
        a = self.vec(toks, MID_FRAC)
        tot = sum(a.values())
        out = []
        if not tot:
            return out
        for b in self.blocks:
            bid = b["id"]
            bv = self._nv(MID_FRAC)[bid]
            if not bv:
                continue
            sh = [(t, w) for t, w in a.items() if t in bv]
            if not sh:
                continue
            sw = sum(w for _, w in sh)
            sharp = sorted(((w, self.df[t], t) for t, w in sh
                            if self.df[t] <= RARE_FRAC * self.N),
                           key=lambda x: (-x[0], x[1], x[2]))
            ev = sorted(((w, self.df[t], t) for t, w in sh),
                        key=lambda x: (-x[1], -x[0], x[2]))
            out.append({"id": bid,
                        "score": round(sw / tot, 4),
                        "share": round(sw / sum(bv.values()), 4),
                        "n_shared": len(sh),
                        "n_sharp": len(sharp),
                        "sharp": [{"atom": t, "idf": round(w, 3), "df": d}
                                  for w, d, t in sharp[:12]],
                        "evidence": [{"atom": t, "idf": round(w, 3), "df": d}
                                     for w, d, t in ev[:14]]})
        out.sort(key=lambda d: (-d["score"], -d["n_shared"], d["id"]))
        return out[:topn]

    def rank_all(self, toks):
        return self.score_tiers(toks, topn=10 ** 6)

    def header_score(self, toks):
        """Recall of the old tag's atoms inside each block's header symbols.

        The header is the block's own object list, so an atom that appears
        there is a declaration-grade hit, not a passing mention.
        """
        a = self.vec(toks, MID_FRAC)
        tot = sum(a.values())
        if not tot:
            return {}
        out = {}
        for b in self.blocks:
            h = self.hdr.get(b["id"])
            if not h:
                continue
            hit = sum(w for t, w in a.items() if t in h)
            if hit:
                out[b["id"]] = (hit / tot,
                                sorted([(a[t], t) for t in a if t in h],
                                       key=lambda x: (-x[0], x[1])))
        return out

    def nominate(self, toks, topn=5, w_hdr=0.7):
        """Candidates ranked by statement recall plus header-object recall."""
        st = {c["id"]: c for c in self.score_tiers(toks, topn=10 ** 6)}
        hs = self.header_score(toks)
        rows = []
        for bid in set(st) | set(hs):
            base = st.get(bid, {}).get("score", 0.0)
            hsc = hs.get(bid, (0.0, []))[0]
            rows.append({"id": bid, "score": round(base, 4),
                         "hdr": round(hsc, 4),
                         "combined": round(base + w_hdr * hsc, 4),
                         "n_shared": st.get(bid, {}).get("n_shared", 0),
                         "sharp": st.get(bid, {}).get("sharp", []),
                         "hdr_hits": [t for _, t in (hs.get(bid, (0, []))[1])[:8]],
                         "evidence": st.get(bid, {}).get("evidence", [])})
        rows.sort(key=lambda r: (-r["combined"], -r["hdr"], r["id"]))
        return rows[:topn]

    # per-fraction cached normalised block vectors
    def _nv(self, frac):
        key = ("v", frac)
        cache = getattr(self, "_cache", None)
        if cache is None:
            cache = self._cache = {}
        if key not in cache:
            cache[key] = {b["id"]: self.vec(self.tok[b["id"]], frac) for b in self.blocks}
        return cache[key]

    def _nn(self, frac):
        key = ("n", frac)
        cache = getattr(self, "_cache", None)
        if cache is None:
            cache = self._cache = {}
        if key not in cache:
            cache[key] = {k: math.sqrt(sum(x * x for x in v.values()))
                          for k, v in self._nv(frac).items()}
        return cache[key]

    def loci_of(self, atom, frac=None):
        """New block ids carrying this atom, rarest-first order preserved."""
        return [b["id"] for b in self.blocks if atom in self.tok[b["id"]]]
