"""Finite algebra checks for the homogeneous example. Python 3. No packages.
Only group, coordinate, cut coefficients and sample holonomies are checked.
The size-uniform gap and entropy comparison are analytic."""
from itertools import product
from fractions import Fraction
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
G = list(product(range(4), range(2), range(2), range(2)))
one, r, s = G[0], (1,0,0,0), (0,1,0,0)
def mul(x,y):
    a,b,d,c=x
    A,B,H,C=y
    return ((a+(-1)**b*A)%4,b^B,d^H,c^C)
def inv(x):
    a,b,d,c=x
    return ((-(-1)**b*a)%4,b,d,c)
def alpha(x):
    a,b,d,c=x
    return (a,b,d^b,c)
def tau(x):
    return mul(alpha(x),(0,0,0,1))
def encode(x):
    a,b,d,c=x
    return 8*a+4*b+2*(d^(b*c))+c
def sign(x):
    return (-1)**(x[1]*x[3])
def edge(x,y):
    return mul(inv(x),y)
def project(u):
    return [edge(x,y) for x,y in zip(u,u[1:])]
def total(xs):
    p=one
    for x in xs:
        p=mul(p,x)
    return p

assert len(set(map(encode,G)))==len(G)==32 and mul(r,s)!=mul(s,r)
assert sum((-1)**x[1] for x in G)==0
for x in G:
    assert encode(tau(x))==encode(x)^1
    assert sign(tau(x))*sign(x)==(-1)**x[1] and mul(inv(x),x)==one
    for h in G:
        assert tau(mul(x,h))==mul(tau(x),alpha(h))
        assert tau(mul(inv(h),x))==mul(inv(alpha(h)),tau(x))
        assert (mul(h,x)==x)==(h==one)
for a,b,c in product(G,repeat=3):
    assert mul(mul(a,b),c)==mul(a,mul(b,c))
    assert total(project([a,b,c]))==edge(a,c)
print("32 labels, 1024 shift-equivariance pairs, 32768 height triples OK")
tr_swap=sum((x,y)==(y,x) for x,y in product(G,repeat=2))
assert Fraction(tr_swap,len(G)**2)==Fraction(1,32)
assert [Fraction(sum(x==b for x in [0,1]),2) for b in [0,1]]==[Fraction(1,2)]*2
print("bare flag and both cut all-target prefactors: 1/32, 1/2, 1/2")
rng=Random(461216)
for m in [1,2,3,7,16,64]:
    for _ in range(32):
        u=[rng.choice(G) for _ in range(2*m+1)]
        xs=project(u)
        assert len({tuple(mul(g,p) for p in u) for g in G})==len(G)
        assert all(project([mul(g,p) for p in u])==xs for g in G)
        y=xs.copy()
        y[0]=mul(s,y[0])
        for i in range(len(y)-1):
            h=edge(y[i],xs[i])
            assert h!=one
            y[i]=mul(y[i],h)
            y[i+1]=mul(inv(h),y[i+1])
        k=edge(y[-1],xs[-1])
        assert k==mul(inv(total(xs)),mul(inv(s),total(xs))) and k[1]==1
        assert y[:-1]==xs[:-1] and mul(y[-1],k)==xs[-1]
        assert sign(tau(y[-1]))*sign(tau(xs[-1]))*sign(y[-1])*sign(xs[-1])==-1
    print("cells",m,"32 sampled fibers, negative walks of length",2*m+1)
