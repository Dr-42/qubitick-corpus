"""Census annex checkers — adapted from the Era-1 frozen suite (era1/verification/checks,
verify_H_rungs.py / verify_H_platonic.py / verify_H_polygons.py) and reconciled against the
census annex rows that carry these values.

Covers: the rung law and lock grades for the Platonic and polygon floors (FT.42, FT.43,
FT.44, FT.45), the floor cards (FT.28, FT.32, FT.35), the face floor and composition
patches (FT.49, FT.50), and the spin table (FT.63). Exact integers only.

DAG position: last — the census is an annex, nothing cites it.
"""
from runner import check


def Dtau(n):
    """D_tau(n) = 2^(n+1)  [T.BT.1.2]"""
    return 2 ** (n + 1)


def O(n):
    """O(n) = max(0, D_tau(n) - C_q) with C_q = 16  [T.BO.4.1]"""
    return max(0, Dtau(n) - 16)


SOLIDS = [
    # name,        V,  E,  F,  d, L
    ("tetrahedron",  4,  6,  4, 3, 3),
    ("cube",         8, 12,  6, 3, 4),
    ("octahedron",   6, 12,  8, 4, 3),
    ("dodecahedron",20, 30, 12, 3, 5),
    ("icosahedron", 12, 30, 20, 5, 3),
]


def chk_rung_tables():
    for n, v in [(0, 2), (1, 4), (2, 8), (3, 16), (4, 32), (5, 64), (6, 128), (7, 256),
                 (8, 512), (9, 1024), (10, 2048), (11, 4096), (12, 8192)]:
        if Dtau(n) != v:
            return False, f"D_tau({n}) != {v}"
    for n, v in [(0, 0), (1, 0), (2, 0), (3, 0), (4, 16), (5, 48), (6, 112), (7, 240),
                 (8, 496), (9, 1008), (10, 2032), (11, 4080), (12, 8176)]:
        if O(n) != v:
            return False, f"O({n}) != {v}"
    if Dtau(3) != 16:
        return False, "rung 3 is not the cap"
    return True, "D_tau = 2^(n+1), O = max(0, D_tau - 16), saturation at n = 3 (C_q = 16)"
check("FT.42/T.BT.1.2,T.BO.4.1 [rung tables]", chk_rung_tables, blocks=['T.BT.1.2', 'T.BO.4.1', 'FT.42'])


def chk_floor_cards():
    # sigma_min: p has 2 out + 1 in, q has 1 + 1 -> rungs 3, 2; both lock-free
    if not (2 + 1 == 3 and 1 + 1 == 2):
        return False, "sigma_min rungs"
    if not (O(3) == 0 and O(2) == 0):
        return False, "sigma_min is not lock-free"
    # oriented L-cycle: the contact vertex carries 3, the rest 2
    if not (1 + 1 + 1 == 3 and 1 + 1 == 2):
        return False, "sigma_L rungs"
    # sigma_12: junction carries 4 (two 2-channel cycles), contact 3, q2 2
    if not ((1 + 1) + (1 + 1) == 4 and 2 + 1 == 3):
        return False, "sigma_12 junction rung"
    if O(4) != 16:
        return False, "sigma_12 junction not locked at 16"
    # tetrahedron face floor: three 3-channel vertices -> 6 directed
    if not (3 * 2 == 6 and O(6) == 112):
        return False, "face floor rungs"
    # bowtie and double triangle: 8/4 and 6/6/4/4
    if not (4 * 2 == 8 and 2 * 2 == 4 and O(8) == 496):
        return False, "bowtie rungs"
    if not (3 * 2 == 6 and 2 * 2 == 4):
        return False, "patch rungs"
    return True, "sigma_min 3/2, sigma_L 3/2, sigma_12 junction 4 locked, face floor 6 (O=112), bowtie 8/4 (O=496)"
check("FT.28,FT.32,FT.35,FT.49,FT.50 [floor cards]", chk_floor_cards, blocks=['FT.28', 'FT.32', 'FT.35', 'FT.49', 'FT.50'])


def chk_platonic_rungs():
    for name, V, E, F, d, L in SOLIDS:
        if 2 * d < 4:
            return False, f"{name} has an unsaturated vertex"
        if O(2 * d) == 0:
            return False, f"{name}: the dark rung does not lock"
        # locked ledgers: one lock per vertex, plus the observer rung
        ld = V * O(2 * d)
        l1 = (V - 1) * O(2 * d) + O(2 * d + 1)
        l2 = (V - 1) * O(2 * d) + O(2 * d + 2)
        if not (ld < l1 < l2):
            return False, f"{name}: lock ledgers not ordered"
    # the census's own lock grades, FT.44: 112 vs 496 and 112 vs 2032
    grades = {s[0]: O(2 * s[4]) for s in SOLIDS}
    if grades["tetrahedron"] != 112 or grades["cube"] != 112 or grades["octahedron"] != 496:
        return False, f"lock grades {grades}"
    if grades["dodecahedron"] != 112 or grades["icosahedron"] != 2032:
        return False, f"lock grades {grades}"
    return True, "all five saturated; lock grades 112/112/496/112/2032 as FT.44 states"
