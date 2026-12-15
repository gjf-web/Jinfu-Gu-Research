"""Local tests of the packet, strong converse and coherent transport formulas."""
import sys
from fractions import Fraction
from math import comb
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import jv
from numpy.polynomial.legendre import leggauss

print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
rng=np.random.default_rng(241215)
print('seed 241215')

coeff=[sum((-1)**i*Fraction(comb(6,i)*comb(6,j-i),(i+1)*(j-i+1))
           for i in range(max(j-6,0),min(j,6)+1)) for j in range(13)]
assert coeff[1::2]==[0]*6
assert coeff[::2]==[1,1,1,Fraction(-5,7),Fraction(3,7),Fraction(-1,7),Fraction(1,49)]
print('packet polynomial exact',list(map(str,coeff[::2])))
v0=brentq(lambda v:v*np.tanh(v)-1,1,2)
c=2*v0/np.cosh(v0)
print('v0,c',v0,c)
nodes,weights=leggauss(8)
def profile(t,w):
    z=np.clip(t/w,0,1)
    return 12012*(z*(1-z))**6/w
def integral(left,right,w):
    a,b=np.clip(left,0,w),np.clip(right,0,w)
    t=(a[...,None]+b[...,None])/2+(b-a)[...,None]*nodes/2
    return (b-a)*(profile(t,w)@weights)/2
for w in (8,16,32,64,128,256):
    y=np.linspace(.01,w-.01,w*100)
    L=integral(y-1,y,w)
    R=integral(y,y+1,w)
    cost=profile(y,w)/np.sqrt(L*R)
    v=np.arange(-2.,w+3)-.317
    x=integral(v,v+1,w)
    assert abs(x.sum()-1)<1e-12
    q=np.sqrt(x)
    speed=.85
    flow=speed*profile(v[1:],w)
    u=np.divide(flow,2*q[1:]*q[:-1],out=np.zeros_like(flow),where=flow!=0)
    dq=np.r_[0,u*q[:-1]]-np.r_[u*q[1:],0]
    h=1.e-5
    fd=(np.sqrt(integral(v-h,v+1-h,w))-np.sqrt(integral(v+h,v+1+h,w)))*speed/(2*h)
    err=max(abs(fd-dq))
    print('packet width, scaled peak excess, derivative error',w,float(w*w*(max(cost)-1)),float(err))
    assert abs(max(cost)-1)<20/w**2 and err<2.e-9
worst=0.
for m in (1,2,3,7,13,21,32):
    for z in (.1*m,.77*m,1.31*m,2.1*m):
        K=np.diag(np.full(m,z/2),-1)-np.diag(np.full(m,z/2),1)
        direct=expm(K)[-1,0]
        images=sum((-1)**(l*m)*(jv(m-2*l*(m+2),z)+jv(m+2-2*l*(m+2),z)) for l in range(-30,31))
        worst=max(worst,abs(images-direct))
print('28 finite image sums max error',float(worst))
assert worst<1.e-11
for k in (.1,.3,.5,.7,.9):
    v=brentq(lambda t:k/np.tanh(k*t)-np.tanh(t),1.e-6,20)
    tau=np.cosh(v)/(2*v*np.cosh(k*v))
    h=np.sinh(k*v)/np.cosh(v)
    rate=k-2*tau*h
    assert abs(rate-(k*v-np.tanh(k*v))/v)<1e-13 and 0<tau<1/c
    print('k, time/log rank, predicted exponent',k,float(tau),float(rate))

worst=0
for m in (8,32,128):
    beta=.6
    z=m/np.cosh(beta)
    a=sum(jv(m+2*j,z)*comb(2,j) for j in range(3))
    print('order, finite attenuation/unit, limiting attenuation/unit',m,float(-np.log(a)/m),float(beta-np.tanh(beta)))

for size in (3,7,12):
    for _ in range(50):
        a=rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
        u,v=rng.normal(size=(2,size))
        logprod=v[:,None]+u
        a[logprod<0]=0
        if not a.any():continue
        a/=np.linalg.norm(a,2)
        b=a*np.exp(-logprod/2)
        worst=max(worst,np.linalg.norm(b,2)-1)
        p,q=rng.dirichlet(np.ones(size),2)
        assert abs(np.sqrt(q)@a@np.sqrt(p))<=(np.exp(u)@p+np.exp(v)@q)/2+1e-12
