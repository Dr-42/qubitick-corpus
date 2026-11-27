# HANDOFF

You are continuing work on **the qubitick formal corpus**: a pure-LaTeX corpus of
axioms, definitions and theorems for a discrete model of physics that starts from
an informational base and climbs strata (Bitic → Qubitic → Bosonic → Fermionic →
Hadronic → Atomic → Isotopic → …). Your job is to annotate it, keep the build
green, and extend its checks.

**Workspace: `/home/dsh/genspace/qubitick_db`** (git repo). Read `DIRECTION.md`
there before touching anything — it carries the state, the invariants and the
traps. This document is the cold-start version of that.

Everything is under `/home/dsh/genspace`; the retired predecessor
`qubitick_formal` holds a 261-block snapshot and a sympy venv at
`qubitick_formal/venv/bin/python` (use it for the corpus checks).

## The shape of the thing

The corpus is 325 blocks. Each is raw LaTeX and nothing else:

```
T.AT.5.2 [E_\mu,B^\mu,u^\mu(s),w]
Stmt: \Bigl( E_\mu u^\mu = B^\mu u_\mu = 0 \wedge ...
Proof:
\[\begin{aligned} ... && [\text{D.AT.5.1}, \text{LA}] \\ ... \end{aligned}\]
```

A block has `Stmt`/`Proof` (theorem) or `Type`/`Sema` (definition); axioms carry
`Stmt` only. Citations are `\text{...}` spans closing each aligned row: either a
block id (an internal edge) or a judgement tag such as `LA`, `AN`, `GT`, `SC`
(an external method). Tags are described in `qcorpus/tags.py`.

The only English in the corpus is **one paragraph per block**, kept separately in
`data/corpus/qubitick_annotations.md` and joined to blocks by id, plus the block's
**name**. Inside the LaTeX, language lives only in `\text{...}`, and the residue
there is pinned by a test and meant to shrink to zero.

## Data flow — one direction, no exceptions

```
data/corpus/parts/*.md      (hand-edited)
        │  ingest
        ▼
     sqlite (in memory or build/corpus.db)
        │  emit
        ▼
data/corpus/qubitick_source.md   ← GENERATED. NEVER HAND-EDIT.
```

`data/corpus/qubitick_annotations.md` is hand-written and joined by id.

| command | does |
|---|---|
| `python3 tools/rebuild.py` | parts → db → aggregate, prints the DAG verdict |
| `python3 tools/reemit.py` | asserts emit == aggregate, prints a diff if not |
| `python3 -m unittest discover -s tests` | 18 tests: round-trip, parity, DAG, pins |
| `python3 tools/census_report.py` | token kinds, the language residue |
| `python3 tools/dep_report.py` | citations, tags, fan-in/out, DAG verdict |
| `python3 tools/track_collisions.py` | regenerates `COLLISIONS.md` |
| `cd checks && /home/dsh/genspace/qubitick_formal/venv/bin/python runner.py` | 116 corpus checks |

After any change: **rebuild → tests → commit.**

## Invariants — each enforced by a test; do not weaken them

1. `emit(db)` is byte-identical to the tracked aggregate.
2. No duplicate block ids in the aggregate.
3. `field` has no text column — tokens are the only field storage.
4. DAG: 0 dangling citations, 0 forward references, acyclic.
5. The English residue inside `\text{...}` is pinned; adding English fails.
6. The annotation debt is pinned; it can only shrink.

## Your task, in order

1. **Wire `checks/` to the database.** The 116 checks name blocks in their own
   id strings but nothing enforces that link, so a renamed block would rot them
   silently. The intended shape is a `checker` table next to `block`.
2. **Reconcile 17 annotation headers** whose symbol lists have drifted from the
   blocks (HD and FR only; AT and IT are exact). Two are wrong names, not drift:
   `T.HD.5.2` says `Q_{\mathrm{c}}` for `Q_{\mathrm{corr}}`, and `T.HD.14.3` says
   `\sigma_{\mathrm{mat}}` for `\sigma_{\mathrm{ann}}`.
3. **Resolve `T.BO.0.8–4.3`** — range-shaped, cited by `T.BO.4.4`, but it carries
   no expansion and so contributes no DAG edge.
4. Then the open threads listed in `COLLISIONS.md` section 5.

**Open corpus defects the checks found** (all reported, none silently fixed):

