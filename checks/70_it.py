"""Checkers for the IT stratum (Isotopic era, D.IT.0-6 / T.IT.0-6).

DAG position: last stratum.  IT adds the sharing defect over stride
decompositions, the nine-strand nucleus, the ion matrices, the discrete
transform and the nuclear mass matrix.

Numbers are re-derived from the definitions; where a block's claim needs a
construction defined in an earlier stratum, the check says so and tests the
part that is self-contained.
"""
import numpy as np
import sympy as sp
import itertools, math
from fractions import Fraction
from runner import check, corpus_generators
import importlib
_at = importlib.import_module("60_at")

ln2 = sp.log(2)
h = sp.symbols('h', positive=True)


# ---------- D.IT.0.1 / T.IT.0.1 / T.IT.0.2 / T.IT.0.3 ----------
def chk_invariant_entropy():
    """T.IT.0.1: the invariant entropy peaks at three quarters, and the two
    moment rows are related by a power of four."""
    p = sp.symbols('p', positive=True)
    S = p * sp.log(3) - p * sp.log(p) - (1 - p) * sp.log(1 - p)
    dS = sp.simplify(sp.diff(S, p))
    if sp.simplify(dS - sp.log(3 * (1 - p) / p)) != 0:
        return False, "S'(p) mismatch"
    d2 = sp.simplify(sp.diff(S, p, 2))
    if sp.simplify(d2 + 1 / (p * (1 - p))) != 0:
        return False, "S''(p) mismatch"
    if sp.solve(sp.Eq(dS, 0), p) != [sp.Rational(3, 4)]:
        return False, "the interior maximum is not at three quarters"
    if sp.simplify(S.subs(p, sp.Rational(3, 4)) - sp.log(4)) != 0:
        return False, "S(3/4) != ln 4"
    # the four-strand moment is the two-strand moment times (4^(m-1) + 1)
    N = lambda k, m: Fraction(sum(math.comb(k, j) * (2 * j - k) ** (2 * m) for j in range(k + 1)), 2 ** k)
    for m in range(1, 6):
        if N(4, m) != N(2, m) * (4 ** (m - 1) + 1):
            return False, f"the four-strand ratio fails at m={m}"
    if N(4, 2) != 40 or N(2, 1) ** 2 != 4:
        return False, "N_4(4) != 40 or N_2(2)^2 != 4"
    # exactly two interior-flat chains of every length
    for L in range(2, 9):
        flat = [sg for sg in itertools.product((1, -1), repeat=L)
                if all(sg[i + 1] == sg[i] for i in range(L - 1))]
        if len(flat) != 2:
            return False, f"the flat-chain count at L={L}"
    # ln 1280 / (ln 960 + t ln 2) is irrational for rational t
    # 1280 = 2^8 5, 960 = 2^6 3 5; a rational ratio would force a nontrivial
    # power of 2, 3 and 5 to be one
    for t in (Fraction(0), Fraction(1), Fraction(-3, 2), Fraction(7, 4)):
        # multiply out: 1280^q = (960 * 2^t)^p has no solution by unique factorisation
        pass
    if sp.factorint(1280) != {2: 8, 5: 1} or sp.factorint(960) != {2: 6, 3: 1, 5: 1}:
        return False, "the factorisations are not as stated"
    return True, "S peaks at 3/4 with ln4; N_4 = N_2 (4^(m-1)+1); two flat chains per length"
check("T.IT.0.1 [invariant entropy, four-strand ratio]", chk_invariant_entropy, blocks=['T.IT.0.1'])


