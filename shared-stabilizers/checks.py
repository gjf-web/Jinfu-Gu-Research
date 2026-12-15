"""Two-qubit Clifford, Bell-rectangle and finite occupancy checks.
Python >= 3.10 plus NumPy. Small Gaussian integers in complex128 here
have exact arithmetic; this is a separate finite check of the formulas.
"""
from itertools import product, permutations, combinations
from collections import Counter
from math import comb, factorial
from fractions import Fraction as F
import numpy as np
if not __debug__:
    raise RuntimeError("enable assertions")
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
Y=1j*X@Z
H=np.array([[1,1],[1,-1]],complex)
S=np.diag([1,1j])
paulis=(I,X,Z,Y)
labels=[i for i in range(16) if (i//4==3)==(i%4==3)]
P={i:np.kron(paulis[i//4],paulis[i%4]) for i in labels}
CX=np.eye(4)[[0,1,3,2]]
gens=[(np.kron(g,I),d) for g,d in [(H,2),(S,1)]]
gens+=[(np.kron(I,g),d) for g,d in [(H,2),(S,1)]]+[(CX,1)]
def lift(U,t):
    out={}
    for i in labels:
        M=U@P[i]@U.T
        (j,z),=[(j,z) for j in labels for z in (1,-1,1j,-1j)
               if np.array_equal(M,(t*z)*P[j])]
        out[i]=(j,z)
    return out
def compose(A,B):
    return {i:(A[j][0],z*A[j][1]) for i,(j,z) in B.items()}
def key(A):return tuple(A[i][0] for i in labels)
Id={i:(i,1) for i in labels}
generators=[lift(g,t) for g,t in gens]
queue=[Id]
seen={key(Id)}
for A in queue:
    for B in generators:
        C=compose(A,B)
        if key(C) not in seen:
            queue.append(C);seen.add(key(C))
assert len(queue)==720
def rectangles():
    for i,j,k in permutations(labels,3):
        l=i^j^k
        if l in labels:yield i,j,k,l
rects=set(rectangles())
assert len(rects)==10*9*4
def sign(i,j,k,l):
    return np.trace(P[i]@P[j].T@P[k]@P[l].T)/4
sig={r:sign(*r) for r in rects}
assert set(sig.values())=={1,-1}
for output in [(0,4,6,2),(4,8,10,6)]:
    images=Counter()
    for A in queue:
        a,b,c,d=[A[i] for i in output]
        inp=(a[0],b[0],c[0],d[0])
        images[inp]+=1
        assert sig[output]==sig[inp]*a[1]*np.conj(b[1])*c[1]*np.conj(d[1])
    assert set(images)==rects and set(images.values())=={2}
print("permutations",len(queue),"rectangles",len(rects),"phase covariance passed")
psi=np.array([1,1j,2-1j,1-2j])
v={i:psi@P[i]@psi for i in labels}
norm=sum(absval.conjugate()*absval for absval in v.values())
assert norm==4*(psi.conj()@psi)**2
def term(v,i,j,k,l):return v[i]*v[j].conjugate()*v[k]*v[l].conjugate()
R=sum(sig[r]*term(v,*r) for r in rects)
degenerate=sum(sign(*r)*term(v,*r) for r in product(labels,repeat=4)
               if len(set(r))<4)
assert R+degenerate==4*norm**2
off=0
trace=0
for A in queue:
    f={j:z*v[i] for i,(j,z) in A.items()}
    mat=np.array([[f[4*x+y] for y in (0,2)] for x in range(3)])
    M=2*mat@mat.conj().T
    trace+=np.trace(M)
    off+=sum(M[i,j]*M[j,i] for i,j in permutations(range(3),2))
assert trace*5==len(queue)*6*norm
pair=sum(term(v,i,j,j,i) for i,j in permutations(labels,2))
# Six ordered off-diagonal entries, K=2, two diagonal and two rectangle terms.
assert off==6*4*(2*(720//90)*pair+2*(720//360)*R)
print("trace ratio",F(int(trace.real),len(queue)*int(norm.real)),
      "mean offdiag HS squared",F(int(off.real),len(queue)*int(norm.real)**2))
# All affine 2-flats on even labels in three qubits, T=2, one stabilizer.
E={i for i in range(64) if sum(((i>>(2*j))&3)==3 for j in range(3))%2==0}
support={4*4*x+4*y+z for x,y,z in product(range(3),range(3),(0,2))}
def flats(E):
    return {tuple(sorted((i,j,k,i^j^k))) for i,j,k in combinations(E,3) if i^j^k in E}
allF=flats(E)
counts=Counter(len(support.intersection(f)) for f in allF)
print("three-qubit occupancy",sorted(counts.items()))
assert sum(counts.values())==36*35*18//24
for k in (1,2):
    assert F(sum(comb(j,k)*c for j,c in counts.items()),len(allF))==F(comb(4,k)*comb(18,k),comb(36,k))
# In an even affine 2-flat the fourth member is fixed by the first three.
assert counts[4]==len(flats(support))
assert sum(comb(j,3)*c for j,c in counts.items())==sum(1 for i,j,k in combinations(support,3)
                                                       if i^j^k in E)
# Integer transition check. Comparing T=2a gives 1/2 at the CLT center
# up to a central binomial correction, with the exact Haar threshold below N+a.
for a in (4,32,256,2048):
    mass=F(sum(comb(2*a,i) for i in range(a)),4**a)
    assert 2*mass+F(comb(2*a,a),4**a)==1
    print("phase",a,"heavy Bell mass",float(mass))
print("PASS finite checks only")
