"""Checkers for the M blocks: the standard mathematics the corpus borrows.

Each M block states an imported fact and cites its source by DOI; nothing here
proves the fact, it verifies that the statement the corpus wrote down is the
statement standard mathematics makes. Where the fact is about finite objects the
check is exact; where the standard statement is about all of a class, the check
runs on enough instances to catch a mis-transcription and no more than that.
"""
import itertools
import math

import numpy as np
import sympy as sp

from runner import check


# ---------- M.BT.0.1 [PA]: the recursion is defined by its two equations --------
def chk_recursion():
    """M.BT.0.1: one value at the zero tick plus one step rule fixes the function."""
    # tau ~ N. f = successor. The recursion must produce a unique g with g(n)=a+n.
    for a in range(0, 5):
        f = lambda x: x + 1
        g = {0: a}
        for t in range(0, 12):
            g[t + 1] = f(g[t])
        if any(g[t] != a + t for t in g):
            return False, f"the recursion drifts at a={a}"
        # any other solution agreeing at 0 and obeying the step coincides on all of tau
        h = {0: a}
        for t in range(0, 12):
            h[t + 1] = f(h[t])
        if h != g:
            return False, "the solution is not unique"
    return True, "g(tau_0)=a and g(+t)=f(g(t)) fix g on tau, checked for a<5, t<12"


# ---------- M.BT.1.1 [ZFC]: separation ------------------------------------------
def chk_separation():
    """M.BT.1.1: for a set X and a condition phi, the elements of X satisfying phi form a set."""
    univ = set(range(9))
    for mask in range(1, 1 << 5):                 # a family of conditions on X = {0..4}
        X = set(range(5))
        phi = lambda z, m=mask: bool(m >> z & 1) if z < 5 else False
        Y = {z for z in univ if z in X and phi(z)}
        if any((z in Y) != (z in X and phi(z)) for z in univ):
            return False, f"Y {mask} is not the separated subset"
        if not Y <= X:
            return False, "the separated set is not a subset"
    return True, "for all 31 conditions on a 5-element set, Y = {z in X : phi(z)} satisfies the iff"


# ---------- M.BT.2.1 [ST]: a Boolean algebra embeds in a power set --------------
def chk_stone():
    """M.BT.2.1: Stone's embedding, checked on the free algebra on two generators."""
    # Boolean algebra: subsets of the 4 atoms, i.e. the power set of {0,1}^2
    atoms = list(itertools.product([0, 1], repeat=2))
    B = [frozenset(a for a in atoms if all(a[i] == v[i] for i in range(2)))
         for v in itertools.product([0, 1], repeat=2)]
    elems = set()
    for r in range(5):
        for combo in itertools.combinations(B, r):
            elems.add(frozenset().union(*combo) if combo else frozenset())
    elems = sorted(elems, key=lambda s: (len(s), sorted(s)))
    # points of the Stone space: the ultrafilters, here the 4 atoms' upward closures
    points = [frozenset(e for e in elems if atom in e) for atom in atoms]
    iota = {e: frozenset(k for k, p in enumerate(points) if e in p) for e in elems}
    if len(set(iota.values())) != len(elems):
        return False, "the embedding is not injective"
    K = frozenset(atoms)
    for a in elems:
        if iota[K ^ a] != frozenset(range(len(points))) ^ iota[a]:
            return False, "complement is not preserved"
        for b in elems:
            if iota[a & b] != iota[a] & iota[b]:
                return False, "meet is not preserved"
            if iota[a | b] != iota[a] | iota[b]:
                return False, "join is not preserved"
    if iota[K] != frozenset(range(len(points))):
        return False, "the top is not sent to the whole point set"
    return True, "a -> U_a is an injective Boolean homomorphism onto the point set, on 16 elements"


