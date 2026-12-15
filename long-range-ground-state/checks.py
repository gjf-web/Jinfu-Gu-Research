"""Finite checks of §2-§5. Run with OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1."""
from functools import reduce
import sys
import numpy as np
from numpy.linalg import norm, eigh, eigvalsh, svd
print("Python",sys.version.split()[0],"NumPy",np.__version__)
seed=651215
print("Seed",seed)
rng=np.random.default_rng(seed)
def tensor(factors):
    return reduce(np.kron,factors)
def op(A):
    return max(abs(eigvalsh(A)))
def spin(t):
    paulis=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    return np.array([tensor([u if i==j else np.eye(2) for j in range(t)]) for i in range(t) for u in paulis])
def pairs(blocks):
    return [(i,j) for i in range(len(blocks)) for j in range(i+1,len(blocks))]
def comm(P,Q):return P@Q-Q@P
tol=3.e-9
def test(blocks,alpha,randomize):
    n=sum(blocks)
    q=len(blocks)-1
    d=[2**i for i in blocks]
    dim=2**n
    loc=[spin(i) for i in blocks]
    L=[]
    for t,ops in zip(blocks,loc):
        h=np.einsum('i,ijk->jk',np.tile([.4,0.,.8],t)+rng.normal(size=3*t)*.15,ops)
        for i in range(t-1):
            h+=.2*ops[3*i]@ops[3*i+4]
        L.append(h)
    def at(D):
        return tensor([D.get(i,np.eye(k)) for i,k in enumerate(d)])
    H=sum(at({i:h}) for i,h in enumerate(L))
    S=np.cumsum([0]+blocks)
    coupling={}
    for i,j in pairs(blocks):
        x=np.repeat(np.arange(S[i],S[i+1]),3)
        y=np.repeat(np.arange(S[j],S[j+1]),3)
        coeff=.12*rng.normal(size=(len(x),len(y))) if randomize else np.outer(np.tile([.45,.1,.38],blocks[i]),np.tile([.45,.1,.38],blocks[j]))
        J=coeff*(y[None,:]-x[:,None])**(-alpha)
        coupling[i,j]=J
        H+=sum(J[a,b]*at({i:A,j:B}) for a,A in enumerate(loc[i]) for b,B in enumerate(loc[j]))
    lam,U=eigh(H)
    E0=lam[0]
    gap=lam[1]-E0
    om=U[:,0]
    def expct(A):return np.vdot(om,A@om).real
    mu=[np.array([expct(at({i:a})) for a in ops]) for i,ops in enumerate(loc)]
    centered=[ops-vals[:,None,None]*np.eye(k) for ops,vals,k in zip(loc,mu,d)]
    half=d[0]*d[1]
    W,s,R=svd(om.reshape((half,dim//half)),full_matrices=False)
    # The right physical ket is the transpose of a row of R, not its adjoint.
    p=s*s
    assert min(p)>0
    basis=np.array([np.kron(u,v) for u,v in zip(W.T,R)]).T
    D=[[np.zeros_like(h) for h in L] for k in range(2)]
    C=np.zeros_like(H)
    Cmid=np.zeros_like(H)
    z=np.zeros(len(p))
    penalty=np.zeros_like(H)
    scalar=0.
    for (i,j),J in coupling.items():
        L[i]+=np.einsum('a,abc->bc',J@mu[j],loc[i])
        L[j]+=np.einsum('a,abc->bc',J.T@mu[i],loc[j])
        scalar-=mu[i]@J@mu[j]
        X,v,Y=svd(J,full_matrices=False)
        far=int(j>i+1)
        for x,t,y in zip(X.T,v,Y):
            A=np.einsum('a,abc->bc',x,centered[i])
            B=np.einsum('a,abc->bc',y,centered[j])
            D[far][i]+=t*A@A
            D[far][j]+=t*B@B
            term=t*at({i:A,j:B})
            C+=term
            square=t/2*(at({i:A@A})+at({j:B@B}))
            if far:penalty+=square-term
            if i<2<=j:
                Cmid+=term
                z+=np.diag(basis.conj().T@square@basis).real
    err=norm(sum(at({i:h}) for i,h in enumerate(L))+C+scalar*np.eye(dim)-H)
    assert err<tol
    assert min(eigvalsh(penalty))>-tol
    V=basis.conj().T@Cmid@basis
    assert max(np.sum(abs(V),axis=0)-z)<tol
    info=-np.log(p)
    for k in (1,2,3,4):
        f=info**k
        val=s[:,None]*s[None,:]*(f[:,None]-f[None,:])**2
        operator=np.kron((W*f)@W.conj().T,np.eye(dim//half))
        lhs=expct(comm(operator,comm(H,operator)))/2
        rhs=-.5*np.sum(val*V).real
        assert abs(lhs-rhs)<tol*max(1,abs(lhs))
        assert gap*(p@(f*f)-(p@f)**2)<=rhs+tol
    P=[]
    projerr=[]
    for i,h in enumerate(L):
        mean=expct(at({i:h}))
        E=h-mean*np.eye(d[i])
        scalar+=mean
        F=E@E+sum(dl[i]@dl[i] for dl in D)
        x,X=eigh(F)
        Q=X[:,x<=q]
        assert len(Q.T)>0
        P.append(Q)
        projerr.append(expct(at({i:np.eye(d[i])-Q@Q.conj().T})))
        for M in [E,D[0][i],D[1][i]]:
            assert norm(M@Q,ord=2)<=np.sqrt(q)+tol
    T=tensor(P)
    v=T@(T.conj().T@om)
    lost=norm(v-om)**2
    assert lost<=sum(projerr)+tol
    HH=H+penalty
    A=T.conj().T@HH@T
    la,B=eigh(A)
    assert la[-1]-la[0]<=2*((q+1)*1.5+q)*np.sqrt(q)+tol
    if len(la)>1:assert la[1]>=E0+gap-tol
    assert (1-abs(np.vdot(T@B[:,0],om))**2)*gap<=la[0]-E0+tol
    M=HH-E0*np.eye(dim)
    assert la[0]-E0<= (norm(M@om)+norm(M@T,ord=2)*np.sqrt(lost))/norm(v)+tol
    return (dim,T.shape[1],gap,err,lost,la[0]-E0,expct(penalty),-p@np.log(p))
print("n,alpha,random, dim,projected dim,gap,reconstruction norm,lost prob,energy excess,penalty mean,entropy")
for n in [5,6,7,8]:
    for alpha,randomize in [(1.2,False),(1.51,True),(1.98,True)]:
        blocks=[1,1,1,2] if n==5 else [1,2,2,1] if n==6 else [2,2,2,n-6]
        row=test(blocks,alpha,randomize)
        print(n,alpha,int(randomize),*(f"{r:.5g}" for r in row))
print("R, nuclear endpoint, positive-kernel nuclear ratio to integral trace sum, positive crossing norm")
M=np.ones((1,1))
for a in range(1,9):
    M=np.block([[M,M],[M,-M]])
    r=len(M)
    x=np.arange(r)
    I=(1.+x[:,None]+x[None,:])**(-1.2)
    endpoint=sum(svd(M*r**(-1.5),compute_uv=False))
    ratio=sum(svd(I,compute_uv=False))/np.trace(I)
    assert abs(endpoint-1)<tol and abs(ratio-1)<tol
    print(r,round(endpoint,10),round(ratio,10),round(I.sum(),7))
print("PASS. Small matrix checks only. No uniform constants inferred.")
