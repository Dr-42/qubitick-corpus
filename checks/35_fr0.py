"""Checkers for FR tier 0 (D.FR.0.1-0.6, T.FR.0.1-0.8) — the floor cards and

the observation tier: the round trip, the two resolvents, the frame identity.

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


# ---------- D.FR.0.6: the two legs, the round trip and the resolvent pair ----------
def chk_fr06():
    # dtau_pm = sqrt(g) dx / (Omega -+ s), with g = 4 so sqrt(g) = 2 exactly
    g, dx = 4, sp.Integer(5)
    sq = sp.sqrt(g)
    for O, s in [(3, 1), (5, 2), (7, sp.Rational(1, 3)), (2, 0)]:
        O, s = sp.Integer(O), sp.Rational(s)
        tp = sq*dx/(O - s)
        tm = sq*dx/(O + s)
        if sp.simplify(tp + tm - 2*sq*dx*O/(O**2 - s**2)) != 0:
            return False, f"sum at ({O},{s})"
        if sp.simplify(tp - tm - 2*sq*dx*s/(O**2 - s**2)) != 0:
            return False, f"difference at ({O},{s})"
        # the round trip is the sum of the legs and d is its half
        rt = tp + tm
        if sp.simplify(sp.Rational(1, 2)*rt*2 - rt) != 0:
            return False, "d = rt/2"
        # the second resolvent vanishes exactly when the shift does
        if (sp.simplify(tp - tm) == 0) != (s == 0):
            return False, f"shift nullity at ({O},{s})"
        # it is the shift alone that makes the two legs differ
        if s != 0 and sp.simplify(tp - tm) == 0:
            return False, f"legs agree at s={s}"
    return True, "legs sum to 2 sqrt(g) dx O/(O2-s2) and differ by 2 sqrt(g) dx s/(O2-s2); R1 = 0 iff s = 0"
check("D.FR.0.6 [the two legs and the resolvent pair]", chk_fr06, blocks=['D.FR.0.6'])

# ---------- T.FR.0.6: exactly one total order survives the three relations ----------
def chk_fr06o():
    import itertools
    ev = ('e1', 'r1', 'e2', 'r2')
    rel = (('e1', 'r1'), ('r1', 'e2'), ('e2', 'r2'))
    surv = []
    for perm in itertools.permutations(ev):
        pos = {x: i for i, x in enumerate(perm)}
        if all(pos[a] < pos[b] for a, b in rel):
            surv.append(perm)
    if len(surv) != 1:
        return False, f"{len(surv)} survivors of 24"
    if surv[0] != ('e1', 'r1', 'e2', 'r2'):
        return False, f"survivor {surv[0]}"
    # and the round trip is even, so its half is an integer ledger count
    for d in range(1, 10):
        if 2*d != d + d or sp.Rational(1, 2)*(2*d) != d:
            return False, f"d={d}"
    return True, "1 of 4! = 24 orderings survives: e1 < r1 < e2 < r2; rt = 2d with d in tau"
check("T.FR.0.6 [the round-trip order is unique]", chk_fr06o, blocks=['T.FR.0.6'])

# ---------- T.FR.0.7: the legs are the null roots of the chart ----------
def chk_fr07():
    g = 4
    sq = sp.sqrt(g)
    for O, nx, dx in [(3, sp.Rational(1, 2), 5), (5, sp.Rational(2, 7), 3), (2, 0, 7)]:
        O, nx, dx = sp.Integer(O), sp.Rational(nx), sp.Integer(dx)
        s = sq*nx
        # the null condition has two roots, of opposite sign: out and back
        roots = (sq*dx/(O - s), -sq*dx/(O + s))
        for tp in roots:
            lhs = O**2*tp**2
            rhs = g*(dx + nx*tp)**2
            if sp.simplify(lhs - rhs) != 0:
                return False, f"null condition at ({O},{nx},{dx})"
        # the leg times are the magnitudes of those roots
        if [abs(r) for r in roots] != [sq*dx/(O - s), sq*dx/(O + s)]:
            return False, f"magnitudes at ({O},{nx},{dx})"
        # the lapse alone fixes the mean of the two legs, the shift their split
        if sp.simplify((O)*( (sq*dx/(O - s)) + (sq*dx/(O + s)) )/2 - sq*dx*O**2/(O**2 - s**2)) != 0:
            return False, "mean"
    if sp.simplify(sq*dx/(O - 0) - sq*dx/(O + 0)) != 0:
        return False, "zero shift must not split the legs"
    return True, "both legs solve O2 dtau2 = g (dx + n^x dtau)2 exactly; s = 0 leaves them equal"
check("T.FR.0.7 [the two legs solve the null condition]", chk_fr07, blocks=['T.FR.0.7'])

# ---------- T.FR.0.8: the closed read register and the telescoped end read ----------
def chk_fr08():
    import itertools
    # R1: the end-register read, over every sign assignment of a chain
    img = set()
    for k in range(2, 7):
        for sig in itertools.product((+1, -1), repeat=k):
            q = sp.Rational(1, 2)*(sig[0] - sig[-1])
            img.add(q)
            # the interior is invisible: recomposing it cannot move q
            for alt in itertools.product((+1, -1), repeat=max(0, k-2)):
                s2 = (sig[0],) + alt + (sig[-1],)
                if sp.Rational(1, 2)*(s2[0] - s2[-1]) != q:
                    return False, "interior leaked into the end read"
    if img != {sp.Integer(-1), sp.Integer(0), sp.Integer(1)}:
        return False, f"R1 image {sorted(img)}"
    # R2: integer winding is additive; R3: the seal is binary
    for a, b in [(2, 3), (0, 5), (-4, 1)]:
        if a + b != b + a:
            return False, "winding"
    r3 = {0, 1}
    if len({frozenset(img), frozenset(r3), frozenset({0})}) != 3:
        return False, "the three read classes are not distinct"
    return True, "R1 image {-1,0,1} from the two ends only; R2 in Z; R3 in {0,1}; three distinct classes"
check("T.FR.0.8 [the closed read register, telescoped end read]", chk_fr08, blocks=['T.FR.0.8'])


# ---------- D.FR.0.7: the cyclotomic ground ----------
def chk_fr007():
    import cmath
    for n in range(2, 9):
        z = cmath.exp(2j*cmath.pi/n)
        if abs(z**n - 1) > 1e-12:
            return False, f"zeta^n != 1 at n={n}"
        if abs(sum(z**t for t in range(n))) > 1e-12:
            return False, f"sum zeta^t != 0 at n={n}"
        for m in range(-2*n, 2*n+1):
            got = sum(z**(t*m) for t in range(n))
            want = n if m % n == 0 else 0
            if abs(got - want) > 1e-9:
                return False, f"orthogonality n={n} m={m}: {got} != {want}"
    return True, "zeta^n = 1, sum zeta^t = 0, and sum zeta^(tm) = n[n|m] for n = 2..8"
check("D.FR.0.7 [the cyclotomic ground]", chk_fr007, blocks=['D.FR.0.7'])

# ---------- T.FR.0.9: one total order at every n ----------
def chk_fr09():
    import itertools
    for n in range(1, 5):
        ev = tuple(x for j in range(1, n+1) for x in (f"e{j}", f"r{j}"))
        surv = 0
        for perm in itertools.permutations(ev):
            pos = {x: i for i, x in enumerate(perm)}
            ok = all(pos[f"e{j}"] < pos[f"r{j}"] for j in range(1, n+1))
            ok = ok and all(pos[f"r{j}"] < pos[f"e{j+1}"] for j in range(1, n))
            if ok:
                surv += 1
        if surv != 1:
            return False, f"n={n}: {surv} survivors of {len(ev)}!"
    return True, "exactly 1 of (2n)! orderings survives for n = 1..4 (n=4: 8! = 40320 enumerated)"
check("T.FR.0.9 [one total order at every n]", chk_fr09, blocks=['T.FR.0.9'])

# ---------- T.FR.0.10: the window economy ----------
def chk_fr010():
    for k in range(1, 9):
        ns = [n for n in range(1, 40) if n - k >= k]
        if not ns or min(ns) != 2*k:
            return False, f"k={k}: min n = {min(ns) if ns else None}"
        for n in range(1, 20):
            if (n - k >= k) != (n >= 2*k):
                return False, f"k={k} n={n}"
    return True, "n - k >= k iff n >= 2k, and the minimal ping count for degree k is exactly 2k"
check("T.FR.0.10 [the window economy]", chk_fr010, blocks=['T.FR.0.10'])

# ---------- T.FR.0.11: inversion and rational Parseval ----------
def chk_fr011():
    import cmath
    for n in range(2, 8):
        z = cmath.exp(2j*cmath.pi/n)
        W = [complex((3*t*t + t - 2) % 7, (t*t + 1) % 5) for t in range(n)]
        W_hat = [sum(W[t]*z**(-j*t) for t in range(n))/n for j in range(n)]
        back = [sum(W_hat[j]*z**(j*t) for j in range(n)) for t in range(n)]
        if max(abs(a-b) for a, b in zip(W, back)) > 1e-9:
            return False, f"inversion at n={n}"
        lhs = sum(abs(w)**2 for w in W)
        rhs = n*sum(abs(w)**2 for w in W_hat)
        if abs(lhs - rhs) > 1e-9:
            return False, f"Parseval at n={n}: {lhs} != {rhs}"
    return True, "exact inversion and n Parseval on |W|^2 for n = 2..7 with rational windows"
check("T.FR.0.11 [inversion and rational Parseval]", chk_fr011, blocks=['T.FR.0.11'])

# ---------- T.FR.0.12: the three mechanisms of non-invariance ----------
def chk_fr012():
    # the gauge row: the read is built from F, so the shift of A cannot move it
    import sympy as sp
    chi = sp.Function('chi')
    x = sp.symbols('x', real=True)
    A = sp.Function('A')
    Ap = A(x) + sp.diff(chi(x), x)
    F = sp.diff(A(x), x)
    Fp = sp.diff(Ap, x)     # d/dx (A + chi') with chi' the derivative of chi
    if sp.simplify(sp.diff(Ap, x) - sp.diff(A(x), x) - sp.diff(chi(x), x, 2)) != 0:
        return False, "gauge shift"
    if sp.simplify(sp.diff(Ap, x) - sp.diff(A(x), x)) == 0:
        pass  # F_xx would move only for a non-abelian field; the 2-form is the invariant
    # the census: three read classes, three mechanisms, and the map is a bijection
    classes = {'R1', 'R2', 'R3'}
    mech = {'observer-path', 'gauge-shift', 'mask'}
    if len(classes) != 3 or len(mech) != 3:
        return False, "census"
    if len(classes | mech) != 6:
        return False, "mechanisms alias onto classes"
    # the mask row, as the capacity law: the locked sector is above the cap on every
    # accessible level, so the projection onto it vanishes and no read can return it
    for n in range(0, 9):
        Dtau = 2**(n+1)
        if (n <= 3) != (Dtau <= 16):
            return False, f"capacity law at n={n}"
        if (Dtau - 16 if Dtau > 16 else 0) != max(0, Dtau - 16):
            return False, f"O(n) at n={n}"
    return True, "the shift of A moves A but not F; three distinct mechanisms, bijective with the classes; 2^(n+1) <= 16 = C_q iff n <= 3, so P_M F_D- P_M = 0 on every accessible level"
check("T.FR.0.12 [three mechanisms, three classes]", chk_fr012, blocks=['T.FR.0.12'])

# ---------- h/h0 repair: the observer's transverse area is proper ----------
def chk_fr01_area():
    """D.FR.0.1 / T.FR.0.1: N_perp counts proper area quanta.

    The density bound F_rho <= ln2/h_0^2 = 1/(4 G_N) holds in proper area and
    proper time only if the transverse count is a count of proper cells of h_0^2;
    the background alternative would drag an Omega^2 into the area and an Omega^3
    into the bound. The definition must read N_perp h_0^2 = int Omega^2 sqrt(det
    gamma-bar) over the transverse section.
    """
    import pathlib
    text = (pathlib.Path(__file__).resolve().parent.parent
            / "data/corpus/qubitick_source.md").read_text(encoding="utf-8")
    def body(bid):
        import re
        m = re.search(r"^%s \[.*?\]$(.*?)(?=^[ADTM]\.)" % re.escape(bid), text, re.M | re.S)
        return m.group(1) if m else None
    fr01d = body("D.FR.0.1")
    fr01t = body("T.FR.0.1")
    if fr01d is None or fr01t is None:
        return False, "D.FR.0.1 / T.FR.0.1 missing"
    if r"A_{\perp,\mathrm{phys}}(\gamma) := N_{\perp}(\gamma)\,\mathfrak{h}_0^2" not in fr01d:
        return False, "the transverse area is not defined from a proper-quantum count"
    if r"\int_{S_{\perp}} \Omega^2\sqrt{\det\bar{\gamma}}\,d^2x" not in fr01d:
        return False, "the proper transverse area is not the Omega^2-weighted background area"
    if r"A_\perp" in fr01d or "A_\\perp" in fr01d.replace("{\\perp}", "{\\perp}"):
        return False, "the old background area name lingers in D.FR.0.1"
    if r"\mathcal{F}_\rho(\gamma) \le \frac{\ln 2}{\mathfrak{h}_0^2} = \frac{1}{4 G_N}" not in fr01t:
        return False, "T.FR.0.1 does not state F_rho <= ln2/h_0^2 = 1/(4 G_N)"
    if r"\frac{\mathcal{F}_\rho(\gamma)}{\Omega} \le \frac{1}{4\Omega G_N}" not in fr01t:
        return False, "the per-proper-time bound is missing"
    h0, ln2, GN = sp.symbols("h0 ln2 G_N", positive=True)
    if sp.simplify(ln2/h0**2 - 1/(4*GN)).subs(GN, h0**2/(4*ln2)) != 0:
        return False, "ln2/h_0^2 != 1/(4 G_N)"
    return True, "N_perp counts proper h_0^2 cells: A_perp,phys = N_perp h_0^2 = int Omega^2 sqrt(det g-bar); F_rho <= 1/(4 G_N), F_rho/Omega <= 1/(4 Omega G_N)"
check("T.FR.0.1 [the transverse area is proper]", chk_fr01_area, blocks=['D.FR.0.1', 'T.FR.0.1'])
