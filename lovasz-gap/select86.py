"""Deterministic point selection for Q86 using exact conditional pair sums."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt
import platform


@lru_cache(None)
def K(m, j, d):
    return sum((-1)**a * comb(d, a)*comb(m-d, j-a) for a in range(j+1))


def inverse(a):
    n = len(a)
    b = [list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        assert b[i][i] > 0
        b[i] = [v / b[i][i] for v in b[i]]
        for j in range(n):
            if j!=i and b[j][i]:
                b[j] = [x-b[j][i]*y for x,y in zip(b[j],b[i])]
    return [r[n:] for r in b]


def tr(a):
    return sum(row[i] for i,row in enumerate(a))


def above(t,n):
    return 1000+F(1000*t,n)


def make(m,n):
    M=2**m
    k=next(i for i in range(m//2+1) if comb(m,i)>=n)
    d=max(x for x in range(2,m,2) if 2*x<=m and (m-2*x)**2>=4*k*m)
    v=comb(m,d)
    rho=F(v,M)
    assert n*100<=M
    assert 2*sum(comb(m,j) for j in range(k))<=4*n
    assert all(K(m,d,j)>0 for j in range(k))
    L=F(1)
    while L*L<n*rho:
        L*=2
    while L*L>=4*n*rho:
        L/=2
    lo=range(k,m-k+1)
    f=[sum(K(m,d,j)*K(m,j,r) for j in lo) for r in range(m+1)]
    g=[sum(K(m,d,j)**2*K(m,j,r) for j in lo) for r in range(m+1)]
    a=[-F(x,M)/L for x in f]
    b=[F(x,M*v) for x in g]
    assert a[0]<=2 and b[0]<=1
    # The complete cube's spectral inequalities can be checked on m+1 weights.
    assert all(K(m,d,j)**2*n<=M*v for j in lo)
    return k,d,L,(a,b)


def select(m,n,full_check=False):
    k,d,L,fams=make(m,n)
    chosen=[]
    worst=0
    def R(f,t):
        return inverse([[above(t,n)*(i==j)-f[(i^j).bit_count()]
                         for i in chosen] for j in chosen])
    def quadratic(f,t):
        b=R(f,t+1)
        slack=tr(R(f,t))-tr(b)+F(1,100)
        assert slack>0
        return [[b[i][j]+sum(x*y for x,y in zip(b[i],b[j]))/slack
                 for j in range(t)] for i in range(t)]

    for t in range(n):
        weights=[quadratic(f,t) for f in fams]
        # Align the prefix at the high end of a length-m bit string.
        @lru_cache(None)
        def corr(j,r,h,da,db):
            f=fams[j]
            return sum(comb(r-h,u)*comb(h,v)*f[da+u+v]*f[db+u+h-v]
                       for u in range(r-h+1) for v in range(h+1))/2**r
        def cond(x,r):
            e=[((i^x)>>r).bit_count() for i in chosen]
            out=F(100*e.count(0),2**r)
            for i in range(t):
                for j in range(i,t):
                    h=((chosen[i]^chosen[j])%(2**r)).bit_count()
                    for v in range(2):
                        out+=(1+(i!=j))*weights[v][i][j]*corr(v,r,h,e[i],e[j])
            return out
        x=0
        now=cond(x,m)
        assert now<=45
        if full_check:
            assert now==sum(cond(i,0) for i in range(2**m))/2**m
        for r in reversed(range(m)):
            y=x+2**r
            c0,c1=cond(x,r),cond(y,r)
            assert c0+c1==2*now
            if c0>45:
                x=y
            now=c1 if c0>45 else c0
            assert now<=45
        assert x not in chosen
        worst=max(worst,now)
        chosen.append(x)
        for f in fams:
            assert tr(R(f,t+1))<=F(t+1,100)
    print("m n k d Lambda:",m,n,k,d,L,"max final score <",int(worst)+1)
    print("selected:",*chosen)
    print("pairs at distance d:",sum((x^y).bit_count()==d for x in chosen for y in chosen if x<y))


if __name__=="__main__":
    print("Python",platform.python_version())
    select(12,5,True)
    select(28,12)
    select(24,25)
