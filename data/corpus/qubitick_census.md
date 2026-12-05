# $\langle qu(b(i(t|t))ick)\rangle$ — **Census** — The Computed Cells (Category B)

**Role.** Enumerative data annex (25 Category-B cells) supporting Parts 3–4. Structural identities, mechanisms, covariance laws, and no-gos (Category A) live in Parts 1–4. Census sides of Category-A tags (`FT.68`, `FT.93`, `FT.103`) are consumed directly through Part 3.
**Dep.** Parts 1–3 (acyclic; nothing in Parts 1–2 cites this annex).
**Quarantine.** `[EXT]` audit rows (`FT.114`, `FT.120`, and comparison clauses in `FT.81`, `FT.83`, `FT.84`, `FT.98`, `FT.99`) are test-only data and enter no derivation `[P1, P5]`.

---

## Family 1 — Floor Cards and Ladders (`FT.28`, `FT.32`, `FT.35`, `FT.42`–`FT.45`, `FT.49`–`FT.51`, `FT.63`)

### FT.28 — Floor-fermion card ($\Sigma_{\min}$)
* **Setup.** $\Sigma_{\min}=\{p,q\}$, materialized 2-cycle $c=(e_1,e_2)$ with $\kappa=\widehat{ds}^{\,2}(e_1)=\widehat{ds}^{\,2}(e_2)\in\mathbb{Z}\setminus\{0\}$ `[FT.24]`; single observer contact ($E_{\mathrm{bd}}=1$, $\delta\tau\ge 1$) `[FT.17, Def-H.35]`.
* **Card.**
  * $E_{\mathrm{int}}=2$, $I_{\mathrm{hid}}=2\ln 2$, $m_{\mathrm{hid}}=2\ln 2/\mathfrak{h}$.
  * $\Theta_{\mathrm{int}}=2\kappa\in 2\mathbb{Z}$, $k=\kappa$, $\mathrm{Hol}_{\mathrm{int}}=+1$.
  * Rungs: $n(p)=3$, $n(q)=2$; $D_{\mathrm{tick}}(3)=16=C_{\mathrm{cap}}$; $O(2)=O(3)=0$ (no lock).
  * Aspects: $\mathcal{A}\supseteq\{G,H,W\}$; $\mathrm{EM}\in\mathcal{A}\iff f_p\ne 0\vee f_q\ne 0$; $\text{strong}\notin\mathcal{A}$ structurally ($\mathrm{Colour}\subseteq\{p\}$, no internal partner `[A1]`). Mask $\dim\mathcal{K}_{\Sigma_{\min}}=9+[\mathrm{EM}]\le 10$.
  * Core charge: $q_{\mathrm{core}}(c;v)=\tfrac{1}{2}(\sigma_{e_1}-\sigma_{e_k})\in\{-1,0,+1\}$ `[FT.40]`. Poles $\iff 1\in\operatorname{spec}\mathbf{F}_M^{(\Sigma_{\min})}$.
* **Variants.**
  * *Dark ($E_{\mathrm{bd}}=0$):* $I_{\mathrm{hid}}=E_{\mathrm{tot}}=2\ln 2$, no read channel `[FT.3]`.
  * *Two-contact colour-visible ($E_{\mathrm{bd}}=2$):* $n(p)=n(q)=3$; inside-sealed $\delta^i{}_j$ meson-type phase gives $\mathcal{C}=1$, $\dim\mathcal{K}=18$ (maximal), and observer-relative $I_{\mathrm{hid}}(o_1)=3\ln 2$, $m_{\mathrm{hid}}(o_1)=3\ln 2/\mathfrak{h}$.

### FT.32 — Cycle floor family ($\Sigma_L$, $L\ge 2$)
* **Setup.** Single-contact oriented $L$-cycle ($E_{\mathrm{bd}}=1$, $\delta\tau\ge 1$).
* **Card.**
  * $E_{\mathrm{int}}=L$, $I_{\mathrm{hid}}=L\ln 2$, $m_{\mathrm{hid}}=L\ln 2/\mathfrak{h}$, $\Pi(\Sigma_L)=L^2\Theta(\ln 2)^2$.
  * Rungs: $n(v_1)=3$, $n(v_{i\ge 2})=2$; $O(2)=O(3)=0$.
  * $\Theta_{\mathrm{int}}=\Theta(c)\in 2\mathbb{Z}$, $\mathrm{Hol}_{\mathrm{int}}=+1$, $k=\Theta/2$, $W$ fires $\iff\Theta\ne 0$.
  * Structurally colourless ($\mathrm{Colour}\subseteq\{v_1\}$); $\mathcal{A}\supseteq\{G,H\}$; $\dim\mathcal{K}\le 10$.
* **Minimality ladder for $\Theta(c)$:**
  * *Uniform integral $\kappa$:* $\kappa_{\min}=2,\Theta_{\min}=2L$ ($L$ odd); $\kappa_{\min}=1,\Theta_{\min}=L$ ($L$ even).
  * *All-nonnull integral:* $\Theta_{\min}=L+(L\bmod 2)$.
  * *Null-permitting / unconditional rational ($\kappa\equiv 2/L$):* $\Theta_{\min}=2$.
  * *Consistency:* $L=2$ reproduces `FT.28` verbatim.

### FT.35 — Composite floor ($\Sigma_{12}$)
* **Setup.** Two materialized 2-cycles $c_1,c_2$ joined by bidirectional connector $(e_{12},\bar{e}_{12})$; single contact at $p_1$; $\Gamma=c_1\cup e_{12}\cup c_2\cup\bar{e}_{12}$ materialized.
* **Card.**
  * $\kappa_{12}\in\mathbb{Z}$ `[FT.34(4)]`; $E_{\mathrm{int}}=6$ ($2+2+2$), $I_{\mathrm{hid}}=6\ln 2$, $m_{\mathrm{hid}}=6\ln 2/\mathfrak{h}$.
  * $\Theta_{\mathrm{int}}=2(\kappa_1+\kappa_2+\kappa_{12})=2k(\Gamma)\in 2\mathbb{Z}$, $\mathrm{Hol}_{\mathrm{int}}=+1$, $\Pi=72k(\Gamma)(\ln 2)^2$.
  * Rungs: $n(p_1)=3$, $n(q_2)=2$, $n(q_1)=n(p_2)=4$; $O(4)=16$ (first $D^-$-carrying floor; locked content retained).
  * Colour: $\mathrm{Colour}\subseteq\{p_1,q_1,p_2\}$; $\mathcal{C}=1\iff$ inside-sealed $\varepsilon$-triple (`D3.9` baryon-type, unique $\{2,3\}$-partition of $3$), attaining $\dim\mathcal{K}_{\Sigma_{12}}=18$.

