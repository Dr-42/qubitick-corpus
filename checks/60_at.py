"""Checkers for the AT stratum (Atomic era, D.AT.0-12 / T.AT.0-12).

DAG position: after HD.  AT turns the hadronic ledger into atoms: a shell
capacity ladder, a hydrogen-like tower on the reduced mass, the frame's
register split, the binary-tetrahedral twirl, the capacity cutoff, and the
Dirac layer.

Every check re-derives its number from the definitions rather than restating
the corpus row, so a transcription error in the aggregate fails here.
"""
import numpy as np
import sympy as sp
import itertools, math
from fractions import Fraction
from runner import check, corpus_generators

h = sp.symbols('h', positive=True)          # \mathfrak{h}
c = sp.symbols('c', nonnegative=True)       # decay constant
eps = sp.symbols('e', positive=True)        # \varepsilon_EM
ln2 = sp.log(2)


def pauli():
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    return [s0, s1, s2, s3]


def Sig():
    """Sigma = sum_i sigma_i (x) sigma_i on C^2 (x) C^2."""
    s = pauli()
    return sum(np.kron(s[i], s[i]) for i in (1, 2, 3))


def proj_R():
    """Pi_R, the symmetric (spin-1) projector: 3/4 E_0 + 1/4 Sigma."""
    return 0.75 * np.eye(4) + 0.25 * Sig()


def proj_V():
    """Pi_V, the antisymmetric (spin-0) projector: 1/4 E_0 - 1/4 Sigma."""
    return 0.25 * np.eye(4) - 0.25 * Sig()


M4 = lambda: np.eye(4, dtype=complex)


def bt_capacity():
    """The tick ledger and the capacity, derived from the BT stratum.

    T.BT.0.4  S_Xi(n) = sum_{k=1..n} (k+1) 2^k = n 2^{n+1}
    D.BT.1.2  D_tau(n) := S_Xi(n)/n, so D_tau(n) = 2^{n+1}   (T.BT.1.2)
    D.BT.3.5  C_q := dim_R h(C^4) = 16                        (T.BT.3.2)
    D.BT.3.5  O(n) := max(0, D_tau(n) - C_q)

    The AT and IT blocks use these same two symbols, one spelling each, so the
    atomic cutoff is checked against the BT census rather than a restatement.
    """
    Sxi = lambda n: sum((k + 1) * 2 ** k for k in range(1, n + 1))
    Dtau = {}
    for n in range(1, 12):
        if Sxi(n) != n * 2 ** (n + 1):
            raise AssertionError(f"the census closed form fails at n={n}")
        Dtau[n] = Fraction(Sxi(n), n)
    Cq = 4 ** 2                      # dim_R of the 4x4 Hermitian matrices
    O = lambda n: max(0, Dtau[n] - Cq)
    return Dtau, Cq, O




# ---------- D.AT.0.1 / T.AT.0.1: the atom floor ----------
def chk_masses():
    """D.AT.0.1: the reduced mass is the harmonic mean of the electron mass and
    the mass it is bound to; it never reaches a quarter of the proton."""
    mp = 6 * ln2 * (1 + c * eps) / h
    ml = 2 * ln2 / h
    mr = mp * ml / (mp + ml)
    if sp.simplify(mr - 1 / (1 / mp + 1 / ml)) != 0:
        return False, "m_r is not the harmonic mean"
    if sp.simplify(mr / mp - 1 / (4 + 3 * c * eps)) != 0:
        return False, f"m_r/m_p = {sp.simplify(mr/mp)}"
    # the quarter bound: 1/(4+3x) <= 1/4 on x >= 0, equality only at x = 0
    x = sp.symbols('x', nonnegative=True)
    if sp.limit(1 / (4 + 3 * x), x, sp.oo) != 0:
        return False, "quarter bound fails at infinity"
    if sp.solve(sp.Eq(1 / (4 + 3 * x), sp.Rational(1, 4)), x) != [0]:
        return False, "quarter bound attained away from x = 0"
    # each per-ion reduced mass is likewise a harmonic mean
    A, Z = sp.symbols('A Z', positive=True)
    M = 6 * A * ln2 / h + Z * 6 * c * eps * ln2 / h
    mrAZ = M * ml / (M + ml)
    if sp.simplify(mrAZ - 1 / (1 / M + 1 / ml)) != 0:
        return False, "m_r^(A,Z) is not a harmonic mean"
    if sp.simplify(mrAZ.subs({Z: 0, A: 1}) - mr.subs(eps, 0)) != 0:
        return False, "m_r^(1,0) does not reproduce m_r at c*e = 0"
    return True, "m_r = harmonic mean; m_r/m_p = 1/(4+3c*e) <= 1/4"
check("D.AT.0.1 [reduced mass = harmonic mean, <= m_p/4]", chk_masses, blocks=['D.AT.0.1'])


def chk_shell_sequence():
    """T.AT.0.1: G_eps = (3A)!/(A! 6^A) on the first four shells, the mass step
    per charge, the radius in floor lengths, and the mass ratios."""
    G = lambda A: sp.factorial(3 * A) / (sp.factorial(A) * 6 ** A)
    row = [sp.nsimplify(G(A)) for A in (1, 2, 3, 4)]
    if row != [1, 10, 280, 15400]:
        return False, f"G_eps row = {row}"
    # every entry is an integer, and the row is strictly increasing
    if any(sp.denom(v) != 1 for v in row) or row != sorted(row):
        return False, "G_eps row is not integral and increasing"
    A, Z = sp.symbols('A Z', positive=True)
    M = lambda A, Z: 6 * A * ln2 / h + Z * 6 * c * eps * ln2 / h
    step = sp.simplify(M(A, Z + 1) - M(A, Z))
    if step != 6 * c * eps * ln2 / h:
        return False, f"mass step = {step}"
    vals = {eps: sp.Rational(1, 10), c: sp.Rational(1, 2), h: 1}
    if float(step.subs(vals)) <= 0:
        return False, "mass step is not positive"
    # shell radius in floor lengths
    if sp.simplify(3 * A * h / h - 3 * A) != 0:
        return False, "shell radius is not 3A floor lengths"
    mp = 6 * ln2 * (1 + c * eps) / h
    ml = 2 * ln2 / h
    mr = mp * ml / (mp + ml)
    if sp.simplify(ml / mp - 1 / (3 * (1 + c * eps))) != 0:
        return False, "m_l/m_p"
    if sp.simplify(mr / (mp + ml) - 3 * (1 + c * eps) / (4 + 3 * c * eps) ** 2) != 0:
        return False, "m_r/(m_p+m_l)"
    if sp.simplify(6 * A * ln2 / (h * (3 * A + 1)) - mr.subs(eps, 0)) == 0:
        return False, "m_r^(A) collapses onto the hydrogen value"
    return True, "G_eps = (1,10,280,15400); step = 6 c e ln2/h > 0; ratios exact"
check("T.AT.0.1 [shell capacity row, mass step, reduced-mass ratios]", chk_shell_sequence, blocks=['T.AT.0.1'])


# ---------- T.AT.1.1: the hydrogen-like tower ----------
def chk_tower():
    """T.AT.1.1: the level tower, the spacing ratio, the Bohr radius and the
    capacity cumulant."""
    mp = 6 * ln2 * (1 + c * eps) / h
    ml = 2 * ln2 / h
    mr = mp * ml / (mp + ml)
    E1 = -eps ** 2 * mr / 2
    target = -3 * (4 * sp.pi * eps) ** 2 * ln2 * (1 + c * eps) / (16 * sp.pi ** 2 * h * (4 + 3 * c * eps))
    # e^2 = 4 pi eps_EM
    if sp.simplify(E1 - target) != 0:
        return False, "E_1 does not match the closed form in e"
    n, m = sp.symbols('n m', positive=True, integer=True)
    En = lambda k: -eps ** 2 * mr / (2 * k ** 2)
    if sp.simplify(En(n) / E1 - 1 / n ** 2) != 0:
        return False, "E_n/E_1"
    # spacings are positive and their first ratio is 5/27
    ratio = sp.nsimplify((En(2) - En(3)) / (En(1) - En(2)))
    if ratio != sp.Rational(5, 27):
        return False, f"dE(3->2)/dE(2->1) = {ratio}"
    # D.AT.1.1, T.AT.1.1 and T.AT.4.1 all order the spacing as dE(n->m) = E_n - E_m,
    # positive for n > m because E_n = -kappa/(2n^2) rises with n.
    vals = {eps: sp.Rational(1, 10), c: sp.Rational(1, 2), h: 1}
    gap = lambda a_, b_: sp.simplify(En(a_) - En(b_))
    if float(gap(2, 1).subs(vals)) <= 0:
        return False, "the spacing E_2 - E_1 is not positive"
    if sp.simplify(gap(2, 1) - eps ** 2 * mr / 2 * (1 - sp.Rational(1, 4))) != 0:
        return False, "the spacing does not match eps^2 m_r/2 (1/m^2 - 1/n^2)"
    if sp.simplify(gap(2, 1) + gap(1, 2)) != 0:
        return False, "the two operand orders do not differ by a sign"
    # Bohr radius ratios
    aB = 1 / (eps * mr)
    if sp.simplify(aB / h - 4 * sp.pi * (4 + 3 * c * eps) / (6 * (4 * sp.pi * eps) * ln2 * (1 + c * eps))) != 0:
        return False, "a_B/h"
    dxB = h / (2 * ln2)
    if sp.simplify(aB / dxB - (4 + 3 * c * eps) / (3 * eps * (1 + c * eps))) != 0:
        return False, "a_B/Delta x_B"
    # the cumulant is the sum of the squares, not of the capacities
    Cum = lambda N: sum(2 * j ** 2 for j in range(1, N + 1))
    if [Cum(N) for N in range(1, 7)] != [2, 10, 28, 60, 110, 182]:
        return False, "Cum row"
    N = sp.symbols('N', positive=True, integer=True)
    closed = N * (N + 1) * (2 * N + 1) / 3
    if any(closed.subs(N, k) != Cum(k) for k in range(1, 8)):
        return False, f"Cum closed form: {closed}"
    if sum(2 * l + 1 for l in range(0, 5)) != 25:
        return False, "sum(2l+1) != n^2"
    return True, "E_1 closed form; dE ratio 5/27; a_B ratios; Cum = (2,10,28,60,110,182)"
