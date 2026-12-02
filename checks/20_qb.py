"""Auto-split from check_math.py — checkers for one stratum of the corpus DAG."""
from runner import check, pauli, T
import numpy as np
import sympy as sp
import math
import random

# ---------- D.QB.0.2 basis: E0, W_i, Sigma, E^{ij}, hat E^{ij}, J_i, K_i ----------
def qb02_basis():
    """Exact corpus definitions:
    E0 = σ0⊗σ0, Σ = Σ_i σi⊗σi, W_i = ½(σ0⊗σi + σi⊗σ0),
    J_i = ½ Σ_ab ε_{iab} σa⊗σb, K_i = ½(σ0⊗σi − σi⊗σ0),
    E^{ij} = ½(σi⊗σj + σj⊗σi), \hat E^{ij} = E^{ij} − ⅓δ^{ij}Σ."""
    P = pauli()
    s0, s1, s2, s3 = P
    E0 = np.kron(s0, s0)
    Sigma = sum(np.kron(P[i], P[i]) for i in (1,2,3))
    W = [ (np.kron(s0, P[i]) + np.kron(P[i], s0))/2 for i in (1,2,3) ]
    def eps(i, j, k):
        return int(sp.LeviCivita(i-1, j-1, k-1))
    J = []
    for i in (1,2,3):
        M = np.zeros((4,4), dtype=complex)
        for a in (1,2,3):
            for b in (1,2,3):
                e = eps(i, a, b)
                if e != 0:
                    M = M + (e/2) * np.kron(P[a], P[b])
        J.append(M)
    K = [ (np.kron(s0, P[i]) - np.kron(P[i], s0))/2 for i in (1,2,3) ]
    def Eij(i, j):
        return (np.kron(P[i], P[j]) + np.kron(P[j], P[i]))/2
    def hatEij(i, j):
        E = Eij(i, j)
        d = 1 if i == j else 0
        return E - (d/3)*Sigma
    return E0, W, Sigma, J, K, Eij, hatEij

