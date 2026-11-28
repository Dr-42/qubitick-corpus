# qubitick_db

The formal corpus as data. `data/corpus/qubitick_source.md` is the corpus: 325
blocks of pure LaTeX symbols, one English paragraph each. It is both the source
and the emitted artifact — ingest reads it, emit must reproduce it byte for byte,
and SQLite is created on demand and thrown away. Git tracks the markdown.

## Files

- `data/corpus/qubitick_source.md` — the corpus. 325 blocks over the strata
  BT, QB, BO, FR, HD, AT, IT, plus six axioms.
- `data/corpus/qubitick_annotations.md` — the English layer, one card per block,
  joined by id. Hand-written; not emitted.
- `data/corpus/qubitick_census.md` — the Category-B census annex.
- `qcorpus/tokenize.py` — every field is an ordered token list. Three kinds:
  `cmd`, `char`, `text`.
- `qcorpus/corpus.py` — block and field boundaries; `parse` and `render`.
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
| `cd checks && /home/dsh/genspace/qubitick_formal/venv/bin/python runner.py` | 116 corpus checks |

The checks runner needs the sympy venv of the retired `qubitick_formal`
workspace; nothing else does.

## Invariants — each enforced by a test

1. `emit(db)` is byte-identical to the tracked aggregate.
2. No duplicate block ids.
3. `field` has no text column: tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The English residue inside `\text{...}` is pinned; adding English fails.
6. The annotation debt is pinned at zero, so an unannotated block fails.

Pinned counts live in `tests/test_store.py`: 1736 internal citation rows, 0 tag
rows, 996 vocabulary tokens. Change them deliberately, with the corpus.

## The `text` kind

`\text{...}` is the only place language lives, and it now holds block ids only:
no English, no judgement tags. Every borrowed method is a block of its own (kind
`M`, with a `DOI`), so what used to read `[LA]` reads `[M.BT.3.1]` and is a real
edge in the DAG. The kind can be narrowed to ids and eventually removed.

## Traps that have cost time

- Backslash mangling comes from escaping layers. Use `r"..."` for LaTeX patterns
  and verify the merged output rather than trusting the write.
- The block header regex must allow `]` inside symbol lists; a version that
  stopped at the first `]` silently ate two blocks.
- Several checkers verify arithmetic symbolically and never read the corpus text,
  so a defect in a block's sentence can pass 116/116.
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