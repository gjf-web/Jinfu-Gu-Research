"""Finite checks of the packet and the affine profile. No random sampling."""
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
import sys
print("python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__)
def chi(t):return 0 if t<=0 else 1 if t>=1 else t**3*(10+t*(-15+6*t))
def wave(W,L,s):
    b=1/W
    z=chi(2*s-1)
    M=b**3*L+2*b*np.tanh(b*L)
    def inv(x):return b**3*x+b*(np.tanh(b*x)+np.tanh(b*L)-np.tanh(b*(L-x)))-z*M
    x=0 if z==0 else L if z==1 else brentq(inv,0,L)
    y=b*(np.arange(L+1)-x)
    f=1/np.cosh(y)
    K=(np.r_[f[1:],0]+np.r_[0,f[:-1]])/f
    k=1/np.cosh(y)**2; c=np.cosh(b); t=np.sinh(b)
    check=2*c/(1+t*t*k)
    check[0]=1/(c+t*np.tanh(y[0]))
    check[-1]=1/(c-t*np.tanh(y[-1]))
    assert np.max(abs(K-check))<2e-12
    ell=b*(1-chi(4*s-1))
    pin=np.r_[0,np.ones(L)]
    diag=s*(K-8)+ell*pin
    lam=eigh_tridiagonal(diag,-s*np.ones(L),eigvals_only=True,select="i",select_range=(0,1))
    gap=min(lam[1],b/2)-lam[0]
    assert gap>=b*b/128-1e-12
    assert lam[1]+8*s>=ell+s*b*b/32-1e-11
    assert lam[0]<=1e-11
    if s>=.5:assert abs(lam[0]+8*s)<1e-11
    return diag-b*pin,gap
for W in [2,3,5,8,12]:
    for L in [W**2,W**3]:
        sweep=[wave(W,L,s) for s in np.linspace(0,1,129)]
        ratio=min(r[1] for r in sweep)*W**2
        curv=[]
        for mesh in [128,64]:
            A=np.array([r[0] for r in sweep[::128//mesh]])
            curv.append(np.max(abs(np.diff(A,n=2,axis=0)))*mesh**2*W**4/L**2)
        print("W",W,"L",L,"min gap * W^2 %.6f"%ratio,"sampled curvature in scaled units",*(round(x,5) for x in curv))
for u in [.5,.7,.9,.95]:
    L=round(12/(1-u))
    d=np.r_[0,np.ones(L)]; a=-u*np.ones(L)
    eig,vec=eigh_tridiagonal(d,a,select="i",select_range=(0,1))
    w=u**np.arange(L+1); w/=np.linalg.norm(w)
    err=np.linalg.norm(abs(vec[:,0])-w)
    assert eig[1]+u*u>=(1-u)**2-1e-12
    assert err<=np.sqrt(2)*u**(L+1)/(1-u)+1e-11
    print("affine u",u,"layers",L+1,"distance to geometric %.7g"%err)
