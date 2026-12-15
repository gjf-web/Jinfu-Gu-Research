"""Reproduce the shadow and circle certificate with Python integers. Run without -O."""
from math import comb, prod, gcd
from fractions import Fraction as Q
from functools import reduce
import sys

m=607
starts=[1,3,5,7,9,12,15,19,22,25,29,34,39,45,54,119,18000]
s=2*len(starts)
L=4
Rmax=Q(579,1000)

def mul(a,b):
    ans=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: ans[i+j]+=x*y
    return ans

def lin(n,b=1):
    return [comb(n,i)*b**i for i in range(n+1)]

def add(v,w,a=1,k=0):
    for i,c in enumerate(w):
        v[k+i]+=a*c

def evalpoly(v,x):
    y=0
    for t in v[::-1]:y=y*x+t
    return y

def kernel():
    # From powers of x falling, use x (x)_i = (x)_(i+1) + i (x)_i.
    f=[1]
    for b in starts:
        for a in (b,b+1):
            f=[(i-a)*x+y for i,(x,y) in enumerate(zip(f+[0],[0]+f))]
    for x in range(s+1):
        assert sum(c*prod(range(x-i+1,x+1)) for i,c in enumerate(f))==prod((x-b)*(x-b-1) for b in starts)
    c=[v*(-8)**i*prod(range(m-s,m-i)) for i,v in enumerate(f[::-1])]
    g=reduce(gcd,c)
    assert min(c)>0
    return [a//g for a in c]
P=kernel()
def u(t):return t*(1-t)/(1+t)**2
def lam(t):
    val=evalpoly(P,u(t))
    slope=evalpoly([i*b for i,b in enumerate(P)][1:],u(t))
    return 2*t*t/(1-t*t)+slope*t*(1-3*t)/(m*(1+t)**3*val)
def phi(t):return (1-t)/(1+3*t)

def angle():
    # Matrix indexed by degree in v, then r. y=cos(theta)=(1-v)/(1+v).
    D=2*s+2*L
    M=8*s+4*L
    H=[[0]*(M+1) for i in range(D+1)]
    n=[0]*(2*s+1)
    for j,p in enumerate(P):
        add(n,mul(lin(j,-1),lin(2*s-2*j)),p,j)
    n2=mul(n,n)
    for k in range(2*s+1):
        # (1+2ry+r^2)^(2s) after clearing (1+v)^(2s)
        t=mul(n2,mul(lin(4*s-2*k),lin(2*k,-1)))
        for j in range(L+1):
            b=2*(L-j)
            a=mul(t,mul(lin(b),lin(b,-1)))
            coef=comb(2*s,k)*comb(m,j)*16**j
            for i in range(b+1):
                add(H[k+j+i],a,coef*comb(b,i),2*j)
    base=mul(lin(4*s+2*L),lin(2*L,-1))
    for j in range(2*s+1):
        # Contribution of |a-b|=j to |N|^2 by Re (1+i sqrt(v))^(2j)
        t=[0]*(4*s+1)
        for b in range(2*s-j+1):
            t[2*b+j]=n[b]*n[b+j]*(1 if not j else 2)
        a=mul(base,t)
        f=mul([(-1)**i*comb(2*j,2*i) for i in range(j+1)],lin(D-j))
        for i,c in enumerate(f):add(H[i],a,-c)
    assert not any(H[0]) and not any(v[0] for v in H)
    return [row[1:] for row in H[1:]]

def hom(v,p,q):
    # r=(p/q)x/(1+x), multiplied by (q(1+x))^d.
    d=len(v)-1
    w=[0]*(d+1)
    for i,c in enumerate(v):
        if c:
            a=c*p**i*q**(d-i)
            for j in range(i,d+1):
                w[j]+=a*binom[d-i][j-i]
    return w

if __name__=='__main__':
    assert __debug__
    print('Python',sys.version.split()[0], 'm,s,L',m,s,L,flush=True)
    l,r=Q(57819106560,10**11),Q(57819106562,10**11)
    assert 1<lam(r) and lam(l)<1 and Q(1,3)<l<r<Rmax
    dl,du=(1-lam(phi(l)))/3,(1-lam(phi(r)))/3
    print('endpoint bracket', float(dl),float(du),flush=True)
    assert Q(3163567007,10**10)<dl<du<Q(3163567009,10**10)
    H=angle()
    print('columns, rows',len(H[0]),len(H),flush=True)
    binom=[lin(d) for d in range(len(H[0]))]
    W=[hom(v,Rmax.numerator,Rmax.denominator) for v in H]
    def split(a):
        d=len(a)-1
        lo,hi=[0]*(d+1),[0]*(d+1)
        for i,b in enumerate(a):
            for j in range(i+1):
                hi[j]+=b*binom[i][j]
            for j in range(i,d+1):
                lo[j]+=b*binom[d-i][j-i]
        return lo,hi
    # v=32*z, then two successive positive half-line subdivisions.
    cells=0
    for column in zip(*W):
        scaled=[v*32**j for j,v in enumerate(column)]
        for first in split(scaled):
            for leaf in split(first):
                assert min(leaf)>0
                cells+=len(leaf)
    print('strictly positive integers in the four tables',cells)
    assert cells==4*288*76
    print('PASS. Algebraic certificate only. No finite onset inferred.')
