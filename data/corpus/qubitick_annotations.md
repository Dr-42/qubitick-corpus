# $\langle qu(b(i(t|t)ick)) \rangle$ — Names & Prose

One `Name:` and one `Phys.`/`Math.` line per block. 


| block | name | field |
|---|---|---|
| A.1 $\mathfrak{E}$ | Realm | Phys. |
| A.2 $\Phi_0$ | Capacity | Math. |
| A.3 $\tau,\mathfrak{L}$ | Registration | Phys. |
| A.4 $\|\cdot\|$ | Counting | Math. |
| A.5 $\infty_{\mathfrak{E}}$ | Completion | Math. |
| A.6 $\mathcal{U}_\odot$ | Realisation | Phys. |

---

## BT — Bitic Strata: Strata 0 at Era 0
**M.BT.0.1** $\mathrm{PA}$ — **Recursion** · Math.

A function out of the tick ledger is fixed once its value at the zero tick and one step from each value are fixed, and nothing else is.

**M.BT.1.1** $\mathrm{ZFC}$ — **Separation** · Math.

A subset of a set may be specified by any condition on its elements, and the result is a set.

**M.BT.2.1** $\mathrm{ST}$ — **Stone Representation** · Math.

Every Boolean algebra is a field of sets: some set has enough points to separate its elements, and the algebra embeds in that set's power set preserving the operations and both bounds.

**M.BT.2.2** $\mathrm{FTA}$ — **Fundamental Theorem** · Math.

Every non-constant complex polynomial has a root, which closes the complex numbers algebraically.

**M.BT.3.1** $\mathrm{LA}$ — **Rank and Nullity** · Math.

For a finite-dimensional domain the kernel and the image share the dimension between them, leaving nothing over.

**M.BT.3.2** $\mathrm{HR}$ — **Haar Measure** · Math.

A group carries exactly one probability measure invariant under its own action, and on an infinite group its points weigh nothing.

**M.BT.3.3** $\mathrm{SC}$ — **Schur Scalar** · Math.

An operator commuting with an irreducible action is a scalar, which is what makes the commutant of an irreducible representation one-dimensional.


**A.1 — Realm** · Phys.

Events form a Boolean ring under $\cap$ and $\Delta$, with $\emptyset$ empty and
$\mathcal{K}$ the top. Edges are countably many pairwise disjoint atoms, each a directed pair of distinct vertices.

**A.2 — Capacity** · Math.

Every pair of distinct vertices carries one unit of capacity, one qubit. That unit is what completes to sixteen: a single qubit is where the counting meets the complex numbers, and the real registers that can see it number sixteen. The phase alphabet is $\{0, \pi\}$ with signs $+1$ and $-1$, the two phases mutually exclusive, and the capacity
unit is a scalar rather than the event top.

**A.3 — Registration** · Phys.

Time is a pointed successor structure: $\tau_0$ has no predecessor, ${}^+$ is injective, and $\tau$ is generated from $\tau_0$. Each tick registers a finite event, the ledger keeps the registered part, and every finite event is registered at some tick.

**A.4 — Counting** · Math.

The count of a finite event is the tick at which it is first completely registered. Each
registered event has exactly one count.

**A.5 — Completion** · Math.

The complement of the ledger in the top is non-empty, so the ledger never exhausts
$\mathcal{K}$. Every real edge is either registered whole or not at all.

**A.6 — Realisation** · Phys.

The observed universe is the ledger and a valid solution of the laws. At least two distinct solutions exist, and an unregistered or degenerate universe refutes the axioms.

**D.BT.0.1** $\leftrightarrow$ — **Equivalence** · Phys.

The equivalence $\leftrightarrow$ holds where two events agree: the complement of their symmetric difference.

**D.BT.0.2** $\neg$ — **Complement** · Phys.

$\neg$ is the complement in the top, the event of everything $a$ is not.

**D.BT.0.3** $\wedge$ — **Conjunction** · Phys.

$\wedge$ is the ring product: the event where both $a$ and $b$ hold.

**D.BT.0.4** $\subseteq,\cup$ — **Containment and Union** · Phys.

$\subseteq$ is containment through the ring product, $\subset$ its strict form, and $\cup$ the join of two events.

**D.BT.0.5** $+,\cdot,\le,\tau_+$ — **Tick Arithmetic** · Math.

Addition and multiplication on ticks are defined by recursion from $\tau_0$, $\le$ is the order they induce, and $\tau_+$ is $\tau$ without $\tau_0$.

**D.BT.0.6** $|\cdot|$ — **Size** · Math.

The size of a finite event is the number of distinct edges it is the sum of, and the empty event has size $\tau_0$.

**D.BT.0.7** $\Gamma,\nu_{\mathcal{R}}$ — **Tick Graph** · Phys.

Each tick carries the graph of its vertices and the edges already registered, and $\nu_{\mathcal{R}}(t)$ counts the edges that tick adds.

**D.BT.0.8** $\Xi_k$ — **Degrees** · Phys.

$\partial^{\leftarrow}_E$ and $\partial^{\rightarrow}_E$ count a vertex's incoming and outgoing edges, $n_E$ their sum, and $\Xi_k$ collects the tick pairs that sum to $k$.

**D.BT.0.9** $S_\Xi$ — **Degree Census** · Math.

The census sums the degree-sums up to $n$, each weighted by one factor of $|\Phi_0|$ per unit of $k$.

**T.BT.0.1** $\mathfrak{E}$ — **Growth and Split** · Phys.

Events commute and absorb the empty event. The ledger at the next tick is the previous ledger united with what that tick registers, it grows by exactly the new edges, and it is disjoint from the complement while together they make the top.

**T.BT.0.2** $\tau,\|\cdot\|$ — **Tick Count** · Math.

Ticks are the naturals with their order. Ledger size is the running sum of new edges, each registered event has exactly one count, only the empty event counts at $\tau_0$, and counts add by maximum over unions.

**T.BT.0.3** $\Gamma_6$ — **Six Edges** · Phys.

Any six distinct edges satisfy the four ring identities of intersection and symmetric difference.

**T.BT.0.4** $S_\Xi$ — **Census Closed Form** · Math.

The weighted census of degree sums evaluates in closed form to $n \cdot 2^{n+1}$.

---

**T.BT.0.5** $\tau_0,+$ — **Left Identity** · Math.

The ledger's recursion acts on the right, so adding the zero tick on the left is a theorem rather than a definition, and the same induction carries a successor across a sum. Both are the first two steps any account of counting takes.

**T.BT.0.6** $\tau,+$ — **Addition Commutes** · Math.

Laying two ledgers side by side does not depend on which is laid first, so the order of a sum carries no information about either ledger.

**D.BT.1.1** $\mathbb{Z},\mathbb{Q}$ — **Numbers** · Math.

Every integer is a difference of ticks, and every rational a ratio of integers; the rational shares $\Delta_{m-1}(\mathbb{Q})$ are the non-negative $m$-tuples summing to one.

**D.BT.1.2** $D_\tau$ — **Census Mean** · Math.

The census mean $D_\tau(n)$ is the weighted degree census divided by the tick.

**D.BT.1.3** $\mathfrak{G}_{<\omega}$ — **Acyclic Graphs** · Math.

Finite directed graphs on the vertex set, without self-loops and without directed cycles.

**D.BT.1.4** $\partial_s,\mathcal{F}$ — **Flow** · Math.

A weighted acyclic graph carries a displacement in the vertex module; the vertices where it is non-zero are the boundary, the rest interior, and $\mathcal{F}$ is the balance condition on the interior.

**D.BT.1.5** $\sim_\partial,\Delta|\mathfrak{L}|$ — **Flow Equivalence** · Math.

Two weighted graphs are flow-equivalent when both balance and carry the same displacement; their ledger difference is the difference of edge counts.

**D.BT.1.6** $\Omega_N$ — **Realisation Count** · Math.

$\mathcal{C}_N(\beta)$ collects the acyclic graphs with at most $N$ edges that realise the displacement $\beta$, and $\Omega_N(\beta)$ counts them.

**D.BT.1.7** $\circ,\Omega^\perp$ — **Flow Join** · Math.

Two flows compose when their interiors and edges are disjoint, the join concatenating them through the meeting point, and $\Omega^\perp$ counts the compatible pairs.

**T.BT.1.1** $\mathbb{Q}$ — **Ordered Field** · Math.

Ticks embed in the integers and the integers in the rationals, and the rationals are an ordered field: every non-zero element is invertible, order survives translation, and a product of non-negatives is non-negative.

**T.BT.1.2** $D_\tau$ — **Mean Doubling** · Math.

The census mean is exponential in the tick, $2^{n+1}$.

**T.BT.1.3** $\Omega_N$ — **Rational Weights** · Math.

A graph whose displacement is unreachable with integer edge weights is reachable with rational ones, a second acyclic graph realises the same displacement at three fewer edges, and the realisation count stays at least two.

**T.BT.1.4** $\circ$ — **Join Laws** · Math.

Composition of flows is balanced, additive in displacement and in edge count, respected by flow equivalence, and the realisation count of a sum is at least the count of compatible pairs.

**D.BT.2.1** $\mathfrak{B}_\omega$ — **Bounded Events** · Math.

A bounded event is one inside the ledger that is finite, or whose difference from the ledger is finite; $\mathbb{E}_{\mathfrak{L}}$ is the set of edges the ledger has registered.

**D.BT.2.2** $\widehat{\mathfrak{L}}$ — **Stone Space** · Math.

The points are the ultrafilters on the bounded events: $\mathfrak{u}_e$ is generated by the edge $e$, $\mathfrak{u}_\infty$ collects the events co-finite in the ledger, and the sets $U_a$ of points containing $a$ generate the Stone topology.

**D.BT.2.3** $\mathbb{R},S_N$ — **Dedekind Reals** · Math.

The reals are the Dedekind cuts of the rationals — non-empty, not all of $\mathbb{Q}$, downward closed, without greatest element — the simplex over $\mathbb{R}$ is the real shares, and $S_N$ is the logarithm of the realisation count.

**D.BT.2.4** $\mathbb{C}$ — **Complex Numbers** · Math.

The complex numbers are the reals adjoined a square root of minus one; $i$ is the class of $X$ with argument $\pi/2$, conjugation flips the sign of the imaginary part, and the squared modulus is a number times its conjugate.

**T.BT.2.1** $\widehat{\mathfrak{L}}$ — **One-Point Compactification** · Math.

With infinitely many registered edges the space is one point per edge together with a single point at infinity, the limit of the edge points, and the bounded events are exactly its clopen subsets.

**T.BT.2.2** $\mathbb{R},S_N$ — **Complete Order** · Math.

The reals are order-complete, so every non-empty set bounded above has a least upper bound and the rational simplex closes to the real one. The log-count is at least $\ln 2$ from six edges on, and is subadditive across a composition.

**T.BT.2.3** $\mathbb{C}$ — **Algebraic Closure** · Math.

The complex numbers are algebraically closed, conjugation is their only automorphism over the reals, and each binary phase exponentiates to a real sign fixed by conjugation.

**D.BT.3.1** $\mathcal{H}_q,\mathcal{D}_1$ — **Qubit State Space** · Math.

Each site carries the two-dimensional space spanned by the two orthonormal phases, and a pair of sites their tensor product. $\mathcal{D}_1$ is the unit-trace positive operators, $\mathcal{D}_1^+$ the strictly positive ones, and a projection $\Pi$ reads an operator by trace.

**D.BT.3.2** $\sigma_\mu,S,T$ — **Pauli Basis and Swap** · Math.

The four Pauli matrices with the identity span the single-site Hermitian operators; $\mathbb{S}$ swaps the two sites and $S$ conjugates by it, $\vartheta$ twists an operator by the antisymmetric form and $T$ applies that twist to both sites, with $\eta$ the Lorentzian signature.

**D.BT.3.3** $\mathrm{SU}(2),\mu_\star,\mathcal{T}$ — **Unitary Action** · Math.

$\mathrm{SU}(2)$ acts on a site's state space by unitary conjugation; $\mu_\star$ is its Haar measure, and a unitary drawn from that measure and not itself registered acts through $\mathcal{T}_U$.

**D.BT.3.4** $\Pi_{\mathcal{V}},p_{\mathcal{V}}$ — **Vacuum Weight** · Phys.

The pair's space splits into the symmetric and antisymmetric parts under the swap; $p_{\mathcal{V}}$ is the weight a state carries in the antisymmetric part.

**D.BT.3.5** $C_{\mathfrak{q}},O$ — **Capacity and Overflow** · Math.

The capacity is the real dimension of the pair's Hermitian operators, and the overflow is how far the rung count at a tick exceeds it.

**T.BT.3.1** $\mathcal{H}_q$ — **Site Dimensions** · Math.

Each site's space is two-dimensional and a pair's is four; the pair's state space is non-empty, and its diagonal is the three-simplex — rational shares closing to real ones.

**T.BT.3.2** $C_{\mathfrak{q}},O$ — **Capacity Sixteen** · Math.

The capacity is sixteen; the rung count stays within it only up to tick three, and the overflow is zero there and jumps to sixteen at tick four.

**T.BT.3.3** $S,T$ — **Swap and Twist Laws** · Math.

The pair's space splits into symmetric and antisymmetric parts of dimensions three and one. Swap and twist are involutions that commute, the twist reverses products, it commutes with every $\mathrm{SU}(2)$ conjugation, and the signature gives three space directions to one time.

**T.BT.3.4** $\rho_\circ,\mathcal{T}$ — **Maximally Mixed** · Phys.

The Haar measure on $\mathrm{SU}(2)$ is unique, its conjugation action is invertible and trace-preserving and is almost never an involution, and averaging any pair state over both sites leaves the maximally mixed state. The tick structure admits no reversal.

**T.BT.3.5** $p_{\mathcal{V}}$ — **Vacuum Extremes** · Phys.

The only operators commuting with every $\mathrm{SU}(2)$ conjugation are the two sector projections; the vacuum weight lies in the unit interval, is a quarter at the maximally mixed state, and reaches both zero and one.

---

## QB — Qubitic Strata: Strata 1 at Era 0
**M.QB.0.1** $\mathrm{SO3}$ — **Spin Cover** · Math.

Conjugation by a unitary of determinant one is a rotation, every rotation arises that way, and the two unitaries that give the same rotation are opposites: the cover is two to one.

**M.QB.2.1** $\mathrm{GB}$ — **Gauss Bonnet** · Math.

The curvature of a closed surface integrates to a fixed multiple of its Euler characteristic, so the integral is a topological invariant.

**M.QB.2.2** $\mathrm{AN}$ — **Mean Value** · Math.

A differentiable function attains its average slope somewhere inside the interval, which is what converts a local derivative into a global bound.

**M.QB.2.3** $\mathrm{JN}$ — **Convexity Gives the Mean Bound** · Math.

For a convex function the value at a weighted mean of points is at most the weighted mean of the values, with no hypothesis beyond convexity and unit total weight.


**D.QB.0.1** $\mathcal{E}_{st},f_{AB}{}^C$ — **Signed Eigenspaces** · Math.

$\mathcal{E}_{st}$ is the part of the pair's Hermitian operators that the swap multiplies by $s$ and the twist by $t$, and $f$ holds the structure constants of the resulting algebra.

**D.QB.0.2** $E_0,\Sigma,W_i,J_i,K_i,E^{ij}$ — **Sixteen Generators** · Math.

The pair's operators are generated by the identity, $\Sigma$, the three triples $W$, $J$, $K$, the symmetric $E^{ij}$ and its traceless part.

**D.QB.0.3** $\mathfrak{P}_4,\mathfrak{F}_4,\gamma_{\mathcal{F}}$ — **Clifford Frames** · Math.

The fifteen Pauli products other than the identity; a frame is four of them anticommuting pairwise, its product is a chirality element that squares to the identity and is traceless, and the two projections are its halves.

**D.QB.0.4** $\mathcal{R},\mathcal{V},\alpha$ — **Real and Virtual Pairs** · Phys.

A pair is real when its vacuum weight lies within $\varepsilon_q$ of either end of the unit interval, and virtual otherwise; the registered count is kept per site and in total, and the phase is $0$ at the lower end and $\pi$ at the upper.

**D.QB.0.5** $\Phi,\sigma_e,V_n,\mathcal{G}_n$ — **Phase and Degree** · Phys.

Each real edge carries a binary phase and its sign; $V_n$ collects the sites of degree $n$, and $\mathcal{R}_\to(p)$ the real edges leaving $p$.

**D.QB.0.6** $\mathcal{H}_{\mathfrak{s}}^{(n)}$ — **Site Space** · Math.

At degree $n$ a site carries an $n$-dimensional complex space.

**T.QB.0.1** $\eta,\mathfrak{o}$ — **Twist Classes** · Math.

A signature with one distinguished axis gives a twist that is unchanged by an overall sign flip and commutes with the swap; the three spatial choices form one orbit and the timelike choice forms its own.

**T.QB.0.2** $\mathcal{E}_{st}$ — **Four Sectors** · Math.

The pair's Hermitian operators split into the four signed sectors, of dimensions seven, three, three and three.

**T.QB.0.3** $\mathfrak{B}_{16}$ — **Sector Membership** · Math.

The identity, $\Sigma$ and the traceless $\hat{E}$ sit in the doubly-even sector, each of $W$, $J$, $K$ in one mixed sector, and the sixteen of them span the Hermitian operators.

**T.QB.0.4** $\mathbb{S},\Pi_{\mathcal{R}},\Pi_{\mathcal{V}}$ — **Sector Projections** · Math.

The swap is the average of the identity and $\Sigma$; the sector projections have traces three and one, and an operator is swap-invariant exactly when it commutes with the swap.

**T.QB.0.5** $E_0,W_i$ — **W Triplet** · Math.

The identity commutes with everything, and the three $W$ close on themselves with the antisymmetric structure constants, forming a copy of $\mathfrak{su}(2)$.

**T.QB.0.6** $\Sigma$ — **Sigma Brackets** · Math.

Bracketing with $\Sigma$ rotates $J$ into $K$ and back at equal rate, and annihilates the $W$.

**T.QB.0.7** $J_i,K_j$ — **Bracket Table** · Math.

$J$ and $K$ each close as an $\mathfrak{su}(2)$ on the same structure constants as $W$, their mixed bracket mixes $\Sigma$ with $E$, and $W$ rotates both.

**T.QB.0.8** $\mathfrak{u}(4)$ — **Unitary Algebra** · Math.

Under the bracket $-i[\cdot,\cdot]$ the Hermitian operators are $\mathfrak{u}(4)$, with the identity as centre; the traceless part is $\mathfrak{su}(4)$, of dimension fifteen.

**T.QB.0.9** $\mathcal{E}_{++}$ — **Even Sector Algebra** · Math.

The doubly-even sector is a singlet, a five-dimensional part and another singlet, and the $W$ rotate the five.

**T.QB.0.10** $\mathfrak{F}_4$ — **Thirty Frames** · Math.

There are thirty frames. Each gives a chirality element that is Hermitian, involutive and traceless, anticommutes with its frame, and whose frame generates a real Clifford algebra of signature four-zero.

**T.QB.0.11** $\mathcal{R}\sqcup\mathcal{V}$ — **Exclusive Split** · Phys.

Every ordered pair of distinct sites is real or virtual, never both, and both outcomes occur.

**T.QB.0.12** $\varepsilon_q$ — **Threshold** · Phys.

With nothing yet registered every pair sits at the maximally mixed state and is virtual. The threshold lies in the lower quarter with the two windows disjoint, and a zero threshold admits only the two exact extremes.

**T.QB.0.13** $\Phi$ — **One Phase Bit** · Phys.

The edge phase exponentiates into a sign and nothing more: its values are exactly the two phases, and the alphabet carries one bit.

**T.QB.0.14** $\mathcal{R}_\to$ — **Edge Routing** · Phys.

An edge leaves a site exactly when it is routed by the degree of its target together with its phase.

**T.QB.0.15** $n_{\max},N_{\mathrm{c}}$ — **Degree Ceiling** · Phys.

A site's degree stays within the capacity exactly while it is at most three, the largest internal dimension is three, and the degree is at least twice the number of distinct neighbours — so a site shared by two pairs overflows.

**D.QB.1.1** $g_{\mu\nu},\Upsilon,\mathfrak{h},\mathfrak{h}$ — **Emergent Metric** · Phys.

The eight model parameters $\mathfrak{h}, g, g', c_W, \varTheta, \varkappa, \beta, \alpha_\Omega$ are declared in the type, and a pair's two sector components supply the volume and the shape from which the lapse, the shift and the spatial metric are read off. The tick scale is the informational distance across one step, a field $\mathfrak{h}(e) := \Omega(e)\,\mathfrak{h}$ whose calibration value $\mathfrak{h}$ at $\Omega = 1$ — where informational and metric distance agree — fixes Newton's constant, which remains constant and never varies; dimension is carried by that length with $c$, $\hbar$ and $k_B$ at one, the lapse and its logarithm being dimensionless; $\Upsilon$ is the logarithm of the lapse.

**D.QB.1.2** $\delta h,J^\pm,\mathfrak{C}(\mathcal{R})$ — **Chains** · Phys.

An edge runs from its source to its target, and a path's step count is the number of real edges it uses; the two transitions add or remove an edge. A chain is a finite edge set with signs, junction labels and times, balanced when those labels occur equally often with both signs, and the global time is the running tick total.

**D.QB.1.3** $\mathcal{P}_{\mathcal{R}},ds^2,\widehat{ds}^{\,2},\widehat{ds}_0^{\,2},\widehat{ds}_{\bar{g}}^{\,2},\mathrm{Hol}$ — **Paths and Holonomy** · Phys.

A path is a finite chain of real edges with matching endpoints, closed when it returns to its source and balanced when its junctions balance; each edge carries a length from the metric, normalized two ways: $\widehat{ds}^{\,2} = \widehat{ds}_0^{\,2}$ against the universal proper quantum $\mathfrak{h}^2$, and $\widehat{ds}_{\bar{g}}^{\,2}$ against the local tick scale $\mathfrak{h}(e)^2$ — the background step ratio, which reads the background metric per cell. The two normalizations vanish together with $ds^2$, so the null set and the holonomy are untouched by the scale. A path accumulates that length as its winding and the edge angles against it as a spatial phase, whose exponential is the holonomy; the zero-length paths then split by the degree of the vertices they meet.

**D.QB.1.4** $f_v,\aleph,q_{\mathrm{EM}},G,\mathcal{J}$ — **Flux and Charge** · Phys.

A vertex carries a flux, the difference of its outgoing and incoming signs, and a magnitude taken from it; a chain's charge is the flux difference between its endpoints. Each edge carries a phase factor from its sign and its winding, and the chain product weights the two junction orientations differently.

**D.QB.1.5** $\mathbf{F},\mathcal{K}_n,\mathcal{P}_M^{(n)}$ — **Field Content** · Phys.

The nine interfaces are assembled into four signed sectors together with a vacuum part, and $\mathbf{F}$ bundles them; the projectors select the part available at each degree. The locked-pole ambient field reads the lapse squared times the vacuum value: at a point the read is $\Omega(x)^2\varTheta_\star^{(0)}$, where the conformal factor is the lapse of the phase identity, one object shared with the gravitational read (T.HD.14.4, T.HD.14.7).

**D.QB.1.6** $w,Z,\mathfrak{U}_\star$ — **Weights and Poles** · Phys.

A chain's weight multiplies its edge factors against the junction signs, and summing over all chains gives the partition function. The poles of its resolvent are read as squared masses, and $\mathfrak{U}_\star$ keeps the closed balanced chains that survive the projector.

**D.QB.1.7** $W^\pm,Z,A,B,M,\Pi_{\mathcal{C}}$ — **Boson Mixing** · Phys.

The charged bosons are the two combinations of $W_1$ with $W_2$, and the neutral pair is the Weinberg rotation of $W_3$ against hypercharge. On a colour triple the antisymmetric combination is the baryon and the trace the meson, and a chain seals a region when its colour boundary is empty.

**D.QB.1.8** $\omega,\Theta_{\mathfrak{L}},\mathfrak{M}$ — **Parity and Time Reversal** · Phys.

Parity is the derived involution, pairing the reversal of the pair with the conjugation of the weights; its charge flip and its exchange of the two charged bosons are consequences shown in T.QB.1.6, not part of its definition. Ledger reversal reverses chains, exchanges the transitions and conjugates the weights. The graded matrix is Hermitian exactly when its diagonal blocks are, and it carries a supertrace.

**T.QB.1.1** $J^\pm$ — **Ladder Steps** · Phys.

Adding an edge raises the registered count, the step count and the tick count together by one each; removing one lowers all three.

**T.QB.1.2** $\delta h,\delta\tau$ — **Energy Bound** · Phys.

A path of distinct real edges carries one bit per edge and at most four steps per tick, so its energy is bounded by whichever of the two is the smaller.

**T.QB.1.3** $P,\pi$ — **Sign Independence** · Phys.

The product of edge signs and the junction parity are independent: chains occur with equal parity and opposite product, and the other way round, and from four edges on every combination is attained.

**T.QB.1.4** $C_{\mathfrak{q}},\mathbf{F}$ — **Sector Dimensions** · Phys.

The four signed sector bundles are the four signed eigenspaces, their interfaces of dimensions three, three, five, three, one and one summing to the capacity of sixteen.

**T.QB.1.5** $\mathcal{A}(n),\mathcal{K}_n$ — **Interface Ladder** · Phys.

The interfaces available at a site grow with its degree: the two transitions first, then gauge, weak, Higgs and one chirality, then the electromagnetic interaction at two and the strong at three, with the second chirality from four onward — nested all the way.

**T.QB.1.6** $\omega,\Theta_{\mathfrak{L}}$ — **Four Involutions** · Math.

The swap and the twist generate a four-element group, and the twist reverses the order of products so it is not itself multiplicative. Parity — the pair reversal composed with weight conjugation — reverses the charge's endpoint read and conjugates the charged bosons into each other, both derived from the spin-difference charge and the su(2) combination, and it commutes with ledger reversal, so the two involutions generate another four-element group.

**T.QB.1.7** $\mathcal{U}_\odot$ — **Ledger Solution** · Phys.

The observed universe is a valid ledger of the law ring generated by the field content and the mass operator; were it not, the axioms together with the real/virtual split and the weight rules would fail.

**D.QB.2.1** $S_0,K,\tilde{\mathcal{T}}_\gamma,V$ — **Entropy and Thermal Map** · Phys.

Entropy is the von Neumann entropy of a state and $K$ its negative logarithm, centred so as to be traceless. The thermal map rescales a state by its own exponential weight normalised over the trace, with $\gamma$ the read-off $1 - 4\varepsilon_q$; $V$ is the squared length and $\mathbb{V}_\rho$ the variance in a state.

