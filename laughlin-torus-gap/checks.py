"""Finite-width fermionic certificate. Python >=3.10, standard library.
Input: anc/certificate.json in https://arxiv.org/src/2610.12700v1
Pass the JSON path as first argument or place the file under anc/.
No program from the source archive is imported or executed.
Uses the author's prior seven-row Jacobi formulas with new index bounds.
The test is on a spanning set of actual exterior coefficients, via
fraction-free symmetric elimination. It does not use characteristic signs
from the supplied data or the companion verifier.
"""
from fractions import Fraction as F
from math import comb, factorial as fac, gcd, prod
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import sys, hashlib, json

def read():
    p = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("anc")/"certificate.json"
    raw = p.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "b9a94d46c8a90e0206d98b700712686d3f2bc2725efcadab3e6513759abbba81"
    print("Gao 2610.12700v1 input SHA256",digest)
    obj=json.loads(raw)
    assert obj["P"]==10**13
    rows=[]
    for item in obj['rows']:
        t,l=item['t'],item['l']
        assert 0<=t<=17
        levels=[{} for _ in range(19)]
        for p,j,value in item['a']:
            i=p+j-t
            assert 0<=i<=18 and 0<=p<=17 and 0<=j<=18
            assert p not in levels[i]
            levels[i][p]=value
        rows.append((t,l,levels))
    assert len(rows)==64
    return rows,{e["D"]:F(e["num"],e["den"]) for e in obj["eps_D"]}

P=10**13
# Krawtchouk coefficients for (x-1)^m (u*x+1)^(d-m)
@lru_cache(None)
def kraw(u,m,d,p):
    if m<0 or m>d or p>d or p<0:return 0
    return sum((-1)**(m-i)*comb(m,i)*comb(d-m,p-i)*u**(p-i)
               for i in range(max(0,p-d+m),min(m,p)+1))

def triples(rows):
    out=[]
    for m in (2,*range(4,36)):
        total=F(0)
        for t,l,levels in rows:
            for i,L in enumerate(levels):
                d=t+i
                if d<m:continue
                g=sum(a*kraw(2,m,d,p) for p,a in L.items())
                total+=F(2**m*comb(d,m)*g*(g+2*l*kraw(2,m,d,t)),3**d*2**t*comb(d,t))
        out.append(F(3,2)*(3*m-1)*F(-1,2)**m-total/P**2)
    assert len(out)==33 and min(out)>F(19,10**9)
    print("33 positive 3-body margins, smallest",min(out))

