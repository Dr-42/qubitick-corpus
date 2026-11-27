#!/usr/bin/env python3
"""Tokenise the live corpus and report the vocabulary, the kind census, and every
`text` token -- the language inventory we intend to drive to empty."""
import sys, collections
sys.path.insert(0, ".")
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize, detokenize, canonicalise

SRC = "/home/dsh/genspace/qubitick_formal/qubitick_source.md"

blocks = parse(open(SRC, encoding="utf-8").read())
kinds = collections.Counter()
vocab = collections.Counter()
text_tokens = collections.Counter()
lossy = []
ntok = 0

for b in blocks:
    for name, raw in b.fields:
        toks = tokenize(raw)
        ntok += len(toks)
        for t in toks:
            kinds[t.kind] += 1
            vocab[t.text] += 1
            if t.kind == "text":
                text_tokens[t.inner] += 1
        if detokenize(toks) != canonicalise(raw):
            lossy.append((b.id, name))

print(f"blocks        : {len(blocks)}")
print(f"fields        : {sum(len(b.fields) for b in blocks)}")
print(f"tokens        : {ntok}")
print(f"vocabulary    : {len(vocab)} distinct")
print(f"kinds         : {dict(kinds)}")
print(f"lossy fields  : {len(lossy)} {lossy[:5]}")

print(f"\ndistinct `text` tokens: {len(text_tokens)}  (total {sum(text_tokens.values())})")
for t, c in text_tokens.most_common(40):
    print(f"  {c:5d}  {t!r}")

print("\ntop 25 tokens overall:")
for t, c in vocab.most_common(25):
    print(f"  {c:6d}  {t!r}")