### FT.42 — Platonic card template
* **Setup.** Bidirectional 1-skeleton $\Sigma_S$ under `(M1)/(M2)` `[Def-H.20]`. Directed rungs `[FT.62]`: dark $n=2d$, single-edge contact $2d+1$, bidirectional contact $2d+2$; every vertex saturated ($n\ge 4$).
* **Card identities.** $E_{\mathrm{int}}=2E$, $m_{\mathrm{hid}}=2E\ln 2/\mathfrak{h}$, $\Theta_{\mathrm{int}}=2K_S$ ($K_S=\sum_{\mathrm{ch}}\kappa_{\mathrm{ch}}\in\mathbb{Z}$), $\mathrm{Hol}_{\mathrm{int}}=+1$, $\Pi=8E^2 K_S(\ln 2)^2$, $\dim\mathcal{K}_{\Sigma_S}=9+[\mathrm{EM}]+8[\mathcal{C}=1]\le 18$ (EM evaluated via chain-local pass-through reads on observed variants `[FT.62(5)]`).

| $S$ | $(V,E,F,d)$ | $\tfrac{m_{\mathrm{hid}}\mathfrak{h}}{\ln 2}$ | $O(2d)$ dark | $O(2d+1)$ contact | Face $(L,\kappa_{\min},\Theta_{f,\min},k_{f,\min})$ | $F-1$ | $g(V)$ | $\Pi/(\ln 2)^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| tetrahedron | $(4,6,4,3)$ | $12$ | $112$ | $240$ | $(3,2,6,3)$ | $3$ | $3$ | $288 K_S$ |
| cube | $(8,12,6,3)$ | $24$ | $112$ | $240$ | $(4,1,4,2)$ | $5$ | $385$ | $1152 K_S$ |
| octahedron | $(6,12,8,4)$ | $24$ | $496$ | $1008$ | $(3,2,6,3)$ | $7$ | $25$ | $1152 K_S$ |
| dodecahedron | $(20,30,12,3)$ | $60$ | $112$ | $240$ | $(5,2,10,5)$ | $11$ | $292938721075$ | $7200 K_S$ |
| icosahedron | $(12,30,20,5)$ | $60$ | $2032$ | $4080$ | $(3,2,6,3)$ | $19$ | $164395$ | $7200 K_S$ |

* **Anchors.** Bidirectional-contact tetrahedron matches `FT.17` check 3 ($E_{\mathrm{int}}=12, E_{\mathrm{bd}}=2$); face $\{A,B,C\}$ observed by $D$ matches check 2 ($E_{\mathrm{int}}=6, E_{\mathrm{bd}}=6$); $\Sigma_{\min}$ is $E=1$; $\Sigma_{12}$ is $E=3$.

### FT.43 — Winding ledger and Euler consistency
* **Sum rule:** $\sum_f \Theta_f = \Theta_{\mathrm{int}} \iff \sum_f k_f = K_S$ ($FL=2E$).
* **Independent face reads:** $F-1 = E-V+1 = \beta_1(\Gamma_S)$ (Euler ties mass $E$, colour $V$, and winding $F-1$).
* **Parity lattice:** $\ker(\varphi:\mathbb{Z}^E\to\mathbb{Z}_2^F)$ has index $2^{F-1}\in\{8, 32, 128, 2048, 524288\}$.

### FT.44 — Duality signature and floor taxonomy
* **Duality mass-degeneracy.** Dual pairs share $E$, hence $m_{\mathrm{hid}}$ and $\Pi$ at matched $K_S$: cube/octahedron ($24\ln 2/\mathfrak{h}$), dodecahedron/icosahedron ($60\ln 2/\mathfrak{h}$); tetrahedron self-dual ($12\ln 2/\mathfrak{h}$, $F-1=g(4)=3$).
* **Ledger splitting.** Dual pairs split on $F-1$ ($5$ vs $7$; $11$ vs $19$), lattice index ($32$ vs $128$; $2048$ vs $2^{19}$), $g(V)$ ($385$ vs $25$; $292938721075$ vs $164395$), and lock grade $O(2d)$ ($112$ vs $496$; $112$ vs $2032$).
* **Universal taxonomy law.** Across all computed floors ($\Sigma_{\min}, \Sigma_L, \Sigma_{12}, P_n, \Sigma_S$), $m_{\mathrm{hid}} = E_{\mathrm{int}}\ln 2/\mathfrak{h}$ with $E_{\mathrm{int}}=2E_{\mathrm{bidir}}+E_{\mathrm{uni}}$.

### FT.45 — Bidirectional polygon floors ($P_n$, $n\ge 3$)
* **Card.** $E_{\mathrm{int}}=2n$, $m_{\mathrm{hid}}=2n\ln 2/\mathfrak{h}$, $\Pi=8n^2 K_P(\ln 2)^2$. Dark rungs $n(v)=4$ ($O(4)=16$, uniform minimal saturation); single-contact $n(v_1)=5$ ($O(5)=48$). Structurally colourless; $\dim\mathcal{K}\le 10$.
* **Walk space & parity.** $\beta_1=n+1$; $\Theta(w)=w\sum\kappa_i + 2\sum\kappa_i b_i \implies$ single constraint $\sum\kappa_i\in 2\mathbb{Z}$ (lattice index $2$).
* **Four minimality regimes ($\Theta_{\min}>0$):**
  * *Spacelike-or-null ($\kappa\ge 0$):* $\Theta_{\min}=2$ via $(1,1,0^{n-2})$; null-carrying dimension $\ge n-2$.
  * *Strictly spacelike ($\kappa\ge 1$):* $\Theta_{\min}=n+(n\bmod 2)$.
  * *Uniform:* $\Theta_{\min}=n$ ($n$ even, $\kappa=1$) or $2n$ ($n$ odd, $\kappa=2$).
  * *Signature-mixed ($\kappa\in\mathbb{Z}$):* $\Theta_{\min}=2$ (witnesses: $(1^{(n+2)/2},(-1)^{(n-2)/2})$ even $n\ge 4$; $(1^{n-1},-(n-3))$ odd $n\ge 5$; $(2,1,-1)$ for $n=3$).
* **Digon boundary.** $\Sigma_{\min}$ ($E_{\mathrm{ch}}=1$) has no null-carrying minimizer ($\Theta_{\min}=2$ forces $\kappa=1$) and is outside the polygon family.

### FT.49 — Tetrahedron-face floor ($\Sigma_\triangle$)
* **Setup.** Bidirectional face $\{A,B,C\}\subset K_4$ observed by $D$ ($E_{\mathrm{int}}=6, E_{\mathrm{bd}}=6, \delta\tau\ge 2$).
* **Card.** $m_{\mathrm{hid}}=6\ln 2/\mathfrak{h}$; index-2 lattice ($\Sigma_{P_3}$ interior); $\Theta_{\mathrm{int}}=2\Theta_\triangle=4k_\triangle\in 4\mathbb{Z}$; $\Theta_{\triangle,\min}\in\{2,4,6\}$, $\Pi/(\ln 2)^2\in\{144,288,432\}$. Rungs $n=6$, $O(6)=112$. Unique baryon-type $\varepsilon$-triple sealing ($g(3)=1$), $\dim\mathcal{K}\le 18$. Boundary algebra $\mathfrak{u}(6)$ ($\dim 36$, $30$ strictly new).