**D.QB.2.2** $\delta\rho,S(\cdot\|\cdot),\Delta S_2,\Delta S,V_\Sigma,\phi_\gamma$ — **Splitting Functional** · Phys.

A state's deviation from the maximally mixed one has a squared length, and the relative entropy measures it at second order by twice that length. A site sums the relative entropies to its virtual partners into a splitting that serves as a squared mass, with $\phi_\gamma$ the potential whose curvature drives it.

**T.QB.2.1** $\rho_\circ,S_0$ — **Maximum Entropy** · Phys.

With nothing yet registered every pair is virtual and maximally mixed, and the maximally mixed state is the unique state of greatest entropy.

**T.QB.2.2** $V,\phi_\gamma$ — **Variance Vanishes** · Phys.

The variance of the centred logarithm vanishes exactly at the maximally mixed state, is unchanged by every $\mathrm{SU}(2)$ conjugation, and never increases under a thermal step; the decrease is measured by the sum of $\phi_\gamma$ over the deviation's spectrum.

**T.QB.2.3** $V'$ — **Thermal Contraction** · Phys.

One thermal step contracts the variance by the square of $1 - \gamma/4$ to the stated order — at unit $\gamma$, a factor of nine sixteenths.

**T.QB.2.4** $K',Z_\gamma,\mathfrak{L}$ — **Logarithm Shift** · Phys.

A thermal step shifts the negative logarithm by a linear term and a normalisation, the normalisation bounded above and equal to one only at the maximally mixed state. Iterating the step over the ledger's own registration count contracts the variance by that same factor to the power of the tick total.

**T.QB.2.5** $\Delta S_2$ — **Quadratic Entropy** · Phys.

Expanded in the fifteen frame directions, the second-order entropy is half the squared coefficient vector, and to that order it agrees with the relative entropy and with an eighth of the variance.

**T.QB.2.6** $\Delta S(q),V_\Sigma$ — **Site Summation** · Phys.

A site's splitting is the sum over its virtual partners of their second-order entropies, so with at least one partner it is their count times their mean, and with none it vanishes. The variance sum follows the same pattern and drops by a fixed fraction of the splitting under a thermal step.

**T.QB.2.7** $\delta\rho',\mathcal{E}_{++}$ — **Thermal Affine Map** · Phys.

To second order a thermal step is affine in the deviation: it scales by $1 - \gamma/4$ and subtracts a traceless quadratic correction. That correction is positive semidefinite, and it lands in the doubly-even sector whenever the deviation lies in one sector.

---

## BO — Bosonic Strata: Strata 2 at Era 1
**M.BO.0.1** $\mathrm{DG}$ — **Divergence Free Einstein** · Math.

The Einstein tensor has no divergence, which is what lets a conserved source be matched to the geometry.

**M.BO.1.1** $\mathrm{CM}$ — **Binomial Theorem** · Math.

A power of a sum distributes over the pairs of exponents that add to it, with the pair count as coefficient.

**M.BO.1.2** $\mathrm{GT}$ — **Lagrange** · Math.

A subgroup's size divides the group's, so the order of any element divides the order of the group.

**M.BO.4.1** $\mathrm{PR}$ — **Additive Expectation** · Math.

Expectation of a finite sum is the sum of the expectations, with no independence hypothesis.

**M.BO.4.2** $\mathrm{PL}$ — **Contraposition** · Math.

Denying the consequent denies the antecedent, and nothing else follows from an implication: affirming the consequent proves nothing.


**D.BO.0.1** $\Gamma,R,G$ — **Curvature** · Phys.

The connection is the one built from the metric, and its defect against the reference connection carries the conformal factor. Curvature is that connection's Riemann tensor, contracted to Ricci and to the scalar curvature, and the Einstein tensor is its trace-reversed form.

**D.BO.0.2** $\bar{G}^{(1)}$ — **Linearised Einstein Tensor** · Phys.

On a flat background the Einstein tensor is expanded to first order in the perturbation, which is taken transverse and traceless, and the expansion is the linearised operator acting on that perturbation.

**D.BO.0.3** $S_{\mathrm{eff}},T_{\mu\nu}$ — **Effective Action** · Phys.

Summing the weights over the chains that produce a given metric gives the partition function, whose logarithm is the effective action; the stress tensor is what the metric variation of the matter part returns.

**D.BO.0.4** $\mathcal{H}_{\mathfrak{L}},|\Psi\rangle$ — **Ledger Hilbert Space** · Phys.

Chains are given an inner product through the reversal, the null combinations are quotiented out, and the resulting space carries the state that sums the chain amplitudes against their metric labels.

**D.BO.0.5** $\mathcal{P},\Theta_{\mathcal{P}},\bar{\kappa}$ — **Phase Winding** · Phys.

The edges of phase $\pi$ are collected, the winding taken over those alone is a chain's phase winding, the per-edge length is its step, the mean is taken over the chain, and the area is the winding against the tick scale.

**D.BO.0.6** $\mathfrak{H}_M,\Theta_{\mathcal{P}}^\circ,\mathcal{W}_\circ,A_{\mathrm{phys}},\iota$ — **Continuum Limit** · Phys.

The metric is the limit of a family of ledgers: registered edges grow without bound as the tick scale vanishes, the pair data stay uniformly bounded with a small conformal factor, and the interior winding and holonomy are taken over the edges away from the boundary. The physical area of a boundary surface is the integral of the area element of the induced metric pulled back by the boundary embedding, so it responds to the spacetime metric itself rather than to any bare count.

**T.BO.0.1** $g_{\mu\nu}$ — **Lorentzian Signature** · Phys.

The shape is traceless with a positive lapse, so the spatial metric is positive definite exactly when each of its three eigenvalues stays above the bound, and the signature is one time and three space.

**T.BO.0.2** $\Gamma,R^\rho{}_{\sigma\mu\nu}$ — **Conformal Shift** · Phys.

Under a conformal rescaling the connection defect is assembled from the gradient of the lapse potential, and the Riemann tensor shifts by covariant derivatives of that defect together with its squares.

**T.BO.0.3** $R_{\mu\nu},R,G_{\mu\nu}$ — **Conformal Ricci** · Phys.

In $D$ dimensions the Ricci tensor and the scalar curvature pick up second derivatives of the lapse potential and its gradient squared, the dimension entering the coefficients, and the Einstein tensor follows from them.

**T.BO.0.4** $\bar{G}^{(1)}$ — **Gauge Invariance** · Phys.

To first order in the perturbation the Einstein tensor is exactly the linearised operator, and it is unchanged by the linearised diffeomorphism.

**T.BO.0.5** $\mathbf{F}_M^{(n)},Z_n$ — **Mass Operator** · Phys.

The mass operator annihilates everything outside the sector at degree $n$ and maps into it, is Hermitian whenever $\mathbf{F}$ is, and splits as a direct sum over the interfaces available at that degree.

**T.BO.0.6** $\mathcal{H}_{\mathfrak{L}},\operatorname{Str}$ — **Inner Product** · Phys.

Reversal conjugates a chain's weight and weights multiply across a left-right split, so the inner product is a sum of squared magnitudes — non-negative, and vanishing exactly on the null combinations.

**T.BO.0.7** $M,\int g$ — **Four-Dimensional Limit** · Phys.

The ledger produces a four-dimensional smooth metric in the tick-scale limit proved here from the family of D.BO.0.6; the coordinate step is the chart parameterization $\Delta x_e^\mu = \mathfrak{h}\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2)$ in the tick-scale limit, so the proper edge interval is $\mathfrak{h}^2 g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu$ up to the cube — of which the time-like form is $ds^2(e) = -\Omega^2(\Delta\tau)^2$ — and a path's length is the metric integral along it up to a correction of the tick scale. Its proper length vanishes exactly when every step is null, in all three normalizations of the edge interval.

**T.BO.0.8** $S_{\mathrm{g}},G_{\mu\nu}$ — **Einstein–Hilbert Action** · Phys.

The gravitational action is the Einstein–Hilbert one with a cosmological term; the Gauss–Bonnet combination is a total derivative and so contributes nothing to the variation, and the stress splits into its closed and open path parts.

**T.BO.0.9** $\nabla^\mu T_{\mu\nu},w_{D^+}$ — **Conservation** · Phys.

The field equation with a cosmological term forces the stress to be conserved through the contracted Bianchi identity, and invariance of the partition function under diffeomorphisms forces it independently. The cosmological term carries its own stress component, whose weight fixes the remaining sector weight.

**T.BO.0.10** $|\Psi\rangle,\kappa_{\mathrm{ind}}$ — **Boundary Amplitude** · Phys.

A boundary condition reads the state as its overlap with that boundary, the state's norm is the sum of squared amplitudes, and the induced curvature at a vertex is bounded whenever its degree stays within the three-site ceiling.

**T.BO.0.11** $S_{\partial\mathcal{B}},G_N,\kappa$ — **Boundary Entropy** · Phys.

A boundary's dimension count is exponential in its registered edges, and its entropy is one bit per edge. The area is the physical one — the integral of the induced metric's area element on the boundary, which is what responds to the metric of the field equations — and the registered edge count tiles that proper area in cells of $\mathfrak{h}^2$ in the continuum limit: $n_{\mathcal{R}} = A_{\mathrm{phys}}/\mathfrak{h}^2$ up to boundary corrections, so in conformal coordinates the coordinate cell is $\mathfrak{h}^2/\Omega^2$ while the proper cell stays $\mathfrak{h}^2$. Matching the Bekenstein–Hawking form then fixes the tick scale against Newton's constant. Local gravitational redshift or time dilation changes $\Omega$, and with it proper time $\Delta t = \int \Omega\,dx^0$, proper temperature and how coordinate areas map to proper area — it never changes the proper cell per bit $\mathfrak{h}^2 = 4 G_N \ln 2$, since $G_N$ is constant.

**T.BO.0.12** $\Theta_{\mathcal{P}},\mathrm{Hol}^\circ,\bar{\kappa}$ — **Quantised Winding** · Phys.

A closed path whose holonomy is trivial has a phase winding of whole turns, so its winding is an even integer; and the metric length of an edge is symmetric in its two endpoints.

**D.BO.1.1** $S_3,U(3),\mathfrak{u}(3),\mathfrak{su}(3)$ — **Colour Symmetry** · Math.

The three sites of a colour triple carry the symmetric group acting by permutations, together with the unitary group on the same space, its Hermitian algebra and the traceless part of that algebra.

**D.BO.1.2** $\lambda_a,T_a,f_{abc}$ — **Gell-Mann Generators** · Math.

The eight Gell-Mann matrices span the traceless Hermitian operators; halved they become orthonormal generators, and the structure constants are read off their brackets.

**D.BO.1.3** $g(N),F_{\mathrm{S}}^\Sigma$ — **Pairing Count** · Math.

The count enumerates the ways of splitting $N$ half-edges into groupings of two and three, and the strong operator is the one restricted to a surface and sandwiched between its colour projectors.

**T.BO.1.1** $S_3,U(3),\mathfrak{u}(3)$ — **Unitary Dimensions** · Math.

The symmetric group has six elements, acting by unitary matrices in a faithful and order-respecting way, and the unitary group is exactly the set of length-preserving maps. The Hermitian algebra splits as the traceless algebra plus the identity, giving dimensions nine and eight.

**T.BO.1.2** $T_a,f_{abc}$ — **Structure Constants** · Math.

The generators are Hermitian, traceless and orthonormal, and they span the traceless algebra. The structure constants are totally antisymmetric, change sign under an odd permutation of the colour labels, and take the standard values.

**T.BO.1.3** $\mathfrak{su}(3),\mathrm{Ad}$ — **Adjoint Action** · Math.

The traceless algebra is the quotient of the Hermitian algebra by the identity, the eight generators are linearly independent, and two explicit rotations in the colour group move a generator out of its own span — no generator is invariant.

**T.BO.1.4** $B,M,g(N)$ — **Colour Invariants** · Phys.

The baryon and meson combinations are invariant under the colour group, the antisymmetric triple surviving because the determinant is one. The pairing count begins $0, 1, 1, 3, 10, 25, 105$.

**T.BO.1.5** $\Pi_{\mathcal{C}},F_{\mathrm{S}}^\Sigma$ — **Colour Sealing** · Phys.

A lone colour charge leaves the boundary non-empty, so the sealing indicator is zero and the strong operator with it; a sealed region keeps the restriction, which vanishes exactly when there is no strong charge or no colour charge at all. A colour-singlet state is annihilated by every generator and has zero strong expectation, and chains outside the projector have zero norm.

**D.BO.2.1** $Y,\alpha_{\mathrm{EM}}^{(n)}$ — **Hypercharge** · Phys.

The electromagnetic interface carries a parity operator and a hypercharge fixed at one half. The mass operator acts on that sector as a scalar multiple of the identity, and that scalar is the electromagnetic coupling at the degree.

**D.BO.2.2** $q_{\mathrm{core}},Q_{\mathrm{EM}}$ — **Core Charge** · Phys.

A closed path based at a vertex carries a core charge — half the difference between the signs of its first and last edges — and a set of paths carries the total electromagnetic charge, the sum over its members.

**D.BO.2.3** $A_\mu,F_{\mu\nu},S_{\mathrm{EM}}$ — **Electromagnetic Field** · Phys.

The potential is a one-form, its antisymmetrised covariant derivative is the field strength, the action is the square of that strength integrated over the manifold, and the stress tensor is the metric variation of the action.

**D.BO.2.4** $M_\Sigma,C_{\mathrm{op}},P_{\mathrm{op}},\mathrm{CPT}$ — **CPT** · Phys.

A region carries its boundary edges and the measure induced on them; charge conjugation flips the edge signs, parity reflects the edge angles, and CPT composes the two with ledger reversal.

**T.BO.2.1** $Y_{\mathrm{A}},\alpha_{\mathrm{EM}}^{(n)}$ — **Electromagnetic Centre** · Phys.

The electromagnetic interface enters only at degree two, never at zero or one. Its parity operator has rank and trace one and commutes with the mass operator, the hypercharge commutes with every spin operator, and together they span a one-dimensional abelian algebra.

**T.BO.2.2** $\Gamma_\gamma,\Gamma_g,\mathsf{E}_\to$ — **Zero-Length Paths** · Phys.

A path of zero length carries no winding, no phase and trivial holonomy. The degree-two and degree-three vertices are disjoint, and the zero-length closed paths there are purely open in energy — one bit per edge, with no closed part.

**T.BO.2.3** $q_{\mathrm{EM}},q_{\mathrm{core}},Q_{\mathrm{EM}}$ — **Charge Quantisation** · Phys.

Every path's charge lies in the three values minus one, zero and one, and all three occur. Along a chain of unit-degree vertices the fluxes telescope to the charge, so the charge is a sum of local contributions.

**T.BO.2.4** $F_{\mu\nu},T^{(\mathrm{EM})}_{\mu\nu}$ — **Maxwell Stress** · Phys.

The junction count vanishes exactly when every vertex has equal incoming and outgoing signs; the field strength is unchanged by a gauge gradient; and in four dimensions the electromagnetic stress is traceless.

**T.BO.2.5** $\alpha_e,\mathcal{P},\mathrm{CPT}$ — **Edge Angle** · Phys.

The edge angle is the derivative of the logarithm of the edge factor against its length, and it is dimensionless. The induced measure preserves the phase-$\pi$ edge set, and that set coincides with its complement only when the region has no registered edges.

**D.BO.3.1** $\mathfrak{g}_{\mathrm{EW}},H$ — **Electroweak Algebra** · Phys.

The electroweak algebra is spanned by the three $W$ together with the hypercharge parity operator. The Higgs is a multiple of $\Sigma$, and the stabiliser of an element is what commutes with it.

**D.BO.3.2** $\mathsf{v},\mathcal{G},M^2$ — **Vacuum Expectation** · Phys.

The vacuum direction is a unit vector annihilated by every colour generator; the gauge generators scaled by their couplings act on it, and the mass matrix is their Gram matrix against it. The charge, the coupling sum, the Weinberg angle and the elementary charge are then read off from the same data.

**T.BO.3.1** $\mathrm{Ad}_{\mathbb{S}},H$ — **Electroweak Decomposition** · Phys.

The mixed brackets regenerate the rotations, and $J$ with $K$ does not commute into $W$ alone. The quadratic relation for $\Sigma$ admits exactly two invariant sign patterns, a two-element group; the electroweak algebra is four-dimensional and splits as an $\mathfrak{su}(2)$ with a $\mathfrak{u}(1)$, and the Higgs direction is stabilised by all of it.

**T.BO.3.2** $\mathcal{W}_\circ,\mathsf{v},M^2$ — **Mass Matrix** · Phys.

Every chain in the class meets a vertex of degree at least three, and the largest such degree within capacity is three. The unscaled gauge generators are orthonormal, the mass matrix is symmetric and positive semidefinite with a kernel given by the combinations annihilating the vacuum, and it vanishes when the Higgs scale does.

**T.BO.3.3** $m_W,m_Z,\theta_W,m_A,m_g$ — **Gauge Masses** · Phys.

With the vacuum aligned along the third direction the mass matrix takes its block form: two equal charged masses, one neutral massive state, and a massless direction that the matrix annihilates — the photon. The eight colour directions remain massless.

**T.BO.3.4** $\rho,e,Q,N_{\mathrm{pol}},m_H$ — **Weinberg Relation** · Phys.

The mass ratio is one, so the charged and neutral masses differ only through the angle. The $W_1$ to $W_3$ ratio is $1/2j$, equal to one only for the doublet, so only the doublet couples. The elementary charge is the angle-weighted coupling with the reciprocal-square sum, the charge spectrum is minus one, zero and one, and a null momentum leaves two polarisations. The Higgs mass is the curvature of the action at its stationary point, positive there when that curvature is.

**D.BO.4.1** $f_{\mathrm{adm}},\langle\rho_{D^-}\rangle_\Gamma$ — **Admissible Fraction** · Phys.

The admissible fraction is the part of a degree distribution whose occupancy stays within three, and the expected dark density of a graph weights each vertex's overflow against the probability of exceeding it.

**D.BO.4.2** $\mathbf{F}_\oplus,M_\oplus,N_{\mathrm{c}},N_{\mathrm{g}}$ — **Field Bundle and Counts** · Phys.

The field content is bundled over all nine interfaces, and the mass operator is assembled from the degree projectors. The colour count is the largest internal dimension within capacity — three — and $N_{\mathrm{g}}$ is the dimension of the colour algebra, eight gluons.

**T.BO.4.1** $F_{D^-},\iota_n,w$ — **Overflow Onset** · Phys.

The overflow is zero up to degree three and positive from four onwards, where at the cap it equals the capacity; at the Platonic rungs it reads sixteen, one hundred twelve, four hundred ninety-six, two thousand thirty-two and eight thousand one hundred seventy-six. The $D^-$ sector is projected out below degree four.

**T.BO.4.2** $T^{(D^-)},w_{D^-},\langle\rho_{D^-}\rangle$ — **Dark Stress** · Phys.

The $D^-$ stress is pressureless dust, its weight is zero, and its density vanishes exactly when no vertex reaches degree four. Under edge independence its expectation is the graph's admissible-weighted sum.

**T.BO.4.3** $S_0,S_{\mathfrak{L}},S_{\mathrm{acc}}$ — **Entropy Trio** · Phys.

The two dark sectors are distinct because their weights differ. The extremal entropy pairs are $\ln 4$ against zero, zero against zero, and at most $\ln 3$ against more than $3\ln 2$; a region with no registered edges carries no entropy, no ledger entropy and no dark density.

**T.BO.4.4** $\mathfrak{S},\mathfrak{h}$ — **Scale Invariance** · Phys.

The law ring admits at least one valid ledger. Rescaling the tick scale by a positive factor squares Newton's constant, rescales the tick field and the physical boundary area with the same powers the dimensions demand, rescales every charge by a fixed power, and leaves the capacity, the counts, the mass ratio and the two dark weights untouched — and any one of the listed failures refutes the axioms jointly with the real/virtual split and the weights.

**D.BO.5.1** $E_{\mathrm{crit}},S_{\mathrm{crit}},k_{\mathrm{crit}}$ — **Continuum Yardsticks** · Phys.

The three thresholds that decide whether an interior mode is resolved: a critical energy and a critical entropy, both linear in the radius and inversely proportional to the tick scale, and a critical level count that is the interior energy squared times half the logarithm of two.

**T.BO.5.1** $E_{\mathrm{crit}},S_{\mathrm{crit}},k_{\mathrm{crit}},\mathfrak{h}$ — **Universal Continuum** · Phys.

The tick scale is the corpus's only dimensionful input, and its dimensionless content does not see it: rescaling the tick scale inverts the two critical thresholds while the critical level count and every count, ratio and dark weight in the list stay fixed. Both thresholds diverge as the tick scale goes to zero, so the limit is reached from inside the structure rather than imported; nothing beyond the six axioms and the two definitions is asked for.

**T.BO.5.2** $F_{D^-},\mathcal{K}^{(A)},\mathcal{K}^{(D^-)},w_{D^-}$ — **Locked Sector Algebra** · Phys.

The dark sector carries no gauge structure. Below the capacity it projects to zero on every accessible level and its kernel is orthogonal to the accessible algebras; above the capacity a Lie homomorphism from the special unitary algebra into any accessible algebra must vanish; an abelian algebra meets the dark kernel only at zero; and its weight is zero in every admissible ledger, so it generates no direction of any accessible algebra.

**D.BO.6.1** $\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathbf{V},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-},\mathbf{V}_M^{(n)},\mathcal{K}_{\mathrm{core}}$ — **Carrier With Interfaces** · Phys.

The carrier as one operator rather than nine. Four blocks sit on the diagonal — the sixteen-dimensional core, the photon line, the colour octet and the vacuum pole — and three vertices join each of the outer three back to the core. Nothing joins the photon to colour or either to the vacuum, so the assembled carrier is the diagonal force operator plus one vertex and its adjoint, and the projected vertex is that sum restricted to the rung. The unitary rotation is the exact carrier and the vertex sum its first-order generator form: the identification $\mathbf{V}+\mathbf{V}^\dagger=\theta[\mathsf{K},\mathbf{F}]$ and the contradiction term $\mathbf{V}\mathbf{V}^\dagger+\mathbf{V}^\dagger\mathbf{V}+\{\mathbf{F},\mathbf{V}+\mathbf{V}^\dagger\}$ are inlined here, so the first-order sum is visibly not an involution while the exact form is.

---

**D.BO.6.2** $v_{\mathrm{EM}},v_{\mathrm{S}},v_{D^-}$ — **Carrier In Its Blocks** · Phys.

The four blocks of the assembled carrier, said in the objects the direct sum already named. The core is the eight sector operators of the first rung taken together, so its two raising sectors are three-dimensional each and the whole core carries sixteen; each vertex is one corner entry per core sector rather than a single number, and the carrier is the four blocks on the diagonal plus the vertex and its adjoint.

---
**T.BO.6.1** $\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-}$ — **Carrier Dimensions** · Math.

The four blocks are the sizes the ladder already fixed. The core is the sixteen Hermitian operators on two qubits and equals the capacity; the photon line is the one-dimensional centre of the unitary algebra on one qubit, which is why it enters with the electroweak rung; the colour block is the eight-dimensional special unitary algebra, so the strong rung adds exactly eight; and the vacuum pole is one. Twenty-five plus the vacuum sector is the whole carrier, so it is twenty-six precisely when that sector is one-dimensional. The assembled carrier is Hermitian exactly when the diagonal one is.

---

**T.BO.6.2** $\mathbf{V}_M^{(n)},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-}$ — **Vertex Activation** · Phys.

A vertex survives the projector exactly at the rungs whose interface set contains its sector, and is annihilated at every other rung — because a sector in the set lies inside the projected carrier while a sector outside it meets that carrier only at the origin. So the photon vertex is on from the second rung, the colour vertex from the third, the vacuum vertex from the fourth, and the whole vertex is zero through the first rung: below the second there is no interface at all.

**T.BO.6.3** $g_{\mu\nu},G_{\mu\nu},\mathbf{F}_{\mathrm{full}},\mathfrak{I}_{\mathbf{F}}$ — **The Metric Is Not A Block** · Phys.

The carrier is nine sector operators on a finite-dimensional space, and the largest of them is eight-dimensional. The metric and the Einstein tensor are fields on the manifold, not members of that set — so gravity is the geometry the blocks are written on rather than a block among them. The metric reaches the carrier only as the field the action is varied against, and the field equation is what it buys.

---
---

**D.BO.7.1** $a^\mu,a_\mu,\Gamma_\mu,\mathbf{A}$ — **Acceleration As A Metric Vector** · Phys.

The acceleration is the covariant derivative of the worldline's tangent, so it carries one vector index and lies in the three-dimensional slice the velocity is orthogonal to. Written in the carrier's own basis one index becomes one matrix: the four gamma generators anticommute to the metric times the projector off the two vacuum poles, and contracting them with the acceleration gives a single operator whose square is the acceleration's norm squared times that same projector. The projector is what makes the relation satisfiable — a faithful Clifford module for four generators has dimension a multiple of four, and the carrier's twenty-six is one short of a multiple, so the two poles stay inert at twenty-four dimensions. The operator acts on the force matrix by commutator, which is what a metric vector does to an endomorphism.

---

**D.BO.7.2** $\mathsf{F},\mathsf{F}^{(\mathrm{g})},\mathsf{F}^{(\mathrm{EM})},\mathsf{F}^{(\mathrm{S})},\mathsf{F}^{(D^-)},\mathsf{F}_\mu,F^{(a)}_{\mu\nu}$ — **The Force In Four Contributions** · Phys.

The force is one two-form assembled from four: the Einstein tensor, which is curvature; the gauge field strength of the photon line; the sum of the eight colour field strengths; and the sealed rung's share, which is its density measured against its own saturated count and multiplied back into the curvature term. The force one-form is that two-form contracted with the worldline tangent. Gravity alone occupies the sum exactly when the photon strength, the colour sum and the sealed density all vanish.

---

**D.BO.7.3** $\Pi_{\mathrm{EM}},m_a,m_b,m_{|\mathbb{C}|}$ — **The Complex Read And The Mass** · Phys.

The read comes off the assembled carrier between the two boundary states of a surface — the outgoing state on the left, the incoming one on the right — so a surface whose edges all turn the same way reads a real number and a surface that turns reads a pair, its real part and its imaginary part. Mass is the modulus of that pair divided by the norm of the acceleration operator: force over acceleration, with the reciprocal of the cell area standing in front so the read carries +1 and the quotient lands on +1/2.

