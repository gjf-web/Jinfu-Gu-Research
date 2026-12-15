"""Deterministic finite tests of the Bayesian stability proof. Python, SymPy, NumPy."""
from itertools import combinations
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("assertions required")

def exact_star(k, d):
    I=sp.eye(d)
    m=2*k+1
    s=sp.Rational(1,4)
    eps=sp.Rational(1,4*d*k)
    def P(j):return I[:,j]*I[j,:]
    def F(i,j):return I[:,i]*I[j,:]+I[:,j]*I[i,:]
    rho0=I/d+eps*sum((F(j,k) for j in range(k)),sp.zeros(d))
    def J_inv(rho,lam):
        # Row vectorization, real rho
        return (sp.kronecker_product(rho,I)*(1+lam)/2+
                sp.kronecker_product(I,rho.T)*(1-lam)/2).inv()
    J=J_inv(rho0,sp.Integer(0))
    C=sp.zeros(k)
    for l in range(k):
        Y=(J*(sp.I*(rho0*P(l)-P(l)*rho0)/2).reshape(d*d,1)).reshape(d,d)
        C[:,l]=Y[:k,k]
    for n in range(1,k+1):
        for a in combinations(range(k),n):
            assert C.extract(a,a).det()!=0
    print("d,m",d,m,"principal minors nonzero",2**k-1)
    if k>2:return
    Om=sp.zeros(m)
    for i in range(k):Om[2*i+1,2*i]=1;Om[2*i,2*i+1]=-1
    for t in map(lambda x: sp.Rational(1,x),(4,8,16)):
        L=[s*P(i//2) if i%2==0 else sp.zeros(d) for i in range(2*k)]+[t*s*P(k+1)]
        rho=rho0+t*eps*F(k,k+1)
        J=J_inv(rho,t)
        def com(A):return rho*A-A*rho
        D=[]
        for i in range(m):
            Y=sum((Om[i,j]*L[j] for j in range(m)),sp.zeros(d))
            D.append((rho*L[i]+L[i]*rho+sp.I*t*com(Y))/2)
        E=[(J*A.reshape(d*d,1)).reshape(d,d) for A in D]
        K=sp.Matrix(m,m,lambda i,j:sp.trace(D[i]*E[j]))
        H=sp.Matrix(m,m,lambda i,j:sp.trace(rho*L[i]*L[j]))
        cost=sp.trace((sp.eye(m)-sp.I*Om)*(K-H)).simplify()
        err=s*s*eps*eps*t**6/2
        assert err<=cost<=2*d*err
        assert cost==(J*(t*com(L[-1])/2).reshape(d*d,1)).dot(
            (t*com(L[-1])/2).reshape(d*d,1),hermitian=True)
        print("  t",t,"projective certificate / t^6",cost/t**6)

def probes():
    rng=np.random.default_rng(330015)
    def herm(n):
        Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        return (Y+Y.conj().T)/2
    total=0
    for m in (2,3,5,7):
        O=np.zeros((m,m))
        for j in range(0,m-1,2):O[j+1,j]=1;O[j,j+1]=-1
        U=np.linalg.qr(rng.normal(size=(m,m)))[0]
        O=U@O@U.T
        P=np.eye(m)+O@O
        q,B=np.linalg.eigh(np.eye(m)-1j*O)
        for d in (2,3,5):
            R=herm(d)
            R=R@R+np.eye(d);R/=np.trace(R)
            l,Q=np.linalg.eigh(R)
            T=np.linalg.qr(herm(d))[0]
            L=T@np.array([np.diag(rng.normal(size=d)) for _ in range(m)])@T.conj().T
            D=np.array([herm(d) for _ in range(m)])
            H=np.array([[sum((T[:,j].conj()@(D[i]@L[h]+D[h]@L[i]-R@L[h]@L[i])@T[:,j])
                             for j in range(d)) for h in range(m)] for i in range(m)])
            for lam in (-1,0,.37,1):
                W=((1+lam)*l[:,None]+(1-lam)*l[None,:])/2
                E=Q@((Q.conj().T@D@Q)/W)@Q.conj().T
                K=np.einsum("ijk,hkj->ih",D,E)
                errors=np.einsum("ij,ikl->jkl",B,E-L)
                err=np.trace((np.eye(m)-1j*O)@(K-H)).real
                value=np.sum(q[:,None,None]*W*abs(Q.conj().T@errors@Q)**2)
                A=D-(R@L+L@R)/2
                G=lam*(R@L-L@R)/(2j)
                res=np.linalg.norm(A+np.einsum("ij,jkl->ikl",O,G))**2
                res+=np.linalg.norm(np.einsum("ij,jkl->ikl",P,G))**2
                assert np.isclose(err,value,rtol=1e-12,atol=1e-12)
                assert res<=value+1e-9 and value*l.min()<=res+1e-9
                total+=1
    print("direct trace versus residual comparisons",total)

def volume_sampling():
    rng=np.random.default_rng(331264)
    for d in (2,3,4,5):
        n=d+3
        W=np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0].conj().T
        W=np.concatenate((W[:,:1]/np.sqrt(2),W[:,:1]/np.sqrt(2),W[:,1:]),axis=1)
        A=rng.normal(size=(6,d,d))+1j*rng.normal(size=(6,d,d))
        A=A+A.conj().transpose(0,2,1)
        b=rng.normal(size=(6,1,n+1))
        R=A@W-W*b
        prob,total,skipped=0.,0.,0
        for inds in combinations(range(n+1),d):
            V=W[:,inds]
            p=abs(np.linalg.det(V))**2
            if inds[:2]==(0,1):
                assert p<1e-24
                skipped+=1
                continue
            prob+=p
            L,s,Q=np.linalg.svd(V)
            U=L@Q
            Y=R[:,:,inds]@np.linalg.inv(V)
            Z=U.conj().T@A@U-np.eye(d)*b[:,:,inds]
            assert np.linalg.norm(Z)**2<=2*np.linalg.norm(Y)**2+1e-10
            total+=p*np.linalg.norm(Y)**2
        assert abs(prob-1)<1e-12 and total<=d*np.linalg.norm(R)**2+1e-10
        print("volume sampling",d,"singular subsets",skipped,"passed")

volume_sampling()
for k,d in ((1,3),(2,4),(3,5),(4,6)):exact_star(k,d)
probes()
print("PASS finite checks only. The dimension transition uses the analytic proof.")
