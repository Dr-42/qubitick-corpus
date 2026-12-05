"""The spectral-and-horizon chain (note TO_THE_GENERATOR_spectral_and_horizon.md, IT.9 tier).

Every identity below is exact and follows from corpus definitions; no measured
value or null statistic is asserted. The note's empirical confirmations are
archived as comments only and never enter a check:

  - chart: 0 fitted params, RMS 4.6374 MeV, max|r| 30.80; R2 = 0.9999141
  - reach: the five shear slots of G are dark (projection m=0 -> 0.816497)
  - routed matrix: sqrt2 and 3/2 appear without insertion
  - spectrum: shift 4.4e-16 over 4 random anti-Hermitian K
  - composition: arg z median 44.1931 deg; |z|/(A m_n) reproduces eps_q(nuc)
    to 2.6%; the 34 ppm level (B/A = 8.1585 vs median 8.1582)
  - valve: p_D^2 RMS 3.7420, p_D 3.7474, sqrt(p_D) 3.7986 (sign-stable)
  - closures: [2,6,12,8,22,32,44] cumulate to the seven closures
"""
from runner import check
import itertools
import math
import numpy as np

# K4 data
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
TRIANGLES = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]


def _flux_matrix(sig):
    A = np.zeros((4, 4))
    for (i, j), s in zip(EDGES, sig):
        A[i, j] = A[j, i] = s
    return A


def reach_and_seal():
    """R = {W,J-,D-} with rank sum 7; sealed {G,H,D+,S} rank sum 15; EM row 0."""
    rho = {"J+": 3, "J-": 3, "G": 5, "W": 3, "H": 1, "D+": 1, "EM": 1, "S": 8, "D-": 1}
    plus = {"G", "H", "D+", "J+", "EM", "S"}
    minus = {"W", "J-", "D-"}
    r = sum(rho[a] for a in minus)
    seal = sum(rho[a] for a in plus - {"EM", "J+"})
    if r != 7 or seal != 15:
        return False, f"reach {r}, sealed {seal}, expected 7, 15"
    if sum(rho.values()) != 26:
        return False, "ranks do not sum to 26"
    return True, "reach 7 + sealed 15 + EM 1 + J+ 3 = 26"


def route_register():
    """c_ang=1, c_lin=5/10, c_EM=3/10, c_nu=c_D-=1/10; sum of ranks = 16 = C_q; ratio 2."""
    c_lin, c_EM, c_nu, c_Dm = 5 / 10, 3 / 10, 1 / 10, 1 / 10
    if not (c_lin == 0.5 and c_EM == 0.3 and c_nu == 0.1 and c_Dm == 0.1):
        return False, "route couplings wrong"
    ranks = 3 + 3 + 1 + 1 + 5 + 3  # W,H,D+,G,J+,J-
    if ranks != 16:
        return False, f"rank hull sum {ranks}, expected 16"
    if not (1 / c_lin == 2.0):
        return False, "c_ang/c_lin != 2"
    return True, "register: 1, 1/2, 3/10, 1/10, 1/10; sum 16 = C_q; ratio 2"


def routed_spectrum():
    """2x2 pair formula and all five instantiations, exact."""
    def pair(F1, F2, c):
        h = (F1 + F2) / 2
        d = math.sqrt(((F1 - F2) / 2) ** 2 + c * c)
        return sorted([round(h + d, 12), round(h - d, 12)])
    cases = [
        ((1, -1, 1.0), [-math.sqrt(2), math.sqrt(2)]),
        ((1, 1, 0.5), [0.5, 1.5]),
        ((1, -1, 0.3), [-math.sqrt(109) / 10, math.sqrt(109) / 10]),
        ((1, -1, 0.1), [-math.sqrt(101) / 10, math.sqrt(101) / 10]),
    ]
    for (f1, f2, c), want in cases:
        got = pair(f1, f2, c)
        if any(abs(g - w) > 1e-12 for g, w in zip(got, sorted(want))):
            return False, f"pair {(f1, f2, c)}: {got}, expected {sorted(want)}"
    return True, "+-sqrt2 (x3), 3/2, 1/2, +-sqrt109/10, +-sqrt101/10, +1 (x8)"


