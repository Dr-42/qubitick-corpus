# Calibration and Frontier — qubitick v2.0.0

Companion to the frozen corpus. The document's sections must never be conflated: **Section A** lists every
measured or calibrated anchor that sits *outside* the 481-block dependency graph, together with the corpus theorem
that consumes it as an external input; **Section B** lists the derivations explicitly deferred to later versions,
so that v2.0.0 claims nothing it has not derived; **Section C** records the author's complete 16-stratum
architectural program — the proved lineage that v2.0.0 already covers, and the research roadmap the remaining
strata document.

Lineage: v2.0.0 is reserved under DOI
[10.5281/zenodo.24990933](https://zenodo.org/doi/10.5281/zenodo.24990933) (concept DOI
[10.5281/zenodo.23266000](https://zenodo.org/doi/10.5281/zenodo.23266000)); it is the direct successor of
Zenodo v1 ([10.5281/zenodo.23266001](https://zenodo.org/doi/10.5281/zenodo.23266001)), which began at the Qubitic
stratum (QB) without the Bitic axioms `A.1`–`A.6`. v2.0.0 adds the Bitic foundation and carries the corpus to
481 formally proved blocks.

This file is not a corpus block, not a citation target, and not an input to `tools/rebuild.py`. The frozen DAG
(481 blocks, branch commit `27c29ac`) is unchanged by it. The sentinel rule holds throughout: a measured number
never enters a corpus field. None of the numerals recorded in Section A occurs in any field of any of the 481
blocks (the §26 leak scan over all fields returns zero for every anchor below).

---

## Section A — External Calibration Anchors (Sentinel Ledger)

Each row names the anchor, the symbol the corpus declares in its place, the blocks that consume it, and the exact
way the value enters. In every case the corpus carries the *symbol* and the structural relation; the *number* is
supplied by the external analysis scripts (`/home/dsh/genspace/scratch/qubitick_tmp/particle/`,
`/home/dsh/genspace/scratch/`).

| anchor | value | corpus slot | consumer blocks | how the value enters |
|---|---|---|---|---|
| nucleon mass | `m_n = 939.56542 MeV` | `\mathfrak{h}`, `m_{\mathrm{pole}}` | `T.HD.9.11`, `D.IT.7.1`, `D.IT.7.2` | fixes the tick unit through the pole read `m_{\mathrm{pole}} := \ln 1280/\mathfrak{h}`; `D.IT.7.1`'s coefficients are `a_v = \ln 2/(6\mathfrak{h})`, `a_a = 1/(6\mathfrak{h})`, `a_s = a_v(1 + 1/26)`, `\varrho_{\mathrm{nuc}} = (26/45)\,\mathfrak{h}/\ln 2` (and `a_c = 3\varepsilon_{\mathrm{EM}}/(5\varrho_{\mathrm{nuc}})`), and the nuclear chain `D.IT.7.2` is scaled by `m_{\mathrm{pole}}` |
| electron mass | `m_e = 0.51099895 MeV` | `\lambda(\mathrm{ch})` (family scale) | `T.HD.16.6` (ratios `z_i^{(\mathrm{ch})}` from `T.HD.16.5`) | sets the charged-lepton scale in `m_i^{(\mathrm{ch})} = \lambda(\mathrm{ch})\, z_i^{(\mathrm{ch})}` — the `\lambda` relation is stated in `T.HD.16.6`; `T.HD.16.5` carries `z_i^{(\mathrm{ch})} = (r_i(\delta_{\mathrm{ch}}))^2` alone — the ratios `z` are corpus-native, the overall scale is external |
| fine-structure constant | `\alpha_{\mathrm{EM}} = 1/137.035999` | `\varepsilon_{\mathrm{EM}}` (declared `D.HD.5.1`) | `D.IT.7.1`, `T.HD.9.10` | the symmetry coefficient `a_c := 3\varepsilon_{\mathrm{EM}}/(5\varrho_{\mathrm{nuc}})`; the threshold comparison `\mathcal{N}w\mathsf{g}\,\varepsilon^{\mathrm{amb}}_q < (2-\log_2 3)/3` of `T.HD.9.10` |
| coupling root | `\varepsilon^\star = 0.00742276184077532` | `\varepsilon_q^{\mathrm{amb}}` (declared `D.FR.8.5`), `\varepsilon_{\mathrm{EM}}` | `T.HD.9.10`, `T.HD.14.8`, `T.HD.14.9`, `T.FR.5.8` (family read) | the exact root of the corpus's own nucleon-window inequality; instantiates the ambient read that drives `\varpi_A = 1 - 4\varepsilon_q`, the local couplings `G(e)/G_N` and the recording tick `\mathfrak{h}(e)/\mathfrak{h}` |
| vacuum ambient value | `\varTheta_\star^{(0)}` | `\varTheta_\star^{(0)}` (declared `D.QB.1.5`) | `T.HD.14.7` | free magnitude, calibration-owned; the field law `\varTheta_\star = (1 - 4\varepsilon_q)\,\varTheta_\star^{(0)}` and every relation built on it are homogeneous in the vacuum value |

Consumption is symbolic in every case: the blocks state the relation over the declared symbol, and the external
scripts substitute the number. Two anchors are easy to confuse and are kept distinct here:

* `\alpha_{\mathrm{EM}}` is the coupling `e^2/4\pi`; it is the operational definition of `\varepsilon_{\mathrm{EM}}`.
* `\varepsilon^\star` is a *root* of the corpus's window inequality, used as the ambient read at the saturated
  locus. Its numerical ratio to `\alpha` (≈ 1.0172) is an external observation of the calibration layer, not a
  corpus identity, and is recorded as such.

The blocks that consume anchors from this ledger, matching the table above, are: **`D.IT.7.1`** (nuclear chain
coefficients), **`D.IT.7.2`** (the pole-scaled nuclear chain), **`T.HD.9.10`** (the exact sign-flip threshold),
**`T.HD.9.11`** (the pole read `m_{\mathrm{pole}} := \ln 1280/\mathfrak{h}`), **`T.HD.14.7`**–**`T.HD.14.9`** (the
ambient read, the local gravitational coupling, and the running tick), **`T.HD.16.5`**–**`T.HD.16.6`** (the
charged-lepton family scale), and **`T.FR.5.8`** (the family anchor points). Every one of them carries only the
declared symbol; the numeral is substituted externally.

---

## Section B — Open Frontier (explicitly deferred to later versions)

### B1. Directed orientation theorem

**In v1.0 (exact) / carried into v2.0.0.** The per-member family read is a corpus row: `D.FR.8.4` defines
`\theta_j(\delta_{\mathrm{ch}}) := (\pi/6 - \delta_{\mathrm{ch}}) + 2\pi j/3`,
`\varepsilon_q^{(j)} := (1 - \cos\Theta_j)/4 \in [0, \tfrac12]`, the exact three-zone partition with edges
`(2 \mp \sqrt2)/8`, and the binding `\varepsilon_q(\mathrm{Or}(j)) = \varepsilon_q^{(j)}`. T.FR.5.8 supplies
the family anchor points and `T.HD.14.9` derives the sign structure at `\delta_\ell = 2/9`:
`\varpi_A(\mathrm{Or}(0)) > 0`, `\varpi_A(\mathrm{Or}(1)) < 0`, `\varpi_A(\mathrm{Or}(2)) < 0` (the corpus statement
is conditioned on `\delta_\ell = 2/9`).

**Promoted (v2 L1, §29).** `D.FR.8.6` now declares the proper rotation of the family read
(`\sigma_{\mathrm{rot}}(j) := (j+1) \bmod 3`, `\rho_{\mathrm{rot}} = +1`, and the angle identity
`\theta_j(\delta) = \varphi_{\sigma_{\mathrm{rot}}(j)}(\delta; \tfrac{2\pi}{3},\tfrac{2\pi}{3}) - (\tfrac{\pi}{2} + 2\delta)`);
`T.FR.8.7` derives the conditional consequence at `\delta_\ell = 2/9` (`\Theta_0 < \pi/4`, `\Theta_1 > 3\pi/4`,
`\pi/4 \le \Theta_2 \le 3\pi/4`) *conditional on* that declared premise. The sign `\det = +1` is still a declared
premise, not a derivation: no earlier causal/gauge operator is cited as its source.

**Deferred.** The assignment `\mathrm{Or}(0,1,2) = (e, \mu, \tau)` is *declared*, not derived: the causal/gauge
derivation of `\det = +1` and of the index-to-generation map remains an open item. The ordered rotation chain `J^+ \to W^+ \to Z \to W^- \to J^-` used in the probes is the causal
reading, not a corpus row — it occurs nowhere in the 481 blocks, and `T.FR.6.4` contains no `W^\pm`/`Z` chain
(its `W` is only a member of the set `\{G, W, H, \mathrm{D}^+, J^+, J^-\}`). The corpus's single oriented
object is the `C_3` generator `U_{C_3}` of `T.FR.5.1` (`X_i \mapsto X_{(i \bmod 3) + 1}`), which never
identifies its family indices `\{X_i\}` with either the rung index or the `\theta` index. A later version must
supply the orientation theorem — the directed order inducing the index-to-generation map, and the `+2\pi/3` /
`+4\pi/3` step signs with it. Until then the map is a declared convention, stated as such in `D.FR.8.4`.

### B2. Nuclear microscopic and smooth macroscopic ramp

**In v2.0.0 (exact).** The binding chain is corpus-native: `D.IT.7.1` fixes the four coefficients
`a_v, a_a, a_c, a_s` and the nuclear radius `\varrho_{\mathrm{nuc}} = \tfrac{26}{45}\,\mathfrak{h}/\ln 2`;
`D.IT.7.2` assembles `\mathcal{E}_{\mathrm{nuc}}(N,Z)` from them. `D.IT.7.1`'s coefficients are ratios of
`\mathfrak{h}`, `\ln 2`, `\varepsilon_{\mathrm{EM}}` and `26/45` — no fitted constant.

**Promoted (v2 L4, §33).** `D.IT.10.2` declares the `3+3` two-cluster coarse-graining map
`\mathcal{C}_{3+3}` — each closed colour-singlet nucleon of a three-particle cluster is masked before the
inter-cluster link (`n_{\mathrm{link}} \le 2`) — together with the two-nucleon generalized Pauli condition
`(-1)^{L+S+I} = -1`, the spin–isospin projectors `\Pi_{I,S}`, and the declared binding selectivity
`B_{\mathrm{bind}}(\Pi_{0,1}) > 0`, `B_{\mathrm{bind}}(\Pi_{1,0}) = 0`. `T.IT.10.3` derives from that map the
exact deuteron overflow exclusion: every local vertex then satisfies `n \le 3`, so
`P_{\mathrm{D}^-}(n,p) = 1 - f_{\mathrm{adm}}(n,p) = 0` identically on `[0,1]`, whereas an unfactorized `n = 6`
vertex carries `O(6) = 2^7 - 16 = 112` and `P_{\mathrm{D}^-}(6,p) > 0` on `(0,1]`. The cluster factorization is
itself a declared admissibility premise, and the channel selection is conditional on it, not derived from it.
The coarse-graining that folds a closed singlet interior into `E_{\mathrm{int}}^{\mathrm{eff}}` is
`D.IT.10.1`/`T.IT.10.1`.

**Promoted (v2 L4, §42).** `D.IT.11.1` promotes `d_{\mathrm{sh}}`, `d_{\min}` and the shelled+paired binding law
`\mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}}(N,Z) = \mathcal{E}_0/\Omega_{\mathrm{nuc}} - (a_v/E_{\mathrm{int}})[\ln(d_{\mathrm{sh}}(N)+d_{\min})+\ln(d_{\mathrm{sh}}(Z)+d_{\min})] - a_p\,\hat\delta_{\mathrm{pair}}(N+Z)^{-1/2}`,
with `\Omega_{\mathrm{nuc}} := \sqrt{1-2\varepsilon_q^{\mathrm{amb}}}`. `T.IT.11.1` derives four exact symbolic
properties zero-fittedly: `d_{\mathrm{sh}}(x)=0 \iff x\in\mathcal{C}_{\mathrm{cl}}` and
`d_{\mathrm{sh}}+d_{\min}\ge 2 > 1` (the logarithm never vanishes on the closed shells); `a_v/E_{\mathrm{int}} =
\ln 2/(36\,\mathfrak{h})` and `a_p = (3/4)a_v = \ln 2/(8\,\mathfrak{h}) = \delta_\nu \ln 2/\mathfrak{h}`;
`\Omega_{\mathrm{nuc}}\in(1/\sqrt2,1)` and `\Omega_{\mathrm{nuc}} > \Omega^{\mathrm{amb}}` when
`0<\varepsilon_q^{\mathrm{amb}}<1/4`; and the pairing term is `+a_p(N+Z)^{-1/2}` (even-even), `0` (odd-A),
`-a_p(N+Z)^{-1/2}` (odd-odd). `D.IT.11.1`/`T.IT.11.1` give the zero-fit `2.6705\,\mathrm{MeV}` AME2026
root-mean-square over the full swept set.

**Deferred (still open).** The microscopic floor remains open: the `D.IT.9.8` Nilsson–Strutinsky term carries a
`2.16\,\mathrm{MeV}` shell-blind diagnostic floor, and the closed-shell depth of `0.6\,\mathrm{MeV}` is not yet
derived, only probed. Also deferred: the smooth macroscopic ramp `\mathfrak{h}(A,Z)` with its asymptotically
vanishing `\varepsilon_q^{\mathrm{amb}}(N,Z)`, the now-pinned-but-still-declared Nilsson values
`(\kappa_{\mathrm{SO}}, \mu_{\mathrm{Nil}})`, the light-`A` staggering boundary, and the quantitative isolated
quark mass magnitudes that the ramp would feed. A later version must derive the ramp rather than read it, and
must show the shell baseline is a limit of it.

### B3. Quark up/down inversion

**In v1.0 (exact) / carried into v2.0.0.** `T.FR.7.4` supplies the `(2, 3, 3)` `C_3` decomposition of
`\mathfrak{su}(3)` (the multiplicities of `\omega^j`, `j = 0,1,2`, of `Ad_{P_{(123)}}` on the colour adjoint);
`T.IT.8.4` states that the quark cell weights satisfy `w_d > 0`, `w_u > 0`, so the quark family weights sit off
the lepton grid.

**Deferred.** No corpus operator produces the cross-generation flip
`m_d > m_u \to m_c \gg m_s \to m_t \gg m_b`. The probespace quark ladder `(26/12,\; 20,\; 12\cdot 49,\;
44,\; 8\cdot 17)` is an **un-derived lookup, not a corpus theorem**: of its steps only `C(6,3) = 20` exists in
the corpus as a structural constant, and `44 = D_m(6)` (`D.IT.9.7` declares `D_m(m) := m^2 + m + 2`). The
ladder numerals themselves — `26/12`, `12\cdot 49`, `8\cdot 17`, `136`, `588` — have zero occurrences in the
481 blocks; the only literal `49` is the rational `47/49` at `data/corpus/qubitick_source.md:2529` (plus DOI
digits), and no corpus block uses it as a step. **Promoted (v2 L2, §33).** `T.IT.10.2` proves the exact near-horizon identity at the quark channel:
`\theta_2(\delta_q) = 3\pi/2 - \delta_q`, hence `\Theta_2(\delta_q) - \pi/2 = \delta_q = 2/27` identically,
`\varpi_A(\mathrm{Or}(2)) = -\sin(2/27)`, and `1/|\varpi_A(\mathrm{Or}(2))| = \csc(2/27)`; the same theorem proves the
open-boundary non-cancellation — the unclosed colour boundary (`\mathfrak{w}_u, \mathfrak{w}_d > 0`) does not
satisfy `T.BO.1.5`'s singlet cancellation, so `F_{\mathrm{S}}`, the gluon couplings and the row-distinct
`T.IT.9.2` spectra stay active in `H_{\mathrm{eff}}`, and the closed-boundary reduction of `T.IT.10.1` does not
apply. An annotation note on `T.HD.8.4` records that its ratios are geometric chord ratios on the family
circle and do not by themselves fix the isolated quark mass magnitudes.

**Deferred (unchanged, pending the `8+1` singlet dressing).** The isolated quark mass ratios remain open pending
the colour-confined `8+1` singlet dressing of the equilateral `\delta_q = 2/27` triplet — the cross-generation
flip operator, the `\times 3.06` Gen-3 amplitude factor, and the absolute quark masses. `\csc(2/27)` is a pure
number (`\approx 13.51`), not an observed ratio, and nothing in the corpus yet turns it into a mass. A later
version must exhibit the operator whose eigenvalue ordering flips between generations.

### B4. Exclusive hadronic decay rates

**In v1.0 (exact) / carried into v2.0.0.** The gross `10:6` symmetric/antisymmetric split gives
`62.5\% : 37.5\%`, against the PDG `\tau` hadronic/leptonic split `64.79\% : 35.21\%`; `T.IT.0.2`'s exact
`\delta_{\mathrm{sh}}(6) = 3/5 = 60\%` sits in the same family of fractions. `T.BO.4.1` proves the `\mathrm{D}^-`
pole is admittance-locked (`P_M^{(n)} F_{\mathrm{D}^-} P_M^{(n)} = 0`) for every vertex degree `n \le 3`; the
equivalent zero-mass statement `1 - f_{\mathrm{adm}}(n, p) = \sum_{k=4}^{n} \binom{n}{k} p^k (1-p)^{n-k} = 0`
for `n \le 3` follows from `D.BO.4.1`'s definition of `f_{\mathrm{adm}}` with `T.AT.7.2`, so the overflow channel
contributes nothing at low degree.

**Promoted (v2 L3, §29).** `D.HD.16.2` now declares the exclusive-channel decay weight
`\mathfrak{w}_{\mathrm{dec}}(c,c') = \exp(-\Delta n_{\mathrm{dec}}(c,c')\,\delta_\nu^2/3)` with the corpus-native
crossing value `\Delta n_{\mathrm{dec}} = C_{\mathfrak{q}} E_{\mathrm{int}} = 96`; `T.HD.16.7` derives from it the
symbolic weight `\mathfrak{w}_{\mathrm{dec}} = e^{-1/2} = 0.6065306597` — still *conditional on* the declared integer
crossing assignment `\Delta n_{\mathrm{dec}} = C_{\mathfrak{q}} E_{\mathrm{int}}`, which no corpus geometry proves.

**Deferred.** The absolute rates they set a unit for — in particular the `10.82\%` single-pion branching fraction
and the integer crossings `331`/`427` themselves — remain a data-inverted lookup, not corpus theorems. A later
version must derive the single-pion channel and the other exclusive rates from the cone geometry itself, beyond
the gross split above.

---

## Section C — The 16-Stratum Architectural Program (Eras 0–5)

The corpus is built as one continuous formal line, indexable by the author's exact taxonomic scheme
`<STRATA>.<tier>.<n>`. The full program spans sixteen strata in six eras. **Strata 0–6 (481 blocks) constitute
the formally proved and verified content of v2.0.0**; they are closed under the derivation gates — 481/481 blocks
reach an axiom, the fixed point of ingest and emit holds, 3,901 citations and 660 declared symbols are tracked,
and every theorem carries a `Proof` field. **Strata 7–15 document the author's planned architectural program and
research roadmap** — the horizons of a v2.x and later program. They are not yet formally derived, but are already
hooked from below: `T.BO.4.2`'s `w_{\mathrm{D}^-} = 0` overflow dust and `T.BO.7.3`'s
`w_{\mathrm{vac}} = -x_{\mathrm{D}^+}` two-pole vacuum are the existing lower-stratum objects the Eras 3–5 strata
must grow from.

### Era 0 — Informational

* **Stratum 0 — Bitic (`BT`)** [Formalized]. The ring-cell foundation, axioms `A.1`–`A.6` and the Bitic
  statements and definitions over `\Delta`, `\cap`, `\emptyset`, `\mathcal{K}`, `\mathfrak{E}`, `\tau`, `\tau_0`,
  `{}^+`.
* **Stratum 1 — Qubitic (`QB`)** [Formalized]. The qubit/marker read, the ambient vacuum `\varTheta_\star`, the
  lapse/phase binding and the light-cone structure.

### Era 1 — Subatomic

* **Stratum 2 — Bosonic (`BO`)** [Formalized]. The force shell: propagation, the resolvent stack,
  `m_{|\mathbb{C}|}` mass read and the two-pole vacuum hooks.
* **Stratum 3 — Fermionic (`FR`)** [Formalized]. Family geometry: Koide spacing, sector phase angles,
  the `C_3` rotation and the hypercharge register.
* **Stratum 4 — Hadronic (`HD`)** [Formalized]. Confinement, the nucleon-window threshold, gluon
  cancellation and the charged-lepton family scale.

### Era 2 — Chemical

* **Stratum 5 — Atomic (`AT`)** [Formalized]. The atomic tier: `M(A,Z)`, fine structure and the
  admittance read.
* **Stratum 6 — Isotopic (`IT`)** [Formalized through `IT.11`]. The nuclear tier: the binding chain,
  the `3+3` cluster gates and `T.IT.10.2`/`T.IT.11.1` (the shelled+paired law).
* **Stratum 7 — Molecular (`MO`)** [Planned]. Not yet formalized.

### Era 3 — Macroscopic / Compact

* **Stratum 8 — Anthropic (`AR`)** [Planned].
* **Stratum 9 — Stellar (`ST`)** [Planned].
* **Stratum 10 — Horizmic (`HZ`)** [Planned].

### Era 4 — Extragalactic

* **Stratum 11 — Galactic (`GL`)** [Planned].
* **Stratum 12 — Syngalactic (`SY`)** [Planned].
* **Stratum 13 — Supergalactic (`SG`)** [Planned].

### Era 5 — Cosmological

* **Stratum 14 — Cosmoretic (`CR`)** [Planned].
* **Stratum 15 — Universal (`U`)** [Planned].

---

## Provenance

* Corpus: 481 blocks (`A 6 + D 156 + T 300 + M 19`), 3,901 citations, 660 declared symbols, at branch commit
  `27c29ac` on `dev`.
* Gate at that commit: `tools/rebuild.py` fixed point (481 blocks, 0 cycles / dangling / forward);
  `tools/rigor_certificate.py` 481/481 reach an axiom; `pytest -q` 70 passed; `tools/emit_pdf.py` 249 pages,
  0 overfull boxes.
* This document is the §27 companion deliverable for v2.0.0. It sits outside the corpus DAG and outside the tests.
* Lineage: v2.0.0 is reserved under DOI 10.5281/zenodo.24990933 (concept DOI 10.5281/zenodo.23266000); it continues Zenodo v1
  (10.5281/zenodo.23266001), which began at the Qubitic stratum without the Bitic axioms `A.1`–`A.6`.