---

**D.BO.7.4** $\mathsf{D}_{t\phi},\omega_{\mathrm{drag}},I_\phi,\Phi_{\mathrm{N}},v^r,v^\theta$ — **The Stationary Patch Scales** · Math.

The four numbers a stationary patch needs before the dispersion can be split: the $(t,\phi)$ determinant, the drag frequency read as minus the shift over the $\phi\phi$ component, the moment of inertia as the mass times that component, and the Newtonian potential read off the $tt$ component as minus half of one plus it. The two velocities are the momenta divided by the mass and lifted with their own metric components, so each contributes exactly a half mass times its square.

---

**T.BO.7.1** $m_a,m_b,m_{|\mathbb{C}|},\Pi_{\mathrm{EM}}$ — **The Mass Dimension And The Sealed Weight** · Math.

The acceleration operator's square is its norm squared on twenty-four of the twenty-six carrier dimensions, the projector's trace being one short of the carrier's own by the two vacuum poles it removes, and the four gamma generators above it are one anti-Hermitian and three Hermitian, which is what the metric's signature makes them. The mass the read defines carries $+1/2$, the dimension energy carries: the read is dimensionless over two powers of the cell scale, which is $+1$, and the acceleration is $+1/2$, so their quotient is $+1/2$. The modulus is nonnegative and vanishes exactly when both parts do. The read is real only when the vertex is absent, since the commutator of the photon projector with the full carrier is the vertex difference $\mathbf{V}^{(\mathrm{EM})\dagger}-\mathbf{V}^{(\mathrm{EM})}$ and nothing else: with the vertex on, the route to a vanishing $m_b$ is closed and the width is that carried by the $i\varepsilon$ channel pole of D.BO.8.1. Both the force one-form and the acceleration are orthogonal to the worldline, and gravity alone occupies the force record exactly when the photon field, the colour sum and the sealed density vanish.

---

**T.BO.7.2** $m_{|\mathbb{C}|},E,\omega_{\mathrm{drag}},I_\phi,\Phi_{\mathrm{N}}$ — **The Dispersion And Its Two Brackets** · Phys.

The mass shell solves to one positive root: the drag frequency times the angular momentum, plus the square root of the $(t,\phi)$ determinant over the $\phi\phi$ component times the mass squared, the angular momentum squared over that component, and the two momenta lifted. Expanded to third order in the small quantities, that root is the rest mass, the Newtonian potential it feels and its own second-order correction, half the mass times each velocity squared, the angular momentum squared over twice the moment of inertia, the drag frequency times the angular momentum, and the frame's own rotational energy — the two brackets the energy statement writes, each carrying the second-order term its own factor supplies.

---

**D.BO.7.5** $\rho_{\mathrm{vac}},p_{\mathrm{vac}},w_{\mathrm{vac}},x_{D^+},x_{D^-},\rho_{D^+}$ — **The Vacuum Density** · Phys.

The two poles taken together as one fluid, with the density as the variable and nothing read off a critical edge quantum. The locked pole's density is the cosmological constant over the coupling, the sealed pole's density is its admitted count in units of the fourth power of the cell scale, and the vacuum's density is their sum. The pressure is the locked pole's alone, because the sealed pole is dust, so the equation of state is minus the locked share of the vacuum — the same split the two sign classes of the edge carry, now written in densities.

---

**T.BO.7.3** $w_{\mathrm{vac}},x_{D^+},x_{D^-},\rho_{\mathrm{vac}}$ — **The Vacuum Reads Off Its Own Density** · Math.

The shares add to one, the equation of state is minus the locked share and therefore lies between minus one and zero, and it reduces to each pole's own value in the limit where the other pole is absent. The seal is the density statement: the sealed share is zero exactly when no vertex reaches the fourth rung, which is exactly when the equation of state is the locked pole's minus one. Equipartition — the two poles carrying the same density — is the equation of state reading minus one half, and the vacuum density there is twice the locked density. The two densities are commensurable: the constant over the coupling and the count over the fourth power of the cell scale both carry the stress tensor's dimension.

---

## FR — Fermionic Strata: Strata 3 at Era 1
**M.FR.1.1** $\mathrm{AL}$ — **Tower Law** · Math.

Degrees multiply along a tower of fields, so adjoining a generator costs its degree and the costs multiply.


**D.BO.8.1** $\mathrm{Prop}_\infty,\mathfrak{D}_{\mathrm{yn}},\varrho_A,\mathrm{rg}_A,m_{(A)}$ — **The Propagation Predicate** · Phys.

Four quantities read off the carrier. A sector's mass is the pole of its own two-point function, the resolvent of the force matrix projected onto that sector's channel — the corpus's own rule for what a mass is, applied sector by sector. Its rank is the dimension of its channel. The dynamical sectors are the ones whose spacetime field strength is not identically zero. Its range is the reciprocal of its mass, infinite exactly at zero mass. A sector propagates to infinity when all three hold at once: the pole sits at zero, the channel is one-dimensional, and the field strength is there to carry it. On the photon's channel the pole is the corpus's photon mass.

---

**T.BO.8.1** $\mathfrak{D}_{\mathrm{yn}},\varrho_A$ — **Only Two Sectors Carry A Field Strength** · Math.

Of the nine sectors, two carry a spacetime two-form: the photon line and the octet. The locked pole is the cosmological constant times the identity, so it contributes no field strength and no dynamical stress; the sealed pole is proportional to the Einstein tensor, which sits in the stress tensor as dust with the dynamical part zero at every rung the axioms fix; the remaining six are operator blocks on the carrier, not tensors on the manifold. The nine ranks are $3, 3, 5, 3, 1, 1, 1, 8, 1$ — the two rotor sectors, the graded sector, the weak triplet, the scalar, the locked pole, the photon, the octet and the sealed pole — and they sum to $26$, the carrier's dimension, so the rank bookkeeping accounts for every direction.

---

**T.BO.8.2** $\mathrm{Prop}_\infty,\mathrm{rg}_A$ — **The Photon Is The Only Propagating Sector** · Math.

The photon is the only one, and the proof is an exhaustion of the nine sectors. The octet is massless and fails the rank: eight directions where the photon has one, so its channel has room to hide and no single mode to carry. The weak triplet and the scalar are massive, so their ranges are finite. The two rotor sectors and the graded sector have ranks three, three and five. The locked and sealed poles have no field strength at all. The photon has zero mass, a one-dimensional channel and a nonvanishing field strength, so its range is infinite: it is the only sector whose two-point function has its pole at zero momentum.

---

**T.BO.8.3** $N_{\mathrm{pol}},\mathrm{rg}_{\mathrm{EM}}$ — **Two Polarizations On A One-Dimensional Channel** · Phys.

The little group in four dimensions counts the transverse states: three in $k^\perp$ less the direction of $k$ itself when the momentum is null, leaving two; three when the momentum is timelike, since $k$ then lies outside $k^\perp$ and nothing is removed. The photon and the octet both sit at two, the weak triplet and the scalar at three. Multiplying the photon's two polarizations by its one-dimensional channel gives the two transverse states it carries — the content that reaches infinity, and the reason its range is written as a divergence rather than a length.

---

**M.BO.9.1** $\mathrm{IH}$ — **The Ihara Zeta** · Math.

A graph's zeta counts its closed walks without back-tracking, one factor per prime cycle: the product over primitive cycles of $(1-u^{\nu(P)})^{-1}$. Ihara's determinant formula turns that product into a polynomial in $u$ — $(1-u^2)^{r_\Gamma-1}\det(\mathbb{I}-\mathsf{A}u+\mathsf{Q}u^2)$, with $r_\Gamma$ the rank of the fundamental group and $\mathsf{Q}$ the valency matrix minus the identity — so the zeta is rational and its logarithmic derivative is the generating function of the closed-walk counts. This is the object that continues a sum over cycle lengths. It is not the Riemann zeta: its argument $u$ is a length variable, its pole sits at the reciprocal of the graph's growth rate, and its functional symmetry runs $u\mapsto 1/(qu)$, not $s\mapsto 1-s$.

---

**D.BO.9.1** $\mathsf{T},V_{\mathsf{T}},N_{\mathsf{T}},\zeta_{\mathsf{T}},\mathsf{S},\boxplus,u_\star,\deg_\Gamma$ — **The Sealed Rung Tower And Its Zeta** · Phys.

The tower above the seal, as a graph whose vertices are the rungs $n\ge 4$ and whose rung-$n$ closed-walk count is the capacity overflow, $2^{n+1}-C_{\mathfrak{q}}$ — zero at $n=3$, $C_{\mathfrak{q}}$ at $n=4$, and doubling after that. Its zeta is built the Ihara way, from those counts, and closes to $(1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2}$: a sixteenth-order zero at $u=1$, a double pole at $u=\tfrac12$. The cumulative $\mathsf{S}$ is the partial sum of the counts, and the big oplus of the sealed block is that sum continued — the finite part of $\partial_u\log\zeta_{\mathsf{T}}$ at the tower's Ihara radius $u_\star=1/(\deg_\Gamma-1)$, not a truncation at $n=4$.

---

**D.BO.9.2** $F_\star,F_n,\mathcal{K}^{(D^-)}$ — **The Sealed Operator Is One Operator** · Phys.

The sealed block sits on a one-dimensional channel, so the direct sum over the rungs above the seal collapses: it is not a tower of distinct operators but one operator, repeated. That is the indeterminacy — a vertex at $n=4$ and a vertex at $n=10^6$ are the same operator, and no experiment distinguishes them, because the carrier has a single direction at that pole. Being unitary Hermitian on a one-dimensional space, its square is the identity and its value is a sign. The magnitude of the sum is not in the operator; it is in the zeta, and the operator carries the sign.

---

**T.BO.9.1** $\mathsf{S},N_{\mathsf{T}},\zeta_{\mathsf{T}},\boxplus$ — **The Cumulative Sum, Not The Boundary** · Math.

The truncated sum is $4(2^N-4N+4)$: $16$ at $N=4$, and strictly increasing after it, so the strict reading — everything at the seal, nothing above — is $C_{\mathfrak{q}}$ and nothing more. The cumulative reading does not stop: the zeta's logarithmic derivative has a simple pole at $u=\tfrac12$ with finite part exactly $-2C_{\mathfrak{q}}$. So the continuation is $-32$, and because the operator is a sign and the zeta is a magnitude, the sign is forced to $-1$. The seal contributes a definite finite number instead of an open-ended sum, and the number is the capacity twice over.

---

**T.BO.9.2** $u_\star,\deg_\Gamma,\zeta_{\mathsf{T}}$ — **The Ihara Radius Meets The Colour Degree** · Math.

For a $\deg_\Gamma$-regular graph the Ihara determinant factors at the top eigenvalue into $(1-u)(1-(\deg_\Gamma-1)u)$, so the radius is $1/(\deg_\Gamma-1)$. At degree three that is $\tfrac12$ — the same $\tfrac12$ as the tower's doubling rate. The two numbers coincide exactly when the graph's degree is the colour count, and nowhere else. So the seal's pole is where the rung growth and the colour degree agree, and the cubic case is the one where a simple pole of the graph's zeta and the double pole of the tower's zeta sit at the same place.

---

**T.BO.9.3** $\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathsf{U},\mathbf{V}$ — **The Vertices Are A Conjugation, Not A Sum** · Phys.

Take the force matrix to be unitary and Hermitian. Then it is a conjugation of the block-diagonal one, and every consequence follows without a vertex term: the square is the identity, the dagger is itself, and each sector block is an involution. The additive form is the linearisation, $O(\|\mathbf{V}\|^2)$ accurate, and it is not unitary: squaring it leaves $\mathbf{V}\mathbf{V}^\dagger$ plus its transpose, whose trace is twice the Frobenius norm squared and vanishes only with the vertex. So writing the interfaces as a sum is an approximation that breaks unitarity exactly at second order in the coupling — which is the order at which a complex mass appears. The conjugation keeps both: the off-diagonal blocks survive, $[P^{(\mathrm{EM})},\mathbf{F}_{\mathrm{full}}]$ stays nonzero, and the square stays the identity. The rotation is by an anti-Hermitian generator: the unitary algebra is what makes the first-order correction Hermitian, so the linearisation is consistent with the frame's Hermiticity — a Hermitian generator would break it and the correction would vanish identically. And because the full frame is a conjugation of a square-one frame, its spectrum lies in $\{+1,-1\}$ and is identical to the unrotated one for every generator: at most two distinct eigenvalues, so the thirteen-distinct extraction is impossible at the outset.

---

**T.BO.9.4** $F_\star,\varTheta_\star,\rho_{D^+},\rho_{D^-}$ — **The Dimension Ledger Of The Two Poles** · Phys.

Everything in the force matrix is dimensionless, and the mass read's $\mathfrak{h}^{-2}$ is what turns it into a curvature: $\mathbf{F}_{\mathrm{full}}$ has dimension zero, and the read carries $+1$, the dimension of $G_{\mu\nu}$. The sealed block already satisfies this, being a sign. The vacuum pole does not, as written: $\varTheta$ has dimension $+1$, so $\varTheta\mathbb{I}$ cannot sit in a dimensionless matrix. The bridge is the vacuum value $\varTheta_\star^{(0)} = \varTheta \mathfrak{h}^2$, dimensionless — and the ambient aspect is exempt from the force involution: $\mathrm{D}^+$ is not a dynamical sector ($\mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}}$), so the field is never pinned to $\pm 1$ by the algebra. The $\mathrm{D}^+$ read is a field, $\varTheta_\star(x) = \Omega(x)^2 \varTheta_\star^{(0)}$: no universal value — a matter-free locus reads the vacuum value, and the presence of energy changes the read through the lapse. Positivity of the vacuum density fixes only the sign of the vacuum value, $\varTheta_\star^{(0)} > 0$; its magnitude is calibration data — $\varTheta$ is a free model parameter whose value is issued by calibration, not derived (the ambient term is not locked; the calibrated vacuum read is what the Calibration step supplies). Both densities land on $+2$, the dimension of the stress tensor, one from $\varTheta/\kappa^2$ and one from the sealed count times $\mathfrak{h}^{-4}$.

---

**T.BO.9.5** $\varTheta_\star$ — **The Corner Entry Is The Ambient Datum** · Phys.

The $(\mathrm{D}^+,\mathrm{D}^-)$ corner of $\mathbf{F}_{\mathrm{full}}$ is $v_{D^-}(\mathrm{D}^+)=\varTheta_\star(x)$: the dimensionless ambient field, positive by the vacuum density, with vacuum value $\varTheta_\star^{(0)}$ whose magnitude is calibration data — the ambient coupling is not a derived unit. It is a vertex entry rather than part of the dynamical $\mathbf{F}$: $\mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}}$, so no involution pins the field to $\pm 1$; only $\varTheta_\star^{(0)} > 0$ and the field law $\varTheta_\star(x) = \Omega(x)^2\varTheta_\star^{(0)}$ hold as algebra, and the corner contributes the $O(\|\mathbf{V}\|^2)$ defect of $\mathbf{F}_{\mathrm{full}}=\mathsf{U}\mathbf{F}\mathsf{U}^\dagger$ (at the unit value $\varTheta_\star=1$ that defect is $c^2$ on both diagonal slots).

**D.FR.0.1** $\gamma(o,\Sigma),I_{o\leftarrow\Sigma},\mathcal{F},\mathcal{F}_\rho,N_{\perp},A_{\perp,\mathrm{phys}}$ — **Observation Path** · Phys.

An observer outside a region is joined to it by the registered edges crossing the boundary together with the paths that stay outside. Along that path the length and the time are the lapse-weighted integrals, the information carried is the largest open-path energy among its sub-paths, and the flux is that information per tick. The transverse count $N_{\perp}$ counts proper area quanta of $\mathfrak{h}^2$ each, so the physical transverse area is $A_{\perp,\mathrm{phys}} = N_{\perp}\mathfrak{h}^2$, the lapse-weighted integral of the background area element, and the density divides the flux by that proper area.

**D.FR.0.2** $\mathfrak{F}_\circ,\Pi_v,m_{\mathrm{hid}},\Theta_{\mathrm{int}}$ — **Hidden Energy** · Phys.

The floor set collects the vertices carrying a closed path of at least two steps. A region's total energy is one bit per registered edge, what the observer sees is one bit per boundary edge, and the difference is the hidden energy, whose quotient by the tick scale is the hidden mass; the interior winding, its holonomy and the triple of charge, spin and hidden mass complete the observables.

**D.FR.0.3** $\mathcal{H}_{\mathfrak{s}}(\Sigma),\iota_\Sigma,\mathcal{H}_{\mathfrak{s}}^\circ(\Sigma)$ — **Boundary Hilbert Space** · Phys.

A region's boundary carries one basis vector per boundary edge, so its space has dimension the boundary count. The interior contributes the sector sum over its non-boundary edges, and each boundary vector embeds by tensoring the pair with its degree part.

**D.FR.0.4** $\mathcal{A}(\Sigma;C),\mathcal{K}_\Sigma,\mathcal{P}_M^{(\Sigma)},Z_\Sigma$ — **Region Interfaces** · Phys.

A region carries only the interfaces its own data support: electromagnetism when some vertex has flux, gauge and Higgs exactly when the hidden energy is non-zero, weak when the interior winding is, and strong when it has a sealed colour charge — never the transitions or the two dark sectors. The projector onto that sector restricts the mass operator, and its resolvent gives the region's partition function.

**D.FR.0.5** $V_{E_{\mathrm{int}}},G^{(3)}$ — **Floor Volume** · Phys.

The floor volume decays by the square of $1 - \gamma/4$ for each unit of interior energy, and the degree-three edge factor is the degree-two one tensored with the third-site factor.

**T.FR.0.1** $I_{o\leftarrow\Sigma},\mathcal{F},\mathcal{F}_\rho$ — **Information Bound** · Phys.

The information carried is at most one bit per step and four per tick, and the bound is attained when a sub-path saturates it. Written in length and time it becomes a minimum of the two; the flux per tick is capped at four bits, and the density is bounded by one bit per proper tick squared, which is one over four times Newton's constant — that bound is taken in proper area and per proper time consistently, the lapse dropping out of the density bound and reappearing in the flux bound.

**T.FR.0.2** $I_{\mathrm{hid}}$ — **Hidden Energy Law** · Phys.

When the observer's path reaches the boundary and the boundary fits within the tick budget, what is seen is exactly the boundary, so the hidden energy is one bit per interior edge; for a single vertex it is one bit per incident edge less one. The information depends on the path only through its step and tick counts.

**T.FR.0.3** $N_{\mathrm{spin}},\Pi_v,N(\Sigma)$ — **Charge–Spin Split** · Phys.

A closed path has at least two steps, of which two carry the charge and the rest the spin; as the tick scale vanishes the charge share of the steps goes to zero while the spin share goes to one. The observable triple is determined by step count, tick count, charge and winding, and the boundary algebra exceeds its diagonal by $N(N-1)$ in dimension.

**T.FR.0.4** $\mathbf{F}_M^{(\Sigma)},\mathcal{K}_\Sigma$ — **Region Mass Operator** · Phys.

The restricted mass operator is Hermitian and splits over the interfaces the region supports, so its sector has dimension at most eighteen. For a single vertex the interior is empty, so weak and strong drop out and gauge survives exactly when the vertex has two registered edges.

**T.FR.0.5** $V_{E_{\mathrm{int}}},G^{(3)}$ — **Thermal Floor** · Phys.

At the maximal read-off the floor volume is nine sixteenths to the interior energy, and the coupling at degree three equals the one at degree two, the generators remaining independent.

**D.FR.1.1** $\tilde{\omega},\mathcal{U}^{\mathrm{spin}},m_{\mathrm{pole}}^2$ — **Spin Holonomy** · Phys.

The frame field fixes a spin connection, projected onto the Pauli generators, and a closed path carries its holonomy through the ordered exponential. The holonomy's trace is twice the cosine of half the rotation angle, a path's length is the tick scale times its summed root-lengths, and the pole mass squared takes the same sine-squared form as the floor cards.

**D.FR.1.2** $\Psi,\mathcal{U}^{(k)}$ — **Winding Multiplet** · Phys.

The winding fixes a rung, the state space is the symmetric power of the two-dimensional vacuum space at that rung, and the path's holonomy acts on it. The three spin generators act on the same multiplet one site at a time.

**D.FR.1.3** $Q_\gamma,\operatorname{ind}_B,\operatorname{nul},P_\gamma$ — **Index Form** · Math.

The index form integrates the squared covariant derivative of a variation against its curvature term; the index is the largest subspace on which that form is negative definite, and the nullity is its kernel.

**T.FR.1.1** $\Gamma,d_{12},\kappa_0$ — **Chain Composition** · Phys.

A composite of two cycles joined by a connector has trivial holonomy, the connector's winding is an integer, and the composite's rung is the sum of the two cycles' rungs plus that winding. With positive integer steps the connector's squared length is bounded by its winding against the tick scale.

**T.FR.1.2** $m_{\mathrm{pole}}^2,\mathbb{Q}(\sqrt{2},\sqrt{3},\cos\tfrac{\pi}{10})$ — **Pole Mass** · Phys.

A unitary's action on a unit vector sits at squared distance twice one minus the cosine of its angle from the identity, which is again the sine-squared form; exponentiated, that distance is the norm of the generator to leading order. The pole mass is the coupling times the squared length times the edge factor, and it lives in the field extension generated by the square roots of two and three together with the cosine of a tenth of a turn.

**T.FR.1.3** $\Psi,W_i^{(k)},m_{\mathrm{pole}}^2(m)$ — **Rung Ladder** · Math.

A half-integer-valued additive function of the integers is fixed by its value at one, so the rung advances by one half per unit. The symmetric power at rung $k$ has dimension $k+1$, and the spin generators satisfy the Casimir relation on it.

**T.FR.1.4** $\iota_\Sigma^{\mathrm{cor}},\iota_\Sigma^{\mathrm{sep}}$ — **Colour Embedding** · Math.

There is no Lie algebra homomorphism from $\mathfrak{su}(N)$ into the observable masks once $N$ reaches four, so the colour algebra embeds only at three. At degree three the raising generator lands on the corresponding matrix unit.

**T.FR.1.5** $\operatorname{ind}_B,P_\gamma$ — **Index Contrast** · Math.

On the product of a sphere with a circle, two closed paths of equal length are compared: the one winding around the sphere has index three and nullity four, the one along the circle has index zero and nullity three — equal length, unequal index.

**D.FR.2.1** $\Gamma_S,Z_\Gamma,B_\Gamma,F_\Gamma,p^*_\Gamma$ — **Percolation Threshold** · Phys.

A vertex is covered when exactly one registered edge leaves it and one arrives. The signed sum over edge subsets with their phase parities gives the graph's amplitude, the binomial part collects the subsets whose covered degree stays within three, and the critical density is where that part meets the full monomial.

**D.FR.2.2** $Z_\Gamma^{E1},Z_\Gamma^{E2},\Omega_{\mathcal{O}},m_A,m_B$ — **Orbit Mass** · Phys.

The first enumeration counts decompositions of a subset into two-step cycles; the second keeps only the edges off covered vertices and forbids a covered pair from closing on itself. Both are summed with two choices per edge, the orbit size is the automorphism group times the subset, and the two masses are the bit counts of the subset and of its head-to-head part.

**T.FR.2.1** $\Sigma_{P_n},\bar{K}A$ — **Polygon Floor** · Phys.

The polygon floor carries two bits per edge and its first Betti number exceeds the side count by one. The interior angles sum to the flat total plus the integrated curvature, and each being less than a straight angle forces that total below a full turn; the admissible fraction obeys a one-step recursion peeling off the degree-three term.

**T.FR.2.2** $Z_\Gamma,\operatorname{cov}_R$ — **Cover Parity** · Math.

At a covered vertex the junction parity is the product of the incoming and outgoing signs. The signed sum then collapses to four to the number of covered vertices when every edge is covered exactly once, and vanishes as soon as an edge is covered zero times or twice.

**T.FR.2.3** $p^*_\Gamma,p^*_\infty$ — **Critical Density** · Math.

A vertex of degree four or more forces a unique critical density in the unit interval. The transfer operator's determinant factors as a squared factor times a quadratic, and along the polygon family the critical density approaches the square root of two thirds.

**T.FR.2.4** $\partial_2,Z_1,\mathrm{Cut}$ — **Cycle Space** · Math.

The boundary maps make the cycle space exactly the image of the face map, with a two-dimensional kernel generated by the sum of all faces, and every cycle has exactly two preimages. Under independent edges the probability that a subset is a cycle is a sum over cuts, weighted two to the minus one less than the vertex count.

**T.FR.2.5** $N_{E1},N_{E2}$ — **Enumeration Bound** · Math.

The guarded enumeration never exceeds the plain one and coincides with it when no vertex is covered. On the polygon family it alternates between four and zero with the parity of the side count, and summing two to the subset size over all subsets gives three to the edge count.

**T.FR.2.6** $m_A,|\mathcal{C}_R|$ — **Cover Bound** · Math.

When every edge is covered exactly once the subset has twice as many edges as covered vertices, and the covered set never exceeds the vertex count. Bounding the degree by three tightens that to three quarters of the vertices, and the mass ratio between two orbits is bounded by the vertex count.

**D.FR.3.1** $S_w,M_w,\iota_\Phi,\mathrm{Cov}$ — **Cover Weight** · Phys.

A cover is a subset in which every edge is covered exactly once. Its weight sums each vertex's local weight against its outgoing count, the graph's mass averages that over all covers with sixteen to the covered-vertex count for multiplicity, and the phase involution reflects an angle about the half-turn.

**T.FR.3.1** $\mathrm{Ad}_{\mathbb{S}},\mathfrak{su}(3)$ — **Colour Roots** · Math.

The quadratic relation for $\Sigma$ admits exactly two invariant sign patterns, so the symmetry preserving it is a two-element group. The two Cartan generators commute and produce the three positive roots of the colour algebra, whose Killing form is non-degenerate.

**T.FR.3.2** $\lambda_2/\lambda_1,v(R^{\mathrm{T}})$ — **Transfer Spectrum** · Math.

Distinct edges are independent under the product measure. The two eigenvalues of the transfer operator have a ratio of $(\sqrt{21}-5)/2$, which is negative — the operator carries a sign-alternating mode — and the weight is invariant under reversing every edge, so any odd function summed against it vanishes.

**T.FR.3.3** $M_w,c_w$ — **Mass Bound** · Phys.

On a cover the constant weight returns the edge count, and the indicator of unit degrees returns the covered-vertex count, which is half of it. The graph's mass is bounded by the best vertex weight against the vertex count, and the hidden mass does not depend on the phase assignment.