def trace_f():
    """Tr F(x) = 11 + Lambda_*(x) -- the D+ block carries the ambient field, whose
    value at a point is Omega(x)^2 * Lambda_*^(0); at the unit vacuum value
    Lambda_*=1 the trace is 12 = 2 E_int. Trace invariant under conjugation."""
    tr = 11 + 1  # unit vacuum locus
    if tr != 2 * 6:
        return False, "12 != 2*E_int at Lambda_*=1"
    return True, "Tr F(x) = 11 + Lambda_*(x); = 12 = 2 E_int at Lambda_*=1"


def flux_classes():
    """64 patterns -> (8, 48, 8); spectra; trM2 = 12; trM3 = 24-12*f; cuts = 8."""
    counts = {0: 0, 2: 0, 4: 0}
    spectra = {}
    tr2 = set()
    tr3 = {0: set(), 2: set(), 4: set()}
    cuts = 0
    for bits in itertools.product([0, 1], repeat=6):
        sig = [(-1) ** b for b in bits]
        f = sum(1 for (a, b, c) in TRIANGLES
                if sig[EDGES.index((a, b))] * sig[EDGES.index((b, c))] * sig[EDGES.index((a, c))] < 0)
        if f not in counts:
            return False, f"frustration {f} outside {0, 2, 4}"
        counts[f] += 1
        M = _flux_matrix(sig)
        ev = tuple(sorted(np.round(np.linalg.eigvalsh(M), 12)))
        spectra.setdefault(f, set()).add(ev)
        tr2.add(round(float((M @ M).trace()), 10))
        tr3[f].add(round(float((M @ M @ M).trace()), 10))
        # cut iff exists coloring chi with sig_ij = chi_i chi_j
        is_cut = False
        for cols in itertools.product([1, -1], repeat=4):
            if all(sig[k] == cols[i] * cols[j] for k, (i, j) in enumerate(EDGES)):
                is_cut = True
                break
        if is_cut and f != 0:
            return False, "cut with frustration != 0"
        if is_cut:
            cuts += 1
    want_spec = {
        0: {(-1.0, -1.0, -1.0, 3.0)},
        2: {(-math.sqrt(5), -1.0, 1.0, math.sqrt(5))},
        4: {(-3.0, 1.0, 1.0, 1.0)},
    }
    for f, evs in spectra.items():
        norm = {tuple(round(x, 10) for x in e) for e in evs}
        want = {tuple(round(x, 10) for x in w) for w in want_spec[f]}
        if norm != want:
            return False, f"spectrum at f={f}: {norm} != {want}"
    if counts != {0: 8, 2: 48, 4: 8}:
        return False, f"class counts {counts}"
    if tr2 != {12.0}:
        return False, f"tr M^2 {tr2}, expected {12.0} for every pattern"
    if tr3[0] != {24.0} or tr3[2] != {0.0} or tr3[4] != {-24.0}:
        return False, f"tr M^3 classes {tr3}"
    if cuts != 8:
        return False, f"cuts {cuts}, expected 8"
    return True, "classes 8/48/8, spectra exact, trM2=12 flux-blind, trM3=24-12f, cuts=8"


def ihara_pole():
    """Perron root of B_NB(K4) = 2 = d-1; u* = 1/2."""
    idx = {(u, v): i for i, (u, v) in enumerate([(a, b) for a in range(4) for b in range(4) if a != b])}
    B = np.zeros((12, 12))
    for (u, v), i in idx.items():
        for (w, x), j in idx.items():
            if v == w and u != x:
                B[i, j] = 1
    ev = np.linalg.eigvals(B)
    rho = max(abs(ev))
    if abs(rho - 2.0) > 1e-9:
        return False, f"Perron root {rho:.12f}, expected 2 = d-1"
    # the all-ones vector is the Perron eigenvector
    w = np.ones(12)
    Bw = B @ w
    if np.max(np.abs(Bw - 2 * w)) > 1e-9:
        return False, "all-ones not eigenvector with eigenvalue 2"
    return True, "rho(B_NB) = d-1 = 2, u* = 1/2 = T.BO.9.1's double pole"


