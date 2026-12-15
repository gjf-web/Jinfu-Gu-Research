"""Rational contour recursions versus integer finite-chain walks. Python 3.13 standard library."""
from fractions import Fraction as Q
from math import comb, factorial
from collections import defaultdict
from functools import lru_cache
if not __debug__:raise ValueError("Enable assertions")
def accum(*polys):
    p=defaultdict(Q)
    for f in polys:
        for e,v in f.items():p[e]+=v
    return {e:v for e,v in p.items() if v}
def opposite(h):
    return {e:-v for e,v in h.items()}
def B(h):
    return {(i+1,j+1):v/((i+1)*(j+1)) for (i,j),v in h.items()}
def A(h):
    t=defaultdict(Q)
    for (i,j),v in B(h).items():
        t[i+j,0]+=v/2
        t[0,i+j]+=v/2
    return t
def transfer(h):
    return accum(A(A(h)),B(accum(A(h),opposite(B(h)))))
def coeff(m,all_subsets):
    h={(0,0):Q(1)}
    if all_subsets:
        assert m%2
        for _ in range((m-1)//2):h=transfer(h)
    else:
        for _ in range(m-1):h=opposite(A(h))
    ans=sum(B(h).values())
    assert abs(ans)>=Q(1,2**m*factorial(m))
    return ans/4**m
@lru_cache(None)
def neighbors(n,x):
    return tuple(y for i in range(n) if not ((y:=x^(1<<i)) & (y>>1)))
def walks(n,x,k):
    assert not (x&(x>>1))
    a=[{x:1}]
    for _ in range(k):
        row=defaultdict(int)
        for y,v in a[-1].items():
            for z in neighbors(n,y):row[z]+=v
        a.append(dict(row))
    return a
def raw(a,b,k):
    # i^k, 2^-k and 1/k! are omitted. Ordered walk pairs directly implement A^u n A^v.
    return sum((-1)**v*comb(k,v)*sum(c*b[v].get(y,0) for y,c in a[k-v].items() if y&2) for v in range(k+1))
def diag(m,all_subsets):
    sites=list(range(0,m+2,2)) if all_subsets else [m+1]
    result=[Q(0)]*(m+1)
    for mask in range(1<<len(sites)):
        x=sum((mask>>i&1)<<j for i,j in enumerate(sites))
        w=walks(m+2,x,2*m)
        for t in range(m+1):
            result[t]+=Q((-1)**(t+mask.bit_count())*raw(w,w,2*t),4**t*factorial(2*t))
    assert not any(result[:-1]) and result[m]==coeff(m,all_subsets),(result,coeff(m,all_subsets))
    return result[m]
for m in range(1,10):
    a=diag(m,False)
    b=diag(m,True) if m%2 else None
    print('centers',m,'window',a,'all subsets',b)
for m in range(2,12):
    x=sum(1<<j for j in range(1,m+1,2))
    y=x^((1<<(m+1))-2)
    a,b=walks(m+1,x,m),walks(m+1,y,m)
    assert not any(raw(a,b,k) for k in range(m))
    assert abs(raw(a,b,m))==1
print('alternating coherent words, lengths 2 through 11 passed')
for m in range(1,42,2):coeff(m,True)
print('PASS exact coefficient diagnostics. No verification of the analytic minimax estimates.')
