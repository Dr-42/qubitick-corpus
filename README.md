# qubitick_db

The formal corpus as data. `data/corpus/qubitick_source.md` is the corpus: **346**
blocks of pure LaTeX symbols, one English paragraph each — six axioms, 322
definitions and theorems over the strata BT, QB, BO, FR, HD, AT, IT, and 18 method
blocks (kind `M`) stating the standard mathematics a tier leans on, each with the
source's proof and its DOI. It is both the
source and the emitted artifact — ingest reads it, emit must reproduce it byte for
byte, and SQLite is created on demand and thrown away. Git tracks the markdown.

## Files

- `data/corpus/qubitick_source.md` — the corpus. 346 blocks over the strata
  BT, QB, BO, FR, HD, AT, IT, plus six axioms.
- `data/corpus/qubitick_annotations.md` — the English layer, one card per block,
  joined by id. Hand-written; not emitted.
- `data/corpus/qubitick_census.md` — the Category-B census annex, **25** cells.
- `qcorpus/tokenize.py` — every field is an ordered token list. Three kinds:
  `cmd`, `char`, `text`.
- `qcorpus/corpus.py` — block and field boundaries; `parse` and `emit`, plus
  `census_cells` for the annex's ids.
- `qcorpus/store.py` — `ingest` is the only reader of markdown, `emit` the only
  writer.

## Pipeline — one direction

    qubitick_source.md  →  ingest  →  db  →  emit  →  qubitick_source.md

Emit is a fixed point of ingest. `tools/rebuild.py` asserts that and prints the
DAG verdict; it never writes the file, so a disagreement leaves the markdown
intact for inspection.

Edits are made in the database: ingest, change the rows, emit, write the result
back over `qubitick_source.md`. Rebuilding a field's text from `field_token` must
honour both `sp` and `nl`, or every proof collapses onto one line.

## Commands

| command | does |
|---|---|
| `python3 tools/rebuild.py` | ingest the aggregate, assert the fixed point, print the DAG verdict |
| `python3 tools/reemit.py` | asserts emit(db) is the tracked markdown |
| `python3 -m unittest discover -s tests` | round-trip, parity, DAG, pinned counts |
| `python3 tools/census_report.py` | token kinds and the language residue |
| `python3 tools/dep_report.py` | citations, the 18 method blocks, fan-in/out, DAG verdict |
| `python3 tools/dag_ledger.py` | applies the capacity law to the corpus's own citation DAG |
| `python3 tools/check_table.py` | the check-to-id table, and how much of the corpus a check names |
| `cd checks && /home/dsh/genspace/qubitick_formal/venv/bin/python runner.py` | 151 corpus checks |
| `python3 tools/emit_pdf.py` | the corpus as LaTeX, compiled to `build/corpus.pdf` |
| `python3 tools/add_m_proofs.py` | writes the `Proof` of every import through the database (idempotent) |
| `python3 tools/discretise_ranges.py` | rewrites a span citation as the ids it names (idempotent) |
| `python3 tools/doi_resolve.py` | resolves every cited DOI through Crossref into `tools/references.json` |

The checks runner needs the sympy venv of the retired `qubitick_formal`
workspace; the PDF build needs tectonic, which is neither in that venv nor on the
system.

## Building the PDF

`tools/emit_pdf.py` writes `build/corpus.tex` from the database and compiles it
with tectonic: one entry per block, in corpus order, and it reports the page count
it writes. Math does not wrap, so each display is broken at its own top-level
operators — and the measure is not guessed, it is measured. A first pass typesets
every candidate segment with `\settowidth` and reports its width; the second packs
lines from those widths. That pass is cached in `build/widths.json` and re-measured
only for segments it has not seen, so a second run of an unchanged corpus is quick.
A citation in a proof is a link to the entry it names.

A proof is set in two columns. The derivation runs in a 326pt column and the
citations it rests on sit in a 140pt block on the right — 29% of the 476pt measure,
with the block's right edge on the margin, so a proof reads as a derivation with a
citation rail beside it. The rows are top-aligned per row, the citation block is set
in `\scriptsize` and packed to its own width, and the closing `\blacksquare` ends the
derivation in the left column rather than closing the citation.

There is no system TeX and no `/nix` on this machine. tectonic comes from a nix
store that `tools/tectonic.sh` mounts at `/nix` with proot; the store lives at
`/home/dsh/genspace/.nixstore` (about 800 MB, outside the repo). To rebuild it,
copy the closure out of a store that has the packages:

    python3 tools/tectonic_store.py \
        --from /home/dsh/nix-store/.nix-portable/nix/store \
        --to   /home/dsh/genspace/.nixstore/.nix-portable/nix/store \
        tectonic-wrapped-0.17.0 poppler-utils-24.02.0

