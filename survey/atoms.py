"""Atom matcher: multi-token LaTeX substrings, not names.

An atom is a run of 2..6 tokens of the repo tokeniser after language and brace
stripping (so `S_{\\partial\\mathcal{B}}` becomes (S, \\partial, \\mathcal, B) and
matches a block that writes the same construct with different spacing or brace
grouping).  A bare name (`g_{\\mu\\nu}`) or a bare control word (`\\frac`) is
never an atom: every atom must carry a rare token.

Verdict rule (batch 4):
  >=2 atoms hit one block                -> folded, locus recorded
  exactly 1 distinctive atom hits        -> folded-weak
  0 atoms in the non-import blocks but
    >=1 atom in an M block               -> moved-to-import
  0 atoms anywhere                       -> absent-hard
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/dsh/genspace/qubitick_db")
sys.path.insert(0, HERE)
from qcorpus.tokenize import tokenize            # noqa: E402
from matcher import strip_language, tokens_of    # noqa: E402

MAXN = 6
MINN = 2
COMMON_FRAC = 0.50        # "not in most blocks" gate for a token
ATOM_MAX_BLOCKS = 8       # an atom hitting more than this is not distinctive
DISTINCT_BLOCKS = 3       # an atom hitting more than this is weak evidence
TOP_ATOMS = 300

# structural commands: they are not content, and they break contiguity between
# \frac{a}{b}, a/b and a\,b spellings of the same construct
DROP = {
    "\\frac", "\\tfrac", "\\dfrac", "\\cfrac", "\\binom",
    "\\big", "\\Big", "\\bigg", "\\Bigg", "\\bigl", "\\bigr",
    "\\Bigl", "\\Bigr", "\\biggl", "\\biggr", "\\Biggl", "\\Biggr",
    "\\left", "\\right", "\\middle", "\\displaystyle", "\\textstyle",
    "\\scriptstyle", "\\limits", "\\nolimits", "\\notag", "\\nonumber",
    "\\quad", "\\qquad", "\\enspace", "\\hspace", "\\vspace",
    # font wrappers: content only, so a renamed wrapper cannot hide a construct
    "\\mathrm", "\\mathfrak", "\\mathcal", "\\mathbb", "\\mathsf",
    "\\mathbf", "\\mathit", "\\operatorname", "\\textbf", "\\emph",
}


def norm_tokens(text):
    """Content tokens only: layout and font commands and braces dropped."""
    out = []
    for t in tokenize(strip_language(text or "")):
        if t.kind == "text":
            continue
        if t.kind == "cmd":
            if t.text in DROP:
                continue
            if any(c.isalpha() for c in t.text):
                out.append(t.text)
        elif any(c.isalnum() for c in t.text):
            out.append(t.text)
    return out


def atom_str(toks):
    return "\x00".join(toks)


class AtomMatcher:
    def __init__(self, blocks, text_of):
        self.blocks = blocks
        self.toks = {b["id"]: norm_tokens(text_of(b)) for b in blocks}
        self.text = {k: atom_str(v) for k, v in self.toks.items()}
        self.N = len(blocks)
        df = {}
        for v in self.toks.values():
            for t in set(v):
                df[t] = df.get(t, 0) + 1
        self.df = df
        self.rare = {t for t, d in df.items() if d <= COMMON_FRAC * self.N}

    def candidates(self, toks, top=TOP_ATOMS):
        seen, out = set(), []
        n = len(toks)
        for i in range(n):
            for L in range(MINN, MAXN + 1):
                if i + L > n:
                    break
                win = toks[i:i + L]
                rare = sum(1 for t in win if t in self.rare)
                # a 2-token pair of ubiquitous tokens (`h 2`, `id m`) is not a
                # construct; longer runs, or runs carrying a rarer token, are
                if L < 3 and not rare:
                    continue
                if not rare and not any(t.startswith("\\") for t in win):
                    continue
                s = atom_str(win)
                if s in seen:
                    continue
                seen.add(s)
                out.append((rare, L, s))
        out.sort(key=lambda x: (-x[0], -x[1], x[2]))
        return [s for _, _, s in out[:top]]

    def hits(self, toks, top=TOP_ATOMS):
        """atom -> [block ids carrying it], for the tag's distinctive atoms."""
        res = {}
        for a in self.candidates(toks, top):
            ids = [bid for bid, txt in self.text.items() if a in txt]
            if ids and len(ids) <= ATOM_MAX_BLOCKS:
                res[a] = ids
        return res

    def distinctive(self, hits):
        """Atoms that are evidence: they hit few blocks."""
        return {a: ids for a, ids in hits.items() if len(ids) <= DISTINCT_BLOCKS}

    def adjudicate(self, toks):
        hits = self.hits(toks)
        per, score = {}, {}
        for a, ids in self.distinctive(hits).items():
            specific = 1.0 / len(ids)
            for bid in ids:
                per.setdefault(bid, []).append(a)
                score[bid] = score.get(bid, 0.0) + specific
        nonM = {k: v for k, v in per.items() if not k.startswith("M.")}
        imports = {k: v for k, v in per.items() if k.startswith("M.")}
        best = sorted(nonM.items(),
                      key=lambda kv: (-score.get(kv[0], 0.0), -len(kv[1]), kv[0]))
        if best and len(best[0][1]) >= 2:
            return "folded", [b for b, _ in best[:3]], score, hits
        if best:
            b, atoms = best[0]
            return "folded-weak", [b], score, hits
        if imports:
            b = sorted(imports.items(),
                       key=lambda kv: (-score.get(kv[0], 0.0), kv[0]))[0][0]
            return "moved-to-import", [b], score, hits
        return "absent-hard", [], score, hits
