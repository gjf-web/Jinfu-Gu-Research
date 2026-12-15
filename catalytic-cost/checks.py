"""Finite checks of Airy and oscillator scalings. All logs are natural."""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import ai_zeros
from scipy.optimize import brentq
from itertools import permutations
print("Python",sys.version.split()[0],"NumPy",np.__version__,"seed 4915")
rng=np.random.default_rng(4915)
p=.1;q=1-p;d=q-p;alpha=2*np.sqrt(p*q);b=np.log(q/p)
airy=-ai_zeros(1)[0][0];c=airy*(p*q/d)**(1/3)
def entropy(P):
    f=P[P>0]
    return -f@np.log(f)
def bits(n):
    return np.array([[(i>>k)&1 for k in range(n)] for i in range(2**n)])
def marginal(P,indices):
    n=P.ndim
    return P.sum(axis=tuple(i for i in range(n) if i not in indices))
res=[]
for n in range(2,7):
    X=bits(n)
    for _ in range(7):
        v=rng.uniform(size=2**n)
        v[rng.random(len(v))<.3]=0
        if not v.any(): v[0]=1
        v=v/np.linalg.norm(v)
        def score(u):
            a=u.ravel()
            return sum(a@a[np.arange(2**n)^(1<<i)] for i in range(n))
        a=score(v);s=np.count_nonzero(v)
        v=v.reshape((2,)*n)
        for i in range(n):v=np.flip(np.sort(v,axis=i),axis=i)
        assert score(v)+1e-11>=a and np.count_nonzero(v)==s
        P=v**2
        chain=0.
        for subset in range(2**n):
            ind=[i for i in range(n) if (subset>>i)&1]
            if len(ind)==n:continue
            # Average over the next bit in a random reveal ordering.
            from math import comb
            for i in range(n):
                if i in ind: continue
                chain+=(entropy(marginal(P,ind+[i]))-entropy(marginal(P,ind)))/comb(n,len(ind))/(n-len(ind))
        res.append(abs(chain-entropy(P)))
        M=P.ravel()@X.sum(axis=1)
        N=sum(np.linalg.norm(np.sqrt(p)*v.take(0,axis=i)-np.sqrt(q)*v.take(1,axis=i))**2 for i in range(n))
        res.append(abs(N-(d*(M-n*p)-np.sqrt(p*q)*(score(v)-n*alpha))))
print("Compression, entropy chain, number identity",len(res)//2,"samples, max residual %.4g"%max(res))
assert max(res)<1e-10
# Radial adjacency at the predicted location. Keep just a wide outer strip.
print("Airy coefficient in radius units %.10f"%c)
for n in [10**4,10**6,10**8,10**10]:
    m=n**(1/3)
    j0=round(n*p+c*m)
    j=np.arange(j0-int(20*m),j0+1,dtype=float)
    t=np.sqrt((j[:-1]+1)*(n-j[:-1]))
    ev,V=eigh_tridiagonal(np.zeros_like(j),t,select='i',select_range=(len(t),len(t)))
    # Remove first-order rounding shift by linear interpolation.
    fitted=(j0-n*p+(n*alpha-ev[0])*np.sqrt(p*q)/d)/m
    center=((j-n*p)@(V[:,0]**2))/m
    print("n %d corrected coefficient %.8f, relative mean shift %.8f, limit %.8f"%(n,fitted,center,c/3))
assert abs(fitted-c)<.002 and abs(center-c/3)<.002
def constrained(x,V,t):
    def solve(lam):
        w,y=eigh_tridiagonal(V+lam*x,-t,select='i',select_range=(0,0))
        return x@(y[:,0]**2),w[0]
    lam=brentq(lambda u:solve(u)[0],-20.,20.)
    return solve(lam)[1]
# Independent discretizations of the zero-mean Dirichlet oscillator at s=1.
for step in (.04,.02,.01):
    x=np.arange(-round(10/step)+1,round(1/step))*step
    e=constrained(x,2/step**2+x*x/4-.5,np.ones(len(x)-1)/step**2)
    print("continuum mesh",step,"zero-mean energy %.8f"%e)
for n in (10000,40000,160000,640000):
    h=1/np.sqrt(n*p*q)
    j=np.arange(int(n*p-10/h)+1,int(n*p+1/h),dtype=float)
    t=np.sqrt(p*q*(j[:-1]+1)*(n-j[:-1]))
    z=constrained((j-n*p)*h,n*p+d*j,t)
    print("radial n",n,"zero-mean energy %.8f"%z)
assert abs(e-z)<.01
