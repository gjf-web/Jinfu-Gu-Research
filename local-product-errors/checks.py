"""Finite independent tests of helix coefficients, walk and MPS projections.
Python 3.13.7 with NumPy 2.4.6 and SciPy 1.18.1. Enable assertions."""
import math
import numpy as np
from scipy.special import jv,jvp
from scipy.integrate import quad
from scipy.sparse import csr_matrix
from math import factorial
if not __debug__:
    raise RuntimeError('enable assertions')
def near(a,b,tol=2e-11):
    assert np.max(np.abs(np.array(a)-np.array(b)))<tol,(a,b)
def chain(n,q,p):
    # Original lab frame with exchange and Ising interaction.
    c=np.cos(q);s=np.sin(q)
    d=2**n;z=np.arange(d);h=np.zeros(d);u=[];v=[]
    for i in range(n-1):
        x=(((z>>i)^(z>>(i+1)))&1).astype(bool)
        h+=c*(1-2*x.astype(int))/4
        u.extend(z[x]);v.extend(z[x]^(3<<i))
    H=csr_matrix((h,(z,z)),shape=(d,d))+csr_matrix((np.full(len(u),.5),(u,v)),shape=(d,d))
    phase=np.arange(1,n+1)*q
    init=np.exp(1j*(((z[:,None]>>np.arange(n))&1)@phase))/np.sqrt(d)
    psi=[init]
    r=[np.array([np.cos(phase),np.sin(phase),np.zeros(n)]).T]
    for k in range(1,p+1):
        psi.append(-1j*H@psi[-1]/k)
        B=np.zeros((n,3))
        for a,b in zip(r,r[::-1]):
            y=np.zeros_like(a)
            y[1:]+=a[:-1];y[:-1]+=a[1:]
            y[:,2]*=c
            B+=np.cross(y,b)/2
        r.append(B/k)
    for i in range(n):
        x=z[(z>>i)&1==0]
        a=[u[x] for u in psi];b=[u[x+(1<<i)] for u in psi]
        P=[];E=[]
        for k in range(p+1):
            p0=sum(np.vdot(a[l],a[k-l]) for l in range(k+1))
            p1=sum(np.vdot(b[l],b[k-l]) for l in range(k+1))
            w=sum(np.vdot(a[l],b[k-l]) for l in range(k+1))
            B=np.array([2*w.real,2*w.imag,(p0-p1).real])
            P.append(B)
            E.append(B-r[k][i])
        ent=np.array([.5*((k==0)-sum(P[l]@P[k-l] for l in range(k+1))) for k in range(p+1)])
        j=min(i+1,n-i)
        m=2 if 2*j==n+1 else 1
        if j==1:
            order=3;dist=abs(s)**3/96;mark=4;loss=s**4/128
        else:
            mark=2*j
            loss=2*m*s*s*(1-c**(2*j-2))/4**(j+1)/factorial(j)**2
            if m==2:order=mark;dist=loss/2
            elif abs(c)<1e-12 and j>=3:
                order=2*j-1;dist=1/4**j/factorial(j-1)**2/(2*j-1)
            else:
                order=j+1;dist=(j-1)*abs(s)**3*abs(c/2)**(j-2)/16/factorial(j+1)
        near(E[:order],0)
        near(ent[:mark],0)
        near(np.linalg.norm(E[order])/2,dist,max(3e-14,1e-9*dist))
        near(ent[mark],loss,max(3e-14,1e-9*loss))
for n in [5,6,7,8,9,10]:
    for q in [0.,.8,-.95,np.pi/2,-np.pi/2]:
        chain(n,q,10)
print('225 site tests of entropy and trace-distance Taylor coefficients through order ten')
for j in [1,2,3,8,15,30]:
    for t in [.25,1.,5.,15.,40.]:
        y=jv(j,t);p=jvp(j,t)
        exact=2/(1-1/(4*j*j))*(t*(p*p+(1-j*j/t**2)*y*y)+y*p+y*y/(2*t))
        val,err=quad(lambda u:(jv(j-1,u)+jv(j+1,u))**2,0,t,epsabs=1e-12,epsrel=1e-12,limit=300)
        near(val,exact,1e-10)