print('150 random support draws, max excess norm',float(worst))
assert worst<1e-11
# Triangular support with source (p,1-p), target (q,1-q), and no 0->1 edge.
# For p>q the diagonal allocation is optimal by a dual product certificate.
for p,q in ((.8,.15),(.7,.45),(.9,.04)):
    u=np.sqrt(np.array([q,1-q])/np.array([p,1-p]))
    v=1/u
    primal=np.sqrt(p*q)+np.sqrt((1-p)*(1-q))
    dual=(np.array([p,1-p])@u + np.array([q,1-q])@v)/2
    assert v[0]*u[1]>1 and abs(primal-dual)<1e-14
print('three two-bin primal/dual checks passed')

v=np.array([4.,3.,1.,1.])/np.sqrt(27.)
L=np.eye(4,k=-2)-np.eye(4,k=2)
derivative=v[2:]@(L@v)[2:]/np.linalg.norm(v[2:])
print('pooled tail speed, three-coordinate limit',float(derivative),float(v[0]))
assert derivative>v[0] and np.linalg.norm(L,1)==1

# Moving test function. Integrate G-G' by quadrature and the endpoint values.
roots,weights=leggauss(32)
delta=.01
def G(z,W):
    return (1-delta*np.cos(z/W))*np.exp(-delta**2*np.hypot(1.,z/W))
def moving_bound(left,v,W):
    right=left+2*v
    integral=v*(G(left+(1+roots)*v,W)@weights)+G(left,W)-G(right,W)
    return integral/np.cosh(v)-.5*c*((1+np.tanh(v))*G(left,W)+(1-np.tanh(v))*G(right,W))
for W in (12.,32.,128.,512.):
    sample=np.r_[np.linspace(0.,10.,401),v0+np.linspace(-.05,.05,401)/W]
    vals=np.array([[moving_bound(x*W,v,W) for v in sample] for x in np.linspace(-.5,.5,11)])
    val=np.max(vals)*W**2/delta
    print('moving bound, width and scaled central maximum',W,float(val))
    assert val<-.2
# Even offsets at both ends of the path. The image positions and signs are
# independent of any saddle-point approximation.
worst=0.
count=0
for m in (12,13,29,32,49):
    z=m*.91
    K=np.diag(np.full(m,z/2),-1)-np.diag(np.full(m,z/2),1)
    solution=expm(K)
    for x in range(0,7,2):
        for r in range(0,7,2):
            y=m-r
            images=sum((-1)**(l*m)*(jv(y-x-2*l*(m+2),z)+jv(y+2+x-2*l*(m+2),z)) for l in range(-12,13))
            worst=max(worst,abs(images-solution[y,x]))
            count+=1
print(count,'even-offset images max error',float(worst))
assert worst<1.e-11
def near_images(m,z):
    offsets=np.arange(0,int(np.ceil(np.cbrt(m)))+1,2)
    x=offsets[:,None]
    r=offsets[None,:]
    ns=[m-r-x,m+2+x-r,m+4+x+r,m+2-x+r]
    assert min(n.min() for n in ns)>z
    return sum(jv(n,z) for n in ns).sum()/len(offsets)
for m in (256,2048,16384,131072):
    w=int(np.ceil(np.cbrt(m)))
    packet=near_images(m,m-3.5*w)
    print('critical sample, length and four-image packet overlap',m,float(packet))
    assert packet>0
# Compare exponential rates locally on the uniform chain, omitting entry and
# exit costs, dimensions rounded analytically as D = 2 v0 m.
for m in (10**3,10**4,10**5,10**6,10**7):
    D=2*v0*m
    u=D**.55
    T=D/c-u
    k=np.sqrt(2*c*u/D)/v0
    v=brentq(lambda t:k/np.tanh(k*t)-np.tanh(t),1.e-6,20)
    schatten=k*D-2*T*np.sinh(k*v)/np.cosh(v)
    raw=-2*np.log(near_images(m,T/np.cosh(v0)))
    w=int(np.ceil(np.cbrt(m)))
    # Include an allowance for the two sets of at most w rotations at speed g.
    packet=-2*np.log(near_images(m,T/np.cosh(v0)-2*np.pi*w))
    estimate=(2*c*u)**1.5/(3*v0*np.sqrt(D))
    print('moderate sample, length and normalized Schatten, raw and delayed packet exponents',m,float(schatten/estimate),float(raw/estimate),float(packet/estimate))
    assert 0<schatten<packet<np.inf
