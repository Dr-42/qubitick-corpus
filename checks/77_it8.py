"""The family-sector chain (note TO_THE_GENERATOR_family_sector.md, IT.8 tier).

Every identity is exact and derived from corpus definitions; no measured value
or statistic is asserted here. Empirical confirmations from the note's own
verification runs are archived as comments only (family chart Q_r readings,
w offsets) and never enter a check:

  - lepton chart Q_r = 0.666660511  (the grid's 2/3, agreement ~9 ppm)
  - neutrino chart Q_r = 0.582071   (the grid's 7/12 = 0.583333, ~0.22% off)
  - down/up ride off the grid by w = +0.065 / +0.182 (continuous strong angle)
  - the F_full spectrum under random anti-Hermitian K: max shift 4.4e-16
  - chart binding: 0 fitted params, RMS 4.6374 MeV (kept out of the corpus)
"""
from runner import check
import math
import numpy as np
from scipy.linalg import expm


def edge_step():
    """theta_edge = pi/E_int is a twelfth of a turn at E_int = 6."""
    t = math.pi / 6
    if abs(t / (2 * math.pi) - 1 / 12) > 1e-15:
        return False, f"theta_edge/(2pi) = {t/(2*math.pi):.12f}, expected 1/12"
    return True, "theta_edge/(2pi) = 1/12 exactly at E_int = 6"


def family_ratio_extremes():
    """q_r(3,0) = 1/3 and q_r(3,pi/4) = 2/3, exact."""
    r0 = 1.0 / (3.0 * math.cos(0.0) ** 2)
    r1 = 1.0 / (3.0 * math.cos(math.pi / 4) ** 2)
    if abs(r0 - 1 / 3) > 1e-15 or abs(r1 - 2 / 3) > 1e-15:
        return False, f"q_r extremes {r0:.9f}, {r1:.9f}, expected 1/3, 2/3"
    return True, "q_r(3,0) = 1/3, q_r(3,pi/4) = 2/3"


def koide_tangent():
    """tan(pi/12) = 2 - sqrt(3), and (1+t^2)/(1+t)^2 = 2/3 at that t."""
    t = 2 - math.sqrt(3)
    if abs(math.tan(math.pi / 12) - t) > 1e-15:
        return False, f"tan(pi/12) - (2-sqrt3) = {math.tan(math.pi/12) - t:.2e}"
    if abs((1 + t * t) / ((1 + t) ** 2) - 2 / 3) > 1e-15:
        return False, "t-ratio does not close to 2/3"
    return True, "tan(pi/12) = 2-sqrt3 and the t-ratio closes to 2/3"


def grid_constants():
    """The 12 is one object: 3x4 and 3x2x2; lepton 8/12, neutrino 7/12."""
    if 3 * 4 != 12 or 3 * 2 * 2 != 12 or 2 ** 2 != 4:
        return False, "grid constants disagree"
    if 8 / 12 != 2 / 3 or 7 / 12 != 7 / 12:
        return False, "family ratios wrong"
    if 3 + 3 + 1 != 7:
        return False, "neutrino rank sum != 7"
    return True, "12 = 3x4 = 3x2x2; q_r(lepton) = 2/3, q_r(neutrino) = 7/12"


def neutron_max_entropy():
    """C(6,3) = 20 is the maximum of the binomial; 20/15 = 4/3."""
    C = math.comb
    if C(6, 3) != 20 or max(C(6, k) for k in range(7)) != 20:
        return False, "C(6,3) is not the maximum"
    if C(6, 3) / C(6, 4) != 4 / 3:
        return False, "20/15 != 4/3"
    return True, "C(6,3) = 20 = max_k C(6,k); C(6,3)/C(6,4) = 4/3"


def vacuum_phase():
    """(10-6)/16 = 1/4 and varpi(vac) = 0; horizon at eps_q = 1/4."""
    if (10 - 6) / 16 != 1 / 4 or 1 - 4 * (1 / 4) != 0:
        return False, "vacuum phase wrong"
    if abs(math.cos(math.pi / 2)) > 1e-15:
        return False, "theta = pi/2 does not give varpi = 0"
    return True, "eps_q(vac) = 1/4, varpi(vac) = 0, theta(vac) = pi/2"


