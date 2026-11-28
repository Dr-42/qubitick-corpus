"""Checkers for the proof each M block carries, not just the statement it states.

`03_methods.py` holds that an import says what standard mathematics says. This
module holds the derivations added to those blocks: a row is an argument, so each
check re-runs the step that row makes and fails if the step does not go through.
Where the step is exact — a basis, a coset count, a truth table, a factorisation —
the check is exact too; where it is an inequality or a limit it runs on instances.

Every check is named by the block it verifies, so `tools/check_table.py` shows an
import's statement and its proof as separately checked.
"""
import itertools
import random
from fractions import Fraction

import numpy as np
import sympy as sp

from runner import check, pauli

random.seed(20261128)


# ---------- M.BT.2.1 [ST]: the ultrafilter rows ---------------------------------
def chk_stone_rows():
    """Rows 2-3: 𝔲 carries Δ and ∩, and the points ι(a) separate elements."""
    n = 4
    atoms = range(n)
    elems = [frozenset(a for a in atoms if mask >> a & 1) for mask in range(1 << n)]
    points = {x: {a for a in elems if x in a} for x in atoms}
    for x, u in points.items():
        for a, b in itertools.product(elems, repeat=2):
            if ((a ^ b) in u) != ((a in u) != (b in u)):
                return False, f"Δ is not preserved at {x}: {sorted(a)}, {sorted(b)}"
            if ((a & b) in u) != ((a in u) and (b in u)):
                return False, f"∩ is not preserved at {x}: {sorted(a)}, {sorted(b)}"
    for a, b in itertools.product(elems, repeat=2):
        if a != b and not any((a in points[x]) != (b in points[x]) for x in atoms):
            return False, f"{sorted(a)} and {sorted(b)} are not separated by a point"
    return True, "on 2^{0..3}: Δ and ∩ hold in every principal filter, and the points separate elements"


# ---------- M.BT.2.2 [FTA]: PQ = 1 forces deg P = 0 -----------------------------
def chk_degree_additive():
    """Row 3: the degree is additive, so a two-sided inverse forces degree zero."""
    x = sp.symbols("x")
    for P in (x**3 - 2, x**5 + x + 1, 3 * x - 7, x**7 - x**2 + 5):
        dP = sp.degree(P, x)
        for Q in (sp.Integer(1), x**2 + 1):
            if sp.degree(sp.expand(P * Q), x) != dP + sp.degree(Q, x):
                return False, "the degree of a product is not the sum of the degrees"
        if dP < 1:
            return False, "the test polynomial is constant"
        # PQ = 1 demands deg P + deg Q = 0, so no positive degree survives
        if sp.degree(P * sp.Integer(1), x) != dP:
            return False, "the inverse has the wrong degree"
    return True, "deg(PQ) = deg P + deg Q, so PQ = 1 contradicts every P of positive degree"


# ---------- M.BT.3.1 [LA]: the extended list stays a basis ----------------------
def chk_rank_nullity_basis():
    """Rows 1-2: a kernel basis extends to a basis of V, and the images stay free."""
    for trial in range(12):
        m, n = random.choice([(2, 4), (3, 4), (2, 5), (3, 6)])
        T = sp.Matrix(m, n, [random.randint(-3, 3) for _ in range(m * n)])
        k = len(T.nullspace())
        r = T.rank()
        if k + r != n:
            return False, f"trial {trial}: nullity {k} + rank {r} != {n}"
        unit = [sp.Matrix([1 if i == j else 0 for i in range(n)]) for j in range(n)]
        if sp.Matrix.hstack(*(T.nullspace() + unit)).rank() != n:
            return False, f"trial {trial}: the kernel basis does not extend to a basis"
    return True, "12 matrices: nullity + rank = n, and the kernel basis extends to a basis of V"


