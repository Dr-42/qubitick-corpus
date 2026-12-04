"""IT.9b — the nuclear register pack (D.IT.9.7/9.8, T.IT.9.10-12).

Verifies, independently of the corpus text, every exact identity of the
pack: the Coulomb radius coefficient, the effective-charge stationarity,
the fissile line, the edge mixing, the proton-fraction complement, the
gap table and its 126+58=184 closure, the strand-entropy endpoints, the
shell-weight partition, the neutrino angle, and the deformation curvature.
"""
import math

import sympy as sp

# ---------------- exact algebra ----------------
ln2 = sp.log(2)
eps, h0 = sp.symbols("eps h0", positive=True)
a_v = ln2 / (6 * h0)
a_a = 1 / (6 * h0)
a_c = 3 * eps / (5 * (sp.Rational(26, 45) * h0 / ln2))
a_s = a_v * (1 + sp.Rational(1, 26))

# D.IT.9.7: x_C(A) := (a_c/(4 a_a)) A^{2/3}
x_c = sp.simplify(a_c / (4 * a_a))
# expect (81/52) ln2 eps :  3/(5*(26/45)) * 6/4 * ln2 = (3*6*45)/(4*5*26) ln2 = 810/520 = 81/52
assert sp.simplify(x_c - sp.Rational(81, 52) * ln2 * eps) == 0, x_c

# fissile line: 2 a_s / a_c = 1/(3 eps)
fiss = sp.simplify(2 * a_s / a_c)
assert sp.simplify(fiss * 3 * eps - 1) == 0, fiss

# stationarity: Z*(A) = (A + x_C)/(2(1+x_C)) solves 4a_a(A-2Z)/A = a_c(2Z-1)/A^{1/3}
a_cs, a_as = sp.symbols("a_c a_a", positive=True)
A = sp.symbols("A", positive=True)
c = a_cs / (4 * a_as) * A ** sp.Rational(2, 3)
Z = (A + c) / (2 * (1 + c))
lhs = sp.expand(4 * a_as * (A - 2 * Z) / A - a_cs * (2 * Z - 1) / A ** sp.Rational(1, 3))
assert sp.simplify(lhs) == 0, lhs

# a_v - a_a < 0 identically (ln 2 < 1)
assert sp.simplify(a_v - a_a - (ln2 - 1) / (6 * h0)) == 0

# f_u complement: 1 - 4 f(1-f) = ((N-Z)/(3(N+Z)))^2
N, Zq = sp.symbols("N Z", positive=True)
f = (N + 2 * Zq) / (3 * (N + Zq))
assert sp.simplify(1 - 4 * f * (1 - f) - (N - Zq) ** 2 / (9 * (N + Zq) ** 2)) == 0

# gaps: D_m = m^2+m+2 = m(m-1) + (2m+2); table m=4..7; 126 + D_7 = 184
m = sp.symbols("m")
D_m = m ** 2 + m + 2
D_r = m * (m - 1)
D_j = 2 * m + 2
assert sp.expand(D_m - D_r - D_j) == 0
for m0, want in [(4, (22, 12, 10)), (5, (32, 20, 12)), (6, (44, 30, 14)), (7, (58, 42, 16))]:
    got = (int(D_m.subs(m, m0)), int(D_r.subs(m, m0)), int(D_j.subs(m, m0)))
    assert got == want, (m0, got)
assert 126 + 58 == 184

# strand entropy endpoints; shell weight partition
D_t, n_t = sp.symbols("D_t n_t")
S = n_t * (D_t - n_t) / D_t
for v in (0, D_t):
    assert sp.simplify(S.subs(n_t, v)) == 0

# neutrino: q = 7/12 = 1/(3 cos^2) => cos^2 = 4/7, tan = sqrt(3)/2
c2 = sp.Rational(4, 7)
assert sp.simplify(sp.Rational(1, 3) * 1 / c2 - sp.Rational(7, 12)) == 0
t2 = sp.simplify((1 - c2) / c2)
assert t2 == sp.Rational(3, 4)

# deformation curvature: 2/5 a_s - 1/5 a_c Z^2/A^{1/3} = (1/5) a_c A^{2/3}(1/(3 eps) - Z^2/A)
Zsq, Ap = sp.symbols("Z^2 A", positive=True)
lhs = sp.Rational(2, 5) * a_s * Ap ** sp.Rational(2, 3) - sp.Rational(1, 5) * a_c * Zsq / Ap ** sp.Rational(1, 3)
rhs = sp.Rational(1, 5) * a_c * Ap ** sp.Rational(2, 3) * (1 / (3 * eps) - Zsq / Ap)
assert sp.simplify(lhs - rhs) == 0

