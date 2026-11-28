# Census — era-2 Levels 5 (Atomic) and 6 (Isotopic)

*Produced by running `make_era2_summary.py` (this file and summary_at_it.md are its two outputs). Every number below is computed over the tier files, not inspected by eye; re-derive with `python3 make_era2_summary.py`. Source root: `/home/dsh/genspace/qubitick_corpus`.*

## Headline

| level | tier files | `###` tag headings | carry a statement body | carry none | units written |
| --- | --- | --- | --- | --- | --- |
| 5 · Atomic | 14 | 77 = 63 `AT.n` + 14 `A.n` | 77 | 0 | 77 |
| 6 · Isotopic | 26 | 94 = 94 `IT.n` | 94 | 0 | 94 |
| **total** | **40** | **171** | **171** | **0** | **171** |

Re-derived raw-file heading counts: Part 5 = 63 `AT.n` + 14 `A.n`; Part 6 = 94 `IT.n`.

## Statement bodies

- Explicit statement markers found (whole tier series): `**Thm.**` 171 · `**Def.**` 0 · `**Cor.**` 0.
- Stage markers found alongside them: `**Req.**` 171 · `**Pf.**` 171 · `**Phys.**` 171 — i.e. every tag block carries the full canon anatomy, and only the `**Thm.**` segment is written to the summary.
- Corollary headings (`### Cor TAG …`): 0. Blocks that fell back to pre-`Req.` text with no explicit statement marker: 0.
- **Headings with no statement body: 0.** No tag name can be listed, because there is none: all 171 headings carry a non-empty `**Thm.**` segment. Nothing is silently dropped, and no tag is a stub.
- Tag numbering is gap-free: A.1–A.14: 14 units, no gap · AT.1–AT.63: 63 units, no gap · IT.1–IT.94: 94 units, no gap.
- Declared-vs-emitted agreement: 39 of 40 tier files carry a `**Tags.**` range row in their header, and every one of them matches the heading span actually emitted; exceptions: Part6_Isotopic_era_TierIT13.md (carries no `**Tags.**` row).

## Per-file census

