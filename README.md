# qubitick_db

The formal corpus as data. `data/corpus/qubitick_source.md` is the corpus: **346**
blocks of pure LaTeX symbols, one English paragraph each — six axioms, 322
definitions and theorems over the strata BT, QB, BO, FR, HD, AT, IT, and 18 method
blocks (kind `M`) stating the standard mathematics a tier leans on. It is both the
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
| `cd checks && /home/dsh/genspace/qubitick_formal/venv/bin/python runner.py` | 136 corpus checks |

The checks runner needs the sympy venv of the retired `qubitick_formal`
workspace; nothing else does.

## Invariants — each enforced by a test

1. `emit(db)` is byte-identical to the tracked aggregate.
2. No duplicate block ids.
3. `field` has no text column: tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The English residue inside `\text{...}` is pinned; adding English fails.
6. The annotation debt is pinned at zero, so an unannotated block fails.
7. Every check names the id it verifies, and every id it names is one the corpus
   or the annex defines.

Pinned counts live in `tests/test_store.py`: 1736 internal citation rows, 0 tag
rows, 996 vocabulary tokens. Change them deliberately, with the corpus.

## Checks name the id they verify

`check(name, fn, blocks=[...])` binds a checker to the blocks and census cells it
verifies. The name has always been written as `<id> [what it verifies]`; `blocks`
is what makes the id a link rather than a convention, so renaming a block fails
the suite instead of leaving a checker that passes while pointing at nothing.
`tests/test_checkers.py` reads every registration out of the checker sources with
`ast` — the checker modules need numpy and sympy, this suite does not — and
asserts each check names at least one id and that every named id exists.
`tools/check_table.py` prints the table and the coverage.

## The `text` kind

`\text{...}` is the only place language lives, and it holds block ids only: no
English, no judgement tags. A borrowed method is a block of its own — kind `M`,
with a `DOI` — so `[M.BT.3.1]` is a real edge in the DAG rather than a label. The
kind can be narrowed to ids and removed.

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
- `pdftoppm`/`pdfinfo` are absent; `chromium --headless=new --single-process` with
  `TMPDIR` inside the workspace is the route that works, and it writes into
  `build/`, which is not tracked.