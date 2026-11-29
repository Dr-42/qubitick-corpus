"""Identifier layer: subscripted-symbol matching.

The corpus names its objects with subscripted identifiers (E_crit, f_adm,
Sigma_L, r_a, S_L, C_q, T_D^-).  Matching on those is far sharper than on raw
tokens, because an identifier is a declaration-grade name rather than a
passing symbol.  Built on the same tokeniser/cleaner as matcher.py.
"""

import json
import math
import os

from matcher import identifiers, MID_FRAC, RARE_FRAC

HERE = os.path.dirname(os.path.abspath(__file__))


def block_text(b):
    return " ".join([str(b["symbol"])] +
                    [str(v) for k, v in b["fields"].items()
                     if k in ("Stmt", "Type", "Sema")])


def header_text(b):
    return str(b["symbol"])


class Idents:
    def __init__(self, blocks):
        self.blocks = blocks
        self.ids = {}
        self.hdr = {}
        for b in blocks:
            bid = b["id"]
            self.ids[bid] = identifiers(block_text(b))
            self.hdr[bid] = identifiers(header_text(b))
        self.N = len(blocks)
        df = {}
        for toks in self.ids.values():
            for t in set(toks):
                df[t] = df.get(t, 0) + 1
        self.df = df
        self.idf = {t: math.log((self.N + 1.0) / (d + 0.5)) for t, d in df.items()}

    def vec(self, ids, frac=MID_FRAC):
        cut = frac * self.N
        v = {}
        for t in set(ids):
            d = self.df.get(t)
            if d is None or d > cut:
                continue
            v[t] = self.idf[t]
        return v

    def rank(self, ids, topn=6):
        a = self.vec(ids)
        tot = sum(a.values())
        if not tot:
            return []
        out = []
        for b in self.blocks:
            bid = b["id"]
            hit = [(a[t], t) for t in set(self.ids[bid]) & set(a)]
            hh = [(a[t], t) for t in set(self.hdr[bid]) & set(a)]
            if not hit and not hh:
                continue
            out.append({"id": bid,
                        "recall": round(sum(w for w, _ in hit) / tot, 4),
                        "hdr_recall": round(sum(w for w, _ in hh) / tot, 4),
                        "matched": sorted([t for _, t in hit],
                                          key=lambda t: (-a[t], t)),
                        "hdr_matched": sorted([t for _, t in hh],
                                              key=lambda t: (-a[t], t))})
        out.sort(key=lambda r: (-(r["recall"] + 0.7 * r["hdr_recall"]), r["id"]))
        return out[:topn]

    def loci(self, ident, frac=MID_FRAC):
        """Blocks whose statement/header carries this identifier."""
        cut = frac * self.N
        if self.df.get(ident, 10 ** 9) > cut:
            return []
        return [b["id"] for b in self.blocks
                if ident in self.ids[b["id"]] or ident in self.hdr[b["id"]]]

    def rare_ids(self, ids, n=None, frac=RARE_FRAC):
        tf = {}
        for t in ids:
            tf[t] = tf.get(t, 0) + 1
        rows = [(self.idf[t], tf[t], t) for t in tf
                if t in self.idf and self.df[t] <= frac * self.N]
        rows.sort(key=lambda x: (-x[0], -x[1], x[2]))
        return [t for _, _, t in (rows if n is None else rows[:n])]


def load():
    blocks = json.load(open(os.path.join(HERE, "new_blocks.json")))
    return Idents(blocks)
