"""Database parity: the markdown and the database must be the same data."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qcorpus import db, store

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "data", "corpus", "qubitick_source.md")
ANN = os.path.join(HERE, "..", "data", "corpus", "qubitick_annotations.md")


def build():
    conn = db.create()
    store.ingest(conn, [SRC], ANN)
    return conn


def fingerprint(conn):
    out = {}
    for t in ("block", "field", "token", "field_token", "citation", "symbol_master"):
        rows = conn.execute(f"SELECT * FROM {t}").fetchall()
        out[t] = sorted(tuple(r) for r in rows)
    return out


class TestParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conn = build()
        cls.tracked = open(SRC, encoding="utf-8").read()

    def test_emit_is_byte_identical_to_tracked(self):
        self.assertEqual(store.emit(self.conn), self.tracked)

    def test_reingesting_the_emitted_text_reproduces_every_table(self):
        again = db.create()
        path = os.path.join(HERE, "roundtrip.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(store.emit(self.conn))
        try:
            store.ingest(again, [path], ANN)
            self.assertEqual(fingerprint(self.conn), fingerprint(again))
        finally:
            os.unlink(path)

    def test_annotation_debt_is_pinned(self):
        """Every block carries a name and a field kind. The count of blocks still
        waiting is pinned so the debt can only shrink; it is now zero."""
        n = self.conn.execute("SELECT count(*) FROM block WHERE name IS NULL").fetchone()[0]
        self.assertEqual(n, 0)

    def test_citation_kinds(self):
        q = ("SELECT kind, count(*) FROM citation GROUP BY kind")
        got = {r[0]: r[1] for r in self.conn.execute(q)}
        # T.AT.7.1's cutoff row cites the three BT blocks that carry its operands
        # (T.BT.0.4, T.BT.1.2, T.BT.3.2); T.HD.11.3's degree row cites T.BT.3.2
        # for [M:Q] = C_q; T.HD.2.3 cites the four blocks behind the three ceilings;
        # T.BT.0.6 cites the two laws it builds on.
        # every judgement tag is an M block, so there are no tag rows; the nineteen
        # imports each carry a Proof, whose 53 citation rows are in the count.
        # T.BO.4.4's closure cites one theorem per conjunct, not a span.
        # each D block's Basis field cites the blocks its Sema composes, adding
        # the definitional trace rows to the count.
        self.assertEqual(got["block"], 3878)
        self.assertEqual(got.get("tag", 0), 0)

    def test_tokens_are_the_only_field_storage(self):
        # no text column anywhere on field: emit must come from field_token alone
        cols = [r[1] for r in self.conn.execute("PRAGMA table_info(field)")]
        self.assertNotIn("text", cols)

    def test_vocabulary_is_closed(self):
        n = self.conn.execute("SELECT count(*) FROM token").fetchone()[0]
        # a first-time citation label is a vocabulary token (T.FR.1.4, T.BT.0.5).
        # The fields carry no English; the nineteen M blocks add their own symbols
        # and DOI strings, and two letter runs only their proofs write: gH, gx.
        # a citation names its ids one at a time, so no span literal is a token;
        # the Basis field name itself is, plus the four lemma ids it first quotes.
        self.assertEqual(n, 1253)

    def test_symbol_master_is_complete(self):
        """One row per distinct declared symbol, every one with a plain meaning."""
        n = self.conn.execute("SELECT count(*) FROM symbol_master").fetchone()[0]
        self.assertEqual(n, 655)
        blank = self.conn.execute(
            "SELECT count(*) FROM symbol_master WHERE meaning = ''").fetchone()[0]
        self.assertEqual(blank, 0)
        # every declarer is an axiom or a definition
        bad = self.conn.execute(
            "SELECT count(*) FROM symbol_master sm JOIN block b ON b.id = sm.declarer"
            " WHERE b.kind NOT IN ('A','D')").fetchone()[0]
        self.assertEqual(bad, 0)
        # the mass is the only bare-m symbol, per the mass relabel ruling
        from qcorpus import db as _db
        bare = self.conn.execute(
            "SELECT symbol FROM symbol_master WHERE symbol = 'm'").fetchall()
        self.assertEqual([tuple(r) for r in bare], [])  # no bare-m declared symbol


if __name__ == "__main__":
    unittest.main(verbosity=2)