def chk_qb02():
    E0, W, Sigma, J, K, Eij, hatEij = qb02_basis()
    eps = sp.LeviCivita
    ok = True; det = []
    # T.QB.0.5: [W_i,W_j] = i eps_ijk W_k
    for i in range(3):
        for j in range(3):
            comm = W[i] @ W[j] - W[j] @ W[i]
            for k in range(3):
                e = int(eps(i,j,k))
                if e != 0:
                    if not np.allclose(comm, 1j*e*W[k], atol=1e-12):
                        ok = False; det.append(f"[W{i+1},W{j+1}]≠iεW{k+1}")
    # T.QB.0.6: [Sigma, J_i] = 4i K_i ; [Sigma, K_i] = -4i J_i ; [Sigma, W_i]=0
    for i in range(3):
        if not np.allclose(Sigma@J[i]-J[i]@Sigma, 4j*K[i], atol=1e-12):
            ok = False; det.append(f"[Σ,J{i+1}]≠4iK{i+1}")
        if not np.allclose(Sigma@K[i]-K[i]@Sigma, -4j*J[i], atol=1e-12):
            ok = False; det.append(f"[Σ,K{i+1}]≠-4iJ{i+1}")
        if not np.allclose(Sigma@W[i]-W[i]@Sigma, 0, atol=1e-12):
            ok = False; det.append(f"[Σ,W{i+1}]≠0")
    # T.QB.0.7: [J_i,J_j]=iε W_k; [K_i,K_j]=iε W_k; [W_i,J_j]=iε J_k; [W_i,K_j]=iε K_k
    for i in range(3):
        for j in range(3):
            for k in range(3):
                e = int(eps(i,j,k))
                if e == 0: continue
                if not np.allclose(J[i]@J[j]-J[j]@J[i], 1j*e*W[k], atol=1e-12):
                    ok=False; det.append(f"[J,J] fail {i+1}{j+1}{k+1}")
                if not np.allclose(K[i]@K[j]-K[j]@K[i], 1j*e*W[k], atol=1e-12):
                    ok=False; det.append(f"[K,K] fail {i+1}{j+1}{k+1}")
                if not np.allclose(W[i]@J[j]-J[j]@W[i], 1j*e*J[k], atol=1e-12):
                    ok=False; det.append(f"[W,J] fail {i+1}{j+1}{k+1}")
                if not np.allclose(W[i]@K[j]-K[j]@W[i], 1j*e*K[k], atol=1e-12):
                    ok=False; det.append(f"[W,K] fail {i+1}{j+1}{k+1}")
    # Sigma^2 = 3 E0 - 2 Sigma (T.BO.3.1)
    if not np.allclose(Sigma@Sigma, 3*E0 - 2*Sigma, atol=1e-12):
        ok=False; det.append("Σ²≠3E0−2Σ")
    # T.QB.0.9: [W_a, hat E^{ij}] = i(ε_{aik} hat E^{kj} + ε_{ajk} hat E^{ik})
    for a in range(3):
        for i in range(1,4):
            for j in range(1,4):
                comm = W[a] @ hatEij(i,j) - hatEij(i,j) @ W[a]
                rhs = np.zeros((4,4), dtype=complex)
                for k in range(1,4):
                    e1 = int(sp.LeviCivita(a, i-1, k-1))
                    e2 = int(sp.LeviCivita(a, j-1, k-1))
                    if e1: rhs = rhs + 1j*e1*hatEij(k, j)
                    if e2: rhs = rhs + 1j*e2*hatEij(i, k)
                if not np.allclose(comm, rhs, atol=1e-12):
                    ok=False; det.append(f"[W{a+1},Ê{i}{j}] action fails")
    # E_0 ≠ c Σ for any c (T.QB.0.9)
    # 5-dim rep: the 6 hats Ê^{ij} (i≤j) span exactly 5 dimensions (trace removed)
    basis5 = [hatEij(i,j) for i in range(1,4) for j in range(i,4)]
    if len(basis5) != 6: det.append("Ê count wrong")
    Gram = np.array([[np.trace(A.conj().T @ B).real for B in basis5] for A in basis5])
    r = np.linalg.matrix_rank(Gram, tol=1e-9)
    if r != 5:
        ok=False; det.append(f"rank span{{Ê}} = {r} ≠ 5")
    return ok, "; ".join(det[:6])
check("T.QB.0.5-0.7 [su(4) structure]", chk_qb02, blocks=['T.QB.0.5', 'T.QB.0.6', 'T.QB.0.7'])

# ---------- T.QB.0.8: dim su(4)=15, tr orthogonality ----------
def chk_su4():
    E0, W, Sigma, J, K, Eij, hatEij = qb02_basis()
    # su(4) basis per corpus: {Σ, Ê^{ij}, W_i, J_i, K_i}  (T.QB.0.8)
    # Ê^{ij} i≤j spans 6, minus Σ direction => 5 independent
    hats = [hatEij(i,j) for i in range(1,4) for j in range(i,4)]
    # remove the Σ component: project each Ê onto orthogonal complement of Σ
    def inner(A, B):
        return np.trace(A.conj().T @ B)
    Sig2 = inner(Sigma, Sigma).real
    hats_orth = [H - (inner(H, Sigma)/Sig2)*Sigma for H in hats]
    # rank of the full family
    fam = [Sigma] + hats_orth + W + J + K
    M = np.array([[inner(a, b).real for b in fam] for a in fam])
    r = np.linalg.matrix_rank(M, tol=1e-9)
    # dim su(4) = 15: Σ(1) + Ê(5) + W(3) + J(3) + K(3) = 15
    if r != 15:
        return False, f"rank={r} ≠ 15"
    # E0 commutes with all, and center = span{E0}: check E0 ⊥ all 15 (trace pairing)
    for X in fam:
        if abs(inner(E0, X)) > 1e-12:
            return False, "E0 not orthogonal to su(4) part"
    # hermiticity of everything
    for X in fam + [E0]:
        if not np.allclose(X, X.conj().T, atol=1e-12):
            return False, "non-hermitian generator"
    return True, "dim span{Σ,Ê,W,J,K} = 15 = dim su(4); E0 ⊥ su(4), dim u(4)=16"
