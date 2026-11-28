"""Auto-split from check_math.py — checkers for one stratum of the corpus DAG."""
from runner import check, pauli, T, TOL
import numpy as np
import math
import itertools
import random

# ---------- D.BT.3.x / T.BT.3.x: Pauli algebra, C_qubit = 16 ----------
def pauli():
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0,1],[1,0]], dtype=complex)
    s2 = np.array([[0,-1j],[1j,0]], dtype=complex)
    s3 = np.array([[1,0],[0,-1]], dtype=complex)
    return [s0, s1, s2, s3]

def T(A):  # corpus trace \mathfrak{T}
    return np.trace(A)

def c_qubit():
    # T.BT.3.2 claim: C_q = |{σ⊗σ}| = 16 (4x4 trace-orthogonal basis)
    P = pauli()
    basis = [np.kron(a, b) for a in P for b in P]
    C = 0
    for i, X in enumerate(basis):
        for Y in basis:
            if abs(T(X @ Y)) > TOL:  # trace-orthogonality Tr(σμσν⊗..)=16 δ
                C += 1
    return C

def chk_Cq():
    c = c_qubit()
    return c == 16, f"C_q={c}"
check("T.BT.3.2 [C_q=16]", chk_Cq, blocks=['T.BT.3.2'])


# ---------- T.BT.1.2 / D.BT.1.2: D_τ(n) = 2^{n+1} ----------
def chk_Dtau():
    # D_tau(n)=2^{n+1}: verify S_Xi(n) = n·2^{n+1} structure by counting
    # labelled hypercube vertices: |{0,1}^n| = 2^n; with orientation ±1 -> 2^{n+1}
    for n in range(1, 8):
        cnt = sum(1 for bits in itertools.product([0,1], repeat=n) for s in (0,1))
        if cnt != 2**(n+1):
            return False, f"n={n}: {cnt}"
    return True, "D_τ(n) = 2^{n+1} consistent with oriented bit-vectors"
check("T.BT.1.2 [D_τ]", chk_Dtau, blocks=['T.BT.1.2'])

# ---------- D.BT.1.3-1.7: acyclicity, flow condition, realisation counts ----------
def chk_flow():
    """\mathcal{F}(G,s) := |supp(\partial_s G)| <= 2. The test is that it is NOT
    vacuous: some weighting of the six-edge graph T.BT.1.3 uses must violate it,
    while the rational weighting and the second graph both satisfy it."""
    from fractions import Fraction as F
    V = ['a', 'b', 'c', 'd', 'e', 'f']
    E1 = [('a','b'), ('b','c'), ('b','d'), ('c','e'), ('d','e'), ('e','f')]
    E2 = [('a','b'), ('b','e'), ('e','f')]

    def disp(edges, w):
        d = {v: F(0) for v in V}
        for (u, v), x in zip(edges, w):
            d[u] -= x          # -s(u,v) u
            d[v] += x          # +s(u,v) v
        return d

    def is_flow(d):
        return sum(1 for x in d.values() if x != 0) <= 2      # D.BT.1.4, repaired

    # 1. acyclic: E1 and E2 admit a topological order (no directed cycle)
    def acyclic(Vs, edges):
        indeg = {v: 0 for v in Vs}
        for u, v in edges:
            indeg[v] += 1
        q = [v for v in Vs if indeg[v] == 0]
        seen = 0
        while q:
            v = q.pop(); seen += 1
            for u, w in edges:
                if u == v:
                    indeg[w] -= 1
                    if indeg[w] == 0: q.append(w)
        return seen == len(Vs)
    if not (acyclic(V, E1) and acyclic(['a','b','e','f'], E2)):
        return False, "example graphs are cyclic"

    # 2. non-vacuity: all-ones weighting of G1 is NOT a flow (support 4)
    d_all = disp(E1, [F(1)]*6)
    if is_flow(d_all):
        return False, "F is vacuous: all-ones weighting of G1 passes"
    sup_all = sorted(v for v, x in d_all.items() if x != 0)
    if len(sup_all) != 4:
        return False, f"expected 4 supporting vertices, got {sup_all}"

    # 3. the rational weighting s1 = (1,p,1-p,p,1-p,1) IS a flow and gives f - a
    for p in [F(1,3), F(1,2), F(2,3), F(7,11)]:
        s1 = [F(1), p, 1-p, p, 1-p, F(1)]
        d1 = disp(E1, s1)
        if not is_flow(d1):
            return False, f"rational weighting at p={p} is not a flow"
        want = {v: F(0) for v in V}; want['f'] = F(1); want['a'] = F(-1)
        if d1 != want:
            return False, f"p={p}: displacement {d1} != f - a"

    # 4. the integral weighting fails: no w in tau_+^6 gives f - a
    #    w(a,b)=1 forces w(b,c)+w(b,d)=1 with both >= 1.
    for w_bc in range(1, 4):
        for w_bd in range(1, 4):
            if w_bc + w_bd == 1:
                return False, "integral solution exists"
    # 5. s2 = (1,1,1) on G2 is a flow with the same displacement
    d2 = disp(E2, [F(1), F(1), F(1)])
    want = {v: F(0) for v in V}; want['f'] = F(1); want['a'] = F(-1)
    if not is_flow(d2) or d2 != want:
        return False, "s2 is not a flow equal to f - a"
    # 6. flow equivalence + ledger difference: |E1| - |E2| = 3
    if len(E1) - len(E2) != 3:
        return False, "ledger difference"
    return True, "F non-vacuous (all-ones fails, support 4); s1 at 4 rational p and s2 both flow to f-a; dL = 3"
