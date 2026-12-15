"""Local diagnostics only. No simulation of the multiscale algorithm."""
import os
for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[var]="1"
import platform
from fractions import Fraction as F
from math import exp,sqrt
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq

seed=641215
rng=np.random.default_rng(seed)
print("Python",platform.python_version(),"NumPy",np.__version__,"SciPy",scipy.__version__,"seed",seed,"BLAS threads 1")
# X standard exponential; deterministic paths Y_u=ku, not Brownian samples
def var(u,k,tol):
    x0=max(0,k-1/u)
    def moment(j):
        def density(x): return (x-x0)**j*exp((k*u-1)*(x-x0)-u*(x*x-x0*x0)/2)
        return quad(density,0,x0,epsabs=tol,epsrel=tol)[0]+quad(density,x0,np.inf,epsabs=tol,epsrel=tol)[0]
    mass=moment(0)
    return moment(2)/mass-(moment(1)/mass)**2
for k in [-1,0,1,2]:
    roots=[]
    for j in range(1,5):
        vals=[brentq(lambda u:var(u,k,tol)-4**(-j),1e-4,400) for tol in (1e-8,1e-12)]
        assert abs(vals[1]-vals[0])<1e-7 and abs(var(vals[1],k,1e-12)-4**(-j))<1e-10
        roots.append(vals[1])
    assert np.all(np.diff(roots)>0)
    print("exponential posterior k",k,"variance targets 4^-1 ... 4^-4, roots",np.round(roots,7))
# Z=X-1. Tail raw moments of order 0,1,2 exactly integrate to e^(-1-L)*(1,L,L^2+1).
for L in [8,16,32,64]:
    a=exp(-L/8)
    m=np.array([1,0,1.])
    tail=exp(-L-1)*np.array([1,L,L**2+1])
    p,b1,b2=a*m+(1-a)*tail
    center=b1/p
    width=sqrt(3*(b2/p-center**2))
    assert abs(center)+width<2*L
    recovered=(1-a)*(m-tail)+p*np.array([1,center,center**2+width**2/3])
    err=np.max(abs(m-recovered))
    print("flagged replacement L",L,"center, halfwidth",center,width,"moment error",err)
    assert err<1e-14
# Concentration powers in units of epsilon, before logarithms.
z=F(1,10**6)
for label,d,v,j,b in [
    ("matrix",F(".42"),F(".5")-2*z,F(".25")-z,F(".125")),
    ("lag",F(".5")-3*z,1-2*z,F(".5")-z,F(".44")),
    ("row",F(".005"),F(".005")-2*z,F(".0025")-z,F(".0005"))]:
    margins=(d-b,v-2*b,j-b)
    assert min(margins)>=F(".002")-z
    print(label,"drift, variance, jump margin / epsilon",*(float(x) for x in margins))
for r in [1e-5,.001,.25]:
    theta=np.array([r, .25, .5, .625])
    assert max(theta**.99)<.7 and min(theta**.00005-theta)>0
    print("reserve",r,"minimum sampled contraction slack",min(theta**.00005-theta))
# Tests of the projected resolvent and spectral cutoff only.
err=0; cutoff=0; norm_ratios=[]
for _ in range(120):
    n=17
    s=np.sort(rng.choice(n,11,replace=False))
    h=rng.normal(size=(n,n)); h=(h+h.T)/sqrt(2*n)
    h+=np.diag(rng.exponential(size=n)-1)
    eta,a=.16,.85
    u,q=np.linalg.eigh(h)
    keep=np.abs(u)>a*eta
    cutoff+=sum(~keep)
    p=q[s]
    t=(p/u)@p.T
    tc=(p*(keep/u))@p.T
    I=np.eye(len(s))
    A=np.linalg.solve(I-1j*eta*t,t)
    Ac=np.linalg.solve(I-1j*eta*tc,tc)
    D=np.diag(.25*rng.normal(size=len(s))+1j*(1+rng.random(len(s))))
    B=np.linalg.inv(np.linalg.inv(t)-eta*D)
    err=max(err,np.linalg.norm(B-(I+eta*B@(D-1j*I))@A))
    assert eta**2*np.linalg.norm(A-Ac)**2<4*sum(~keep)+1e-9
    y=(p*p)@(eta/(u*u+eta**2))
    norm_ratios.extend(eta*np.sum(abs(Ac)**2,axis=0)/((1+a**-2)*y))
print("120 random matrices; removed eigenvalues",cutoff,"largest Schur identity residual",err,"largest cutoff ratio",max(norm_ratios))
assert err<1e-8 and cutoff>0 and max(norm_ratios)<=1+1e-10
