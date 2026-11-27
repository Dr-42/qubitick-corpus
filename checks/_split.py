import numpy as np
s0=np.eye(2,dtype=complex)
s2=np.array([[0,-1j],[1j,0]],dtype=complex)
s1=np.array([[0,1],[1,0]],dtype=complex); s3=np.array([[1,0],[0,-1]],dtype=complex)
E0=np.kron(s0,s0); Sig=sum(np.kron(S,S) for S in (s1,s2,s3))
Swap=0.5*(E0+Sig)
SS=s2
Tmap=lambda X: np.kron(SS,SS) @ X.T @ np.kron(SS,SS)   # (vartheta (x) vartheta)(X)
S=lambda X: Swap@X@Swap
basis=[np.zeros((4,4),complex) for _ in range(16)]
for i in range(4):
    for j in range(4): basis[4*i+j][i,j]=1
print("T^2=id:", all(np.allclose(Tmap(Tmap(B)),B,atol=1e-10) for B in basis))
dims={}
for s in (1,-1):
    for t in (1,-1):
        dims[(s,t)]=sum(1 for B in basis
                        if np.allclose(S(B),s*B,atol=1e-10) and np.allclose(Tmap(B),t*B,atol=1e-10))
print("E++ , E+- , E-+ , E-- :", dims[(1,1)],dims[(1,-1)],dims[(-1,1)],dims[(-1,-1)], "sum:",sum(dims.values()))
# which components land where
eta=[-1,1,1,1]
for (mu,nu) in [(0,0),(1,1),(1,2),(0,1)]:
    X=basis[4*mu+nu]
    s_=1 if np.allclose(S(X),X) else -1
    t_=1 if np.allclose(Tmap(X),X) else -1
    print(f"  e_{mu}{nu}: S={s_:+d} T={t_:+d}  (eta_mu*eta_nu={eta[mu]*eta[nu]:+d})")