**T.FR.3.4** $\Pi_{\mathcal{R}},\Pi_{\mathcal{V}},\iota_\Phi$ — **Sector Orthogonality** · Math.

The three $W$ act faithfully on the symmetric sector and annihilate the antisymmetric one, and their squares sum to the swap, so the algebra itself separates the two sectors. The phase involution is its own inverse, and no similarity transformation carries one sector projection onto the other.

**D.FR.4.1** $\mathbb{F},W_\Gamma,\bar{\rho}_\Gamma,\Delta_\Gamma^{-1},V_{\mathrm{eff}}$ — **Effective Potential** · Phys.

Three skeletons carry the potential: the tetrahedron, the cube and the octahedron. The read-off splits into a kept fraction and a discarded one whose squared ratio fixes the density, the cover sum weights each cover by sixteen per covered vertex, and the mean covered fraction mixes the two sector projections into a state. The obstacle to the floor is the difference between the admissible sum and the full monomial, and the effective potential averages a volume term with a one-loop term across the three skeletons, weighted by their cover sums.

**D.FR.4.2** $\mathcal{G}_B,Z_B^{\mathrm{A}},Z_B^{\mathrm{N}},m_B^2,\hat{U},Q_J$ — **Skeleton Ensemble** · Phys.

The ensemble runs over connected skeletons up to a vertex bound. Each configuration carries a weight counting its locked vertices and its steps, the two variants differing in whether the cover weight or the two-per-edge count is used; the induced entropy is three halves of the unregistered edges, and the mass is the weighted mean over the ensemble.

**T.FR.4.1** $\operatorname{Str}_{\mathbb{S}},V_{\mathrm{eff}},\chi_\Gamma$ — **Super Trace Spectrum** · Phys.

The supertrace of the identity is four: the swap's symmetric sector contributes ten and its antisymmetric sector six with the opposite sign. The inverse fluctuation operator has a spectrum in four blocks — nine copies of three over the covered fraction, one of the reciprocal defect, and three each of the kept and discarded edge terms — and the one-loop volume is half the supertrace of its logarithm.

**T.FR.4.2** $Z_B^{\mathrm{N}},m_B^2$ — **Charge Multiplicity** · Phys.

A charge's multiplicity is two at zero and one at unit magnitude, so the summed weight over sign assignments is that count times two to the subset size less two. The ensemble is symmetric under flipping the charge, and the two sector states sit at fixed squared distances from the maximally mixed one — three quarters for the vacuum projection, one twelfth for a third of the symmetric one.

**T.FR.4.3** $Q_J,\hat{U},\Phi_{\Gamma_0}$ — **Transfer Exponents** · Math.

Every monomial in the transfer amplitude carries exponents that reproduce the change in subset size, vertex count and edge count. The junction operator has rank one with both coordinates in its kernel, the read-off is the ratio of the two variables, and the vacuum-to-vacuum series sums to a single geometric term.

**D.FR.5.1** $U_{C_3},H(a,z),r_j(\delta),Q_r,\mathcal{H}_c,\mathcal{H}_c^{(q)}$ — **Threefold Rotation** · Phys.

The threefold rotation is the unitary cycling the three colour directions, applied to both sites of a pair; it fixes a three-cycle permutation, and the operators commuting with that permutation form the two-parameter family generated by the identity, the cycle and its transpose. Three real levels sit at equal spacing on a circle about their mean, with a participation ratio measuring how evenly they spread, and the family carrier tensors with the colour space to twenty-seven.

**D.FR.5.2** $\ell_{\mathrm{rung}},\mathcal{C}_{\mathrm{ch}},\varsigma,\varkappa_\nu,\varepsilon_q^{(\nu)}$ — **The Rung Ladder And The Seal Channel** · Phys.

Rung $0$ carries no channel: it is the vacuum. Rung $1$ carries $\mathrm{K}^{(\nu)}$, and $\dim K_1=16$ fixes its phase at $\varkappa_\nu=2/16=\tfrac18$. The chart has nine channels — $G,W^\pm,Z,H,\mathrm{EM},S,\mathrm{D}^\pm$ — and $J^\pm$ is not among them; $J^\pm$ sits at rungs $0$ and $1$ and reaches the chart only through $W^\pm$, $Z$ and $\mathrm{D}^\pm$. The seal root $\mathsf{w}_\nu:=e^{i\varkappa_\nu}=e^{i/8}$ is declared here with the seal that fixes it.

**T.FR.5.1** $\Sigma,H(a,z),Q_r$ — **Cyclic Spectrum** · Phys.

The three rotations and boosts bracket to twice the $\Sigma$ generator, the transfer operator's trace is three, and the carrier is nine-dimensional. The rotation is a third-order unitary cycling each of the three triples; the matrices commuting with the cycle are exactly the two-parameter family, whose characteristic polynomial is the sine-squared form displaced from that mean. The levels are an equally spaced triplet about it, and the participation ratio is two thirds.

**T.FR.5.2** $S_3,A_3,\varepsilon,C$ — **Permutation Commutants** · Math.

The commutants shrink as the group grows — dimension nine for the trivial subgroup, five for the two-element one, three for the threefold one, two for the full symmetric group. The all-ones direction gives the three-level spectrum, the discriminant vanishes exactly when the phase is a multiple of a sixth turn, and the antisymmetric tensor is stabilised by precisely the even permutations, which are the special unitary ones. A single symmetric combination then satisfies a cubic with roots zero, three and six.

**T.FR.5.3** $\delta_\ell,\delta_q,\delta_\nu$ — **Level Spacings** · Phys.

Each carrier carries a spacing of two over its dimension: two ninths for the family sector, two twenty-sevenths for its colour extension, one eighth for the mass sector. The three are locked to a common value — sixteen times the last, nine times the first and twenty-seven times the middle all equal two — with the middle spacing sitting between the other two.

**T.FR.5.4** $r_j$ — **The Koide Window Ends Where The Lightest Radius Vanishes** · Phys.

$r_1(\pi/12)=1+\sqrt2\cos(3\pi/4)=0$ exactly, and $\pi/12$ is the smallest positive zero of any of the three radii ($r_0$'s is $3\pi/4$, $r_2$'s is $17\pi/12$). So the interval $(0,\pi/12)$ is the positivity region of the radii, and its endpoint is where the lightest Koide state goes massless.

**T.FR.5.5** $\varkappa_\nu,\varepsilon_q^{(\nu)}$ — **The Seal Angle** · Phys.

$\varepsilon_q^{(\nu)}=\tfrac12\sin^2(\tfrac18)=7.77189\times10^{-3}$, and $1-4\varepsilon_q^{(\nu)}=1-2\sin^2(\tfrac18)=\cos(\tfrac14)=0.968912$. The seal sits at $3.1\%$ of the ceiling $\tfrac14$: every bound state below it is more aligned with the real axis than the rung-$1$ seal.

**D.FR.6.1** $\mathcal{H}_\omega,\hat{\chi},\hat{\kappa},\mathcal{H}_{\mathrm{ext}},\mathbf{F}_{\mathrm{ext}}$ — **External Doublet** · Phys.

A chain and its image under the pair reversal span a two-dimensional space, and three involutions act on it — the swap, the imaginary antisymmetric combination, and the difference of their projections. Left and right are its two circular combinations, and the external carrier tensors the vacuum space with this doublet.

**T.FR.6.1** $\hat{\omega},\hat{\chi},\hat{\kappa},H^1$ — **Pauli Triplet** · Math.

The three involutions square to the identity, anticommute pairwise, and multiply into each other up to a factor of minus $i$ — the Pauli algebra in another guise — so the left and right projections split the doublet cleanly.

**T.FR.6.2** $\mathbf{F}_{\mathrm{ext}},F_{LR}$ — **External Field** · Phys.

The spin operators act only on the vacuum factor and commute with the left-right projections, and the algebra commuting with all three of them is everything on the new doublet. In the basis diagonalising the chirality the field splits into a vacuum part and a mixing part, the left-right amplitudes are equal, and the spectrum is the vacuum levels shifted symmetrically, with a pair gap of twice the mixing strength.

**T.FR.6.3** $\mathbb{Z}_2^4,\mathrm{CPT}|_{\mathcal{H}_\omega}$ — **CPT Algebra** · Phys.

The four reversals generate a sixteen-element abelian group. Charge conjugation multiplies a chain's weight by the parity of its edge count, ledger reversal conjugates it, and parity conjugation conjugates it with the winding phase, so the combined CPT multiplies by a single scalar — one the supertrace sees and the two involutions alone do not.

**T.FR.6.4** $\mathrm{Ad}_{\mathbb{S}},J^+J^-$ — **Adjoint Grading** · Math.

The adjoint action of the swap has graded trace four, and exactly forty-five of the interface subsets mix a bosonic interface with a transition. A word of alternating transitions then lands in the even-graded carrier at twice its length.

**T.FR.6.5** $J_\eta,\mathcal{W},U_{ij}$ — **Time Reversal Metric** · Phys.

Flipping the shift's sign is a reflection preserving the metric's signature. The sum of the three $W$ is a spin-one operator whose cube is three times itself, which makes the threefold rotation an explicit exponential of it, and the same construction gives the transpositions.

**T.FR.6.6** $T_{ab}(\mathbf{F}_{\mathrm{ext}})$ — **Bloch Decomposition** · Math.

Expanding a pair operator against the sixteen Pauli products gives its coefficients, and the external field is of rank one exactly when its vacuum vector is non-zero; the supertraces of the pieces then follow from those coefficients.

**T.FR.6.7** $F_W,g_{0i},\Pi_{\mathcal{R}},\Pi_{\mathcal{V}}$ — **Weak Sector Split** · Phys.

The weak sector is exactly the three-dimensional mixed eigenspace spanned by the $W$, and the shift's spatial components are the wedge parameters scaled by the squared lapse. The symmetric sector's dimension counts the positive signature entries and the antisymmetric one's the negative — three against one.

**T.FR.6.8** $\delta_\ell,\tfrac{2}{3}$ — **Rational Obstruction** · Math.

The traceless diagonal generators give only two independent directions. The three-cycle restricted to the sum-zero plane has the cyclotomic cubic as its characteristic polynomial, which has no rational root, so the eigenvalue ratios are irrational; the tetrahedron's defect ratio, two thirds, coincides with the square of the polygon critical density.

**T.FR.6.9** $x^0,\Theta_{\mathfrak{L}}$ — **Ledger Time** · Phys.

The time coordinate is the tick itself, so the lapse enters the metric through the squared proper time of a purely temporal step. The shift reflection preserves the metric, ledger reversal conjugates the weights, and the inner product is the sum of squared magnitudes.

---

**D.FR.0.7** $\zeta,\Phi_n,\widehat{W},W_t,d_j$ — **Radar Transform** · Phys.

The transform of a ping window: the root of unity, the cyclotomic polynomial it vanishes at, the window's coefficients and their read. The read is the normalised sum of the window against the inverse powers of the root.

**T.FR.0.9** $\prec,e_j,r_j$ — **Every N** · Phys.

The forced order is not special to two exchanges: for any number of pings, every emission before its own reception and every reception before the next emission leave exactly one total order of the whole sequence — the alternating emission, reception, emission, reception.

**T.FR.0.10** $\mathcal{R}_o,d\tau_\pm,n,k$ — **Window Economy** · Phys.

The three faces of the ladder: one ping gives the position, two give the velocity as half the difference of the legs, and three give the acceleration as half the difference of two successive velocities. A law of degree $k$ needs at least twice $k$ pings, so the minimal window for degree $k$ is exactly $2k$ — and the transform inverts the window exactly.

**T.FR.0.11** $\zeta,\Phi_n,\widehat{W},W_t$ — **Exact Inversion** · Phys.

The roots of unity are orthogonal: the sum of the powers over one period is the period itself when the frequency divides it and zero otherwise. So the read inverts the window exactly, and the energy of the window is the period times the energy of the read — exactly, in the cyclotomic field, with no approximation anywhere. The root vanishes at its own cyclotomic polynomial.

**T.FR.0.12** $\mathfrak{R},I_{\mathrm{hid}},\gamma(o,\Sigma),A_\mu,F_{D^-}$ — **Three Ways to Fail** · Phys.

Invariance fails in exactly three attributable ways, and each of the three read classes carries one. The observer's own path moves the read, so that row is observer-relative; the shift of the potential moves the potential but not the field, so that row is gauge; and the mask zeroes the seal, so that row is hidden. There are three mechanisms because there are three classes, and no fourth for a sharper reason: a fourth read would have to read the masked sector, and the mask is provably zero there on every accessible level — the locked sector projects away and nothing in an accessible algebra reaches its kernel. That is why no accessible read ever distinguishes two representatives.

**D.FR.0.6** $\Omega,N_i,s,d\tau_\pm,\Delta\tau_{\mathrm{rt}},d,\mathcal{R}_o,\mathfrak{R},\epsilon,\ell$ — **Two Legs** · Phys.

The two legs out and back read off the lapse and the shift: the chart time per leg is the cell width over the lapse offset by the shift, the round trip is their sum, and the resolving pair is the half round trip and the half difference. The register of inter-system reads is three: the end-register difference, the integer winding, and the binary seal. A single edge is one tick long.

**T.FR.0.6** $\prec,\Delta\tau_{\mathrm{rt}},d$ — **Round-Trip Order** · Phys.

Two exchanges with the pair, each emission before its own reception and the first reception before the second emission, leave exactly one total order of the four events: emission, reception, emission, reception. Of the twenty-four orderings exactly one survives. And the round trip counts even, so its half is an integer on the ledger — the half-visit reading is not available.

**T.FR.0.7** $\mathcal{R}_o,d\tau_\pm,s,\widehat{\mathfrak{L}},\mathfrak{u}_\infty$ — **Two Resolvents** · Phys.

Both legs solve the null condition of the chart exactly, so the mean of the two is fixed by the lapse alone and their difference by the shift alone: one ping gives the position, two give the velocity, and when the shift vanishes the two legs agree and no velocity read exists. The readings of a ping ladder land in the clopen algebra, and the algebra is isomorphic to the clopen sets — but the ledger's point at infinity is no finite word's ultrafilter, so the ladder has a limit it never attains.

**T.FR.0.8** $\mathfrak{R},q_{\mathrm{EM}},n_{E_{\mathcal{R}}},\ell,\mathfrak{u}_\infty$ — **The Frame Identity** · Phys.

The inter-system read is the telescoped end difference, and the interior composition cannot move it: every composition of a fixed charge sector gives the same end read. The register of reads closes at three, with no fourth. A photon is one edge and lives one tick, so it reads the directed count at one end and at the other — and the radar's limit is the same number, because there is no read class left for the two frames to differ in. What the observer obtains at the limit is exactly what the photon carries, and since the limit point is never reached, complete information is never obtained.

**D.FR.7.4** $\mathfrak{ad},\mathcal{N}^{(\varepsilon)},\mathcal{N}^{(\delta)}$ — **Octet Counts** · Phys.

The two counts the seals leave behind: what remains of the nine pairings once the trace is taken off, and what remains of the twenty-seven triples once the antisymmetric line and the symmetric part are removed. The adjoint is the roots plus the rank.

**T.FR.7.4** $\mathcal{N}^{(\varepsilon)},\mathcal{N}^{(\delta)},\mathfrak{ad},C_{\mathfrak{q}}$ — **The Two Octets** · Phys.

Each seal removes exactly one dimension — the trace from the nine, the antisymmetric line from the twenty-seven — and what is left is the adjoint: six roots and two Cartan directions, eight in all. The triples keep two copies of it and the pairings one, so the base set carries the adjoint twice, eight and eight, which is the sixteen-capacity itself. The cyclic relabelling that preserves the antisymmetric seal acts on the adjoint with eigenspaces of dimensions two, three and three — the two fixed directions and the two triangles — which is the hexagon with its doubled centre. And nothing unsealed carries a seal at all: every colour-sealed composite lies in the antisymmetric triples or in the sealed pairings.

**D.FR.7.1** $B,M,Q_k,W_k,g_\delta,g_\varepsilon$ — **Baryon and Meson** · Phys.

A baryon is the antisymmetric triple of colour vectors and a meson their trace against a dual one, the charge of a sealed chain being the sum of its parts' core charges. The charge weight is a coefficient of the $k$th power of a three-term Laurent polynomial, and the pairings split into those whose half-edges fall into triples and the remainder.

**D.FR.7.2** $\mathcal{E}_\varepsilon,\mathcal{E}_\delta,\Sigma_n,\Sigma_p,\Sigma_{\bar{p}},\Sigma_{\pi^0},\Sigma_{\pi^\pm}$ — **Particle Sets** · Phys.

The external domains collect registered sets by their chain type. The charge sectors are then read off by charge: the neutral and unit-charge baryon sets, the reversal of the latter for its antiparticle, and the neutral and charged meson sets.

**T.FR.7.1** $B,M,\Pi_{\mathcal{C}}$ — **Antisymmetric Invariant** · Math.

A sealed region's strong operator is just the restriction to it. The two invariants of the colour algebra are the antisymmetric triple and the trace — one each in the triple tensor power and in the space of operators — and the baryon and meson are built from exactly those.

**T.FR.7.2** $Q_k,W_k,g_\delta,g_\varepsilon$ — **Charge Weight** · Phys.

Charge is additive over chains and its image is the integers from minus $k$ to $k$ with no thirds among them; the weights are the binomial rows, symmetric, with the centre four thirds of its neighbours. The pairings begin one, zero, three, ten, fifteen, one hundred five for the non-triple part, while the triple part vanishes off the multiples of three.

**T.FR.7.3** $\omega,\Sigma_{\bar{A}},m_{\mathrm{hid}}$ — **Reversal Invariance** · Phys.

The reversal reverses each edge without moving either endpoint, so a region keeps its vertices and only the incidences swap — which is why the boundary and the registered counts come out the same. The metric length is symmetric in the two endpoints, so the interior winding and the spin are unchanged too, and the only thing the reversal flips is the charge. Every antiparticle therefore carries its particle's mass, and the antineutrino is defined as the reversed neutrino set.

---

**T.FR.7.5** $B,\mathbb{F},O(n),n_{\max}$ — **The Four-Node Floor** · Phys.

An antisymmetric triple vanishes whenever two of its legs land on the same node, so a sealed antisymmetric vertex needs three distinct neighbours and at least four nodes — and four is the unique minimum, because two has one neighbour and three is odd. That fixes the card of each floor: the tetrahedron has four nodes of degree three and the cube eight of degree three, both exactly at the ceiling, while the octahedron has six nodes of degree four and sits over it, so its overflow is positive and it is locked. It also identifies two counts that arrive by different routes: the minimum cover's weight is four to the number of covers, which at two covers is sixteen — the same sixteen the octet count reaches from the triples, and the same sixteen as the capacity.

**D.FR.7.3** $\Pi_\nu,\Pi_\ell,T_3^{(\nu)},T_3^{(\ell)},T_3^{(\bar\nu)},T_3^{(\bar\ell)},T_3^{(n)},T_3^{(p)},T_3^{(\pi)},Y^{(\nu)},Y^{(\ell)},Y^{(\bar\nu)},Y^{(\bar\ell)},Y^{(n)},Y^{(p)},Y^{(\pi)}$ — **The Leg Register** · Phys.

The two legs of the charge doublet are the null leg and the unit leg, projected by the two halves of the identity against the third Pauli matrix. Each leg carries half a unit of weak isospin, the null leg negative and the unit leg positive. Reversal negates the isospin along with the charge, so the conjugate legs — the ones the reversal produces — carry the opposite isospin, and the neutron and the proton carry the same two values as the doublet legs, because their charge sectors are the same two charges. On the meson space the isospin is the charge itself, so the trace pairing carries none of either. Every leg hypercharge is the leg charge minus the leg isospin, in the same relation the electroweak charge already obeys.

**T.FR.7.6** $\Pi_\nu,\Pi_\ell,T_3^{(\nu)},T_3^{(\ell)},T_3^{(\bar\nu)},T_3^{(\bar\ell)},T_3^{(n)},T_3^{(p)},T_3^{(\pi)},Y^{(\nu)},Y^{(\ell)},Y^{(\bar\nu)},Y^{(\bar\ell)},Y^{(n)},Y^{(p)},Y^{(\pi)}$ — **Per-Leg Hypercharge** · Phys.

The register closes to four values. Both doublet legs, the charged and the null, together with both baryon legs, the proton and the neutron, carry hypercharge one half; both reversal-images carry minus one half; and every meson carries zero, because its isospin is its charge. The reversal-image hypercharge is the negative of the leg's, by the same reversal that flips the charge. Each leg satisfies the charge relation: isospin plus hypercharge equals charge, per leg: the null doublet leg and the antiproton-conjugate read zero, the unit leg and the proton read one, the charged conjugate reads minus one, and the meson reads its charge. The neutral right-handed leg therefore carries the partner's hypercharge sign-reversed and couples through the charge-neutral channel alone.

**D.FR.8.1** $\theta_A,\varkappa_A,\varpi_A$ — **The Sector Phase** · Math.

One edge law serves every channel: the phase angle inverts the rank, $\theta_A=4/\varrho_A$, and half of it is the channel angle $\varkappa_A=\theta_A/2$, so the phase is $\varepsilon_q=\tfrac12\sin^2\varkappa_A$ and the real-axis projection is $\varpi_A=\cos\theta_A$. The projection is the negentropy fraction, $\varpi_A=1-4\varepsilon_q$, so it runs from one at the aligned ray to zero at the vacuum and, past the vacuum, negative. A rank of sixteen gives the seal angle $1/4$; a rank of one gives $4$.

**T.FR.8.1** $\varpi_A,\varrho_A,\theta_A$ — **The Negativity Band** · Math.

The projection is negative exactly when the angle lies past the virtual ray, and an angle past the virtual ray means a rank below $8/\pi$. Since the rank is a positive integer the wrap-around cannot occur, and the band is the interval between the two zeros of the cosine: $8/(3\pi)$ below and $8/\pi$ above, that is $0.84883$ to $2.54648$.

**T.FR.8.2** $\theta_A,\varrho_A$ — **No Sector on a Pure Ray** · Math.

The virtual ray would require a rank of $8/\pi$ and the antialigned ray a rank of $4/\pi$, neither of which is an integer. Every sector therefore sits off both rays, and the two pure directions are limits rather than channels.

**T.FR.8.3** $\varpi_A,\varrho_A$ — **The Curvature Channels** · Phys.

The nine ranks are $1$, $3$, $5$ and $8$, and only the rank-one value lies inside the negativity band, so exactly the four rank-one channels — the charged Higgs, the two poles and the photon line — have a negative projection. Their projection is the cosine of four, or $-0.65364$; the remaining three values are $0.23524$, $0.69671$ and $0.87758$. A negative projection marks a channel with no internal structure left to spend, whose content is curvature rather than configuration.

**D.FR.8.2** $a_{\varrho=1},\varepsilon_q^{(\varrho=1)}$ — **The Rank-One Amplitude** · Phys.

The rank-one sector's phase charge is one half of the sine of two squared, and the unit amplitude built from it is the rectangular root pair of the branching tree: the real part the square root of one minus twice the charge, the imaginary part the square root of twice the charge. In the rank-one fold the charge reads the complement: the real part is positive cosine of $\pi-2$ and the imaginary part the sine of $\pi-2$, so the amplitude is exactly $e^{i(\pi-2)}$.

---

**D.FR.8.3** $\mathcal{R},\varepsilon_q^{\mathrm{floor}},\varepsilon_q^{\mathrm{pole}},\varepsilon_q^{\mathrm{fam}},\varepsilon_q^{\mathrm{real}},\varepsilon_q^{\mathrm{amb}},\Omega^{\mathrm{floor}},m^{\mathrm{pole}},\mathfrak{n}$ — **The Four Reads** · Math.

Every channel is read in one of four seats. The floor is the unentangled vacuum: the phase charge vanishes and the lapse is one, and it is the ground the other seats are measured against. The pole counts alone, a pure metric count in nats with no rotation, so a register count of one thousand two hundred eighty reads $\ln 1280$ over $\mathfrak{h}$, and nine hundred sixty reads $\ln 960$ over $\mathfrak{h}$. The family seat carries the per-member rung phase of the Koide ladder, from zero to one half, before any ambient error is laid on. The reality seat carries the ambient value the observation lands on, after the ten-to-six asymmetry and the drift; the calibration that fixes it lives outside the corpus, so no measured number is a corpus theorem.

---

**D.FR.8.4** $\theta_j,\Theta_j,\delta_{\mathrm{ch}},\varepsilon_q^{(j)},\mathrm{Or}$ — **The Family Read** · Math.

Three rungs sit one third of a turn apart, the first offset from the edge step by the sector's own spacing, and each rung's cone half-angle is read against the positron pole. A rung's phase charge is the quarter of the complement of its cone-angle cosine, so the three zones — inside the leptonic wedge below a quarter turn, the hadronic band across the quarter-to-three-quarter arc, and the region beyond it — fall out of the cosine alone, with the band edges at the two conjugates of the half-square-root of two. The rung-to-lepton assignment is declared here rather than derived: the first rung is the electron, the second the muon, the third the tau. Each member's phase charge is its own rung, so the family read is the per-member read.

---

**D.FR.8.5** $\varepsilon_q^{\mathrm{amb}},\Omega^{\mathrm{amb}},\mathcal{M}$ — **The Ambient Field** · Math.

The ambient phase charge is a field on the flavour locus, running from zero at the flat floor to a quarter at the dense-matter horizon, and the ambient lapse is the complement of four times it. At the flat end the lapse is one; as the quarter is approached the lapse tends to zero. The reality seat of the family sector takes this field as its value, and the ambient lapse is the lapse itself: \Omega^{\mathrm{amb}} = \Omega.

**D.FR.8.6** $\sigma_{\mathrm{rot}},\rho_{\mathrm{rot}}$ — **The Family Read Is a Rotation** · Math.

The rung index that the family read follows is the cyclic step one onward, an even permutation with a positive registration sign, so the identification of the Koide rung with the family index is a proper rotation of the family circle, carried through a quarter and back. The sign is declared here, not derived: the causal sense that makes creation precede dissolution, and thereby fixes which of the two orientations is the physical one, is still deferred to a later stage.

**T.FR.8.4** $\theta_A,\varkappa_A,\varpi_A,\varrho_A$ — **The Alignment Order** · Math.

On the flat side of the carrier a larger rank means a smaller angle, and over the admissible range the half-angle sine rises while the cosine falls. So rank orders the sectors: the phase is strictly decreasing in the rank and the real-axis projection strictly increasing, and the largest rank sits closest to the aligned ray.