- `T.AT.6.1` writes its commutant as `{X : [X, W_i] = 0} = span{Π_R, Π_V}`. With
  `W_i = σ_i/2 ⊗ I` that commutant is `I ⊗ M_2(C)`, four-dimensional — which is
  what `T.AT.10.2` correctly states for the same generators. The two-dimensional
  claim is true for the doubled action `W_i ⊗ I + I ⊗ W_i`, whose image is the
  twirl's.
- `T.AT.11.1`'s `Σ W_i² = 2Π_R` likewise requires the diagonal generators; with
  the single-factor ones the sum is `¾E_0`. `T.IT.5.1`'s `[Σ, W_i] = 0` is a third
  instance.
- `D.AT.1.1` defines `ΔE_{n→m} := E_m − E_n`, but `T.AT.1.1` asserts the magnitude
  `ε²m_r(1/m² − 1/n²) > 0` and its 5/27 ratio both use `|E_m − E_n|`.
- `T.IT.4.2` quotes `Δ(γ) = 27/4 (2 − γ²)` for the cubic `2x³ − 3x − γ`; that is
  the discriminant of the *monic* cubic. As written it is `108(2 − γ²)`, larger by
  `2⁴`. The sign criterion is unaffected.
- `T.AT.5.1`'s parity split needs `η⁰η⁰ = +1` (mostly-minus), while `T.AT.5.2`
  needs `η_{μν}u^μu^ν = −1` for timelike `u` (mostly-plus). The strata mix the two
  conventions.

## How to annotate — the part that matters most

Format, exactly:

```markdown
**D.BT.0.1** $\leftrightarrow$ — **Equivalence** · Phys.

The equivalence holds where two events agree: the complement of their symmetric
difference.
```

- **One or two sentences.** Describe what the block says, in words.
- **Never restate a formula** — it is already above you.
- **No forward references** to other blocks or later results.
- **Preserve conditionals.** If the block is `A ⟹ B`, the prose keeps the
  antecedent. Two prior slips flattened implications into flat assertions and the
  author caught both; a block whose content is `D_S ∈ {0,2,4} ⟺ mδ_v ∈ πℤ` is
  about the *iff*, not about the form of `D_S`.
- **No hedging.** No "we assume", "it may be", "arguably", "essentially". The
  corpus asserts; the prose asserts. If the corpus conditions on something, say
  what it conditions on and stop.
- **British English.**
- **`Phys.`** for a mechanism, an observable, or a claim staked against nature;
  **`Math.`** for an identity, or existence/uniqueness over the abstract
  structure. The axioms set the pattern: Realm/Registration/Realisation are
  `Phys.`, Capacity/Counting/Completion are `Math.`.

## Traps that have already cost time

- **Parts contain byte-identical duplicate blocks.** A pattern edit must replace
  *every* copy; which copy survives is a parser detail. Editing one does nothing.
- **Backslash mangling** comes from escaping layers (Python literal, heredoc,
  JSON). Use `r"..."` for LaTeX patterns, and verify by re-reading the merged
  output rather than trusting the write.
- **The block header regex must allow `]` inside symbol lists** — a header like
  `[... \mathfrak{m}_{[2]} ...]` is why the capture runs to the last `]`. When it
  did not, two blocks were silently absorbed into their predecessor; the
  repeated-field-name constraint is what caught it.
- **`T.BO.1.11` is a systematic mis-transcription of `T.BO.4.1`.** Two independent
  parts made the same slip.
- **Long display math clips** in rendered output. Chunk at top-level `\wedge`;
  never chunk a `Proof`, those are aligned environments already.
- `pdfinfo`/`pdftoppm` are absent; `chromium --headless=new --single-process` with
  `TMPDIR` inside the workspace is what works. The PDF route is parked — don't
  spend time there unless asked.

## Style with the author

He says he is "a random dude" who builds things; he rewards blunt, specific
engagement and corrects fast, and expects corrections absorbed rather than
defended. He does not want hedging. He owns the English quality of the
annotations — your job is to propose, his is to finalise.

Report findings as findings: if a block looks wrong, or a citation points at
something that does not exist, or two blocks say the same thing, say so with the
evidence and let him decide. Do not silently "fix" content; repairs to the corpus
text are his call. Repairs to structure (citations, duplicates, ordering) you may
propose and, once agreed, apply.

When you change something, say what changed and how it was verified — a number, a
test, a query — not just that it is done.