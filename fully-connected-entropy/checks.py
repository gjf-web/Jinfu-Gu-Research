"""Small tests of the ground-state estimates. NumPy and SciPy, no sampling of the theorem."""
import numpy as np
from scipy.linalg import eigh
from itertools import product
from functools import reduce

rng=np.random.default_rng(5601)
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])
pauli=np.array([I,X,Y,Z])/np.sqrt(2)
def project(H):
    l,u=eigh(H)
    top=min(1,(1+l[1]-l[0])/2)
    return (u*np.array([top,1-top]))@u.conj().T
def encode(t):
    return np.einsum('...ij,kji->...k',t,pauli).real
def decode(c):
    return np.einsum('...k,kij->...ij',c,pauli)
def solve(n,scale,field):
    J=np.zeros((4*n,4*n))
    h=rng.normal(size=(n,4))
    h[0]*=field
    h[:,0]=0
    d=2**n
    def site(i,A):return reduce(np.kron,[A if j==i else I for j in range(n)])
    basis=np.array([site(i,p) for i in range(n) for p in pauli])
    H=np.einsum('a,aij->ij',h.ravel(),basis)
    for i in range(n):
        for j in range(i):
            c=rng.normal(size=(3,3))*scale/n
            for a,b in product(range(3),repeat=2):
                k=4*i+1+a; l=4*j+1+b
                J[k,l]=J[l,k]=c[a,b]
                H+=J[k,l]*(basis[k]@basis[l])
    ev,u=eigh(H); gap=ev[1]-ev[0]
    assert gap>1e-5
    H/=gap; J/=gap; h=h.ravel()/gap
    om=u[:,0]; cols=basis@om
    m=(cols@om.conj()).real
    gram=cols.conj()@cols.T-np.outer(m,m)
    for i in range(n):gram[4*i:4*i+4,4*i:4*i+4]=0
    F=np.linalg.norm(J); corr=np.linalg.norm(gram)
    b=h+J@m
    q=-(J*gram.real).sum(axis=1).reshape(n,4).sum(axis=1)
    marg=decode(m.reshape(n,4)); fields=decode(b.reshape(n,4))
    for i in range(n):
        rho=marg[i]; A=fields[i]
        assert abs(np.trace(rho)-1)<1e-9
        small=np.linalg.eigvalsh(A+rho@rho)[0]-(A@rho).trace().real+q[i]-1
        assert small>=-1e-8
    R=sum(np.linalg.eigvalsh(x)[0] for x in marg)
    E=sum((x@y).trace().real-np.linalg.eigvalsh(y)[0] for x,y in zip(marg,fields))
    assert R+E<=q.sum()+1e-8 and q.sum()<=F*corr+1e-8
    assert corr<=128*F+1e-8
    # Test the successful-net-point estimate, not enumeration of the full net.
    lam,U=eigh(J);mask=abs(lam)>1/8
    weak=(U*np.where(mask,0,lam))@U.T
    y=(J-weak)@m
    if np.any(mask):y+=.97*U[:,mask][:,0]
    x=encode(np.array([I/2]*n)).ravel()
    for _ in range(int(np.ceil(np.log2(4*n)))):
        x=encode(np.array([project(-2*v) for v in decode((h+y+weak@x).reshape(n,4))])).ravel()
    bp=h+y+weak@x
    assert np.linalg.norm(bp-b)<=8*(1+np.ceil(F))
    rot=reduce(np.kron,[eigh(t)[1] for t in decode(bp.reshape(n,4))])
    psi=rot.conj().T@om; M=rot.conj().T@H@rot
    deg=np.array([i.bit_count() for i in range(d)])
    assert np.max(np.abs(M[abs(deg[:,None]-deg)>2]),initial=0)<1e-8
    for K in range(1,n+1):
        v=psi*(deg<K)
        excess=(v.conj()@(M@v)).real-ev[0]/gap*np.vdot(v,v).real
        assert abs(excess+(v.conj()@(M@(psi-v))).real)<1e-8
    return F,corr,R,E,np.linalg.norm(bp-b)
tests=[solve(n,s,g) for n,s,g in product(range(2,7),[0,.04,.7,3],[1,1000])]
print('seed 5601, cases',len(tests),'n=2..6, fields x1 or x1000')
print('max F, connected norm, impurity, excess, field error')
print(np.max(tests,axis=0))
print('replacement, projected response, sector support, boundary identity: OK')
