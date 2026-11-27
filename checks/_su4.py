import numpy as np
s0=np.eye(2,dtype=complex)
s1=np.array([[0,1],[1,0]],dtype=complex)
s2=np.array([[0,-1j],[1j,0]],dtype=complex)
s3=np.array([[1,0],[0,-1]],dtype=complex)
S=[s0,s1,s2,s3]
kron=np.kron
E0=kron(s0,s0); Sig=sum(kron(S[i],S[i]) for i in (1,2,3))
W=[0.5*(kron(s0,S[i])+kron(S[i],s0)) for i in (1,2,3)]
eps={(1,2):(3,1),(2,1):(3,-1),(2,3):(1,1),(3,2):(1,-1),(3,1):(2,1),(1,3):(2,-1)}
J=[]
for i in (1,2,3):
    M=np.zeros((4,4),complex)
    for (a,b),(c,sg) in eps.items():
        if c==i: M=M+sg*0.5*kron(S[a],S[b])
    J.append(M)
K=[0.5*(kron(s0,S[i])-kron(S[i],s0)) for i in (1,2,3)]
PR=0.75*np.eye(4)+0.25*Sig; PV=0.25*np.eye(4)-0.25*Sig
A=[0.5*(J[i]+1j*K[i]) for i in range(3)]
B=[0.5*(J[i]-1j*K[i]) for i in range(3)]
print("sum W^2 == 2 Pi_R :", np.allclose(sum(w@w for w in W),2*PR))
print("W_i Pi_V == 0     :", all(np.allclose(w@PV,0) for w in W))
# commutant of W_i
basis=[np.zeros((4,4),complex) for _ in range(16)]
for i in range(4):
    for j in range(4): basis[4*i+j][i,j]=1
rows=[]
for w in W:
    for b in basis: rows.append((b@w-w@b).ravel())
Amat=np.array(rows); print("dim comm(W_i)     :", 16-np.linalg.matrix_rank(Amat,tol=1e-9))
print("AA=0              :", all(np.allclose(A[i]@A[j],0) for i in range(3) for j in range(3)))
print("BB=0              :", all(np.allclose(B[i]@B[j],0) for i in range(3) for j in range(3)))
print("sum AB == Pi_R    :", np.allclose(sum(A[i]@B[i] for i in range(3)),PR))
print("sum BA == 3 Pi_V  :", np.allclose(sum(B[i]@A[i] for i in range(3)),3*PV))
print("sum[A,B] == Sigma :", np.allclose(sum(A[i]@B[i]-B[i]@A[i] for i in range(3)),Sig))
print("J Pi_R == Pi_V J  :", all(np.allclose(J[i]@PR,PV@J[i]) for i in range(3)))
print("K Pi_R == Pi_V K  :", all(np.allclose(K[i]@PR,PV@K[i]) for i in range(3)))
gens=list(J)+list(K)
base=list(gens)
for x in base:
    for y in base:
        c=x@y-y@x
        if np.linalg.norm(c)>1e-9: gens.append(c)
pool=[g.ravel() for g in gens]
r=np.linalg.matrix_rank(np.array(pool).T)
print("Lie dim           :", r, " E_0 in span:", r==np.linalg.matrix_rank(np.array(pool+[E0.ravel()]).T))
Rref=np.exp(1j*np.pi/8)*PR+np.exp(-3j*np.pi/8)*PV
Ad=lambda M: Rref@M@Rref.conj().T
print("Ad(J) == -K       :", all(np.allclose(Ad(J[i]),-K[i],atol=1e-9) for i in range(3)))
print("Ad(K) == +J       :", all(np.allclose(Ad(K[i]),J[i],atol=1e-9) for i in range(3)))
print("Ad(W) == W        :", all(np.allclose(Ad(W[i]),W[i],atol=1e-9) for i in range(3)))
print("R^4 == i E_0      :", np.allclose(np.linalg.matrix_power(Rref,4),1j*np.eye(4),atol=1e-9))