# Components of the unnormalized relative vector at fixed D,T.
def column(D,T,p,j,k):
    return [(kraw(1,r,j+k,j)*kraw(1,D-r,T-r,p)) << (r//2)
            for r in range(1,D+1,2)]

def spanning(D):
    # Actual increasing Slater monomials. Only row scalars are discarded.
    pivots={}
    for x in range(D+2):
        for y in range(x+1,D+2):
            for z in range(y+1,D+2):
                w=D+1-x-y-z
                if w<=z:break
                A=(x,y,z,w)
                v=[0]*((D+1)//2)
                for a,b in combinations(range(4),2):
                    p=A[a]+A[b]-1
                    j,k=[A[l] for l in range(4) if l not in (a,b)]
                    weight=(-1)**(a+b-1)*(A[a]-A[b])*fac(p)*fac(j)*fac(k)
                    v=[s+weight*c for s,c in zip(v,column(D,D,p,j,k))]
                for h in range(len(v)):
                    if not v[h]:continue
                    if h not in pivots:
                        pivots[h]=v
                        break
                    u=pivots[h]
                    v=[u[h]*s-v[h]*t for s,t in zip(v,u)]
                    common=gcd(*v)
                    if common>1:v=[s//common for s in v]
    return list(pivots.values())

def integer_form(rows,D,eps):
    # (2 chi+eps I)-E, expressed on rational coefficient vectors.
    # The matrix returned is rescaled by P^2 2^124 (53-D)! (D!)^2.
    rlist=list(range(1,D+1,2))
    n=len(rlist)
    base=fac(53-D)
    norm=P**2*2**124*base
    buf=[[0]*n for _ in range(n)]
    for t,_,levels in rows:
        for i,A in enumerate(levels):
            for k in range(i,19):
                T=t+i+k
                if T<D:continue
                def vec(i,k):
                    y=[0]*n
                    for p,c in levels[i].items():
                        j=t+i-p
                        weight=c<<p
                        for a,v in enumerate(column(D,T,p,j,k)):
                            y[a]+=weight*v
                    return y
                u=vec(i,k)
                v=vec(k,i) if k!=i else u
                scale=(fac(t)*fac(i)*fac(k)*(base//fac(T-D))) << (126-2*T-t)
                for a in range(n):
                    for b in range(a,n):
                        buf[a][b]+=scale*(u[a]*v[b]+(v[a]*u[b] if i!=k else 0))
    for a,r in enumerate(rlist):
        for b in range(a,n):
            buf[a][b]*=comb(D,r)*comb(D,rlist[b])
            buf[b][a]=buf[a][b]
        c=(eps+2*(r==1))*norm*fac(D)*comb(D,r)
        assert c.denominator==1
        buf[a][a]+=int(c)
    return buf

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def certify(rows,eps):
    ranks=[]
    for D in range(1,54):
        L=spanning(D)
        ranks.append(len(L))
        if not L:continue
        M=integer_form(rows,D,eps.get(D,0))
        Q=[[dot(x,y) for x in L] for y in [[dot(a,v) for a in M] for v in L]]
        assert Q==list(map(list,zip(*Q)))
        divisor=1
        while Q:
            pivot=Q[0][0]
            if pivot==0:
                assert not any(Q[0]),D
                Q=[r[1:] for r in Q[1:]]
                continue
            assert pivot>0,D
            Q=[[(a*pivot-r[0]*b) for a,b in zip(r[1:],Q[0][1:])] for r in Q[1:]]
            assert all(x%divisor==0 for r in Q for x in r)
            Q=[[x//divisor for x in r] for r in Q]
            divisor=pivot
        if D%10==0:print("PSD through",D,flush=True)
    print("53 four-body PSD tests, dimensions of coefficient spans",ranks)

def budget(rows,eps):
    eta=F(sum(l*l for _,l,_ in rows),P**2)
    assert eta==F(39048611444208798479924001,5*10**25)
    cap=max(F(a*a*fac(t)*fac(i),P*P*fac(p)*fac(t+i-p))*F(2)**(p-t)
            for t,l,lev in rows for i,L in enumerate(lev) for p,a in L.items())
    assert cap<49
    assert set(eps)<set(range(1,54)) and all(v>=0 for v in eps.values())
    step=F(0)
    cost=F(0)
    for D in range(53,0,-1):
        new=max(step,eps.get(D,0))
        cost+=(new-step)*((D+1)**2//4)
        step=new
    print("cumulative charge",cost,"eta",eta)
    # x >= 512, m <= 64. e > 2.718. R^2 = 127.
    e=F(2718,1000)
    h=F(1,10**18)
    assert 50*512**64/e**248/fac(64)<h
    pair=100*257/e**128
    assert pair<h
    disk=2*729*(1+h)**2*sum(F(127**j,fac(j)) for j in range(53))/e**127
    row=64*(18*19*7)**2*h*(1+h)
    assert row<F(1,10**8) and disk<F(1,10**9)
    def tailunit(m):
        return F(3*(3*m-1),2*2**m)
    tail=sum(tailunit(m)*F(3**m,max(comb(m,p)*2**(m-p) for p in range(m+1)))
             for m in range(37,65,2))*(1+h)
    tail+=2*tailunit(65)*66*60*68**2
    bound=1-eta-cost*(1+h)**2-h-row-disk-tail
    print("strict upper estimates in units 1e-12, ordered pair / rows / disk / tail")
    print([int(x*10**12)+1 for x in (pair,row,disk,tail)])
    print("lower bound rounded down to 10 decimals",int(bound*10**10),"/ 10^10")
    assert bound>F(219017,10**6)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions must be enabled")
    rows,eps=read()
    budget(rows,eps)
    triples(rows)
    certify(rows,eps)
    print("PASS finite data and error budget only. The transfer is analytic.")
