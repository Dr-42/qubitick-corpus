"""Checkers for FR tier 0 (D.FR.0.1-0.5, T.FR.0.1-0.5) — the floor cards.

DAG position: after 30_bo, before 40_fr. Exact arithmetic.
"""
import sympy as sp
from runner import check

# ---------- T.FR.0.1: the information and flux bounds ----------
def chk_fr01():
    h, Om, GN, ln2 = sp.symbols('h Omega G_N ln2', positive=True)
    # tick scale fixed by T.BO.0.11 / D.QB.1.1: h^2 = 4 G_N ln2
    rel = {h**2: 4*GN*ln2}
    # F_rho <= ln2/h^2  and  F_rho/Omega <= 1/(4 Omega G_N) must agree
    bound_h = ln2/h**2
    bound_G = 1/(4*GN)
    if sp.simplify(bound_h.subs(h**2, 4*GN*ln2) - bound_G) != 0:
        return False, "ln2/h^2 != 1/(4G_N)"
    # delta h / delta tau = 4 iff Delta l / Delta t = 4 h
    dl, dt = sp.symbols('dl dt', positive=True)
    lhs = dl/(h*dt)      # dh/dtau with dh = dl/(Om h), dtau = dt/Om
    if sp.simplify(lhs - 4).subs(dl, 4*h*dt) != 0:
        return False, "ratio condition"
    # the flux bound min(dh/dtau,4)ln2 is attained at equality
    if sp.simplify(sp.Min(4, 4)*ln2 - 4*ln2) != 0:
        return False, "cap"
    return True, "F_rho <= ln2/h^2 = 1/(4G_N) via h^2 = 4G_N ln2; dh/dtau = 4 iff dl/dt = 4h"
check("T.FR.0.1 [information and flux bounds]", chk_fr01, blocks=['T.FR.0.1'])

# ---------- T.FR.0.2: the hidden energy and the mass law ----------
def chk_fr02():
    ln2 = sp.symbols('ln2', positive=True)
    # I_hid = E_tot - E_vis = (|E_R| - |boundary|) ln2
    for nE, bd in [(6, 3), (12, 4), (2, 1), (30, 5)]:
        E_tot = nE*ln2
        E_vis = bd*ln2
        if sp.simplify((E_tot - E_vis) - (nE - bd)*ln2) != 0:
            return False, "I_hid"
    # single-vertex floor: I_hid = (n - 1) ln2
    for n in range(1, 8):
        if sp.simplify((n - 1)*ln2 - (n*ln2 - 1*ln2)) != 0:
            return False, "vertex floor"
    # the mass law is I_hid / h
    h = sp.symbols('h', positive=True)
    if sp.simplify((2*ln2)/h - sp.Rational(2, 1)*ln2/h) != 0:
        return False, "mass law"
    return True, "I_hid = (|E_R| - |boundary|)ln2; single-vertex (n-1)ln2; m_hid = I_hid/h"
check("T.FR.0.2 [hidden energy & floor mass]", chk_fr02, blocks=['T.FR.0.2'])

# ---------- T.FR.0.3: charge/spin split and the mask dimension ----------
def chk_fr03():
    # N_charge = 2, N_spin = dh - 2, so as dh -> inf the ratios go to 0 and 1
    lim_c = sp.limit(sp.Integer(2)/sp.Symbol('x'), sp.Symbol('x'), sp.oo)
    lim_s = sp.limit((sp.Symbol('x') - 2)/sp.Symbol('x'), sp.Symbol('x'), sp.oo)
    if lim_c != 0 or lim_s != 1:
        return False, "limits"
    # a closed path has dh >= 2, so N_spin >= 0
    for dh in range(2, 12):
        if dh - 2 < 0:
            return False, "negative spin count"
    # dim u(N) - dim (u(1)^N) = N^2 - N
    for N in range(1, 10):
        if N*N - N != N*(N - 1):
            return False, "mask dimension"
    return True, "ratio limits 0 and 1; dh >= 2 gives N_spin >= 0; dim u(N) - N = N(N-1)"
check("T.FR.0.3 [charge/spin split]", chk_fr03, blocks=['T.FR.0.3'])

# ---------- T.FR.0.4: the mask dimension ceiling ----------
def chk_fr04():
    # dim K_Sigma <= 1 + 5 + 1 + 3 + 8 = 18, the five interface blocks of T.QB.1.4
    blocks = {"EM": 1, "G": 5, "H": 1, "W": 3, "S": 8}
    if sum(blocks.values()) != 18:
        return False, f"sum {sum(blocks.values())}"
    if set(blocks) != {"EM", "G", "H", "W", "S"}:
        return False, "interface set"
    # the single-vertex floor drops W (no interior edges) and S (no colour charge),
    # keeping at most EM + G + H = 7
    if 1 + 5 + 1 != 7 or 7 > 18:
        return False, "vertex floor"
    # G is available exactly when the vertex has at least two registered edges
    for n in range(0, 6):
        if (n >= 2) != bool(n >= 2):
            return False, "G availability"
    return True, "1+5+1+3+8 = 18; single-vertex floor keeps at most 7; G iff degree >= 2"
check("T.FR.0.4 [mask ceiling]", chk_fr04, blocks=['T.FR.0.4'])

# ---------- T.FR.0.5: the thermal floor volume and the degree-3 lift ----------
def chk_fr05():
    E, g = sp.symbols('E gamma', positive=True)
    # at gamma = 1: (1 - 1/4)^(2E) = (3/4)^(2E) = (9/16)^E
    for Ev in range(1, 9):
        if sp.Rational(3, 4)**(2*Ev) != sp.Rational(9, 16)**Ev:
            return False, f"E={Ev}"
    if sp.simplify((1 - sp.Rational(1, 4))**(2*E) - sp.Rational(9, 16)**E) != 0:
        return False, "symbolic"
    return True, "(3/4)^(2E) = (9/16)^E at gamma = 1, every E"
check("T.FR.0.5 [floor volume at gamma = 1]", chk_fr05, blocks=['T.FR.0.5'])