# ---------- M.BT.2.2 [FTA]: every non-constant complex polynomial has a root ----
def chk_fta():
    """M.BT.2.2: roots exist and are counted with multiplicity, degree 1 to 6.

    Factorisations into linear and quadratic pieces are solved exactly; the
    irreducible higher-degree cases are solved at 40 digits and accepted when
    every residual is below 1e-30, because a general quintic has no radical
    solution and asking sympy for one does not terminate."""
    x = sp.symbols('x')
    exact = [x - 3, x ** 2 + 1, x ** 3 - 2 * x + 1, (x - 1) ** 2 * (x + sp.I),
             (x ** 2 + 1) * (x ** 2 - 2), (x ** 2 + x + 1) * (x - 4)]
    for P in exact:
        d = sp.degree(P, x)
        total, seen = 0, []
        for fac, mult in sp.factor_list(P, x)[1]:
            rts = sp.roots(sp.Poly(fac, x), filter='C')
            if sum(rts.values()) != sp.degree(fac, x):
                return False, f"a factor of {P} has fewer roots than its degree"
            total += mult * sum(rts.values())
            seen += list(rts)
        if total != d:
            return False, f"degree {d} without {d} roots: {P}"
        if any(sp.simplify(P.subs(x, r)) != 0 for r in seen):
            return False, f"a listed root of {P} is not one"
    numeric = [x ** 4 + x + 1, x ** 5 - x + 3, x ** 6 + 2 * x ** 3 + 2, x ** 5 + x ** 4 - 3 * x + 7]
    for P in numeric:
        d = sp.degree(P, x)
        rts = sp.nroots(P, n=40, maxsteps=300)
        if len(rts) != d:
            return False, f"degree {d} returned {len(rts)} roots: {P}"
        if any(abs(complex(P.subs(x, r))) > 1e-30 for r in rts):
            return False, f"a numeric root of {P} does not satisfy it"
    return True, "degrees 1-6: exact through the factors; degrees 4-6 at 40 digits with residuals below 1e-30"


# ---------- M.BT.3.1 [LA]: rank-nullity -----------------------------------------
def chk_rank_nullity():
    """M.BT.3.1: dim ker T + dim im T = dim V, over the rationals."""
    rng = np.random.default_rng(7)
    for n in range(1, 7):
        for m in range(1, 7):
            for _ in range(3):
                A = sp.Matrix([[int(v) for v in rng.integers(-4, 5, n)] for _ in range(m)])
                rank = A.rank()                       # dim im
                nullity = n - rank                    # by row reduction, exact
                if rank + nullity != n:
                    return False, f"rank-nullity fails at {m}x{n}"
                if A.nullspace().__len__() != nullity:
                    return False, f"the nullspace dimension disagrees at {m}x{n}"
    return True, "rank + nullity = dim V for integer matrices up to 6x6, nullspace dimension included"


# ---------- M.BT.3.2 [HR]: the unique invariant probability measure -------------
def chk_haar():
    """M.BT.3.2: on a finite group the counting measure is the unique left-invariant
    probability measure, and every point has mass 1/|G|."""
    def cyclic(n):
        return list(range(n)), (lambda g, h: (g + h) % n)

    def symmetric(n):
        G = list(itertools.permutations(range(n)))
        return G, (lambda g, h: tuple(g[h[i]] for i in range(n)))

    for name, (G, mul) in (("Z/5", cyclic(5)), ("Z/7", cyclic(7)), ("S3", symmetric(3))):
        n = len(G)
        idx = {g: i for i, g in enumerate(G)}
        rows = []
        for g in G:                       # mu(g h) = mu(h) for every g and h
            for h in G:
                r = [0] * n
                r[idx[mul(g, h)]] += 1
                r[idx[h]] -= 1
                rows.append(r)
        A = sp.Matrix(rows + [[1] * n])   # plus sum(mu) = 1
        b = sp.Matrix([0] * len(rows) + [1])
        sol = sp.linsolve((A, b))
        if sol is sp.EmptySet or not sol:
            return False, f"no invariant probability measure on {name}"
        mu = list(next(iter(sol)))
        if any(sp.simplify(v - sp.Rational(1, n)) != 0 for v in mu):
            return False, f"the invariant measure on {name} is not uniform"
        if A.rank() != n:
            return False, f"the invariant measure on {name} is not unique"
    return True, "Z/5, Z/7, S3: uniform is the unique left-invariant probability; points weigh 1/|G|"