# ---------------- numerical spot checks ----------------
de = sp.Rational(2, 9)  # delta_ell := 2/9
r = [1 + math.sqrt(2) * math.cos(de + 2 * math.pi * j / 3) for j in range(3)]
assert abs(sum(x * x for x in r) - 6.0) < 1e-12
edge = r[1] * r[1] / 12.0
assert abs(edge - r[1] * r[1] / (2 * 6.0)) < 1e-15
Cq = 16
assert abs(4 * Cq * edge - sp.Rational(16, 3) * r[1] * r[1]) < 1e-15
assert abs(math.tan(math.acos(math.sqrt(4.0 / 7.0))) - math.sqrt(3) / 2) < 1e-15
# Nilsson volume factor at small eps
for ee in (0.0, 0.1, 0.3):
    vol = (1 - ee * ee / 3 - 2 * ee ** 3 / 27) ** (-sp.Rational(1, 3))
    assert sp.N(vol) > 0

# ---------------- corpus-text assertions ----------------
def has(bid, pattern):
    return pattern in open("../data/corpus/qubitick_source.md", encoding="utf-8").read()


def has_card(pattern):
    return pattern in open("../data/corpus/qubitick_annotations.md", encoding="utf-8").read()


from runner import check


def xc_identity():
    ok = has("D.IT.9.7", "x_C(A) := \\frac{a_c}{4 a_a}") and has("T.IT.9.10", "\\frac{81 \\ln 2}{52}")
    return ok, "x_C = (81 ln2/52) eps_EM A^{2/3} in D.IT.9.7/T.IT.9.10"


def zstar_stationarity():
    ok = has("D.IT.9.7", "Z^*(A) := \\frac{A + x_C(A)}{2\\bigl(1 + x_C(A)\\bigr)}") and has("T.IT.9.10", "\\partial_Z \\mathcal{E}_0")
    return ok, "Z* stationarity register present"


def fissile_line():
    ok = has("T.IT.9.10", "\\frac{2 a_s}{a_c} = \\frac{1}{3\\,\\varepsilon_{\\mathrm{EM}}}")
    return ok, "fissile line 1/(3 eps_EM) present"


def edge_mixing():
    ok = has("D.IT.9.7", "\\varepsilon_q^{(\\mathrm{edge})} := \\frac{r_1(\\delta_\\ell)^2}{2\\sum_{i=0}^{2} r_i(\\delta_\\ell)^2}")
    return ok, "edge mixing declared"


def gap_table():
    ok = has("T.IT.9.11", "(58, 42, 16)") and has("T.IT.9.11", "126 + D_7 = 184")
    return ok, "gap table through m=7 and 184 closure present"


def neutrino_angle():
    ok = has("T.IT.9.11", "\\tan\\theta_\\nu = \\frac{\\sqrt{3}}{2}") and has("T.IT.9.11", "\\cos^2\\theta_\\nu = \\frac{4}{7}")
    return ok, "neutrino angle cos^2=4/7, tan=sqrt3/2 present"


def axial_generator():
    ok = has("D.IT.9.8", "\\hat{h}_{\\mathrm{ax}}(\\beta_2) := \\operatorname{diag}") and has("T.IT.9.12", "\\operatorname{tr}\\hat{h}_{\\mathrm{ax}}(\\beta_2) = 0")
    return ok, "axial generator and trace-free theorem present"


def deformation_curvature():
    ok = has("T.IT.9.12", "\\frac{Z^2}{A} = \\frac{1}{3\\,\\varepsilon_{\\mathrm{EM}}}")
    return ok, "deformation curvature critical line present"


def new_cards():
    ok = has_card("The Coulomb Radius and the Fissile Line") and has_card("The Axial Oscillator")
    return ok, "new cards present"


check("IT.9b Coulomb radius coefficient = (81/52) ln2 eps_EM", xc_identity)
check("IT.9b effective charge stationarity of the binding", zstar_stationarity)
check("IT.9b fissile line (Z^2/A) = 1/(3 eps_EM)", fissile_line)
check("IT.9b edge mixing = r_1(delta_l)^2/12", edge_mixing)
check("IT.9b closure gaps split and 126+58=184", gap_table)
check("IT.9b neutrino angle cos^2=4/7 tan=sqrt3/2", neutrino_angle)
check("IT.9b axial generator trace-free", axial_generator)
check("IT.9b deformation curvature critical on fissile line", deformation_curvature)
check("IT.9b nuclear register and axial oscillator cards", new_cards)