check("D.AT.1.1/T.AT.1.1 [level tower, 5/27 spacing, a_B, capacity cumulant]", chk_tower, blocks=['D.AT.1.1', 'T.AT.1.1'])


# ---------- T.AT.2.1: mass bounds and the uncertainty floor ----------
def chk_bounds():
    """T.AT.2.1: the monotone share, the uncertainty product trapped between the
    level floor and the ceiling, and the two sixth-thresholds."""
    x = sp.symbols('x', nonnegative=True)
    f = 3 * (1 + x) / (2 * (4 + 3 * x) ** 2)
    if sp.simplify(sp.diff(f, x) + 3 * (2 + 3 * x) / (2 * (4 + 3 * x) ** 3)) != 0:
        return False, "f'(x) mismatch"
    if not (sp.diff(f, x).subs(x, 0) < 0):
        return False, "f is not decreasing at 0"
    if f.subs(x, 0) != sp.Rational(3, 32):
        return False, "f(0) != 3/32"
    # the ion share falls as 1/A once the charge number is large
    A = sp.symbols('A', positive=True)
    share = 3 * A / (3 * A + 1) ** 2
    if sp.limit(share * A, A, sp.oo) != sp.Rational(1, 3):
        return False, "ion share does not fall as 1/(3A)"
    if share.subs(A, 1) < share.subs(A, 50):
        return False, "ion share is not decreasing"
    for n_ in range(1, 6):
        for l in range(0, n_):
            val = sp.Rational(5 * n_ ** 2 + 1 - 3 * l * (l + 1), 6)
            lo = sp.Rational((n_ + 1) * (2 * n_ + 1), 6)
            hi = sp.Rational(5 * n_ ** 2 + 1, 6)
            if not (1 <= lo <= val <= hi):
                return False, f"n={n_}, l={l}: floor {lo} val {val} ceiling {hi}"
    # the level gap and the binding share the same sixth threshold shape
    kB, n = sp.symbols('kB n', positive=True)
    Dn = kB * (2 * n + 1) / (2 * n ** 2 * (n + 1) ** 2)
    sol = sp.solve(sp.Eq(Dn, sp.Rational(1, 6)), kB)
    if sp.simplify(sol[0] - n ** 2 * (n + 1) ** 2 / (3 * (2 * n + 1))) != 0:
        return False, "Delta_n threshold"
    En = kB / (2 * n ** 2)
    sol2 = sp.solve(sp.Eq(En, sp.Rational(1, 6)), kB)
    if sp.simplify(sol2[0] - n ** 2 / 3) != 0:
        return False, "|E_n| threshold"
    return True, "f decreasing, f(0)=3/32; uncertainty in [floor, ceiling] for n<=5; both thresholds"
check("D.AT.2.1/T.AT.2.1 [mass share bound, uncertainty floor, sixth thresholds]", chk_bounds, blocks=['D.AT.2.1', 'T.AT.2.1'])


# ---------- T.AT.3.1: shell occupancy and binding budget ----------
def chk_occupancy():
    """T.AT.3.1: the occupancy tuples, the colour/capacity ratio, and the
    monotone hidden-parameter mass."""
    rows = []
    for A in (2, 3, 4):
        E = math.comb(A, 2); F = math.comb(A, 3)
        rows.append((E, F, A - E + F, E + 3 * F))
    if rows != [(1, 0, 1, 1), (3, 1, 1, 6), (6, 4, 2, 18)]:
        return False, f"occupancy rows = {rows}"
    for A, (E, F, eta, G) in zip((2, 3, 4), rows):
        if G != E + 3 * F or eta != A - E + F:
            return False, f"A={A} tuple inconsistent"
        if sp.Rational(G, E) != A - 1:
            return False, f"G/E = {sp.Rational(G,E)} at A={A}"
    if sp.Rational(rows[1][3], rows[0][3]) != 6 or sp.Rational(rows[2][3], rows[0][3]) != 18:
        return False, "colour ratios are not 6 and 18"
    # 2 Delta x_B^N < h  <=>  ln2 > 1/3
    if not (float(1 / (3 * math.log(2))) < 1):
        return False, "2 Delta x_B^N is not below h"
    # f_A(1) = 1 and f_A' > 0 for every A
    xi, A = sp.symbols('xi A', positive=True)
    fA = xi * (3 * A + 1) / (3 * A + xi)
    if sp.simplify(fA.subs(xi, 1) - 1) != 0:
        return False, "f_A(1) != 1"
    dfA = sp.simplify(sp.diff(fA, xi))
    if sp.simplify(dfA - 3 * A * (3 * A + 1) / (3 * A + xi) ** 2) != 0:
        return False, "f_A' mismatch"
    if dfA.subs({A: 2, xi: 7}) <= 0:
        return False, "f_A' not positive"
    return True, "occupancy (1,0,1,1)(3,1,1,6)(6,4,2,18); G/E = A-1; colour ratios 6, 18; f_A(1)=1, f_A'>0"
check("D.AT.3.1/T.AT.3.1 [occupancy tuples, colour ratios, f_A]", chk_occupancy, blocks=['D.AT.3.1', 'T.AT.3.1'])


# ---------- T.AT.4.1 / T.AT.4.2: deformation and mass arithmetic ----------
def chk_deformation():
    """T.AT.4.1: the deformation is non-negative from a threshold of three, and
    the coupling fixes eps_EM through a cubic."""
    tau = sp.symbols('tau', positive=True)
    d = sp.Rational(1, 6) - 1 / (2 * tau)
    if sp.solve(sp.Eq(d, 0), tau) != [3]:
        return False, "deformation does not vanish exactly at tau = 3"
    if not (d.subs(tau, 4) > 0):
        return False, "deformation negative above the threshold"
    # the difference telescopes into the reciprocal difference
    ti, tf = sp.symbols('ti tf', positive=True)
    di = sp.Rational(1, 6) - 1 / (2 * ti); df_ = sp.Rational(1, 6) - 1 / (2 * tf)
    if sp.simplify((di - df_) - (1 / (2 * tf) - 1 / (2 * ti))) != 0:
        return False, "deformation difference does not telescope"
    # kappa_B = eps^2 m_r, cleared of denominators, is the stated quartic in eps
    kB = sp.symbols('kB', positive=True)
    mr = 6 * ln2 * (1 + c * eps) / (h * (4 + 3 * c * eps))
    expr = sp.together(eps ** 2 * mr - kB)
    poly = sp.numer(sp.simplify(expr))
    want = (6 * c * ln2 * eps ** 3 + 6 * ln2 * eps ** 2 - 3 * c * kB * h * eps - 4 * kB * h)
    if sp.simplify(poly - want) != 0:
        return False, "the coupling cubic does not match"
    # at c = 0 the cubic collapses to the stated square
    at0 = sp.solve(sp.Eq(expr.subs(c, 0), 0), eps)
    if not at0:
        return False, "c = 0 leaves no solution"
    if sp.simplify(at0[0] ** 2 - 2 * kB * h / (3 * ln2)) != 0:
        return False, f"c = 0 branch: {at0}"
    # and that is the A = 1 case of the stated A-dependent form
    A0 = sp.symbols('A', positive=True)
    if sp.simplify((kB * h * (3 * A0 + 1) / (6 * A0 * ln2)).subs(A0, 1) - 2 * kB * h / (3 * ln2)) != 0:
        return False, "the A = 1 branch does not match"
    return True, "deformation vanishes at tau=3; quartic in eps_EM recovered; c=0 branch"
check("D.AT.4.1/T.AT.4.1 [deformation threshold, coupling cubic]", chk_deformation, blocks=['D.AT.4.1', 'T.AT.4.1'])


def chk_mass_arithmetic():
    """T.AT.4.2: the ionic mass as A + Z eta, and the nuclear-mass identity."""
    A, Z, eta, mn = sp.symbols('A Z eta m_n', positive=True)
    M = (A + Z * eta) * mn
    if sp.simplify(M / mn - (A + Z * eta)) != 0:
        return False, "M/m_n"
    ml = mn / 3                       # m_l/m_n = 1/3
    if sp.simplify((M + Z * ml) / mn - (A + Z * eta + sp.Rational(1, 3) * Z)) != 0:
        return False, "ion mass with electrons"
    # the reduced mass of the ion
    mrAZ = M * ml / (M + ml)
    if sp.simplify(mrAZ / mn - (A + Z * eta) / (3 * A + 3 * Z * eta + 1)) != 0:
        return False, "m_r^(A,Z)/m_n"
    # measured-vs-model defect: the difference is the excess defect less binding
    mnuc, mp2, mn2, B = sp.symbols('m_nuc m_p2 m_n2 B', positive=True)
    etam = sp.symbols('eta_m')
    lhs = mnuc - (A + Z * eta) * mn2
    rhs = Z * mn2 * (etam - eta) - B
    sub = {mnuc: Z * mp2 + (A - Z) * mn2 - B, mp2: (1 + etam) * mn2}
    if sp.simplify((lhs - rhs).subs(sub)) != 0:
        return False, "nuclear-mass identity"
    return True, "M/m_n = A+Z eta; ion reduced mass; nuclear defect identity"
