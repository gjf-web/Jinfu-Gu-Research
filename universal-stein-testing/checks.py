"""Finite consistency checks for the qubit Stein calculation. Python, NumPy, SciPy."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
from scipy.linalg import expm
np.set_printoptions(precision=9)
def g(z):
    return 1/(z*np.arctanh(1/z))
def run(c,a0,a1):
    a=np.sqrt(1-c*c)
    p,q=[(1+np.array([1.,-1.])*u/a)/2 for u in (a0,a1)]
    r=p/q
    D=r[0]-r[1]
    L=np.log(r[0]/r[1])
    kappa=np.array([r[0]*L-D,D-r[1]*L])/(2*a*a)
    h=-2*a*c*kappa[::-1]/D
    k=2*kappa/r
    lam=2*h*h/k
    assert 0<min(lam)<=max(lam)<1
    u=np.array([[c,0,a],[c,0,-a]])
    x=np.array([[a,0,-c],[-a,0,-c]])
    alpha=(kappa*np.array([1,-1]))@u/D
    b=r[0]*alpha-kappa[0]*u[0]
    assert np.max(abs(x@alpha-h))<1e-13
    assert abs(r[0]*h[0]-r[1]*h[1]-2*a*b[0])<1e-13
    def opt(l):
        f=lambda z:z*np.sqrt(1-l*g(z))
        res=minimize_scalar(f,bounds=(1+1e-13,1/np.sqrt(1-l)),method='bounded',options={'xatol':1e-13})
        assert res.fun<1
        return res.x
    z=np.array(list(map(opt,lam)))
    v=z/np.sqrt(1-lam*g(z))
    w=z*z/v
    m=(v+w-2)/4
    d=h*v*g(z)
    C=h*d/2-k*m
    assert min(C)>0
    t=np.linalg.solve(np.stack([p,q])*x[:,0],[p@(2*m*c-d*x[:,0]),q@(2*m*c)])
    for weights,s in [(p,t+d),(q,t)]:
        rest=weights@(x*s[:,None]-2*u*m[:,None])
        corr=-rest[2]/(2*a)
        assert max(abs(rest+corr*(u[0]-u[1])))<1e-13
    dim=40
    op=np.diag(np.sqrt(np.arange(1,dim)),1)
    for j in range(2):
        ratio=(z[j]-1)/(z[j]+1)
        eig=(1-ratio)*ratio**np.arange(dim)
        X=(op+op.T)*np.sqrt(v[j]/z[j])
        # Numerically integrate the logarithmic mean on a truncated thermal mode.
        def integrand(s):
            return np.sum((eig[:,None]**s)*(eig[None,:]**(1-s))*X**2)
        km=quad(integrand,0,1,epsabs=1e-12)[0]
        assert abs(km-v[j]*g(z[j]))<1e-11
        eps=1e-3
        center=np.diag(np.log(eig))
        curv=2*np.trace(expm(center+eps*X)-np.diag(eig))/eps**2
        assert abs(curv-km)<1e-6
    xv=np.sqrt(p)*d/np.sqrt(v)
    bv=np.sqrt(p*v)*np.array([1,-1])/q
    derivative=-quad(lambda s:s*s*(np.sum(xv*bv/(z*z-s*s)))**2,0,1,epsabs=1e-12)[0]/2
    # Evaluate both terms of (9). The initial momentum after canonical scaling has covariance diag(z^2).
    def cross(eta):
        yy,O=np.linalg.eigh(np.diag(z*z)+eta*np.outer(bv,bv))
        zz=np.sqrt(yy)
        zz0=np.diag(O.T@np.diag(z*z)@O)
        occ=(zz+zz0/zz-2)/4
        return np.sum(np.log((zz+1)/2)+occ*2*np.arctanh(1/zz)+.5*(O.T@xv)**2/g(zz))
    def update(s,i,j):
        y=bv/(z*z-s*s)
        return s*s*y[i]*y[j]/np.dot(y,bv)
    F=np.diag(1/g(z))
    delta=np.array([[quad(update,0,1,args=(i,j),epsabs=1e-12)[0] for i in range(2)] for j in range(2)])
    assert np.linalg.eigvalsh(F-delta)[0]>1-1e-12
    ortho=np.array([bv[1],-bv[0]])/np.linalg.norm(bv)
    closed=np.eye(2)-(1-g(np.linalg.norm(ortho*z)))*np.outer(ortho,ortho)
    assert np.linalg.norm(closed-np.linalg.inv(F-delta))<1e-11
    xh=h*np.sqrt(v*p)
    lower=xh@(np.linalg.inv(F-delta)-np.linalg.inv(F))@xh/2
    assert lower>=xv@delta@xv/2>0
    print('optimized bound %.9g, unoptimized %.9g'%(lower,xv@delta@xv/2))
    step=1e-7
    fd=(cross(step)-cross(-step))/(2*step)
    assert abs(fd-derivative)<2e-7 and derivative<0
    eta=1e-4
    gain=cross(0)-cross(eta)
    assert gain>0
    print('pair',c,a0,a1,'z',z,'n deficit %.9g'%(p@C))
    print('slope %.9g, finite difference %.9g, gain at 0.0001 %.9g'%(derivative,fd,gain))
for example in [(0.72,0.3,-0.2),(0.8,0.35,-0.35),(0.65,0.45,0.1)]:
    run(*example)