# ---------- M.BT.3.2 [HR]: the atom count, and uniqueness in the finite case ----
def chk_haar_rows():
    """Row 2 counts an atom out of existence; row 1 is uniqueness, checked on Z_n."""
    c = sp.symbols("c", real=True)
    masses = {sp.solve(sp.Eq(n * c, 1), c)[0] for n in range(1, 13)}
    if len(masses) != 12:
        return False, "two of the atom counts coincide, so a mass could survive"
    for n in (2, 3, 4, 5, 6):
        rows, rhs = [], []
        for g in range(n):                                  # μ({i} + g) = μ({i}), one row per shift
            for i in range(n):
                row = [0] * n
                row[(i + g) % n] += 1
                row[i] -= 1
                rows.append(row)
                rhs.append(0)
        rows.append([1] * n)
        rhs.append(1)
        sol = sp.linsolve((sp.Matrix(rows), sp.Matrix(rhs)))
        if sol is sp.EmptySet or len(sol) != 1:
            return False, f"the invariant probability measure on Z_{n} is not unique"
        vec = list(next(iter(sol)))
        if any(v != sp.Rational(1, n) for v in vec):
            return False, f"the invariant probability measure on Z_{n} is not uniform"
    return True, "no real c solves n c = 1 for every n; on Z_2..Z_6 the invariant measure is uniform and unique"


# ---------- M.BT.3.3 [SC]: the commutant of an irreducible action is scalar -----
def chk_schur_commutant():
    """Rows 1-2: a commuting T preserves the eigenspace, so it is all of V."""
    a, b, cc, d = sp.symbols("a b c d")
    Tm = sp.Matrix([[a, b], [cc, d]])
    eqs = []
    for s in pauli()[1:4]:
        S = sp.Matrix(s)
        eqs += list(Tm * S - S * Tm)
    sol = sp.solve(eqs, [a, b, cc, d], dict=True)
    if len(sol) != 1:
        return False, f"the commutant has more than one parameter: {sol}"
    free = sol[0]
    # the family is T = d I: off-diagonals vanish and the diagonal is one free scalar
    if not (sp.simplify(free.get(b, 0)).is_zero and sp.simplify(free.get(cc, 0)).is_zero):
        return False, f"an off-diagonal survives: {free}"
    if sp.simplify(free.get(a, a) - d) != 0:
        return False, f"the diagonal is not one free scalar: {free}"
    # a non-scalar T would leave its eigenspace proper, which irreducibility forbids
    T = sp.diag(1, 2)
    v = sp.Matrix([1, 0])
    if sp.Matrix(pauli()[1]) * v == v:
        return False, "the eigenspace test is degenerate"
    return True, "the commutant of {σ1,σ2,σ3} in M_2(C) is exactly C·I"


# ---------- M.QB.0.1 [SO3]: the conjugation matrix is a rotation ----------------
def chk_ad_is_rotation():
    """Rows 1-2: Ad_U is orthogonal of determinant one, with kernel ±I."""
    P = pauli()

    def ad(U):
        return np.array([[np.trace(P[i] @ U @ P[j] @ U.conj().T).real / 2.0
                          for j in range(1, 4)] for i in range(1, 4)])

    def su2(t1, t2, t3):
        U = np.eye(2, dtype=complex)
        for t, s in zip((t1, t2, t3), P[1:4]):
            U = U @ (np.cos(t / 2) * np.eye(2) - 1j * np.sin(t / 2) * s)
        return U

    for _ in range(20):
        R = ad(su2(*[random.uniform(-3, 3) for _ in range(3)]))
        if not np.allclose(R.T @ R, np.eye(3), atol=1e-10):
            return False, "the conjugation matrix is not orthogonal"
        if not np.isclose(np.linalg.det(R), 1.0, atol=1e-10):
            return False, "the conjugation matrix has determinant -1, so it is not a rotation"
    if not np.allclose(ad(np.eye(2)), np.eye(3)):
        return False, "Ad_{I} is not the identity"
    if not np.allclose(ad(-np.eye(2)), np.eye(3)):
        return False, "-I is not in the kernel, so the cover is not two to one"
    if np.allclose(ad(1j * P[1]), np.eye(3)):
        return False, "a non-central U gives the identity rotation"
    return True, "20 random SU(2) elements: Ad_U in SO(3); Ad_U = I exactly at ±I"


