"""Finite checks for commuting dephasing. Run python -B checks.py."""
import platform
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss

print("Python",platform.python_version(),"NumPy",np.__version__)

def chains(charges,t,nmax,x):
    S=np.array(charges)
    d=len(S)
    delta=S[:,None]-S[None,:]
    D=np.unique(delta)
    E={u:(delta==u).astype(float) for u in D}
    def p(u): return np.exp(-t*u**2/2)
    H={y:np.array([[p(x+y)-p(x)*p(y)]]) for y in D}
    T=np.array([[p(x)]])
    prev=np.eye(1)
    errors=[]
    def check(A,B):
        e=np.linalg.norm(A-B)/max(1.,np.linalg.norm(A),np.linalg.norm(B))
        errors.append(e)
        assert e<3.e-11,e
    def norm2(V,K): return (V*(K@V)).sum()
    for n in range(1,nmax+1):
        labels=np.array(list(product(S,repeat=n)))
        u=labels[:,None,:]-labels[None,:,:]
        body=p(u[:,:,1:]+u[:,:,:-1]).prod(-1)/float(d**n)
        def A(a,b): return body*p(u[:,:,0]+a)*p(u[:,:,-1]+b)
        rho=A(0,0)
        L=np.kron(prev,np.eye(d)/d)
        J=np.linalg.solve(L,rho)
        Tn=np.linalg.solve(rho,A(x,0))
        U=Tn-np.kron(T,np.eye(d))
        R={y:np.linalg.solve(rho,A(0,y)) for y in D}
        Hn={y:np.linalg.solve(rho,A(x,y))-R[y]@Tn for y in D}
        B={y:sum(p(y+z)*np.kron(H[z],E[z]) for z in D) for y in D}
        check(U,np.linalg.solve(J,B[0]))
        h2=0.
        for y in D:
            check(Hn[y],np.linalg.solve(J,B[y])-R[y]@U)
            rhs=sum(p(y+z)**2*norm2(H[z],prev)*E[z].sum()/d for z in D)
            check(norm2(B[y],L),rhs)
            h2+=norm2(Hn[y],rho)
        T,H,prev=Tn,Hn,rho
    print("d",d,"time",t,"n",nmax,"mode",x,"residual below 3e-11, h =",round(np.sqrt(h2),8))
    return rho,U

for s,t,n,x in [((-1,1),.18,6,2),((0,1,4),.4,4,3),((0,1,10,20,30),.35,2,10)]:
    chains(s,t,n,x)

def trlast(M,d):
    return M.reshape(len(M)//d,d,len(M)//d,d).trace(axis1=1,axis2=3)
def entropy(M):
    y=np.linalg.eigvalsh(M)
    assert min(y)>0
    return -(y*np.log(y)).sum()
def quad(sigma,X,d,q):
    def spec(A,Z):
        a,V=np.linalg.eigh(A)
        Y=V.T@Z@V
        def inv(u): return V@(Y/(u*a[:,None]+(1-u)*a[None,:]))@V.T
        return inv
    z,w=leggauss(q)
    val=0.
    for s,ws in zip(.5*(z+1),w/2):
        tau=sigma+s*X
        inv=spec(tau,X)
        inv0=spec(trlast(tau,d),trlast(X,d))
        for u,wu in zip(.5*(z+1),w/2):
            H=inv(u)-np.kron(inv0(u),np.eye(d))
            sq=(H*(u*tau@H+(1-u)*H@tau)).sum()
            assert sq>=0
            val+=(1-s)*ws*wu*sq
    return val
# Check the positive remainder and the off-diagonal boundary identity.
for b in (1,2):
    d=2
    rho,_=chains((-1,1),.4,b+2,2)
    k,U=chains((-1,1),.4,b+1,2)
    sigma=np.kron(np.eye(d)/d,k)
    X=rho-sigma
    Y=np.linalg.solve(sigma,X)-np.kron(np.linalg.solve(trlast(sigma,d),trlast(X,d)),np.eye(d))
    assert np.linalg.norm(Y[len(k):,:len(k)]-np.exp(-.4*2)*U)<1e-11
    g=2*entropy(k)-entropy(rho)-entropy(trlast(k,d))
    e1=abs(quad(sigma,X,d,12)-g)
    e2=abs(quad(sigma,X,d,32)-g)
    assert e2<1e-11
    print("CMI b",b,"=",round(g,11),"positive integral errors","< 1e-11" if e1<1e-11 else round(e1,12),"< 1e-11")

for t in (1.,2.,3.,4.,5.,6.):
    rho,_=chains((0,1,10,20,30),t,3,10)
    k=trlast(rho,5)
    val=(2*entropy(k)-entropy(rho)-entropy(trlast(k,5)))*np.exp(2*t)
    print("scaled b=1 information",round(val,8),"limit 0.008")
assert abs(val-.008)<.0004

for t in (.1,.01,.001,.0001):
    a=np.exp(-2*t)
    u=(a+a*a+a**3-1)/2
    theta=np.arccos(u)
    alpha=(1-a*a)**2/4
    beta=(1-a**4)/4
    eps=1/((1-u)/(2*alpha)+(1+u)/(2*beta))
    for x in (theta,0,-theta):
        P=np.diag(np.exp(1j*np.array([-x/2,0,x/2])))
        R=P@np.array([[1/4,a/np.sqrt(8),a**4/4],[a/np.sqrt(8),1/2,a/np.sqrt(8)],
                      [a**4/4,a/np.sqrt(8),1/4]])@P.conj().T
        v=np.array([1.,0,-1])/np.sqrt(2)
        assert np.linalg.eigvalsh(R-eps*np.outer(v,v)).min()>-1e-13
    print("t",t,"reset weight/t",round(eps/t,8),"upper",round((eps+alpha)/t,8))
print("Finite checks passed. They do not certify any thermodynamic limit.")