`pdftoppm` and `pdfinfo` come from the same store, for looking at the result.

An import prints a reference, not an opaque string: `tools/references.json` holds
what Crossref answered for its DOI — authors, title, journal or publisher, volume,
pages, year — and the entry sets it in the order mathematics and physics use, with
the DOI last as a link:

    M. H. Stone, *The theory of representations for Boolean algebras*,
    Trans. Amer. Math. Soc. 40 (1936), no. 1, 37–111.
    doi:10.1090/s0002-9947-1936-1501865-8

The same eighteen records are numbered in the order the corpus first borrows them
and listed once more as *References* at the back. A citation that names more than
eight blocks — `T.BO.4.4` names twenty-three — is set as continuation lines inside
its column rather than run past the margin, and `\allowdisplaybreaks` lets a long
display break between rows instead of pushing a blank page.

## Invariants — each enforced by a test

1. `emit(db)` is byte-identical to the tracked aggregate.
2. No duplicate block ids.
3. `field` has no text column: tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The English residue inside `\text{...}` is pinned; adding English fails.
6. The annotation debt is pinned at zero, so an unannotated block fails.
7. Every check names the id it verifies, and every id it names is one the corpus
   or the annex defines.

Pinned counts live in `tests/test_store.py`: 1774 internal citation rows, 0 tag
rows, 997 vocabulary tokens. Change them deliberately, with the corpus. A citation
names its members one at a time — no span literal survives, and a test refuses one:
a span expands against reading order, so a block inserted inside it would join the
citation with no diff to show for it. A row cites what the row uses: `T.BO.4.4`
closes on the theorem per conjunct of Ψ, and the imports those theorems are proved
from are cited by those theorems, not by the summary above them.

## Checks name the id they verify

`check(name, fn, blocks=[...])` binds a checker to the blocks and census cells it
verifies. The name has always been written as `<id> [what it verifies]`; `blocks`
is what makes the id a link rather than a convention, so renaming a block fails
the suite instead of leaving a checker that passes while pointing at nothing.
An import is checked twice: `checks/03_methods.py` holds that it states what
standard mathematics states, and `checks/04_import_proofs.py` re-runs the step each
row of its proof makes.

`tests/test_checkers.py` reads every registration out of the checker sources with
`ast` — the checker modules need numpy and sympy, this suite does not — and
asserts each check names at least one id and that every named id exists.
`tools/check_table.py` prints the table and the coverage.

## The `text` kind

`\text{...}` is the only place language lives, and it holds block ids only: no
English, no judgement tags, and one id per `\text{}` — `[\text{T.BO.0.8},
\text{T.BO.0.9}, ...]` rather than a span. A borrowed method is a block of its own — kind `M`,
with a `DOI` — so `[M.BT.3.1]` is a real edge in the DAG rather than a label. The
kind can be narrowed to ids and removed.

An import carries a `Proof:` like any theorem, and the reading order constrains
what it may say: an M block reads before the definitions and theorems of its tier,
so its proof can cite only the axioms, the blocks of earlier strata and tiers, an
earlier import — and itself, which is how the source's own step is recorded
(`dag.py` marks a citation forward only when the target reads later, and skips a
self edge in the topological walk). A proof that needs the tier's definitions
cannot be written here, which is the price of importing the method ahead of them.

## Traps that have cost time

- Backslash mangling comes from escaping layers. Use `r"..."` for LaTeX patterns
  and verify the merged output rather than trusting the write.
- The block header regex must allow `]` inside symbol lists; a version that
  stopped at the first `]` silently ate two blocks.
- Several checkers verify arithmetic symbolically and never read the corpus text,
  so a defect in a block's sentence can pass the whole suite; `blocks` ties the
  checker to the id, not to the sentence.
- `\Sigma^2 = 3E_0 - 2\Sigma` with its two invariant sign patterns is stated in
  both `T.BO.3.1` and `T.FR.3.1`. Left by decision; single-source it if the two
  ever disagree.
- Annotation prose has twice flattened a conditional into a flat assertion
  (`T.BO.3.4`'s mass implication, `T.HD.7.3`'s action). Both were caught before the
  corpus took them; re-scan every card for an implication written as an equality.
- `awk`/`sed` range patterns aimed at annotation cards run to end of file: there
  are no `---` separators between cards. Read by line numbers.
- The PDF is set by tectonic, not by a browser: math does not wrap, so a field
  has to be broken at its own operators, and a KaTeX renderer cannot do that.