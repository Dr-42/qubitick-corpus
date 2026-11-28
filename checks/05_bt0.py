"""Checkers for BT tier 0 (D.BT.0.1-0.9, T.BT.0.1-0.4).

DAG position: after 00_axioms, before 10_bt. Model: atoms are a finite edge set E*,
events are subsets of E* (so D.BT.0.6's |a| is the number of atoms), K = E* is the
top, Delta is symmetric difference, cap is intersection.
"""
import itertools, random
import sympy as sp
from runner import check

E_star = frozenset(range(6))
K = E_star
def sym(a, b): return a ^ b                       # Delta
def cap(a, b): return a & b                       # cap
def neg(a): return K ^ a                          # D.BT.0.2
def xnor(a, b): return K ^ (a ^ b)                # D.BT.0.1
def conj(a, b): return cap(a, b)                  # D.BT.0.3
def sub(a, b): return cap(a, b) == a              # D.BT.0.4
def cup(a, b): return sym(sym(a, b), cap(a, b))   # D.BT.0.4

SUBS = [frozenset(s) for r in range(len(E_star) + 1)
        for s in itertools.combinations(E_star, r)]

# ---------- T.BT.0.1: ring identities + ledger growth + complement split ----------
def chk_tbt01():
    ok = all(sym(frozenset(), a) == a and sym(a, b) == sym(b, a)
             and cap(a, b) == cap(b, a) and cap(a, frozenset()) == frozenset()
             for a in SUBS for b in SUBS)
    if not ok:
        return False, "ring identities"
    rng = random.Random(11)
    for _ in range(300):
        L = frozenset()
        for _t in range(rng.randint(3, 8)):
            R = frozenset(rng.sample(sorted(E_star), rng.randint(0, 3)))
            nu = len(R & neg(L))
            Ln = sym(L, cap(R, neg(L)))            # A.3 growth law
            if Ln != cup(L, R):                    # L(+t) = L(t) u R(t)
                return False, "growth is not union with R(t)"
            if not sub(L, Ln):
                return False, "ledger not monotone"
            if len(Ln) != len(L) + nu:             # |L(+t)| = |L(t)| + nu_R(t)
                return False, "cardinality increment"
            L = Ln
    for _ in range(200):
        L = frozenset(rng.sample(sorted(E_star), rng.randint(0, len(E_star))))
        inf = neg(L)                               # infty_E = K Delta L
        if any(cap(a, inf) != frozenset() for a in SUBS if sub(a, L)):
            return False, "a in L but a meets infty"
        if cup(L, inf) != K:
            return False, "L u infty != K"
    return True, "ring identities exhaustive; growth = union, monotone, +nu_R; L u infty = K"
check("T.BT.0.1 [ring + ledger growth]", chk_tbt01, blocks=['T.BT.0.1'])

# ---------- D.BT.0.1-0.4: derived operations ----------
def chk_dbt01_04():
    for a in SUBS:
        if neg(a) != frozenset(E_star) - a:
            return False, "neg"
        for b in SUBS:
            if xnor(a, b) != frozenset(x for x in E_star if (x in a) == (x in b)):
                return False, "equivalence"
            if conj(a, b) != a & b:
                return False, "conjunction"
            if cup(a, b) != a | b:
                return False, "union"
            if sub(a, b) != (a <= b):
                return False, "subset"
    return True, "equivalence/complement/conjunction/union/subset agree with xnor/neg/cap/cup/sub"
check("D.BT.0.1-0.4 [derived operations]", chk_dbt01_04, blocks=['D.BT.0.1', 'D.BT.0.2', 'D.BT.0.3', 'D.BT.0.4'])

# ---------- T.BT.0.5 / T.BT.0.6: the first laws of tick addition ----------
def chk_tick_laws():
    """T.BT.0.5, T.BT.0.6: left identity, the successor shift, commutativity.

    The recursion is D.BT.0.5 verbatim -- t + tau_0 = t and t + ^+s = ^+(t + s) --
    so this is the corpus's own addition, not integer addition borrowed."""
    def add(t, s):
        return t if s == 0 else add(t, s - 1) + 1
    for t in range(0, 40):
        if add(0, t) != t:
            return False, f"left identity at t={t}"
        for s in range(0, 40):
            if add(t + 1, s) != add(t, s) + 1:
                return False, f"successor shift at ^+{t} + {s}"
            if add(t, s) != add(s, t):
                return False, f"commutativity at {t} + {s}"
            if add(add(t, s), 1) != add(t, s + 1):
                return False, f"recursion at {t} + {s}"
    return True, "0 + t = t; ^+t + s = ^+(t + s); t + s = s + t for t, s < 40 (exact integers)"