### FT.50 — Composition and gluing laws
* **Bridged union** (via $m$-channel path $P$): $E_{\mathrm{int}}=2E_1+2E_2+2m$; $m_{\mathrm{hid}}$ additive; $d_{12}=\Theta(P)\in\mathbb{Z}$, $k(\Gamma)=k_1+k_2+d_{12}$.
* **Junction saturation:** bridge into degree-$d\ge 2$ vertex gives $n=d+2\ge 4$, $O(d+2)=2^{d+3}-16>0$; $s$ triangles sharing one vertex give $n=4s$, $O(4s)=2^{4s+1}-16$.
* **Gluing along $G$:** $E_{\mathrm{int}}=E_{\mathrm{int}}^{(1)}+E_{\mathrm{int}}^{(2)}-|E_{\mathrm{dir}}(G)|$; parity lattice index $=2^{\operatorname{rk}_{\mathbb{Z}_2}(\text{cycles})}$.
* **Computed patches:**
  * *Bowtie (two triangles sharing $X$):* $E_{\mathrm{int}}=12$, $\Theta_{\mathrm{int}}\in 4\mathbb{Z}$, index $4$, $n(X)=8$ ($O=496$), others $4$ ($O=16$), $g(5)=10$ ($\delta+\varepsilon$).
  * *Double-triangle (sharing $AB$):* $E_{\mathrm{int}}=10$, index $4$ (boundary 4-cycle constraint derived), $n(A)=n(B)=6$ ($O=112$), $n(C)=n(D)=4$ ($O=16$), $g(4)=3$ ($\delta+\delta$).

### FT.51 — Polygon winding enumeration
* **Profile counts at winding $k$ ($\sum\kappa_i=2k$):** $\binom{2k+n-1}{n-1}$ ($\kappa\ge 0$); $\binom{2k-1}{n-1}$ ($\kappa\ge 1$, $2k\ge n$). Asymptotic density $\sim(2k)^{n-1}/(n-1)!$.
* **Dihedral necklaces $M(n,k)$:** Burnside over $D_n$ with $\operatorname{fix}(r^j)=\binom{2kc/n+c-1}{c-1}$ if $(n/c)\mid 2k$ else $0$ ($c=\gcd(n,j)$). Exact values: $M(3,1..3)=(2,4,7)$; $M(4,1..2)=(3,8)$.
* **Register product:** $2^{2n}\cdot M(n,k)\cdot(\text{sealing/attachment data})$.

### FT.63 — Platonic physical cards
* **Spin (`Def-H.38`):** uniform minima ($K_{S,\min}=E\kappa_{0,\min}$, $j_{\max}=K_S/2$ integer for all five).

| $S$ | $k_{f,\min}$ | $j_f$ | $K_{S,\min}$ | $j_{\max}$ | $\dim$ (face / digon basis) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| tetrahedron | $3$ | $\tfrac{3}{2}$ | $12$ | $6$ | $4^4=256\ /\ 3^6=729$ |
| cube | $2$ | $1$ | $12$ | $6$ | $3^6=729\ /\ 2^{12}=4096$ |
| octahedron | $3$ | $\tfrac{3}{2}$ | $24$ | $12$ | $4^8=65536\ /\ 3^{12}=531441$ |
| dodecahedron | $5$ | $\tfrac{5}{2}$ | $60$ | $30$ | $6^{12}=2176782336\ /\ 3^{30}$ |
| icosahedron | $3$ | $\tfrac{3}{2}$ | $60$ | $30$ | $4^{20}=2^{40}\ /\ 3^{30}$ |