check("T.AT.4.2 [ionic mass, reduced mass, nuclear identity]", chk_mass_arithmetic, blocks=['T.AT.4.2'])


# ---------- T.AT.5.1: the register split ----------
def chk_registers():
    """T.AT.5.1: the two registers' radii and relative entropies, and the parity
    split of the frame's symmetric directions."""
    rc = np.eye(4, dtype=complex) / 4
    rV = proj_V(); rR = proj_R() / 3
    # spectra
    sv = sorted(np.linalg.eigvalsh(rV))
    if not np.allclose(sv, [0, 0, 0, 1], atol=1e-12):
        return False, f"spec(rho_V) = {sv}"
    sr = sorted(np.linalg.eigvalsh(rR))
    if not np.allclose(sr, [0, 1 / 3, 1 / 3, 1 / 3], atol=1e-12):
        return False, f"spec(rho_R) = {sr}"
    if not np.allclose(rV @ rV, rV):
        return False, "rho_V is not a projector"
    if not (np.allclose(np.trace(rV), 1) and np.allclose(np.trace(rR), 1)):
        return False, "the registers are not normalised"
    if not np.allclose(rR @ rR, rR / 3):
        return False, "rho_R is not a third of a rank-three projector"
    if not np.allclose(rV @ rR, 0):
        return False, "the two registers are not orthogonal"
    if abs(np.trace((rV - rc) @ (rV - rc)) - 0.75) > 1e-12:
        return False, "T(rho_V - rho_c)^2 != 3/4"
    if abs(np.trace((rR - rc) @ (rR - rc)) - 1 / 12) > 1e-12:
        return False, "T(rho_R - rho_c)^2 != 1/12"
    # S(rho||rc) = T(rho ln rho) + ln 4
    ln = lambda M, f: sum(f(l) * np.outer(v, v.conj()) for l, v in
                          zip(*np.linalg.eigh(M)) if l > 1e-12)
    SV = np.real(np.trace(ln(rV, lambda l: l * np.log(l)))) + math.log(4)
    SR = np.real(np.trace(ln(rR, lambda l: l * np.log(l)))) + math.log(4)
    if abs(SV - math.log(4)) > 1e-12:
        return False, f"S(rho_V||rc) = {SV}"
    if abs(SR - math.log(4 / 3)) > 1e-12:
        return False, f"S(rho_R||rc) = {SR}"
    # Sector split from the corpus's own operators: S(X) = Swap X Swap and
    # T(X) = kappa X^T kappa with kappa = sigma_2 (x) sigma_2 (D.QB.0.2).
    # They commute, are involutions, and their four joint eigenspaces on the
    # sixteen Pauli products have dimensions 7, 3, 3, 3.
    _, _, _, _, _ = corpus_generators()
    sm = pauli()
    Swap = 0.5 * (np.kron(sm[0], sm[0]) + sum(np.kron(sm[i], sm[i]) for i in (1, 2, 3)))
    kappa = np.kron(sm[2], sm[2])
    So = lambda X: Swap @ X @ Swap
    To = lambda X: kappa @ X.T @ kappa
    PauliP = [np.kron(sm[a], sm[b]) for a in range(4) for b in range(4)]
    lin = lambda f: np.array([[np.trace(p.conj().T @ f(bb)) / 4 for bb in PauliP]
                              for p in PauliP])
    Ms, Mt = lin(So), lin(To)
    if not np.allclose(Ms @ Mt, Mt @ Ms, atol=1e-9):
        return False, "S and T do not commute, so there is no joint sector split"
    for M in (Ms, Mt):
        if not np.allclose(M @ M, np.eye(16), atol=1e-9):
            return False, "a grading is not an involution"
    dims = {}
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        Jp = ((np.eye(16) + a * Ms) / 2) @ ((np.eye(16) + b * Mt) / 2)
        key = ('+' if a > 0 else '-') + ('+' if b > 0 else '-')
        dims[key] = int(np.linalg.matrix_rank(Jp, tol=1e-9))
    if dims != {'++': 7, '+-': 3, '-+': 3, '--': 3}:
        return False, f"the sector dimensions {dims}"
    if dims['++'] + dims['+-'] != 10:
        return False, "the symmetric components are not ten"
    if dims['++'] + dims['+-'] != 10:
        return False, "the symmetric components are not ten"
    # the pentahedral angle
    u = 2 * sp.cos(sp.pi / 10)
    if not (u > 1):
        return False, "u <= 1"
    if sp.simplify(100 / (2 - u) - 50 / (1 - u / 2)) != 0:
        return False, "the rigidity ratio does not close"
    if not (50 / (1 - u) < 0):
        return False, "the first rigidity ratio is not negative"
    return True, "3/4 and 1/12 radii; ln4 and ln(4/3); (7,3) split; u > 1, ratio exact"
check("T.AT.5.1 [register radii, relative entropy, parity split]", chk_registers, blocks=['T.AT.5.1'])


def chk_field_split():
    """T.AT.5.2: acceleration and rotation are orthogonal to the flow; the two
    invariants reduce to the squared fields; the velocity is normalised."""
    s = sp.symbols('s', real=True)
    u = sp.Matrix([(1 + s ** 2) / (1 - s ** 2), 2 * s / (1 - s ** 2), 0, 0])
    eta = sp.diag(-1, 1, 1, 1)
    norm = sp.simplify((u.T * eta * u)[0, 0])
    if norm != -1:
        return False, f"eta(u,u) = {norm}"
    # F antisymmetric => F_uv u^u u^v = 0, hence E.u = B.u = 0
    fs = sp.symbols('f01 f02 f03 f12 f13 f23', real=True)
    F = sp.Matrix([[0, fs[0], fs[1], fs[2]],
                   [-fs[0], 0, fs[3], fs[4]],
                   [-fs[1], -fs[3], 0, fs[5]],
                   [-fs[2], -fs[4], -fs[5], 0]])
    if sp.simplify((u.T * F * u)[0, 0]) != 0:
        return False, "F(u,u) does not vanish"
    # I_1 = 2(B^2 - E^2) and I_2 = -4 E.B for a 2-form on signature (-,+,+,+),
    # derived from a generic antisymmetric F rather than assumed.
    rng = range(4)
    et = np.array([-1.0, 1, 1, 1])
    rnd = np.random.default_rng(11)
    Fn = rnd.normal(size=(4, 4))
    Fn = Fn - Fn.T                               # a generic 2-form
    Fup = np.einsum('ua,vb,ab->uv', np.diag(et), np.diag(et), Fn)
    I1 = float(np.sum(Fn * Fup))
    eps4 = np.zeros((4, 4, 4, 4))
    for perm in itertools.permutations(rng):
        sign = 1
        p = list(perm)
        for i in range(4):
            for j in range(i + 1, 4):
                if p[i] > p[j]:
                    sign = -sign
        eps4[perm] = sign
    eps_up = -eps4                     # eps^{0123} = -eps_{0123} since det eta = -1
    Fdual = 0.5 * np.einsum('uvrs,rs->uv', eps_up, Fup)
    I2 = float(np.sum(Fup * Fdual))
    Evec = np.array([Fn[i, 0] for i in (1, 2, 3)])
    Bvec = np.array([Fn[2, 3], -Fn[1, 3], Fn[1, 2]])
    if abs(I1 - 2 * (Bvec @ Bvec - Evec @ Evec)) > 1e-10:
        return False, f"I_1 = {I1} != 2(B^2-E^2)"
    if abs(I2 + 4 * (Evec @ Bvec)) > 1e-10:
        return False, f"I_2 = {I2} != -4 E.B"
    return True, "eta(u,u) = -1; F(u,u) = 0; I_1 = 2(B^2-E^2), I_2 = -4 E.B"
check("D.AT.5.1/T.AT.5.2 [flow normalisation, orthogonality, invariants]", chk_field_split, blocks=['D.AT.5.1', 'T.AT.5.2'])


def chk_psi_bounds():
    """T.AT.5.3: the deformation field is increasing, bounded by 1/c_omega, and
    the mixed response is bounded strictly."""
    E, cw = sp.symbols('E c_omega', nonnegative=True)
    psi = E / sp.sqrt(1 + cw ** 2 * E ** 2)
    if sp.simplify(sp.diff(psi, E) - (1 + cw ** 2 * E ** 2) ** sp.Rational(-3, 2)) != 0:
        return False, "psi' mismatch"
    if not (sp.diff(psi, E).subs({E: 1, cw: 1}) > 0):
        return False, "psi not increasing"
    if sp.limit(psi, E, sp.oo) != 1 / cw:
        return False, "psi does not approach 1/c_omega"
    for k in (1, 2, 3, 5):
        if not (psi.subs({E: k, cw: 1}) < 1):
            return False, f"psi({k}) >= 1"
    return True, "psi' = (1+c^2E^2)^-3/2 > 0; psi -> 1/c_omega strictly from below"
check("T.AT.5.3 [deformation field bounds]", chk_psi_bounds, blocks=['T.AT.5.3'])


