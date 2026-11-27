import numpy as np, itertools
s0=np.eye(2,dtype=complex)
s1=np.array([[0,1],[1,0]],dtype=complex); s2=np.array([[0,-1j],[1j,0]],dtype=complex); s3=np.array([[1,0],[0,-1]],dtype=complex)
P=[s0,s1,s2,s3]
Pauli=[np.kron(P[a],P[b]) for a in range(4) for b in range(4)]
E0=np.kron(s0,s0); Sig=sum(np.kron(S,S) for S in (s1,s2,s3))
Swap=0.5*(E0+Sig)
kap=np.kron(s2,s2)
S=lambda X: Swap@X@Swap
T=lambda X: kap@X.T@kap
# 16x16 matrices of S and T in the Pauli-product basis
def lin(f):
    M=np.zeros((16,16),dtype=complex)
    for j,b in enumerate(Pauli):
        img=f(b)
        co=[]  # expand in Pauli basis: coeff = tr(P_i^dag img)/4
        for i,p in enumerate(Pauli):
            co.append(np.trace(p.conj().T@img)/4)
        M[:,j]=co
    return M
Ms, Mt = lin(S), lin(T)
print("[S,T]=0:", np.allclose(Ms@Mt, Mt@Ms, atol=1e-9))
print("S^2=I:", np.allclose(Ms@Ms, np.eye(16), atol=1e-9), " T^2=I:", np.allclose(Mt@Mt, np.eye(16), atol=1e-9))
# joint eigenspaces: project onto the four combinations
for (a,b) in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    Ps=(np.eye(16)+a*Ms)/2; Pt=(np.eye(16)+b*Mt)/2
    J=Ps@Pt
    print(f"E_{{{'+' if a>0 else '-'}{'+' if b>0 else '-'}}} dim = {np.linalg.matrix_rank(J, tol=1e-9)}")
# which Pauli products sit in which sector
names={}
for i,p in enumerate(Pauli):
    sa=+1 if np.allclose(S(p),p,atol=1e-12) else -1
    tb=+1 if np.allclose(T(p),p,atol=1e-12) else -1
    names[i]=(sa,tb)
from collections import Counter
print(Counter(names.values()))
for idx,(sa,tb) in names.items():
    a,b=divmod(idx,4)
    print(f"  sigma{a}(x)sigma{b}: S={sa:+d} T={tb:+d}")
