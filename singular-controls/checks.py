"""Pure-state three-level diagnostic. Parameters are (m, h_linear, h_quadratic), T=1."""
import os
for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[var]="1"
import platform
import numpy as np
import scipy
from scipy.integrate import solve_ivp, quad
from scipy.linalg import expm
from math import sqrt,pi

print("Python",platform.python_version(),"NumPy",np.__version__,"SciPy",scipy.__version__,"BLAS threads 1; deterministic")
psi=np.ones(3)/sqrt(3)
phi=np.array([1-1j,1+2j,1-1j])/3
def coefficients(v,x):
    d=np.zeros(3); A=np.zeros((3,3),complex)
    for j in range(3):
        for k in range(3):
            if k!=j:
                d[j]+=abs(x[j,k])**2/(v[j]-v[k])
                A[j,k]=x[j,k]/(v[k]-v[j])
    return A,d

def evaluate(z,v,x):
    A,d=coefficients(v,x)
    e=np.exp(-1j*z)
    l=phi.conj()*e*psi
    bT=phi.conj()@(A@(e*psi))
    b0=-phi.conj()@(e*(A@psi))
    gradient=54*(l.sum().conjugate()*l).imag
    return np.array([27*abs(l.sum())**2,v@gradient,54*(l.sum().conjugate()*bT).real,54*(l.sum().conjugate()*b0).real,d@gradient])
v0=np.array([-1.,0.,1.])
x0=np.zeros((3,3),complex)
x0[0,1]=x0[1,0]=1
e0=evaluate(np.zeros(3),v0,x0)
ep=evaluate(pi*v0,v0,x0)
print("reference G,Gv,BT,B0,C",e0,"G(pi*v)",ep[0])
assert np.allclose(e0,[9,0,0,0,-18],rtol=0,atol=3e-13) and abs(ep[0]-17)<3e-13
for tau in (1e-5,1e-4,.05):
    y=np.array([0.,tau,0.])
    x1=x0.copy()
    x1[0,1]=np.exp(-.5j*tau); x1[1,0]=x1[0,1].conjugate()
    g,gv,bt,b0,c=evaluate(y,v0,x1)
    epp=evaluate(y+pi*v0,v0,x1)[0]
    print("reference tau",tau,"G,Gv,BT/tau,B0/tau,C,Gpi",g,gv,bt/tau,b0/tau,c,epp)
    assert g<10 and abs(gv)<1e-12 and bt<0 and b0<0 and c<0 and epp>16
    assert max(abs(bt/tau+3),abs(b0/tau+3))<10*tau
v=np.array([0,1,2+sqrt(2)/1000000])
v-=v.mean()
x=x1+np.diag(y-y.mean())
x[0,2]=.003j; x[1,2]=.002-.001j
x[2,:2]=x[:2,2].conjugate()
print("v",v,"X",x.tolist())
def jet(F,p,tol):
    """State and all first and second parameter derivatives by exact variational equations."""
    def rhs(t,y):
        w=np.array([1.,F*sqrt(3)*(2*t-1),F*sqrt(5)*(6*t*t-6*t+1)])
        y=y.reshape(13,3)
        vy=y*v
        out=y@x.T+(F+w@p)*vy
        out[1:4]+=w[:,None]*vy[0]
        a=w[:,None,None]*vy[1:4][None,:,:]
        out[4:]+=(a+a.transpose(1,0,2)).reshape(9,3)
        return -1j*out.ravel()
    y=np.zeros((13,3),complex); y[0]=psi
    sol=solve_ivp(rhs,(0.,1.),y.ravel(),rtol=tol,atol=tol/100,method="DOP853")
    assert sol.success
    b=sol.y[:,-1].reshape(13,3)@phi.conj()
    val=27*abs(b[0])**2
    gr=54*(b[0].conjugate()*b[1:4]).real
    H=54*(b[0].conjugate()*b[4:].reshape(3,3)+np.outer(b[1:4],b[1:4].conj())).real
    return val,gr,H