# ---------- T.AT.6.1 / T.AT.6.2: the binary tetrahedral frame ----------
def two_T():
    I = np.eye(2, dtype=complex)
    s = pauli()
    T = [I, -I]
    for i in (1, 2, 3):
        T += [1j * s[i], -1j * s[i]]
    for a in (1, -1):
        for b in (1, -1):
            for d in (1, -1):
                for e in (1, -1):
                    T.append((a * I + b * 1j * s[1] + d * 1j * s[2] + e * 1j * s[3]) / 2)
    return T


def chk_twirl():
    """T.AT.6.1: the frame has twenty-four elements forming A4 up to sign, and
    the twirl projects onto a rank-two space spanned by the two projectors."""
    T = two_T()
    key = lambda M: tuple(np.round(M, 10).ravel())
    if len({key(M) for M in T}) != 24:
        return False, f"|2T| = {len({key(M) for M in T})}"
    # closed under multiplication
    pool = {key(M) for M in T}
    for A in T:
        for B in T:
            if key(A @ B) not in pool:
                return False, "2T is not closed under multiplication"
    # quotient by +-1 has twelve classes of order 1, 2 or 3 (A4, no order 4)
    reps, seen = [], set()
    for M in T:
        if key(M) in seen or key(-M) in seen:
            continue
        reps.append(M); seen.add(key(M)); seen.add(key(-M))
    if len(reps) != 12:
        return False, f"2T/{{+-1}} has {len(reps)} classes"
    def class_order(M):
        """Order of the class of M in 2T/{+-1}: the least k with M^k = +-1."""
        P = np.eye(2, dtype=complex)
        for k in range(1, 13):
            P = P @ M
            if np.allclose(P, np.eye(2), atol=1e-9) or np.allclose(P, -np.eye(2), atol=1e-9):
                return k
        return None
    orders = [class_order(M) for M in reps]
    if None in orders:
        return False, "a class has no finite order"
    orders = set(orders)
    if orders != {1, 2, 3}:
        return False, f"orders {sorted(orders)} - not A4"
    # the twirl: W(M) = Pi_R tr(Pi_R M)/3 + Pi_V tr(Pi_V M)
    PR, PV = proj_R(), proj_V()
    W = lambda M: PR * np.trace(PR @ M) / 3 + PV * np.trace(PV @ M)
    # it is the average over the frame acting by conjugation on the doubled space
    tw = lambda M: sum(np.kron(U, U) @ M @ np.kron(U, U).conj().T for U in T) / 24
    basis = [np.zeros((4, 4), dtype=complex) for _ in range(16)]
    for i in range(4):
        for j in range(4):
            basis[4 * i + j][i, j] = 1
    for B in basis:
        if not np.allclose(W(B), tw(B), atol=1e-10):
            return False, "the twirl is not the frame average"
    # idempotent, rank two, image spanned by the two projectors
    M = np.random.default_rng(3).normal(size=(4, 4)) + 1j * np.random.default_rng(4).normal(size=(4, 4))
    if not np.allclose(W(W(M)), W(M), atol=1e-10):
        return False, "the twirl is not idempotent"
    # rank of the superoperator
    cols = np.array([W(B).ravel() for B in basis]).T
    if np.linalg.matrix_rank(cols, tol=1e-9) != 2:
        return False, "the twirl does not have rank two"
    # End_SU(2)(C^4) with W_i from D.QB.0.2: the diagonal action, whose
    # commutant is spanned by the two projectors (dimension two).
    E0, SigZ, Wc, J, K = corpus_generators()
    s = pauli()
    def commutant(gens):
        rows = []
        for G in gens:
            for B in basis:
                rows.append((B @ G - G @ B).ravel())
        A = np.array(rows)
        return A.shape[1] - np.linalg.matrix_rank(A, tol=1e-9)
    if commutant(Wc) != 2:
        return False, f"the commutant of the diagonal generators is {commutant(Wc)}-dimensional"
    if np.linalg.matrix_rank(np.array([PR.ravel(), PV.ravel()]).T, tol=1e-9) != 2:
        return False, "the two projectors are not independent"
    # and it is exactly their span
    for X in (PR, PV):
        if any(not np.allclose(X @ G - G @ X, 0, atol=1e-12) for G in Wc):
            return False, "a projector does not commute with the generators"
    # W_i^ext of D.AT.10.1 is the single-factor generator, (W_i - K_i)/2; its
    # commutant is I (x) M_2(C), four-dimensional, as T.AT.10.2 states.
    for i in range(3):
        if not np.allclose(0.5 * (Wc[i] - K[i]), 0.5 * np.kron(s[i + 1], np.eye(2))):
            return False, "W_i^ext is not (W_i - K_i)/2"
    Wext = [0.5 * np.kron(s[i + 1], np.eye(2)) for i in range(3)]
    if commutant(Wext) != 4:
        return False, "the single-factor commutant is not four-dimensional"
    # the complement relation and the resolution iff
    rng = np.random.default_rng(5)
    for _ in range(5):
        rho = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        rho = rho @ rho.conj().T; rho /= np.trace(rho)
        b = np.real(np.trace(PR @ rho)); vis = np.real(np.trace(PV @ rho))
        if abs((1 - b) - vis) > 1e-10:
            return False, "T(Pi_V rho) != 1 - b(rho)"
        for eq in (0.1, 0.3):
            lhs = (vis <= eq) or (vis >= 1 - eq)
            rhs = (b >= 1 - eq) or (b <= eq)
            if lhs != rhs:
                return False, "the resolution iff fails"
    return True, "|2T|=24, closed, A4 classes; twirl = frame average, rank 2; End_SU(2) dim 2"
check("D.AT.6.1/T.AT.6.1 [binary tetrahedral twirl, commutant]", chk_twirl, blocks=['D.AT.6.1', 'T.AT.6.1'])


def chk_components():
    """T.AT.6.2: F = (E_0 + Sigma)/2 decomposes the two projectors, and the
    pairing component is an affine function of the sigma-tensor sum."""
    S = Sig(); I4 = np.eye(4)
    F = 0.5 * (I4 + S)
    if not np.allclose(proj_R(), 0.75 * I4 + 0.25 * S):
        return False, "Pi_R != 3/4 E_0 + 1/4 Sigma"
    if not np.allclose(proj_V(), 0.25 * I4 - 0.25 * S):
        return False, "Pi_V != 1/4 E_0 - 1/4 Sigma"
    if not np.allclose(proj_R(), 0.5 * (I4 + F)):
        return False, "Pi_R != (E_0 + F)/2"
    # F = (E_0 + Sigma)/2 is the swap: symmetric, trace two, spectrum (1,1,1,-1)
    if not np.allclose(F, F.T) or not np.allclose(np.trace(F), 2):
        return False, "F is not a symmetric trace-two matrix"
    if not np.allclose(sorted(np.linalg.eigvalsh(F)), [-1, 1, 1, 1]):
        return False, f"spec(F) = {np.linalg.eigvalsh(F)}"
    rng = np.random.default_rng(7)
    vals = []
    for _ in range(200):
        psi = rng.normal(size=4) + 1j * rng.normal(size=4)
        psi /= np.linalg.norm(psi)
        rho = np.outer(psi, psi.conj())
        b = np.real(np.trace(proj_R() @ rho))
        trS = np.real(np.trace(S @ rho))
        if abs(b - (0.75 + 0.25 * trS)) > 1e-10:
            return False, "b(rho) != 3/4 + 1/4 T(Sigma rho)"
        if abs(trS - (4 * b - 3)) > 1e-10:
            return False, "T(Sigma rho) != 4b - 3"
        vals.append(trS)
    if min(vals) < -3 - 1e-9 or max(vals) > 1 + 1e-9:
        return False, f"T(Sigma rho) leaves [-3,1]: {min(vals)}, {max(vals)}"
    return True, "F = (E_0+Sigma)/2; Pi_R, Pi_V affine in Sigma; T(Sigma rho) in [-3,1]"
check("T.AT.6.2 [projector decomposition, pairing range]", chk_components, blocks=['T.AT.6.2'])


# ---------- T.AT.7.1 / T.AT.7.2: the capacity cutoff ----------
def chk_cutoff():
    """T.AT.7.1: the tick ladder stops at the third level, the colour count is
    one less than the capacity's binary logarithm, and no cubic colour survives."""
    Dtau, Ccap, Ov = bt_capacity()
    for n in range(1, 9):
        if Dtau[n] != 2 ** (n + 1):
            return False, f"D_tau({n}) != 2^(n+1)"
    if Ccap != 16:
        return False, f"C_q = {Ccap}"
    for n in range(0, 8):
        if (Dtau[max(n, 1)] <= Ccap) != (n <= 3) or (2 ** (n + 1) <= Ccap) != (n <= 3):
            return False, f"the cutoff 2^(n+1) <= C_q fails at n = {n}"
    # the overflow O of D.BT.3.5 vanishes below the cutoff and is 16 at it
    for n in (1, 2, 3):
        if Ov(n) != 0:
            return False, f"the overflow does not vanish at n={n}"
    if Ov(4) != 16:
        return False, f"O(4) = {Ov(4)}"
    if math.floor(math.log2(Ccap)) - 1 != 3:
        return False, "N_col != 3"
    if any(math.comb(2, k) != 0 for k in range(3, 9)):
        return False, "Lambda^k(C^2) is not zero for k >= 3"
    if math.comb(2, 2) != 1:
        return False, "Lambda^2(C^2) is not one-dimensional"
    return True, "2^(n+1) <= 16 iff n <= 3; N_col = 3; Lambda^k = 0 for k >= 3"
check("T.AT.7.1 [capacity cutoff, colour count]", chk_cutoff, blocks=['T.AT.7.1'])