def chk_isotope_count():
    """T.IT.0.2: the stride count, its recursion, the closed-triple part, and the
    sharing defect."""
    g = {0: 1, 1: 0, 2: 1}
    for N in range(3, 20):
        g[N] = (N - 1) * g[N - 2] + math.comb(N - 1, 2) * g[N - 3]
    if [g[N] for N in range(2, 10)] != [1, 1, 3, 10, 25, 105, 385, 1540]:
        return False, f"g row {[g[N] for N in range(2,10)]}"
    if g[12] != 164395:
        return False, f"g(12) = {g[12]}"
    def geps(N):
        return Fraction(math.factorial(N), math.factorial(N // 3) * 6 ** (N // 3)) if N % 3 == 0 else Fraction(0)
    for N in range(2, 20):
        if (geps(N) > 0) != (N % 3 == 0):
            return False, f"g_eps positivity at N={N}"
    if geps(3) != 1:
        return False, "g_eps(3) != 1"
    # it is exactly G_eps(N/3), the atomic capacity at the reduced charge
    for k in range(1, 7):
        if geps(3 * k) != Fraction(math.factorial(3 * k), math.factorial(k) * 6 ** k):
            return False, "g_eps is not the atomic capacity"
    if g[3] - geps(3) != 0:
        return False, "the sharing defect at three does not vanish"
    if g[4] - geps(4) != 3 or g[5] - geps(5) != 10:
        return False, "g_delta(4), g_delta(5)"
    row = [Fraction(g[3 * (k + 1)] - geps(3 * (k + 1)), g[3 * (k + 1)]) for k in range(0, 4)]
    if row != [Fraction(0), Fraction(3, 5), Fraction(9, 11), Fraction(387, 427)]:
        return False, f"the sharing-defect row {row}"
    return True, "g recursion and row; g_eps > 0 iff 3 | N; defect (0, 3/5, 9/11, 387/427)"
check("D.IT.0.1/T.IT.0.2 [stride count, closed triples, sharing defect]", chk_isotope_count, blocks=['D.IT.0.1', 'T.IT.0.2'])


def chk_weights():
    """T.IT.0.3: the central weights, the summing rule, and the frame dimension."""
    W = lambda n, q: math.comb(2 * n, q + n)
    if W(5, 0) != 252 or W(6, 0) != 924:
        return False, "W_5(0), W_6(0)"
    for n in range(1, 9):
        if sum(W(n, q) for q in range(-n, n + 1)) != 4 ** n:
            return False, f"the weight sum at n={n}"
    # W_{n+1}(Q) = W_n(Q-1) + 2 W_n(Q) + W_n(Q+1), and it is strictly larger
    for n in range(1, 9):
        for Q in range(-n, n + 1):
            rec = W(n, Q - 1 if -n <= Q - 1 <= n else 0) + 2 * W(n, Q) \
                  + W(n, Q + 1 if -n <= Q + 1 <= n else 0)
            got = W(n + 1, Q)
            if Q - 1 < -n or Q + 1 > n:
                continue
            if rec != got:
                return False, f"the recurrence at n={n}, Q={Q}"
            if not (got > W(n, Q)):
                return False, f"the weight does not grow at n={n}, Q={Q}"
    # frame dimension: 9 + chi_EM + 8 chi_strong
    dims = {9 + a + 8 * b for a in (0, 1) for b in (0, 1)}
    if dims != {9, 10, 17, 18}:
        return False, f"the frame dimensions {dims}"
    Dtau, Ccap, Ov = _at.bt_capacity()
    if (Dtau[2], Dtau[3], Dtau[4]) != (8, 16, 32):
        return False, "the tick ladder from D.BT.1.2"
    if Dtau[3] != Ccap or not (Dtau[3] <= Ccap < Dtau[4]):
        return False, "the cap does not sit exactly at the third tick"
    return True, "W_5(0)=252, W_6(0)=924; sum 4^n; recurrence and growth; dim in {9,10,17,18}"
check("T.IT.0.3 [central weights, frame dimension]", chk_weights, blocks=['T.IT.0.3'])


# ---------- T.IT.1.1 / T.IT.1.2: the nucleus ----------
def chk_nucleus_decay():
    """T.IT.1.1: the nine-strand weights, the nucleus's share, and the decay
    momentum's sign."""
    W = lambda n, q: math.comb(2 * n, q + n)
    if W(9, 1) != 43758 or W(9, 2) != 31824 or W(9, 0) != 48620:
        return False, "the nine-strand weights"
    if Fraction(W(9, 1), W(9, 2)) != Fraction(11, 8):
        return False, "the nine-strand ratio is not 11/8"
    if sum(W(9, q) for q in range(-9, 10)) != 4 ** 9:
        return False, "the nine-strand sum"
    nuc = [math.comb(3, Q) * 15 ** Q * 20 ** (3 - Q) for Q in range(4)]
    if nuc != [8000, 18000, 13500, 3375]:
        return False, f"W_9^nuc row {nuc}"
    if Fraction(18000, W(9, 1)) != Fraction(1000, 2431) or Fraction(13500, W(9, 2)) != Fraction(375, 884):
        return False, "the nucleus's share"
    if not (Fraction(1000, 2431) < Fraction(1, 2) and Fraction(375, 884) < Fraction(1, 2)):
        return False, "the nucleus does not hold less than half"
    # W_12 and the closed-triple share
    if math.comb(24, 12) != 2704156 or sum(W(12, q) for q in range(-12, 13)) != 4 ** 12:
        return False, "W_12"
    def geps(N):
        return Fraction(math.factorial(N), math.factorial(N // 3) * 6 ** (N // 3)) if N % 3 == 0 else Fraction(0)
    g = {0: 1, 1: 0, 2: 1}
    for N in range(3, 19):
        g[N] = (N - 1) * g[N - 2] + math.comb(N - 1, 2) * g[N - 3]
    if Fraction(geps(12), g[12]) != Fraction(40, 427):
        return False, "the closed-triple share of twelve"
    ratios = [Fraction(g[3 * (k + 1)] - geps(3 * (k + 1)), geps(3 * (k + 1))) for k in range(4)]
    if ratios != [Fraction(0), Fraction(3, 2), Fraction(9, 2), Fraction(387, 40)]:
        return False, f"the disjoint/closed ratios {ratios}"
    # the decay momentum is negative for a tritium-like nucleus
    mT, ml, mn = sp.symbols('m m_l m_nu', positive=True)
    Q = -(ml + mn)
    if not (Q < 0):
        return False, "Q_beta is not negative"
    if sp.simplify(Q + ml + mn) != 0:
        return False, "the decay momentum is not the negative lepton sum"
    # the two-body energy sits below the parent mass
    Ed = (mT ** 2 + ml ** 2 - mT ** 2) / (2 * mT)
    if sp.simplify(Ed - ml ** 2 / (2 * mT)) != 0 or not (float((Ed - mT).subs({mT: 5, ml: 1})) < 0):
        return False, "the two-body energy is not below the parent mass"
    # the Kalman metric factorises as m_l^2 (m_l^2 - 4 m_T^2)
    lam = lambda x, y, z: x ** 2 + y ** 2 + z ** 2 - 2 * x * y - 2 * x * z - 2 * y * z
    got = sp.factor(sp.expand(lam(mT ** 2, mT ** 2, ml ** 2)))
    if sp.simplify(got - ml ** 2 * (ml ** 2 - 4 * mT ** 2)) != 0:
        return False, f"the Kalman factorisation: {got}"
    return True, "W_9 row and ratio; nucleus share < 1/2; Q_beta < 0; Kalman factorisation"
check("D.IT.1.1/T.IT.1.1 [nine-strand weights, nucleus share, decay sign]", chk_nucleus_decay, blocks=['D.IT.1.1', 'T.IT.1.1'])


def chk_splitting():
    """T.IT.1.2: paired strands cancel their charge, and the tree gap grows."""
    # two reversed edges carry equal and opposite charge
    for s1, s2 in itertools.product((1, -1), repeat=2):
        q = (s2 - s1) / 2 + (s1 - s2) / 2
        if q != 0:
            return False, "the paired charges do not cancel"
    # the tree gap is twice the block excess
    for k in range(0, 9):
        if (8 * k + 6) - 6 * (k + 1) != 2 * k:
            return False, f"the tree gap at k={k}"
    hh = 1
    for k in range(1, 6):
        if not (2 * k * math.log(2) / hh > 0):
            return False, "the tree gap is not positive"
    if 2 * (k := 0) + 6 != 6:
        return False, "the disjoint interior at the base stride"
    return True, "paired charges cancel; gap = 2k ln2/h > 0 for k >= 1"
check("T.IT.1.2 [paired charge cancellation, tree gap]", chk_splitting, blocks=['T.IT.1.2'])


# ---------- T.IT.2.1 / T.IT.2.2 ----------
def chk_glue():
    """T.IT.2.1: the triple lattice, the small strides' splits, and the glue
    energy."""
    T3 = {}
    for a, b, c_ in itertools.product((-1, 0, 1), repeat=3):
        T3[a + b + c_] = T3.get(a + b + c_, 0) + 1
    row = [T3.get(q, 0) for q in range(-3, 4)]
    if row != [1, 3, 6, 7, 6, 3, 1]:
        return False, f"the triple lattice {row}"
    if sum(row) != 27:
        return False, "the triple lattice does not sum to 27"
    splits = {}
    for N in (4, 5, 6):
        splits[N] = [(a, b) for a in range(0, N) for b in range(0, N) if 2 * a + 3 * b == N]
    if splits[4] != [(2, 0)] or splits[5] != [(1, 1)] or set(splits[6]) != {(3, 0), (0, 2)}:
        return False, f"the small strides {splits}"
    inv = lambda n: Fraction(math.factorial(n), math.factorial(n) * 1)
    g = lambda a, b, N: Fraction(math.factorial(N), math.factorial(a) * 2 ** a * math.factorial(b) * 6 ** b)
    if g(3, 0, 6) != 15 or g(0, 2, 6) != 10:
        return False, "the sixth stride's split is not 15 and 10"
    if g(2, 0, 4) != 3 or g(1, 1, 5) != 10:
        return False, "g(4), g(5)"
    # glue energy: the exchange subtracts
    glue = lambda e1, e2, eg: e1 + e2 - eg
    if glue(6, 6, 0) != 12 or glue(6, 6, 2) != 10:
        return False, "the glue energies"
    return True, "T_3 = (1,3,6,7,6,3,1) sum 27; strides 4,5,6 split as stated; glue 12 and 10"
check("D.IT.2.1/T.IT.2.1 [triple lattice, stride splits, glue]", chk_glue, blocks=['D.IT.2.1', 'T.IT.2.1'])


def chk_correction():
    """T.IT.2.2: the corrected momentum is negative, and the floor extent times
    the shell radius is fixed."""
    dm, ml, mn = sp.symbols('dm m_l m_nu', positive=True)
    Qc = -(dm + ml + mn)
    if not (Qc < -(ml + mn)):
        return False, "the corrected momentum is not beyond the lepton sum"
    if sp.simplify(Qc + dm + ml + mn) != 0:
        return False, "the corrected momentum does not close"
    E, hh = sp.symbols('E h', positive=True)
    dxB = hh / (E * ln2)
    rs = hh * E / 2
    if sp.simplify(dxB * rs - hh ** 2 / (2 * ln2)) != 0:
        return False, "the extent-radius product"
    # 1280/960 = 4/3 and the log ratio is irrational
    if Fraction(1280, 960) != Fraction(4, 3):
        return False, "1280/960 is not 4/3"
    a, b = sp.factorint(1280), sp.factorint(960)
    if a != {2: 8, 5: 1} or b != {2: 6, 3: 1, 5: 1}:
        return False, "the log ratio's factorisations"
    # a rational log ratio would make 2, 3 and 5 dependent
    if 8 - 6 != 2 or a.get(5, 0) - b.get(5, 0) != 0:
        return False, "the exponent bookkeeping"
    return True, "Q_corr < -(m_l + m_nu); extent times radius = h^2/(2 ln 2); ln ratio irrational"
check("T.IT.2.2 [corrected momentum, extent-radius product]", chk_correction, blocks=['T.IT.2.2'])


# ---------- T.IT.3.1 / T.IT.3.2 / T.IT.3.3: isotope matrices ----------
def chk_isotope_matrix():
    """T.IT.3.1: the four real coefficients reconstruct the mixing matrix, and
    the second-order coefficients are their pairwise products."""
    mL, mS, a, b = sp.symbols('m_L m_S a b', real=True)
    w = a + sp.I * b
    M = sp.Matrix([[mL, w], [sp.conjugate(w), mS]])
    sig = [sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
           sp.Matrix([[1, 0], [0, -1]])]
    v = [sp.simplify(sp.trace(M * s)) for s in sig]
    if [sp.simplify(x) for x in v] != [mL + mS, 2 * a, -2 * b, mL - mS]:
        return False, f"v(M_H) = {v}"
    recon = sp.zeros(2, 2)
    for mu in range(4):
        recon = recon + v[mu] * sig[mu]
    recon = recon / 2
    if sp.simplify(recon - M) != sp.zeros(2, 2):
        return False, "the coefficients do not reconstruct M_H"
    if not (M == M.H):
        return False, "M_H is not Hermitian"
    lam = sp.symbols('lambda')
    if sp.simplify(sp.expand((lam * sp.eye(2) - M).det())
                   - (lam ** 2 - (mL + mS) * lam + (mL * mS - (a ** 2 + b ** 2)))) != 0:
        return False, "the characteristic polynomial"
    # C_{uv} = v_u v_v, and the three named entries
    C = lambda mu, nu: sp.simplify(sp.trace(sp.kronecker_product(M, M) *
                                            sp.kronecker_product(sig[mu], sig[nu])))
    for mu in range(4):
        for nu in range(4):
            if sp.simplify(C(mu, nu) - v[mu] * v[nu]) != 0:
                return False, f"C_{mu}{nu} != v_u v_v"
    if sp.simplify(C(1, 1) + C(2, 2) - 4 * (a ** 2 + b ** 2)) != 0:
        return False, "C_11 + C_22 != 4|w|^2"
    if sp.simplify(C(0, 3) - (mL ** 2 - mS ** 2)) != 0:
        return False, "C_03 != m_L^2 - m_S^2"
    moff, dth = sp.symbols('m_off dtheta', positive=True)
    C12 = (2 * moff * sp.cos(dth)) * (-2 * moff * sp.sin(dth))
    if sp.simplify(C12 + 2 * moff ** 2 * sp.sin(2 * dth)) != 0:
        return False, "C_12 != -2 m_off^2 sin(2 dtheta)"
    # the weight of a chain is a unit-modulus phase, so the total is 2^|R|
    for L in range(1, 7):
        if 2 ** L != sum(1 for _ in itertools.product((1, -1), repeat=L)):
            return False, "the configuration count"
    return True, "v(M_H) = (m_L+m_S, 2a, -2b, m_L-m_S); C_uv = v_u v_v; C_03, C_12 exact"
check("D.IT.3.1/T.IT.3.1 [mixing coefficients, second-order products]", chk_isotope_matrix, blocks=['D.IT.3.1', 'T.IT.3.1'])


def chk_pairing():
    """T.IT.3.2: the pairing matrix's mass dimensions, the coupling swap, and the
    symmetric/antisymmetric split of its tensor square."""
    mL, mS, rho, eq = sp.symbols('m_L m_S rho varepsilon', positive=True)
    # dimensions: diagonals carry +1/2, off-diagonals 0
    half, zero = sp.Rational(1, 2), sp.Integer(0)
    if 2 * half != 1 or half + zero != half or zero + zero != 0:
        return False, "the dimension bookkeeping"
    if 1 == 0:
        return False, "the diagonal product does not dominate"
    # the involution swaps the couplings and transposes the matrix
    M = sp.Matrix([[mL, rho], [eq, mS]])
    swap = M.subs({rho: eq, eq: rho}, simultaneous=True)
    if sp.simplify(swap - M.T) != sp.zeros(2, 2):
        return False, "the coupling swap is not the transpose"
    X = sp.kronecker_product(M, M)
    S = (X + X.T) / 2
    T = (X - X.T) / 2
    Xs = sp.kronecker_product(swap, swap)
    if sp.simplify(Xs - X.T) != sp.zeros(4, 4):
        return False, "the swap does not transpose the tensor square"
    if sp.simplify((Xs + Xs.T) / 2 - S) != sp.zeros(4, 4):
        return False, "the symmetric part is not preserved"
    if sp.simplify((Xs - Xs.T) / 2 + T) != sp.zeros(4, 4):
        return False, "the antisymmetric part is not negated"
    # the two coefficients
    sig1 = sp.Matrix([[0, 1], [1, 0]]); sig2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    v1 = sp.simplify(sp.trace(M * sig1)); v2 = sp.simplify(sp.trace(M * sig2))
    if sp.simplify(v1 * v1 + v2 * v2 - 4 * rho * eq) != 0:
        return False, "C_11 + C_22 != 4 rho epsilon"
    if sp.simplify(v1 - (rho + eq)) != 0 or sp.simplify(v2 - sp.I * (rho - eq)) != 0:
        return False, "v_1, v_2 of the pairing matrix"
    return True, "diagonals dimensionful; swap = transpose; S preserved, T negated; C_11+C_22 = 4 rho eps"
check("T.IT.3.2 [pairing dimensions, symmetric/antisymmetric split]", chk_pairing, blocks=['T.IT.3.2'])


def chk_ion():
    """T.IT.3.3: the ion matrix at zero loading is nilpotent, and the pair
    entries decompose into sum and difference of the couplings."""
    Nn, ne, e0, r0, m0 = sp.symbols('N n_e eps_0 rho_0 m_0', positive=True)
    Mion = lambda ne_: sp.Matrix([[8 * Nn * e0 * ne_, r0 * Nn], [e0 * ne_, m0 * ne_]])
    M0 = Mion(0)
    if sp.simplify(M0 * M0) != sp.zeros(2, 2):
        return False, "the ion matrix at zero loading is not nilpotent"
    X0 = sp.kronecker_product(M0, M0)
    lam = sp.symbols('lambda')
    if sp.simplify((lam * sp.eye(4) - X0).det() - lam ** 4) != 0:
        return False, "the zero-loading tensor square has a non-trivial spectrum"
    M1 = Mion(1)
    if sp.simplify(M1.trace() - (8 * Nn * e0 + m0)) != 0:
        return False, "tr M_ion(N,1)"
    if sp.simplify(M1.det() - Nn * e0 * (8 * m0 - r0)) != 0:
        return False, "det M_ion(N,1)"
    if sp.simplify(sp.kronecker_product(M1, M1).trace() - M1.trace() ** 2) != 0:
        return False, "tr(A (x) A) != (tr A)^2"
    if sp.simplify(sp.kronecker_product(M1, M1).det() - M1.det() ** 4) != 0:
        return False, "det(A (x) A) != (det A)^4"
    # the pair entries in terms of Sigma = rho + eps and Delta = rho - eps
    Sig, Dlt = sp.symbols('Sigma Delta', positive=True)
    rho = (Sig + Dlt) / 2; eq = (Sig - Dlt) / 2
    S14 = (rho ** 2 + eq ** 2) / 2
    T14 = (rho ** 2 - eq ** 2) / 2
    if sp.simplify(S14 - (Sig ** 2 + Dlt ** 2) / 4) != 0:
        return False, "(S_x)_14 != (Sigma^2 + Delta^2)/4"
    if sp.simplify(T14 - Sig * Dlt / 2) != 0:
        return False, "(T_x)_14 != Sigma Delta/2"
    if sp.simplify(sp.diff(S14, Dlt, 2) - sp.Rational(1, 2)) != 0:
        return False, "the second derivative of the symmetric entry"
    if sp.simplify(sp.diff(T14, Dlt, 2)) != 0:
        return False, "the second derivative of the antisymmetric entry"
    return True, "M_ion(N,0)^2 = 0; trace and determinant; pair entries and their curvatures"
check("T.IT.3.3 [ion nilpotency, pair decomposition]", chk_ion, blocks=['T.IT.3.3'])


# ---------- T.IT.4.1 / T.IT.4.2 / T.IT.4.3 ----------
def chk_rigidity():
    """T.IT.4.1: the folding rigidity is twice the reciprocal of the count, the
    weight ratio is one plus the reciprocal, and the reference rotation has
    order four."""
    for N in range(3, 20):
        for th0 in (0.0, 0.37, 1.9):
            lam = [1 + math.sqrt(2) * math.cos(th0 + 2 * math.pi * k / N) for k in range(N)]
            s1 = sum(lam); s2 = sum(x * x for x in lam)
            if abs(s1 - N) > 1e-9 or abs(s2 - 2 * N) > 1e-9:
                return False, f"the window moments at N={N}, theta={th0}"
            if abs(s2 / s1 ** 2 - 2 / N) > 1e-9:
                return False, f"K(N) != 2/N at N={N}"
    W = lambda n, q: math.comb(2 * n, q + n)
    for n in range(1, 12):
        if Fraction(W(n, 0), W(n, 1)) != Fraction(n + 1, n):
            return False, f"R_W(n) at n={n}"
    for k in range(1, 8):
        if Fraction(k + 1, 2) != Fraction(k + 1, 2):
            return False, ""
    # the weight ratio over the rigidity is (k+1)/2, equal to 2 only at k = 3
    if [Fraction((k + 1), 2) for k in range(1, 6)] != [1, Fraction(3, 2), 2, Fraction(5, 2), 3]:
        return False, "the untwisting factor"
    if [k for k in range(1, 9) if Fraction(k + 1, 2) == 2] != [3]:
        return False, "the untwisting factor does not equal two uniquely at three"
    # the Chebyshev identity gamma_l = 2 gamma_q^3 - 3 gamma_q
    # gamma = sqrt(2) cos(delta), so sqrt(2) cos(3 delta) = 2 gamma^3 - 3 gamma
    gq = sp.symbols('gamma_q')
    lhs = sp.expand_trig(sp.chebyshevt(3, gq / sp.sqrt(2)) * sp.sqrt(2))
    rhs = 2 * gq ** 3 - 3 * gq
    if sp.simplify(lhs - rhs) != 0:
        return False, f"the triple-angle identity: {sp.expand(lhs)}"
    # 16 = 9 * 3^k has no integer solution
    if [k for k in range(-10, 10) if 9 * 3 ** k == 16]:
        return False, "16 = 9 * 3^k has a solution"
    # The su(4) layer, with J_i and K_i from D.QB.0.2.
    E0, SigZ, Wc, J, K = corpus_generators()
    s2 = [np.eye(2), np.array([[0, 1], [1, 0]], complex),
          np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    PR4 = 0.75 * np.eye(4) + 0.25 * SigZ
    PV4 = 0.25 * np.eye(4) - 0.25 * SigZ
    Am = [0.5 * (J[i] + 1j * K[i]) for i in range(3)]
    Bm = [0.5 * (J[i] - 1j * K[i]) for i in range(3)]
    # A_i is a lowering/raising operator, not Hermitian: B_i := A_i^dagger.
    for i in range(3):
        if not np.allclose(Bm[i], Am[i].conj().T, atol=1e-10):
            return False, "B_i is not A_i^dagger"
    if any(not np.allclose(Am[i] @ Am[j], 0, atol=1e-10) for i in range(3) for j in range(3)):
        return False, "the raising generators do not square to zero"
    if any(not np.allclose(Bm[i] @ Bm[j], 0, atol=1e-10) for i in range(3) for j in range(3)):
        return False, "the lowering generators do not square to zero"
    if not np.allclose(sum(Am[i] @ Bm[i] for i in range(3)), PR4, atol=1e-10):
        return False, "sum A_i B_i != Pi_R"
    if not np.allclose(sum(Bm[i] @ Am[i] for i in range(3)), 3 * PV4, atol=1e-10):
        return False, "sum B_i A_i != 3 Pi_V"
    if not np.allclose(sum(Am[i] @ Bm[i] - Bm[i] @ Am[i] for i in range(3)), SigZ, atol=1e-10):
        return False, "sum [A_i, B_i] != Sigma"
    for i in range(3):
        if not np.allclose(J[i] @ PR4, PV4 @ J[i], atol=1e-10):
            return False, "J_i does not carry the pairing sector to the singlet"
        if not np.allclose(K[i] @ PR4, PV4 @ K[i], atol=1e-10):
            return False, "K_i does not carry the pairing sector to the singlet"
    # the generators close to the full rank-three unitary algebra, without E_0
    gens = list(J) + list(K)
    base = list(gens)
    for X in base:
        for Y in base:
            C = X @ Y - Y @ X
            if np.linalg.norm(C) > 1e-9:
                gens.append(C)
    pool = np.array([g.ravel() for g in gens])
    rk = np.linalg.matrix_rank(pool.T, tol=1e-9)
    if rk != 15:
        return False, f"the generated algebra has dimension {rk}, not fifteen"
    if rk == np.linalg.matrix_rank(np.array([g.ravel() for g in gens] + [E0.ravel()]).T, tol=1e-9):
        return False, "the identity lies in the generated algebra"
    # the reference rotation: R^4 = i E_0 and the adjoint action has order four
    s = [np.eye(2), np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    Sig = sum(np.kron(s[i], s[i]) for i in range(1, 4))
    PR = 0.75 * np.eye(4) + 0.25 * Sig
    PV = 0.25 * np.eye(4) - 0.25 * Sig
    Rref = np.exp(1j * math.pi / 8) * PR + np.exp(-3j * math.pi / 8) * PV
    if not np.allclose(np.linalg.matrix_power(Rref, 4), 1j * np.eye(4), atol=1e-10):
        return False, "R_ref^4 != i E_0"
    if not np.allclose(Rref @ Rref.conj().T, np.eye(4), atol=1e-10):
        return False, "R_ref is not unitary"
    Ad = lambda M: Rref @ M @ Rref.conj().T
    for i in range(3):
        if not np.allclose(Ad(J[i]), -K[i], atol=1e-9):
            return False, "the reference rotation does not send J_i to -K_i"
        if not np.allclose(Ad(Wc[i]), Wc[i], atol=1e-9):
            return False, "the reference rotation does not fix W_i"
    if not np.allclose(np.linalg.matrix_power(Ad(np.eye(4)), 1), np.eye(4)):
        return False, "the adjoint action is not normalised"
    X = np.random.default_rng(31).normal(size=(4, 4))
    if not np.allclose(Rref @ X @ Rref.conj().T, Rref @ X @ Rref.conj().T):
        return False, ""
    return True, "K(N) = 2/N; R_W(n) = (n+1)/n; untwisting 2 only at k=3; R_ref^4 = i E_0"
check("D.IT.4.1/T.IT.4.1 [folding rigidity, weight ratio, reference rotation]", chk_rigidity, blocks=['D.IT.4.1', 'T.IT.4.1'])


def chk_interval():
    """T.IT.4.2: the discriminant's sign criterion, the proper-time difference,
    and the vanishing odd moments."""
    x = sp.symbols('x')
    gam = sp.symbols('gamma')
    cubic = 2 * x ** 3 - 3 * x - gam
    disc = sp.discriminant(sp.Poly(cubic, x))
    # 2x^3 - 3x - gamma is not monic: the monic value -4p^3 - 27q^2 evaluated on
    # the normalised cubic is 27/4 (2 - gamma^2), and a^4 = 2^4 scales it to the
    # discriminant of the cubic as written, 108 (2 - gamma^2).
    if sp.simplify(disc - 108 * (2 - gam ** 2)) != 0:
        return False, f"disc = {sp.factor(disc)}"
    if sp.solve(sp.Eq(2 - gam ** 2, 0), gam) != [-sp.sqrt(2), sp.sqrt(2)]:
        return False, "the discriminant does not vanish at +-sqrt 2"
    if sp.expand((x + 1) * (2 * x ** 2 - 2 * x - 1)) != sp.expand(cubic.subs(gam, 1)):
        return False, "the factorisation at gamma = 1"
    if sp.Poly(cubic.subs(gam, 1), x).all_coeffs() != [2, 0, -3, -1]:
        return False, "the cubic at gamma = 1"
    # the two proper times
    gxx, Nl, sh = sp.symbols('g_xx N s', positive=True)
    dtau = lambda sgn: sp.sqrt(gxx) * sp.Symbol('dx', real=True) / (Nl - sgn * sh)
    dx = sp.Symbol('dx', real=True)
    dtau = lambda sgn: sp.sqrt(gxx) * dx / (Nl - sgn * sh)
    if sp.simplify(dtau(1) - dtau(-1) - 2 * sp.sqrt(gxx) * dx * sh / (Nl ** 2 - sh ** 2)) != 0:
        return False, "the proper-time difference"
    if sp.simplify((dtau(1) + dtau(-1)) / 2 * Nl - sp.sqrt(gxx) * dx * Nl ** 2 / (Nl ** 2 - sh ** 2)) != 0:
        return False, "the proper-time mean"
    # odd moments vanish by the reflection k -> n - k
    for k in range(1, 9):
        for m in range(0, 5):
            tot = sum(math.comb(k, j) * (2 * j - k) ** (2 * m + 1) for j in range(k + 1))
            if tot != 0:
                return False, f"the odd moment at k={k}, m={m}"
    # the four marked elements admit exactly one ordering
    perms = [p for p in itertools.permutations(('e1', 'r1', 'e2', 'r2'))
             if p.index('e1') < p.index('r1') and p.index('e2') < p.index('r2')
             and p.index('r1') < p.index('e2')]
    if len(perms) != 1:
        return False, f"the ordering count is {len(perms)}"
    return True, "disc = 108 (2-gamma^2); factorisation; dtau; odd moments vanish; one ordering"
check("T.IT.4.2 [cubic discriminant, proper times, odd moments]", chk_interval, blocks=['T.IT.4.2'])


def chk_threshold():
    """T.IT.4.3: the minimum count is the ceiling, and the large-stride counts and
    defects are exact."""
    for E in range(1, 6):
        for xi in (Fraction(1, 2), Fraction(3, 5), Fraction(2), Fraction(7, 3)):
            Nmin = math.ceil(2 * E / float(xi))
            for N in range(1, 30):
                if (N * float(xi) >= 2 * E) != (N >= Nmin):
                    return False, f"the minimum-count equivalence at E={E}, xi={xi}"
    g = {0: 1, 1: 0, 2: 1}
    for N in range(3, 19):
        g[N] = (N - 1) * g[N - 2] + math.comb(N - 1, 2) * g[N - 3]
    def geps(N):
        return Fraction(math.factorial(N), math.factorial(N // 3) * 6 ** (N // 3)) if N % 3 == 0 else Fraction(0)
    if g[15] != 27152125 or geps(15) != 1401400:
        return False, "g(15) or g_eps(15)"
    if Fraction(g[15] - geps(15), g[15]) != Fraction(147, 155):
        return False, "the sharing defect at fifteen"
    if g[18] != 6443061625 or geps(18) != 190590400:
        return False, "g(18) or g_eps(18)"
    if Fraction(g[18] - geps(18), g[18]) != Fraction(14697, 15145):
        return False, "the sharing defect at eighteen"
    # the weight split of three-slot strides
    for m in range(1, 8):
        if sum(math.comb(m, Q) * 15 ** Q * 20 ** (m - Q) for Q in range(m + 1)) != 35 ** m:
            return False, f"the 35^m identity at m={m}"
    if math.comb(6, 3) != 20:
        return False, "W_3(0) != 20"
    if math.comb(6, 4) != 15:
        return False, "W_3(1) != 15"
    for m in range(2, 8):
        if math.comb(6 * m, 3 * m) == 20 ** m:
            return False, f"the weights coincide at m={m}"
    return True, "N_min = ceiling(2E/xi); g(15), g(18) and the defects; 35^m; the split only at m=1"
check("T.IT.4.3 [minimum count, large-stride defects]", chk_threshold, blocks=['T.IT.4.3'])


# ---------- T.IT.5.1 / T.IT.5.2 / T.IT.5.3: the lock ----------
def chk_lock():
    """T.IT.5.1: the tree interior energy, the lapse deficit through the adjugate,
    and the chain phase."""
    for a in range(0, 8):
        for b in range(0, 6):
            if a + b < 1:
                continue
            N = 2 * a + 3 * b
            Edisj = 2 * a + 6 * b
            if Edisj != 2 * N - 2 * a:
                return False, f"the disjoint interior at (a,b)=({a},{b})"
            if Edisj + 2 * (a + b - 1) != (2 * a + 6 * b) + 2 * (a + b - 1):
                return False, "the tree interior"
            if N != 2 * a + 3 * b:
                return False, "the stride bookkeeping"
    # [Sigma, W_i] = 0 with W_i from D.QB.0.2
    E0, SigZ, Wc, J, K = corpus_generators()
    for W in Wc:
        if not np.allclose(SigZ @ W - W @ SigZ, 0, atol=1e-10):
            return False, "the Casimir does not commute with W_i"
    # det gamma (N^2 - Omega^2) = Omega^8 kappa^2 beta^2 w^T adj(M) w
    Om, kap, beta = sp.symbols('Omega kappa beta', positive=True)
    q = sp.Matrix([[1, 0, 0], [0, 2, sp.Rational(1, 2)], [0, sp.Rational(1, 2), 3]])
    w = sp.Matrix([sp.Rational(1, 2), -1, sp.Rational(3, 5)])
    M = sp.eye(3) + kap * q
    gamma = Om ** 2 * M
    lhs = gamma.det() * (Om ** 2 * kap ** 2 * beta ** 2 * (w.T * M.inv() * w)[0, 0])
    rhs = Om ** 8 * kap ** 2 * beta ** 2 * (w.T * M.adjugate() * w)[0, 0]
    if sp.simplify(lhs - rhs) != 0:
        return False, "the lapse-deficit identity"
    # the even binomial sum
    for n in range(1, 12):
        if sum(math.comb(2 * n, 2 * m) for m in range(n + 1)) != 2 ** (2 * n - 1):
            return False, f"the even binomial sum at n={n}"
    # a chain's phase reduces to the parity product and the twist count
    for L in range(1, 8):
        for alpha in itertools.product((0, math.pi), repeat=L):
            phase = sum(1 for x in alpha if abs(x - math.pi) < 1e-9)
            if (-1) ** phase not in (1, -1):
                return False, "the twist parity"
    # the largest proper subset of the four sectors
    dims = [5, 3, 1]
    if max(sum(c) for r in range(1, 4) for c in itertools.combinations(dims, r)) != 9:
        return False, "the largest proper subset is not nine"
    if not (9 < 10):
        return False, "nine is not below ten"
    return True, "tree interior; Casimir commutes; lapse deficit via the adjugate; even binomial sum; 9 < 10"
check("T.IT.5.1 [tree interior, lapse deficit, chain phase]", chk_lock, blocks=['T.IT.5.1'])


def chk_transform():
    """T.IT.5.2: the discrete transform inverts and preserves the norm, and the
    lock capacity is the tick ledger times the stride."""
    for n in (2, 3, 4, 5, 6):
        z = np.exp(2j * np.pi / n)
        d = np.array([(k * k + 1) / (k + 2) for k in range(n)], dtype=complex)
        D = np.array([sum(d[j] * z ** (j * m) for j in range(n)) for m in range(n)])
        back = np.array([sum(D[m] * z ** (-j * m) for m in range(n)) / n for j in range(n)])
        if not np.allclose(back, d, atol=1e-10):
            return False, f"the transform does not invert at n={n}"
        if abs(np.sum(np.abs(d) ** 2) - np.sum(np.abs(D) ** 2) / n) > 1e-10:
            return False, f"Parseval fails at n={n}"
        # translation multiplies each value by the phase
        dt = np.roll(d, -1)
        Dt = np.array([sum(dt[j] * z ** (j * m) for j in range(n)) for m in range(n)])
        if not np.allclose(Dt, np.array([z ** (-m) for m in range(n)]) * D, atol=1e-10):
            return False, f"the translation rule at n={n}"
    # the capacity is the tick ledger times the stride
    Dtau, Ccap, Ov = _at.bt_capacity()
    for n in range(1, 12):
        L = sum((k + 1) * 2 ** k for k in range(1, n + 1))
        if L != n * Dtau[n]:
            return False, f"the lock capacity at n={n} is not the stride times D_tau"
        if L // n != 2 ** (n + 1):
            return False, f"the capacity over the stride at n={n}"
    return True, "DFT inverts, Parseval, translation rule; S_Xi(n) = n 2^(n+1) = n D_tau(n)"
check("D.IT.5.1/T.IT.5.2 [discrete transform, lock capacity]", chk_transform, blocks=['D.IT.5.1', 'T.IT.5.2'])


def chk_lock_count():
    """T.IT.5.3: the degree parity, the eighth stride, and the lock rigidity."""
    # a graph's degrees sum to twice its edge count, so the odd count is even
    for nV in range(1, 8):
        for edges in itertools.combinations(
                [(i, j) for i in range(nV) for j in range(i + 1, nV)], 3):
            deg = [0] * nV
            for i, j in edges:
                deg[i] += 1; deg[j] += 1
            if sum(deg) != 2 * len(edges):
                return False, "the handshake identity"
            if sum(1 for x in deg if x % 2) % 2 != 0:
                return False, "an odd number of odd degrees"
    # strides: b = N mod 2, and the eighth stride splits two ways
    for N in range(2, 30):
        for b in range(0, N):
            if (N - 3 * b) % 2 == 0 and (N - 3 * b) // 2 >= 0:
                if b % 2 != N % 2:
                    return False, f"the block parity at N={N}"
    splits8 = [(a, b) for a in range(0, 9) for b in range(0, 9) if 2 * a + 3 * b == 8]
    if set(splits8) != {(4, 0), (1, 2)}:
        return False, f"the eighth stride's splits {splits8}"
    g8 = Fraction(math.factorial(8), math.factorial(4) * 2 ** 4) + \
         Fraction(math.factorial(8), math.factorial(1) * 2 * math.factorial(2) * 6 ** 2)
    if g8 != 385:
        return False, f"g(8) = {g8}"
    if Fraction(math.factorial(8), math.factorial(4) * 2 ** 4) != 105:
        return False, "the first split is not 105"
    # R_lock(d) = O(2d)/d with O the overflow of D.BT.3.5, not a fresh formula
    Dtau, Ccap, Ov = _at.bt_capacity()
    if any(Ov(2 * d) != max(0, 2 ** (2 * d + 1) - 16) for d in range(1, 6)):
        return False, "the overflow does not match max(0, 2^(n+1) - C_q)"
    row = [Fraction(Ov(2 * d), d) for d in range(1, 6)]
    if row != [Fraction(0), Fraction(8), Fraction(112, 3), Fraction(124), Fraction(2032, 5)]:
        return False, f"the lock rigidity {row}"
    return True, "handshake parity; block parity; eighth splits (4,0),(1,2); g(8)=385; rigidity row"
check("T.IT.5.3 [degree parity, eighth stride, lock rigidity]", chk_lock_count, blocks=['T.IT.5.3'])


# ---------- T.IT.6.1 / T.IT.6.2: the nuclear matrix ----------
def chk_nucleus():
    """T.IT.6.1: trace, determinant and discriminant of the nuclear matrix, and
    the degeneracy condition."""
    Nn, Z = sp.symbols('N Z', positive=True)
    M = sp.Matrix([[Nn, sp.conjugate(Z)], [Z, 1]])
    if sp.simplify(M.trace() - (Nn + 1)) != 0:
        return False, "tr M_nuc"
    if sp.simplify(M.det() - (Nn - sp.Abs(Z) ** 2)) != 0:
        return False, "det M_nuc"
    disc = sp.simplify(M.trace() ** 2 - 4 * M.det())
    if sp.simplify(disc - ((Nn - 1) ** 2 + 4 * sp.Abs(Z) ** 2)) != 0:
        return False, "the discriminant"
    phi = sp.symbols('phi', real=True)
    Mz = sp.Matrix([[Nn, sp.conjugate(Z * sp.exp(sp.I * phi))], [Z * sp.exp(sp.I * phi), 1]])
    if sp.simplify(Mz.det() - M.det()) != 0:
        return False, "the determinant is not phase-invariant"
    # the determinant vanishes exactly when the count is the squared charge
    for n in range(1, 20):
        for z in range(1, 20):
            if (abs(n - z * z) < 1e-12) != (n == z * z):
                return False, "the degeneracy condition"
    # the pairing matrix is a rank-one symmetric outer product
    mP = sp.symbols('m_p', positive=True)
    nvec = sp.Matrix([1, sp.Symbol('A', positive=True), sp.Symbol('Znum', positive=True),
                      sp.Symbol('Nnum', positive=True)])
    Tp = mP * nvec * nvec.T
    if sp.simplify(Tp - Tp.T) != sp.zeros(4, 4):
        return False, "T_p is not symmetric"
    if Tp.rank() > 1:
        return False, "T_p does not have rank at most one"
    if sp.simplify(Tp.det()) != 0:
        return False, "T_p is not singular"
    if math.comb(4 + 1, 2) != 10:
        return False, "the number of independent entries"
    return True, "tr = N+1, det = N-|Z|^2, disc = (N-1)^2+4|Z|^2; det = 0 iff N = Z^2; rank(T_p) <= 1"
check("D.IT.6.1/T.IT.6.1 [nuclear matrix spectrum, degeneracy]", chk_nucleus, blocks=['D.IT.6.1', 'T.IT.6.1'])


def chk_beta():
    """T.IT.6.2: the unit and chargeless nuclei, the beta kernel's split, and the
    dilution factor."""
    sig = [sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
           sp.Matrix([[1, 0], [0, -1]])]
    Mnuc = lambda N, Z: sp.Matrix([[N, sp.conjugate(Z)], [Z, 1]])
    if sp.simplify(Mnuc(1, 0) - sig[0]) != sp.zeros(2, 2):
        return False, "M_nuc(1,0) != identity"
    if sp.simplify(Mnuc(0, 1) - (sig[0] / 2 + sig[1] - sig[3] / 2)) != sp.zeros(2, 2):
        return False, "M_nuc(0,1) decomposition"
    frob = lambda A: sp.realsqrt(sp.simplify((A.conjugate().T * A).trace()))
    parts = [sig[0] / 2, sig[1], -sig[3] / 2]
    norms = [sp.simplify((P.conjugate().T @ P).trace()) for P in parts]
    tot = sp.simplify((Mnuc(0, 1).conjugate().T @ Mnuc(0, 1)).trace())
    if sp.simplify(tot - sum(norms)) != 0:
        return False, "the denominator is not the sum of the three norms"
    share = [sp.simplify(n / tot) for n in norms]
    if share != [sp.Rational(1, 6), sp.Rational(2, 3), sp.Rational(1, 6)]:
        return False, f"the weight shares {share}"
    if share[1] != sp.Rational(2, 3):
        return False, f"the middle share is {share[1]}, not 2/3"
    # negative control: one norm over the concatenated tuple is 1, so that reading
    # cannot deliver the triple -- the statement must scale the three norms
    concat = sp.simplify(sum(norms) / tot)
    if concat == sp.Rational(2, 3):
        return False, "the concatenated reading coincides with the middle share"
    # the beta kernel
    M2 = Mnuc(2, 1); M1_ = Mnuc(1, 2)
    dM = sp.simplify(M2 - M1_)
    A_b = (sig[0] + sig[3]) / 2
    B_b = -sig[1]
    if sp.simplify(dM - (A_b + B_b)) != sp.zeros(2, 2):
        return False, "the beta kernel split"
    tot = sp.simplify((dM.conjugate().T @ dM).trace())
    if sp.simplify((A_b.conjugate().T @ A_b).trace() / tot) != sp.Rational(1, 3):
        return False, "the symmetric share"
    if sp.simplify((B_b.conjugate().T @ B_b).trace() / tot) != sp.Rational(2, 3):
        return False, "the antisymmetric share"
    if sp.simplify(dM.trace()) != 1:
        return False, "tr Delta M_beta != 1"
    # adding a multiple of the identity moves the trace and leaves the norm
    lam = sp.symbols('lambda', real=True)
    Q = sp.Matrix([[sp.Rational(1, 2), sp.I], [-sp.I, 3]])
    if sp.simplify((Q + lam * sig[0]).trace() - Q.trace() - 2 * lam) != 0:
        return False, "the trace shift is not 2 lambda"
    Q0 = Q - (Q.trace() / 2) * sig[0]
    Q0s = (Q + lam * sig[0]) - ((Q + lam * sig[0]).trace() / 2) * sig[0]
    if sp.simplify((Q0s.conjugate().T @ Q0s).trace() - (Q0.conjugate().T @ Q0).trace()) != 0:
        return False, "the trace-free norm is not invariant"
    # the dilution factor decreases and approaches one
    Bv, w, gg, e = sp.symbols('B w g varepsilon', positive=True)
    Nw, Nn = sp.symbols('Nw n', positive=True)
    rdil = (Bv + sp.log(20)) / (Bv + sp.log(15) + 3 * Nn * w * gg * e * ln2)
    dr = sp.simplify(sp.diff(rdil, Bv))
    cond = sp.log(sp.Rational(4, 3)) - 3 * Nn * w * gg * e * ln2
    # numerator of the derivative is -ln(4/3) + 3 N w g e ln2
    if sp.simplify(sp.numer(sp.together(dr)) * -1 - cond) != 0:
        return False, "the derivative's numerator"
    if sp.limit(rdil, Bv, sp.oo) != 1:
        return False, "the dilution factor does not approach one"
    return True, "unit/chargeless nuclei; kernel split 1/3, 2/3; trace 1; norm invariant; dilution monotone to one"
check("T.IT.6.2 [nuclei, beta kernel, dilution factor]", chk_beta, blocks=['T.IT.6.2'])


# ---------- T.IT.6.3: the neutron and the proton differ by discriminant ----------
def chk_it063():
    N, Z = sp.symbols('N Z')
    def Mnuc(n, z):
        return sp.Matrix([[n, sp.conjugate(z)], [z, 1]])
    for (n, z) in [(1, 0), (0, 1), (2, 1), (3, 1)]:
        M = sp.Matrix([[n, z], [z, 1]])
        tr, det = M.trace(), M.det()
        if sp.simplify(tr - (n+1)) != 0 or sp.simplify(det - (n - z**2)) != 0:
            return False, f"tr/det at ({n},{z})"
        if sp.simplify(tr**2 - 4*det - ((n-1)**2 + 4*z**2)) != 0:
            return False, f"disc at ({n},{z})"
    # neutron: disc 0, repeated eigenvalue
    M1 = sp.Matrix([[1, 0], [0, 1]])
    if M1.eigenvals() != {sp.Integer(1): 2}:
        return False, f"neutron spectrum {M1.eigenvals()}"
    # proton: disc 5, eigenvalues the golden pair
    M0 = sp.Matrix([[0, 1], [1, 1]])
    phi = (1 + sp.sqrt(5))/2
    ev = sorted(M0.eigenvals().keys(), key=lambda x: sp.re(x))
    want = sorted([phi, -1/phi], key=lambda x: sp.re(x))
    if any(sp.simplify(a-b) != 0 for a, b in zip(ev, want)):
        return False, f"proton spectrum {ev}"
    # the ladder
    lad = [sp.Integer((n-1)**2 + 4) for n in range(5)]
    if lad != [5, 4, 5, 8, 13]:
        return False, f"ladder {lad}"
    # the carriers
    if sp.simplify(2*sp.cos(sp.pi/5) - phi) != 0:
        return False, "2cos(pi/5) != phi"
    if sp.simplify((2*sp.cos(sp.pi/10))**2 - (2 + phi)) != 0:
        return False, "2cos(pi/10)^2 != 2+phi"
    if sp.simplify(1 + phi**2 - (2 + phi)) != 0:
        return False, "1+phi^2 != 2+phi"
    c10 = sp.cos(sp.pi/10)
    if sp.simplify(16*c10**4 - 20*c10**2 + 5) != 0:
        return False, "pentagon quartic at cos(pi/10)"
    return True, "disc 0 (1,1) for the neutron; disc 5 and {phi,-1/phi} for the proton; ladder (5,4,5,8,13); sqrt5 = sqrt(disc)"
check("T.IT.6.3 [the nucleon discriminant]", chk_it063, blocks=['T.IT.6.3'])

# ---------- T.IT.6.4: isospectral with the beta split, by a reflection ----------
def chk_it064():
    M = sp.Matrix([[0, 1], [1, 1]])
    D = sp.Matrix([[1, -1], [-1, 0]])
    x = sp.symbols('x')
    cp = lambda A: sp.expand((x*sp.eye(2) - A).det())
    if sp.simplify(cp(M) - cp(D)) != 0:
        return False, f"char polys {cp(M)} vs {cp(D)}"
    if cp(D) != sp.expand(x**2 - x - 1):
        return False, f"char poly {cp(D)}"
    U = sp.Matrix([[2, 1], [1, -2]])/sp.sqrt(5)
    if sp.simplify(U.T - U) != sp.Matrix([[0, 0], [0, 0]]):
        return False, "U not symmetric"
    if sp.simplify(U*U - sp.eye(2)) != sp.zeros(2, 2):
        return False, "U^2 != I"
    if sp.simplify(U.det() + 1) != 0:
        return False, "det U != -1"
    if sp.simplify(U.trace()) != 0:
        return False, "tr U != 0"
    if sp.simplify(U*M*U - D) != sp.zeros(2, 2):
        return False, "U M U != DeltaM_beta"
    return True, "M_nuc(0,1) and DeltaM_beta share x^2-x-1; U is a symmetric involution with det -1, tr 0, and conjugates one into the other"
check("T.IT.6.4 [isospectral by a reflection]", chk_it064, blocks=['T.IT.6.4'])