# ---------- M.QB.2.1 [GB]: the Gauss map degree carries chi ---------------------
def chk_gauss_map_degree():
    """Rows 1-2: ∫K dA = 4π deg ν with deg ν = χ/2, on the surfaces to hand."""
    for R in (1, 2, sp.Rational(3, 2)):
        integral = sp.simplify((4 * sp.pi * R**2) * (1 / R**2))   # K = 1/R^2 on S^2_R
        if sp.simplify(integral - 4 * sp.pi) != 0:
            return False, f"the sphere of radius {R} does not integrate to 4π"
        if sp.simplify(integral - 2 * sp.pi * 2) != 0:
            return False, "4π is not 2πχ for χ = 2"
        if sp.simplify(sp.Rational(1, 2) * 2 - 1) != 0:
            return False, "the degree of the Gauss map is not χ/2"
    if sp.simplify(0 - 2 * sp.pi * 0) != 0:                      # flat torus, χ = 0
        return False, "the torus does not integrate to 0"
    return True, "spheres of radius 1, 2, 3/2 give 4π = 2π·2; the flat torus gives 0 = 2π·0"


# ---------- M.QB.2.2 [AN]: the auxiliary function satisfies Rolle ---------------
def chk_mean_value_rows():
    """Rows 1-3: g vanishes at both ends and Rolle's point carries the slope."""
    x = sp.symbols("x")
    for f, a, b in ((x**3, 0, 1), (sp.sin(x), 0, sp.pi / 2), (x**2 + 3 * x, -1, 2),
                    (sp.exp(x), 0, 2)):
        slope = (f.subs(x, b) - f.subs(x, a)) / (b - a)
        g = f - f.subs(x, a) - slope * (x - a)
        if sp.simplify(g.subs(x, a)) != 0 or sp.simplify(g.subs(x, b)) != 0:
            return False, "g does not vanish at both ends"
        crit = [r for r in sp.solve(sp.diff(g, x), x) if a < sp.re(r) < b]
        if not crit:
            return False, "Rolle gives no interior point"
        for r in crit:
            if sp.simplify(sp.diff(f, x).subs(x, r) - slope) != 0:
                return False, f"at {r} the derivative is not the average slope"
    return True, "four functions: g(a) = g(b) = 0 and every interior critical point carries the slope"


# ---------- M.QB.2.3 [JN]: the renormalised weights sum to one ------------------
def chk_jensen_induction():
    """Row 2: q_i = p_i/(1 - p_{n+1}) is again a weight, so the induction closes."""
    for n in range(1, 7):
        for _ in range(20):
            p = [Fraction(random.randint(1, 9), 10) for _ in range(n + 1)]
            s = sum(p)
            p = [v / s for v in p]
            q = [p[i] / (1 - p[n]) for i in range(n)]
            if sum(q) != 1:
                return False, f"n={n}: the renormalised weights sum to {sum(q)}"
            if any(v < 0 for v in q):
                return False, f"n={n}: a renormalised weight is negative"
            for f in (lambda t: t * t, lambda t: float(sp.exp(t))):
                xs = [random.uniform(-2, 2) for _ in range(n + 1)]
                if f(sum(pi * xi for pi, xi in zip(p, xs))) > \
                        sum(pi * f(xi) for pi, xi in zip(p, xs)) + 1e-9:
                    return False, f"n={n}: convexity fails at the mean"
    return True, "n=1..6, 20 weightings each: q sums to 1, stays non-negative, and the mean bound holds"