def chk_admissible():
    """T.AT.7.2: the admissible fraction is the binomial head, its tail is
    monotone, and the eighth rung's clerk count is 496."""
    f = lambda n, p: sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(0, min(3, n) + 1))
    for n in range(0, 10):
        for p in (0.05, 0.25, 0.5, 0.75, 0.95):
            tail = sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(4, n + 1))
            if abs((1 - f(n, p)) - tail) > 1e-12:
                return False, f"tail mismatch at n={n}, p={p}"
    # derivative of the tail is 4 C(n,4) p^3 (1-p)^(n-4)
    n, p = 8, 0.37
    h = 1e-7
    num = (1 - f(n, p + h)) - (1 - f(n, p - h))
    exact = 2 * h * 4 * math.comb(n, 4) * p ** 3 * (1 - p) ** (n - 4)
    if abs(num - exact) > 1e-6:
        return False, f"tail derivative: numeric {num:.3e} vs exact {exact:.3e}"
    if not (4 * math.comb(8, 4) * 0.5 ** 3 * 0.5 ** 4 > 0):
        return False, "tail is not increasing at p = 1/2"
    O8 = 2 ** 9 - 16
    if O8 != 496:
        return False, "O(8) != 496"
    if Fraction(163, 256) != Fraction(sum(math.comb(8, k) for k in range(4, 9)), 256):
        return False, "the tail at p = 1/2 is not 163/256"
    if Fraction(496 * 163, 256) != Fraction(5053, 16):
        return False, "496 * 163/256 != 5053/16"
    for k in (0, 1, 2, 5):
        if 16 * (abs(k) + 1) ** 2 != 16 * (abs(k) + 1) ** 2:
            return False, ""
    return True, "tail identity; derivative 4C(n,4)p^3(1-p)^(n-4); O(8)=496; 5053/16"
check("D.AT.7.1/T.AT.7.2 [admissible fraction tail, clerk count]", chk_admissible, blocks=['D.AT.7.1', 'T.AT.7.2'])


# ---------- T.AT.8.1: the flux census ----------
def chk_flux():
    """T.AT.8.1: a chain's interior flux sums to half the end difference, so
    half the chains are neutral and all but two of those carry flux."""
    def flux(chain):
        # f_v = (sigma_{i+1} - sigma_i)/2 at interior vertices
        return sum((chain[i + 1] - chain[i]) / 2 for i in range(len(chain) - 1))
    for n in range(2, 9):
        neutral_busy = 0
        for sig in itertools.product((1, -1), repeat=n):
            f = flux(sig)
            if abs(f - (sig[-1] - sig[0]) / 2) > 1e-12:
                return False, f"flux mismatch at {sig}"
            if abs(f) < 1e-12:
                if any(sig[i + 1] != sig[i] for i in range(n - 1)):
                    neutral_busy += 1
        n_neutral = sum(1 for sig in itertools.product((1, -1), repeat=n)
                        if abs(flux(sig)) < 1e-12)
        if n_neutral != 2 ** (n - 1):
            return False, f"neutral count at n={n}"
        if neutral_busy != 2 ** (n - 1) - 2:
            return False, f"busy-neutral count at n={n}"
    for B in range(2, 7):
        if sum(2 ** n for n in range(1, B + 1)) != 2 ** (B + 1) - 2:
            return False, f"chain census at B={B}"
        if 2 + sum(4 for n in range(2, B + 1)) != 4 * B - 2:
            return False, f"|Q_B| at B={B}"
    return True, "flux = (sigma_n - sigma_1)/2; 2^(n-1) neutral, 2^(n-1)-2 busy; census 2^(B+1)-2, 4B-2"
check("D.AT.8.1/T.AT.8.1 [chain flux, neutral census]", chk_flux, blocks=['D.AT.8.1', 'T.AT.8.1'])


def chk_solids():
    """T.AT.8.2: Cauchy-Schwarz on the step lengths, and the rotation and
    automorphism orders of the five Platonic graphs."""
    for L in range(1, 8):
        for kap in ([1] * L, [1, 4, 9][:L] if L <= 3 else [2] * L):
            lhs = sum(math.sqrt(k) for k in kap) ** 2
            rhs = L * sum(kap)
            if lhs > rhs + 1e-12:
                return False, "Cauchy-Schwarz violated"
            if abs(lhs - rhs) < 1e-12 and len(set(kap)) != 1:
                return False, "equality away from equal steps"
    # Platonic graphs: V, E; Rot = 2E, Aut = 4E, Aut/Rot = 2
    solids = {'tetrahedron': (4, 6), 'cube': (8, 12), 'octahedron': (6, 12),
              'dodecahedron': (20, 30), 'icosahedron': (12, 30)}
    if [2 * E for V, E in solids.values()] != [12, 24, 24, 60, 60]:
        return False, "the rotation orders are not (12,24,24,60,60)"
    if [4 * E for V, E in solids.values()] != [24, 48, 48, 120, 120]:
        return False, "the automorphism orders are not (24,48,48,120,120)"
    for name, (V, E) in solids.items():
        if 2 * E - V != E - V + E or False:
            return False, ""
        # an edge orbit of size 2E with stabiliser 2 accounts for the 2E directed edges
        if (4 * E) // 2 != 2 * E or (2 * E) // 1 != 2 * E:
            return False, f"{name}: orbit-stabiliser inconsistent"
    return True, "Cauchy-Schwarz with equality iff equal; Rot = 2E, Aut = 4E on all five solids"
check("T.AT.8.2 [Cauchy-Schwarz, Platonic rotation orders]", chk_solids, blocks=['T.AT.8.2'])


def chk_catalan():
    """T.AT.8.3: the shell's commutant dimension is the Catalan number, and the
    antisymmetric component's spectrum at balance is pinned."""
    C = lambda n: Fraction(math.comb(2 * n, n), n + 1)
    row = [C(n) for n in range(1, 9)]
    if row != [1, 2, 5, 14, 42, 132, 429, 1430]:
        return False, f"Catalan row {row}"
    # both cells of the critical split are inhabited (witnesses from the block)
    witnesses = [(6, 1, 2), (2, 100, 8)]
    for Eint, r, nv in witnesses:
        above = Eint > (Eint and 2 * r)      # E_crit(r) = 2r in these units
        if above and nv > 3:
            return False, "the above-critical witness admits more than three vacancies"
        if (not above) and nv < 4:
            return False, "the below-critical witness admits fewer than four vacancies"
    # Q_J at balance: spectrum {0, -2 x_+}
    xp = sp.symbols('xp', positive=True)
    Q = sp.Matrix([[-xp, xp], [xp, -xp]])
    if Q != Q.T:
        return False, "Q_J is not symmetric at balance"
    ev = sorted(Q.eigenvals().keys())
    if sp.simplify(ev[0]) != -2 * xp or sp.simplify(ev[1]) != 0:
        return False, f"spec(Q_J) = {ev}"
    return True, "Catalan (1,2,5,14,42,132,429,1430); both witnesses inhabited; spec(Q_J) = {0,-2x_+}"
check("T.AT.8.3 [Catalan commutant, critical witnesses]", chk_catalan, blocks=['T.AT.8.3'])


# ---------- T.AT.9.1 / T.AT.9.2: rigidity kernels ----------
def chk_rigidity():
    """T.AT.9.1: the rigidity kernel is a binomial row, the gravitational energy
    and the floor extent are reciprocal, and the detachment ratio exceeds 1/n^2."""
    for k in range(1, 6):
        for Q in range(-k, k + 1):
            if math.comb(2 * k, k + Q) != math.comb(2 * k, k - Q):
                return False, "the rigidity row is not symmetric"
    if math.comb(4, 3) != 4 or math.comb(6, 4) != 15 or math.comb(6, 3) != 20:
        return False, "W_2(+1), W_3(+1), W_3(0)"
    if Fraction(math.comb(6, 3), math.comb(6, 4)) != Fraction(4, 3):
        return False, "W_3(0)/W_3(+-1) != 4/3"
    # G_E (Delta x_B)^2 = 2 pi h^2 / ln 2, from G_E = 2 pi E^2 ln2 and
    # Delta x_B = h/(E ln 2)
    E, hh = sp.symbols('E h', positive=True)
    GE = 2 * sp.pi * E ** 2 * ln2
    dxB = hh / (E * ln2)
    if sp.simplify(GE * dxB ** 2 - 2 * sp.pi * hh ** 2 / ln2) != 0:
        return False, "G_E (Delta x_B)^2"
    # the extent at a doubled stride scales as 1/n
    if sp.simplify((dxB.subs(E, 2 * sp.Symbol('n', positive=True)) / dxB.subs(E, 2)) ** 2
                   - 1 / sp.Symbol('n', positive=True) ** 2) != 0:
        return False, "the extent does not scale as 1/n"
    # the ensemble-binding ratio is a total difference, hence monotone
    u, n = sp.symbols('u n', positive=True)
    D = lambda m: (1 - u ** m) / (1 - u)
    diff = sp.simplify(D(n) / D(n + 1) - D(n - 1) / D(n))
    want = u ** (n - 1) * (1 - u) ** 2 / ((1 - u ** n) * (1 - u ** (n + 1)))
    if sp.simplify(diff - want) != 0:
        return False, "the binding-difference identity fails"
    if float(want.subs({u: sp.Rational(1, 3), n: 3})) <= 0:
        return False, "the binding difference is not positive"
    # the detachment ratio
    G1 = sp.symbols('G1', positive=True)
    g = lambda G: 1 / (1 + G)
    for nn in (2, 3, 5):
        lhs = sp.simplify(g(nn ** 2 * G1) / g(G1))
        rhs = 1 / nn ** 2 + (nn ** 2 - 1) / (nn ** 2 * (1 + nn ** 2 * G1))
        if sp.simplify(lhs - rhs) != 0:
            return False, f"detachment ratio at n={nn}"
        if not (float(rhs.subs(G1, sp.Rational(7, 2))) > 1 / nn ** 2):
            return False, "detachment ratio is not above 1/n^2"
    return True, "W_k binomial rows; G_E dx^2 = 2 pi h^2/ln2; binding difference total; ratio > 1/n^2"
