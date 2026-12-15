"""Finite checks of the relaxation, applied decoder and Taylor coefficients of 61.md.
Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python checks.py
"""
import math, sys
import numpy as np
import scipy
from scipy.linalg import expm, eigh
from scipy.optimize import brentq

rng = np.random.default_rng(61461216)
print(sys.version.split()[0], np.__version__, scipy.__version__, "seed 61461216")
def norm2(x):
    return float(np.vdot(x,x).real)

class Test:
    def __init__(self, g, r, L):
        self.L, self.g, self.r = L, g, r
        self.p, self.n = 1/3, np.arange(L)
        self.e = np.eye(L, dtype=complex)
        eta, t, chi = 1-g, np.sqrt(1-g), -np.log1p(-g)
        self.eta,self.t,self.chi = eta,t,chi
        self.T = t**self.n
        self.d = -np.expm1(-chi*self.n)/g
        def k(j):
            z = chi+1j*j*r
            return -chi*np.expm1(-z)/(g*z)
        self.k = k(self.n)
        self.K = k(self.n[:,None]-self.n)
        self.hcoef = np.sqrt(self.n[1:])*self.T[:-1]*self.k[:-1]
        self.M = abs(self.hcoef[2])
        self.amp = [(ell,np.sqrt([math.comb(n,ell)*g**(ell-1)*eta**(n-ell)
                                 for n in range(ell,L)])) for ell in range(1,L)]
    def center(self):
        p,t,g,M = self.p,self.t,self.g,self.M
        def residual(lam):
            a = np.sqrt(1-p*lam**2)
            d = np.sqrt(1-p)*lam-t**3*a
            z = np.sqrt(1-p*(1-t**6+d*d))
            return (g-p*g**3)*lam+g*M-d*(np.sqrt(1-p)+t**3*p*lam/a)*(1+t/z)
        lam = brentq(residual,.80,1.1,xtol=1.e-15)
        xi = (np.sqrt(1-p)*lam-t**3*np.sqrt(1-p*lam**2))/np.sqrt(g)
        return lam,xi
    def direction(self, sym):
        def rnd(mask):
            z = mask*(rng.normal(size=self.L)+1j*rng.normal(size=self.L))
            return z/np.linalg.norm(z)
        n=self.n
        X=rnd((n>=2)&(n!=3)&((n%3==0)| (not sym)))
        X /= np.sqrt(abs(X[2])**2+np.dot(self.d[4:]-self.d[3],abs(X[4:])**2))
        V=rnd((n!=0)&(n!=3)&((n%3==0)| (not sym)))
        U=rnd((n!=1)&((n%3==1)| (not sym)))
        return X,V,U,np.exp(2j*np.pi*rng.uniform())
    def evaluate(self,direction,eps,exact=False):
        X,V,U,l = [eps*z for z in direction]
        p,g,t,e=self.p,self.g,self.t,self.e
        xi=self.center()[1]+l
        s=np.sqrt(1-norm2(X))
        u=s*e[3]+X
        x=np.sqrt(1-p)*e[0]+np.sqrt(p)*u
        a=np.sqrt(1-p*g*norm2(U))
        w=a*e[1]+np.sqrt(p*g)*U
        def v3(lam):
            return np.conj((np.sqrt(g)*xi-lam*np.sqrt(1-p)-np.vdot(V,self.T*X))/(s*t**3))
        lam=brentq(lambda x:p*x*x+abs(v3(x))**2+norm2(V)-1,.70,1.15,xtol=1.e-15)
        v=np.sqrt(p)*lam*e[0]+v3(lam)*e[3]+V
        h=np.r_[self.hcoef*u[1:],0]
        D=np.dot(self.d,abs(u)**2)
        Y=D+abs(xi)**2
        H=(lam**2+2*lam*np.sqrt(norm2(h)-abs(np.vdot(w,h))**2)
           -t*t*norm2(U)-abs(xi)**2
           -2*t*(norm2(U)+Y-p*g*norm2(U)*Y)/(1+a*np.sqrt(1-p*g*Y)))
        for ell,amp in self.amp:
            flag = w if ell%3 else v
            vals=amp*u[ell:]*flag[:-ell].conj()
            H-=np.vdot(vals,self.K[:-ell,:-ell].T**ell@vals).real
        if not exact:
            return H
        # Orthogonal projections make C=I-Q. Pick flags in this range
        # so W0=C itself is a realizing decoder component.
        C=np.eye(self.L)-np.outer(v,v.conj())-np.outer(w,w.conj())
        def unit(y):
            return y/np.linalg.norm(y)
        W0=C
        W1=np.outer(unit(C@h),v.conj())+np.outer(unit(C@(self.T*x)),w.conj())
        assert np.linalg.norm(W0.conj().T@W0+W1.conj().T@W1-np.eye(self.L))<1.e-12
        # Exponentiate the master equation, independent of the branch sum.
        b=np.diag(np.sqrt(self.n[1:]),1)
        N=np.diag(self.n)
        I=np.eye(self.L)
        E=self.r*self.n*(self.n-1)/2
        L=(-1j*(np.kron(np.diag(E),I)-np.kron(I,np.diag(E)))
            +self.chi*(np.kron(b,b)-.5*(np.kron(N,I)+np.kron(I,N))))
        G=expm(L)
        R=np.diag(np.exp(1j*E))
        J=0.
        for y,A in ((x,W0),(e[1],W1)):
            for z,B in ((x,W0),(e[1],W1)):
                out=(G@np.kron(y,z.conj())).reshape(self.L,self.L)
                J+=np.trace(A@R@out@R.conj().T@B.conj().T)
        return abs(J-((1+t)**2+p*g*H))
    def taylor(self,direction):
        X,V,U,l=direction
        p,g,t,M=self.p,self.g,self.t,self.M
        lam,_=self.center()
        lin=(2*g*g*np.sqrt(20*p)*t**3*lam*np.sqrt(1-p*lam**2)*(self.k[3]**3*X[6]).real)
        coeff=self.d[4:]-self.d[3]-(abs(self.hcoef[3:])**2-M*M)/M
        quad=(-(1+M)*(norm2(V+np.sqrt(1-p)*X)+abs(X[2])**2)
              -np.dot(coeff,abs(X[4:])**2)-2*norm2(U)-2*abs(l)**2)
        return lin,quad

errors=[]
for g in (.1,.01,.001):
    for r in (0.,.7,1.7):
        T=Test(g,r,10)
        for _ in range(4):
            direction=T.direction(True)
            errors.append(T.evaluate(direction,.07,True))
print("36 direct generator vs attained J, max abs diff %.3e"%max(errors))
assert max(errors)<3e-12
for g in (.05,.01,.002,.0004):
    errs=[]; quads=[]
    for r in (0.,.7,1.7):
        T=Test(g,r,16)
        for _ in range(12):
            direction=T.direction(False)
            lin,quad=T.taylor(direction)
            h=2.e-4
            f=lambda m:T.evaluate(direction,m*h)
            a,b,c,d,e=map(f,(-2,-1,0,1,2))
            dl=(a-8*b+8*d-e)/(12*h)
            dq=(-a+16*b-30*c+16*d-e)/(24*h*h)
            errs.append((abs(dl-lin),abs(dq-quad)))
            quads.append(dq)
    print("g %.4g, 36 directions: max err lin %.3e, asymptotic quad %.3e, max computed quad %.6f"%
          (g,*np.max(errs,axis=0),max(quads)))
    assert np.max(errs,axis=0)[0]<2e-9 and max(quads)<0.
