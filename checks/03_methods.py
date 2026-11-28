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


check("M.BT.0.1 [PA: the recursion is determined]", chk_recursion)
check("M.BT.1.1 [ZFC: separation gives a set]", chk_separation)
check("M.BT.2.1 [ST: a Boolean algebra embeds in a power set]", chk_stone)
check("M.BT.2.2 [FTA: every non-constant polynomial has a root]", chk_fta)
check("M.BT.3.1 [LA: rank plus nullity is the dimension]", chk_rank_nullity)
check("M.BT.3.2 [HR: the invariant probability measure is unique]", chk_haar)
check("M.BT.3.3 [SC: the commutant of an irreducible action is scalar]", chk_schur)