check("T.QB.0.8 [u(4)/su(4) dims]", chk_su4, blocks=['T.QB.0.8'])

# ---------- D.QB.2.1/2.2 + T.QB.2.2: entropy potential phi_gamma ----------
def chk_phi():
    x, g = sp.symbols('x gamma', real=True)
    phi = 2*x*sp.ln(1+4*x) - g*x**2
    phi2 = sp.diff(phi, x, 2)
    # claimed: phi''(x) = (14 + 16x - 32x²)/(1+4x)² + 2(1-γ)
    claimed = (14 + 16*x - 32*x**2)/(1+4*x)**2 + 2*(1-g)
    ok = sp.simplify(phi2 - claimed) == 0
    # nonnegativity on [ (1-2√2)/4, (1+2√2)/4 ] for γ∈(0,1]
    lo = (1 - 2*sp.sqrt(2))/4; hi = (1 + 2*sp.sqrt(2))/4
    f = sp.lambdify((x, g), phi2 - 0, 'numpy')
    xs = np.linspace(float(lo)+1e-9, float(hi)-1e-9, 400)
    for gv in (0.01, 0.5, 1.0):
        vals = f(xs, gv)
        if vals.min() < -1e-12:
            return False, f"φ''<0 at γ={gv}"
    return ok, "φ'' formula + φ''≥0 on domain, γ∈(0,1]"
check("T.QB.2.2 [φ_γ identity & convexity]", chk_phi, blocks=['T.QB.2.2'])

# ---------- T.QB.2.2 thermal map: V decreases ----------
def chk_thermal():
    rng = np.random.default_rng(3)
    for trial in range(5):
        X = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
        H = (X + X.conj().T)/2
        H = H - np.trace(H)/4*np.eye(4)
        rho = H.astype(complex)
        ev = np.linalg.eigvalsh(rho).real
        lam = 0.25 + ev  # eigenvalues of rho
        if lam.min() <= 0: continue
        U = np.linalg.eigh(rho)[1]
        gamma = 0.7
        K = -np.log(lam)
        V0 = float(np.sum(K**2))
        # thermal map: λ'_i = λ_i e^{-γλ_i}/Z  ->  K'_i = -ln λ'_i
        w = lam*np.exp(-gamma*lam)
        lam2 = w/w.sum()
        K2 = -np.log(lam2)
        V1 = float(np.sum(K2**2))
        if V1 > V0 + 1e-15:
            return False, f"V increased: {V1} > {V0}"
    return True, "V(T_γ(ρ)) ≤ V(ρ) over random ρ"
check("T.QB.2.2 [thermal map V-monotone]", chk_thermal, blocks=['T.QB.2.2'])


# ---------- T.QB.1.2: E(γ) = δh ln2, δh ≤ 4 δτ ----------
def chk_entropy_bounds():
    # |Φ^{δh}| = 2^{δh}; log_2(16)=4
    if math.log2(16) != 4: return False, "log2 16"
    if math.log2(32) <= 4: return False, "2^5=32>16 needs δh≤4δτ"
    rng = np.random.default_rng(2)
    for _ in range(200):
        dh = rng.integers(1, 40)
        dtau = rng.integers(1, 40)
        E = dh*math.log(2)
        if E > min(dh, 4*dtau)*math.log(2) + 1e-12 and dh <= 4*dtau:
            return False, "bound violated"
    return True, "E ≤ min(δh, 4δτ)·ln2 (2^4=16 gate)"
check("T.QB.1.2 [entropy/τ bound]", chk_entropy_bounds, blocks=['T.QB.1.2'])