**T.FR.8.5** $\mathsf{w}_\nu,\varkappa_\nu,\theta_{\varrho=1},C_{\mathfrak{q}},a_{\varrho=1}$ — **The Seal as a Root** · Math.

The rank-one angle is four, and half of it over the qubit count is one eighth, the seal phase itself: the sealed phase $\varkappa_\nu=1/8$ is the rank-one angle four divided by twice the qubit count sixteen, no free parameter. And the seal root to the qubit power is the exponential of two, which is minus the conjugate rank-one amplitude, exact.

**T.FR.8.6** $\varrho_A,\theta_A,\varepsilon_q$ — **Integrality Is Isolated** · Math.

The recovered rank is the four over the arc-cosine of the phase charge complement. At the isolated levels four over an integer at least two it recovers that integer exactly; at the rank-one charge the cosine folds and the recovery is $4/(2\pi-4)$, not an integer. So integral recovery is a set of isolated points, and a composite rank — a continuous object — lands on an integer only at the null rate; no integer is hunted where none is.

**T.FR.8.7** $\theta_j,\Theta_j,\mathrm{Or},\delta_\ell$ — **Three Members, Three Zones** · Math.

At the charged-lepton step two ninths, the proper rotation lands the three members in three distinct bands: the first below a quarter turn, the second beyond three quarters of a turn, and the third between them. It is a conditional consequence of the declared rotation, not an unconditional property of the regon; the perpendicular or reflective identification would trade the second and third members. Nothing here claims this zone pattern is unique.

**D.FR.5.6** $\mathsf{w},\varphi_j,\mathfrak{r}_j,\hat Q_r,\mathfrak{C}^{\cos}_{1},\mathfrak{C}^{\cos}_{2},\sigma^{\mathrm{br}}_j,Q_r^{\mathrm{sb}},\Phi_{\mathrm{adm}},\mathsf{D}_{\mathrm{fam}},\mathsf{s}_j$ — **Spacing, Branch and the Admissible Arc** · Math.

The family triple need not be regular. The spacings between the three rays are free, the equal-increment drift is their flat member, and two defect sums record how far any triple sits from the regular one: the sum of the cosines, and the sum of the doubled-angle cosines. Two ratios come out of a triple — the signed one, taken on the chart's own radii, and the same-branch one, taken on their moduli — and the arc where a radius stays non-negative is where the chart and the spectrum agree. Four family azimuth-ratio pairs are carried as measured data.

**T.FR.5.6** $\hat Q_r,\mathfrak{C}^{\cos}_{1},\mathfrak{C}^{\cos}_{2},Q_r$ — **Two Defects Carry the Ratio** · Math.

The sum of the radii and the sum of their squares are each linear in the two defect sums, so the ratio depends on a triple only through those two numbers. Setting it to two thirds is one equation between them, so the regular triples form a curve in the defect plane rather than a point — which is why a regular triple reproduces the Koide value at every azimuth and why leaving the value requires moving in two directions at once.

**T.FR.5.7** $\mathfrak{r}_j,\hat Q_r,\sigma^{\mathrm{br}}_j,Q_r^{\mathrm{sb}},\mathsf{w}$ — **Conjugation, the Reversed Rays, and the Drift** · Phys.

Conjugation sends the azimuth to its negative and reverses the order of the rays. At equal spacing the reversal is a permutation of the same three radii, so the triple and its ratio are conjugation-even, and the regular case is symmetric under the operation. The drift destroys that: the reversed and conjugated radius equals the original only when twice the ray index equals three, which no ray index satisfies, so every nonzero drift is conjugation-odd and singles out a direction — hence a branch. Read on the same branch, the ratio never exceeds the signed one, with equality exactly when no radius has been conjugated.

**T.FR.5.8** $\hat Q_r,Q_r^{\mathrm{sb}},\sigma^{\mathrm{br}}_j,\mathsf{D}_{\mathrm{fam}},\mathsf{w}$ — **The Drift Succeeds Only Through the Conjugate Branch** · Phys.

For the charged leptons and the down quark the drift does reach the measured ratio, but at every root one radius is negative: the triple carries two rays and one conjugate. Read on the same branch those roots fall to about 0.63 and 0.52, far from the targets. The up quark is not reachable at all — the ratio's maximum at its azimuth is 0.808 against the required 0.849 — and the neutrino is the single family with a same-branch root, all three radii positive and the signed ratio equal to the physical one.

**T.FR.5.9** $\mathsf{s}_j,\mathfrak{r}_j,Q_r^{\mathrm{sb}},\mathsf{D}_{\mathrm{fam}},\Phi_{\mathrm{adm}}$ — **Two Spacings Reach Every Family** · Math.

Free both spacings and the obstruction dissolves. The ratio is continuous on the region where every radius stays non-negative, and at each measured azimuth it brackets the target from above and below within a narrow interval of one spacing, so a root exists on the same branch for all four families. The failure was the count of parameters in the drift, not the spacing itself.

---

## HD — Hadronic Strata: Strata 4 at Era 1
**M.HD.8.1** $\mathrm{NT}$ — **Unique Factorisation** · Math.

Every integer above one is a product of primes in exactly one way up to the order of the factors.


**D.HD.1.1** $T_\ell,D_\ell,\mathcal{L}_\phi,T^{\mathrm{H}},T^{\mathrm{C}},Z_N,X_N,\hat{L}_z$ — **Lattice Operators** · Phys.

Translation and the difference quotient are the two operators on the lattice; the scalar field's Lagrangian yields both the metric stress and the canonical one, and the finite clock and shift operators generate the residue lattice with a shift by one. The angular derivative completes the set.

**T.HD.1.1** $\mathrm{Cat}_m,j(e),\mathrm{Hom}(\mathbb{Q}/\mathbb{Z},S_3)$ — **Dyck Words** · Math.

Words of alternating transitions that never go negative and return to zero are counted by the Catalan numbers. Each edge contributes half the sign difference of its endpoints, these junctions telescope to the chain's charge, a closed chain carries none, and the boundary operator squares to zero. The rational circle admits no non-trivial homomorphism into the symmetric group.

**T.HD.1.2** $D_\ell,u(\theta)$ — **Lattice Commutator** · Math.

The commutator of position with the difference quotient is minus the translation, and the continuum limit recovers the canonical commutator. On the threefold generator the exponential is an explicit quadratic expression that composes by adding angles and returns the colour rotation at a third of a turn; the thermal coefficient stays positive throughout the read-off range.

**T.HD.1.3** $T^{\mathrm{H}},T^{\mathrm{C}},\kappa^2\rho$ — **Stress Comparison** · Phys.

The canonical and metric stress tensors are negatives of each other, and the metric one is conserved exactly when the field satisfies its own equation. Its trace measures the violation of conformal invariance by the mass, and a comoving frame with no pressure gives the dust form.

**T.HD.1.4** $\mathfrak{T},Z_N,X_N,\Delta x\Delta p,\Delta L_z$ — **Uncertainty Lattice** · Phys.

No finite-dimensional pair of matrices realises the canonical commutator as the identity, so the lattice regulators commute only up to a phase; the clock and shift operators satisfy that twisted relation and each has order $N$. The oscillator levels give equal spreads in position and momentum, saturating the bound, and the two-level case shows the same trade-off at a half-unit commutator.

**T.HD.1.5** $D_\ell,g_{\mathrm{pp}}$ — **Telescoping Sum** · Math.

The stepped difference quotients telescope to the total change, matching the derivative's integral exactly. The plane-fronted wave metric has unit determinant and vanishing scalar curvature, with its Ricci tensor concentrated in the one null direction, and its conservation law reduces to a single time derivative of the density.

**D.HD.2.1** $\Delta x_{\mathrm{B}},V_{\mathrm{eff}},\rho_{\mathrm{B}},\ell_R,r_s,\ell_G$ — **Floor Scale** · Phys.

The floor's length is the reciprocal of its hidden mass, its volume the cube of that length, and its density the mass over the volume. From those follow the curvature radius of that density, the Schwarzschild radius of the mass, and the tick scale fixed by Newton's constant.

**T.HD.2.1** $\Delta x_{\mathrm{B}},\rho_{\mathrm{B}},R$ — **Floor Curvature** · Phys.

The floor's length falls below the tick scale once it carries at least two units of interior energy, and its volume and density follow in closed form. A flat metric with a perfect-fluid stress has scalar curvature built from the trace and the cosmological term, and a pressureless floor gives the time-time component of the Einstein tensor directly.

**T.HD.2.2** $\Delta x_{\mathrm{B}}^2\kappa^2\rho_{\mathrm{B}},r_s,\ell_G$ — **Scale Ordering** · Phys.

The curvature radius is always shorter than the floor's own length, so a floor sits inside its own curvature horizon. The Schwarzschild radius exceeds that length from two units of energy upward with the ratio growing as the square of the energy, and the floor drops below the tick scale from three units on.

**T.HD.2.3** $C_{\mathfrak q},D_\tau,N_{\mathrm{c}},\Delta x_{\mathrm{B}}$ — **Threefold Threshold** · Phys.

Three ceilings that land on three are one ceiling read three ways: the vertex degree, the dimension of the Lie algebra that would have to fit, and the point where the floor drops below the tick scale. Each is the level count reaching the tick count that the capacity saturates at, which is why the number is the same in all three.

**D.HD.3.1** $\mathcal{B},E_\pm$ — **Binding Functional** · Phys.

The binding of one state against three compares its squared mass with the sum of theirs, and the two ladder operators raise and lower along the third axis.

**T.HD.3.1** $RV,\mathcal{B},E_\pm,x_+ x_-$ — **Binding Spectrum** · Phys.

The trace equation ties curvature to mass density. The four sectors order by squared mass, every one of them is bound against the unit triple, and the unit state's binding is fixed at minus twice its mass — an exact rational. The ladder operators shift along the third axis, and the two read-off fractions multiply to at most a quarter.

**T.HD.3.2** $\Theta_{\mathfrak{L}},Z_B^{\mathrm{N}},T_q$ — **Weighted Mean** · Phys.

Reversal fixes every alternating word, and an integral winding reduces the CPT scalar to a sign. The neutral sector's weight is twice either charged one's, the two charges agreeing with each other, and a weighted mean is unchanged by rescaling every weight — so the thermal read-out ratio is four thirds, distinct from the other ratios on offer.

**D.HD.4.1** $\gamma_{ij},\mathcal{N},\mathcal{N}_i,E,\mathrm{KE},\Delta S_{\mathfrak{L}}$ — **ADM Variables** · Phys.

The spatial part of the metric and its inverse define the three-geometry, the off-diagonal components are the shift, and the lapse squared is the conformal factor plus the shift contracted with the inverse. Energy is the negative time component of momentum, the kinetic energy is what remains after the rest term, and the rest mass is the tick-scale entropy over the tick.

**D.HD.4.2** $c(i),A_0,B_0,M^{\mu\nu\lambda},L_{ij}$ — **Family Direction** · Phys.

The family direction is a four-component object whose three parts are cosines evenly spaced around a circle, carried around by the colour cycle. Two combinations of the gauge couplings built from those cosines give the mass formula, and the antisymmetric moment and the angular momenta follow from position against stress and against momentum.

**T.HD.4.1** $\mathcal{N},E,\mathrm{KE},\Delta S_{\mathfrak{L}}$ — **ADM Mass Shell** · Phys.

The lapse squared times the spatial determinant is minus the determinant of the four-metric, and the inverse metric takes its block form. The mass-shell condition is equivalent to a relation between energy, the shift contraction and the spatial momentum, and the positive branch gives the energy as the lapse times the relativistic factor less the shift term.

**T.HD.4.2** $m_i^2,A_0,B_0$ — **Mass Window** · Phys.

Both combinations of the couplings are sums of squares plus a positive remainder, so they bound the masses from either side and every mass is positive. The three squared masses average to three times the mean combination, and their differences are fixed by the phase of the family direction.

**T.HD.4.3** $E_p,Q,E_\ell^{\max}$ — **Decay Kinematics** · Phys.

Energy conservation together with the mass-shell conditions fixes the proton and lepton energies in closed form. If the parent and daughter masses coincide the proton recoil is negative, and if the masses are degenerate the Q-value is negative outright — so a degenerate spectrum forbids the decay.

**T.HD.4.4** $M^{\mu\nu\lambda},L^2,\chi_\ell$ — **Angular Moment** · Phys.

The divergence of the antisymmetric moment is the antisymmetry of the stress plus the two transport terms, so a symmetric conserved stress makes the moment conserved. The squared angular momentum splits the total moment into a radial part and the orbital term, which gives the radial equation.

**D.HD.5.1** $\Gamma_{\mathrm{tr}},\varepsilon_{\mathrm{EM}},E_{\mathrm{EM}}^{\mathrm{self}},m_{\mathrm{eff}},f_{\mathrm{EM}},V_{\mathrm{EM}}$ — **Electromagnetic Self-Energy** · Phys.

The read-off transform maps the equilibrium fraction into the thermal coefficient. The coupling is the elementary charge squared over four pi, the self-energy of a charge is the Coulomb form at the floor's own length, and the effective mass adds that to the hidden mass; a screening factor and the two-body potential complete the set.

**T.HD.5.1** $\Phi,\Gamma_{\mathrm{tr}}$ — **Newtonian Limit** · Phys.

A static weak field in the standard gauge has only the time-time component of the linearised Einstein tensor, which is twice the Laplacian of the potential, so the field equation is Poisson's. A radial point source solves it with the Coulomb form, and at the floor's own length the potential equals a quarter of the interior entropy. The transform rises from zero to a third at the midpoint and never exceeds a third, so its reciprocal is at least three.

**T.HD.5.2** $E_{\mathrm{EM}}^{\mathrm{self}},\Delta m_{\mathrm{EM}},Q_{\mathrm{corr}}$ — **Shell Energy** · Phys.

Integrating the field energy outside a shell gives the Coulomb difference of two inverse lengths, while a uniformly charged ball gives a finite fifth of the surface value. Either way the self-energy is the coupling times the charge squared against the hidden mass, so the mass shift between unit and zero charge is a fixed multiple of the coupling.

**D.HD.6.1** $\Sigma_{\mathrm{cl}},\Sigma_{\mathrm{B}},m_{\mathrm{rest}}^{\mathrm{ref}},\varepsilon_{\mathrm{crit}},\Delta_g$ — **Sector Entropy** · Phys.

A charge sector carries an entropy, the logarithm of its weight, and the neutral-to-unit gap is the difference of two of them. The reference rest mass adds that entropy to the interior energy along with the self-energy term, the critical coupling is the gap over six times the normalisation, and the spectral gap is the difference of the two step measures against the coupling scale.

**T.HD.6.1** $G(c),\aleph_v,\Sigma_{\mathrm{B}}$ — **Gram Form** · Phys.

The Gram form of the family direction completes the square, so it is a sum of two non-negative pieces, and its complement against the coupling sum is another such sum. Along a chain the fluxes telescope to the charge with matching parity and magnitude, and the logarithmic gap between the neutral and unit sectors is the logarithm of four thirds, positive.

**T.HD.6.2** $D_S,\Delta_g$ — **Defect Ladder** · Phys.

The five Platonic solids each have a vertex defect summing to the full turn over their vertices, and the sine-squared of a quarter of that defect takes five distinct algebraic values. The dodecahedral one satisfies a quartic, the five order strictly, and the three gaps between consecutive values are positive multiples of one common scale.

**T.HD.6.3** $\Delta m,\varepsilon_{\mathrm{crit}},Q_\beta$ — **Critical Coupling** · Phys.

At six units of interior energy the reference rest masses are the logarithms of one thousand two hundred eighty and of nine hundred sixty plus the self-energy term, so the mass difference is the gap less six times the coupling. That difference changes sign exactly at a critical coupling — the gap over six times the normalisation — and the critical values at the two normalisations bracket an eighth.

**D.HD.7.1** $I_F,U(\gamma),\rho_{\mathrm{B}},\widehat{V}$ — **Interaction Strength** · Phys.

The interaction strength is the difference of squared field magnitudes between the charged and neutral configurations. The word observable multiplies the edge signs along a chain, the density scale is the coupling squared against the tick scale, and the vertex operator is the product of a raising step with a chirality projection.

**T.HD.7.1** $I_F,\mathbf{F}_{\mathrm{ext}}$ — **Field Trace** · Phys.

The trace of the external field is twice its vacuum component, and the trace of its square adds the vector's norm and four times the charge squared. So the interaction strength is four times the charge squared, and multiplying it by a quarter of the interior entropy reproduces the self-energy against the tick scale exactly.

**T.HD.7.2** $U(\gamma),D_S(m)$ — **Word Observable** · Phys.

On closed paths the word observable is a sign, multiplicative under concatenation and unchanged by reversal. If the individual charges sum to $Q$, the total junction magnitude over the chains has the parity of $|Q|$ and is at least $|Q|$. Integer combinations of a full turn with a half turn close up to just the two phases, and the step measure lands on one of the three extreme values zero, two or four exactly when the step count times the defect is a whole number of half turns.

**T.HD.7.3** $\Omega_{\mathrm{geom}},\rho_{\mathrm{B}}$ — **Face Census** · Math.

Compositions of a winding into three strictly positive parts number as a binomial of one less, and the unordered ones are that count plus the self-paired cases, halved. Allowing zero parts shifts the count to the second binomial, with the same halving.

**T.HD.7.4** $\widehat{V},Q|_{\mathcal{H}_{\mathsf{v}}}$ — **Nilpotent Vertex** · Math.

The charge restricted to the vacuum space is a projector onto its upper component, and the raising step carries the lower component to the upper. The vertex operator squares to zero with rank one, its kernel is everything but a single direction, it annihilates the right chirality while the left fixes it, and the third spin operator raises it.

**D.HD.8.1** $\Delta T,Q_\beta^{\mathrm{spec}},\mathsf{c},D(m),r_{\mathrm{intra}},z_i,\gamma_{\mathrm{ch}},\mathcal{R}_s,\sigma_\ell,\sigma_\nu$ — **Spectral Temperature** · Phys.

The temperature gap is five times the neutral squared mass, and the spectral charge is what remains after subtracting the lepton and neutrino densities against their Gram factors. The dodecahedral cosine fixes the reference angle, the step measure is a shifted cosine of the accumulated defect, and the intra-generational spread is the root of the largest value over the smallest non-zero one; the channel variables and the scaling ratio complete the data.

**T.HD.8.1** $\Delta T,Q_\beta^{\mathrm{spec}},\rho^{\mathrm{crit}}$ — **Temperature Gaps** · Phys.

The four sector gaps are fixed rationals, bracketed between the smallest and the largest. Every Gram factor lies between the two coupling combinations, so placing the densities at the upper bound makes the spectral charge positive and at the lower bound makes it negative, with the critical density between them pinned inside eleven to fifty-four.

**T.HD.8.2** $D_S(m),T_m(\mathsf{c}),r_{\mathrm{intra}}$ — **Chebyshev Steps** · Phys.

The step measure is a Chebyshev polynomial in the cosine of half the defect, so it stays within the range of that image. The fifth Chebyshev polynomial vanishes at the dodecahedral cosine and the corresponding step values are golden-ratio surds; the two intra-generational rows are exact algebraic numbers, the largest satisfying a quartic.

**T.HD.8.3** $z_i^{(\mathrm{ch})},\gamma_{\mathrm{ch}}$ — **Channel Cubic** · Math.

Each channel's three squared ratios are the roots of a cubic whose coefficients are their elementary symmetric functions, with the sum fixed at six and the pair sum set by the channel parameter.

**T.HD.8.4** $\Delta_g,\mathcal{R}_s$ — **Splitting Order** · Phys.

The three gaps order strictly and positively. One ratio is exactly the reciprocal of the square root of two, the middle generation's down-to-up ratio is exactly two, and the others sit strictly below and above it — with no single scale relating the ladders. These are geometric chord ratios on the family circle: they fix the ratios, not the absolute masses; the isolated quark mass magnitudes are read through the open-boundary Rung Mask Resolvent `T.IT.10.2` and remain outside this ratio law.

**T.HD.8.5** $\ln 1280,\ln 960,Q_\beta$ — **Log Ratio Bounds** · Math.

The ratio of the two logarithms is irrational for every rational offset and never equals four thirds for any real offset. It is positive and decreasing, bounded by its zero-offset value, which itself lies between twenty-six twenty-fifths and twenty-one twentieths.

**D.HD.9.1** $G_E,e_{\mathrm{run}},D_p,w_{\mathrm{mat}},P_{\mathrm{mat}},H_Q,\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},\varepsilon_\ast,P_{\mathsf{g}}$ — **Matter Weight** · Phys.

The gravitational parameter is the floor's length squared against the curvature of its own density, which evaluates to twice pi times the interior energy squared. The effective coupling screens by the distance ratio and that parameter together, and the matter weight is the reciprocal of a quadratic in the read-off, distributed over energies by a reweighted binomial.

**T.HD.9.1** $e_{\mathrm{run}},E_{\mathrm{EM}}^{\mathrm{path}},\varepsilon^{\mathrm{crit}}$ — **Running Coupling** · Phys.

Screening outside the floor's own length weights the shell integral by one half, giving exactly half the self-energy with no logarithm in it. The running coupling vanishes at the floor's length, so the coupling at that scale is the bare one scaled away entirely.

**T.HD.9.2** $D_p,w_{\mathrm{mat}},P_{\mathrm{mat}}$ — **Matter Distribution** · Phys.

The weights normalise, the mean energy is six times the matter weight and lies between two and six, and the weight itself sits strictly above a third and at most one. The variance is a fixed rational function of the read-off, and its ratio to the squared mean is bounded by a surd below a fifth.

**T.HD.9.3** $H_Q,P_{\mathrm{fib}},G(c(i))$ — **Fibre Entropy** · Phys.

The logarithm of the charge weight splits into an entropy of the fibre distribution plus its mean log-multiplicity, and that entropy has closed values at zero and at unit charge. The neutral-to-unit log gap then separates into a positive part and a fifth of a log two.

**T.HD.9.4** $\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},G^{\mathrm{eff}}$ — **Pole Threshold** · Phys.

The pole Q-value is the shifted root minus the masses that have to be paid, and its sign is decided by comparing the gap against a threshold — twice the parent mass plus the sum, times that sum. The emitted neutral lepton is the antineutrino, whose mass equals the neutrino's, so the sum is the charged lepton plus that mass; with the gap fixed by the spectrum and therefore independent of it, the decay is allowed exactly while those masses stay under the window edge, and raising the antineutrino mass shuts it off rather than easing it.

**T.HD.9.5** $\varepsilon_\ast,P_{\mathsf{g}}$ — **Screening Thresholds** · Phys.

The sign of the mass difference is decided by the product of site count, screening factor and coupling: below an eighth the difference is positive, above five twelfths it is negative. When positive, the neutron-to-proton ratio is trapped between one and a ratio of two logarithms that itself sits between sixteen fifteenths and fifteen fourteenths.

**D.HD.10.1** $G_{\mathrm{corr}},w_{\mathrm{mat}}^{\mathrm{fam}}$ — **Corrected Coupling** · Phys.

The correction parameter is half the site count times the screening factor and the coupling against the charge squared, and it rescales the gravitational parameter. Each of the three families carries a kept fraction and a discarded one; their product and their sum give the family matter weight — the sum over three times one minus the product.

**T.HD.9.6** $\widehat{V},P_L,P_R,\hat{\omega},\hat{\kappa},F_{LR},\widehat{Q}$ — **No Right-Handed Neutrino** · Phys.

The hand is not a free label. The only operator on the two-site fibre that swaps it is the reversal, and that same map is the one that flips the electric charge; at zero charge the two hands do not mix at all, so a left- and a right-handed neutral lepton would be different particles, never two states of one. The vertex that joins a neutral lepton to a charge discards the right-handed component, and the right-handed vertex is exactly the reversal-conjugate of the left-handed one. Reversal also reverses the causal word, and the reversed word — dissolution before creation — is not admissible, whereas the full reversal that swaps creation for dissolution as well leaves the admissible word untouched. So the right-handed neutral lepton exists exactly once, as the antiparticle, and carries its partner's mass; there is no second one.

---

**T.HD.9.7** $\delta_\nu,\delta_\ell,\delta_q,z_i^{(\nu)},\mathfrak{I}_{\mathbf{F}}$ — **The Neutrino Has No Sector** · Phys.

The nine sectors of the force index name no lepton: not a neutrino, not an antineutrino, not a charged lepton. The neutrino is measured on the core instead — its step is two over the core's dimension, one eighth, built from the same sixteen the carrier's core is made of — and the three step measures of the three channels saturate one identity, sixteen times the neutrino's step equal to nine times the charged lepton's equal to twenty-seven times the quark's, all equal to two. Each channel carries three families, the three roots of one cubic summing to six, ordered so the neutrino sits between the other two. So the neutral lepton has nowhere of its own to live: it appears only as the neutral leg of a vertex, and that leg is left-handed.

---

**T.HD.9.8** $\delta_\nu,\delta_\ell,\delta_q,z_i^{(\mathrm{ch})},\mathcal{C}(\Sigma;C),\mathcal{Q}_{\mathrm{c}}(\Sigma)$ — **The Census By Rung** · Phys.

Every channel seals at the rung where its charge first exists. The neutrino seals at the first, where the core is whole and there is neither charge nor colour to seal — and that rung is picked out on its own, because it is the only rung whose inverse dimension is the neutrino's own step measure, one eighth. The charged lepton seals at the second, where the photon enters: its seal is global, a net charge, with nothing local to seal. The quark seals at the third, where colour enters, and a lone colour charge leaves the colour boundary non-empty, so the region is not sealed and its strong operator vanishes — which is why a quark never materialises on its own. The fourth rung is not a particle at all: it is where the locked sector enters, the horizon the measurement theorem bounds. Three channels with three families each: three neutrinos, three charged leptons, and three colour states that never come free.

---

**T.HD.9.9** $c,\Sigma_{\mathrm{B}},\varepsilon_{\mathrm{crit}},\varepsilon^{\mathrm{crit}}$ — **One Product** · Phys.

Two blocks both call themselves the critical coupling: the running factor from the nuclear side, and the one built from the logarithm of four thirds. They are the same number when the product of site count, screening factor and coupling equals twice the lepton carrier dimension, and with that dimension at nine the product is eighteen. So the reciprocal of the sufficient bound is a hundred and forty-four, which is twenty-four times the crystal interior energy, and the exact threshold is 1.1067666 times that reciprocal. The hundred and forty-four is not chosen: it is eight times the product the mass ordering fixes.

---

**T.HD.9.10** $\Delta m_w,\varepsilon_{\mathrm{EM}},\varepsilon^{\mathrm{crit}}$ — **The Exact Threshold** · Phys.

