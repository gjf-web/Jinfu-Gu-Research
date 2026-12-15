"""Deterministic checks of examples and finite tests, not a simulation of mixing."""
import numpy as np
from itertools import combinations,product
print("numpy",np.__version__)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
Y=1j*X@Z
G=[np.kron(m,I) for m in (X,Z)]+[np.kron(Y,m) for m in (X,Y,Z)]
U=np.kron(I,1j*Y)
assert np.allclose(U@U.conj(),-np.eye(4))
assert all(np.allclose(g@U,U@g.conj()) for g in G)
def check_dimension(d,gen):
    E=np.eye(d)
    skew=[np.outer(E[i],E[j])-np.outer(E[j],E[i]) for i,j in combinations(range(d),2)]
    mat=np.stack([np.concatenate([(g@a-a@g.conj()).flatten() for g in gen]) for a in skew])
    return len(skew)-np.linalg.matrix_rank(mat,tol=1e-10)
assert check_dimension(4,G)==1
assert check_dimension(2,[X,Y,Z])==0
def rank(v,A):
    B=np.column_stack([(np.eye(len(v))-np.outer(v,v.conj()))@g@v for g in A])
    return np.linalg.matrix_rank(np.vstack([B.real,B.imag]),tol=1e-10)
pairs=[g@h-h@g for g,h in combinations(G,2)]
D=np.eye(4)
grid=(0,1,1j,2-1j)
samples=0
for val in product(grid,repeat=4):
    if not any(val): continue
    v=np.array(val)/np.linalg.norm(val)
    assert abs(sum((2*np.vdot(v,g@v).real)**2 for g in G)-4)<1e-12
    assert (rank(v,G),rank(v,G+pairs))==(4,6)
    samples+=1
for i,g in enumerate(G):
    a=(-1)**i*(i+1)/14
    D=(np.cosh(a)*np.eye(4)+np.sinh(a)*g)@D
s=np.linalg.svd(D,compute_uv=False)**2
s/=s.sum()
assert max(abs(s[::2]-s[1::2]))<1e-13 and s[1]-s[2]>.01
print("skew solution dimensions 1,0. Signal square 4. Tangent ranks 4 and 6 on",samples,"vectors.")
print("normalized spectrum of product",s.round(8))
for d in range(3,8):
    e=np.eye(d)
    A=[np.outer(e[i],e[j])-np.outer(e[j],e[i]) for i,j in combinations(range(d),2)]
    C=np.vstack([np.kron(g,e)-np.kron(e,g.T) for g in A])
    assert np.linalg.matrix_rank(C,tol=1e-10)==d*d-1
    v=(e[0]+1j*e[1])/np.sqrt(2)
    assert abs(v@v)<1e-14 and e[0]@e[0]==1
print("rotation commutant dimension 1 in d=3,...,7. Invariant takes values 0,1.")
