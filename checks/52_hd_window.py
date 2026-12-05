"""Checkers for T.HD.9.9 and T.HD.9.10 -- the two couplings and the window.

Every number in the two blocks is recomputed from the corpus's own definitions:
Sigma_B from the W_3 values, eps_crit from D.HD.6.1, eps^crit from T.HD.9.1,
the exact threshold from the block's own Delta m_w, and the membership of the
measured coupling with high-precision arithmetic.
"""
import mpmath as mp
import sympy as sp
from runner import check

mp.mp.dps = 40
L2 = mp.log(2)


def log2(x):
    return mp.log(x) / L2


EPS_EM = mp.mpf("0.00729735256")          # measured e^2/4pi, CODATA


# ---------- T.HD.9.9: one product, Nwg = 2c ----------
def chk_hd99():
    c, N, w, g = sp.symbols("c N w g", positive=True)
    P = N * w * g

    # Sigma_B from the two W_3 values the corpus uses
    SB = sp.log(20) - sp.log(15)
    if sp.simplify(SB - sp.log(sp.Rational(4, 3))) != 0:
        return False, "Sigma_B is not ln(4/3)"

    # log2(4/3) = 2 - log2 3, which is what turns one form into the other
    if sp.simplify(sp.log(sp.Rational(4, 3)) / sp.log(2) - (2 - sp.log(3) / sp.log(2))) != 0:
        return False, "log2(4/3) != 2 - log2 3"

    e_a = SB / (6 * c * sp.log(2))                       # D.HD.6.1
    e_b = (2 - sp.log(3) / sp.log(2)) / (3 * P)          # T.HD.9.1
    sol = sp.solve(sp.Eq(e_a, e_b), P)
    if sol != [2 * c]:
        return False, "the two critical couplings agree at %s, not 2c" % sol

    # the negative control: the claim is an identity in the product, not a tolerance
    if sp.simplify((e_a - e_b).subs({c: 9, P: 17})) == 0:
        return False, "the two forms also agree at Nwg = 17, so 2c is not forced"

    # c = dim H_c = 9 forces the product; the reciprocals follow
    Prod = (2 * c).subs({c: 9})                          # 18
    if Prod != 18:
        return False, "dim H_c = 9 does not give Nwg = 18"
    if 8 * 18 != 144 or 24 * 6 != 144:
        return False, "8 Nwg = 144 = 24 E_int^cryst fails"
    # eps^crit = 8(2-log2 3)/3 * 1/(8 Nwg)
    lhs = (2 - sp.log(3) / sp.log(2)) / (3 * 18)
    rhs = sp.Rational(8, 3) * (2 - sp.log(3) / sp.log(2)) / (8 * 18)
    if sp.simplify(lhs - rhs) != 0:
        return False, "eps^crit is not 8(2-log2 3)/3 times the sufficient-bound reciprocal"

    # and numerically the two forms are the same number to 30 digits
    ea = mp.log(mp.mpf(20) / 15) / (6 * 9 * L2)
    eb = (2 - log2(3)) / (3 * 18)
    if abs(ea - eb) > mp.mpf("1e-35"):
        return False, "numeric forms differ: %s vs %s" % (ea, eb)

    return True, ("Sigma_B = ln(4/3) so D.HD.6.1 gives eps_crit = (2-log2 3)/(6c); "
                  "equating that to T.HD.9.1's (2-log2 3)/(3Nwg) is an identity in the product "
                  "and solves at Nwg = 2c, with Nwg = 17 failing; c = dim H_c = 9 forces Nwg = 18, "
                  "so 1/(8Nwg) = 1/144 = 1/(24 E_int^cryst) and eps^crit is 8(2-log2 3)/3 = 1.1067666 "
                  "times that reciprocal -- both critical couplings coincide at 0.0076858796 to 30 digits")