The mass ordering turns over where the product of site count, screening factor and coupling reaches 0.1383458, not at the eighth the earlier theorem offers. Both edges are exact rational comparisons: two thirds to the eighth exceeds eight, and two thirds to the fourth stays under thirty-two. The measured coupling gives a product of 0.1313523, which is above the eighth and below the exact threshold, so the eighth is sufficient and not necessary — and the distance still left before the ordering reverses is 5.05% of the threshold.

---

**T.HD.9.11** $m_{\mathrm{pole}},\mu_{\mathrm{rest}}^{\mathrm{ref}},v^r,v^\theta,L_z,\Phi_{\mathrm{N}},m_{|\mathbb{C}|},E$ — **The Window is a Rest Read** · Phys.

Both window masses are pure register counts: the pole side is the logarithm of 1280 over the tick, the lepton-and-proton side adds only the multiplicity logarithms and the electroweak path energy. Neither sees a velocity, an angular momentum, or a potential anywhere in its defining expression, so every kinematic partial derivative vanishes identically. The metric decomposition of T.BO.7.2 therefore has nothing to strip: at the rest locus its three brackets vanish and the energy is exactly the |C|-quantum, and at unit interaction six the pole read equals the rest reference at zero charge. The ratio fixed by epsilon is thus already a rest-mass ratio.

---

**T.HD.10.1** $\rho_{\mathrm{B}},J_Q^\nu,W_3$ — **Mass Dimension** · Phys.

The tick scale carries dimension minus one half while the density is dimensionless, and the electromagnetic field and current then take the dimensions their own equation forces, the potential times the current being a half. The trinomial cube rewrites as a shifted sixth power, so the charge weight is the binomial row and the weights sum to sixty-four.

**T.HD.10.2** $\mathsf{g}_{\mathrm{fp}},a G_E$ — **Fixed-Point Coupling** · Phys.

The correction parameter times the gravitational one is fixed by the charge and the interior energy, and it reaches one only at a single special coupling. The self-consistent coupling solves a linear equation — equivalently a quadratic in the other form — with a closed positive root whose small-parameter limit is the uncorrected value.

**T.HD.10.3** $w_{\mathrm{mat}},w_{\mathrm{mat}}^{\mathrm{fam}},j$ — **Family Weight** · Phys.

A subset weight averages to between a third and one, and its mean energy is six times it. The family weight exceeds a third, reaches one exactly when every kept fraction is one, and collapses to the reciprocal of the quadratic in the symmetric case; the winding then fixes the spin at a half or at one according to its value.

**D.HD.11.1** $\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},\mathcal{H}_2,\hat{P}_{12},\varepsilon$ — **Pair CP** · Phys.

Charge-parity is the product of the two reversals, and a chain's CP image carries the phase of its winding. The pair weight is the product of the kept and discarded fractions; the two-chain carrier tensors the external doublet with the winding multiplet on each side, the meson carrier pairs a chain with its CP image, and the exchange operator composes that phase with the swap.

**D.HD.11.2** $\upsilon,\mathbb{M},\lambda^{(n)},W_n,\mathcal{T}_0,\Gamma_{\mathrm{res}}$ — **Spectral Field** · Math.

The dodecahedral angle generates a field of degree sixteen together with the two square roots. A configuration carries the sum of its step measures, the charge weight is a trinomial coefficient, and the temperature is the hidden mass over the density, with a channel count over the equivalence class.

**T.HD.11.1** $\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},W_2$ — **Pair Weight** · Phys.

Charge-parity is an involution preserving the phase's magnitude, trivial on even windings, and it reverses the charge. The pair weight completes the square about one eighth — peaking at a quarter there and vanishing at both ends of the read-off. That eighth is where the four vacuum barriers stand: with the electromagnetic channel present the edge phase is never exactly $0$ or $\pi$, and $\frac{\pi}{4}$ and $\frac{3\pi}{4}$ are one and the same virtual pole, so transitions and thresholds gather at the midpoint rather than at the ends.

**T.HD.11.2** $\hat{P}_{12},\hat{P}_{12}^{\mathrm{orient}},\varepsilon$ — **Exchange Operator** · Math.

The two-chain carrier's dimension is four times the product of the multiplet lengths. The exchange squares to the identity with spectrum in the two signs, and on the winding sector its trace is the multiplet length times the CP phase; the orientation-restricted version acts on the external doublet with a three-dimensional fixed space.

**T.HD.11.3** $W_n,\mathbb{M},\lambda^{(n)}$ — **Trinomial Identities** · Math.

The trinomial power rewrites as a shifted even power, so its coefficients are binomial and sum to four to the $n$. The dodecahedral angle satisfies a quartic whose square gives the square root of five, the field extension has degree sixteen, and the symmetric power's orbit count is a binomial in three consecutive cases.

**T.HD.11.4** $\mathcal{T}_0,\Gamma_{\mathrm{res}}$ — **Temperature Scale** · Phys.

The temperature is the square root of the gravitational parameter times a log two over two pi, in units of the tick — equivalently twice the horizon radius against the squared tick scale — so it carries dimension one half. The energies above it form a ray starting at the reduced temperature, and the admissible interior energies are the five Platonic integers.

**D.HD.12.1** $\mathcal{J},\hat{J}_\pm,\mathcal{T}_{\mathcal{J}},\mathcal{W}_{\mathrm{ch}},\mathcal{W}_{\mathrm{ann}},\Delta(m)$ — **Vacuum Ladder** · Math.

The two-dimensional space spanned by the vacuum and real directions carries the two nilpotent ladder steps, whose products are the sector projectors. A chain's carrier tensors that space with its external doublet and its winding multiplet, and the channel weight is the kept fraction squared, restricted to energies above the temperature.

**T.HD.12.1** $v,Q_J,\hat{J}_\pm$ — **Spectral Flow** · Phys.

The velocity deficit is the squared mass over the energy times energy plus momentum, so it stays positive for any mass. The ladder steps are nilpotent and their products onto the two directions are the projectors, which anticommute into the identity; the flow operator built from them has a two-point spectrum, zero and minus the sum of the fractions.

**T.HD.12.2** $\hat{U}_{\mathrm{pair}},\mathcal{W}_{\mathrm{ch}},\mathcal{W}_{\mathrm{ann}}$ — **Return Amplitude** · Phys.

Only even numbers of steps return the vacuum to itself, and each pair of steps contributes the product of the two fractions, so the amplitude is bounded by a quarter to the number of pairs and the geometric series has radius at least two. The ratio of annihilation weight to channel weight is a fixed function of the read-off.

**T.HD.12.3** $\Theta,\Delta(m),m_{\mathrm{pole}}^2$ — **Spin Towers** · Math.

The winding is twice the level and four times the spin, so the multiplet holds an odd number of levels. The squared mass gap at each level is a Chebyshev expression of the rotation angle, lying in the closed range from nothing to twice the coupling scale, and it vanishes at the middle level exactly when the winding is even — which is also when the chain carries positive intrinsic parity.

**D.HD.13.1** $\mathcal{H}_n,\hat{P}_\sigma,\Pi_k$ — **Permutation Carrier** · Math.

The $n$-fold carrier tensors the external doublet with the winding multiplet at each site, the permutation operator reorders the factors, and the symmetriser averages over the whole symmetric group.

**T.HD.13.1** $\mathcal{H}_n,\hat{P}_\sigma,\varepsilon$ — **Symmetriser Traces** · Math.

The carrier's dimension is the product of the multiplet lengths times two per site. The permutations compose as they should, and a permutation's trace on the $n$-fold power is the dimension to the power of its cycle number, so the traces see only the cycle type. The antisymmetric cube vanishes on two dimensions and is one-dimensional on three, while the fourth tensor power of three dimensions carries no invariant at all.

**T.HD.13.2** $\varepsilon_M,\varepsilon_B,\Pi_k$ — **Parity Composition** · Phys.

A meson's level is twice its winding plus the pair offset, so its intrinsic parity is the sign of that offset — positive when the offset vanishes, where the spin equals the winding. A baryon's parity is negative exactly when an odd number of its three windings are odd, so the triple of unit windings is odd overall.

**D.HD.14.1** $\mathrm{tw},\mathcal{N}_{k,E},R_{\mathrm{mom}},\Phi_2,\widehat{\mathcal{V}}_{\mathrm{sup}},\mathcal{M}_{\mathrm{pair}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}$ — **Phase Space** · Phys.

The twirl averages a state over the rotation group. The normalisation factor is the square root of one minus the gravitational parameter over four pi times the level, the momentum resolvent inverts the mass-shell operator, and the two-body phase space is the relativistic volume element against the cubed normalisation; two form factors complete the set.

**T.HD.14.1** $\mathrm{tw},\delta K,\mathcal{N}_{k,E}$ — **Twirl** · Phys.

The logarithmic step is the difference between the thermal map and the identity — the linear term plus the normalisation — and it vanishes only at the maximally mixed state. The twirl of any state is the mixture of the two sector projections weighted by their occupations, which takes the maximally mixed form exactly when those weights agree.

**T.HD.14.2** $F_{(\mathrm{iii})},\mathsf{g}$ — **Attractor** · Phys.

The fixed-point map is a decreasing rational function, and its positive fixed point lies strictly below the uncorrected value. The derivative's magnitude there is a number in the open unit interval, so the fixed point is attracting and the iteration converges to it.

**T.HD.14.3** $R_{\mathrm{mom}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}$ — **Resolvent Pole** · Phys.

The momentum resolvent's pole is exactly the mass-shell condition, and any linear combination vanishing identically on shell is the mass-shell operator up to scale — at unit lapse and zero shift the coefficients normalise to one, minus one and zero. The cross-section follows from the squared coupling, and the supremum vertex is nilpotent.

**T.HD.14.4** $\mathcal{N}_{k,E},\varpi_A,\varepsilon_q,r_s$ — **The Lapse Is the Phase** · Math.

The lapse squared is one minus the compactness, and the sector phase is one minus four times the phase charge; the two coincide exactly when the compactness is four times the phase charge. The horizon condition and the phase bound are one statement: the lapse is real, the phase charge is at most a quarter, the radius is outside the Schwarzschild radius. And the geometric reading: the rank-one sectors are the ones inside their horizon — their lapse squared is negative — which is why they are virtual.

**T.HD.14.5** $m_{|\mathbb{C}|},\Omega,\mathfrak{h},E_{\mathcal{R}}$ — **The Mass Sums Squared Ticks** · Math.

The mass is the logarithm of two over the fundamental length times the sum of the squared tick factors over the registered edges — the sum of the squared local ticks is the only object with the mass's dimension built from the field. Its complement is the phase charge and the compactness. And the exponent is forced: if every tick squares to the sector phase, then the $p$-th power average equals the phase only at $p=2$ — the feature that joins the field to the mass.

**T.HD.14.6** $E_{\mathrm{int}},E_{\mathrm{int}}^{\mathrm{cryst}},C_{\mathfrak{q}},\varrho_{J^\pm},V(K_4)$ — **The Two Constants Are Over-Determined** · Math.

The interior energy six is the sum of the two transition ranks, and the crystal interior energy is fixed by the one-over-a-hundred-and-forty-four equalities. The qubit count sixteen is the two to the four vertices of the box, the square of four, the real dimension of the Hermitian pair algebra, the eight epsilon counting and the dimension of the first rung — and two to the power $n$ equals $n$ squared at $n=4$ uniquely for $n\ge3$.

**T.HD.14.7** $\varTheta_\star,\Omega,\varepsilon_q,\varTheta_\star^{(0)}$ — **The Ambient Read Is the Lapse Squared** · Math.

The ambient field of the locked pole reads the lapse squared: the ambient value is the vacuum value times one minus four times the ambient coupling. Where the ambient coupling vanishes the lapse is one and the read is exactly the vacuum value; where energy is present the coupling is positive and the read drops, bounded below by zero and above by the vacuum value. The field law's conformal factor is the lapse of the phase identity — one object, one read. The vacuum is the $\mathrm{J}^+$ prestate read at the quarter-turn pair, before the metric; $\mathrm{D}^+$ lives on the metric itself, so its reads begin at the electron strip and run inward — never at the prestate.

**T.HD.14.8** $G_N,\Omega,\mathfrak{h}$ — **The Local Coupling Is the Tick Squared** · Phys.

The gravitational coupling is constant at the vacuum locus and is read at a point as the local tick squared over four log two: the read is the constant times the lapse squared. The same field law governs the ambient curvature field and the gravitational coupling — one factor, two couplings — so the ratio of the local read to the vacuum value is the same dimensionless number for both. The constant itself never varies; the ambient carries the modulation through the tick field.

**T.HD.14.9** $\mathfrak{h},\Omega,\varepsilon_q$ — **The Running Tick** · Phys.

The tick is one field with five named reads, each at its own slider. The vacuum read $\mathfrak{h}_0$ sits at the $\mathrm{J}^+$ prestate — the sector column before the metric — at the quarter-turn pair of the sector coupling. The electron read $\mathfrak{h}_{\delta_e}$ sits at the critical strip carried by the nucleon window, the outermost interior read; the muon and tauon reads $\mathfrak{h}_{\delta_\mu}, \mathfrak{h}_{\delta_\tau}$ sit on their own sliders past the horizon, where the read is virtual; the pole read $\mathfrak{h}_{\mathrm{D}^-}$ fixes the unit through the pole mass. $\mathrm{D}^+$ lives on the metric, so its reads begin at the electron strip and run inward, inside the universe. A read at a point is the base read times the square root of one minus four times its ambient coupling: as the coupling approaches one quarter the read vanishes at the horizon. One field, one mechanism — different loci, different reads.

**D.HD.15.1** $D_n,w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},J_3,J_2$ — **Fluctuation Ratios** · Phys.

The geometric sum over $n$ terms normalises the $n$-level matter weight, and the ensemble binding is twice the level count times the difference between that weight and one. The two fluctuation ratios measure how far the mean energy times the mean inverse energy exceeds one.

**T.HD.15.1** $w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},m_2^2,J_3,J_2$ — **Level Mean** · Phys.

The mean energy runs from just above two up to twice the level count, and the variance is a closed rational expression in the read-off. The ensemble binding is negative throughout, with the two-level case simplifying to a single ratio.

**T.HD.15.2** $\delta_v^{\mathrm{dod}},E_{\mathrm{crit}},\rho_{D^-}$ — **Dodecahedral Defect** · Phys.

Exactly five pairs of integers at least three satisfy the Platonic inequality, and among them the minimum of two minus the product over the first is one fifth, uniquely at the pair five and three — the dodecahedron. The dodecahedral angle's scaled reciprocal satisfies a quartic whose square root stays below seven, at a radius of one tick the critical energy is two, and the lock-ledger sums over the five solids are read off from the overflow.

**T.HD.15.3** $\Sigma_L,r_a$ — **Cycle Floor Bounds** · Phys.

A cycle floor carries one unit of interior energy per edge. A deviation from the maximally mixed state expands over the fifteen frame directions with its spectrum confined to the quarter-width interval, and every two-site expectation of a state stays within the unit bound.


---


**D.HD.16.1** $\mathfrak{A}_B,\mathfrak{A}_\ell,\mathrm{Form},\mu,\mathcal{L}_{\mathrm{mix}}$ — **Two Alphabets** · Phys.

The two currencies of the corpus: four baryon-side symbols — the interior energy, the baryon density, the winding defect, the transport coefficient — and five lepton-side ones — the read-off, the pair of fractions, the channel weight, the lepton phase and its channel line. The reduced mass is their harmonic mean, and three loci carry both at once.

**T.HD.16.1** $\mathfrak{A}_B,\mathfrak{A}_\ell,\mathrm{Form},\mu$ — **No Common Currency** · Phys.

The two alphabets are disjoint and so are the expressions either one can form, which is why the reduced mass belongs to neither: it is additive in the inverse masses, so it needs two sources of mass and cannot be built from one. Every sealed hadron's mass is written in the baryon alphabet alone, so no composite of the hadronic seals is an atom — an atom is the first instrument that carries both currencies, and that is where the next stratum begins.

---

**T.HD.16.2** $\Sigma_L,\mathcal{E}_\varepsilon,\mathcal{E}_\delta,q_{\mathrm{EM}},\mathcal{K}_\Sigma$ — **The Polygon Floor** · Phys.

At the second rung there is no colour, so there is no colour seal, so no topological solid is available and the sealed object is a closed cycle — a polygon. Solids are three, the tetrahedron, the cube and the octahedron; polygons are as many as the integers, the digon at two sitting at the floor and the family running without end. That is why the lepton has no local seal, and no global one either. The charge is a difference of the two endpoint signs, so it takes three values however long the polygon is — a telescoping sum erases the number of edges — and the mask a colourless region is read on is at most ten-dimensional however long it is. So neither map can be injective: infinitely many polygons share one charge and one mask, and nothing tells them apart.

---

**T.HD.16.3** $m_A,m_W,m_Z,\mathcal{K}^{(\mathrm{EM})},\mathbf{F}_{\mathrm{full}}$ — **Two Long-Range Carriers** · Phys.

The second rung carries the curvature and the photon, and nothing else that reaches: the vector bosons are massive, the colour octet is not yet present, and the locked sector only appears from the fourth rung. The photon line is one-dimensional, and the projector keeps it whole or drops it whole, so every photon propagation is exactly one qubit long. With three charge values carried on one dimension there is no label a mass could be read from — which is the same fact the Weinberg rotation states algebraically when it leaves the photon exactly massless.

---

**T.HD.16.4** $m_{\mathrm{hid}},m_{\mathrm{rest}}^{\mathrm{ref}},\Delta x_{\mathrm{B}},k_{\mathrm{crit}},\Sigma_{\mathrm{cl}},z_i^{(\mathrm{ch})},r_s$ — **Two Currencies** · Phys.

The interior energy is the total, not the mass. The region is placed at one Born width of its possibility and the metric curvature read off there, which returns the critical level count exactly; the rest mass then adds the entropy of its charge sector and the electromagnetic term. So the rest mass is not proportional to the interior energy: the same total gives a different rest mass in each charge sector, the neutral-to-unit gap being the logarithm of four thirds. And the length of the polygon sets the total energy and the Born width, not the mass spectrum — the spectrum is the three roots of one cubic, so the family index is three however long the polygon is.

---

**T.HD.16.5** $z_i^{(\mathrm{ch})},r_i,Q_r,m_j^{(\nu)},m_i^{(\ell)}$ — **The Koide Ratio** · Phys.

Koide's two thirds is not an extra assumption here. The three channel weights are the squares of three radii spaced by a third of a turn, so their sum is six and the sum of their square roots is three; the ratio of the two comes out two thirds with nothing added. Because that ratio carries no scale — a mass rescaling cancels between the two sums — the same two thirds holds in all three channels even though their three steps differ by the integers sixteen, nine and twenty-seven. So the charged leptons, the quarks and the neutrinos share one shape and differ only in scale.

---

**T.HD.16.6** $r_i,z_i^{(\mathrm{ch})},\delta_{\mathrm{ch}},m_i^{(\mathrm{ch})}$ — **One Shape Per Channel** · Phys.

Each channel's three masses are one scale times the squares of the three radii at that channel's step, so the intra-channel ratios see the step alone and the scale cancels out of them. That is what the absence of a Yukawa coupling amounts to here: nothing per particle is free, and a channel is specified by two numbers, its scale and its step. Two channels with the same step would have the same shape, so the only thing that distinguishes the leptonic, quark and neutrino spectra is the step — and the Koide ratio is the same two thirds for all of them because it carries no scale at all.

**D.HD.16.2** $\mathfrak{w}_{\mathrm{dec}},\Delta n_{\mathrm{dec}},n_{\mathrm{dec}}$ — **The Decay Weight** · Phys.

An exclusive-channel decay is suppressed by the exponential of the crossing number per pair, weighted by one third of the neutrino step squared, and the weight lies in the open unit interval. The single register-native step across the hadronic and the leptonic locus is the qubit root times the interior action, sixteen times six, i.e. ninety-six; the geometry that counts the integer crossings themselves is not carried by this row.


**T.HD.16.7** $\mathfrak{w}_{\mathrm{dec}},\Delta n_{\mathrm{dec}},\delta_\nu$ — **The Half-One Weight** · Phys.

At the neutrino step one eighth, one nominal crossing weighs the pair, giving exactly one half in the exponent, so the decay weight is the inverse square root of Euler's number, about six tenths — a number the corpus derives with no free parameter, though the scale and the absolute rates that set its unit are deliberately left to measurement.

---




**T.IT.6.3** $M_{\mathrm{nuc}},\varphi_{\mathrm{g}}$ — **Nucleon Discriminant** · Phys.

The neutron and the proton differ by discriminant, not by size. At one neutron and no charge the mass matrix is the identity: discriminant zero, one repeated eigenvalue, nothing traceless. At one proton's charge it is the half-sum of the identity and two Pauli terms: discriminant five, two distinct irrational eigenvalues, and they are the golden pair — the larger root is the golden ratio and the smaller its negative reciprocal. The general row is a quadratic in the neutron count whose discriminant is the square-plus-four ladder, five, four, five, eight, thirteen. And the square root of five is the proton's own discriminant, which is why the pentagon's cosine and the nucleon's eigenvalue normalisation are the same number.

**T.IT.6.4** $\Delta M_\beta,M_{\mathrm{nuc}},U_\beta,\varphi_{\mathrm{g}}$ — **Isospectral** · Phys.

The beta-decay mass split has the same characteristic polynomial as the proton's mass matrix, and the reason is exact: the matrix that carries one to the other is a symmetric involution with unit square, determinant minus one and zero trace — a reflection, not a rotation. It is normalised by the inverse square root of five, which is unavoidable between two isospectral Hermitian matrices with that discriminant. So the golden pair is not the proton's private spectrum; the decay split carries the same one.

**D.IT.7.1** $a_v,a_a,a_c,a_s,\varrho_{\mathrm{nuc}}$ — **Chain Coefficients** · Phys.

The four coefficients of the binding chain are one bit, one nat, one boundary pair and one surface share, none of them fitted. The volume coefficient is a sixth of a bit per nucleon — the vacuum negentropy converted at one electron-mass unit — and the asymmetry coefficient is the same sixth as a nat, so their ratio is bits over nats. The boundary coefficient is three fifths of the electromagnetic coupling over the nucleon radius, and the surface coefficient is the volume one in twenty-six parts larger, one channel of the twenty-six. The radius itself is no longer measured: it is twenty-six forty-fifths of the fundamental length over the natural logarithm of two, a derived quantity.

**D.IT.7.2** $\mathcal{E}_{\mathrm{nuc}},\mathcal{E}_0,\varphi_{\mathrm{nuc}},b_0,b_N,b_Z,b_p,d_N,d_Z,p_{\mathrm{EM}},m_{\mathrm{pole}}$ — **Binding Chain** · Phys.

The nuclear binding is the volume, asymmetry, boundary and surface skeleton weighted by one overall scale, then corrected by the dilution of the neutron and proton columns and the proton electromagnetic column. The skeleton is written in counts: mass number is the sum of the two counts, the asymmetry is the squared difference over the sum, and the boundary pairs sit over the cube root of the sum. The binding phase is the chain over the pole mass, and the pole mass is the only place a length enters the mass — the natural logarithm of the maximal strand count over the fundamental length.

**D.IT.7.3** $W_{3m},\Delta S_{\mathrm{mix}}$ — **Composite Multiplicity** · Math.

The composite nucleus splits into the binomially weighted free multiplicities, and the entropy of mixing is the logarithm of that weight over the separated free multiplicities — the binomially selected log-multiplicity, exactly the logarithm of the binomial.

**T.IT.7.1** $a_v,a_a,a_c,a_s,\varrho_{\mathrm{nuc}}$ — **Three Ratios** · Math.

The asymmetry coefficient over the volume coefficient is one over the natural logarithm of two — bits to nats — and the surface coefficient over the volume one is twenty-seven twenty-sixths, the dimension of the sector frame plus the photon line over the frame itself, $(\dim_{\mathbb{R}}\mathcal{K}_A+\dim_{\mathbb{R}}\mathcal{K}^{(\mathrm{EM})})/\dim_{\mathbb{R}}\mathcal{K}_A = (26+1)/26$. The boundary coefficient over the surface one is six electromagnetic couplings, which is the interior energy times the coupling. And the two instruments agree on one price: six times the volume coefficient over the logarithm of two is six times the asymmetry coefficient, the reciprocal of the fundamental length.

**T.IT.7.2** $a_v,a_a,a_c,a_s,\mathcal{E}_0,\varrho_{\mathrm{nuc}}$ — **Information Units** · Phys.

Six fundamental lengths make one bit and one nat: six times the length times the volume coefficient is the logarithm of two, and six times it times the asymmetry coefficient is one. The skeleton read in information units is the volume in bits, the asymmetry in nats, and the boundary pairs and the surface layer each carrying their coupling- and share-weighted units. The Newtonian potential of the nucleus is the surface share raised to two thirds of the mass number, up to the derived radius.

**T.IT.7.3** $m_{\mathrm{pole}},\varphi_{\mathrm{nuc}},\mathcal{E}_{\mathrm{nuc}}$ — **Pole Mass and Drip-Line Phase** · Phys.

The pole mass times the fundamental length is the logarithm of the maximal strand count, six bits and the neutral multiplicity, and at the interior energy six it is the reference rest mass. The binding phase is dimensionless, and its maximum across the chart sits below two pi thirds — which is four pi over the interior energy — by five point four four parts in ten thousand: the drip line is a phase bound.

**D.IT.7.4** $\varrho_{(A,Z)}$ — **The Composite Rank** · Phys.

The composite rank is declared as the rank of the flat-metric sector, the G-rank times the interior energy, plus the one-over-cube-root of the mass number — the surface-to-volume column as the shear departure from the flat-metric rank. The band stability over the six mass-number bands is the empirical context held by the checker, together with the rejected per-nucleus inversion, which is ill-posed.

**T.IT.7.4** $W_{3m},\Delta S_{\mathrm{mix}}$ — **Entropy of Mixing** · Math.

The entropy of mixing is exactly the logarithm of the binomial coefficient of the mass number over the proton count: the composite's free multiplicities and the separated ones cancel to the selection alone. And the weight of the three-strand floor at zero and one charge is the six-pick-three and six-pick-four binomial — twenty and fifteen.

**T.IT.7.5** $a_c,a_s,\varepsilon_{\mathrm{EM}}$ — **Six Incoherent Bounces** · Math.

The boundary coefficient over the surface one is six electromagnetic couplings, the sum over six single-photon bounces; the bounces are distinguishable in the ledger and add as probabilities, and the coherent alternatives are dead by a large factor, the suppressed alternative and the ledger distinctness being the context the checker holds.

