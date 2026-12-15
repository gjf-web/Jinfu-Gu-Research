"""Independent finite checks. No asymptotic claim rests on these tests."""
import sys
import numpy as np
from numpy.linalg import det, norm, svd
from fractions import Fraction
from functools import reduce
import scipy
from scipy.special import xlogy, gammaln
from scipy.linalg import expm

seed=2026121519
rng=np.random.default_rng(seed)
print("Python NumPy SciPy",sys.version.split()[0],np.__version__,scipy.__version__,"seed",seed)
def h(x):
    x=np.clip(x,0,1)
    return -(xlogy(x,x)+xlogy(1-x,1-x))/np.log(2)
def f(x):
    return h((1-np.sqrt(np.maximum(0,1-np.asarray(x)**2)))/2)
def rate(t):
    k=(1-t*t+np.sqrt((1-t*t)**2+16*t*t))/4
    return k,t/k
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I=np.eye(2)
def tensor(p):
    return reduce(np.kron,p)
def single_trial(n):
    m=2*n
    g=[tensor([Z]*i+[x]+[I]*(m-1-i)) for i in range(m) for x in (X,Y)]
    Q=sum(1j*g[i]@g[m+i] for i in range(m))
    e=np.zeros(2**m,complex)
    e[rng.integers(len(e))]=1
    for j in range(8*m):
        i,k=rng.choice(2*m,2,replace=False)
        a=rng.uniform(-np.pi,np.pi)
        e=np.cos(a)*e+np.sin(a)*(g[i]@(g[k]@e))
    assert abs(norm(e)-1)<1e-12
    cols=np.stack([op@e for op in g],axis=1)
    G=-(cols.conj().T@cols).imag
    A,B,T=G[:m,:m],G[m:,m:],G[:m,m:]
    J=np.kron(np.array([[0,1],[-1,0]]),np.eye(m))
    v=norm(Q@e)**2-np.vdot(e,Q@e).real**2
    pred=m-np.trace(T@T)+np.trace(A@B)
    entropy=f(svd(T,compute_uv=False)).sum()/2
    p=svd(e.reshape(2**n,2**n),compute_uv=False)**2
    direct=-xlogy(p,p).sum()/np.log(2)
    errs=[]
    for z in (-.77,.3,.41j):
        moment=np.vdot(e,expm(z*Q)@e)
        rhs=det(np.cosh(z)*np.eye(2*m)-np.sinh(z)*J@G)
        errs.append(abs(moment**2-rhs)/max(1,abs(rhs)))
    return np.array([max(errs),abs(v-pred),abs(entropy-direct),abs(np.vdot(e,Q@e)-np.trace(T))])
for n in (1,2,3):
    err=np.max([single_trial(n) for _ in range(20)],axis=0)
    print("n, max errors across 20 branches: determinant variance entropy mean",n,*err)
    assert max(err)<1e-11

def guard(t):
    k,a=rate(t)
    y=np.sqrt(1-a*a)
    fp=a*np.arctanh(y)/y/np.log(2)
    kap=(a*fp-f(a))/(1+a*a)
    lam=fp-2*kap*a
    s=np.linspace(0,1,501)[:,None]
    r=np.linspace(-1,1,501)[None,:]
    slack=f(s)-lam*s*r+kap*(1-s*s)*r*r
    assert slack.min()>-1e-10
    z=-2*np.arctanh(t)
    gain=k*np.log(np.cosh(2*z)+a*np.sinh(2*z))
    assert gain>0
    print("t, f(t), approx, 1-pair, predicted forbidden log moment rate",t,f(t),k*f(a),(1+t*t)/2*f(2*t/(1+t*t)),gain)
for t in (.01,.25,.5,.75,.95,.99):
    guard(t)

z=Fraction(18,7)
r=((z*z+4)/5)**5*z**3/((z+3)/4)**20
assert r<1
print("exact rational ratio at secondary maximum",r)
print("exact-roof trial cost",.5*f(.6)+.2)

def binlog(n,p):
    j=np.arange(n+1)
    return gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)+j*np.log(p)+(n-j)*np.log1p(-p)
def tv(n):
    k,a=rate(.5)
    fitted=np.zeros(2*n+1)
    for parity in (0,1):
        m=2*round((k*n-(n-parity)%2)/2)+(n-parity)%2
        fitted[n-m:n+m+1:2]+=.5*(1+(-1)**parity*(.5**n))*np.exp(binlog(m,(1-a)/2))
    return np.abs(fitted-np.exp(binlog(2*n,.25))).sum()/2
for n in (100,1000,10000):
    print("approximate seed n, total variation",n,tv(n))

# Test an exactly repairable law, using reserve delta=0.1 and M=0.85.
# Log-space direct summation includes all rare tail events in the shifted support.
def tail(n):
    active=45*n//100
    inactive=27*n//100
    target=binlog(2*n,.25)
    base=binlog(active,.2)
    center=n//20
    width=int(.85*np.sqrt(n))
    weights=-np.arange(-width,width+1)**2/(2*.087*n)
    weights-=np.logaddexp.reduce(weights)
    mix=np.full_like(target,-np.inf)
    for shift,weight in zip(range(center-width,center+width+1),weights,strict=True):
        assert 0<=shift<=2*n//10
        sl=slice(inactive+shift,inactive+shift+2*active+1,2)
        mix[sl]=np.logaddexp(mix[sl],base+weight)
    lmax=np.max(mix-target)
    residual=-np.expm1(-lmax)
    assert residual>=-1.e-12 and abs(np.logaddexp.reduce(mix))<1.e-9
    return np.exp(lmax),residual
for n in (400,1600,6400):
    print("n, max ratio with fixed reserve and truncation, repair mass",n,*tail(n))
