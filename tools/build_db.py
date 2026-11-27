#!/usr/bin/env python3
"""Build the database from the tracked markdown and check the round trip."""
import sys
sys.path.insert(0, ".")
from qcorpus import db, store
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize
from qcorpus.classify import classify

SRC = "data/corpus/qubitick_source.md"
ANN = "data/corpus/qubitick_annotations.md"

conn = db.create()
rep = store.ingest(conn, SRC, ANN)
print("ingest:", rep)

size = conn.execute("SELECT (SELECT count(*) FROM block), (SELECT count(*) FROM field),"
                    " (SELECT count(*) FROM token), (SELECT count(*) FROM field_token),"
                    " (SELECT count(*) FROM citation)").fetchone()
print(f"tables: block {size[0]}  field {size[1]}  token {size[2]}  "
      f"field_token {size[3]}  citation {size[4]}")

emitted = store.emit(conn)

# parity: token streams, not strings
def stream(md):
    out = {}
    for b in parse(md):
        for name, raw in b.fields:
            toks, _, _ = classify(tokenize(raw))
            out[(b.id, name)] = [(t.text, t.kind, t.sp) for t in toks]
    return out

a = stream(open(SRC, encoding="utf-8").read())
b = stream(emitted)
print(f"fields compared: {len(a)} vs {len(b)}")
print("ids equal      :", set(a) == set(b))
diff = [k for k in a if a.get(k) != b.get(k)]
print(f"token diffs    : {len(diff)} {diff[:3]}")

# byte parity after canonicalising the tracked file once
canon = open(SRC, encoding="utf-8").read()
print("emit == tracked (bytes):", emitted.rstrip("\n") == canon.rstrip("\n"))

open("/home/dsh/genspace/qubitick_db/tmp_emitted.md", "w").write(emitted)
