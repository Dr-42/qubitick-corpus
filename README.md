# qubitick_db

The formal corpus as data. `data/corpus/qubitick_source.md` is the primary
artifact: 325 blocks of pure LaTeX symbols, one English paragraph each. SQLite is
created on demand from the markdown, used, and thrown away; git tracks the
markdown.

## Shape

- `data/corpus/qubitick_source.md` — the corpus itself, emitted, never hand-edited.
- `data/corpus/parts/*.md` — the same blocks in two hand-editable files; ingest
  reads these. They carry byte-identical duplicates, which ingest drops.
- `data/corpus/qubitick_annotations.md` — the English layer, hand-written and
  joined to blocks by id.
- `qcorpus/tokenize.py` — every field is an ordered token list. Three kinds:
  `cmd`, `char`, `text`.
- `qcorpus/corpus.py` — block and field boundaries; `parse` and `render`.
- `tools/vocab_report.py` — vocabulary, kind census, and the language inventory.

## Pipeline — one direction

    data/corpus/parts/*.md  →  ingest  →  db  →  emit  →  qubitick_source.md

Edits are made in the database: ingest, change the rows, then emit. Two
consequences worth knowing before touching content:

- Emit output must be split back into the parts by hand, and the split is not a
  clean function of the database, because the parts carry nine byte-identical
  duplicate blocks that ingest de-duplicates. Rewrite only the touched blocks and
  check the copy count.
- Rebuilding a field's text from `field_token` must honour both `sp` and `nl`, or
  every proof collapses onto one line. Assert `emit(db)` equals the tracked file
  before editing anything.

## Commands

| command | does |
|---|---|
| `python3 tools/rebuild.py` | parts → db → aggregate; prints the DAG verdict |
| `python3 tools/reemit.py` | asserts emit(db) is the tracked markdown |
| `python3 -m unittest discover -s tests` | round-trip, parity, DAG, pinned counts |
| `python3 tools/census_report.py` | token kinds and the language residue |
| `python3 tools/dep_report.py` | citations, tags, fan-in/out, DAG verdict |
| `python3 tools/track_collisions.py` | regenerates `COLLISIONS.md` |
| `cd checks && /home/dsh/genspace/qubitick_formal/venv/bin/python runner.py` | 116 corpus checks |

## Invariants — each enforced by a test

1. `emit(db)` is byte-identical to the tracked aggregate.
2. No duplicate block ids in the aggregate.
3. `field` has no text column: tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The English residue inside `\text{...}` is pinned; adding English fails.
6. The annotation debt is pinned at zero, so an unannotated block fails.

Pinned counts live in `tests/test_store.py`: 1178 internal citation rows, 540
tag rows, 995 vocabulary tokens. Change them deliberately, with the corpus.

## The `text` kind

`\text{...}` is the only place language lives. Most of it is block ids and
judgement tags (LA, AN, AL, CM, GT, DG), which are labels rather than prose. The
goal is to drive the remaining English to zero, at which point the kind can be
restricted to ids and tags and eventually removed.

## Traps that have cost time

- Parts hold byte-identical duplicates; a pattern edit must replace every copy.
- Backslash mangling comes from escaping layers. Use `r"..."` for LaTeX patterns
  and verify the merged output rather than trusting the write.
- The block header regex must allow `]` inside symbol lists; a version that
  stopped at the first `]` silently ate two blocks.
- Several checkers verify arithmetic symbolically and never read the corpus text,
  so a defect in a block's sentence can pass 116/116.
- `awk`/`sed` range patterns aimed at annotation cards run to end of file: there
  are no `---` separators between cards. Read by line numbers.