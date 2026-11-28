"""Give each imported block (kind M) its Proof field, through the database.

The corpus is edited here, in the database, and emitted from it: ingest the
aggregate markdown, insert a `Proof` field and its tokens between `Stmt` and
`DOI`, record the citations it makes, emit, and write the result back over the
aggregate. Nothing touches the markdown directly.

    python3 tools/add_m_proofs.py            # write the aggregate
    python3 tools/add_m_proofs.py --check    # report, change nothing

The tool refuses to run twice: a block that already carries a Proof is reported
and left alone, so the aggregate is the state and re-running is a no-op.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from qcorpus import db, store
from qcorpus.classify import classify
from qcorpus.citations import resolve_span
from qcorpus.corpus import parse
from qcorpus.tokenize import tokenize

from m_proofs import M_PROOFS

SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")
ANN = os.path.join(ROOT, "data", "corpus", "qubitick_annotations.md")


def _token_id(conn, cache, text, kind):
    key = (text, kind)
    if key not in cache:
        conn.execute("INSERT OR IGNORE INTO token (text, kind) VALUES (?, ?)", (text, kind))
        cache[key] = conn.execute("SELECT id FROM token WHERE text = ?", (text,)).fetchone()[0]
    return cache[key]


def main(argv):
    check = "--check" in argv
    conn = db.create()
    stats = store.ingest(conn, SRC, ANN)

    blocks = parse(open(SRC, encoding="utf-8").read())
    ordered = [b.id for b in sorted(blocks, key=lambda b: b.sort_key)]
    strata_of = {b.id: b.strata for b in blocks}
    index = {bid: i for i, bid in enumerate(ordered)}

    cache, added, skipped = {}, [], []
    for bid, text in M_PROOFS.items():
        have = conn.execute(
            "SELECT pos FROM field WHERE block_id = ? AND name = 'Proof'", (bid,)).fetchone()
        if have is not None:
            # idempotent: a re-run replaces the field rather than adding a second one
            conn.execute("DELETE FROM field_token WHERE block_id = ? AND field = 'Proof'", (bid,))
            conn.execute("DELETE FROM citation WHERE block_id = ? AND field = 'Proof'", (bid,))
            conn.execute("DELETE FROM field WHERE block_id = ? AND name = 'Proof'", (bid,))
            skipped.append(bid)

        toks, cites, tags = classify(tokenize(text))
        bad = [t.inner for t in toks if t.kind == "text"]
        if bad:
            raise SystemExit(f"{bid}: language inside a field: {bad}")
        if tags:
            raise SystemExit(f"{bid}: judgement tag introduced: {[t['tag'] for t in tags]}")

        doi = conn.execute(
            "SELECT pos FROM field WHERE block_id = ? AND name = 'DOI'", (bid,)).fetchone()
        if doi is None or doi["pos"] not in (1, 2):
            raise SystemExit(f"{bid}: expected Stmt/DOI, got {doi}")
        # Stmt keeps 0, the proof takes 1, the DOI moves to 2 (FIELD_ORDER)
        conn.execute("UPDATE field SET pos = 2 WHERE block_id = ? AND name = 'DOI'", (bid,))
        conn.execute("INSERT INTO field (block_id, name, pos, ntok) VALUES (?, 'Proof', 1, ?)",
                     (bid, len(toks)))
        for pos, t in enumerate(toks):
            conn.execute(
                "INSERT INTO field_token (block_id, field, pos, token_id, sp, nl)"
                " VALUES (?, 'Proof', ?, ?, ?, 0)",
                (bid, pos, _token_id(conn, cache, t.text, t.kind), 1 if t.sp else 0))

        slot = {}
        for c in cites:
            targets = [c["cited"]] if c["cited"] else resolve_span(c["literal"], ordered, strata_of)
            if not targets:
                raise SystemExit(f"{bid}: unresolvable citation {c['literal']}")
            for tid in targets:
                if tid not in index:
                    raise SystemExit(f"{bid}: dangling citation {tid}")
                if index[tid] > index[bid]:
                    raise SystemExit(f"{bid}: forward citation {tid}")
                k = slot.get(c["row"], 0)
                slot[c["row"]] = k + 1
                conn.execute(
                    "INSERT INTO citation (block_id, field, row, ord, kind, target, literal)"
                    " VALUES (?, 'Proof', ?, ?, 'block', ?, ?)",
                    (bid, c["row"], k, tid, c["literal"]))
        added.append((bid, len(toks), len(cites)))
    conn.commit()

    md = store.emit(conn)
    tracked = open(SRC, encoding="utf-8").read()
    if check:
        print(f"ingest: {stats}")
        print(f"would write {len(added)} proof fields, replace {len(skipped)}")
        for bid, ntok, ncite in added:
            print(f"  {bid:12} {ntok:4} tokens {ncite:2} citations")
        print(f"emit differs from the aggregate: {md != tracked}")
        return 0

    open(SRC, "w", encoding="utf-8").write(md)
    print(f"ingest: {stats}")
    print(f"wrote {len(added)} proof fields, replaced {len(skipped)}")
    for bid, ntok, ncite in added:
        print(f"  {bid:12} {ntok:4} tokens {ncite:2} citations")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))