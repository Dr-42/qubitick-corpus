# qubitick_db

The formal corpus as a database, with markdown as the tracked artifact.

## Shape

- `data/corpus/*.md` — the tracked truth: corpus, census, annotations.
- `qcorpus/tokenize.py` — the corpus is pure symbols; every field is an ordered
  token list. Three kinds: `cmd`, `char`, `text`.
- `qcorpus/corpus.py` — block and field boundaries; `parse` and `emit`.
- `tools/vocab_report.py` — vocabulary, kind census, and the language inventory.

The database is renewable: it holds the blocks, the tokens and the checks, and
emits canonical markdown. Git tracks the markdown only.

## The `text` kind

`\text{...}` is the only place language lives. Most of it is block ids and
judgement tags (LA, AN, AL, CM, GT, DG), which are labels rather than prose.
The goal is to drive the remaining English to zero, at which point the kind can
be restricted to ids and tags and eventually removed.

## Tests

    python3 -m unittest discover -s tests -v

Round-trip parity between markdown and tokens, and an emit/parse fixed point.
Keep these green while the database is introduced.

## Where to look

`DIRECTION.md` is the compass: pipeline, invariants, state, next steps, and the
traps already encountered. Read it after any context loss before touching files.
