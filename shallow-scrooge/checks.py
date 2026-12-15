"""Finite exact checks for the Clifford transfer theorem. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from sys import version
print(version)
if not __debug__:raise RuntimeError('enable assertions')

# Pauli labels x + 2^n z. Enumerate pure stabilizer subspaces, with signs ignored.
def parity(p):return p.bit_count() & 1
def anti(p,q,n):
    return parity((p & (q>>n))^(q & (p>>n)))
def lagrangians(n):
    spaces={frozenset({0})}
    for i in range(n):
        nxt=set()
        for S in spaces:
            for p in range(1,4**n):
                if p not in S and all(not anti(p,q,n) for q in S):
                    nxt.add(S|frozenset(q^p for q in S))
        spaces=nxt
    return spaces
def measure(S,p,n):
    T={q for q in S if not anti(q,p,n)}
    return T|{q^p for q in T}
def pure_A(S,n):
    return any(q in S for q in (1,1<<n,(1<<n)+1))
n=3
spaces=lagrangians(n)
assert len(spaces)==135
drops=0
for S in spaces:
    i=2<<n
    witnesses=[p for p in (1,1<<n,(1<<n)+1) if p not in S and (p^i) in S]
    assert bool(witnesses)==(not pure_A(S,n) and pure_A(measure(S,i,n),n))
    if not witnesses:continue
    drops+=1
    good=0
    for axis in (4,4<<n,4+(4<<n)):
        T=measure(S,axis,n)
        if not pure_A(T,n):
            assert pure_A(measure(T,i,n),n)
            good+=1
    assert good>=2
print('three-qubit pure unsigned stabilizers and drops',len(spaces),drops)

# Signed physical Bell vector label (x,z) acts on |k,k+x> with phase (-1)^(z.k).
# Conjugate both copies by the same circuit of H,S,CNOT,X gates by propagating
# Bell-label eigenvalues. The symplectic label on the right is the eigenvalue
# under XX for z and under ZZ for x. S introduces an affine flip due to Y^T=-Y.
def decoder(n,x,z):
    mask=(1<<n)-1
    x,z=z,x
    z^=x^mask
    for i in reversed(range(n-1)):
        x^=((x>>i)&1)<<(i+1)
        z^=((z>>(i+1))&1)<<i
    return x,z
# Independently evolve the doubled vector in the computational basis, omitting
# all common normalization factors. Values stay small Gaussian integers.
def direct(n,x,z):
    M=1<<n
    H=[[0j]*M for _ in range(M)]
    for j in range(M):
        H[j][j^x]=(-1)**parity(j&z)
    def had(x):
        for i in range(n):
            for k in range(M):
                if not (k&(1<<i)):
                    l=k^(1<<i)
                    x[k],x[l]=x[k]+x[l],x[k]-x[l]
        return x
    H=list(map(had,H))
    H=list(map(had,map(list,zip(*H))))
    def perm(j):
        j^=1
        for i in reversed(range(n-1)):
            j^=((j>>i)&1)<<(i+1)
        return j
    X,Z=decoder(n,x,z)
    c=None
    for i in range(M):
        k=perm(i)
        for j in range(M):
            l=perm(j)
            w=H[i][j]*(1j**((i.bit_count()+j.bit_count())%4))
            if k^l!=X:assert w==0
            else:
                assert w!=0
                f=w*(-1)**parity(k&Z)
                if c is None:c=f
                assert c==f
tested=0
for n in range(1,6):
    pairs=list(product(range(1<<n),repeat=2))
    labels=[decoder(n,x,z) for x,z in pairs]
    assert set(labels)==set(pairs)
    if n<=4:
        for x,z in pairs:direct(n,x,z)
        tested+=len(labels)
    for r in range(1,n+1):
        D=1<<r
        active=[(x,z%(1<<r)) for x,z in labels if x<D and not parity(x&z)]
        K=2**(n-r)*D*(D+1)//2
        assert len(active)==K
        for u,v in product(range(D),repeat=2):
            if u==v==0:continue
            neg=sum(parity((x&v)^(z&u)^(u&v)) for x,z in active)
            assert F(neg,K)==F(D,2*(D+1))>=F(1,3)
print('Bell labels independently evolved through four qubits',tested)
print('all active counts and all logical Pauli deficits through five qubits passed')
for n in range(1,101):
    for r in range(1,n+1):
        K=2**(n-1)*(2**r+1)
        m=(K-1).bit_length()+2
        assert m<=2*n+5
        lam=F(K,2**m)
        assert F(1,8)<lam<=F(1,4)
        # geometric sum for all prefixes strictly below m
        Y=lam*(1-F(1,128**m))/254
        assert lam*(1-lam)/3-2*Y>F(1,64)
print('affine prefix probability inequalities through 100 qubits passed')
for d in range(0,257):
    for R in range(100*(d+1),100*(d+1)+1000):
        s=R//40
        assert s>=2 and 2*(s+2)+2*(s+d)<=R//3
assert 64*F(3,2)**4==324
print('three-square placement through depth 256 passed; transfer constant 648')