* **Charge & Parity:** $\beta_1=F-1$ independent ternary $q_{\mathrm{core}}$ reads. $\ker\varphi_S\bmod 2 = \operatorname{Cut}(\Gamma_S)$ ($\dim V-1$); $A_S(1)=0$; $A_S(3)=V$ for $d=3$; octahedron dual-bipartite $\implies K_S\in 2\mathbb{Z}$ and $A_{\mathrm{octa}}(\text{odd }K)=0$.
* **Holonomy & Entropy:** $\delta_v/\pi=(1,\tfrac{1}{2},\tfrac{2}{3},\tfrac{1}{5},\tfrac{1}{3})$, $V\delta_v=4\pi$ ($\mathrm{SU}(2)$ global spinor transport $+\mathbb{I}$). $\Pi_{\min}/(\ln 2)^2=(3456, 13824, 27648, 432000, 432000)$; cube alone saturates the `CT1.29` loop rate $\ln 2/\mathfrak{h}^2$ ($\kappa_{0,\min}=1$).
* **Vertex-defect mass ratios (`Def-H.37(2)`):** $\dfrac{m_{\mathrm{pole}}^2(\delta_v)}{m_{\mathrm{hid}}^2}=\dfrac{\hat{\mu}'^2\mathfrak{h}^2}{(\ln 2)^2}\cdot\dfrac{D_S}{4E^2}$.

| $S$ | $D_S=4\sin^2(\delta_v/4)$ | Field | Minimal polynomial of $D_S$ | $D_S/(4E^2)$ | $D_S(m)$, $m=1..4$ |
| :--- | :---: | :---: | :---: | :---: | :--- |
| tetrahedron | $2$ | $\mathbb{Q}$ | $x-2$ | $1/72$ | $(2,4,2,0)$ |
| cube | $2-\sqrt{2}$ | $\mathbb{Q}(\sqrt{2})$ | $x^2-4x+2$ | $(2-\sqrt{2})/576$ | $(2-\sqrt{2},2,2+\sqrt{2},4)$ |
| octahedron | $1$ | $\mathbb{Q}$ | $x-1$ | $1/576$ | $(1,3,4,3)$ |
| dodecahedron | $2-2\cos\tfrac{\pi}{10}$ | $\mathbb{Q}(\cos\tfrac{\pi}{10})$ | $x^4-8x^3+19x^2-12x+1$ | $D_S/3600$ | $D(1),D(3)$ two smallest of 4 positive roots; $D(2)=\tfrac{3-\sqrt{5}}{2}$, $D(4)=\tfrac{5-\sqrt{5}}{2}$ |
| icosahedron | $2-\sqrt{3}$ | $\mathbb{Q}(\sqrt{3})$ | $x^2-4x+1$ | $(2-\sqrt{3})/3600$ | $(2-\sqrt{3},1,2,3)$ |

* **Binding:** $G(5), H(1)$ always active; $W(3)\iff K_S\ne 0$; $\mathrm{EM}(1)$ on observed/charged states; $\text{strong}(8)\iff\mathcal{C}=1$ ($g(V)$ groupings; even-$\varepsilon$ theorem: $V$ even $\implies b$ even in $2a+3b=V$; tetra $b=0$, octa $15\delta^3+10\varepsilon^2$, cube/icosa $b\in\{0,2,4\}$, dodeca $b\in\{0,2,4,6\}$).

---

## Family 2 — Loop and Cover Classes (`FT.64`, `FT.65`, `FT.69`, `FT.78`, `FT.96`)

### FT.64 — Filter chain and per-solid loop lattices
* **Filter chain:** `(F0)` validity $\to$ `(F1)` $\sigma_e$ registration $\to$ `(F2)` $\kappa_e\in\mathbb{Z}$ $\to$ `(F3)` $\kappa\in\ker\varphi_S$ $\to$ `(F4)` stationarity ($\kappa\equiv\kappa_0$) $\to$ `(F5)` regime $\to$ `(F6)` $\operatorname{Aut}$ quotient $\to$ `(F7)` register product $\to$ `(F8)` spectral materialization (declared boundary).
* **SNF of $B:\mathbb{Z}^E\to\mathbb{Z}^F$:** $(1,1,1,2)$ tetra, $(1^5,2)$ cube, $(1^7)$ octa ($\operatorname{im}B=\ker\psi_{\mathrm{bl}-\mathrm{wh}}$), $(1^{11},2)$ dodeca, $(1^{19},2)$ icosa.
* **Exact level-set counts $A_S(K)$** (character-sum form $A_S(K)=\frac{1}{2^{F-1}}\sum_{s\in\mathbb{Z}_2^F/\langle\mathbf{1}\rangle}[z^K]\prod_{e}(1-(-1)^{s\cdot b_e}z)^{-1}$):

| $S$ | $K=0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| tetrahedron | $1$ | $0$ | $6$ | $4$ | $24$ | $24$ | $74$ | $84$ | $189$ |
| cube | $1$ | $0$ | $12$ | $8$ | $93$ | $120$ | $576$ | — | — |
| octahedron | $1$ | $0$ | $12$ | $0$ | $84$ | $0$ | $452$ | — | — |
| dodecahedron | $1$ | $0$ | $30$ | $20$ | $495$ | $672$ | — | — | — |
| icosahedron | $1$ | $0$ | $30$ | $0$ | $465$ | $12$ | — | — | — |

* **Minimality regimes:**

| $S$ | R0 null-perm. $(K_{\min},\Theta_{\mathrm{int}},\text{orb})$ | R1 strict $(\varepsilon_{\min},K_{\min},\Theta_{\mathrm{int}},\text{orb})$ | R2 uniform $\kappa_0$ | R1 witness |
| :--- | :---: | :---: | :---: | :--- |
| tetrahedron | $(2,4,1)$ | $(2,8,16,1)$ | $2,4,6,\dots$ | opposite-edge pair at $2$ |
| cube | $(2,4,1)$ | $(0,12,24,1)$ | $1,2,3,\dots$ | all-$1$ (unique) |
| octahedron | $(2,4,1)$ | $(4,16,32,3)$ | $2,4,6,\dots$ | 3 coset-leader orbits |
| dodecahedron | $(2,4,1)$ | $(6,36,72,25)$ | $2,4,6,\dots$ | 25 coset-leader orbits |
| icosahedron | $(2,4,1)$ | $(10,40,80,14)$ | $2,4,6,\dots$ | 14 coset-leader orbits |

### FT.65 — Coarse-grained degeneracies and master loop list
* **Automorphism orders:** $|\operatorname{Aut}|=(24,48,48,120,120)$; rotations $|\operatorname{Aut}^+|=(12,24,24,60,60)$.
* **Orbit counts $M_S(K)$ / $M^+_S(K)$** (register product $\#\text{states}(K)=2^{2E}M_S(K)g(V)\cdot(\text{attachments})$):

| $S$ | $K=0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $M$ tetra / $M^+$ | $1/1$ | $0/0$ | $1/1$ | $1/1$ | $4/4$ | $2/2$ | $8/11$ | $6/7$ | $17/23$ |
| $M$ cube / $M^+$ | $1/1$ | $0/0$ | $1/1$ | $1/1$ | $7/8$ | $4/5$ | $25/34$ | — | — |
| $M$ octa / $M^+$ | $1/1$ | $0/0$ | $1/1$ | $0/0$ | $6/7$ | $0/0$ | $19/25$ | — | — |
| $M$ dodeca / $M^+$ | $1/1$ | $0/0$ | $1/1$ | $1/1$ | $10/13$ | $9/12$ | — | — | — |
| $M$ icosa / $M^+$ | $1/1$ | $0/0$ | $1/1$ | $0/0$ | $9/12$ | $1/1$ | — | — | — |

* **Master loop list (12 rows):**

| Cell | $E_{\mathrm{int}}$ | Index | $K_{\min}(\Theta_{\mathrm{int},\min})$ | $\Theta_{\min}^{\mathrm{strict}}$ | $\kappa_0$ ladder `(F4)` | Quotient |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| $\Sigma_{\min}$ `[FT.28]` | $2$ | $1$ | $1\ (2)$ | $2$ | $1,2,3,\dots$ | trivial $\to 1$ |
| $\Sigma_L$ uni. `[FT.32]` | $L$ | $2$ | $1\ (2)$ | $L+(L\bmod 2)$ | even ($L$ odd) / any ($L$ even) | $\mathbb{Z}_L$ |
| $\Sigma_{P_n}$ bidir. `[FT.45]` | $2n$ | $2$ | $2\ (4)$ | $2n+2(n\bmod 2)$ | $1,2,\dots$ (even) / $2,4,\dots$ (odd) | $D_n\to M(n,k)$ |
| $\Sigma_{12}$ `[FT.35]` | $6$ | $1$ | $1\ (2)$ | $3\ (6)$ | free $\mathbb{Z}^3$ | $\mathbb{Z}_2$ |
| $\Sigma_\triangle$ `[FT.49]` | $6$ | $2$ | $2\ (4)$ | $4\ (8)$ | $2,4,\dots$ | $D_3\to(2,4,7)$ |
| bowtie `[FT.50]` | $12$ | $4$ | $2\ (4)$ | $8\ (16)$ | $(2a,2b)$ per face | $|\operatorname{Aut}|=8$ |
| double-triangle `[FT.50]` | $10$ | $4$ | $2\ (4)$ | $6\ (12)$ | $2,4,\dots$ | $\mathbb{Z}_2\times\mathbb{Z}_2$ |
| tetrahedron | $12$ | $8$ | $2\ (4)$ | $8\ (16)$ | $2,4,6,\dots$ | $S_4$ |
| cube | $24$ | $32$ | $2\ (4)$ | $12\ (24)$ | $1,2,3,\dots$ | $S_4\times\mathbb{Z}_2$ |
| octahedron | $24$ | $128$ | $2\ (4)$ | $16\ (32)$ | $2,4,6,\dots$ | $S_4\times\mathbb{Z}_2$ |
| dodecahedron | $60$ | $2048$ | $2\ (4)$ | $36\ (72)$ | $2,4,6,\dots$ | $A_5\times\mathbb{Z}_2$ |
| icosahedron | $60$ | $2^{19}$ | $2\ (4)$ | $40\ (80)$ | $2,4,6,\dots$ | $A_5\times\mathbb{Z}_2$ |

### FT.69 — Platonic amplitude census and cycle-alternation lemma
* **Bypass cap totals:** octahedron $318\,523$ ($K=0..9$: $1,24,276,2024,10206,35448,81344,110736,69504,8960$); dodecahedron $3\,067\,633\,654\,196\,912$ ($K\le 30$); icosahedron $2\,483\,119\,531\,360$ ($K\le 18$). First $K=4$ split: $487\,335$ vs $485\,115$ ($20\binom{6}{4}$ vs $12\binom{10}{4}$).
* **Coverings (`(S1)–(S4)`):**
  * *Octahedron (complete):* $\mathcal{Z}_{\mathrm{byp}}(y)=1+72y+852y^2+1152y^3$, $\mathcal{Z}_{\mathrm{lock}}(y)=36y^2+1008y^3+840y^4$; $Z^\pm_{\mathrm{byp}}=87\,649$, $Z^\pm_{\mathrm{lock}}=280\,128$, $Z^\pm_{\mathrm{all}}=367\,777$.
  * *Dodecahedron ($|\mathcal{C}|\le 3$):* $\{0:1, 1:120, 2:5880+60_{\mathrm{lock}}, 3:153\,960+6140_{\mathrm{lock}}\}$ ($166\,161$ covers; $Z^\pm\ge 9\,948\,001$ byp / $393\,920$ lock).
  * *Icosahedron ($|\mathcal{C}|\le 3$):* $\{0:1, 1:240, 2:17\,520+120_{\mathrm{lock}}, 3:478\,360+27\,600_{\mathrm{lock}}\}$ ($523\,841$ covers; $Z^\pm\ge 30\,896\,321$ byp / $1\,768\,320$ lock).
  * *Single-centre closed form:* $Vd(d-1)=(24,48,72,120,240)$.
* **Cycle-alternation lemma (literal domain):** along any directed cycle $\gamma$ in a cover, vertices strictly alternate centre/non-centre $\implies$ $|\gamma|$ even, every non-centre carries an extra edge outside $\gamma$, no pure cycle is a cover, and no odd cycle lies inside any cover.
  * *Cycle census:* tetra $64/101$ ($84$ digons: $48$ byp $+16$ lock); cube $9060/11205$ ($14\,328$ digons, $504$ 4-cycles); octa $3054/3961$ ($4704$ digons, $672$ 4-cycles); $P_4$ face 4-cycle in $0/33$ covers.
  * *Chain-local extensions (`FT.75`):* the $48$ bypass digon covers die in both `E2` and `E1`; the $16$ locked digon hubs die in `E2` and survive in `E1` at $(!a)4^a$; of $2397$ tetra patterns with a directed 3-cycle, $833$ (`E2`) / $1025$ (`E1`) revive.
  * *Minimal dissolution family:* double-digon $(2,2)$ hubs ($12$ locked tetra covers, $|R|=4$, value $16$) and $K_{1,3}$ triple-digon stars ($4$).

### FT.78 — Orbit decompositions (tetrahedron & cube)
* **Tetrahedron ($|\operatorname{Aut}|=24$):** $1230$ admissible $\to 70$ orbits ($K=0..6$: $1,1,5,13,23,21,6$); $101$ covers $\to 7$ orbits ($5$ byp $+2$ lock); $\sum\Omega_{\mathcal{O}}4^{|\mathcal{C}|}=Z^\pm$ ($1057$ byp, $448$ lock).

| Sector | $K$ | $|\mathcal{C}|$ | $\Omega$ | $4^{|\mathcal{C}|}$ | Cycles | Type multiset |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| byp | $0$ | $0$ | $1$ | $1$ | $()$ | $(0,0)^4$ (vacuum) |
| byp | $2$ | $1$ | $24$ | $4$ | $()$ | $(0,0),(0,1),(1,0),(1,1)$ |
| byp | $4$ | $2$ | $24$ | $16$ | $(2)$ | $(1,0),(1,1)^2,(1,2)$ |
| byp | $4$ | $2$ | $24$ | $16$ | $(2)$ | $(0,1),(1,1)^2,(2,1)$ |
| byp | $4$ | $2$ | $12$ | $16$ | $()$ | $(0,2),(1,1)^2,(2,0)$ |
| lock | $4$ | $2$ | $12$ | $16$ | $(2,2)$ | double-digon $(2,2)$ hub |
| lock | $6$ | $3$ | $4$ | $64$ | $(2,2,2)$ | $K_{1,3}$ star hub |

* **Cube ($|\operatorname{Aut}|=48$):** $1\,580\,092$ admissible ($K\le 12$) $\to 33\,564$ orbits ($K=0..12$: $1,1,11,49,250,863,2509,5211,8163,8571,5768,1922,245$; validated explicitly for $K\le 5$). $11\,205$ covers ($6993+4212$) $\to 264$ orbits ($166$ byp $+98$ lock; $Z^\pm=1\,109\,313 / 1\,150\,848$); by $|\mathcal{C}|$: byp $(1,1,19,57,88)$ over $(1,48,648,2672,3624)$, lock $(1,18,71,7,1)$ over $(24,728,3192,264,4)$; $\Omega$-histogram $\{1:1, 4:1, 8:1, 12:4, 16:2, 24:47, 48:208\}$.
* **Reversal chirality:** $R\mapsto R^{\mathrm{T}}\notin\operatorname{Aut}(\Gamma)$ exchanges the two $\Omega=24$ dissolved-digon tetrahedron orbits while fixing $K,\Omega,4^{|\mathcal{C}|}$.

### FT.96 — Reversal-chirality census
* **Tetrahedron:** $7$ cover classes $= 5$ self-conjugate $+ 1$ exchanged pair $\to 6$ reversal classes.
* **Cube:** $264$ cover classes $= 42$ self-conjugate $+ 111$ exchanged pairs $\to 153$ reversal classes (byp: $26+2\cdot 70=166$; lock: $16+2\cdot 41=98$).
* **Invariance:** every exchanged pair is identical across all $9$ stored census fields; the reversal invariant takes only $2$ values (self / paired).

---

## Family 3 — Pole and Mass Multiplets (`FT.76`)

### FT.76 — Platonic pole-mass multiplets and hard ceiling
* **Variants (`Def-H.37(2)`, `Def-H.38`, $\Theta_R=\delta_v$):** Variant (A) $k_f=(3,2,3,5,3)$; Variant (B) $k_{vf}=(3,3,2,3,5)$. Flat-face ($\Theta_R=0$) and global-sweep ($\Theta_R=4\pi$) reads are identically massless.
* **Exact multiplets ($D_S(m)=m_{\mathrm{pole}}^2/\hat{\mu}'^2$, $c=\cos\tfrac{\pi}{10}$, $16c^4-20c^2+5=0$, $\sqrt{5}=8c^2-5$):**

| $S$ | (A) $k_f$ | (A) $D_S(m)$ on $\{k,\dots,-k\}$ | (B) $k_{vf}$ | (B) $D_S(m)$ on $\{k,\dots,-k\}$ | Field |
| :--- | :---: | :--- | :---: | :--- | :---: |
| tetra | $3$ | $2,2,2,2$ | $3$ | $2,2,2,2$ | $\mathbb{Q}$ |
| cube | $2$ | $2, \mathbf{0}, 2$ | $3$ | $2+\sqrt{2}, 2-\sqrt{2}$ (each $\times 2$) | $\mathbb{Q}$ / $\mathbb{Q}(\sqrt{2})$ |
| octa | $3$ | $4, 1, 1, 4$ | $2$ | $3, \mathbf{0}, 3$ | $\mathbb{Q}$ |
| dodeca | $5$ | $2, 2-2\cos\tfrac{3\pi}{10}, 2-2c$ ($\times 2$) | $3$ | $2-2\cos\tfrac{3\pi}{10}, 2-2c$ ($\times 2$) | $\mathbb{Q}(c)$ |
| icosa | $3$ | $2, 2-\sqrt{3}$ ($\times 2$) | $5$ | $2+\sqrt{3}, 2, 2-\sqrt{3}$ ($\times 2$) | $\mathbb{Q}(\sqrt{3})$ |

* **Dodecahedron quartic roots** ($x^4-8x^3+19x^2-12x+1=0$, isolated to $2^{-60}$): $0.097886967410$ ($m\equiv\pm 1$), $0.824429495415$ ($m\equiv\pm 3$), $3.175570504585$ ($m\equiv\pm 7$), $3.902113032590$ ($m\equiv\pm 9\pmod{20}$).
* **Periodicity & hard ceiling:** $P_S=4\pi/\delta_v=(4,8,6,20,12)$, distinct count $P_S/2+1=(3,5,4,11,7)$, $m_{\mathrm{pole}}^2\in[0,4\hat{\mu}'^2]$. Widest ratio $4/D_S=(2, 6.828427, 4, 40.863458, 14.928203)$ in $m^2$ and $\sqrt{4/D_S}=(1.414214, 2.613126, 2, 6.392453, 3.863703)$ in $m$ (dodeca $4/D_S$ minpoly: $x^4-48x^3+304x^2-512x+256$).
* **Inter-solid (lightest nonzero / tetra) & intra-solid (max / min nonzero) ratios:**

| $S$ | Inter (A) $m^2 / m$ | Inter (B) $m^2 / m$ | Intra (A) $m^2 / m$ | Intra (B) $m^2 / m$ |
| :--- | :---: | :---: | :---: | :---: |
| tetra | $1\ /\ 1$ | $1\ /\ 1$ | $1\ /\ 1$ | $1\ /\ 1$ |
| cube | $1\ /\ 1$ ($+0$) | $0.292893\ /\ 0.541196$ | $1\ /\ 1$ ($+0$) | $3+2\sqrt{2}\ /\ 1+\sqrt{2}$ |
| octa | $0.5\ /\ 0.707107$ | $1.5\ /\ 1.224745$ | $4\ /\ 2$ | $1\ /\ 1$ ($+0$) |
| dodeca | $0.048943\ /\ 0.221232$ | $0.048943\ /\ 0.221232$ | $\tfrac{2}{2-2c}=20.431729\ /\ 4.520147$ | $8.422260\ /\ 2.902113$ |
| icosa | $0.133975\ /\ 0.366025$ | $0.133975\ /\ 0.366025$ | $4+2\sqrt{3}\ /\ 1+\sqrt{3}$ | $7+4\sqrt{3}\ /\ 2+\sqrt{3}$ |

* **Splitting minpolys ($m^2$):** dodeca (A) $x^4-24x^3+76x^2-64x+16$, dodeca (B) $x^4-14x^3+51x^2-34x+1$, icosa (A) $x^2-8x+4$, icosa (B) $x^2-14x+1$, cube (B) $x^2-6x+1$.

---

## Family 4 — Form-Factor Tables (`FT.98`, `FT.99`)

### FT.98 — Polygon form factors ($C_3$–$C_{10}$)
* **Anchors ($n=3..10$):**
  * $(Z_{\mathrm{byp}}, Z_{\mathrm{lock}})$: $(25,48),(353,64),(1161,80),(3121,1632),(11929,10864),(53825,43136),(229417,159888),(844881,775840)$.
  * Covers (byp$+$lock): $7+3=10$, $29+4=33$, $51+5=56$, $97+21=118$, $211+70=281$, $485+164=649$, $1051+372=1423$, $2241+925=3166$.
  * Concentration at $|\mathcal{C}|_{\max}$: $\tfrac{768}{865},\tfrac{2048}{2091},\tfrac{40960}{50081},\tfrac{196608}{407233},\tfrac{3211264}{3804641},\tfrac{16777216}{33646849},\tfrac{50331648}{282265633},\tfrac{1509949440}{2481810241}$.
* **Exact form factors (tail convention, all-sector, units $\ln 2$, $M^{(w_C)}=M^{(w_U)}/2$):**

| $n$ | $M^{(w_U)}$ | $M^{(w_K)}$ | $M^{(w_E)}$ | $M^{(w_H)}$ |
| :---: | :---: | :---: | :---: | :---: |
| $3$ | $3264/865$ | $9504/865$ | $96/865$ | $3072/865$ |
| $4$ | $24832/6273$ | $1408/153$ | $1408/2091$ | $10240/6273$ |
| $5$ | $281920/50081$ | $694240/50081$ | $7840/50081$ | $135680/50081$ |
| $6$ | $2808192/407233$ | $7585344/407233$ | $212160/407233$ | $2079744/407233$ |
| $7$ | $29210048/3804641$ | $74587296/3804641$ | $2663136/3804641$ | $17679872/3804641$ |
| $8$ | $300392960/33646849$ | $767038208/33646849$ | $19632384/33646849$ | $178147328/33646849$ |
| $9$ | $2833063488/282265633$ | $7303749984/282265633$ | $16677792/21712741$ | $1757108736/282265633$ |
| $10$ | $27649976960/2481810241$ | $71155288000/2481810241$ | $2115650880/2481810241$ | $17046103040/2481810241$ |

* **Growth & `[EXT]` negative:** $M^{(w_U)}$ rises $3.77\to 11.14$ (max ratio $2.953$); widest ratio across all weights is $7.681$ ($w_E$, $n=10/3$), short of `[EXT]` $207$ ($\times 27.0$) and $3477$ ($\times 453.9$).

### FT.99 — Platonic form factors (tetrahedron & cube)
* **Exact form factors (tail convention, units $\ln 2$):**

| Skeleton / Sector | $w_U$ | $w_K$ | $w_C$ | $w_E$ | $w_H$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| tetra / all | $172800/35201$ | $566400/35201$ | $86400/35201$ | $12672/35201$ | $227328/35201$ |
| tetra / byp | $62208/15745$ | $27264/3149$ | $31104/15745$ | $12672/15745$ | $18432/15745$ |
| tetra / lock | $108/19$ | $420/19$ | $54/19$ | $0$ | $204/19$ |
| cube / all | $482089472/53648367$ | $2241319168/89413945$ | $241044736/53648367$ | $256135424/268241835$ | $2021359616/268241835$ |
| cube / byp | $655450624/82871211$ | $485339392/27623737$ | $327725312/82871211$ | $144068864/82871211$ | $202792960/82871211$ |
| cube / lock | $285644/30171$ | $285804/10057$ | $142822/30171$ | $6080/10057$ | $887972/90513$ |

* **Concentration & dominance:** $|\mathcal{C}|_{\max}$ weights: tetra $16384/35201=0.4654$, cube $67108864/804725505=0.0834$. Centre$+$hub $>$ endpoint dominance: tetra $64/100$ ($248/275=0.902$ weighted), cube $10\,052/11\,204$ ($3115352/3143459=0.9911$ weighted), polygons $3/9$ ($C_3$) $\to 2725/3165$ ($C_{10}$).
* **Ratios & integrity check:** cube/tetra $w_U=1.831$, max across weights $2.652$ ($w_E$ all-sector). Unreduced cube $\langle m_A^2\rangle$ sum $66438564864/804725505$ reduces by $\gcd=3$ to `FT.94(3)`'s $22146188288/268241835$.

---

## Family 5 — Audit Ledgers (`FT.81`, `FT.83`, `FT.84`, `FT.114`, `FT.120`)

### FT.81 — Particle-content census (Pass A; `[EXT]` comparison)
* **24-entry scorecard:** $10$ **PRESENT** (gluons $8$, $W^\pm$, $Z$, photon, confinement/singlet, $\theta_W/e$ relations, $G_N$, spin ladder, fermion/boson content, $D^\pm$), $6$ **PARTIAL** (Higgs doublet, quark triplet, lepton doublet, charged-lepton singlet, observable charge, EW VEV), $8$ **ABSENT** (neutrino, generations/flavour, CKM/PMNS/CP phase, Yukawa sector, chirality/Weyl, gauge anomalies, $\varTheta_{\mathrm{QCD}}$, spin-statistics).
  * Completeness: $13/24$ ($0.541\overline{6}$); gauge species $4/4$; fermion sector $3/16$ ($0.1875$).
* **Charge projection:** `[EXT]` SM quark charges $\{0,\pm\tfrac{1}{3},\pm\tfrac{2}{3},\pm 1\}$ project under `CT3.17`/`D3.9` singlets to mesons $\{-1,0,+1\}$ (exact match to `EM.9`) and baryons $\{-1,0,1,2\}$.
* **Frozen Parts 1–2 scan:** $0$ hits for Yukawa, neutrino, Weyl, CKM, PMNS, left/right-handed, $\gamma_5$, flavour, black hole, spin-statistics, $P_L,P_R$.

### FT.83 — Rung emergence ledger (Pass C)

| Rung $n$ | Active / trackable structure | Status |
| :---: | :--- | :--- |
| $0$ | $J^\pm$ seals ($\dim\mathcal{K}_0=6$) | Derived `[CT0.13, CT0.7]` |
| $1$ | $+G(5),W(3),H(1),D^+(1)$ ($\dim\mathcal{K}_1=16$) | Derived `[CT0.12, CT0.13]` |
| $2$ | $+\mathrm{EM}$ ($\dim\mathcal{K}_2=17$, $\alpha_{\mathrm{EM}}=\pi$, $q_{\mathrm{EM}}$) | Derived `[CT0.13, EM.9, EM.20]` |
| $3$ | $+\text{strong}$ ($\dim\mathcal{K}_3=25$, $N_{\mathrm{col}}=3$, $N_{\mathrm{gluon}}=8$, confinement) | Derived `[CT3.13, CT3.20, CT3.22]` |
| $\ge 4$ | $D^-$ absorption $O(n)=2^{n+1}-16$, $w=0$ dust, no gauge structure | Derived no-go `[CT0.11, CT4.1–CT4.5]` |

* **Parameter census:** the model declares $8$ internal configuration parameters $(g,g',\mathfrak{h},c_W,\varTheta,\varkappa,\beta,\alpha_\Omega)$ ($6$ dependent) and one dimensionful scale $\mathfrak{h}$, versus `[EXT]` SM's $19$ parameters ($13$ flavour alone).

### FT.84 — Deficit table and two-ceiling synthesis (Pass D)

| # | Deficit | Pre-Part-4 Status | Class |
| :---: | :--- | :--- | :--- |
| $1$ | Chirality (Weyl / projector) | $\omega$ vocabulary only `[D2.6]` | (iii) open (root) |
| $2$ | Yukawa sector / fermion masses | No read; no model parameter | (iii) open |
| $3$ | Three generations / flavour | No read | (iii) open |
| $4$ | CKM/PMNS mixing, CP phase | No read | (iii) open (needs $1,3$) |
| $5$ | Gauge-anomaly structure | Not poseable | (ii) blocked by $1$ |
| $6$ | Neutrino species / mass / mixing | No read | (iii) open (needs $1,3$) |
| $7$ | $\varTheta_{\mathrm{QCD}}$ / second scale | No read | (ii) no-go `[P1, P5]` |
| $8$ | Higgs as $4$ real dof | $\dim F_H=1$ | (ii) no-go `[CT0.12]` |
| $9$ | Fractional confined charges | Ternary read | (ii) partial no-go `[EM.9, CT3.22]` |
| $10$ | $|q|=2$ observable states | Single-chain read | (iii) open |
| $11$ | Spin-statistics | External | (iii) open `[FT.80(5)]` |
| $12$ | SM masses (any species) | Two ceilings proven | (ii) no-go `[FT.76(3), FT.79(2)]` |

* **Two-ceiling synthesis:** pole side bounded by cone angle ($m_{\mathrm{pole}}^2\le 4\hat{\mu}'^2$, max ratio $6.3925$); cover side bounded by edge cap ($K\le 3V/2$, cube max ratio $6$).

### FT.114 — Quarantined `[EXT]` audit: $\ell$-channel (`FT.113`)
* **Target (`[EXT]`):** $1 : 206.768 : 3477.2$ (exact fractions $25846/125$, $17386/5$).
* **Shortfalls against `FT.113`** ($r_2^2/r_1^2=206.770315972729\ldots$, $r_0^2/r_1^2=3477.472837104\ldots$; widths $<2^{-50}$):
  * $\text{shortfall}_{\mathrm{mid}} = 0.999988799297817\ldots$ ($1-\text{shortfall}\in(10^{-5}, 2\times 10^{-5})$; gap $>10^{-3}$).
  * $\text{shortfall}_{\mathrm{out}} = 0.999921541556935\ldots$ ($1-\text{shortfall}\in(7\times 10^{-5}, 9\times 10^{-5})$; gap $>10^{-1}$).
* **Verdict:** fails exact match at stated precision; relative proximity $<2\times 10^{-4}$; no `[EXT]` input enters `FT.109`–`FT.113`.

### FT.120 — Quarantined `[EXT]` audit: $q$-channel (`FT.119`)
* **Targets (`[EXT]`):** S1 ($\overline{\mathrm{MS}}$): $(1.273, 4.183, 162.5)\,\mathrm{GeV}$; S2 ($\overline{\mathrm{MS}}+$pole top): $(1.273, 4.183, 172.4)\,\mathrm{GeV}$; S3 (pole): $(1.67, 4.78, 172.4)\,\mathrm{GeV}$; light ratio box $m_u/m_d=0.462\pm 0.020$, $m_s/m_d\in[17,22]$; $m_{\pi^0}=134.9768\,\mathrm{MeV}$.
* **Scheme shortfalls against `FT.119(5)`** ($1 : 3.563695074946\ldots : 139.3386880284\ldots$):
  * S1: ratios $(3.285938\ldots, 127.6512\ldots) \implies$ shortfalls $(0.922058\ldots, 0.916122\ldots)$; $Q=0.662600\ldots$ ($B^2/A^2=1.97560\ldots$); anchored $m_2/m_3$ margin $0.0065<1\%$, $m_1/m_3$ margin $0.0838>5\%$.
  * S2: outer ratio $135.4281\ldots \implies$ shortfalls $(0.922058\ldots, 0.971934\ldots)$; $Q=0.669113\ldots$ ($B^2/A^2=2.01468\ldots$).
  * S3: ratios $(2.862275\ldots, 103.2335\ldots) \implies$ shortfalls $(0.803176\ldots, 0.740881\ldots)$; $Q=0.648359\ldots$ ($B^2/A^2=1.89015\ldots$).
  * All $6$ shortfalls $<1$; no scheme hits both ratios within $1\%$.
* **Exclusions & dimension check:**
  * *O3 (light triplet excluded):* $Q_{\mathrm{light}}\in(0.5461\ldots, 0.5804\ldots)<\tfrac{3}{5}<\tfrac{2}{3}$ ($B^2/A^2\in(1.25,1.5)$ vs $2$) across the entire box; $(A,B)=(1,\sqrt{2})$ excluded at every phase $\delta$.
  * *O4 (hadron range excluded):* hadron span $\le 11000/134.9768 = 81.495\ldots < 82 < 139.3387$.
  * *Unsquared trap rejected:* unsquared $r$ gives $1:14.3795:58.9701$ ($\ell$-channel) and $r_2/r_1=1.8878$ ($q$-channel); only $r^2$ survives.

---

## Family 6 — Topology-Blind Cells (`FT.105`)

### FT.105 — First-principles topology census and budget regularization
* **Polya (all graphs, $n=1..8$):** $g(n)=(1, 2, 4, 11, 34, 156, 1044, 12346)$.
* **Euler inversion (connected graphs, $n=1..8$):** $c(n)=(1, 1, 2, 6, 21, 112, 853, 11117)$ (explicit canonical enumeration matches through $n=5$).
* **Budget $B=4$:** $|\mathcal{G}_4|=10$ cells, $E=(0,1,2,3,3,3,4,4,5,6)$, total configurations $\sum_{\Gamma\in\mathcal{G}_4}2^{2E(\Gamma)}=5845$.
* **New-cell covering counts `(byp, lock)`:** digon $(1,0)$, $P_3$ $(3,1)$, $C_3$ $(7,3)$, $P_4$ $(7,4)$, $K_{1,3}$ $(9,2)$, $C_4$ $(19,6)$, paw $(29,4)$, diamond $(45,10)$, tetra $(85,16)$.

---

## §Consumption — Cell-to-Era Index

| Cell | Configuration Space | Primary Tabulated Output | Part-4 Consumption |
| :--- | :--- | :--- | :--- |
| `FT.28` | 2-vertex digon $\Sigma_{\min}$ | Minimal fermion card ($E_{\mathrm{int}}=2$) | Base card grammar & junction kernel (`Def-BM.2`) |
| `FT.32` | Unidirectional cycles $\Sigma_L$ | Mass/winding ladder ($m_{\mathrm{hid}}=L\ln 2/\mathfrak{h}$) | Winding summands (`FT.34(3)`, `BM.2`) |
| `FT.35` | Composite floor $\Sigma_{12}$ | First colour-active ($\dim 18$) & $D^-$ ($O=16$) cell | Neutral/unit baryon cell (`BM.17`, `BM.26`) |
| `FT.42` | Five Platonic skeletons | Full card table ($E_{\mathrm{int}}, O(2d), g(V), \Pi$) | Symmetric composite pool & 3 mass floors (`Def-BM.14`) |
| `FT.43` | Per-solid winding lattices | $F-1$ reads, index $2^{F-1}$ | Composite winding bookkeeping |
| `FT.44` | Dual solid pairs | $m_{\mathrm{hid}}/\Pi$ degeneracy, finer-ledger splits | Multiplet splitting template & universal taxonomy law |
| `FT.45` | Bidirectional polygons $P_n$ | Walk rank $n+1$, 4 minimality regimes | Unbounded chain family & flicker limit anchor |
| `FT.49` | Tetrahedron face $\Sigma_\triangle$ | $\Theta_{\mathrm{int}}\in 4\mathbb{Z}$, $\mathfrak{u}(6)$ boundary, $\varepsilon$-seal | Baryon-type sealing-phase reference (`BM.2(1)`) |
| `FT.50` | Glued patches (bowtie, double-$\triangle$) | Junction saturation & $\mathbb{Z}_2$-rank gluing | Multi-face skeleton composition (`BM.2(3)`) |
| `FT.51` | Polygon closed walks / $D_n$ | Dihedral necklaces $M(n,k)$, register product | Sector degeneracy pool (`Def-H.32(4)`) |
| `FT.63` | Platonic physical cards | Spin, charge, parity, holonomy, $D_S$, binding | Constituent data & 6-state defect spectrum (`BM.60`) |
| `FT.64` | Platonic loop lattices | Filter chain `F0–F8`, $A_S(K)$, R0/R1/R2 minima | Admissibility grammar & cover substrate |
| `FT.65` | Loop classes / $\operatorname{Aut}$ | $M_S(K), M^+_S(K)$, 12-row master loop table | Multiplicity bookkeeping & state counts |
| `FT.69` | Platonic cover patterns | Octa/dodeca/icosa covers, cycle-alternation lemma | Amplitude-layer census & hub dissolution |
| `FT.76` | Platonic defect multiplets | Variant (A)/(B) tables, ceiling $[0,4\hat{\mu}'^2]$ | Pole mass cells & hard ceiling (`BM.79`, `A-BM.11`) |
| `FT.78` | Tetra/cube covers / $\operatorname{Aut}$ | $70/7$ (tetra), $33\,564/264$ (cube), chirality pairs | Cover-class conditioning substrate |
| `FT.81` | Corpus read classes vs `[EXT]` | $13/24$ scorecard, charge projection | Read-class grammar & P1/P5 audit template |
| `FT.83` | Rung activation $n=0..\ge 4$ | Mask flag $(6,16,17,25)$, parameter census | Rung-3 colour & $n\ge 4$ lock activation map |
| `FT.84` | Deficit & ceiling taxonomy | 12 ranked deficits, two-ceiling synthesis | Ceiling constraints & deficit closure tracking |
| `FT.96` | Cover orbits under $R\mapsto R^{\mathrm{T}}$ | $6$ (tetra), $153$ (cube) reversal classes | Parity-tagged cover cells (`FT.137`) |
| `FT.98` | Polygons $C_3..C_{10}$ form factors | Exact Fraction $M$-tables, max ratio $7.681$ | Linear size-bound range checks |
| `FT.99` | Tetra/cube form factors | Exact Fraction $M$-tables, dominance census | Symmetric-skeleton form-factor range checks |
| `FT.105` | Connected graphs to $V\le 8$ | Polya $g(n)$, Euler $c(n)$, $B=4$ cover table | Topology-blind path-integral pool (`Def-H.32(1)`) |
| `FT.114` | $\ell$-channel vs `[EXT]` leptons | Shortfalls ($<2\times 10^{-4}$ margin) | Quarantined comparison template |
| `FT.120` | $q$-channel vs `[EXT]` S1/S2/S3 | Shortfalls, O3 light-triplet & O4 hadron exclusions | Scheme-dependence & exclusion record |
```[cite: 17]