def exact(F):
    return 27*abs(phi.conj()@expm(-1j*(x+np.diag(v*F)))@psi)**2

def asymptotic(F,p):
    m,a,b=p
    g,_,bt,b0,C=evaluate((F+m)*v+np.diag(x).real,v,x)
    def inv(t):
        return 1/(1+sqrt(3)*a*(2*t-1)+sqrt(5)*b*(6*t*t-6*t+1))
    return g+(C*quad(inv,0,1,epsabs=1e-13)[0]+bt*inv(1)+b0*inv(0))/F

for n in [4,8,16,32]:
    F=2*pi*n
    p=np.array([.1,.07,-.02])
    y=jet(F,p,3e-12)
    q=jet(F,p,3e-10)
    err=max(np.max(np.abs(u-r)) for u,r in zip(y,q))
    resid=F**2*(y[0]-asymptotic(F,p))
    assert err<1e-6 and abs(resid)<200
    print("n",n,"nonconstant F^2 residual",resid,"max value/gradient/Hessian change",err)
F=2*pi*16; p=np.zeros(3)
for k in range(6):
    val,g,H=jet(F,p,3e-12)
    if k==0: assert abs(val-exact(F))<1e-8
    if np.linalg.norm(g)<1e-8: break
    p-=np.linalg.solve(H,g)
print("Newton updates",k,"point",p,"scaled fidelity",val,"norm gradient",np.linalg.norm(g),"Hessian spectrum",np.linalg.eigvalsh(H),"competitor",exact(F+pi))
assert val<11 and exact(F+pi)>15 and np.linalg.norm(g)<1e-8 and np.linalg.eigvalsh(H)[-1]<-.01
v2,g2,H2=jet(F,p,3e-13)
print("tighter tolerance value change",abs(val-v2),"gradient change",np.linalg.norm(g-g2),"Hessian change",np.linalg.norm(H-H2))
assert np.linalg.norm(H-H2)<1e-7 and np.linalg.norm(g-g2)<1e-8

# Three independent slices. No ODE discretization. Differentiate each factor by its Frechet derivative.
from scipy.linalg import expm_frechet
from scipy.optimize import root
durations=np.array([.4,.7,1.1])
areas=np.array([2*pi*8-pi/2,2*pi*24,2*pi*60+pi/2])
def slices(m):
    diff=np.diff(np.r_[0.,m])
    factors=[expm_frechet(-1j*(t*x+(a+d)*np.diag(v)),-1j*np.diag(v))
             for t,a,d in zip(durations,areas,diff)]
    def overlap(j):
        u=psi.copy()
        for k,(U,dU) in enumerate(factors):
            u=(dU if j==k else U)@u
        return phi.conj()@u
    amp=overlap(-1)
    local=54*np.real(np.conjugate(amp)*np.array([overlap(j) for j in range(3)]))
    return 27*abs(amp)**2, local-np.r_[local[1:],0.]
def hessian(m,step):
    H=np.stack([(slices(m+z)[1]-slices(m-z)[1])/(2*step) for z in step*np.eye(3)])
    return (H+H.T)/2
sol=root(lambda z:slices(z)[1],np.zeros(3),jac=lambda z:hessian(z,1e-4),tol=1e-9)
m=sol.x
S,G=slices(m)
HS=hessian(m,1e-4); HS2=hessian(m,3e-5)
better=slices(np.array([0.,0.,pi]))[0]
print("durations",durations,"baseline amplitudes",areas/durations,"cumulative adjustment",m)
print("scaled fidelity",S,"competitor",better,"gradient norm",np.linalg.norm(G),"Hessian spectrum",np.linalg.eigvalsh(HS),"Hessian change",np.linalg.norm(HS-HS2))
assert max(abs(m))<1 and S<11 and better>15 and np.linalg.norm(G)<1e-7
assert np.linalg.eigvalsh(HS)[-1]<-.001 and np.linalg.norm(HS-HS2)<1e-5