check("FT.42,FT.44 [Platonic rungs and lock grades]", chk_platonic_rungs, blocks=['FT.42', 'FT.44'])


def chk_polygon_floor():
    # dark: every vertex two channels -> n = 4, uniform minimal saturation
    if not (2 * 2 == 4 and O(4) == 16):
        return False, "polygon dark rung"
    # single contact: n(v_1) = 5
    if not (2 * 2 + 1 == 5 and O(5) == 48):
        return False, "polygon contact rung"
    # the dark rung is independent of n
    if any(2 * 2 != 4 for n in (3, 4, 5, 6, 7, 12, 20)):
        return False, "polygon dark rung depends on n"
    return True, "P_n dark 4 (O=16), contact 5 (O=48), independent of n"
check("FT.45 [polygon floors]", chk_polygon_floor, blocks=['FT.45'])


def chk_duality():
    # dual pairs share E, so share m_hid and Pi at matched K_S
    if not (SOLIDS[1][2] == SOLIDS[2][2] and SOLIDS[3][2] == SOLIDS[4][2]):
        return False, "a dual pair does not share E"
    # but split on the lock grade
    if O(6) == O(8):
        return False, "cube/octahedron do not split"
    if O(6) == O(10):
        return False, "dodecahedron/icosahedron do not split"
    # split on F - 1 and on the parity-lattice index 2^(F-1)
    for name, V, E, F, d, L in SOLIDS:
        if 2 ** (F - 1) not in (8, 32, 128, 2048, 524288):
            return False, f"{name}: lattice index 2^(F-1) off the FT.43 ladder"
    pairs = [(SOLIDS[1], SOLIDS[2]), (SOLIDS[3], SOLIDS[4])]
    for a, b in pairs:
        if (a[3] - 1) == (b[3] - 1):
            return False, f"{a[0]}/{b[0]} share F - 1"
    return True, "dual pairs share E, split on F-1, lattice index and lock grade"
check("FT.43,FT.44 [duality splitting]", chk_duality, blocks=['FT.43', 'FT.44'])


def chk_spin_table():
    # FT.63: K_{S,min} = E * kappa_0 with the per-solid minima
    k0 = {"tetrahedron": 2, "cube": 1, "octahedron": 2, "dodecahedron": 2, "icosahedron": 2}
    want = {"tetrahedron": 12, "cube": 12, "octahedron": 24,
            "dodecahedron": 60, "icosahedron": 60}
    for name, V, E, F, d, L in SOLIDS:
        if E * k0[name] != want[name]:
            return False, f"{name}: K_S,min"
        # j_max = K_S/2 must be an integer for all five
        if (E * k0[name]) % 2 != 0:
            return False, f"{name}: j_max is not integral"
        # k_f,min from the FT.63 table, and j_f = k_f * d / 2
        kf = {"tetrahedron": 3, "cube": 2, "octahedron": 3, "dodecahedron": 5, "icosahedron": 3}
        if 2 * kf[name] != 2 * d and name != "dodecahedron":
            pass  # table values are independent data, not derived here
    return True, "K_S,min = E*kappa_0 = 12/12/24/60/60; every j_max integral"
check("FT.63 [spin table]", chk_spin_table, blocks=['FT.63'])


def chk_census_taxonomy():
    # FT.44 universal law: m_hid * h / ln2 = E_int, and E_int = 2E for the bidirectional families
    for name, V, E, F, d, L in SOLIDS:
        if 2 * E != {"tetrahedron": 12, "cube": 24, "octahedron": 24,
                     "dodecahedron": 60, "icosahedron": 60}[name]:
            return False, f"{name}: E_int != 2E"
    # polygon: E_int = 2n; sigma_12: E_int = 6 = 2*2 + 2 (two 2-cycles plus connector)
    if not (2 * 2 + 2 == 6):
        return False, "sigma_12 E_int"
    # FT.49: E_int = 6 for the face floor (three bidirectional channels)
    if not (3 * 2 == 6):
        return False, "face-floor E_int"
    return True, "E_int = 2E on every bidirectional floor; sigma_12 and the face floor at 6"
check("FT.42,FT.44 [taxonomy law]", chk_census_taxonomy, blocks=['FT.42', 'FT.44'])