**T.IT.7.6** $\varrho_{(A,Z)},\varrho_G,E_{\mathrm{int}}$ — **The Other Direction** · Math.

The composite rank minus thirty is the one-over-cube-root of the mass number, and thirty is the G-rank times the interior energy: the surface-to-volume column is the shear departure of the composite read from the flat-metric rank.

---

## AT — Atomic Strata: Strata 5 at Era 2

**D.AT.0.1** $G_\varepsilon,M,m_\ell,m_r,m_r^{(A,Z)}$ — **Atom Floor** · Phys.

An atom is fixed by the capacity of its strongest shell, the electromagnetic mass the extra proton of a neutron costs, the bare nuclear mass of an integer charge number, and the electron, reduced and per-ion masses built from the floor scales. The electron mass is the two-colour oscillator's share of the floor mass, and each reduced mass is the harmonic mean of that electron mass with the mass it is bound to.

**T.AT.0.1** $G_\varepsilon,M,m_r$ — **Shell Sequence** · Phys.

The capacities of the first four shells are the sequence one, ten, two hundred eighty and fifteen thousand four hundred, and every shell's parity alternates with its charge number while its interior weight stays a multiple of four. Increasing the charge number by one raises the mass by the same defect throughout, the shell radius is three charges each of the floor length, and the reduced and per-ion masses fall as fixed ratios of the proton and electron masses — the reduced mass never exceeding a quarter of the proton.

**D.AT.1.1** $E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}$ — **Atom Tower** · Phys.

A level's energy is the binding of one charge number at that level, carried by the reduced mass of the atom it belongs to, and the gap between two levels is their energy difference. The Bohr radius is the reciprocal of the coupling times that reduced mass, while the capacity and its cumulant count the two states an isotropic-oscillator level can hold, the cumulant ranging over all levels below it. The oscillator cumulant closes at $2$ and $28$ of the seven observed shell closures, so the closure positions $(2,8,20,28,50,82,126)$ are declared here as input: $\mathrm{cap}(n)=2n^2$ carries no spin-orbit splitting, and no closure claim is attached to the cumulant.

**T.AT.1.1** $E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}$ — **Atom Spectrum** · Phys.

The hydrogen-like tower has the ground energy fixed by the reduced mass of the hydrogen atom, each higher level falling as the inverse square of its number, the spacings equal to that same inverse-square difference and the first three of them in the ratio five to twenty-seven. The Bohr radius is the reciprocal of the coupling times that reduced mass, its ratio to the floor extent fixed by the defect and its mass dimension minus one half, while the cumulant of the capacity is the sum of the squares up to that level with the observed closures met only at $2$ and $28$, and the atom itself is neutral with parity the product of its shell's and its level's. The closure gaps are the spin-orbit capacities, not a new input: the seven gaps $2, 6, 12, 8, 22, 32, 44$ cumulate exactly to the seven closures, the intruder ones are $m^2+m+2$ at $m = 4, 5, 6$ with $2$ and $8$ at $m = 0, 2$, and $6$, $12$ are the two-seeded and three-seeded products — each orbital's capacity is $2j+1$ for $j = l\pm\tfrac12$, splitting the shell in the ratio $(l+1):l$. The limitation is the ordering, which partner closes when; the capacities themselves are derived.

**D.AT.2.1** $\kappa_{\mathrm{B}},\mathfrak{M}_n,\Delta_n$ — **Atom Coupling** · Phys.

The binding coupling is the fine-structure constant squared times the reduced mass, so every shell and ion inherits that one number. The total mass at a level is the bare nuclear mass plus two electron masses plus the level's energy at the per-ion reduced mass, and its spacing is the difference of successive levels.

**T.AT.2.1** $E_1,\Delta x_{n\ell},\Delta p_n,\Delta_n$ — **Atom Bounds** · Phys.

The ground level's share of the total mass is at most three thirty-seconds of the fine-structure constant squared, and for an ion of charge number the same share is fixed by the charge number alone, falling off as its reciprocal once the charge number is large. The uncertainty product of the shell's extent and its momentum spread is trapped between the level's own floor and a ceiling growing with the square of the level, so no orbital sits below that floor, while the level's binding and the spacing between neighbouring levels each reach a sixth exactly at a coupling threshold the block fixes.

**D.AT.3.1** $\mathfrak{m}_{[2]},\mathcal{E}_A,\mathcal{F}_A,\eta_A,G_A,b_A,\xi$ — **Shell Binding** · Phys.

The shell capacity of a charge number is the capacity count per pair of particles, its bond count is that count per triple, and their combination and bond-weighted sum are the tier's occupancy numbers. The binding budget adds a collective component — the ensemble binding of the extended chain minus that of the base chain — to a colour component proportional to the bond sum, and the hidden-electron parameter is the ratio of the pole to the floor electron mass.

**T.AT.3.1** $\mathfrak{m}_{[2]},G_A,b_A,\xi$ — **Shell Budget** · Phys.

The bare mass of a charge number is three floor lengths each, and the shell's bond count relative to its capacity count is one less than the charge number, so the collective and colour bindings sit in fixed ratios across charge numbers two to four. Each of them vanishes exactly on the uniform chain and rises with the non-uniformity, the colour part scaling with the charge number, while the hidden-parameter reduced mass grows with that parameter and agrees with the floor value at one.

**D.AT.4.1** $\mathfrak{d}_n,\eta$ — **Atom Names** · Phys.

The deformation of a level is what the floor threshold exceeds its own capacity, and the electromagnetic defect is the coupling scaled by the fine-structure constant. Two shell parameters, one for the level and one for the defect, name the content of every atomic identity below.

**T.AT.4.1** $\mathfrak{d}_n,\kappa_{\mathrm{B}},m_\ell$ — **Atom Colouring** · Phys.

The capacity is one of sixteen, and the deformation is non-negative from a floor of three onwards, falling as the shell narrows from one level to the next. The ratio of the ground energy to the electron mass and the ratio of the electron mass to the reduced mass are both fixed by the electromagnetic defect, and the binding coupling equals the defect squared times the reduced mass exactly on the shell of the electron mass squared.

**T.AT.4.2** $\eta,M,m_r^{(A,Z)}$ — **Atom Arithmetic** · Phys.

For matter made of protons and neutrons, the ionic mass is the charge number plus the neutron count each carrying the defect, and adding one electron per charge raises it further by a third of a charge number. Dividing through by the neutron mass expresses the reduced mass of an ion and the total mass at a level as ratios of the same defect; for a bound nucleus, the measured gap between the binding energy and the ideal packing line equals the excess of the measured defect over the model's, less the binding itself — zero when they agree.

**D.AT.5.1** $\rho_{\mathcal{V}},\rho_{\mathcal{R}},E_\mu,B^\mu,u^\mu(s),M_{ij},\psi$ — **Atom Fields** · Phys.

An atom's visible and hidden registers carry the states the parity complex distinguishes, and the electromagnetic field is split along the worldline into what the frame's acceleration measures and what its rotation does, with the two invariants completing the split. The mass matrix is the identity plus a small symmetric perturbation, and the deformation field is the same boost rescaled by the mass matrix and by the total coupling.

**T.AT.5.1** $\rho_{\mathcal{V}},\rho_{\mathcal{R}},\mathcal{E}_{++},\mathcal{E}_{+-},\upsilon$ — **Atom Registers** · Phys.

The visible register is sharp and the hidden one carries a third of the weight, so the two deviate from the maximally mixed state by three quarters and a twelfth of its radius, with relative entropies of twice the natural logarithm of two and the logarithm of four thirds. The parity complex splits the frame's directions into seven even-even, three even-odd and three odd-odd, with the metric components falling into the two positive classes, and the pentahedral angle's excess over one is what makes the first rigidity ratio negative while the closed-shell ratio is the plain value of $\frac{100}{2-\upsilon}$.

**T.AT.5.2** $E_\mu,B^\mu,u^\mu(s),w$ — **Atom Flow** · Phys.

The frame's acceleration and rotation are orthogonal to the worldline it flows along, and the two field invariants reduce to the squared accelerations. The quantized step is taken in units of the proper quantum — $\widehat{ds}^{\,2} = \kappa_e$ means the proper interval $ds^2 = \kappa_e \mathfrak{h}^2$ — which is a local reparameterization of the coordinate mesh to cells of $\mathfrak{h}/\Omega$ at fixed proper cell $\mathfrak{h}$. Under a boost the acceleration's sign flips with the shift, and the displacement's norm is bounded below by the square of the timelike step wherever the shift and the mass matrix vanish; the shift itself is read off from the step and the mass matrix.

**T.AT.5.3** $\psi,E_i^{\mathrm{mix}}$ — **Atom Mixing** · Phys.

The frame's rotation is aligned with the flow of the total coupling, which turns the boost vector into the mass-matrix contraction with the rotation axis and the deformation field into the product of the two invariants. The flow then adds a linear response of the frame whose expectation is bounded strictly by the rotation's magnitude over the mass-weighted frequency — a bound never attained at any finite total coupling.

**D.AT.6.1** $2T,\mathcal{W},b,\Sigma$ — **Binary Atom** · Phys.

The binary tetrahedral frame is generated by the quaternion units and the three Pauli matrices, and the atom's four-dimensional Born matrix is the direct sum of the maximally mixed state with a trace-one matrix of the same shape. The frame acts on trace-one matrices by twirling over the twenty-four elements, and the pairing component is the squared sum of the quaternion units with itself.

**T.AT.6.1** $2T,\mathcal{W},b$ — **Atom Twirl** · Math.

The twirl over the binary tetrahedral frame is an orthogonal projection onto the commutant of the spin algebra, which is exactly the span of the two frame projectors, and the complement of the pairing component is one minus that component. The frame's magnitude is one of twenty-four, and it is zero or full exactly when the complement is full or zero, at the same resolution.

**T.AT.6.2** $F,\Sigma,b$ — **Atom Components** · Phys.

The pairing component and its complement decompose into the identity and the sigma-tensor sum, so the Born matrix is a fixed affine function of that sum, and the pairing component of a trace-one matrix is the trace of the sigma-tensor sum with a fixed offset. That sum is the identity in the even-even class and the sigma-tensor sum in the odd-odd, and the last term's coefficient vanishes at the identity.

**D.AT.7.1** $\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}$ — **Atom Capacity** · Phys.

The capacity of an atom is the tensor square of its single-bit register, and the admissible fraction is the binomial sum over the first four occupation levels. The capacity is graded by the number of levels below it, so the floor of the graded ladder is the cap itself, and the admissible fraction never exceeds one.

**T.AT.7.1** $C_{\mathfrak q},N_{\mathrm{col}},\Pi_k$ — **Atom Cutoff** · Phys.

The capacity constraint cuts the shell number at the third level, at which the deficit still covers the level's dimension, while the colour count is one less than the capacity's binary logarithm. No level of three or more can appear in the colour channel, so the floor's Gram matrix is trace-free inside the cap, while the metric is the flat one plus a multiple of the identity, so a positive lapse forces the frame's shift to vanish.

**T.AT.7.2** $\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}$ — **Atom Interior** · Phys.

The tensor product of the two chiralities has a two-dimensional kernel and its dimension grows quadratically with the length of the chain, so the interior of an atom is a square of a growing count. The admissible fraction is the binomial tail from four upwards; for chains of four or more the interior never closes and grows monotonically with the occupation probability, and at the eight-fold rung it holds more than a third of the weight, at the scale the eight-colour rung fixes.

**D.AT.8.1** $\sigma_{\mathrm{shell}},S_{\mathrm{hor}},C_n,\mathfrak{Q}_B$ — **Atom Horizon** · Phys.

The shell's net charge is the lag of the exterior potential, and the horizon area is fixed by the shell's radius and the floor step. The Catalan number counts the ways a chain of a given length can close, and the capacity of the bound is the set of chains of all lengths up to that bound modulo the boundary.

**T.AT.8.1** $f_{v_i},\mathfrak{Q}_B,\sigma_{\mathrm{shell}},S_{\mathrm{hor}}$ — **Atom Discharge** · Phys.

A chain's total edge flux is half of its end-to-end difference and so is the negative of its charge: exactly half of the chains of a given length are neutral, and of those all but the two uniform ones do carry flux. The set of chains of length up to a bound has an exponential count of its own and a linear count once boundary identification is imposed, while the shell's exterior potential and horizon area follow from the critical radius and the floor step, the radius always exceeding the step.

**T.AT.8.2** $\varTheta_c,\mathrm{Rot},\mathrm{Aut}$ — **Atom Symmetry** · Phys.

The Cauchy-Schwarz bound on the step lengths holds with equality exactly when all steps are equal, and a uniform shell fixes the displacement through the mass matrix. Every sphere's rotation group has order twice its edge count and its automorphism group twice that again, with the edge's rotation stabiliser trivial and its automorphism stabiliser two — the nontrivial automorphism reversing orientation and fixing a plane.

**T.AT.8.3** $Q_J,\delta K,C_n$ — **Atom Reconstruction** · Phys.

The quantum Fisher information of a binary channel is greatest exactly halfway, which is where the shell's three-slot weights are equal and the matrix is symmetric, with the antisymmetric component's spectrum pinned to two values. Both cells of the critical-energy split are inhabited — above the critical energy the bound admits up to three vacancies, below it at least four — so no linear reconstruction of the vacuum energy from the boundary term exists, and the trace of the Gram matrix's square is the Catalan number of the shell, its first eight values fixed.

**D.AT.9.1** $N_k,R_k,W_d,w_c$ — **Atom Rigidity** · Phys.

The averaged powers of the signed strand distances generate a resolvent in the squared width, and the rigidity kernel is the reciprocal of the squared depth times the shell widths. The critical width is the reciprocal of the square root of those widths, so the floor's rigidity equals the width scale at the cap.

**T.AT.9.1** $W_k,\mathcal{B}_{\mathrm{ens}}^{(n)},\mathsf{g}$ — **Atom Kernel** · Phys.

The rigidity kernel of a two-strand shell is four and of a three-strand shell fifteen at unit depth or twenty at vanishing depth, and the shell's gravitational energy falls as the inverse square of its radius while its extent shrinks the same way. The ensemble binding grows in magnitude with the number of levels, and the detachment ratio of a scaled coupling exceeds the inverse square of the level count.

**T.AT.9.2** $N_k,R_k,W_d,w_c$ — **Atom Resolvent** · Math.

The averaged signed powers are integers, the one-strand kernel constant and the two-strand kernel doubling in steps of two from the first power upwards, while the resolvent is a rational combination over the strand distances and its radius of convergence is at least twice the reciprocal of the strand count. The critical width is at least two and equals two exactly when the shell's imbalance is one eighth; the rigidity of a depth scales as its inverse square, matching the inverse-square shrinkage of the floor extent, and at that one-eighth imbalance the width itself is twice the reciprocal of the depth.

**D.AT.10.1** $\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}},W_i^{\mathrm{ext}},\mathcal{F}_0,\widehat{M}$ — **Atom Clock** · Phys.

The holonomy of a closed path is the sum of the shift contracted with each step, and the drag phase is that sum weighted by the timelike steps, so both are additive over a chain — the drag phase normalizes by the proper quantum $\mathfrak{h}^2$, the quantization $ds^2 = \kappa_e \mathfrak{h}^2$ holding in the drag frame as in every frame. The drag operator is the diagonal phase the drag angle rotates, the external frame sits on the second factor alone, and the mass operator of a path is the sum of its interior weights times the product of the four gamma factors.

**T.AT.10.1** $\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}}$ — **Atom Holonomy** · Phys.

The shift holonomy vanishes on any path whose steps sum to zero with a constant shift, and for a single edge family it is the shift contracted with the step summed over the path's length — reversing the path negates it. The drag phase splits the two chiralities' phases, whose difference fixes the winding, and the drag operator is the same phase raised to the chirality, exchanged with the other two frame directions by conjugation and its own inverse — while the minimum winding is odd exactly when the length is not a multiple of four.

**T.AT.10.2** $\mathcal{F}_0,\gamma_{\mathcal{F}_0},\widehat{M}$ — **Atom Closure** · Phys.

Any matrix commuting with the three frame generators lies in the second factor, and no matrix anticommutes with all three — while the product of the four gamma factors is the chirality and anticommutes with each of them. The lifted frame preserves the same property, the rotation by the winding reduces to its plane form, and every finite graph's interior weight sum vanishes; on an open path the mass operator is the chirality scaled by the path's charge, and its spectrum is two pairs of opposite signs.

**D.AT.11.1** $a_{k,d},c_k,B_{\min},\langle\aleph\rangle^{(n)}$ — **Atom Coverage** · Phys.

The centred binomial coefficient of a level is the multiplicity of its central weight, and the closed level's coefficient counts the pairings that close it while the open level's constant vanishes. The minimum span of a chain of a given length is fixed by the alternation of its two vertex types, and the average coverage of a level is the weighted sum of the coverage numbers over the chain's thicknesses.

**T.AT.11.1** $\mathcal{K}_n,N_{\mathrm{EW}},M_{\mathrm{EW}}$ — **Atom Weak** · Phys.

The capacity of the three-level chain is one of twenty-five, and given that the dark sector is at most one-dimensional, every chain of four or more levels reaches twenty-six — the monopole being admitted exactly from the fourth level, which is where the level's dimension first exceeds the cap. The electromagnetic capacity with the three frame generators reproduces the dimension of the rank-two algebra, their squares summing to twice the pairing projector; the electroweak mass matrix is the Gram matrix of the connection, with two equal masses, one massless direction along the hypercharge axis and one heavy combination.

**T.AT.11.2** $R_k,B_{\min},R_\theta$ — **Atom Cover** · Phys.

The level resolvent is a constant plus a sum of simple poles at the odd or even depths, with the residues summing to one and the deepest residue halving with each level. A literal cover containing a directed cycle of even length needs a span growing linearly with the cycle's half-length, and at that minimum span an odd half-length forces a vertex of degree at least four; the minimum-span cover of the second length is the theta graph, every edge of which has coverage one, its sixty-four vertex colourings and its greatest degree three.

**T.AT.11.3** $\widehat{M},\aleph,\langle\aleph\rangle^{(n)}$ — **Atom Invariance** · Phys.

The mass operator's expectation over any sector equals its tree-level value, so the shell's mass defect vanishes at this order. Reversing the chain's orientations flips the charge's sign and multiplies the weight by the negative of the length's parity, so the tree-level amplitude vanishes at zero source; the trace of the orientation product is the product over odd-coverage edges, giving the charges of an open chain and positive unity on a closed one, with the mean winding growing linearly with the chain's length.

**D.AT.12.1** $\sigma^{\mu\nu},P_\pm,\mathsf{S}_i^\pm,\mathcal{D},\mathfrak{F}_{ab},\Sigma_{(ij)},\mathfrak{D}_{\mathrm{floor}},E_{vw}$ — **Atom Frame** · Phys.

The commutators of the gamma factors are the spin generators, the chiral projectors are the halves of the identity less or plus the chirality, and the translation generators are their combinations with the dual. The floor connection is a sum over the complete graph's edges of the step operator with the twist, and the pair correlations are the sums of the Pauli matrices on the two sites.

**T.AT.12.1** $\sigma^{\mu\nu},\mathsf{S}_i^\pm$ — **Atom Chirality** · Phys.

The spin generators' spatial blocks are the frame generators and their timelike blocks the chirality-weighted Pauli matrix, so the whole combination is the field strength contracted with the spin plus its dual. Multiplying by the chirality turns the generator into its dual, and the mass operator trades the field strength for its dual scaled by the charge; on the chiral subspaces the generators reduce to the Pauli matrix alone, each forming a representation of its own sign, and the two signs commute.

**T.AT.12.2** $\mathcal{D},\mathfrak{F}_{ab},U(\phi,\hat{n})$ — **Atom Square** · Phys.

The square of the connection splits into the sum of the factor matrices' squares plus the field strength contracted with the spin, which swaps only the spatial field strengths for their duals and so commutes with the chirality. The mass operator enters the fermionic form as the square of the twist matrix, and the two-level rotations compose by the cross product of their axes with no part along the axes themselves.

**T.AT.12.3** $\Sigma_{(ij)},\Pi_k,\mathfrak{D}_{\mathrm{floor}}$ — **Atom Spin** · Math.

The commutant of the spin algebra on the tensor power is spanned by the permutation operators, and the projections sit at the weight fixed by the level; the pair correlations commute with the total spin, each projecting onto a three-dimensional space of the same size. Their sum over all pairs is twice the total spin squared minus a term proportional to the number of sites, and the change of basis in the second factor carries the connection across without change; the floor connection is Hermitian and anticommutes with the lifted chirality.


---

## IT — Isotopic Strata: Strata 6 at Era 2

**D.IT.0.1** $S_{\mathrm{inv}},g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}},E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}}$ — **Isotope Floor** · Phys.

An isotope's floor is the entropy of the state interpolated between the maximally mixed register and the visible one, and the count of ways to write its stride as twos and threes, split into the ways built from closed triples alone and the disjoint remainder. The sharing defect is the ratio of that remainder to the whole, and the two interior energies at a step are the disjoint and tree-level values of the same stride.

**T.IT.0.1** $S_{\mathrm{inv}},N_4,N_2,\ln 1280$ — **Isotope Invariance** · Phys.

Every chain has exactly two interior-flat configurations, its critical coupling exceeds one, and the invariant entropy is bounded by twice the natural logarithm of two, attained only at three quarters of the interpolation. The four-strand moment is the two-strand moment times one more than a power of four, and it is not the square of the two-strand moment at the doubling; the ratio of the two outer logarithms is irrational at every rational offset.

**T.IT.0.2** $g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}}$ — **Isotope Count** · Phys.

The ten-way count of strides satisfies a recursion in the last element, begins with one and none at the first two strides, and its first eight values run one, one, three, ten, twenty-five, one hundred five, three hundred eighty-five and one thousand five hundred forty. The closed-triple count is positive exactly when the stride divides by three, so the disjoint part vanishes at the third stride and the sharing defect climbs from zero through three fifths and nine elevenths to three hundred eighty-seven over four hundred twenty-seven as the stride grows in threes.

**T.IT.0.3** $W_5,W_6,\mathcal{K}_\Sigma$ — **Isotope Weights** · Phys.

The central weights of the fifth and sixth strides are two hundred fifty-two and nine hundred twenty-four, each summing to four raised to the stride over all charges, and each stride's weight at a charge is a positive combination of three neighbouring weights of the stride below — so the weight grows monotonically with the stride. The frame of an isotope has dimension nine plus its electromagnetic and strong contributions, taking any of four values, and the sealed electromagnetic sector reaches eighteen at the fourth stride, which is where the tick ledger first exceeds the cap.

**D.IT.1.1** $W_9^{\mathrm{nuc}},\lambda_{\mathrm{K}},Q_\beta,E_\ell^{\max},\Delta M_{\mathrm{tree}}$ — **Isotope Nucleus** · Phys.

A nucleus is nine strands in three slots, weighted by the binomial over its charge, and the decay metric is the squared length of the displacement less all the pairings of its coordinates. The decay momentum is the mass deficit of the transition, the maximal lepton energy its two-body value, and the tree-level mass gap the difference of the two interior energies at the floor.

**T.IT.1.1** $W_9,W_9^{\mathrm{nuc}},W_{12},\lambda_{\mathrm{K}},Q_\beta$ — **Isotope Decay** · Phys.

The nine-strand weight at unit charge exceeds its neighbour and sums to four to the ninth over all charges, and the nucleus's own weight carries less than half of it at both. The sharing defect ratios rise through the stride range and the closed triple's share of the twelfth stride is forty over four hundred twenty-seven, while the decay momentum is negative for a tritium-like nucleus with any lepton mass — the gap between the two-body energy and the mass itself being negative, and the decay metric vanishing when the lepton mass is twice the nucleon mass.

**T.IT.1.2** $E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}},\Delta M_{\mathrm{tree}}$ — **Isotope Splitting** · Phys.

Two paired strands carry a charge that cancels against its reverse, so their product parity is positive whenever their separation vanishes. The tree-level interior energy exceeds the disjoint one by twice the step's excess, so the tree mass gap is positive from the first step onwards, while the two-level ensemble binding is negative and the fourth stride's clerk count is one of sixteen.

**D.IT.2.1** $T_3,E_{\mathrm{int}}^{\mathrm{glue}}$ — **Isotope Lattice** · Phys.

The triple weight is the number of ways three strand charges can sum to a value, so the lattice of charges only reaches as far as the three strands allow. The glue energy is the total of the two incoming interiors less the exchanged interior.

**T.IT.2.1** $g,T_3,E_{\mathrm{int}}^{\mathrm{glue}},Z^{\mathrm{amp}}$ — **Isotope Glue** · Phys.

The strides of four, five and six admit one, one and two decompositions into twos and threes, so the fourth and fifth strides have no closed-triple part while the sixth splits into fifteen disjoint and ten closed. The triple weight runs one, three, six, seven and back down, sums to twenty-seven over all charges, and the sixth stride's glue energy falls by two when the exchanged interior rises by the same amount — with the same glue energy regained when the exchange falls back.

**T.IT.2.2** $Q_{\mathrm{corr}},\Delta x_{\mathrm{B}},\varepsilon,\ln 1280$ — **Isotope Correction** · Phys.

The corrected decay momentum is negative, bounded below by the negated sum of the defect and the lepton masses, and vanishing never. The floor extent and the shell radius multiply to the squared floor step over twice the natural logarithm of two, the shell parity is positive exactly on the even charge numbers while the sixth stride's parity fails to divide by four, and the closed-triple count of the twelfth stride falls short of its disjoint count.

**T.IT.2.3** $q_{\mathrm{EM}},T_3,W_9,\Pi_v$ — **Interior Invisibility** · Phys.

A composite's read is its two end spins alone: the interior charges telescope into the end-register charge, so any two regroupings with the same total charge are read identically. The six triples at three attachments and the forty-three thousand seven hundred fifty-eight members of the nine-attachment charge-one sector each present one charge at the boundary; the sector's nucleonic share is under a half yet the read is single-valued, so a majority foreign interior is invisible at the read rather than anomalous, and the accessible triple depends only on the boundary census and the sector charge.

**D.IT.3.1** $M_H,v_\mu,C_{\mu\nu},M_\times,S_\times,T_\times,M_{\mathrm{ion}}$ — **Isotope Matrix** · Phys.

An isotope carries a two-by-two matrix mixing a light and a heavy state by an off-diagonal complex coupling of fixed magnitude and phase. From it are read four real coefficients by the trace against the Pauli basis, the second-order coefficients as their pairwise products, and the symmetric and antisymmetric parts of the tensor square; the ion matrix carries the loading of the shell on the diagonal.