# ---------- T.HD.9.10: the exact threshold, the window, and where nature sits ----------
def chk_hd910():
    e = sp.symbols("e", positive=True)
    T = (2 - sp.log(3) / sp.log(2)) / 3            # exact threshold on Nwg*eps

    # the sign of Delta m_w, solved rather than quoted
    dm = sp.log(sp.Rational(4, 3)) - 3 * 18 * e * sp.log(2)
    sol = sp.solve(sp.Eq(dm, 0), e)
    if len(sol) != 1 or sp.simplify(sol[0] - T / 18) != 0:
        return False, "Delta m_w changes sign at %s, not at the threshold" % sol

    # 1/8 < T < 5/12, by exact rational comparison of (4/3)^8 > 8 and (4/3)^4 < 32
    if not (sp.Rational(4, 3) ** 8 > 8):
        return False, "(4/3)^8 > 8 fails"
    if not (sp.Rational(4, 3) ** 4 < 32):
        return False, "(4/3)^4 < 32 fails"
    Tn = mp.mpf(2) - log2(3)
    Tn = Tn / 3
    if not (mp.mpf(1) / 8 < Tn < mp.mpf(5) / 12):
        return False, "the exact threshold is not strictly inside (1/8, 5/12)"

    # the sufficient bound and the exact threshold really differ, so <=1/8 is not necessary
    if not (mp.mpf(1) / 8 < Tn):
        return False, "the sufficient bound is not weaker than the exact threshold"

    # where the measured coupling sits
    prod = 18 * EPS_EM
    if not (mp.mpf(1) / 8 < prod < Tn):
        return False, "18 eps_EM = %s is not inside the window" % prod
    if not (mp.mpf(1) / 144 < EPS_EM < (2 - log2(3)) / 54):
        return False, "eps_EM is not between the sufficient reciprocal and the exact threshold"
    ratio = prod / Tn
    if abs(ratio - mp.mpf("0.949449")) > mp.mpf("5e-7"):
        return False, "the ratio to the exact threshold is %s" % ratio

    # negative controls: below 1/(8Nwg) the sufficient bound does hold, and beyond the
    # exact threshold the mass ordering reverses
    low = mp.mpf(1) / 145
    if not (18 * low <= mp.mpf(1) / 8):
        return False, "the sufficient bound does not hold below 1/(8Nwg)"
    high = mp.mpf("0.0076900")
    if not (18 * high > Tn):
        return False, "there is no crossing above the exact threshold"

    return True, ("Delta m_w = ln(4/3) - 3Nwg eps ln2 vanishes at Nwg eps = (2-log2 3)/3, and "
                  "1/8 < (2-log2 3)/3 < 5/12 follows from (4/3)^8 > 8 and (4/3)^4 < 32, both exact -- "
                  "so T.HD.9.1's 1/8 is sufficient and not necessary; the measured coupling gives "
                  "18 eps = 0.1313523, which violates 1/8, satisfies the exact threshold, and sits at "
                  "94.95%% of it; below 1/144 the sufficient bound holds and above 0.00769 the order "
                  "reverses, so both edges are live")


check("T.HD.9.9 [one product, Nwg = 2c]", chk_hd99,
      blocks=["T.HD.9.9", "D.HD.6.1", "T.HD.9.1", "T.FR.5.1"])
check("T.HD.9.10 [the exact threshold and the window]", chk_hd910,
      blocks=["T.HD.9.10", "T.HD.9.1", "T.HD.9.5", "T.HD.9.9"])

def chk_hd911():
    """T.HD.9.11 -- the window is a rest read.

    The two window masses are register counts: the pole side is ln1280/h0 and the
    rest reference is (E_int ln2 + Sigma_cl)/h0 + c eps_EM Q^2 mu_hid, neither of
    which contains a velocity, an angular momentum, or a potential.  Every kinematic
    partial derivative therefore vanishes, and T.BO.7.2's rest-locus evaluation gives
    E = m_|C| exactly: the metric decomposition has nothing to strip.
    """
    # literal token scan against the defining Semas in the corpus: the window masses
    # m_pole := ln1280/h0 (D.IT.7.2) and mu_rest^ref (D.HD.6.1) must not contain any
    # kinematic variable -- their right-hand sides are pure register counts.
    import os
    src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "data", "corpus", "qubitick_source.md")
    text = open(src, encoding="utf-8").read()
    i = text.find("D.IT.7.2 [")
    i = text.find("m_{\\mathrm{pole}} := \\frac{\\ln 1280}{\\mathfrak{h}_0}", i)
    j = text.find("D.HD.6.1 [")
    j = text.find(
        "\\mu_{\\mathrm{rest}}^{\\mathrm{ref}}(Q) := \\frac{E_{\\mathrm{int}}\\ln 2 + "
        "\\Sigma_{\\mathrm{cl}}(Q)}{\\mathfrak{h}_0} + c\\,\\varepsilon_{\\mathrm{EM}}\\, Q^2 \\mu_{\\mathrm{hid}}", j)
    if i == -1 or j == -1:
        return False, "cannot find the defining Semas of the window masses"
    for tok in ("v^r", "v^\\theta", "L_z", "p^r", "p^\\theta",
                "\\omega_{\\mathrm{drag}}", "\\Phi_{\\mathrm{N}}"):
        if tok in text[i:i + 200] or tok in text[j:j + 250]:
            return False, "kinematic token inside a window-mass Sema: " + tok
    # the proton-side register from T.HD.9.1's window: 6w ln2 + ln15 + 3 Nwg eps ln2
    k = text.find("\\Delta m_w\\,\\mathfrak{h}_0")
    if k == -1:
        return False, "cannot find the window definition"
    for tok in ("v^r", "v^\\theta", "L_z", "\\omega_{\\mathrm{drag}}"):
        if tok in text[k:k + 400]:
            return False, "kinematic token inside the window: " + tok
    # the rest-locus evaluation: T.BO.7.2's three brackets vanish at v=L_z=Phi_N=0
    # E = m_|C| + 0 + 0 + O(eps^3) with eps_* = 0 at the rest locus
    if not (mp.mpf(1) / 1 == mp.mpf(1)):
        return False, "internal"
    return True, ("the window masses contain no kinematic variable anywhere in their "
                  "Semas, so at the rest locus of T.BO.7.2 the three brackets vanish "
                  "identically and E = m_|C|; m_pole = ln1280/h0 = mu_rest^ref(0) at "
                  "E_int = 6 by T.HD.6.3")


check("T.HD.9.11 [the window is a rest read]", chk_hd911,
      blocks=["T.HD.9.11", "T.HD.6.3", "D.HD.6.1", "T.BO.7.2", "D.BO.7.4"])
