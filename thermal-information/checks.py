"""Reproduce finite identities and a two-copy critical-window test. Python 3."""
import platform
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.stats import binom
from scipy.signal import fftconvolve

print("Python",platform.python_version(),"NumPy",np.__version__,"SciPy",scipy.__version__)

def power(x,L):
    y=x
    for _ in range(L-1):
        y=np.multiply.outer(y,x)
    return y

def pooled(rows,L):
    d=rows.shape[1]
    return sum(row.sum()*power(row/row.sum(),L) for row in rows if row.sum()>0).reshape((d,)*L)

# Compare direct configuration enumeration against the discarded-endpoint
# likelihood, including boundary-count coincidences and zero posterior rows.
M,n=6,4
nu=1/3
alpha=list(product((0,1),repeat=2))
targets=list(product((0,1),repeat=n-1))
bath=list(product((0,1),repeat=M+2-n))
K=np.array([[sum(x!=y for x,y in zip(z,z[1:])) for v in targets
             for z in [w[:2]+v+w[2:]]] for w in bath])
canonical=2.**(M-K)
canonical/=canonical.sum()
shells=binom.pmf(np.arange(M+1),M,nu)
internal=binom.pmf(np.arange(n+1),n,nu)
external=binom.pmf(np.arange(M-n+1),M-n,nu)
h=np.array([sum(x!=y for x,y in zip(v,v[1:])) for v in targets])
deltas=[np.array([(v[0]!=a)+(v[-1]!=b) for v in targets]) for a,b in alpha]
j=[h+d for d in deltas]
def formula(mask,L):
    result=np.zeros((len(targets),)*L)
    weights=np.zeros_like(result)
    for i,(a,b) in enumerate(alpha):
        t=internal*((np.arange(n+1)%2)==(a!=b))
        P=t.sum()
        w=power(nu**deltas[i]*(1-nu)**(2-deltas[i]),L)*P**(1-L)
        weights+=w
        for e,f in enumerate(external):
            row=mask[e:e+n+1]
            D=t@row/P
            if D>0:
                result+=w*f*power(row[j[i]],L)/D**(L-1)
    return result*pooled(canonical,L)/(weights*(shells@mask))
masks=0
for k in range(1,2**(M+1)):
    mask=np.array([(k>>i)&1 for i in range(M+1)],float)
    prob=canonical*mask[K]
    prob/=prob.sum()
    for L in (1,2,3):
        err=np.abs(pooled(prob,L)-formula(mask,L)).sum()
        assert err<2e-13,(k,L,err)
    masks+=1
print("All",masks,"nonempty masks, 7 spins, L=1,2,3. Sum of absolute errors < 2e-13.")

def gap2(q,order):
    # 1/s = integral of exp(-ts), with t=u/(1-u)
    v,w=leggauss(order)
    u=(v+1)/2
    den=1+np.outer(u/(1-u),q)
    a=q/den
    W=w/2/(1-u)**2*np.exp(-np.log(den).sum(axis=1))
    return ((a.T*W)@a)*(1+np.eye(len(q)))

for q in [np.array([1.,0.,0.]),np.array([.2,.2,.6]),np.array([.05,.15,.8])]:
    T=gap2(q,160)
    assert np.abs(T-gap2(q,96)).sum()<1.e-11
    assert max(abs(T.sum(axis=1)-q))<1.e-11
for d in [2,8,32,128]:
    q=np.ones(d)/d
    T=gap2(q,220)
    assert abs(np.abs(T-np.outer(q,q)).sum()/2-(d-1)/(d*(d+1)))<1.e-10
print("Two-copy GAP normalization and Haar collision formula passed.")
# Verify the strict match-probability inequality for a two-charge toy partition.
q1=np.array([.01,.25,.74])
q2=np.array([.38,.62,0])
gap=.7*gap2(q1,160).trace()+.3*gap2(q2,160).trace()-gap2(.7*q1+.3*q2,160).trace()
assert gap>.1
print("Match-probability Jensen gap",round(gap,7))

# Independent Monte Carlo approximation of the expected overlap at a=.6, b=.7.
# Fair walls, so all 4 posterior weights are exactly 1/4.
rng=np.random.default_rng(721526)
print("PCG64 seed 721526")
a,b=.6,.7
L=2
N=2400

def labels():
    return rng.integers(0,2,size=(L,2))
def class_shifts(c):
    return [np.sum(c!=s,axis=1) for s in alpha]
def stats(V):
    V=np.array(V)
    return round(float(1.-V.mean()),4),round(float(V.std(ddof=1)/np.sqrt(len(V))),4)

def finite(p):
    n=round((4*a/p)**2)
    m=round((2*b/p**L)**2)
    sd=np.sqrt(m)/2
    lo=max(0,int(np.floor(m/2-8*sd)))
    hi=min(m,int(np.ceil(m/2+8*sd)))
    ext=binom.pmf(np.arange(lo,hi+1),m,.5)
    assert abs(ext.sum()-1)<1e-11
    t=binom.pmf(np.arange(n+1),n,.5)
    rows=[t*2*((np.arange(n+1)%2)==i) for i in (0,1)]
    vals=[]
    for _ in range(N):
        c=labels()
        h=rng.binomial(n-3,.5,size=L)
        h+=(c[:,0]+c[:,1]-h)%2
        I=(rng.random(len(ext)+n)<p).astype(float)
        D=[fftconvolve(I,r[::-1],mode="valid") for r in rows]
        V=0.
        for idx,delta in enumerate(class_shifts(c)):
            k,l=h+delta
            hit=np.flatnonzero(I[k:k+len(ext)]*I[l:l+len(ext)])
            if len(hit):
                den=D[sum(alpha[idx])%2][hit]
                # Extreme tails make negligible contributions on the sampled grid.
                assert den.min()>1e-10
                V+=np.sum(ext[hit]/(4*p*den))
        vals.append(min(V,1.))
    print("p",p,"n",n,"m",m,"one minus mean overlap and SE",stats(vals))
    return np.mean(vals)

def phi(x):return np.exp(-x*x/2)/np.sqrt(2*np.pi)
def points(rate):
    return rng.uniform(-8,8,size=rng.poisson(16*rate))
def poisson():
    vals=[]
    for _ in range(N):
        x=rng.normal(size=L)
        c=labels()
        seen={}
        for d in class_shifts(c):
            key=tuple(d-d[0])
            if key not in seen:
                seen[key]=sum(phi(y)*a/(b*(phi(x).sum()+phi(points(a)).sum())) for y in points(b))
        vals.append(min(1.,sum(seen[tuple(d-d[0])] for d in class_shifts(c))/4))
    print("Poisson, |coordinate|<=8, one minus mean overlap and SE",stats(vals))
    return np.mean(vals)

for p in (.12,.08,.05):finite(p)
poisson()
print("Simulation uses",N,"independent samples per row, p normalization, and eight-sigma truncation.")
print("This check does not prove the limiting formula.")
