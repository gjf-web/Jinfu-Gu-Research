"""Finite deterministic tests for mixing and spectral repair. Python, NumPy."""
from itertools import combinations, product
import numpy as np

if not __debug__:
    raise RuntimeError("assertions required")
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1,-1]).astype(complex)
Y=1j*X@Z

def cliffords():
    H=(X+Z)/np.sqrt(2)
    S=np.diag([1,1j])
    group=[I]
    for u in group:
        for v in (H@u,S@u):
            if all(abs(np.trace(w.conj().T@v))<1.999999 for w in group):
                group.append(v)
    assert len(group)==24
    return np.array(group)
U=cliffords()
rng=np.random.default_rng(571526)

def test(V):
    a,n=V.shape
    assert np.linalg.norm(V@V.conj().T-I)<1e-13
    t=np.sum(abs(V)**2,axis=0)
    u=V/np.sqrt(t)
    K=abs(u.conj().T@u)**2
    def blocks(x):return x.reshape(n,2,n,2).transpose(0,2,1,3)
    def matrix(z):return z.transpose(0,2,1,3).reshape(2*n,2*n)
    C0=np.kron(np.diag(t),I/2)
    S=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    S=(S+S.conj().T)/2;S-=I_n*np.trace(S)/n
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=(A+A.conj().T)/2;A-=I_n*np.trace(A)/n
    W=np.kron(S,Y)+np.kron(A,X+Z)
    C=C0+.3*min(t)*W/np.linalg.norm(W)
    B=blocks(C)
    assert np.linalg.eigvalsh(C).min()>0 and np.linalg.norm(np.einsum('iipq->pq',B)-I)<1e-13
    assert np.linalg.norm(np.trace(B,axis1=2,axis2=3)-np.diag(t))<1e-13
    Diag=matrix(I_n[:,:,None,None]*B)
    F=B/np.sqrt(np.outer(t,t))[:,:,None,None]
    for i in range(n):F[i,i]=I
    G=matrix(F/(1-K/a)[:,:,None,None])
    assert np.linalg.eigvalsh(G).min()>-1e-12
    # Independent third roots on n-1 sites, global phase fixed.
    ph=np.array([(1,)+s for s in product(np.exp(2j*np.pi*np.arange(3)/3),repeat=n-1)])
    acc=np.zeros_like(C)
    for g in U:
        x=(ph[:,:,None]*(g@u).T[None,:,:]).reshape(-1,2*n)
        y=x*np.repeat(np.sqrt(t),2)
        f=((x.conj()@G)*x).sum(axis=1)*(a-1)/(n*a)
        assert min(f.real)>-1e-12 and abs(f.mean()-1)<1e-13
        acc+=y.T@(f[:,None]*y.conj())/(len(x)*len(U))
    err=np.linalg.norm(acc-C0-(C-Diag)/(n*a*(a+1)))
    assert err<1e-12
    P=(1-K)*t[None,:]/(a-1)
    H=B[np.arange(n),np.arange(n)]/t[:,None,None]-I/2
    R=np.linalg.solve(I_n-P+np.ones((n,1))@t[None,:]/a,H.reshape(n,-1)).reshape(n,a,a)
    assert np.linalg.norm(H-R+np.einsum("ij,jkl->ikl",P,R))<1e-12
    acc=np.zeros_like(C)
    Q=np.zeros((n,n))
    for s in combinations(range(n),a):
        prob=abs(np.linalg.det(V[:,s]))**2
        Q[np.ix_(s,s)]+=prob
        S=R[list(s)]
        L=(a*S-S.sum(axis=0))/(a-1)
        for g in U:
            A=np.einsum('ji,ki->ijk',g,g.conj())
            f=1+np.trace(L@A,axis1=1,axis2=2).sum()/(5*a)
            assert f.real>=0
            for i,j in enumerate(s):
                acc[2*j:2*j+2,2*j:2*j+2]+=prob*f*A[i]/len(U)
    assert np.linalg.norm(Q-np.diag(t)-P*t[:,None]*(a-1))<1e-12
    assert np.linalg.norm(acc-C0-(Diag-C0)/(5*a*(a*a-1)))<1e-12
    print("qubit output rank",n,"phases",len(ph),"two reconstructions passed")

for V in (I,np.array([[1,0,0],[0,1,1j]],complex)/np.array([[1],[np.sqrt(2)]]),
          np.linalg.qr(rng.normal(size=(4,2))+1j*rng.normal(size=(4,2)))[0].conj().T):
    I_n=np.eye(V.shape[1])
    test(V)
for a in (2,3,4,5):
    n=a+3
    V=np.linalg.qr(rng.normal(size=(n,a))+1j*rng.normal(size=(n,a)))[0].conj().T
    t=np.sum(abs(V)**2,axis=0)
    u=V/np.sqrt(t)
    K=abs(u.conj().T@u)**2
    P=(1-K)*t[None,:]/(a-1)
    Q=np.zeros((n,n))
    for s in combinations(range(n),a):
        Q[np.ix_(s,s)]+=abs(np.linalg.det(V[:,s]))**2
    assert np.linalg.norm(Q-np.diag(t)-P*t[:,None]*(a-1))<1e-12
    l=np.linalg.eigvalsh(P*np.sqrt(t[:,None]/t[None,:]))
    assert l[-2]<1e-12 and abs(l[-1]-1)<1e-12
    print("weighted projection sampling",a,n,"passed")
rho=np.diag([1/3,2/3])
tau=np.diag([.5,.3,.2])
for eps in (1e-5,2e-5,4e-5):
    w=np.kron(rho,tau)+eps*np.kron(Z,np.diag([1,-1,0]))
    F=np.kron(np.diag(np.diag(rho)**(-.5)),np.eye(3))
    C=F@w@F
    T=np.einsum('ijil->jl',C.reshape(2,3,2,3))
    assert abs(np.linalg.eigvalsh(T).max()-1-1.5*eps)<1e-12
    Q=T+1.5*eps*np.diag([-1,1,0])
    R=C+np.kron(I/2,Q-T)
    assert np.linalg.eigvalsh(R-(1-1/78)*np.kron(I/2,Q)).min()>0
print("fixed-marginal boundary repair passed")
print("PASS finite checks only. The general estimates are analytic.")
