"""Finite local checks. No parameter grid certifies a uniform CP lower bound."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS',
             'OMP_NUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import platform
import numpy as np
import scipy
from scipy.linalg import expm, eigvalsh, norm
import mpmath as mp

seed=152812
rng=np.random.default_rng(seed)
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__,
      'mpmath',mp.__version__,'seed',seed,'single-thread environment')
def sup(V):
    return np.kron(V.conj(),V)
def choi(S):
    d=int(np.sqrt(S.shape[0]))
    J=S.reshape((d,d,d,d),order='F').transpose(0,2,1,3).reshape((d*d,d*d),order='F')
    return (J+J.conj().T)/2
def diss(V):
    d=len(V)
    B=V.conj().T@V
    return sup(V)-.5*(np.kron(B.T,np.eye(d))+np.kron(np.eye(d),B))
def vec(M):
    return M.flatten(order='F')
def apply(S,x):
    return (S@vec(x)).reshape(x.shape,order='F')
def collision(V,r,u):
    d=len(V)
    H=np.kron(V,[[0,0],[1,0]])
    H=H+H.conj().T
    U=expm(1j*u*H)
    g=np.diag([r,1])/(1+r)
    reduced=sum(g[a,a]*sup(U[b::2,a::2]) for a in range(2) for b in range(2))
    return reduced,U,g
def ent(x):
    p=np.maximum(eigvalsh(x),1e-300)
    return -np.dot(p,np.log(p))
def js(x,y):
    return ent((x+y)/2)-(ent(x)+ent(y))/2

# Qutrit ladder with independently varying damping edges, paired modular jumps.
d=3
sigma=np.diag([4.,2.,1.])/7
I=np.eye(d*d)
vecI=vec(np.eye(d))
perp=I-np.outer(vecI,vecI)/d
theta=.2
worst=[float('inf')]*3
ratios=[0.,0.,0.]
n=0
for eps in (0.,1e-6,.1,1.):
    vs=[]
    for i,w in enumerate([1.,eps]):
        v=np.zeros((d,d))
        v[i,i+1]=np.sqrt(w)
        vs.extend([(v,2.),(v.T/np.sqrt(2),.5)])
    L=sum(diss(v) for v,r in vs)
    assert norm(L@vec(sigma))<1e-13
    assert norm(L@np.kron(sigma,np.eye(d))-np.kron(sigma,np.eye(d))@L.T)<1e-13
    for v,r in vs:
        assert norm(choi(sup(v))-np.outer(vec(v),vec(v)))<1e-13
    comps=[collision(v,r,k*theta)[0] for v,r in vs for k in range(1,2*d+1)]
    phi=(I+sum(comps))/(1+len(comps))
    worst[0]=min(worst[0],eigvalsh(perp@choi(1000*(phi-I)-L)@perp)[0])
    for t in (1e-5,.01,.3,1.,30.):
        S=expm(t*L)
        assert norm(S@vec(sigma)-vec(sigma))<1e-12
        worst[1]=min(worst[1],eigvalsh(choi(S-.01*I))[0])
        tau=min(t,1.)
        if t<=1:
            for v,r in vs:
                psi=collision(v,r,theta*np.sqrt(t))[0]
                worst[2]=min(worst[2],eigvalsh(choi(S-.01*psi))[0])
        for rank in (1,2,3):
            z=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
            x=z@z.conj().T
            x=x/np.trace(x)
            F=0.
            for v,r in vs:
                _,U,g=collision(v,r,theta)
                assert norm(U@np.kron(sigma,g)-np.kron(sigma,g)@U)<1e-13
                y=np.kron(x,g)
                F+=js(y,U@y@U.conj().T)
            def D(y):
                return -ent(y)-np.dot(np.diag(y).real,np.log(np.diag(sigma)))
            st=apply(S,x)
            h=D(x)-D(st)
            assert h>0 and F>0
            ratios=np.maximum(ratios,[(D(x)-D(apply(phi,x)))/F,tau*F/h,js(x,st)/h])
            n+=1
print('GNS min Choi eigenvalues at b=1000 (compressed), c=.01 identity and collision:',worst)
print('GNS cases',n,'max ratios loss(Phi)/F, tau F/loss(T), J/loss(T):',ratios)
assert min(worst)>-1e-11

# Independent CP check from the full KMS generator, no use of its two-by-two
# Choi formula. At strictly positive times c_max=1/<vec(I),J^{-1}vec(I)>.
mp.mp.dps=85
for r in map(mp.mpf,('0.3','2','6')):
    L=mp.matrix([[-1,0,0,r],[0,-(1+r)/2,mp.sqrt(r),0],
                 [0,mp.sqrt(r),-(1+r)/2,0],[1,0,0,-r]])
    vals=[]
    for t in map(mp.mpf,('1','1e-3','1e-6','1e-9')):
        S=mp.expm(t*L)
        J=mp.matrix(4)
        for i in range(4):
            for j in range(4):
                J[i,j]=S[i%2+2*(j%2),i//2+2*(j//2)]
        z=mp.matrix([1,0,0,1])
        c=1/(z.T*mp.lu_solve(J,z))[0]
        a=(1+r)/2
        analytic=mp.exp(-a*t)*((r/a**2)*mp.sinh(a*t)**2-mp.sinh(mp.sqrt(r)*t)**2)
        analytic/=2*(mp.cosh(a*t)-mp.cosh(mp.sqrt(r)*t))
        assert abs(c/analytic-1)<mp.mpf('1e-42')
        vals.append(float(c/t**2))
    assert abs(vals[-1]-float(r)/3)<1e-7
    print('KMS r',r,'c_max/t^2 at t=1,1e-3,1e-6,1e-9:',vals,'limit',float(r)/3)
print('Finite local diagnostics passed. No all-size or global entropy claim tested.')
