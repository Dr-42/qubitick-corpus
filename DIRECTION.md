# DIRECTION

Read this first after any context compaction. It says what this workspace is, what
must not be violated, and what to do next. Numbers here can go stale: the
commands under **State** recompute them, and the commands win.

## What this is

`qubitick_db` is the formal corpus as data. The corpus is pure LaTeX symbols —
axioms, definitions, theorems — with one English `Phys.` or `Math.` paragraph per
block and nothing else. Markdown is the git-tracked artifact; SQLite is renewable
from it at any time.

## Pipeline — one direction only

```
data/corpus/parts/*.md   →  ingest  →  db  →  emit  →  data/corpus/qubitick_source.md
       (hand-edited)              (in memory)              (generated, never edited)
data/corpus/qubitick_annotations.md  (hand-written, joined by block id)
```

| command | does |
|---|---|
| `python3 tools/rebuild.py` | parts → db → aggregate; prints the DAG verdict |
| `python3 tools/reemit.py` | checks emit(db) == aggregate, prints a diff when not |
| `python3 -m unittest discover -s tests` | 18 tests: round-trip, parity, DAG, pins |
| `python3 tools/census_report.py` | token kinds and the language residue |
| `python3 tools/dep_report.py` | citations, tags, fan-in/out, DAG verdict |
| `python3 tools/track_collisions.py` | regenerates `COLLISIONS.md` |
| `cd checks && venv runner.py` | the 71 corpus checks (needs the sympy venv) |

## Invariants — each is enforced by a test, do not weaken them

1. `emit(db)` is **byte-identical** to the tracked aggregate.
2. No duplicate block ids in the aggregate.
3. `field` has no text column: tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The language residue is **pinned**; adding English fails the suite.
6. The annotation debt is pinned; it can only shrink.

## Rules of work

- **Never edit `data/corpus/qubitick_source.md`.** It is generated. Edit a part,
  then rebuild.
- **When editing a part, replace every copy of a pattern.** The parts contain
  byte-identical duplicates, and which copy survives is a parser detail.
- **Use `r"..."` for LaTeX patterns.** Backslash-escaping layers (Python literal,
  heredoc, JSON) caused every mangling incident so far.
- Corpus conventions: pure symbols, no connective prose (no "hence", "so",
  "if ... then"), one `Phys.` or `Math.` per block, British English.
- After any change: rebuild → tests → commit.

## Annotation format

```markdown
**D.BT.0.1** $\leftrightarrow$ — **Equivalence** · Phys.

One or two sentences. Symbols in $...$. No formulas restated, no forward
references, no hedging.
```

Axioms keep the older shape `**A.1 — Realm** · Phys.` — left as is by decision.
`Phys.` for mechanism, observable or a claim against nature; `Math.` for
identities and existence/uniqueness over the abstract structure.

## State — recompute rather than trust

- 325 blocks: 6 axioms, 92 definitions, 163+ theorems, three parts of work.
- Strata present: BT (41), QB (45), BO (47), FR (50), HD (72), AT (39), IT (25).
- Citations: 1177 internal over 204 citing blocks, 248 distinct targets;
  540 external tag rows over 18 labels, all described in `qcorpus/tags.py`.
- Annotations: **325 named, 0 outstanding.** Every block carries a name, a field
  kind and a paragraph; the debt pin in `tests/test_store.py` is at 0.
- `checks/`: **116/116 pass** and they reach every stratum. `60_at.py` (27) and
  `70_it.py` (18) cover all 64 AT/IT blocks; every block id is named by at least
  one check, definitions included. `runner.py` exposes `corpus_generators()`
  (builds `E_0, \Sigma, W_i, J_i, K_i` as `D.QB.0.2` defines them) and `60_at.py`
  exposes `bt_capacity()`, which derives the tick ledger and the capacity from
  `T.BT.0.4 → D.BT.1.2 → T.BT.1.2` and `D.BT.3.5 → T.BT.3.2` rather than
  restating them.

## Next

1. **Wire `checks/` to the db** so each block carries its own verification
   (`checker` table, not yet created). The checks currently record only a name,
   not a block id, so that link is by convention and could rot.
2. **17 annotation headers list the wrong symbols** (HD and FR only; AT and IT
   are exact). Most are drift, some are wrong names — `T.HD.5.2` says
   `Q_{\mathrm{c}}` where the block declares `Q_{\mathrm{corr}}`. Harmless to the
   build, since the header's symbol list is documentary, but it misdescribes.
3. **Resolve `T.BO.0.8–4.3`** (cited by T.BO.4.4): range-shaped but carries no
   expansion, so it contributes no DAG edge.
4. **`COLLISIONS.md` section 5** holds six open threads needing decisions, chief
   among them stating `[M:Q] = C_q` explicitly.
5. **PDF is parked.** `tectonic` needs GLIBC 2.38 (system has older). The
   chromium + KaTeX path works (`tools/emit_pdf.py`) but the user found the fonts
   ugly. Do not spend time here without being asked.

## Things that have already bitten us

- A header regex that stopped at the first `]` silently ate two blocks whose
  symbol lists contained `\mathfrak{m}_{[2]}`. Caught by the repeated-field-name
  constraint.
- Editing one copy of a duplicated block in a part does nothing; the parser keeps
  the last copy.
- `latex_look`/KaTeX render fine, but long display math gets clipped unless it is
  chunked at top-level `\wedge` — proofs are exempt, they are already aligned.
- `T.BO.1.11` appears twice as a mis-transcription of `T.BO.4.1`. Two independent
  parts made the same slip, so treat it as systematic.