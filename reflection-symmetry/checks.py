"""Finite Ising and ordered-correlation checks. No inference on continuum TV from finite sizes."""
from itertools import combinations, product
from math import comb
import sys
import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.special import polygamma

print("Python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__)
def tv(a,b):
    return np.abs(a-b).sum()/2
def cq(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
def fwt(p):
    out=p.copy()
    n=1
    while n<len(out):
        r=out.reshape(-1,2,n)
        x,y=r[:,0].copy(),r[:,1].copy()
        r[:,0]=x+y
        r[:,1]=x-y
        n*=2
    return out
def check(N,x):
    ids=np.arange(2**N)
    spins=1-2*((ids[:,None]>>np.arange(N))&1)
    H=np.diag(-np.sum(spins[:,:-1]*spins[:,1:],axis=1)).astype(float)
    for i in range(N):H[ids,ids^(1<<i)]=-1.
    en,U=eigh(H)
    Gibbs=(U*np.exp(-(en-en.min())*N*x))@U.T
    reverse=sum(((ids>>k)&1)<<(N-1-k) for k in range(N))
    r=Gibbs[ids,reverse].sum()/Gibbs.trace()
    sectors=[]
    for sign in [1,-1]:
        rho=Gibbs+sign*Gibbs[:,reverse]
        sectors.append(rho/rho.trace())

    M=2*N+1
    k=(2*np.arange(1,N+1)-1)*np.pi/M
    q=np.exp(-4*N*x*np.sin(k/2))
    iz=1j*(-1)**np.arange(N)*q
    a=(1-1j)*np.prod((1+iz)/(1+q))
    assert abs(a.real-r)<1e-12
    rows=np.arange(1,N)
    B=1/(np.pi*(rows[None,:]+.5-rows[:,None]))
    G0=(1/np.sin(np.pi*(rows[None,:]+.5-rows[:,None])/M)
        -1/np.sin(np.pi*(rows[None,:]+.5+rows[:,None])/M))/M
    def G(weights):
        return G0+(8./M)*(np.sin(np.outer(rows,k))*weights)@np.cos(np.outer(k,rows+.5))
    regular=G(q/(1+q))
    twisted=G(iz/(1+iz))
    expected=np.stack([fwt(R.diagonal()) for R in sectors])
    residual=0.
    tested=0
    for label in range(1,2**N):
        subset=[i for i in range(N) if label>>i&1]
        if len(subset)%2:
            assert np.max(abs(expected[:,label]))<5e-11
            continue
        tested+=1
        D=np.concatenate([np.arange(i,j) for i,j in zip(subset[::2],subset[1::2])])
        ix=np.ix_(D,D)
        C=B[ix]
        P=np.prod(1/(1-1/(4*(D[None,:]-D[:,None])[np.triu_indices(len(D),1)]**2)))
        assert abs(np.linalg.det(C)-(2/np.pi)**len(D)*P)<1e-12
        X=D.astype(float)
        Y=X+.5
        alpha=np.prod(Y[:,None]-X,axis=1)/np.prod(Y[:,None]-Y+np.eye(len(D)),axis=1)
        gamma=-np.prod(X[:,None]-Y,axis=1)/np.prod(X[:,None]-X+np.eye(len(D)),axis=1)
        inv=np.pi*alpha[:,None]*gamma[None,:]/(Y[:,None]-X)
        assert np.linalg.norm(inv@C-np.eye(len(D)))<1e-12
        t=np.linalg.det(regular[ix])
        u=(a*np.linalg.det(twisted[ix])).real
        got=np.array([(t+u)/(1+r),(t-u)/(1-r)])
        residual=max(residual,np.max(abs(got-expected[:,label])))
    assert residual<1e-10

    # Joint output on the central pair and a noisy record, with explicit erasure flags.
    A=[N//2-1,N//2]
    bath=[i for i in range(N) if i not in A]
    def lift(indices):
        return sum(((np.arange(1<<len(indices))>>i)&1)<<j for i,j in enumerate(indices))
    blockix=lift(bath)[:,None]+lift(A)[None,:]
    blocks=np.stack([R[blockix[:,:,None],blockix[:,None,:]] for R in sectors])
    eta=.42
    e=.17
    Q=np.array([[1-eta,1-eta],[eta*(1-e),eta*e],[eta*e,eta*(1-e)]])
    mat=Q
    for _ in bath[1:]:mat=np.kron(Q,mat)
    base=mat.mean(axis=1)
    output=np.einsum('yx,sxij->syij',mat,blocks)
    law=np.trace(output,axis1=2,axis2=3)
    V=tv(*law)
    D=cq(*output)
    assert 0<V<=D+1e-12 and D<1
    p=eta*(1-2*e)**2
    for s in [0,1]:
        ms=expected[s,lift(bath)]
        assert abs(np.sum(law[s]**2/base)-sum(p**i.bit_count()*u*u for i,u in enumerate(ms)))<1e-11
    # Binomial averaging of exact fixed-size distinguishability for perfect reports.
    vals=[]
    for m in range(len(bath)+1):
        v=[]
        for T in combinations(range(len(bath)),m):
            code=np.zeros(1<<len(bath),dtype=int)
            for i in T:code=code*2+((np.arange(len(code))>>i)&1)
            v.append(cq(*np.einsum("yx,sxij->syij",np.eye(1<<m)[code].T,blocks)))
        vals.append(np.mean(v))
    assert np.min(np.diff(vals))>-1e-12
    r=len(bath)
    Q0=np.array([[1-eta,1-eta],[eta,0],[0,eta]])
    mat=Q0
    for _ in bath[1:]:mat=np.kron(Q0,mat)
    exact=cq(*np.einsum("yx,sxij->syij",mat,blocks))
    mix=sum(comb(r,m)*eta**m*(1-eta)**(r-m)*z for m,z in enumerate(vals))
    assert abs(exact-mix)<1e-12
    print("length",N,"x",x,"even moments",tested,"max error %.3g"%residual,
          "noisy TV and cq %.9f %.9f"%(V,D),"fixed-size cq",np.round(vals,7))
for N,x in product((4,6,8),(.13,.32)):
    check(N,x)
for n in [8,64,512,4096]:
    # Conjugating the vacuum by Z at site zero flips the right Majoranas.
    # Opposite tails i>=1,j<=-1 alone give this sum of squares.
    r=np.arange(1,n+1,dtype=float)
    weight=np.sum(polygamma(1,r+1.5))/np.pi**2
    print("tail",n,"opposite-tail mean at least %.8f"%weight)
print("Finite checks passed.")
