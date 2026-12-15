"""Finite stress tests of the new perturbation and reverse transcript."""
import sys
import numpy as np
from numpy.linalg import eigh, norm, qr, svd, eigvalsh
seed=2026121502
rng=np.random.default_rng(seed)
print(sys.version.split()[0],np.__version__,"seed",seed)

def z(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

def root(a):
    e,q=eigh(a)
    assert min(e)>0
    return (q*np.sqrt(e))@q.conj().T

def entropy(psi,left):
    right=[j for j in range(psi.ndim) if j not in left]
    m=psi.transpose(tuple(left)+tuple(right)).reshape(np.prod([psi.shape[j] for j in left]),-1)
    p=svd(m,compute_uv=False)**2
    p=p[p>0]
    return -p@np.log2(p)

def center(a,p):
    y=a@p
    return y-np.vdot(p,y)*p

def unit(a):
    return a/norm(a)

def probe(index):
    d=2
    I=np.eye(d)
    e=np.eye(4)
    if index==0:
        Q=e
    if index==1:
        b=rng.uniform(.1,.8)
        lam=[b,np.sqrt(1-b*b)]
        Q=np.stack([e[1],e[2],lam[1]*e[0]-lam[0]*e[3]],axis=1)
    if index==2:
        c=unit(z(2))
        Q=np.stack([e[0],c[0]*e[2]+c[1]*e[1]],axis=1)
    if index==3:
        a,b=(qr(z((2,2)))[0]@np.array([[1.,.5],[0.,1.]]) for _ in range(2))
        Q=qr(np.stack([np.kron(a[:,i],b[:,i]) for i in range(2)],axis=1))[0]
    r=Q.shape[1]
    g=z((r,r))
    rho=g@g.conj().T+np.eye(r)*.1
    rho/=np.trace(rho)
    p=Q@root(rho)
    A=[np.kron(np.outer(x,y),I) for x in I for y in I]
    B=[np.kron(I,np.outer(x,y)) for x in I for y in I]
    if index==0:
        xi=unit(center(A[0],p))
    if index==1:
        j=0
        uv=[]
        for a in range(2):
            for b in range(2):
                x=center(A[2*b+a],p)
                y=center(-B[2*a+b]*lam[b]/lam[a],p)
                uv.append((np.vdot(x,y).real,x+y))
        gain,v=max(uv,key=lambda x:x[0])
        assert gain>0
        xi=unit(v)
    if index==2:
        xi=unit(center(A[1],p))
        assert norm(center(A[1],p)/c[0]-center(B[1],p)/c[1])<1.e-12
    if index==3:
        x=center(np.kron(a@np.diag([0.,1.])@np.linalg.inv(a),I),p)
        y=center(np.kron(I,b@np.diag([0.,1.])@np.linalg.inv(b)),p)
        assert norm(x-y)<1e-12
        xi=unit(x)
    assert abs(np.vdot(p,xi))<1e-12 and norm((np.eye(4)-Q@Q.conj().T)@xi)<1e-12
    def projection(L):
        cols=np.stack([(op@p).ravel() for op in L],axis=1)
        return norm(qr(cols)[0].conj().T@xi.ravel())**2
    expected=projection(A)+projection(B)-1
    assert expected>0
    def measured(t):
        h=Q.conj().T@xi
        pp=Q@root(rho-t*h@h.conj().T)
        w=np.stack([pp,np.sqrt(t)*xi],axis=-1)
        res=norm(w.reshape(4,-1)@w.reshape(4,-1).conj().T-p@p.conj().T)
        assert res<1e-12
        w=w.reshape(2,2,r,2)
        def info(L):
            return entropy(w,L)+entropy(w,[3])-entropy(w,L+[3])
        return (info([0])+info([1])-info([0,1]))/t
    h0,h1,h2=[measured(10.**-k) for k in (4,6,8)]
    return [expected,abs((h1-h0)/np.log2(100)-expected),abs((h2-h1)/np.log2(100)-expected)]

for i,case in enumerate(("full","corank-one","double-root","oblique")):
    m=np.array([probe(i) for _ in range(32)])
    print(case,"n=32, min coefficient, max errors 1e-4 to 1e-6 and 1e-6 to 1e-8",m[:,0].min(),*m[:,1:].max(axis=0))
    assert m[:,2].max()<.002

def reverse_test():
    # Random Y -> XY isometry. B and X from the original state, only Y updated.
    R=qr(z((4,2)))[0].reshape(2,2,2)
    W=unit(z((2,2,2,3)))
    by=W.transpose(0,2,1,3).reshape(2,2,6)
    # Initially B,Y,F. After step i: B,X1,...,Xi,Yi,F.
    states=[by]
    for i in range(4):
        states.append(np.einsum("...yk,azy->...azk",states[-1],R))
    unitaries=[qr(z((2,2)))[0] for _ in range(8)]
    # Compare every selection index by preparing a marginal before the suffix.
    errs=[]
    for j in range(1,5):
        def rec(w,last,history):
            if last==j:
                m=w.transpose(0,j,*range(1,j),j+1,j+2).reshape(4,-1)
                return [m@m.conj().T]
            return sum((rec(np.tensordot(b,w,axes=(0,last)),last-1,2*history+k)
                       for k,b in enumerate(unitaries[history])),[])
        u=states[j].transpose(0,j,j+1,*range(1,j),j+2).reshape(2,2,2,-1)
        for k in range(4-j):
            u=np.einsum("...yk,azy->...azk",u,R)
        a=rec(states[-1],4,1)
        def alt(w,last,history):
            if last==1:
                m=w.reshape(4,-1)
                return [m@m.conj().T]
            return sum((alt(np.tensordot(b,w,axes=(0,last)),last-1,2*history+k)
                        for k,b in enumerate(unitaries[history])),[])
        b=alt(u,5-j,1)
        errs.append(max(norm(x-y) for x,y in zip(a,b,strict=True)))
    return max(errs)
error=max(reverse_test() for _ in range(24))
print("adaptive reverse suffix, 24 random isometries, max state error",error)
assert error<1e-12