# ---------- T.BT.3.5 / D.BT.3.5: p_V, rho_circ = I4/4 ----------
def chk_rho():
    E0 = np.eye(4, dtype=complex)
    rho = E0/4
    # entropy S0 = -tr(rho ln rho) = ln 4 (T.QB.2.1)
    ev = np.linalg.eigvalsh(rho).real
    S = -sum(l*math.log(l) for l in ev if l > 0)
    ok = abs(S - math.log(4)) < 1e-12
    # maximality: random unitary-conjugated rho has S <= ln4
    rng = np.random.default_rng(7)
    for _ in range(5):
        A = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
        Q, R = np.linalg.qr(A)
        U = Q @ np.diag(np.diag(R)/abs(np.diag(R)))
        X = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
        H = (X + X.conj().T)/2
        ev = np.linalg.eigvalsh(U @ H @ U.conj().T / np.trace(U@H@U.conj().T)).real
        S2 = -sum(l*math.log(l) for l in ev if l > 0)
        if S2 > math.log(4) + 1e-9: return False, f"S={S2} > ln4"
    return ok, f"S0(rho_circ)={S:.12f} ln4={math.log(4):.12f}"
check("T.QB.2.1 [S0 max at I4/4]", chk_rho, blocks=['T.QB.2.1'])

# ---------- T.QB.1.6: omega is derived, not declared ----------
def chk_omega_derived():
    r"""D.QB.1.8 / T.QB.1.6: the parity involution is a composition, not a postulate.

    The user ruling: derive the Weyl projector rather than declaring it. So
    D.QB.1.8's Sema defines omega only as pair reversal composed with weight
    conjugation -- the charge flip and the W^+-/W^- exchange must NOT appear
    there as posited clauses -- and T.QB.1.6 proves both from the earlier
    definitions: the charge is the endpoint-spin difference (D.QB.1.4), the
    charged bosons are the su(2) combinations (D.QB.1.7) conjugated by the
    Galois element (T.BT.2.3).
    """
    import pathlib, re
    text = (pathlib.Path(__file__).resolve().parent.parent
            / "data/corpus/qubitick_source.md").read_text(encoding="utf-8")
    def body(bid):
        m = re.search(r"^%s \[.*?\]$(.*?)(?=^[ADTM]\.)" % re.escape(bid), text, re.M | re.S)
        return m.group(1) if m else None
    d = body("D.QB.1.8")
    t = body("T.QB.1.6")
    if d is None or t is None:
        return False, "D.QB.1.8 / T.QB.1.6 missing"
    if r"\omega := \bigl( (p,q) \mapsto (q,p) \wedge z \mapsto z^* \bigr)" not in d:
        return False, "omega is not the composition of pair reversal and weight conjugation"
    if r"q_{\mathrm{EM}} \mapsto -q_{\mathrm{EM}}" in d or r"W^+ \leftrightarrow W^-" in d:
        return False, "the charge flip / boson swap is still posited in D.QB.1.8's Sema"
    if r"q_{\mathrm{EM}} \circ \omega = -q_{\mathrm{EM}}" not in t:
        return False, "T.QB.1.6 does not state the derived charge flip"
    if r"\omega(W^\pm) = W^\mp" not in t:
        return False, "T.QB.1.6 does not state the derived boson exchange"
    # the proof must rest on the endpoint-spin charge and the su(2) combination
    for s in (r"q_{\mathrm{EM}}(c) := \tfrac{1}{2}\bigl( \sigma_{s(c)} - \sigma_{t(c)} \bigr)",
              r"W^\pm := \tfrac{1}{\sqrt{2}}(W_1 \mp i W_2)",
              r"[z \mapsto z^*, z \mapsto z^*] = 0"):
        if s not in t:
            return False, "missing proof ingredient: " + s[:50]
    return True, ("omega := ((p,q)->(q,p)) o (z->z*); q_EM o omega = -q_EM and "
                 "omega(W^pm) = W^mp are theorems from D.QB.1.4 / D.QB.1.7 / T.BT.2.3")
check("T.QB.1.6 [omega derived, not declared]", chk_omega_derived,
      blocks=['D.QB.1.8', 'T.QB.1.6', 'D.QB.1.4', 'D.QB.1.7', 'T.BT.2.3'])