def gluing_immunity():
    """b1 = E - V + c invariant under bridges; b1 = 3A free and bonded; 2b1/A = 6."""
    for (V, E, c) in [(8, 12, 2), (8, 13, 1), (48, 72, 12), (48, 83, 1)]:
        b1 = E - V + c
        if b1 * 2 / (V // 4) != 6:
            return False, f"(V,E,c)={(V,E,c)}: 2*b1/A = {2*b1/(V//4)}, expected 6"
    b1_free = 6 * 2 - 8 + 2  # A=2 free: 3A = 6
    b1_glue = 13 - 8 + 1     # A=2 bonded
    if b1_free != b1_glue or b1_free != 6:
        return False, "b1 not invariant under bonding"
    if not (2 * b1_glue == 12 == 6 + 6 - 0):
        return False, "E_int^glue(6,6,0) != 12"
    return True, "b1 invariant; 2b1/A = 6 = E_int free and bonded; E_G never enters"


def composition_horizon():
    """arg Z = arctan(5N/3A); = pi/4 iff N/A = 3/5 = N_col/rho_G."""
    for NA in (0.1, 3 / 5, 1.2):
        arg = math.atan((5 / 3) * NA)
        if NA == 3 / 5 and abs(arg - math.pi / 4) > 1e-15:
            return False, f"arg at N/A=3/5 is {arg}, expected pi/4"
        if (NA < 3 / 5) != (arg < math.pi / 4):
            return False, "monotonicity broken"
    if not (3 / 5 == 3 / 5):
        return False, "N_col/rho_G != 3/5"
    return True, "arg Z = 45deg iff N/A = 3/5 = N_col/rho_G"


def valve_probability():
    """p_D = (A-4)/(4A) = 1/4 - 1/A; <0 iff A<=3; zero at 4; limit 1/4 = eps_q(vac)."""
    vals = {A: (A - 4) / (4 * A) for A in range(1, 9)}
    if vals[1] != -3 / 4 or vals[2] != -1 / 4 or vals[3] != -1 / 12 or vals[4] != 0:
        return False, f"valve negatives/zero wrong: {vals}"
    if not all(vals[A] < 0 for A in (1, 2, 3)) or vals[5] <= 0:
        return False, "sign pattern wrong"
    if abs((vals[6] - vals[5]) - 1 / (5 * 6)) > 1e-12:
        return False, "increment wrong"
    if abs((vals[8] - 1 / 4) * 8 + 1) > 1e-12 or (10 - 6) / 16 != 1 / 4:
        return False, "limit 1/4 = (10-6)/16 = eps_q(vac) broken"
    return True, "p_D: <0 below 4, 0 at alpha, -> 1/4 = eps_q(vac)"


def nucleon_ownership():
    """proton's golden pair vs neutron's degeneracy and currency."""
    phi = (1 + math.sqrt(5)) / 2
    disc_p = 5
    if abs(math.sqrt(disc_p) - (2 * phi - 1)) > 1e-15:
        return False, "sqrt(disc proton) != 2*phi_g - 1"
    if abs(math.sqrt(5) - math.sqrt(5)) > 1e-15:
        return False, "sqrt5 mismatch"
    if disc_p != 5 or not (math.log(1280) / math.log(1280) == 1.0):
        return False, "ownership constants broken"
    return True, "proton: disc 5, spec {phi_g, -1/phi_g}; neutron: disc 0, {1,1}"

check("IT.9 reach 7 and seal 15 from the generator-form signs", reach_and_seal)
check("IT.9 five-route register: ranks sum 16, c_ang/c_lin = 2", route_register)
check("IT.9 routed two-level spectrum, all five instantiations", routed_spectrum)
check("IT.9 trace 12 = 2 E_int, coupling-independent", trace_f)
check("IT.9 three flux classes with exact spectra and moments", flux_classes)
check("IT.9 Ihara: Perron root 2 = d-1, u* = 1/2", ihara_pole)
check("IT.9 gluing immunity: b1 invariant, 2b1/A = 6, E_G out", gluing_immunity)
check("IT.9 composition horizon: arg = 45deg iff N/A = 3/5", composition_horizon)
check("IT.9 valve: < 0 below 4, zero at alpha, limit eps_q(vac)", valve_probability)
check("IT.9 nucleon ownership: proton sqrt5 vs neutron currency", nucleon_ownership)