print('30 half-line identities against independent quadrature')
# Three delay intervals, exact polynomial enclosure and finite diagnostic.
from fractions import Fraction as Q
tau=Q(3,2)
u=[Q(355,113)-tau,-1,0,Q(1,12)]
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
power=[Q(1)]
upper=Q(0)
for coeff in [Q(1,4),Q(-1,48),Q(1,1440)]:
    power=mul(mul(power,u),u)
    upper+=coeff*sum(v*tau**(j+1)/(j+1) for j,v in enumerate(power))
assert Q(3475,10000)<upper<Q(3476,10000)
sin7=sum((-1)**j*tau**(2*j+1)/factorial(2*j+1) for j in range(4))
sin9=sin7+tau**9/factorial(9)
lo=Q(314159,100000)-3*tau/2-sin9/2
hi=Q(355,113)-3*tau/2-sin7/2
assert Q(392,1000)<lo<hi<Q(394,1000)
b=Q(41,1000)
assert lo>b+upper and hi**2<4*b and 2*(lo-b)>hi*tau
tau=float(tau);b=float(b)
a=math.pi-1.5*tau-math.sin(tau)/2
def g(u):return (1-math.cos(min(math.pi,u)))/2
def integral(x):return quad(lambda y:g(math.pi-tau-y/2-math.sin(y)/2),0,x,epsabs=1e-13)[0]
tilt=(a-b-integral(tau))/tau
def f(z):
    if z>=-tau:return math.pi+z
    if z>=-2*tau:return math.pi-tau+(z+tau)/2+math.sin(z+tau)/2
    if z>=-3*tau:
        x=-z-2*tau
        return a-integral(x)-tilt*x
    return b*math.exp(3*tau+z)
def slope(z):
    if z>=-tau:return 1.
    if z>=-2*tau:return (1+math.cos(z+tau))/2
    if z>=-3*tau:return g(f(z+tau))+tilt
    return f(z)
for z in np.linspace(-8,8,16001):
    assert g(f(z+tau))<=slope(z)+1e-13
print('exact delay barrier integral and endpoints, 16001 numerical envelope probes')
def adj(x):return x.conj().T
rng=np.random.default_rng(71315)
def cn(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def kron(*ops):
    a=1.
    for b in ops:a=np.kron(a,b)
    return a
def check_mps(n,r):
    x=cn(2,r)
    for i in range(1,n):
        x=(x@cn(r,2*r)).reshape(-1,r)
    x=x@cn(r)
    x/=np.linalg.norm(x)
    d=2**n
    L=[];R=[]
    for j in range(n+1):
        u,s,v=np.linalg.svd(x.reshape(2**j,-1),full_matrices=False)
        l=u[:,s>1e-12];h=v[s>1e-12,:].T
        L.append(l@adj(l));R.append(h@adj(h))
    tangent=sum(kron(L[j],np.eye(2),R[j+1]) for j in range(n))
    e,t=np.linalg.eigh(tangent)
    proj=t[:,e>1e-7]
    Hx=np.zeros_like(x);res=np.zeros_like(x)
    for j in range(n-1):
        W=kron(kron(L[j],np.eye(2))-L[j+1],kron(np.eye(2),R[j+2])-R[j+1])
        g=cn(4,4)
        y=kron(np.eye(2**j),g+adj(g),np.eye(2**(n-2-j)))@x
        Hx+=y;res+=W@y
        near(W@tangent,0)
    near(Hx-proj@(adj(proj)@Hx),res)
for n in range(4,8):
    for r in range(1,5):check_mps(n,r)
print('16 full tangent comparisons for MPS of nominal ranks 1 through 4')
print('PASS finite diagnostics, no asymptotic conclusion from these checks')