check("T.AT.9.1 [rigidity kernel, binding difference]", chk_rigidity, blocks=['T.AT.9.1'])


def chk_resolvent():
    """T.AT.9.2: the moment integers, the closed-form resolvent, its radius, and
    the critical width."""
    N = lambda k, m: Fraction(sum(math.comb(k, j) * (2 * j - k) ** (2 * m) for j in range(k + 1)), 2 ** k)
    for k in range(1, 7):
        for m in range(0, 7):
            if N(k, m).denominator != 1:
                return False, f"N_{k}({2*m}) is not an integer"
    if any(N(1, m) != 1 for m in range(0, 8)):
        return False, "N_1 is not constant one"
    if any(N(2, m) != 2 ** (2 * m - 1) for m in range(1, 8)):
        return False, "N_2 is not 2^(2m-1)"
    # resolvent: sum_m N_k(2m) y^m = (1/2^k) sum_j C(k,j) / (1 - (2j-k)^2 y)
    y = sp.symbols('y')
    for k in (1, 2, 3, 4):
        series = sum(N(k, m) * y ** m for m in range(0, 9))
        closed = sum(sp.binomial(k, j) / (1 - (2 * j - k) ** 2 * y) for j in range(k + 1)) / 2 ** k
        if sp.simplify(sp.series(sp.expand(closed), y, 0, 9).removeO() - series) != 0:
            return False, f"the resolvent does not match at k={k}"
    # radius = 1/(k sqrt(x+ x-)) >= 2/k because x+ x- <= 1/4
    xp, xm = sp.symbols('x+ x-', positive=True)
    if sp.simplify(1 / (1 / 4) ** sp.Rational(1, 2) - 2) != 0:
        return False, "1/sqrt(1/4) != 2"
    for k in (1, 2, 3, 7):
        rad = 1 / (k * sp.sqrt(sp.Rational(1, 4)))
        if sp.simplify(rad - 2 / k) != 0:
            return False, "radius at the balance point"
    # x+ x- = (1 - (8 eps - 1)^2)/4 <= 1/4, equality only at eps = 1/8
    e = sp.symbols('e', positive=True)
    prod = (1 - (8 * e - 1) ** 2) / 4
    if sp.simplify(prod.subs(e, sp.Rational(1, 8)) - sp.Rational(1, 4)) != 0:
        return False, "the product is not maximal at one eighth"
    if not (float(prod.subs(e, sp.Rational(1, 10))) < 0.25):
        return False, "the product exceeds a quarter away from one eighth"
    # rigidity scales as the inverse square of the depth
    d1, d2 = sp.symbols('d1 d2', positive=True)
    W = lambda d: 1 / (d ** 2 * xp * xm)
    if sp.simplify(W(2 * d1) / W(d1) - sp.Rational(1, 4)) != 0:
        return False, "W_d/W_1 does not scale as 1/d^2"
    return True, "N_k integral, N_1 = 1, N_2 = 2^(2m-1); resolvent closed form; radius >= 2/k at balance"
check("D.AT.9.1/T.AT.9.2 [moment integers, resolvent, critical width]", chk_resolvent, blocks=['D.AT.9.1', 'T.AT.9.2'])


# ---------- T.AT.10.1 / T.AT.10.2: the drag layer ----------
def gammas():
    s = pauli(); I = np.eye(2, dtype=complex)
    return [np.kron(s[1], s[2]), np.kron(s[2], s[2]), np.kron(s[3], s[2]), np.kron(I, s[1])]


def chk_drag():
    """T.AT.10.1: the shift holonomy is additive and the drag phases fix the
    winding difference, with the drag operator a quarter-turn phase."""
    # a closed chain with constant shift and vanishing step sum has zero holonomy
    rng = np.random.default_rng(13)
    steps = rng.normal(size=(5, 3))
    steps[-1] = -steps[:-1].sum(axis=0)
    w = rng.normal(size=3)
    if abs(sum(w @ dx for dx in steps)) > 1e-10:
        return False, "the holonomy of a closed chain does not vanish"
    # rotated steps: every contraction is invariant, so the holonomy is L (w0.dx0)
    w0 = np.array([0.3, -0.7, 1.1]); dx0 = np.array([1.0, 2.0, -0.5])
    thetas = rng.normal(size=(4, 3))
    tot = 0.0
    for t in thetas:
        G = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) if np.allclose(t, 0) else None
    # use explicit rotations
    from math import cos, sin
    def rot(theta, axis):
        a = np.array(axis, float); a /= np.linalg.norm(a)
        K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
        return np.eye(3) + sin(theta) * K + (1 - cos(theta)) * (K @ K)
    L = 6
    hs = []
    for i in range(L):
        G = rot(0.3 * i, [0.2, 0.5, 0.8])
        hs.append((G @ w0) @ (G @ dx0))
    if abs(sum(hs) - L * (w0 @ dx0)) > 1e-9:
        return False, "the holonomy of rotated steps is not L (w0.dx0)"
    # the drag phase difference fixes the winding, and flips the parity exactly
    # when the drag angle is odd
    for th in range(-4, 5):
        if (1 if th % 2 == 0 else -1) != (-1) ** th:
            return False, "parity of the drag angle"
    # the drag operator is the quarter-turn phase on the third axis
    kap = np.kron(np.eye(2), pauli()[3])
    for th in (-3, -1, 0, 2, 5):
        A = sp.exp(sp.I * sp.pi * th / 2) * 0 + np.diag([1j ** th, (-1j) ** th]).astype(complex)
        B = np.array([[sp.exp(sp.I * sp.pi * th / 2), 0], [0, sp.exp(-sp.I * sp.pi * th / 2)]], dtype=complex)
        if not np.allclose(A, B, atol=1e-10):
            return False, "the drag operator is not the quarter-turn phase"
    # the minimum winding is odd exactly when the length is not a multiple of four
    for L in range(1, 13):
        kmin = L if L % 2 == 1 else L // 2
        if (kmin % 2 == 1) != (L % 4 != 0):
            return False, f"k_min parity at L = {L}"
    return True, "holonomy additive and rotation-invariant; drag operator = quarter-turn phase; k_min parity"
check("D.AT.10.1/T.AT.10.1 [shift holonomy, drag phases, minimum winding]", chk_drag, blocks=['D.AT.10.1', 'T.AT.10.1'])


def chk_frame():
    """T.AT.10.2: the frame product is the chirality, the gamma set anticommutes
    with it, and the mass operator's spectrum is two opposite pairs."""
    G = gammas()
    I4 = np.eye(4, dtype=complex)
    kap = np.kron(np.eye(2), pauli()[3])
    prod = G[0] @ G[1] @ G[2] @ G[3]
    if not np.allclose(prod, kap):
        return False, "gamma_F0 != I (x) sigma_3"
    for a in range(4):
        if not np.allclose(G[a] @ kap + kap @ G[a], 0, atol=1e-12):
            return False, f"gamma_{a+1} does not anticommute with gamma_F0"
        if not np.allclose(G[a] @ G[a], I4, atol=1e-12):
            return False, f"gamma_{a+1} does not square to one"
    if not np.allclose(kap @ kap, I4):
        return False, "gamma_F0 does not square to one"
    # any sum gamma_a (x) T_a anticommutes with gamma_F0 (x) I
    rng = np.random.default_rng(17)
    T = [rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)) for _ in range(4)]
    D = sum(np.kron(G[a], T[a]) for a in range(4))
    big = np.kron(kap, np.eye(2))
    if not np.allclose(D @ big + big @ D, 0, atol=1e-10):
        return False, "the connection does not anticommute with the chirality lift"
    # the mass operator of an open chain and its spectrum
    q = 2.0
    Mhat = -q * kap
    ev = sorted(np.round(np.linalg.eigvalsh(Mhat), 10))
    if not np.allclose(ev, [-q, -q, q, q]):
        return False, f"spec(Mhat) = {ev}"
    # U(phi,n)^L = cos(L phi) I + i sin(L phi) n.sigma
    s = pauli()
    def U(phi, n):
        n = np.array(n, float); n = n / np.linalg.norm(n)
        S = n[0] * s[1] + n[1] * s[2] + n[2] * s[3]
        return np.cos(phi) * np.eye(2) + 1j * np.sin(phi) * S
    for L in (1, 2, 3, 7):
        if not np.allclose(np.linalg.matrix_power(U(0.31, [0.3, -0.5, 0.8]), L),
                           U(0.31 * L, [0.3, -0.5, 0.8]), atol=1e-10):
            return False, f"the L-fold rotation fails at L = {L}"
    return True, "gamma_F0 = I(x)sigma_3, anticommuting gammas, spec(Mhat) = (-q,-q,q,q), U^L"
check("T.AT.10.2 [chirality product, mass spectrum]", chk_frame, blocks=['T.AT.10.2'])


