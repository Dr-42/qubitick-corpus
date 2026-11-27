"""Round-trip tests: the token stream and the markdown must lose nothing."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qcorpus.corpus import parse, emit
from qcorpus.tokenize import tokenize, detokenize, canonicalise, KINDS

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "data", "corpus", "qubitick_source.md")


class TestTokens(unittest.TestCase):
    def setUp(self):
        self.text = open(SRC, encoding="utf-8").read()
        self.blocks = parse(self.text)

    def test_every_field_roundtrips(self):
        bad = []
        for b in self.blocks:
            for name, raw in b.fields:
                if detokenize(tokenize(raw)) != canonicalise(raw):
                    bad.append((b.id, name))
        self.assertEqual(bad, [])

    def test_token_kinds_are_known_and_nonempty(self):
        for b in self.blocks:
            for name, raw in b.fields:
                for t in tokenize(raw):
                    self.assertIn(t.kind, KINDS)
                    self.assertNotEqual(t.text, "")

    def test_char_count_preserved_up_to_whitespace(self):
        # stripping whitespace from both sides must give the same length
        for b in self.blocks:
            for name, raw in b.fields:
                toks = tokenize(raw)
                a = "".join(raw.split())
                z = "".join(detokenize(toks).split())
                self.assertEqual(a, z, f"{b.id}.{name}")


class TestMarkdown(unittest.TestCase):
    def setUp(self):
        self.text = open(SRC, encoding="utf-8").read()
        self.blocks = parse(self.text)

    def test_parse_emit_parse_is_stable(self):
        once = emit(self.blocks)
        twice = emit(parse(once))
        self.assertEqual(once, twice, "emit/parse is not a fixed point")

    def test_block_identities_and_fields_survive(self):
        again = parse(emit(self.blocks))
        self.assertEqual([b.id for b in self.blocks], [b.id for b in again])
        for a, b in zip(self.blocks, again):
            self.assertEqual([k for k, _ in a.fields], [k for k, _ in b.fields])

    def test_no_duplicate_ids_in_the_tracked_corpus(self):
        ids = [b.id for b in self.blocks]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