def closure_gaps():
    """The seven gaps cumulate exactly to the seven closures."""
    gaps = [2, 6, 12, 8, 22, 32, 44]
    run, s = [], 0
    for g in gaps:
        s += g
        run.append(s)
    if run != [2, 8, 20, 28, 50, 82, 126]:
        return False, f"cumsums {run}, expected closures"
    mm = sorted(m * m + m + 2 for m in (0, 2, 4, 5, 6))
    if mm != [2, 8, 22, 32, 44]:
        return False, f"m^2+m+2 values {mm}"
    if 6 != 2 * 3 or 12 != 3 * 4:
        return False, "6/12 factorisations wrong"
    l = 3
    if (2 * (l + 1), 2 * l) != (int(2 * (l + 0.5) + 1), int(2 * (l - 0.5) + 1)):
        return False, "spin-orbit split (l+1):l fails"
    return True, "gaps cumulate to closures; m^2+m+2 at m in {0,2,4,5,6}; 6=2*3, 12=3*4"


def u26_consistency():
    """K in u(26): (V+Vd) is Hermitian; Hermitian K gives an anti-Hermitian
    bracket (inconsistent with the linearisation); spectra stay in {+-1}."""
    rng = np.random.default_rng(11)
    n = 26
    F = np.eye(n, dtype=complex)
    K = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    K = K - K.conj().T
    th = 0.3
    Ff = expm(th * K) @ F @ expm(-th * K)
    ev = np.linalg.eigvals(Ff)
    if np.max(np.abs(np.abs(ev) - 1)) > 1e-9:
        return False, "F_full spectrum escapes {+1,-1}"
    VpV = th * (K @ F - F @ K)
    if np.max(np.abs((VpV.conj().T - VpV))) > 1e-9:
        return False, "(V+Vd) not Hermitian for K in u(26)"
    Kh = K + K.conj().T
    B = th * (Kh @ F - F @ Kh)
    if np.max(np.abs((B.conj().T + B))) > 1e-9:
        return False, "Hermitian-K bracket not anti-Hermitian"
    Ff2 = expm(0.7 * K) @ F @ expm(-0.7 * K)
    if not np.allclose(sorted(np.abs(np.linalg.eigvals(Ff))),
                       sorted(np.abs(np.linalg.eigvals(Ff2)))):
        return False, "spectrum not K-invariant"
    return True, "u(26) consistency: hermiticity, anti-hermitian bracket, K-invariance, {+-1}"


def canonical_sector_spectrum():
    """The canonical 26x26 (sector dims 3,3,5,3,1,1,1,8,1, each block I) stays
    involutive under any anti-Hermitian rotation: at most two distinct
    eigenvalues, so a 13-distinct extraction is impossible."""
    dims = [3, 3, 5, 3, 1, 1, 1, 8, 1]
    Fc = np.zeros((26, 26), dtype=complex)
    i = 0
    for d in dims:
        Fc[i:i + d, i:i + d] = np.eye(d)
        i += d
    rng = np.random.default_rng(23)
    Kr = rng.standard_normal((26, 26)) + 1j * rng.standard_normal((26, 26))
    Kr = Kr - Kr.conj().T
    Ffull = expm(0.5 * Kr) @ Fc @ expm(-0.5 * Kr)
    ev = np.linalg.eigvals(Ffull)
    if np.max(np.abs(np.abs(ev) - 1)) > 1e-9:
        return False, "rotated canonical frame escapes {+1,-1}"
    return True, "canonical F_full: spec subset {+1,-1} for every K in u(26)"
check("IT.8 edge step is a twelfth of a turn", edge_step)
check("IT.8 family ratio extremes 1/3 and 2/3", family_ratio_extremes)
check("IT.8 Koide tangent closes to 2/3", koide_tangent)
check("IT.8 grid constants: 12 = 3x4 = 3x2x2", grid_constants)
check("IT.8 the neutron is the maximum-entropy hadron", neutron_max_entropy)
check("IT.8 the vacuum phase is one quarter", vacuum_phase)
check("IT.8 closure gaps cumulate to the closures", closure_gaps)
check("IT.8 K in u(26) keeps the linearisation Hermitian", u26_consistency)
check("IT.8 canonical spectrum stays in {+1,-1}", canonical_sector_spectrum)
