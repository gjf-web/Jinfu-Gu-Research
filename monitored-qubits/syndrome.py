"""Finite numerical regression only. Complex reference, dependent errors, singular Gram."""
import numpy as np
from numpy.linalg import norm,eigh,svd,qr
from platform import python_version
seed=5215
rng=np.random.default_rng(seed)
N,d,m,R=64,2,3,4
I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]); Y=1j*X@Z
P=np.array([np.kron(np.eye(N//2),p) for p in (I,X,Y,Z)])
def noise(n,m):
    return (rng.normal(size=(n,m))+1j*rng.normal(size=(n,m)))/2**0.5
def root(A):
    l,q=eigh(A)
    assert l.min()>-1e-11
    return (q*np.sqrt(np.maximum(l,0)))@q.conj().T
def twirl(X):
    return np.kron(np.einsum('iaja->ij',X.reshape(N//2,2,N//2,2)),np.eye(2)/2)
def one(singular):
    V=qr(noise(N,d))[0]
    psi=noise(d,2); psi/=norm(psi)
    A=[noise(N,N) for i in range(m)]
    if singular: A[2]=A[0].copy()
    A=[a*float(N**0.5)/norm(a) for a in A]
    p=rng.dirichlet([0.3]*m)
    W=np.array([P[a]@A[i] for i in range(m) for a in range(R)])
    B=W*np.sqrt(p.repeat(R)/R)[:,None,None]
    S=np.hstack([b@V for b in B])
    G=S.conj().T@S
    Lam=np.einsum('aij,bij->ab',B.conj(),B)/N
    assert abs(np.trace(Lam)-1)<1e-12
    assert (np.linalg.matrix_rank(Lam,tol=1e-10)<m*R)==singular
    H=np.kron(Lam,I)
    assert norm(H@G-G@H)>1e-9
    delta=max(norm((u@V).conj().T@(v@V)-np.vdot(u,v)*I/N,2) for u in W for v in W)
    U,l,Vh=svd(S,full_matrices=False); U=U@Vh
    J=np.kron(np.eye(m*R),psi.reshape(-1,1))
    def lift(Q): return np.kron(Q,I)
    residual=norm(lift(G-H)@J)**2
    assert residual<=delta**2+1e-10
    # Use U^* S for the exact square root to avoid amplification at zero eigenvalues.
    sqrtG=U.conj().T@S
    sqrtH=np.kron(root(Lam),I)
    err=norm(lift(sqrtG-sqrtH)@J)**2
    assert err<=(m*R)**0.5*delta+1e-10
    C=np.zeros((m*R,m*2),complex)
    direct=[]
    for i in range(m):
        y=A[i]@V@psi; rho=y@y.conj().T
        assert norm(twirl(rho)-sum(Pa@rho@Pa for Pa in P)/R)<1e-11
        kraus=qr(noise(4,2))[0].reshape(2,2,2)
        for h,K in enumerate(kraus):
            L=np.kron(np.eye(N//2),K)
            C[i*R:(i+1)*R,i*2+h]=[np.vdot(Pa,L)/N for Pa in P]
            direct.append((np.sqrt(p[i])*L@y).reshape(-1))
    assert norm(C,2)<=1+1e-12
    actual=R**0.5*lift(sqrtG)@J@C
    ideal=R**0.5*lift(sqrtH)@J@C
    assert norm(lift(U)@actual-np.array(direct).T)<1e-10
    assert norm(actual-ideal)**2<=(m*R**3)**0.5*delta+1e-10
    return abs(norm(ideal)-1),err/((m*R)**0.5*delta)
print('Python',python_version(),'NumPy',np.__version__,'seed',seed)
for singular in (False,True):
    trials=[one(singular) for _ in range(32)]
    peak=np.max(trials,axis=0)
    print('singular',singular,'trials',len(trials),'max ideal norm deviation %.4g, max bound ratio %.4g'%tuple(peak))
    assert peak[0]<1e-10