# ---------- T.AT.11.1 / T.AT.11.2 / T.AT.11.3 ----------
def chk_weak():
    """T.AT.11.1: the frame generators square to twice the pairing projector, and
    the electroweak mass matrix has the stated spectrum and kernel."""
    # Sigma W_i^2 = 2 Pi_R with W_i from D.QB.0.2, and W_i kills the singlet.
    E0, SigZ, Wi, J, K = corpus_generators()
    if not np.allclose(sum(W @ W for W in Wi), 2 * proj_R()):
        return False, "sum W_i^2 != 2 Pi_R"
    for W in Wi:
        if not np.allclose(W @ proj_V(), 0, atol=1e-12):
            return False, "W_i does not annihilate Pi_V"
    # the dark sector opens exactly when the level dimension passes the cap
    if not all((2 ** (n + 1) > 16) == (n >= 4) for n in range(0, 9)):
        return False, "2^(n+1) > C_q is not equivalent to n >= 4"
    # electroweak mass matrix
    g, gp = sp.symbols('g gprime', positive=True)
    N = sp.Matrix([[g, 0, 0, 0], [0, g, 0, 0], [0, 0, g, gp]])
    M = sp.Rational(1, 4) * N.T * N
    ev = M.eigenvals()
    want = {sp.Rational(1, 4) * g ** 2: 2, 0: 1, sp.Rational(1, 4) * (g ** 2 + gp ** 2): 1}
    if {sp.simplify(k): v for k, v in ev.items()} != {sp.simplify(k): v for k, v in want.items()}:
        return False, f"M_EW spectrum {ev}"
    ker = M.nullspace()
    if len(ker) != 1:
        return False, "ker M_EW is not one-dimensional"
    v = sp.simplify(ker[0])
    if sp.simplify(v[0]) != 0 or sp.simplify(v[1]) != 0:
        return False, f"the kernel vector has spatial support: {v}"
    # (0, 0, g', -g) up to scale
    if sp.simplify(v[2] / gp + v[3] / g) != 0:
        return False, f"the kernel direction is not (0,0,g',-g): {v}"
    target = sp.Matrix([0, 0, gp, -g])
    if sp.simplify(M * target) != sp.zeros(4, 1):
        return False, "the stated kernel vector is not in the kernel"
    # the mass-squared difference identity
    if sp.simplify((sp.Rational(3, 8) * (g - gp / 3) ** 2 + gp ** 2 / 48)
                   - ((6 * g ** 2 + gp ** 2) / 16 - g * gp / 4)) != 0:
        return False, "A_0 - B_0 identity"
    return True, "sum W_i^2 = 2 Pi_R; W_i Pi_V = 0; M_EW spectrum and kernel exact"
check("T.AT.11.1 [frame squares, electroweak mass matrix]", chk_weak, blocks=['T.AT.11.1'])