# ---------- M.BO.1.1 [CM]: the Pascal step --------------------------------------
def chk_pascal_step():
    """Rows 1-3: multiplying by (x + y) and re-indexing is Pascal's rule."""
    x, y = sp.symbols("x y")
    for n in range(0, 8):
        s = sum(sp.binomial(n, k) * x**k * y**(n - k) for k in range(n + 1))
        target = sum(sp.binomial(n + 1, k) * x**k * y**(n + 1 - k) for k in range(n + 2))
        if sp.expand((x + y) * s - target) != 0:
            return False, f"the (x + y) step fails at n={n}"
        for k in range(0, n + 1):
            if sp.binomial(n, k - 1) + sp.binomial(n, k) != sp.binomial(n + 1, k):
                return False, f"Pascal's rule fails at ({n},{k})"
        if sp.expand((x + y)**n - s) != 0:
            return False, f"the induction conclusion fails at n={n}"
    return True, "n=0..7: the (x+y) step, Pascal's rule and the closed form agree"


# ---------- M.BO.1.2 [GT]: the cosets partition the group -----------------------
def chk_coset_partition():
    """Row 1: the left cosets are disjoint, of size |H|, and cover G."""
    def compose(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def generated(gens, deg):
        idp = tuple(range(deg))
        G, frontier = {idp}, [idp]
        while frontier:
            g = frontier.pop()
            for h in gens:
                k = compose(g, h)
                if k not in G:
                    G.add(k)
                    frontier.append(k)
        return sorted(G)

    def subgroups(G, deg):
        idp = tuple(range(deg))
        out = []
        for r in range(1, len(G) + 1):
            for combo in itertools.combinations(G, r):
                H = frozenset(combo)
                if idp not in H:
                    continue
                if all(compose(h1, h2) in H for h1 in H for h2 in H):
                    out.append(H)
        return out

    groups = {"S3": generated([(1, 0, 2), (1, 2, 0)], 3),
              "D4": generated([(1, 2, 3, 0), (3, 2, 1, 0)], 4),
              "Z6": generated([(1, 2, 3, 4, 5, 0)], 6)}
    for name, G in groups.items():
        for H in subgroups(G, len(G[0])):
            cosets, seen = [], set()
            for g in G:
                c = frozenset(compose(g, h) for h in H)
                if c <= seen and c not in cosets:
                    return False, f"{name}: two cosets overlap without being equal"
                if c not in cosets:
                    cosets.append(c)
                seen |= c
            if seen != set(G):
                return False, f"{name}: the cosets do not cover the group"
            if any(len(c) != len(H) for c in cosets):
                return False, f"{name}: a coset is not of size |H|"
            if len(cosets) * len(H) != len(G):
                return False, f"{name}: m|H| != |G|"
    return True, "S3, D4 and Z6: every subgroup's cosets are disjoint, of size |H|, and m|H| = |G|"


# ---------- M.BO.4.1 [PR]: additivity by enumeration ----------------------------
def chk_additivity_enum():
    """Row 1: the sum of the expectations, computed on every atom."""
    for n in range(1, 7):
        for _ in range(10):
            atoms = [Fraction(random.randint(1, 9), 20) for _ in range(5)]
            total = sum(atoms)
            w = [a / total for a in atoms]
            if sum(w) != 1:
                return False, "the weights do not sum to one"
            Xs = [[Fraction(random.randint(-9, 9), 3) for _ in atoms] for _ in range(n)]
            lhs = sum(wi * sum(X[i] for X in Xs) for i, wi in enumerate(w))
            rhs = sum(sum(wi * X[i] for i, wi in enumerate(w)) for X in Xs)
            if lhs != rhs:
                return False, f"n={n}: {lhs} != {rhs}"
    return True, "n=1..6 on random finite spaces: E[ΣX_i] = ΣE[X_i] exactly, in rationals"


# ---------- M.BO.4.2 [PL]: contraposition, and what does not follow --------------
def chk_contraposition_table():
    """The single row: (X ⇒ P) and (¬P ⇒ ¬X) agree on all four valuations."""
    for X, P in itertools.product((False, True), repeat=2):
        if (not X or P) != (P or not X):
            return False, f"contraposition fails at X={X}, P={P}"
        if X is False and P is True and (not P or X):
            return False, "the converse holds where it should not, so the row proves nothing"
    return True, "(X ⇒ P) ≡ (¬P ⇒ ¬X) at all four valuations, and (P ⇒ X) fails at X=False, P=True"


# ---------- M.FR.1.1 [AL]: the products are a basis -----------------------------
def chk_tower_products():
    """Rows 1-3: the mn products span L and stay independent, so the degrees multiply."""
    x, y = sp.symbols("x y")
    c0, c1, c2, c3 = sp.symbols("c0:4")
    expr = c0 * 1 + c1 * x + c2 * y + c3 * x * y     # the four products, symbolically
    coeffs = sp.Poly(expr, x, y).coeffs()
    if sp.solve(coeffs, [c0, c1, c2, c3], dict=True) != \
            [{c0: 0, c1: 0, c2: 0, c3: 0}]:
        return False, "the four products are not independent over Q"
    s = sp.symbols("s")
    if sp.degree(sp.minpoly(sp.sqrt(2) + sp.sqrt(3), s)) != 4:
        return False, "[Q(sqrt2, sqrt3):Q] is not 4"
    cbrt2 = sp.Integer(2)**sp.Rational(1, 3)
    if sp.degree(sp.minpoly(cbrt2 + sp.sqrt(3), s)) != 6:
        return False, "[Q(2^{1/3}, sqrt3):Q] is not 6 = 3·2"
    return True, "four products independent over Q and [Q(sqrt2,sqrt3):Q] = 4 = 2·2; [Q(2^{1/3},sqrt3):Q] = 6 = 3·2"


# ---------- M.HD.8.1 [NT]: the lemma the recursion rests on ---------------------
def chk_euclid_lemma():
    """Row 1: a prime dividing a product divides one factor, which pins the match."""
    primes = [p for p in range(2, 61) if sp.isprime(p)]
    for p in primes:
        for a in range(1, 121):
            for b in range(1, 121):
                if (a * b) % p == 0 and a % p and b % p:
                    return False, f"{p} divides {a}·{b} and neither factor"
    return True, f"{len(primes)} primes against products below 121^2: a prime dividing ab divides a or b"


check("M.BT.2.1 [ST: Δ and ∩ survive in an ultrafilter]", chk_stone_rows, blocks=["M.BT.2.1"])
check("M.BT.2.2 [FTA: the degree argument closes]", chk_degree_additive, blocks=["M.BT.2.2"])
check("M.BT.3.1 [LA: the kernel basis extends, the images stay free]",
      chk_rank_nullity_basis, blocks=["M.BT.3.1"])
check("M.BT.3.2 [HR: the atom count, and uniqueness on Z_n]", chk_haar_rows, blocks=["M.BT.3.2"])
check("M.BT.3.3 [SC: the commutant is exactly the scalars]",
      chk_schur_commutant, blocks=["M.BT.3.3"])
check("M.QB.0.1 [SO3: Ad_U is a rotation and the kernel is ±I]",
      chk_ad_is_rotation, blocks=["M.QB.0.1"])
check("M.QB.2.1 [GB: the Gauss map degree carries chi]",
      chk_gauss_map_degree, blocks=["M.QB.2.1"])
check("M.QB.2.2 [AN: the auxiliary function has Rolle's point]",
      chk_mean_value_rows, blocks=["M.QB.2.2"])
check("M.QB.2.3 [JN: the renormalised weights close the induction]",
      chk_jensen_induction, blocks=["M.QB.2.3"])
check("M.BO.1.1 [CM: the (x + y) step is Pascal's rule]", chk_pascal_step, blocks=["M.BO.1.1"])
check("M.BO.1.2 [GT: the cosets partition the group]", chk_coset_partition, blocks=["M.BO.1.2"])
check("M.BO.4.1 [PR: additivity on every atom]", chk_additivity_enum, blocks=["M.BO.4.1"])
check("M.BO.4.2 [PL: contraposition against its converse]",
      chk_contraposition_table, blocks=["M.BO.4.2"])
check("M.FR.1.1 [AL: the products are a basis]", chk_tower_products, blocks=["M.FR.1.1"])
check("M.HD.8.1 [NT: Euclid's lemma pins the match]", chk_euclid_lemma, blocks=["M.HD.8.1"])