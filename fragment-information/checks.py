"""Finite tests using Python 3.13 and standard-library integer and rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as multisets
from collections import Counter
if not __debug__:raise ValueError("enable assertions")
def ceil(n,d):return (n+d-1)//d
def predicted(a,b,D,L):
    if L==1:return Q(1,ceil(D,b))
    if D>(a-1)*b:
        h=b//(D-(a-1)*b)
        return Q(h,(a-1)*h+1)
    if b<=(L-1)*D:return Q(b,D)
    if b<L*D:return L-1+Q(1,ceil(D,b-(L-1)*D))
    return Q(L)
def optimum(a,b,D,L):
    # Unlabelled right neighborhoods, including repeated and unused vertices.
    allowed=[s for s in range(1<<D) if s.bit_count()<=a]
    best=0
    for graph in multisets(allowed,b):
        if any(not 1<=sum(c>>z&1 for c in graph)<=L for z in range(D)):continue
        score=min(Q(sum(bool(c&s) for c in graph),s.bit_count()) for s in range(1,1<<D))
        best=max(best,score)
    return best
def parts(n,h):return [n//h+(i<n%h) for i in range(h)]
def blocks(a,b,D,L):
    if L==1:return [(u,1) for u in parts(D,min(b,D))]
    if D>(a-1)*b:
        return [((a-1)*v+1,v) for v in parts(b,D-(a-1)*b)]
    if b<=(L-1)*D:return [(D,b)]
    if b<L*D:return [(u,(L-1)*u+1) for u in parts(D,b-(L-1)*D)]
    return [(1,L)]*D
def verify(a,b,D,L):
    pieces=blocks(a,b,D,L)
    assert sum(x for x,y in pieces)==D and sum(y for x,y in pieces)<=b
    assert min(Q(v,u) for u,v in pieces)==predicted(a,b,D,L)
    for u,v in set(pieces):
        # Integer overlap lengths, amplitude square = length/v.
        edges=[]
        i=j=0
        while i<u and j<v:
            r=(i+1)*v;s=(j+1)*u
            w=min(r,s)-max(i*v,j*u)
            assert w>0
            edges.append((i,j,w))
            i+=int(r<=s);j+=int(s<=r)
        # Consecutive overlaps with each interval form a consecutive list.
        # Edge number modulo a therefore gives a proper coloring here.
        amps={(k%a,j): (i,w) for k,(i,j,w) in enumerate(edges)}
        assert len(amps)==len(edges)==len(set((k%a,i) for k,(i,j,w) in enumerate(edges)))
        assert max(Counter(i for i,j,w in edges).values())<=L
        inp=[0]*u;out=[0]*v
        for (r,j),(i,w) in amps.items():inp[i]+=w;out[j]+=w
        assert inp==[v]*u and out==[u]*v
count=0
for a in range(2,5):
    for L in range(1,a+1):
        for D in range(1,5):
            for b in range(ceil(D,a),6):
                assert optimum(a,b,D,L)==predicted(a,b,D,L)
                count+=1
print(count,'unlabelled graph optimizations')
count=0
for a in range(2,9):
    for L in range(1,a+1):
        for D in range(1,40):
            for b in range(ceil(D,a),43):
                verify(a,b,D,L);count+=1
print(count,'rational weight and color tests')
def norm4(x):return int(x.real)**2+int(x.imag)**2
# Quarter split inequality multiplied by 4^3. Gaussian averaging is analytic.
for k in range(-64,65):
    for j in range(-20,21):
        u=complex(k,j)
        assert min(16,norm4(u+12))*3+min(144,norm4(u+4))>=16
print('quarter split with w=16, 5289 complex Gaussian integer values of u')
for a in range(3,11):
    for t in range(1,11):
        b=a*t;D=(a*a-1)*t
        assert (Q(b,D)-predicted(a,b,D,a))/a==Q(1,a*a*(a*a-1))
        assert Q(a*a-1,a)>predicted(a,a*a-1,a,a)
print('PASS finite diagnostics, both separations and integer steps')