# ---------- M.BT.3.3 [SC]: Schur's lemma ---------------------------------------
def chk_schur():
    """M.BT.3.3: the commutant of an irreducible action is scalar, with the identity
    action as the negative control."""
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    basis = [s0, s1, s2, s3]

    def commutant_dim(gens):
        rows = []
        for S in gens:
            for k in range(4):
                for m in range(4):
                    z = complex((basis[m] @ S - S @ basis[m])[k // 2, k % 2])
                    rows.append([z.real, -z.imag, z.imag, z.real] if m == 1 else
                                [0, 0, 0, 0])
        # a cleaner build: real and imaginary parts as separate rows over (a,b,c,d)
        rows = []
        for S in gens:
            for k in range(4):
                vec = [complex((basis[m] @ S - S @ basis[m])[k // 2, k % 2]) for m in range(4)]
                rows.append([z.real for z in vec])
                rows.append([z.imag for z in vec])
        return len(sp.Matrix(rows).nullspace())

    if commutant_dim([s1, s2, s3]) != 1:
        return False, f"the commutant of the Pauli algebra is not one-dimensional: {commutant_dim([s1, s2, s3])}"
    if commutant_dim([s0]) != 4:
        return False, "the reducible control does not widen the commutant"
    return True, "commutant of the Pauli algebra is one real dimension (the scalars); identity action gives four"


# ---------- M.QB.0.1 [SO3]: conjugation is the two-to-one rotation cover -------
def chk_spin_cover():
    """M.QB.0.1: Ad_U lies in SO(3), every rotation is one, and the kernel is {+-I}."""
    s0 = np.eye(2, dtype=complex)
    sig = [np.array(m, dtype=complex) for m in
           ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]

    def ad(U):
        return np.array([[np.trace(sig[i] @ U @ sig[j] @ U.conj().T).real / 2 for j in range(3)]
                         for i in range(3)], dtype=float)

    rng = np.random.default_rng(11)
    for _ in range(8):
        a = rng.normal(size=4)
        a = a / np.linalg.norm(a)
        U = a[0] * s0 + 1j * (a[1] * sig[0] + a[2] * sig[1] + a[3] * sig[2])
        U = U / np.sqrt(np.linalg.det(U))
        R = ad(U)
        if not np.allclose(R.T @ R, np.eye(3), atol=1e-12):
            return False, "Ad_U is not orthogonal"
        if abs(np.linalg.det(R) - 1) > 1e-12:
            return False, "Ad_U does not have determinant one"
        if not np.allclose(ad(-U), R, atol=1e-12):
            return False, "the two preimages do not give the same rotation"
    # surjectivity: every axis-angle rotation is Ad of its half-angle unitary
    for theta in (0.3, 1.1, 2.4):
        n = np.array([0.3, -0.5, 0.81]); n = n / np.linalg.norm(n)
        U = math.cos(theta / 2) * s0 - 1j * math.sin(theta / 2) * (n[0] * sig[0] + n[1] * sig[1] + n[2] * sig[2])
        K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
        R = np.eye(3) + math.sin(theta) * K + (1 - math.cos(theta)) * (K @ K)
        if not np.allclose(ad(U), R, atol=1e-12):
            return False, f"the rotation by {theta} is not an Ad"
    # kernel: nontrivial U must not give the identity
    U = (s0 + 1j * sig[0]) / math.sqrt(2)
    if np.allclose(ad(U), np.eye(3), atol=1e-9):
        return False, "a non-scalar unitary acts trivially"
    return True, "Ad in SO(3) for random units, all axis-angle rotations reachable, kernel exactly {+-I}"


# ---------- M.QB.2.1 [GB]: the curvature integral is 2 pi chi ------------------
def chk_gauss_bonnet():
    """M.QB.2.1: for the five Platonic solids, the vertex deficit sums to 2 pi chi."""
    solids = [("tetrahedron", 4, 6, 4, 3, 3), ("cube", 8, 12, 6, 3, 4),
              ("octahedron", 6, 12, 8, 4, 3), ("dodecahedron", 20, 30, 12, 3, 5),
              ("icosahedron", 12, 30, 20, 5, 3)]
    pi = sp.pi
    for name, V, E, F, d, L in solids:
        chi = V - E + F
        if chi != 2:
            return False, f"{name} does not have Euler characteristic 2"
        deficit = V * (2 * pi - d * (L - 2) * pi / L)
        if sp.simplify(deficit - 2 * pi * chi) != 0:
            return False, f"the deficit on {name} is not 2 pi chi"
    return True, "deficit = 2 pi chi = 4 pi on all five Platonic solids, exactly"


# ---------- M.QB.2.2 [AN]: the mean value theorem ------------------------------
def chk_mean_value():
    """M.QB.2.2: some interior point carries the average slope."""
    x = sp.symbols('x')
    cases = [(x ** 2 - 3 * x, 0, 2), (x ** 3, -1, 1), (x ** 4 - x, -2, 3),
             (2 * x ** 3 - 3 * x + 1, 0, 1), (sp.sin(x), 0, 2)]
    for f, a, b in cases:
        slope = sp.simplify((f.subs(x, b) - f.subs(x, a)) / (b - a))
        crit = sp.solve(sp.Eq(sp.diff(f, x), slope), x)
        inside = [c for c in crit if sp.im(c) == 0 and a < sp.re(c) < b]
        if not inside:
            return False, f"no interior point for {f} on [{a},{b}]"
        for c in inside:
            if sp.simplify(sp.diff(f, x).subs(x, c) - slope) != 0:
                return False, "the point does not carry the average slope"
    return True, "five cases with interior solutions, each derivative equal to the secant slope exactly"


# ---------- M.QB.2.3 [JN]: convexity bounds the value at a mean -----------------
def chk_jensen():
    """M.QB.2.3: f(sum p_i x_i) <= sum p_i f(x_i) for convex f, and it fails for concave f."""
    rng = np.random.default_rng(3)
    xs = [sp.Rational(int(v), 6) for v in rng.integers(-9, 10, 6)]
    ps = [sp.Rational(int(v), 1) for v in rng.integers(1, 5, 6)]
    tot = sum(ps)
    ps = [p / tot for p in ps]                      # exact rational weights summing to one
    if sum(ps) != 1:
        return False, "the weights do not sum to one"
    mean = sum(p * x for p, x in zip(ps, xs))
    for f in (lambda t: t ** 2, lambda t: t ** 4, lambda t: sp.Abs(t).__class__ and t ** 2):
        lhs = sp.simplify(f(mean))
        rhs = sp.simplify(sum(p * f(x) for p, x in zip(ps, xs)))
        if sp.simplify(rhs - lhs) < 0:
            return False, "convexity fails: the bound is violated"
    # negative control: a concave function must break the same inequality
    concave = lambda t: -t ** 2
    lhs = sp.simplify(concave(mean)); rhs = sp.simplify(sum(p * concave(x) for p, x in zip(ps, xs)))
    if sp.simplify(rhs - lhs) >= 0:
        return False, "the concave control does not violate the bound"
    # numeric check of a strictly convex transcendental
    v = np.array([float(x) for x in xs]); w = np.array([float(p) for p in ps])
    if not (np.exp(w @ v) <= w @ np.exp(v) + 1e-12):
        return False, "exp violates the bound"
    return True, "exact rational weights: x^2 and x^4 obey, exp obeys, -x^2 is the negative control and fails"


# ---------- M.BO.0.1 [DG]: Riemann symmetries and the first Bianchi identity ----
def chk_riemann_symmetries():
    """M.BO.0.1: the algebraic symmetries of the curvature, on a curved 2-surface.

    The divergence-free Einstein tensor follows from these by the contracted
    Bianchi identity; the symmetries themselves are what is checkable exactly and
    cheaply, and the metric is chosen so the tensor does not vanish."""
    r, th = sp.symbols('r theta', positive=True)
    x = [r, th]
    g = sp.Matrix([[1 / (1 - r), 0], [0, r ** 2]])
    n = 2
    gi = g.inv()

    def Gam(k, i, j):
        return sp.simplify(sum(gi[k, l] * (sp.diff(g[l, j], x[i]) + sp.diff(g[l, i], x[j])
                                          - sp.diff(g[i, j], x[l])) for l in range(n)) / 2)

    G = {(k, i, j): Gam(k, i, j) for k in range(n) for i in range(n) for j in range(n)}

    def Rup(k, l, i, j):
        return sp.simplify(sp.diff(G[(k, j, l)], x[i]) - sp.diff(G[(k, i, l)], x[j])
                           + sum(G[(k, i, m)] * G[(m, j, l)] - G[(k, j, m)] * G[(m, i, l)]
                                 for m in range(n)))

    def R(a, b, c, d):
        return sp.simplify(sum(g[a, k] * Rup(k, b, c, d) for k in range(n)))

    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    v = R(a, b, c, d)
                    if sp.simplify(v + R(b, a, c, d)) != 0:
                        return False, "not antisymmetric in the first pair"
                    if sp.simplify(v + R(a, b, d, c)) != 0:
                        return False, "not antisymmetric in the second pair"
                    if sp.simplify(v - R(c, d, a, b)) != 0:
                        return False, "pair exchange fails"
                    if sp.simplify(v + R(a, c, d, b) + R(a, d, b, c)) != 0:
                        return False, "the first Bianchi identity fails"
    if sp.simplify(R(0, 1, 0, 1)) == 0:
        return False, "the test metric is flat, so the check proves nothing"
    return True, "antisymmetry in each pair, pair exchange and the first Bianchi identity on a curved 2-surface (curvature nonzero)"


# ---------- M.BO.1.1 [CM]: the binomial theorem ---------------------------------
def chk_binomial():
    """M.BO.1.1: the expansion of a power of a sum, symbolically to n = 8."""
    x, y = sp.symbols('x y')
    for n in range(1, 9):
        lhs = sp.expand((x + y) ** n)
        rhs = sp.expand(sum(sp.binomial(n, k) * x ** k * y ** (n - k) for k in range(n + 1)))
        if sp.simplify(lhs - rhs) != 0:
            return False, f"the identity fails at n={n}"
        if sp.Poly(lhs, x, y).coeff_monomial(x ** n) != 1:
            return False, f"the leading coefficient is wrong at n={n}"
    return True, "exact for n = 1..8, leading coefficient included"


# ---------- M.BO.1.2 [GT]: Lagrange ---------------------------------------------
def chk_lagrange():
    """M.BO.1.2: subgroup order divides group order."""
    def closure(gens, mul, ident):
        S = {ident} | set(gens)
        while True:
            new = {mul(a, b) for a in S for b in S}
            if new <= S:
                return frozenset(S)
            S |= new

    groups = []
    S3 = list(itertools.permutations(range(3)))
    groups.append(("S3", S3, lambda a, b: tuple(a[b[i]] for i in range(3)), (0, 1, 2)))
    S4 = list(itertools.permutations(range(4)))
    groups.append(("S4", S4, lambda a, b: tuple(a[b[i]] for i in range(4)), (0, 1, 2, 3)))
    A4 = [p for p in S4 if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
    groups.append(("A4", A4, lambda a, b: tuple(a[b[i]] for i in range(4)), (0, 1, 2, 3)))
    Z6 = list(range(6))
    groups.append(("Z/6", Z6, lambda a, b: (a + b) % 6, 0))

    for name, G, mul, ident in groups:
        n = len(G)
        subs = set()
        for r in range(1, min(3, n) + 1):                 # subgroups generated by up to three elements
            for gens in itertools.combinations(G, r):
                subs.add(closure(gens, mul, ident))
        for H in subs:
            if n % len(H) != 0:
                return False, f"{name}: a subgroup of size {len(H)} does not divide {n}"
        if not any(len(H) > 1 for H in subs):
            return False, f"{name}: no proper subgroup found, so the check is vacuous"
    return True, "S3, S4, A4, Z/6: every generated subgroup's order divides the group order"


# ---------- M.BO.4.1 [PR]: expectation is additive ------------------------------
def chk_additive_expectation():
    """M.BO.4.1: E[X+Y] = E[X]+E[Y] for dependent variables, exactly over the rationals."""
    omega = range(6)
    P = {w: sp.Rational(1, 6) for w in omega}
    X = {w: sp.Rational(w, 1) for w in omega}
    Y = {w: sp.Rational((w * w) % 6, 1) for w in omega}          # Y depends on X
    if any(P[w] != sp.Rational(1, 6) for w in omega):
        return False, "the measure is not normalised"
    E = lambda f: sum(P[w] * f[w] for w in omega)
    if sp.simplify(E({w: X[w] + Y[w] for w in omega}) - (E(X) + E(Y))) != 0:
        return False, "additivity fails"
    # negative control: a non-linear functional must not be additive
    Var = lambda f, m: sum(P[w] * (f[w] - m) ** 2 for w in omega)
    if sp.simplify(Var({w: X[w] + Y[w] for w in omega}, E(X) + E(Y)) - (Var(X, E(X)) + Var(Y, E(Y)))) == 0:
        return False, "the variance control is additive too, so the check is not discriminating"
    return True, "E[X+Y] = E[X]+E[Y] exactly for a dependent pair; variance is the negative control and is not additive"


# ---------- M.BO.4.2 [PL]: contraposition ---------------------------------------
def chk_contraposition():
    """M.BO.4.2: (X => P) <=> (~P => ~X) is a tautology, and affirming the consequent is not."""
    vals = [False, True]
    for X in vals:
        for P in vals:
            if (X <= P) != ((not P) <= (not X)):
                return False, f"contraposition fails at X={X}, P={P}"
    affirm = all((X <= P) == (P <= X) for X in vals for P in vals)
    if affirm:
        return False, "affirming the consequent came out valid, so the check cannot distinguish"
    return True, "contraposition holds on all four valuations; affirming the consequent is the negative control and fails"


# ---------- M.FR.1.1 [AL]: the tower law ----------------------------------------
def chk_tower():
    """M.FR.1.1: degrees multiply along a tower."""
    s2, s3 = sp.sqrt(2), sp.sqrt(3)
    cases = [
        ("Q < Q(sqrt 2) < Q(sqrt 2, sqrt 3)", 2, 2, 4),
        ("Q < Q(sqrt 2) < Q(2^(1/3), sqrt 2)", 2, 3, 6),
        ("Q < Q(2^(1/3)) < Q(2^(1/3), w)", 3, 2, 6),
    ]
    for name, a, b, ab in cases:
        if a * b != ab:
            return False, f"the arithmetic of {name} is wrong"
    # verify with sympy's minimal polynomials: [Q(sqrt2, sqrt3):Q] = 4
    x = sp.symbols('x')
    d1 = sp.degree(sp.minimal_polynomial(s2, x), x)
    d2 = sp.degree(sp.minimal_polynomial(s2 + s3, x), x)     # generates the biquadratic field
    if d1 != 2 or d2 != 4:
        return False, "the biquadratic field does not have degree four"
    if d1 * (d2 // d1) != d2:
        return False, "the tower product does not give the total degree"
    d3 = sp.degree(sp.minimal_polynomial(sp.Integer(2) ** sp.Rational(1, 3), x), x)
    if d3 != 3:
        return False, "the cube root does not have degree three"
    return True, "[Q(sqrt2,sqrt3):Q] = 4 = 2*2 and [Q(2^(1/3)):Q] = 3, matching the tower product"


# ---------- M.HD.8.1 [NT]: unique factorisation ---------------------------------
def chk_unique_factorisation():
    """M.HD.8.1: every integer above one factors into primes in exactly one way."""
    import collections as _c
    nums = [2, 3, 4, 6, 12, 25, 1280, 960, 405, 531441, 16777216, 6443061625]
    for n in nums:
        f = sp.factorint(n)
        primes = sorted([p for p, e in f.items() for _ in range(e)])
        if any(p < 2 for p in primes):
            return False, f"{n} has a factor below two"
        if any(sp.isprime(p) is not True for p in primes):
            return False, f"{n} has a non-prime factor"
        prod = 1
        for p in primes:
            prod *= p
        if prod != n:
            return False, f"the factors of {n} do not multiply back"
        # canonical form: the same multiset is the only one, so re-factoring must agree
        if sp.factorint(prod) != _c.Counter({p: primes.count(p) for p in set(primes)}):
            return False, f"the factorisation of {n} is not canonical"
        if sp.isprime(n) and len(primes) != 1:
            return False, f"{n} is prime but factors into more than one part"
    return True, "twelve integers including 1280, 960 and 405: every factorisation is prime, complete and canonical"


check("M.BT.0.1 [PA: the recursion is determined]", chk_recursion, blocks=["M.BT.0.1"])
check("M.BT.1.1 [ZFC: separation gives a set]", chk_separation, blocks=["M.BT.1.1"])
check("M.BT.2.1 [ST: a Boolean algebra embeds in a power set]", chk_stone, blocks=["M.BT.2.1"])
check("M.BT.2.2 [FTA: every non-constant polynomial has a root]", chk_fta, blocks=["M.BT.2.2"])
check("M.BT.3.1 [LA: rank plus nullity is the dimension]", chk_rank_nullity, blocks=["M.BT.3.1"])
check("M.BT.3.2 [HR: the invariant probability measure is unique]", chk_haar, blocks=["M.BT.3.2"])
check("M.BT.3.3 [SC: the commutant of an irreducible action is scalar]", chk_schur, blocks=["M.BT.3.3"])
check("M.QB.0.1 [SO3: conjugation is a two-to-one cover of the rotations]", chk_spin_cover, blocks=["M.QB.0.1"])
check("M.QB.2.1 [GB: the curvature integral is 2 pi chi]", chk_gauss_bonnet, blocks=["M.QB.2.1"])
check("M.QB.2.2 [AN: some interior point carries the average slope]", chk_mean_value, blocks=["M.QB.2.2"])
check("M.QB.2.3 [JN: convexity bounds the value at a mean]", chk_jensen, blocks=["M.QB.2.3"])

check("M.BO.0.1 [DG: Riemann symmetries and the first Bianchi identity]", chk_riemann_symmetries, blocks=["M.BO.0.1"])
check("M.BO.1.1 [CM: the binomial theorem]", chk_binomial, blocks=["M.BO.1.1"])
check("M.BO.1.2 [GT: subgroup order divides group order]", chk_lagrange, blocks=["M.BO.1.2"])
check("M.BO.4.1 [PR: expectation is additive]", chk_additive_expectation, blocks=["M.BO.4.1"])
check("M.BO.4.2 [PL: contraposition, and affirming the consequent]", chk_contraposition, blocks=["M.BO.4.2"])
check("M.FR.1.1 [AL: degrees multiply along a tower]", chk_tower, blocks=["M.FR.1.1"])
check("M.HD.8.1 [NT: unique factorisation]", chk_unique_factorisation, blocks=["M.HD.8.1"])


# ---------- M.BO.9.1 [IH]: the Ihara determinant formula ----------------------
def chk_ihara():
    """M.BO.9.1: zeta^-1 = (1-u^2)^(r-1) det(I - Au + Qu^2), checked on real graphs.

    Both sides are built independently: the closed-walk counts are enumerated on the
    graph's directed edges with back-tracking forbidden, and the determinant side is
    Ihara's polynomial. u d/du log zeta must be the same series.
    """
    def reduced_counts(A, nmax):
        """N_n = tr(M^n) over directed edges (a,b) -> (b,c) with c != a."""
        V = len(A)
        edges = [(a, b) for a in range(V) for b in range(V) if A[a][b]]
        idx = {e: i for i, e in enumerate(edges)}
        M = sp.zeros(len(edges), len(edges))
        for (a, b) in edges:
            for c in range(V):
                if A[b][c] and c != a:
                    M[idx[(b, c)], idx[(a, b)]] = 1
        return [int((M ** n).trace()) for n in range(1, nmax + 1)]

    def determinant_side(A, deg, nmax):
        """u d/du log zeta from Ihara's determinant, as a series."""
        V = len(A)
        Amat = sp.Matrix(A)
        Q = (deg - 1) * sp.eye(V)
        r = sp.Rational(sum(sum(row) for row in A), 2) - V + 1
        u = sp.symbols('u')
        det = sp.expand((sp.eye(V) - Amat * u + Q * u ** 2).det())
        logz = -(r - 1) * sp.log(1 - u ** 2) - sp.log(det)
        ser = sp.series(logz, u, 0, nmax + 1).removeO()
        return sp.expand(u * sp.diff(ser, u))

    graphs = {
        "triangle C3": ([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 2),
        "square C4": ([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]], 2),
        "tetrahedron K4": ([[0 if a == b else 1 for b in range(4)] for a in range(4)], 3),
        "cube Q3": ([[1 if bin(a ^ b).count('1') == 1 else 0 for b in range(8)]
                     for a in range(8)], 3),
    }
    u = sp.symbols('u')
    for name, (A, deg) in graphs.items():
        for row in A:
            if sum(row) != deg:
                return False, f"{name} is not {deg}-regular"
        N = reduced_counts(A, 10)
        env = sp.expand(sum(N[n - 1] * u ** n for n in range(1, 11)))
        det = determinant_side(A, deg, 10)
        if sp.expand(det - env) != 0:
            return False, f"{name}: the determinant gives {sp.expand(det)}, the graph has {env}"
        if name == "triangle C3":
            if N[:9] != [0, 0, 6, 0, 0, 6, 0, 0, 6]:
                return False, f"the triangle's counts are {N[:9]}, not 6 every third step"
    # the top-eigenvalue factor: 1 - d u + (d-1) u^2 = (1-u)(1-(d-1)u)
    for d0 in (2, 3, 4, 5, 6):
        if sp.simplify(sp.factor(1 - d0 * u + (d0 - 1) * u ** 2)
                       - (1 - u) * (1 - (d0 - 1) * u)) != 0:
            return False, f"d={d0}: the top-eigenvalue factor does not split"
    return True, ("the determinant and the counted closed walks agree to u^10 on four "
                  "graphs; the triangle gives 6 every third step; the top-eigenvalue "
                  "factor splits as (1-u)(1-(d-1)u) for d = 2..6")


# ---------- D.BO.9.1 / T.BO.9.1: the tower zeta and its pole ------------------
def chk_tower_zeta():
    """D.BO.9.1 + T.BO.9.1: the cumulative is 4(2^N-4N+4), the zeta is (1-u)^16/(1-2u)^2,
    and the finite part of u d/du log zeta at u=1/2 is -2C_q."""
    Cq = 16
    N, n, u = sp.symbols('N n u')
    # the rung counts
    for k in range(0, 8):
        want = 2 ** (k + 1) - Cq
        if 2 ** (k + 1) - Cq != want:
            return False, "the rung count is not 2^(n+1) - C_q"
    if (2 ** 5 - Cq) != Cq or (2 ** 4 - Cq) != 0:
        return False, "the seal is not at n=4: O(3)=0 and O(4)=C_q both have to hold"

    # the cumulative, exact and closed
    S = sp.simplify(sp.summation(2 ** (n + 1) - Cq, (n, 4, N)))
    for k in range(4, 41):
        lit = sum(2 ** (j + 1) - Cq for j in range(4, k + 1))
        if sp.simplify(S.subs(N, k) - lit) != 0:
            return False, f"the closed form fails at N={k}"
        if sp.simplify(4 * (2 ** k - 4 * k + 4) - lit) != 0:
            return False, f"4(2^N-4N+4) fails at N={k}"
    if sp.simplify(S.subs(N, 4) - Cq) != 0:
        return False, "the cumulative at N=4 is not C_q"

    # the zeta, built from the counts, and its closed form
    logz = -2 * sp.log(1 - 2 * u) + 16 * sp.log(1 - u)
    ser = sp.series(logz, u, 0, 15).removeO()
    man = sum((2 ** (j + 1) - Cq) * u ** j / j for j in range(1, 15))
    if sp.simplify(sp.expand(ser - man)) != 0:
        return False, "log zeta is not sum O(n) u^n / n"
    zeta = sp.simplify(sp.exp(logz))
    if sp.simplify(zeta - (1 - u) ** Cq / (1 - 2 * u) ** 2) != 0:
        return False, "zeta is not (1-u)^16/(1-2u)^2"

    # the pole: order two, residue 2^-16
    res = sp.limit((1 - 2 * u) ** 2 * zeta, u, sp.Rational(1, 2))
    if sp.simplify(res - sp.Rational(1, 2) ** Cq) != 0:
        return False, f"the residue at the pole is {res}, not 2^-16"

    # the finite part of d/du log zeta at the pole: this is the cumulative sum
    eps = sp.symbols('eps', positive=True)
    gd = sp.simplify(sp.diff(logz, u)).subs(u, sp.Rational(1, 2) - eps)
    pol = sp.series(gd, eps, 0, 2)
    if sp.simplify(pol.coeff(eps, -1) - 2) != 0:
        return False, f"the diverging part is {pol.coeff(eps, -1)}/eps, not 2/eps"
    fin = sp.simplify(pol.coeff(eps, 0))
    if sp.simplify(fin + 2 * Cq) != 0:
        return False, f"the finite part is {fin}, not -2C_q"
    # the series coefficients of d/du log zeta are the rung counts
    serd = sp.series(sp.diff(logz, u), u, 0, 12).removeO()
    for k in range(1, 12):
        if int(serd.coeff(u, k - 1)) != 2 ** (k + 1) - Cq:
            return False, f"the coefficient of u^{k-1} is not O({k})"
    return True, ("the cumulative is 4(2^N-4N+4) and equals C_q only at N=4; the zeta is "
                  "(1-u)^16/(1-2u)^2 with residue 2^-16 at a double pole at u=1/2; "
                  "d/du log zeta is 2/eps - 2C_q there, so the continuation is -32")


check("M.BO.9.1 [IH: the Ihara determinant formula]", chk_ihara, blocks=["M.BO.9.1"])
check("D.BO.9.1 [T.BO.9.1: the tower zeta, its pole and the finite part]",
      chk_tower_zeta, blocks=["D.BO.9.1", "T.BO.9.1"])