**T.IT.3.1** $\nu_\Gamma,W_i^{\mathrm{ext}},M_H,C_{\mu\nu}$ — **Isotope Weight** · Phys.

Each chain's weight has unit modulus once the transported phase and the current are unit-modulus, so the total weight over all configurations is the size of the configuration space. The external frame generators commute with the left and right projectors on the second factor, and the Hermitian matrix's four real coefficients reconstruct it, with the determinant given by the trace and the modulus of the coupling.

**T.IT.3.2** $M_\times,S_\times,T_\times,F$ — **Isotope Pairing** · Phys.

The mixing matrix's diagonal entries share a mass dimension and its off-diagonal entries carry none, so the product of the diagonals dominates the product of the couplings, and the ratio of the two carries one dimension less. Swapping the couplings transposes the matrix and leaves the symmetric part of its square alone while negating the antisymmetric part, and only two of the spin generators are antisymmetric — while the conjugation keeps the matrix outside the span of the generators.

**T.IT.3.3** $E_{\mathrm{int}}^{\mathrm{disj}},M_{\mathrm{ion}},S_\times,T_\times$ — **Isotope Ion** · Phys.

The disjoint interior energy of a stride is twice the number of its slots, and the ion matrix at zero loading is nilpotent while at unit loading its trace and determinant are fixed by the slot count and the offset. The trace of the square is the square of the trace and its determinant the fourth power, while the symmetric and antisymmetric pair entries are fixed by the sum and difference of the two couplings, the symmetric one quadratic and strictly convex in that difference.

**D.IT.4.1** $\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}},\mathcal{S},\mathcal{T},N_{\min}$ — **Isotope Rigidity** · Phys.

The folding rigidity is the mean square of the strand offsets over the square of their sum, and the weight ratio is the central weight of a stride over the weight one step off it. The rising and lowering generators are the halves of the frame and boost generators, and the reference rotation is the eighth-turn phase of the mass matrix; the minimum slot count is the ceiling of the interior energy over the step.

**T.IT.4.1** $\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}}$ — **Isotope Algebra** · Math.

The folding rigidity of a fixed-length strand set is twice the reciprocal of the count, and each stride's weight ratio is one plus the reciprocal of the stride, so the rigidity untwists the ratio by a factor growing linearly with the count. The generators close to the full rank-three unitary algebra without the identity, their products spanning the pairing and polarisation projectors, and the identity's coefficient in the tensor square is half the difference of the two invariants; the reference rotation swaps the two families of generators while preserving the third, acts with order four, and has fourth power the imaginary identity.

**T.IT.4.2** $\Delta,\Delta\tau_{\mathrm{rt}},d\tau_\pm$ — **Isotope Interval** · Phys.

The discriminant of the cubic in the unfolding parameter is proportional to two less its square, so the three roots are distinct exactly below the square root of two, and the parameterised cubic factors through a linear root. The two proper times differ by twice the shift over the difference of the squares of the lapse and the shift, while their mean is the squared lapse over the same difference; the odd moments of the signed offsets vanish, the round-trip interval is even, and the four marked strands admit exactly one ordering.

**T.IT.4.3** $N_{\min},g,W_{3m}$ — **Isotope Threshold** · Phys.

The minimum slot count is exactly the smallest count whose product with the step covers twice the interior energy. The counts of the fifteenth and eighteenth strides are fixed, with the closed triples taking a share that rises from one hundred forty-seven over one hundred fifty-five to fourteen thousand six hundred ninety-seven over fifteen thousand one hundred forty-five, and the weight split of the three-slot stride is exact only at the first stride.

**D.IT.5.1** $E_{\mathrm{int}}^{\mathrm{tree}},D_m,P_{\min},S_\Xi,\mathcal{R}_{\mathrm{lock}}$ — **Isotope Lock** · Phys.

The lock's tree energy is the disjoint flow plus twice the excess of the block count over one, and the discrete transform of a length-$n$ sequence is evaluated at the roots of the cyclotomic polynomial. The minimum polynomial is the product over the non-vanishing transform values, the lock capacity sums the doubled loads over the levels, and the lock rigidity is the clerk count at twice the depth over the depth.

**T.IT.5.1** $E_{\mathrm{int}}^{\mathrm{tree}},\Sigma,W_i,N^2$ — **Isotope Lock Law** · Phys.

The disjoint interior energy is twice the stride less twice the two-block count, so the tree energy exceeds it by twice the block count less two — the gap still zero at the first block. The mass matrix commutes with the frame generators, the lapse deficit is fixed by the shift through the mass matrix's adjugate, and every even binomial sum to the stride is the half power — while the chain's transported phase reduces to the product of its parities.

**T.IT.5.2** $D_m,P_{\min},S_\Xi$ — **Isotope Transform** · Math.

The transform of a length-$n$ sequence is inverted by the same transform with the conjugate phase, and its squared modulus is preserved, so the sum of the transform's squared moduli is the sum of the sequence's. Translation of the sequence multiplies each transform value by the phase raised to its index, so the minimum polynomial absorbs every translation, and the lock capacity equals the clerk count of the stride times the stride itself.

**T.IT.5.3** $n(v),\mathcal{R}_{\mathrm{lock}},g(8)$ — **Isotope Lock Count** · Phys.

A graph's degrees sum to twice its edge count, so the number of odd-degree vertices is even, and pairs of even degree force the triple-degree clusters to come in even numbers. A stride's block count has the same parity as the stride itself, the eighth stride admits exactly two block splits, and the lock rigidity climbs from nothing at the first depth through eight and thirty-seven and a third to one hundred twenty-four, then to four hundred six and two fifths at the fifth.

**D.IT.6.1** $M_{\mathrm{nuc}},T_p,\Delta M_\beta,r_{\mathrm{dil}}$ — **Isotope Dilution** · Phys.

A nucleus is the two-by-two Hermitian matrix whose diagonal holds the strand count and whose upper off-diagonal holds the conjugate charge, and the pairing matrix is the outer product of the count vector with itself. The beta kernel is the difference of the rate matrices at the two charge orientations, and the dilution factor compares the block offset against the same offset counterscaled by the loading.

**T.IT.6.1** $M_{\mathrm{nuc}},T_p$ — **Nucleus Spectrum** · Math.

The nuclear matrix's trace is one more than the strand count, its determinant the count less the squared modulus of the charge, and its discriminant the square of one less the count plus four times that modulus — all invariant under the phase of the charge. At integer count and charge the determinant vanishes exactly when the count is the square of the charge, while the pairing matrix is symmetric with rank at most one and a vanishing determinant, so its ten independent entries carry no volume.

**T.IT.6.2** $M_{\mathrm{nuc}},\Delta M_\beta,r_{\mathrm{dil}}$ — **Isotope Beta** · Math.

The chargeless nucleus is the identity, and the unit-charged one splits into the identity, the first Pauli matrix and the third with weights summing to one; the beta kernel splits the same way, one third carried by the symmetric part and two thirds by the first Pauli matrix, with unit trace. Adding a multiple of the identity doubles the coefficient of the trace while leaving the trace-free norm alone, and the dilution factor decreases monotonically in the offset whenever the coupling condition holds, approaching one without reaching it.
---

**D.IT.8.1** $\vartheta_{\mathrm{edge}}$ — **Edge Phase Step** · Phys.

One bit per registered edge on the two-point phase set, and six interior edges per nucleon: so one edge advances the phase by one sixth of a radian measure — a twelfth of a full turn at the interior energy six. The twelve is not a coincidence: its numerator is twice the interior energy, and it is the same twelve as the family grid and the endpoint count.

**D.IT.8.2** $\mathrm{q}_{\mathrm{r}}$ — **The Family Ratio** · Math.

One over the block dimension times the cosine-squared latitude. The degenerate branch sits at zero latitude, one third; the Koide triple sits at the latitude one quarter pi, two thirds. The tangent of a twelfth of a circle is two less the square root of three, and that one ratio recombines to exactly two thirds.

**D.IT.8.3** $\mathfrak{N}_{\ell},\mathfrak{N}_{\nu},\mathfrak{w},\mathfrak{N}_{\mathrm{cells}}$ — **The Family Grid** · Phys.

Twelve cells: three projectors times four phase points, where the four phase points are the two bits — light against heavy, particle against antiparticle — so the endpoint count three times two times two is the same twelve. The lepton's cell count is the strong block's dimension, eight; the neutrino's is one short — the missing CP cell — and the quark families ride off the grid by their strong angle. The angle is a continuous measure and is not the number that would make the ratio come out right: the reading runs from the angle to the ratio, never back, and the per-object values stay open.

**D.IT.8.4** $\mathfrak{K}_{\mathrm{sym}},\mathfrak{K}_{\mathrm{anti}},\varepsilon_q^{(\mathrm{vac})}$ — **The Vacuum Phase Split** · Math.

The sixteen-dimensional core splits ten symmetric to six antisymmetric; the vacuum phase is the identity's supertrace over that split — four sixteenths, one quarter.

**T.IT.8.1** $\mathrm{q}_{\mathrm{r}},\vartheta_{\mathrm{edge}}$ — **Koide Latitude** · Math.

The quarter circle divided by the three J projectors is a twelfth of a circle; its tangent is two less the square root of three; and that ratio alone recombines to two thirds. The Koide relation is the threefold dividing the quarter circle, no free step.

**T.IT.8.2** $\mathrm{q}_{\mathrm{r}},\mathfrak{N}_{\ell},\mathfrak{w}_{\ell}$ — **Lepton on the Pole** · Phys.

The lepton's eight cells over twelve give exactly two thirds, and the latitude read returns the Koide latitude itself, one quarter pi. The one zero-angle family sits on the pole by construction.

**T.IT.8.3** $\mathrm{q}_{\mathrm{r}},\mathfrak{N}_{\nu},\mathfrak{N}_{\mathrm{cp}}$ — **Neutrino One Cell Short** · Phys.

The neutrino's count is the W, J⁻ and D⁻ line total, seven — one cell short of the lepton, the missing CP cell — so its ratio is seven twelfths, exact.

**T.IT.8.4** $\mathrm{q}_{\mathrm{r}},\mathfrak{w}_{\mathsf{d}},\mathfrak{w}_{\mathsf{u}}$ — **Coloured Families Ride Off the Grid** · Phys.

For the coloured families the strong angle is positive, so they never land on the grid: the ratio differs from the cell quantum by a continuous, per-object angle. The direction of the reading is fixed — the angle enters the ratio, never the reverse.

**T.IT.8.5** $\vartheta_{\mathrm{edge}},\mathfrak{N}_{\mathrm{cells}}$ — **The One Twelve** · Math.

The twelve is one object: twice the interior energy, the endpoint count three times two times two, and the grid three times four. The edge step is a twelfth of a turn at the interior energy six — the same twelfth as the grid quantum.

**T.IT.8.6** $\mathfrak{N}_{\mathrm{col}},\mathfrak{N}_{\mathrm{lh}}$ — **The Maximum-Entropy Hadron** · Phys.

Six is the colour count times the light-heavy count, both one-bit; the binomial over six is maximised at the middle, and the proton's multiplicity over the neutron's is four thirds. The hadron that sets the currency is the maximally mixed one.

**T.IT.8.7** $\varepsilon_q^{(\mathrm{vac})},\varpi_A,\mathcal{N}_{k,E}$ — **The Vacuum Is on the Horizon** · Phys.

The vacuum phase is one quarter: the phase projection vanishes, the sector phase reads zero, the angle is a quarter circle, and the lapse closes — the vacuum sits on its own horizon. The phase domain from zero to one quarter is therefore the exterior of the horizon, derived and not imposed.

**D.IT.9.1** $\mathsf{R},\mathfrak{I}_+,\mathfrak{I}_-,v_{\mathrm{EM}}$ — **The Reachable Set** · Math.

Nine sectors, two signs: the plus set holds the gauge, the metric trace, its singlet, the vector parity, the photon and the octet; the minus set holds the weak triplet, the axial parity and the deep singlet. The EM coupling is the generator-form difference of the two signs, so its support is exactly the minus set — seven dimensions — and the plus set, EM included, carries a zero row.

**D.IT.9.2** $c_{\mathrm{ang}},c_{\mathrm{lin}},c_{\mathrm{EM}},c_{\nu},c_{D^-}$ — **The Five-Route Register** · Math.

Five couplings, all ratios of the T.BO.8.1 ranks to their own hull of ten: the weak triplet, the trace singlet, the axial singlet and the metric quintet; the vector-axial pair is fully coupled. The six ranks sum to the configuration count sixteen, and the angular over the linear coupling is exactly two.

**D.IT.9.3** $\mathsf{M}_\sigma,\mathfrak{f},\mathsf{B}_{\mathrm{NB}}$ — **The Flux Matrix and the Non-Backtracking Lift** · Math.

The four-site adjacency with a sign on every edge: a half-dozen pattern bits, four triangles, and the frustration count that witnesses them. The non-backtracking lift is the twelve-dimensional walk matrix of the directed edges, forbidding immediate reversal.

**D.IT.9.4** $\mathsf{Z}$ — **The Composition Phase** · Math.

One complex number per composition: three halves of the nucleon count plus five halves of the neutron count along the imaginary axis — the metric quintet on the one side, the interior energy and its projector trace on the other.

**D.IT.9.5** $p_D$ — **The Valve Probability** · Math.

A quarter minus one over the nucleon count: negative below four, zero at the alpha, rising to the vacuum phase in the infinite limit.

**D.IT.9.6** $\mathsf{b}_1$ — **The Cycle Rank** · Math.

Edges minus sites plus components, for any assembly; free copies of the four-site cell, and the fully bonded chain with its bridges, are the two canonical families on which it is evaluated.

**T.IT.9.1** $\mathsf{R},v_{\mathrm{EM}},\mathfrak{I}_+,\mathfrak{I}_-$ — **Reach and Seal** · Math.

The EM row is not zero by fiat: it is a difference of signs, and the difference vanishes exactly on the plus set. The reach is the weak triplet, the axial parity and the deep singlet — seven dimensions — and fifteen sit sealed, while the photon row closes the count to twenty-six.

**T.IT.9.2** $\mathsf{R},c_{\mathrm{ang}},c_{\mathrm{lin}},c_{\mathrm{EM}},c_{D^-}$ — **The Routed Spectrum** · Math.

Every routed pair is a two-level problem: the half-sum of the signs plus or minus the root of the half-difference squared and the coupling squared. The fully coupled pair opens to the square root of two thrice over, the metric pair to three halves and one half, the weak pair to the one-o-nine root over ten, and the axial pair to the one-o-one root over ten.

**T.IT.9.3** $\mathbf{F},\mathbf{F}_{\mathrm{full}},\mathsf{U}$ — **The Coupling-Independent Trace** · Math.

The trace of the sector sum is twelve: nineteen plus-sign dimensions less seven minus-sign ones, twice the interior energy; and conjugation cannot move it, since the trace is cyclic.

**T.IT.9.4** $\mathsf{M}_\sigma,\mathfrak{f}$ — **The Three Flux Classes** · Math.

Sixty-four sign patterns, three classes: eight with no frustrated triangle — exactly the cuts, whose matrices are similarities of the plain adjacency and share its spectrum — forty-eight with two, and eight with four. The square is blind to the signs at twelve, and the cube is the witness: twenty-four, zero, minus twenty-four, the projector trace.

**T.IT.9.5** $\mathsf{B}_{\mathrm{NB}}$ — **The Ihara Pole** · Math.

The lift's dominant eigenvalue is the degree less one: two on the four-site cell, carried by the all-ones vector, and no eigenvalue may exceed it. The inverse is one half — the double pole of the zeta, derived from the walk, not imposed.

**T.IT.9.6** $\mathsf{b}_1,E_{\mathrm{int}}^{\mathrm{glue}}$ — **Gluing Immunity** · Math.

A bridge adds an edge and removes a component: the cycle rank does not move. Free copies and the bonded chain carry three per nucleon, so twice the rank per nucleon is the interior energy six either way, and the gluing energy never enters the rank.

**T.IT.9.7** $\mathsf{Z},\varrho_G,N_{\mathrm{col}}$ — **The Composition Horizon** · Math.

The phase of the composition is the arctangent of five neutron counts over three nucleon counts; it is a quarter turn exactly when the neutron share is three fifths — the colour count over the metric quintet — and the horizon sits on that ratio, with monotonicity on both sides.

**T.IT.9.8** $p_D,\varepsilon_q^{(\mathrm{vac})}$ — **The Valve Zero at the Alpha** · Math.

The valve is a quarter less the reciprocal: negative below four, and zero only at the alpha. It climbs by one over consecutive counts, and its limit is the vacuum phase, one quarter — ten less six over sixteen — while the deep sector keeps a zero row below four.

**T.IT.9.9** $\mathsf{M}_\sigma,\mathfrak{f},M_{\mathrm{nuc}},m_{\mathrm{pole}}$ — **Which Nucleon Owns Which Constant** · Phys.

The proton owns the golden pair and the root-five discriminant, and the majority flux class sits on the same pair; the neutron owns the degenerate pair and the currency — the pole mass over twelve-eighty log two — so the two constants never cross.

**D.IT.9.7** $x_C,Z^*,\varepsilon_q^{(\mathrm{edge})},f_u,D_m,D_r,D_j,S_\tau,w_{\mathrm{HO}},w_{\mathrm{SO}}$ — **The Nuclear Register** · Math.

The Coulomb radius reads the three surface coefficients off the binding chain, and the effective charge is the stationarity of that binding at half the fissile line; the edge mixing is the middle Koide radius's share of the closed radius sum, and the proton fraction is the nucleon census's centre. The closure gaps split into a radial and a spin-orbit part, and the strand entropy is the concentrated binomial; the shell weights are the interior weight split by the twenty-four shell boundary.

**D.IT.9.8** $\hat{h}_{\mathrm{ax}},\Delta E_{\mathrm{mac}},H_{\mathrm{Nil}}$ — **The Axial Oscillator** · Math.

The axial generator is the G-sector shear: traceless and symmetric, the same five degrees as the traceless symmetric Pauli pairs — the quadrupole of the deformed oscillator. The macroscopic deformation energy is the surface over the Coulomb curvature at the fissile offset, and the Nilsson well is the stretched oscillator whose single-particle spectrum carries the spin-orbit and orbital terms of the standard split.

**T.IT.9.10** $x_C,Z^*,\mathcal{E}_0,\varepsilon_q^{(\mathrm{edge})},f_u$ — **The Coulomb Radius and the Fissile Line** · Math.

The Coulomb radius coefficient is eighty-one over fifty-two log two electromagnetic couplings: the surface coefficient's reading of the binding chain, exact. The effective charge is where the binding's charge derivative vanishes — the stationarity of the chain with its pair-counted Coulomb term — and the fissile line is half the surface-over-Coulomb ratio, one over three couplings. The volume term falls with the asymmetry term because log two is below one. The edge mixing is one twelfth of the middle radius squared, four qubit counts of it being sixteen thirds of that square; the proton fraction's complement squares to the charge asymmetry over nine times the total count squared.

**T.IT.9.11** $D_m,D_r,D_j,S_\tau,w_{\mathrm{HO}},w_{\mathrm{SO}}$ — **The Gaps, the Weights, and the Neutrino Angle** · Math.

The closure gap is the radial and spin-orbit parts summed: twenty-two is twelve plus ten, and each higher gap keeps the pattern, the seventh gap fifty-eight carrying the shell past one hundred twenty-six to one hundred eighty-four. The strand entropy vanishes exactly at the two ends of its interval, and the two shell weights are complementary indicators of one interior weight. The neutrino's seven-twelfths ratio unfolds to a cosine-squared of four sevenths and a tangent of root three over two — the angle the one-cell-short family makes with its pole.

**T.IT.9.12** $\hat{h}_{\mathrm{ax}},\Delta E_{\mathrm{mac}}$ — **The Deformation Curvature** · Math.

The axial generator is trace-free at every deformation, one half above and the same below in the flat direction twice over. The macroscopic curvature at zero deformation is one fifth of the Coulomb coefficient times the mass-scaled fissile comparison, so the deformation energy is stable while the count sits under the fissile line, exactly critical on it, and unstable past it.

**D.IT.10.1** $H_{\mathrm{eff}},H_{BB},H_{BI},H_{IB},H_{II},E_{\mathrm{int}}^{\mathrm{eff}},n_{\mathrm{ext}},B_{\mathrm{ext}},I_{\mathrm{int}}$ — **The Rung Mask Resolvent** · Math.

The interaction subnetwork splits into a boundary of degree $n_{\mathrm{ext}}$ and a masked interior, and resolving the interior by the Schur complement gives the effective boundary operator $H_{\mathrm{eff}}(\omega)=H_{BB}+H_{BI}(\omega I-H_{II})^{-1}H_{IB}$ together with the shifted internal energy $E_{\mathrm{int}}^{\mathrm{eff}}=E_{\mathrm{int}}-H_{BI}H_{IB}/E_{\mathrm{int}}$. The boundary and the interior partition the register and are disjoint; the coarse-graining operator itself is declared here. The internal block is declared to take one of two branches — the closed scalar $H_{II}=E_{\mathrm{int}}I$, for which the shifted energy above is defined, or an open $2\times2$ pair of the T.IT.9.2 form — so the branch identification is a declared admissibility condition, not a derived consequence.

**D.IT.10.2** $\mathcal{C}_{3+3},\Pi_{I,S},B_{\mathrm{bind}},P_{D^-},n_{\mathrm{link}},L_{\mathrm{orb}},S_{\mathrm{spin}},I_{\mathrm{iso}}$ — **The Three-Plus-Three Cluster Factorization** · Math.

Two closed three-particle colour singlets are masked before they are coupled, each link carrying at most two units, with the two-nucleon generalized Pauli condition $(-1)^{L+S+I}=-1$ selecting the $(I=0,S=1)$ and $(I=1,S=0)$ channels at $L=0$, projector idempotence and completeness, and the deuteron binding selectivity $B(\Pi_{0,1})>0$, $B(\Pi_{1,0})=0$. These admissibility premises — the cluster map, the Pauli rule, the projectors, and the selectivity — are declared here; the $D^-$ exclusion probability $P_{D^-}=1-f_{\mathrm{adm}}$ is the notation the theorems below use.

**T.IT.10.1** $H_{\mathrm{eff}},H_{II},F_{\mathrm{S}}^\Sigma,M_g,M_A,\mathrm{Prop}_\infty,E_{\mathrm{int}}^{\mathrm{eff}}$ — **Closed-Boundary Reduction** · Math.

For a closed colour-singlet interior the singlet cancellation removes the gluon field strength and the colour-octet self-interaction; on the declared closed branch $H_{II}=E_{\mathrm{int}}I$ the interior energy collapses to the scalar $E_{\mathrm{int}}$, its spectrum is $\{E_{\mathrm{int}}\}$, and the boundary coupling reduces to a single pole, with the photon the only massless propagator.

**T.IT.10.2** $\theta_j,\Theta_j,\varpi_A,\mathrm{Or},\delta_q,F_{\mathrm{S}}^\Sigma,\mathfrak{w}_{\mathsf{u}},\mathfrak{w}_{\mathsf{d}},H_{\mathrm{eff}},H_{II}$ — **The Open-Boundary Mask** · Math.

At the quark channel the third leg sits exactly one down-sector step past the horizon: $\theta_2(2/27)=3\pi/2-2/27$, so $\Theta_2-\pi/2=2/27$, $\varpi_A(\mathrm{Or}(2))=-\sin(2/27)$, and its reciprocal is the cosecant of that angle. The unclosed colour boundary keeps the down and up channels off the grid. On the declared open branch, where the internal block is one of the three T.IT.9.2 pair matrices, its spectrum is the corresponding pair; and because that block is not the closed scalar the resolvent is an exact non-identity, so the closed-boundary reduction fails and the internal mask remains active in $H_{\mathrm{eff}}$.

**T.IT.10.3** $P_{D^-},O,\mathcal{C}_{3+3},\Pi_{I,S},B_{\mathrm{bind}},f_{\mathrm{adm}}$ — **Deuteron Overflow Exclusion and Channel Selection** · Math.

With each three-particle singlet masked before coupling every local vertex has degree at most three, so the $D^-$ overflow probability vanishes identically on $[0,1]$, whereas an unfactorized six-fold vertex carries $O(6)=112$ and a strictly positive overflow tail on $(0,1]$. The channel selection follows the declared premises: the isospin-singlet spin-triplet channel binds and the isospin-triplet spin-singlet channels do not.


**D.IT.11.1** $d_{\mathrm{sh}},d_{\min},\delta_{\mathrm{pair}},\hat{\delta}_{\mathrm{pair}},a_p,\mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}},\Omega_{\mathrm{nuc}}$ — **The Shelled Pairing Specialization** · Math.

This block formally assigns the shell-closure distance d_sh(x) := min over the closed shells {2,8,20,28,50,82,126} of |x-c|, the floor offset d_min := |Phi_0| = 2, the odd-even pairing parities delta_pair and delta_pair-hat (in {-2,0,+2} and {-1,0,+1} respectively), and the ambient nuclear lapse Omega_nuc := sqrt(1 - 2 eps_q^amb). Two items are DECLARED zero-fit specializations rather than derived: a_p := (3/4) a_v, and Omega_nuc := sqrt(1 - 2 eps_q^amb) as a separate ambient-lapse factor in front of E_0. The pairing term -a_p delta_pair-hat (N+Z)^-1/2 together with b_N = b_Z = a_v/E_int constitutes the shelled-plus-paired binding specialization of the D.IT.7.2 binding law.

**T.IT.11.1** $d_{\mathrm{sh}},d_{\min},\Omega_{\mathrm{nuc}},\mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}},\hat{\delta}_{\mathrm{pair}},a_p$ — **Exact Symbolic Shelled-Binding Properties** · Math.

The four asserted properties are DERIVED symbolically: d_sh(x)=0 exactly at the closed shells and d_sh + d_min >= 2 > 1, so the ln in the shelled binding law never hits zero; a_v/E_int = ln2/(36 h) with a_p = (3/4) a_v = ln2/(8 h) = delta_nu ln2/h via delta_nu = 1/8; Omega_nuc lies in (1/sqrt2, 1) and strictly above Omega^amb when 0 < eps_q^amb < 1/4; and the pairing term is +a_p (N+Z)^-1/2 for even-even, exactly 0 for odd-A, and -a_p (N+Z)^-1/2 for odd-odd nuclides.

---

**Composing.** `parse_corpus.py` needs `Name` in the field regex; `build_html.js` prints
`Phys`/`Math` rows already and needs the name beside the id.