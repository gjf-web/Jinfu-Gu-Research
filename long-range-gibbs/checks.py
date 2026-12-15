"""Finite checks for the lattice estimates. Python 3, standard library."""
from fractions import Fraction as F
from math import ceil,log2,isqrt
from random import Random

def hilbert(side):
    if side==1:return [(0,0)]
    h=side//2
    z=hilbert(h)
    return ([(y,x) for x,y in z]+[(x,h+y) for x,y in z]
            +[(h+x,h+y) for x,y in z]+[(2*h-1-y,h-1-x) for x,y in z])
worst=F(0)
for k in range(1,6):
    s=2**k; path=hilbert(s)
    assert len(set(path))==s*s
    assert all(0<=x<s and 0<=y<s for x,y in path)
    for i,(x,y) in enumerate(path):
        for j in range(i):
            a,b=path[j]; dist=abs(a-x)+abs(b-y)
            assert i-j!=1 or dist==1
            worst=max(worst,F(dist*dist,i-j))
assert worst<=36
print('maximum squared distance / index gap through side 32:',worst)
count=0
for d in range(1,10):
    for a in range(1,min(36,(d+3)*6)+1):
        alpha=F(a,12)
        p=max(alpha/3,(2*alpha-d)/3)
        for k in range(1,41):
            w=2**k; length=2**ceil(k*p)
            m=w**d//length; size=4**((min(length**2,m).bit_length()-1)//2)
            assert size<=length**2 and m%size==w%length==0
            assert (2*length**2*isqrt(size))**12>=w**a
            count+=1
print('exact packing and envelope tests:',count)

def tr(a):return list(zip(*a))
def mm(a,b):return [[sum(x*y for x,y in zip(i,j)) for j in tr(b)] for i in a]
def sub(a,b):return [[x-y for x,y in zip(i,j)] for i,j in zip(a,b)]
def sq(a):return sum(x*x for r in a for x in r)
def step(a):
    if not sq(a):return a
    q=len(a[0])
    t=mm(tr(a),a)
    u=t
    for _ in range(ceil(log2(2*q))-1):u=mm(u,t)
    def ray(v):
        return sq(mm(a,tr([v])))/sq([v]) if sq([v]) else F(-1)
    v=max(tr(u),key=ray)
    w=[round(x*16*q/max(map(abs,v))) for x in v]
    aw=mm(a,tr([w]))
    b=sub(a,[[x[0]*y/sq([w]) for y in w] for x in aw])
    assert sq(a)-sq(b)==ray(w)
    # Frobenius norm squared divided by min dimension is at most top singular value squared.
    assert 9*ray(w)*min(len(a),q)>=sq(a)
    return b
rng=Random(73)
for q in range(1,18):
    orig=[[F(rng.randint(-13,13),rng.randint(1,6)) for _ in range(q)] for _ in range(5)]
    a=orig; left=orig; r=1
    while 2*r<=q:
        b=a
        for _ in range(r):b=step(b)
        left=sub(left,sub(a,b)); a=b; r*=2
    assert left==a and q<2*r
print('exact rational telescoping including the final band: 17 matrices, seed 73')