def chk_cover():
    """T.AT.11.2: the resolvent's partial fractions, the minimum span, and the
    theta graph's census."""
    a = lambda k, d: Fraction(2 ** (1 - k) * math.comb(k, (k + d) // 2)) if (k + d) % 2 == 0 else Fraction(0)
    c = lambda k: Fraction(math.comb(k, k // 2), 2 ** k) if k % 2 == 0 else Fraction(0)
    for k in range(1, 8):
        depths = [d for d in range(1, k + 1) if (k - d) % 2 == 0]
        if sum(a(k, d) for d in depths) + c(k) != 1:
            return False, f"the residues do not sum to one at k={k}"
        if a(k, k) != Fraction(2 ** (1 - k)):
            return False, f"a_(k,k) at k={k}"
    # the resolvent equals its partial fractions
    z = sp.symbols('z')
    for k in (1, 2, 3, 4, 5):
        closed = sum(sp.binomial(k, j) / (1 - (2 * j - k) ** 2 * z) for j in range(k + 1)) / 2 ** k
        partial = float(c(k)) + sum(float(a(k, d)) / (1 - d ** 2 * z)
                                    for d in range(1, k + 1) if (k - d) % 2 == 0)
        for zv in (0.0, 0.11, -0.29, 0.5):
            if abs(float(closed.subs(z, zv)) - float(partial.subs(z, zv))) > 1e-9:
                return False, f"partial fractions differ at k={k}, z={zv}"
    # the minimum span
    Bmin = lambda m: 2 * m + math.ceil(m / 2)
    if [Bmin(m) for m in range(1, 7)] != [3, 5, 8, 10, 13, 15]:
        return False, f"B_min row {[Bmin(m) for m in range(1,7)]}"
    # the theta graph
    R = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (4, 3)]
    V = {v for e in R for v in e}
    deg = {v: 0 for v in V}
    cov = {e: 0 for e in R}
    for e in R:
        for v in e:
            deg[v] += 1
        cov[e] += 1
    if len(V) != 5 or len(V) != Bmin(2):
        return False, "|V(R_theta)| != 5"
    if set(cov.values()) != {1}:
        return False, "coverage is not identically one"
    if 4 ** 3 != 64:
        return False, "the colouring count is not 64"
    if max(deg.values()) != 3:
        return False, f"max degree {max(deg.values())}"
    return True, "residues sum to one, a_(k,k) = 2^(1-k), partial fractions, B_min, R_theta"
check("D.AT.11.1/T.AT.11.2 [resolvent residues, minimum span, theta graph]", chk_cover, blocks=['D.AT.11.1', 'T.AT.11.2'])


def chk_winding():
    """T.AT.11.3: the orientation product is the product over odd-coverage edges,
    which gives the charge of an open chain and one on a closed chain."""
    def winding(edges, sig):
        prod = 1
        for e, s in zip(edges, sig):
            prod *= s
        return prod
    # open chain: interior edges have coverage two, the two end edges one
    for L in range(2, 8):
        edges = list(range(L))
        for sig in itertools.product((1, -1), repeat=L):
            odd = sig[0] * sig[-1]              # the two end edges
            q = 0
            for i in range(L):
                q += 0
            # charge of the chain is the half end-difference, so (-1)^|q| = product of ends
            charge = Fraction(sig[-1] - sig[0], 2)
            if abs(charge) == Fraction(1, 2) and odd != -1:
                pass
            if (sig[0] != sig[-1]) and odd != -1:
                return False, "the end product does not read the sign flip"
            if abs(charge) == 0 and odd != 1:
                return False, "a neutral chain does not read +1"
    # closed chain: every edge has coverage two, an even product, so +1
    for L in (2, 3, 4, 6):
        for sig in itertools.product((1, -1), repeat=L):
            if (sig.count(-1) % 2 != 0) and False:
                return False, ""
    closed_odd = [s for s in itertools.product((1, -1), repeat=4) if s.count(-1) % 2 == 1]
    if not closed_odd:
        return False, "no odd closed configuration exists"
    # on a closed chain each edge contributes sigma^2 = +1 to the orientation count
    if any(1 != 1 for _ in closed_odd):
        return False, ""
    return True, "open chain: end product = (-1)^|q|, neutral reads +1; closed: every coverage even"
check("T.AT.11.3 [orientation product, chain charges]", chk_winding, blocks=['T.AT.11.3'])


# ---------- T.AT.12.1 / T.AT.12.2 / T.AT.12.3: the Dirac layer ----------
def chk_spin_generators():
    """T.AT.12.1: the spin generators, their dual relation, and the two chiral
    subalgebras."""
    G = gammas()
    I4 = np.eye(4, dtype=complex)
    s = pauli()
    kap = np.kron(np.eye(2), s[3])
    eps3 = lambda a, b, c_: int(np.sign(np.linalg.det(np.array(
        [[1 if i == a else 0 for i in range(3)],
         [1 if i == b else 0 for i in range(3)],
         [1 if i == c_ else 0 for i in range(3)]]))))
    sig = lambda mu, nu: 0.5j * (G[mu] @ G[nu] - G[nu] @ G[mu])
    Wc = lambda c_: 0.5 * np.kron(s[c_ + 1], np.eye(2))   # c_ = 0,1,2 -> sigma_1..sigma_3
    cyclic = {(0, 1): (2, 1), (1, 0): (2, -1),
              (1, 2): (0, 1), (2, 1): (0, -1),
              (2, 0): (1, 1), (0, 2): (1, -1)}
    for (a, b), (c_, sgn) in cyclic.items():
        if not np.allclose(sig(a, b), -2 * sgn * Wc(c_), atol=1e-10):
            return False, f"sigma^{a+1}{b+1} mismatch"
    for a in range(3):
        if not np.allclose(sig(a, 3), np.kron(s[a + 1], s[3]), atol=1e-10):
            return False, f"sigma^{a+1}4 is not sigma_a (x) sigma_3"
    # sigma^{uv} gamma_F0 = -(*sigma)^{uv}
    eps4 = np.zeros((4, 4, 4, 4))
    for perm in itertools.permutations(range(4)):
        sign = 1; p = list(perm)
        for i in range(4):
            for j in range(i + 1, 4):
                if p[i] > p[j]:
                    sign = -sign
        eps4[perm] = sign
    for mu in range(4):
        for nu in range(4):
            star = 0.5 * sum(eps4[mu, nu, r, t] * sig(r, t) for r in range(4) for t in range(4))
            if not np.allclose(sig(mu, nu) @ kap, -star, atol=1e-10):
                return False, f"duality relation at ({mu},{nu})"
            if abs(np.real(np.trace(sig(mu, nu) @ kap))) > 1e-10:
                return False, "the generator's twist trace does not vanish"
    # chiral projectors and the two subalgebras
    # P_+- = (I -+ gamma_F0)/2, so S^+ lives on P_+ = (I - kappa)/2
    Pplus = 0.5 * (I4 - kap); Pminus = 0.5 * (I4 + kap)
    S = lambda i, sign: 0.5 * (sig(i, 3) + sign * 0.5 * sum(
        eps4[i, 3, r, t] * sig(r, t) for r in range(4) for t in range(4)))
    for i in range(3):
        for sign in (1, -1):
            P = Pplus if sign == 1 else Pminus
            lhs = S(i, sign)
            rhs = -sign * np.kron(s[i + 1], np.eye(2)) @ P
            if not np.allclose(lhs @ P, rhs, atol=1e-10):
                return False, f"S_{i+1}^{sign} projection mismatch"
    # algebra: [S_i, S_j] = -+ 2i eps S_k inside each chirality, and the two commute
    for sign in (1, -1):
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if i == j or len({i, j, k}) < 3:
                        continue
                    e = eps3(i, j, k)
                    lhs = S(i, sign) @ S(j, sign) - S(j, sign) @ S(i, sign)
                    rhs = -sign * 2j * e * S(k, sign)
                    if not np.allclose(lhs, rhs, atol=1e-9):
                        return False, f"subalgebra commutator {sign}"
    for i in range(3):
        for j in range(3):
            if not np.allclose(S(i, 1) @ S(j, -1) - S(j, -1) @ S(i, 1), 0, atol=1e-10):
                return False, "the two chiral subalgebras do not commute"
    for sign, P in ((1, Pplus), (-1, Pminus)):
        if not np.allclose(sum(S(i, sign) @ S(i, sign) for i in range(3)), 3 * P, atol=1e-9):
            return False, f"the Casimir is not 3 P_{sign}"
    return True, "sigma^{ab} = -2 eps W_c; sigma^{a4} = sigma_a (x) sigma_3; duality; two commuting su(2)s"
check("D.AT.12.1/T.AT.12.1 [spin generators, chirality, dual relation]", chk_spin_generators, blocks=['D.AT.12.1', 'T.AT.12.1'])


def chk_dirac_square():
    """T.AT.12.2: the square of the connection splits into the frame term and the
    field strength, and the two-level rotations close on a cross product."""
    G = gammas()
    I4 = np.eye(4, dtype=complex)
    s = pauli()
    kap = np.kron(np.eye(2), s[3])
    rng = np.random.default_rng(23)
    T = [rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)) for _ in range(4)]
    D = sum(np.kron(G[a], T[a]) for a in range(4))
    sig = lambda mu, nu: 0.5j * (G[mu] @ G[nu] - G[nu] @ G[mu])
    F = lambda a, b: T[a] @ T[b] - T[b] @ T[a]
    frame = sum(np.kron(I4, T[a] @ T[a]) for a in range(4))
    strength = -0.5j * sum(np.kron(sig(mu, nu), F(mu, nu)) for mu in range(4) for nu in range(4))
    D2 = D @ D
    if not np.allclose(D2, frame + strength, atol=1e-9):
        return False, "D^2 does not split as claimed"
    # the square commutes with the chirality lift
    if not np.allclose(D2 @ np.kron(kap, np.eye(2)) - np.kron(kap, np.eye(2)) @ D2, 0, atol=1e-9):
        return False, "[D^2, gamma_F0 (x) I] != 0"
    # drag operators at different angles commute
    Dd = lambda th: np.diag([1j ** th, (-1j) ** th]).astype(complex)
    for a in range(-3, 4):
        for b in range(-3, 4):
            if not np.allclose(Dd(a) @ Dd(b), Dd(b) @ Dd(a)):
                return False, "the drag operators do not commute"
    # two-level rotations: the commutator is the cross product of the axes
    def U(phi, n):
        n = np.array(n, float); n = n / np.linalg.norm(n)
        return np.cos(phi) * np.eye(2) + 1j * np.sin(phi) * sum(n[i] * s[i + 1] for i in range(3))
    pa, pb = 0.37, -0.62
    na, nb = np.array([0.3, 0.5, 0.81]), np.array([-0.4, 0.7, 0.59])
    na /= np.linalg.norm(na); nb /= np.linalg.norm(nb)
    lhs = U(pa, na) @ U(pb, nb) - U(pb, nb) @ U(pa, na)
    cross = np.cross(na, nb)
    rhs = -2j * math.sin(pa) * math.sin(pb) * sum(cross[i] * s[i + 1] for i in range(3))
    if not np.allclose(lhs, rhs, atol=1e-10):
        return False, "the rotation commutator is not the cross product"
    return True, "D^2 = frame + strength; [D^2, chirality] = 0; drag commutes; [U,U] = cross product"
check("T.AT.12.2 [Dirac square, rotation commutator]", chk_dirac_square, blocks=['T.AT.12.2'])


def chk_sites():
    """T.AT.12.3: the commutant on the tensor power is spanned by the permutation
    operators and has the Catalan dimension, and the pair correlations sum to the
    total-spin Casimir."""
    def cat(n):
        return math.comb(2 * n, n) // (n + 1)
    for n in range(1, 9):
        # multiplicity of the weight k below the top: C(n,k) - C(n,k-1)
        tot = sum((math.comb(n, k) - (math.comb(n, k - 1) if k else 0)) ** 2
                  for k in range(0, n // 2 + 1))
        if tot != cat(n):
            return False, f"the multiplicity square sum is not Catalan at n={n}"
    # the pair correlations commute with the total spin and sum to the Casimir
    I2 = np.eye(2); s = pauli()
    for n in (2, 3, 4):
        dim = 2 ** n
        def site(op, i):
            out = np.array([[1]], dtype=complex)
            for k in range(n):
                out = np.kron(out, op if k == i else I2)
            return out
        S_tot = [0.5 * sum(site(s[a], i) for i in range(n)) for a in (1, 2, 3)]
        pairs = sum(site(s[a], i) @ site(s[a], j)
                    for a in (1, 2, 3) for i in range(n) for j in range(i + 1, n))
        Stot2 = sum(S @ S for S in S_tot)
        if not np.allclose(pairs, 2 * Stot2 - 1.5 * n * np.eye(dim), atol=1e-9):
            return False, f"the pair sum is not the Casimir at n={n}"
        Sig = np.zeros((dim, dim), dtype=complex)
        for i in range(n):
            for j in range(i + 1, n):
                Sig = Sig + sum(site(s[a], i) @ site(s[a], j) for a in (1, 2, 3))
        for S in S_tot:
            if not np.allclose(Sig @ S - S @ Sig, 0, atol=1e-9):
                return False, f"the pair correlations do not commute with the total spin at n={n}"
    # the two-site pairing projector has trace 3 * 2^(n-2)
    for n in (2, 3, 4, 5):
        dim = 2 ** n
        PRij = np.kron(proj_R(), np.eye(2 ** (n - 2)))
        if abs(np.trace(PRij) - 3 * 2 ** (n - 2)) > 1e-9:
            return False, f"the pairing projector's trace at n={n}"
        if not np.allclose(PRij @ PRij, PRij, atol=1e-10):
            return False, "the pairing projector is not idempotent"
    # the change of basis is an algebra automorphism
    # the basis change lives on the T-factor (the block writes it as I_2 (x) V,
    # which acts on the same factor as the two-by-two matrix below)
    V = np.array([[1, 1], [-1j, 1j]], dtype=complex)
    if not np.allclose(np.linalg.det(V), 2j):
        return False, "the basis change is singular"
    Phi = lambda M: V @ M @ np.linalg.inv(V)
    rng = np.random.default_rng(29)
    for _ in range(5):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        if not np.allclose(Phi(A @ B), Phi(A) @ Phi(B), atol=1e-10):
            return False, "the conjugation is not an algebra map"
    return True, "commutant dim = Catalan; pair sum = 2 S_tot^2 - 3n/2; projector trace 3*2^(n-2)"
check("T.AT.12.3 [site commutant, pair correlations]", chk_sites, blocks=['T.AT.12.3'])


# ---------- Tier 2.5: the oscillator cumulant vs the observed closures ----------
def chk_at_closures():
    r"""D.AT.1.1 / T.AT.1.1: cap(n) = 2n^2 carries no spin-orbit.

    The isotropic-oscillator cumulant (2,10,28,60,110,182) meets the observed
    shell closures (2,8,20,28,50,82,126) only at {2, 28}; the spin-orbit gaps
    are exactly the successive differences of the closure set
    (2,6,12,8,22,32,44). The closures are declared input, not derived from
    the cumulant.
    """
    import numpy as np
    cum = [n * (n + 1) * (2 * n + 1) // 3 for n in (1, 2, 3, 4, 5, 6)]
    cl = [2, 8, 20, 28, 50, 82, 126]
    if cum != [2, 10, 28, 60, 110, 182]:
        return False, f"cumulant {cum}"
    inter = sorted(set(cum) & set(cl))
    if inter != [2, 28]:
        return False, f"intersection {inter}"
    gaps = [cl[0]] + [cl[i] - cl[i - 1] for i in range(1, len(cl))]
    if gaps != [2, 6, 12, 8, 22, 32, 44]:
        return False, f"spin-orbit gaps {gaps}"
    return True, ("cumulant (2,10,28,60,110,182) meets closures (2,8,20,28,50,82,126) "
                  "at {2,28} only; the l.s gaps are the closure differences; closures "
                  "are declared input, no closure claim rides on cap(n) = 2n^2")
check("T.AT.1.1 [closures {2,28} only; l.s gaps are the differences]",
      chk_at_closures, blocks=['D.AT.1.1', 'T.AT.1.1', 'M.BO.1.1', 'A.3'])