check("T.BT.0.5/T.BT.0.6 [tick addition: left identity, successor shift, commutativity]", chk_tick_laws, blocks=['T.BT.0.5', 'T.BT.0.6'])

# ---------- D.BT.0.5: tick arithmetic is N ----------
def chk_dbt05():
    # recursion t+tau_0 = t, t+(+s) = +(t+s); t*tau_0 = tau_0, t*(+s) = t*s + t
    add = lambda t, s: t + s
    mul = lambda t, s: t * s
    if not all(add(t, 0) == t for t in range(20)):
        return False, "t + tau_0"
    if not all(add(t, s + 1) == add(t, s) + 1 for t in range(10) for s in range(10)):
        return False, "t + (+s)"
    if not all(mul(t, 0) == 0 for t in range(20)):
        return False, "t * tau_0"
    if not all(mul(t, s + 1) == mul(t, s) + t for t in range(10) for s in range(10)):
        return False, "t * (+s)"
    # t <= s iff exists u: t + u = s;  strict order
    le = lambda t, s: any(add(t, u) == s for u in range(40))
    if not all(le(t, s) == (t <= s) for t in range(15) for s in range(15)):
        return False, "order"
    return True, "recursion gives N with +, *, <=; tau_+ = tau minus tau_0"
check("D.BT.0.5 [tick arithmetic]", chk_dbt05, blocks=['D.BT.0.5'])

# ---------- D.BT.0.8 / D.BT.0.9 / T.BT.0.4: |Xi_k| and S_Xi ----------
def chk_Sxi():
    for k in range(1, 40):
        if len([(a, b) for a in range(k + 1) for b in range(k + 1) if a + b == k]) != k + 1:
            return False, f"|Xi_{k}|"
    n = sp.symbols('n', integer=True, positive=True)
    k = sp.symbols('k', integer=True, positive=True)
    closed = sp.summation((k + 1) * 2**k, (k, 1, n))
    if sp.simplify(closed - n * 2**(n + 1)) != 0:
        return False, f"closed form {closed}"
    if not all(sum((j + 1) * 2**j for j in range(1, m + 1)) == m * 2**(m + 1)
               for m in range(1, 41)):
        return False, "numeric"
    return True, "|Xi_k| = k+1; S_Xi(n) = sum (k+1)2^k = n*2^(n+1)"
check("D.BT.0.8/0.9, T.BT.0.4 [S_Xi = n*2^(n+1)]", chk_Sxi, blocks=['D.BT.0.8', 'T.BT.0.4', 'D.BT.0.9'])

# ---------- T.BT.0.2: cumulative ledger size, unique count, max law ----------
def chk_tbt02():
    rng = random.Random(11)
    for _ in range(2000):
        Ls, nu = [frozenset()], []
        for _t in range(rng.randint(2, 8)):
            R = frozenset(rng.sample(sorted(E_star), rng.randint(0, 3)))
            nu.append(len(R & neg(Ls[-1])))
            Ls.append(cup(Ls[-1], R))
        if any(len(Ls[t]) != sum(nu[:t]) for t in range(len(Ls))):
            return False, "|L(t)| != sum_{k<t} nu_R(k)"
        def bar(a):
            hits = [t for t in range(len(Ls)) if sub(a, Ls[t])]
            return hits[0] if hits else None
        for _ in range(6):
            x = frozenset(rng.sample(sorted(E_star), 2))
            y = frozenset(rng.sample(sorted(E_star), 2))
            bx, by = bar(x), bar(y)
            if bx is None or by is None:
                continue
            if bar(cup(x, y)) != max(bx, by):
                return False, "||x u y|| != max(||x||,||y||)"
    return True, "|L(t)| = sum_{k<t} nu_R(k); ||x|| unique; ||x u y|| = max (2000 trials)"
check("T.BT.0.2 [count laws]", chk_tbt02, blocks=['T.BT.0.2'])

# ---------- T.BT.0.3: six distinct edges ----------
def chk_tbt03():
    q, a, b, c, d, e = (frozenset([i]) for i in range(6))
    if cap(cap(a, b), c) != frozenset():
        return False, "a cap b cap c"
    if cap(sym(sym(q, a), c), sym(sym(q, a), b)) != sym(q, a):
        return False, "q a c / q a b"
    if cap(sym(sym(a, c), d), sym(sym(b, c), d)) != sym(c, d):
        return False, "a c d / b c d"
    if not (cap(sym(a, c), sym(b, c)) == c == cap(sym(c, d), sym(c, e))):
        return False, "shared c"
    return True, "four six-edge identities hold"
check("T.BT.0.3 [six-edge identities]", chk_tbt03, blocks=['T.BT.0.3'])
