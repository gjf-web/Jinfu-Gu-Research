"""Deterministic finite checks for the weak-contact inequalities, Python 3.10+.
The proof is analytic. No claim of convergence from these finite systems.
"""
from math import log, log1p
from itertools import product, combinations
from collections import defaultdict, Counter
import numpy as np

if not __debug__:
    raise RuntimeError("enable assertions")
def entropy(p):
    return -sum(x*log(x) for x in p if x>0)
def weight(w):
    return sum(x*x*(1-log(x)) for x in w)

# Small-total ideal edges: stable form of the smaller eigenvalue.
for n in (1,2,8,32,128,512,2048,8192):
    w=1/(256*n)
    s=(1+w*w)**.5
    p=w*w/(2*s*(s+1))
    ratio=(-p*log(p)-(1-p)*log1p(-p))/(w*w*(1-log(w)))
    print("equal dimers", n, "%.7f"%ratio)
    assert abs(ratio-(.5+(log(4)-1)/(4*(1-log(w))))) < w*w

def embed(n,ops):
    M=np.ones((1,1))
    for j in range(n):
        M=np.kron(M,ops.get(j,np.eye(2)))
    return M

# Disjoint contacts not commuting with anisotropic, interacting halves. Delta=1.
N=np.diag([0.,1.])
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
for a in (2,3,4,5):
    d=2**a
    half=1.3*sum(embed(a,{j:N}) for j in range(a))
    half+=.02*sum(embed(a,{j:X,j+1:X}) for j in range(a-1))
    H0=np.kron(half,np.eye(d))+np.kron(np.eye(d),half)
    spin=(X+Z)/2**.5
    w=[2.**(-j-9) for j in range(a)]
    V=[w[j]*embed(2*a,{j:X if j%2 else spin,a+j:spin}) for j in range(a)]
    H=H0+sum(V)
    val,U=np.linalg.eigh(H)
    omega=U[:,0]
    gap=val[1]-val[0]
    assert gap>1 and sum(w)<=1/256
    assert np.linalg.norm(H@omega-val[0]*omega)<1e-12
    L,s,R=np.linalg.svd(omega.reshape(d,d),full_matrices=False)
    p=s**2
    phi=np.kron(L[:,0],R[0])
    chi=omega-s[0]*phi
    Q=np.kron(np.eye(d)-np.outer(L[:,0],L[:,0]),np.eye(d)-np.outer(R[0],R[0]))
    assert np.linalg.norm(Q@chi-chi)<1e-12
    assert np.linalg.norm(Q@(H@chi-val[0]*chi+s[0]*(sum(V)@phi)))<1e-12
    Y=omega.reshape(d,d)
    sigma=np.kron(Y@Y.T,Y.T@Y)
    assert abs(sum(p)-1)<1e-12 and sum(np.sqrt(p))<=2
    for r in range(a+1):
        v=sum((x@omega for x in V[r:]),np.zeros_like(omega))
        if r<a:
            T=sum(V[r:])
            mean=np.einsum('ij,ji',sigma,T)
            variance=np.einsum('ij,ji',sigma@T,T)-mean**2
            assert p[0]**2*np.linalg.norm(Q@(T@phi))**2<=variance+1e-17
            assert variance<2*sum(y*y for y in w[r:])
        o=v-omega*(omega@v)
        assert o@o<=o@(H@o-val[0]*o)+1e-16
        z=sum(w[:r])**2/max(1,r)+sum(y*y for y in w[r:])
        assert sum(p[r+1:])<=z
    print("interacting",2*a,"gap %.6f entropy %.7g ratio %.6f"%
          (gap,entropy(p),entropy(p)/weight(w)))

# Enumerate all shifts. Count edges at first separation and compare leaf cuts.
side=8
sites=set(product(range(-4,4),repeat=2))
edges=[(u,v) for u,v in combinations(sorted(sites),2) if sum(abs(i-j) for i,j in zip(u,v))==1]
mass={x:(1 if x==(2,1) else .25 if x[1]==0 else 1/256) for x in sites}
total=Counter()
for h in product(range(side),repeat=2):
    def cell(x,s):
        return tuple((a-b)//s for a,b in zip(x,h))
    p=defaultdict(list)
    for x in sorted(sites):p[cell(x,side)].append(x)
    leaves={}
    def divide(block,s):
        if s==1 or sum(mass[x] for x in block)<=.25:
            for x in block:leaves[x]=(s,cell(x,s))
            return
        q=defaultdict(list)
        for x in block:q[cell(x,s//2)].append(x)
        for v in q.values():divide(v,s//2)
    for v in p.values():divide(v,side)
    assert set(leaves)==sites
    first=Counter()
    for x,y in edges:
        if leaves[x]==leaves[y]:continue
        s=next(s for s in (8,4,2,1) if cell(x,s)!=cell(y,s))
        assert s>=max(leaves[x][0],leaves[y][0])
        first[s]+=1
    assert sum(first.values())==sum(leaves[x]!=leaves[y] for x,y in edges)
    total.update(first)
assert all(total[s]*s<=len(edges)*side**2 for s in (1,2,4,8))
print("grid 64 shifts; first separation totals",sorted(total.items()))
print("PASS finite checks only")
