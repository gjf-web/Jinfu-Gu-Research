"""Finite illustrations. Python 3.13, NumPy, SciPy and SymPy. No asymptotic test."""
import numpy as np
import sympy as sy
from scipy.special import eval_legendre, ndtr
from scipy.stats import binom
from scipy.integrate import quad

x = sy.Symbol("x")
for l in (4,6,8):
    p = sy.legendre(l,2*x-1)
    for r in range(l):
        assert sy.integrate(x**r*p,(x,0,1)) == 0
    residuals = []
    for a,b,u,m in ((.3,.5,2.,64),(.23,.015,1.9,50),(.25,1.4,2.3,4)):
        c = (a-b/m)*u
        # Last sign is a check of the algebra on a larger parameter set.
        def fn(x):
            return eval_legendre(l,2*x-1)*(a*u*x)**2/(b+c*x)
        def rhs(x):
            return (x*(1-x))**l*(a*u*b)**2*c**(l-2)/(b+c*x)**(l+1)
        v = quad(fn,0,1,epsabs=1.e-14)[0]
        w = quad(rhs,0,1,epsabs=1.e-14)[0]
        assert w>0 and abs(v-w)<2.e-14
        residuals.append(abs(v-w))
    print("Legendre",l,"exact moments",l,"max split residual %.2g" % max(residuals))

rng = np.random.default_rng(58015)
for m,r in ((36,6),(96,6),(256,6)):
    # Fixed-rank flat spectrum. For k=2, S is uniform on Sym^2.
    eye = np.eye(r)
    swap = np.eye(r*r).reshape(r,r,r,r).transpose(0,1,3,2).reshape(r*r,r*r)
    target = (np.eye(r*r)+swap)/(r*(r+1))
    def sample(G):
        g = G.conj()/np.sqrt(r)
        h = np.einsum("ni,nj->nij",g,g).reshape(m,-1)/np.linalg.norm(g,axis=1)[:,None]
        return h.T@h.conj()/m
    moments = []
    for rep in range(256):
        G = (rng.normal(size=(m,r))+1j*rng.normal(size=(m,r)))/np.sqrt(2)
        vals,V = np.linalg.eigh(G.conj().T@G/m)
        W = G@(V*vals**(-.5))@V.conj().T
        dx = np.square(abs(W-G)).sum()/(r*m)
        assert abs(dx-((np.sqrt(vals)-1)**2).mean()) < 5.e-14
        assert dx <= ((vals-1)**2).mean()+1.e-14
        X = sample(W)
        assert abs(X.trace()-1)<1.e-13
        moments.append([dx,((vals-1)**2).mean(),
                        abs(np.linalg.eigvalsh(X-target)).sum()/2,
                        abs(np.linalg.eigvalsh(X-sample(G))).sum()])
    data=np.array(moments)
    assert abs(data[:,1].mean()-r/m)<6*data[:,1].std(ddof=1)/np.sqrt(len(data))
    print("m",m,"polar mse, covariance, D(X,S), L1(X,Xprime)",data.mean(axis=0).round(6),
          "covariance expectation %.6f" % (r/m))

p=.3
H=-p*np.log(p)-(1-p)*np.log1p(-p)
scale=np.log((1-p)/p)
V=p*(1-p)*scale**2
for n in (24,128,1024,8192):
    tails=[]
    for z in (-1.,0.,1.):
        logm=2*n*H+z*np.sqrt(2*n*V)
        assert logm>=n*np.log(2)
        first=int(np.ceil((logm+2*n*np.log1p(-p))/scale))
        tails.append(binom.sf(first-1,2*n,p))
    print("tensor n",n,"P(Z<=1) in continuous log-m parametrization",np.round(tails,6))
print("normal targets",ndtr([1.,0.,-1.]).round(6))

# Theorem 3. Finite comparisons at m = dim Sym^2(C^d).
from itertools import combinations_with_replacement
def mat(U):
    return np.column_stack([U[:,i]*U[:,j]*(1 if i==j else np.sqrt(2.))
                            for i,j in combinations_with_replacement(range(U.shape[1]),2)])
def dist(C):
    p = C.shape[1]
    X = C.T@C.conj()/len(C)
    return np.maximum(np.linalg.eigvalsh(X)-1/p,0.).sum()
for d in (5,10,16):
    m=d*(d+1)//2
    data=[]
    for _ in range(48):
        A=(rng.normal(size=(m,d))+1j*rng.normal(size=(m,d)))/np.sqrt(2)
        U=np.linalg.qr(A,mode="reduced")[0]*np.sqrt(m/d)
        B=(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))/np.sqrt(2*m)
        data.append([dist(mat(U)/np.linalg.norm(U,axis=1)[:,None]),dist(B)])
    print("critical d",d,"Haar vs identity-normalized Wishart, averages",
          np.mean(data,axis=0).round(5),"standard errors",
          (np.std(data,axis=0,ddof=1)/np.sqrt(len(data))).round(5))
limit=quad(lambda x: (x-1)*np.sqrt((4-x)/x)/(2*np.pi),1,4)[0]
assert abs(limit-3*np.sqrt(3)/(4*np.pi))<1.e-12
print("critical h=1 limit",round(limit,9))
