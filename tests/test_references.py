"""Every DOI the corpus cites has a record the specification can print.

The reference a reader sees beside an import is not in the corpus — a field carries
a DOI and nothing else — so it is built from `tools/references.json`, which
`tools/doi_resolve.py` fills from Crossref. These tests hold the seam: a DOI with
no record would print bare, a record that drifted would print wrongly, and a
character the font cannot set would print as a box.
"""

import importlib.util
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)

from qcorpus.corpus import parse

REFS = os.path.join(ROOT, "tools", "references.json")
SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")


def load_emitter():
    spec = importlib.util.spec_from_file_location(
        "emit_pdf", os.path.join(ROOT, "tools", "emit_pdf.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestReferences(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(SRC, encoding="utf-8") as f:
            cls.blocks = parse(f.read())
        with open(REFS, encoding="utf-8") as f:
            cls.refs = json.load(f)
        cls.emit = load_emitter()
        cls.dois = [b.field("DOI").strip() for b in cls.blocks
                    if b.kind == "M" and b.field("DOI")]

    def test_every_cited_doi_has_a_record(self):
        missing = [d for d in self.dois if d not in self.refs]
        self.assertEqual(missing, [], "a DOI the corpus cites has no resolved record")

    def test_records_are_complete(self):
        for doi in self.dois:
            rec = self.refs[doi]
            self.assertEqual(rec["doi"], doi, "the record answers a different DOI")
            for field in ("title", "year"):
                self.assertTrue(rec[field].strip(), f"{doi} has no {field}")
            self.assertTrue(rec["authors"], f"{doi} has no author")

    def test_no_replacement_character(self):
        """Crossref serves U+FFFD in one title; the resolver repairs it in a test."""
        for doi, rec in self.refs.items():
            for field in ("title", "container", "publisher", "year"):
                self.assertNotIn("\ufffd", rec[field], f"{doi} {field} carries U+FFFD")
            for author in rec["authors"]:
                self.assertNotIn("\ufffd", author, f"{doi} author carries U+FFFD")

    def test_a_reference_is_printable_latex(self):
        for doi in self.dois:
            text = self.emit.format_reference(self.refs[doi])
            self.assertIn("doi:" + doi, text, "the DOI is not in its own reference")
            self.assertIn(r"\href{https://doi.org/" + doi, text)
            self.assertEqual([c for c in text if ord(c) > 127], [],
                             "an accent reached the .tex unescaped")

    def test_the_numbering_follows_the_corpus(self):
        """One number per source, in the order the corpus first borrows it."""
        seen = []
        for doi in self.dois:
            if doi not in seen:
                seen.append(doi)
        self.assertEqual(seen, self.dois, "an import cites the same DOI twice")


if __name__ == "__main__":
    unittest.main(verbosity=2)