| part | tier file | tier | tags | headings | units written | no body |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | `Part5_Atomic_era_TierA1.md` | A.1 | A.1, A.2, A.3, A.4, A.5, A.6, A.7, A.8 | 8 | 8 | 0 |
| 5 | `Part5_Atomic_era_TierA2.md` | A.2 | A.9, A.10, A.11, A.12, A.13, A.14 | 6 | 6 | 0 |
| 5 | `Part5_Atomic_era_TierAT1.md` | AT.1 | AT.1, AT.2, AT.3, AT.4, AT.5, AT.6, AT.7, AT.8 | 8 | 8 | 0 |
| 5 | `Part5_Atomic_era_TierAT2.md` | AT.2 | AT.9, AT.10, AT.11, AT.12, AT.13, AT.14, AT.15 | 7 | 7 | 0 |
| 5 | `Part5_Atomic_era_TierAT3.md` | AT.3 | AT.16, AT.17, AT.18, AT.19, AT.20 | 5 | 5 | 0 |
| 5 | `Part5_Atomic_era_TierAT4.md` | AT.4 | AT.21, AT.22, AT.23, AT.24, AT.25, AT.26, AT.27, AT.28 | 8 | 8 | 0 |
| 5 | `Part5_Atomic_era_TierAT5.md` | AT.5 | AT.29, AT.30, AT.31, AT.32, AT.33, AT.34, AT.35, AT.36, AT.37, AT.38 | 10 | 10 | 0 |
| 5 | `Part5_Atomic_era_TierAT6.md` | AT.6 | AT.39, AT.40 | 2 | 2 | 0 |
| 5 | `Part5_Atomic_era_TierAT7.md` | AT.7 | AT.41, AT.42, AT.43, AT.44, AT.45 | 5 | 5 | 0 |
| 5 | `Part5_Atomic_era_TierAT8.md` | AT.8 | AT.46, AT.47, AT.48, AT.49 | 4 | 4 | 0 |
| 5 | `Part5_Atomic_era_TierAT9.md` | AT.9 | AT.50, AT.51, AT.52, AT.53, AT.54, AT.55 | 6 | 6 | 0 |
| 5 | `Part5_Atomic_era_TierAT10.md` | AT.10 | AT.56, AT.57, AT.58 | 3 | 3 | 0 |
| 5 | `Part5_Atomic_era_TierAT11.md` | AT.11 | AT.59, AT.60, AT.61, AT.62 | 4 | 4 | 0 |
| 5 | `Part5_Atomic_era_TierAT12.md` | AT.12 | AT.63 | 1 | 1 | 0 |
| 6 | `Part6_Isotopic_era_TierIT1.md` | IT.1 | IT.1, IT.2, IT.3, IT.4, IT.5 | 5 | 5 | 0 |
| 6 | `Part6_Isotopic_era_TierIT2.md` | IT.2 | IT.6, IT.7, IT.8 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT3.md` | IT.3 | IT.9, IT.10, IT.11 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT4.md` | IT.4 | IT.12, IT.13, IT.14, IT.15 | 4 | 4 | 0 |
| 6 | `Part6_Isotopic_era_TierIT5.md` | IT.5 | IT.16, IT.17, IT.18 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT6.md` | IT.6 | IT.19, IT.20, IT.21 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT7.md` | IT.7 | IT.22, IT.23, IT.24 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT8.md` | IT.8 | IT.25, IT.26, IT.27 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT9.md` | IT.9 | IT.28, IT.29, IT.30 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT10.md` | IT.10 | IT.31, IT.32, IT.33 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT11.md` | IT.11 | IT.34, IT.35, IT.36 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT12.md` | IT.12 | IT.37, IT.38, IT.39 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT13.md` | IT.13 | IT.40, IT.41, IT.42 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT14.md` | IT.14 | IT.43, IT.44, IT.45 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT15.md` | IT.15 | IT.46, IT.47, IT.48 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT16.md` | IT.16 | IT.49, IT.50, IT.51, IT.52, IT.53, IT.54 | 6 | 6 | 0 |
| 6 | `Part6_Isotopic_era_TierIT17.md` | IT.17 | IT.55, IT.56, IT.57 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT18.md` | IT.18 | IT.58, IT.59, IT.60 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT19.md` | IT.19 | IT.61, IT.62, IT.63 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT20.md` | IT.20 | IT.64, IT.65, IT.66 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT21.md` | IT.21 | IT.67, IT.68, IT.69, IT.70 | 4 | 4 | 0 |
| 6 | `Part6_Isotopic_era_TierIT22.md` | IT.22 | IT.71, IT.72, IT.73, IT.74, IT.75, IT.76, IT.77, IT.78 | 8 | 8 | 0 |
| 6 | `Part6_Isotopic_era_TierIT23.md` | IT.23 | IT.79, IT.80, IT.81, IT.82, IT.83 | 5 | 5 | 0 |
| 6 | `Part6_Isotopic_era_TierIT24.md` | IT.24 | IT.84, IT.85, IT.86, IT.87, IT.88 | 5 | 5 | 0 |
| 6 | `Part6_Isotopic_era_TierIT25.md` | IT.25 | IT.89, IT.90, IT.91 | 3 | 3 | 0 |
| 6 | `Part6_Isotopic_era_TierIT26.md` | IT.26 | IT.92, IT.93, IT.94 | 3 | 3 | 0 |

## How the 14 level-local `A.n` units are represented

- They are written in the summary under their own `##` heading — `## Part 5 · level-local block — A.1–A.14 (Part 5's own axioms and conventions, ¬era-1 A1–A9)`. It is placed under the Part 5 heading **before** the `AT.1`–`AT.63` sequence, in tier order (`Part5_Atomic_era_TierA1.md` A.1–A.8, then `TierA2.md` A.9–A.14) and tag order. The block note in the summary states what the level README states: these are the two session-1 working drafts, kept for provenance and superseded by the `TierAT1` sequence.
- They cannot be confused with era-1's `A1`–`A9`: era-2 tags are dotted (`A.1`), era-1's are not (`A1`), and era-1's heading form matches not one of them (0 matches over all 171 headings), so the era-1 recipe would have written nothing at all.
- Textual overlap with the `AT` series, measured body by body: **13 of 14** `A.n` bodies are byte-identical to their `AT.n` twin. The exceptions, as `…from…` → `…to…` with newlines rendered `⏎`:
  - `A.8` vs `AT.8`: 2 of 29 statement lines differ — `increment [D0.7], so A.4/A.5 live here}\\⏎\t` → `increment [D0.7], so AT.4/AT.5 live here}\\⏎\`; `ement [D0.7], so A.4/A.5 live here}\\⏎\text{` → `ment [D0.7], so AT.4/AT.5 live here}\\⏎\text{`
  The changed characters are the tag rename inside the statement body, not the mathematics.
- Counterpart coverage: 14 of 14 `A.n` tags have an `AT.n` twin; the 49 `AT` tags with no `A.n` counterpart are `AT.15`–`AT.63` (49 tags).

## Recipe divergences from era 1 (`era1/canon/make_summary.py` + `corpus_lib.py`)

1. **New heading pattern.** Era 1's `HEAD_RE` matches `FT`/`Def-H`/`Def-BM`/`BM`/`CT`/`EW`/`EM`/`Def-EM`/`L0`–`L5` tags; era 2's tags are `AT.n`, `IT.n`, `A.n`. Run against all 171 era-2 headings it matches **0** — the era-1 recipe would have produced an empty summary. Replaced by `HEAD_RE` (all three families, plus the optional `Cor ` prefix). Forced by: every one of the 40 tier files.
2. **No paragraph declarations, no corollary pick-up.** Era 1 mined Part 1's `**A1.**`-style paragraphs and picked corollaries out of the blocks (`COR_RE`). Era-2 tiers have 0 paragraph-declaration matches and 0 `**Cor …**` matches, and 0 `### Cor …` headings. Those branches are dropped rather than carried dead.
3. **Corollary tags live inside the AT/IT numbering.** Era 2 does not use a separate corollary tag space: `IT.5` is the calibration-consequence clause of the Measurement Theorem, not a corollary of it. The era-1 `kind_of()` axiom/convention/definition/calibration classification has no era-2 analogue (no `D`/`C`/`P` prefixes in the tier series), so every unit is a statement unit and the era-1 `**Def.**`-only branches are unused.
4. **Statement filtering kept intact.** `SEG_RE` / `_classify()` are the era-1 code verbatim: `Thm`/`Def`/`Cor` accumulate, `Req` is recognised and discarded, everything else (`Pf`, `Phys`, `Rmk`, `Status`, `Locus`, `Machine`, `Mandate`, `Discovery`, `Pattern`, `Empty`, `Open`, `No …`) stops accumulation. `_fallback_statement()` is kept but never fires.
5. **Output prelude replaced.** Era 1 emitted Part 1 §0.2a/§0.3 (postulate policy), the `§Cal-2`/`§Cal-F`/`§Cal-BM` registries and the `HistLog.md` §II open ledger. Era 2 has no `HistLog`, and the corresponding registers are tier-local h2 sections — `§Cal` in 2 Part-5 / 22 Part-6 files, `§Open` in 7 / 22. They are registers, not statements, so they stay out; the level's open/closed status is instead read from the level README's own `**Status:` paragraph and quoted verbatim (cut at the sentence that states the `§Cal` condition, long parentheticals elided with `…`).
6. **Part headings are derived, not tabulated.** Era 1 used a fixed `PART_HEAD` dict of prose; era 2's two part headings are one-line characterisations read off the level README tier indexes and the tiers' own `**Tier.**` header lines.
7. **One emitted marker kept.** As in era 1, the `**Thm.**` marker itself stays in the emitted text (era-1 `Summary.md` renders `### CT0.9 — …` followed by `**Thm.** $…$`); only the `**Req.**`/`**Pf.**`/`**Phys.**` segments are cut.

## Level status lines quoted in the summary

Quoted from each level README's own `**Status:` paragraph, cut at the sentence that states the `§Cal` register condition (long parentheticals elided with `…`).

- **Part 5.** **Status: CLOSED at AT.63 (Tier AT.12, session 8).** The level's record is closed: twelve tiers, 63 tags, no structural open row at closure. **NOT promoted into the frozen canon** — promotion is an Era-2-closure act (after Levels 6–7) [AT.63(4)]. Nothing was adopted, no declaration issued, §Cal-AT stayed empty through closure, and no clause of Parts 1–4 was modified or retracted.
- **Part 6.** **Status: OPENED at session 9 — discovery-phase working level. NOT frozen canon.** Nothing here is adopted as frozen canon; §Cal-IT is a VALUE-FREE act register (Tiers IT.17 + IT.20: … — no calibration value issued), and no clause of Parts 1–4 or of Level 5's **closed** record [AT.63(2)] is modified, retracted or renumbered.

## Tier files read

- Part 5 (14 files): `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierA1.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierA2.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT1.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT2.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT3.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT4.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT5.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT6.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT7.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT8.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT9.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT10.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT11.md`, `/home/dsh/genspace/qubitick_corpus/era2/level5_atomic/tiers/Part5_Atomic_era_TierAT12.md`
- Part 6 (26 files): `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT1.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT2.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT3.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT4.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT5.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT6.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT7.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT8.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT9.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT10.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT11.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT12.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT13.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT14.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT15.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT16.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT17.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT18.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT19.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT20.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT21.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT22.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT23.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT24.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT25.md`, `/home/dsh/genspace/qubitick_corpus/era2/level6_isotopic/tiers/Part6_Isotopic_era_TierIT26.md`