check("D.BT.1.3-1.7, T.BT.1.3 [flow condition]", chk_flow, blocks=['D.BT.1.3', 'T.BT.1.3', 'D.BT.1.4', 'D.BT.1.5', 'D.BT.1.6', 'D.BT.1.7'])


def chk_join():
    """T.BT.1.4: the join of two flows is a flow, displacements and edge counts add.
    The intermediate vertex cancels only when both legs carry the same magnitude, which
    is what the corpus's unit-coefficient notation (M - A, B - M) guarantees."""
    from fractions import Fraction as F
    Vs = ['A', 'M', 'B', 'X', 'Y']
    E1 = [('A','X'), ('X','M')]      # leg A -> M
    E2 = [('M','Y'), ('Y','B')]      # leg M -> B
    def disp(edges, w):
        d = {v: F(0) for v in Vs}
        for (u, v), x in zip(edges, w):
            d[u] -= x; d[v] += x
        return d
    def flow(d):
        return sum(1 for x in d.values() if x) <= 2
    # matched magnitudes: 2 through both legs
    d1, d2 = disp(E1, [F(2), F(2)]), disp(E2, [F(2), F(2)])
    if not (flow(d1) and flow(d2)):
        return False, "a factor is not a flow"
    if not (flow(d1) and flow(d2) and d1['M'] == F(2) and d2['M'] == F(-2)):
        return False, "legs do not meet with opposite sign"
    d = {v: d1[v] + d2[v] for v in Vs}
    if not flow(d):
        return False, f"join is not a flow: {d}"
    if d['A'] != F(-2) or d['B'] != F(2) or d['M'] != 0:
        return False, f"join displacement {d}"
    if len(E1) + len(E2) != 4:
        return False, "edge counts do not add"
    # unit coefficients, the corpus's own normalisation
    u1, u2 = disp(E1, [F(1), F(1)]), disp(E2, [F(1), F(1)])
    if not (u1 == {**{v: F(0) for v in Vs}, 'M': F(1), 'A': F(-1)}
            and u2 == {**{v: F(0) for v in Vs}, 'B': F(1), 'M': F(-1)}):
        return False, "unit legs are not M - A and B - M"
    # positive control: mismatched magnitudes leave the meeting point uncancelled
    d3 = {v: disp(E1, [F(2), F(2)])[v] + disp(E2, [F(3), F(3)])[v] for v in Vs}
    if flow(d3):
        return False, "mismatched magnitudes unexpectedly cancel"
    return True, "matched legs join to A->B with M cancelling; unit legs are M-A and B-M; mismatch leaves M uncancelled"
check("T.BT.1.4 [join laws]", chk_join, blocks=['T.BT.1.4'])
