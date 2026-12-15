"""Finite diagnostics for article 36. Run with all BLAS thread counts set to one."""
import os
for var in ("OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[var] = "1"
import platform
import sys
from itertools import product
import numpy as np
from numpy.linalg import norm, eigh
from scipy.linalg import block_diag
import scipy

seed = 361215
rng = np.random.default_rng(seed)
print("Python", sys.version.split()[0], "NumPy", np.__version__, "SciPy", scipy.__version__,
      platform.system(), platform.machine(), "seed", seed, "BLAS threads requested=1")

def gaussian(n, m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))

def state(n):
    x=gaussian(n,n+2)
    x=x@x.conj().T
    return x/np.trace(x)

def unitary(n):
    return np.linalg.qr(gaussian(n,n))[0]

def kron(*xs):
    x=xs[0]
    for y in xs[1:]:
        x=np.kron(x,y)
    return x

def power(x,z):
    a,b=eigh(x)
    assert np.min(a)>0
    return (b*(a**z))@b.conj().T

def entropy(x):
    v=np.linalg.eigvalsh(x)
    return -np.sum(v*np.log(v))

def reorder(x,dims,p):
    k=len(p)
    return x.reshape((*dims,*dims)).transpose((*p,*(j+k for j in p))).reshape(x.shape)

def decrease(x,n,m):
    return np.einsum("ijil->jl",x.reshape(n,m,n,m))

# Recovery amplitude checks by independent finite-interval numerical quadrature.
def recovery():
    I=np.eye(2)
    q=state(8)
    ab=np.einsum("ijkj->ik", q.reshape(4,2,4,2))
    bc=decrease(q,2,4)
    b=decrease(ab,2,2)
    gap=entropy(ab)+entropy(bc)-entropy(b)-entropy(q)
    assert gap>0
    vals=[]
    for segments in (300,600):
        h=12/segments
        loss=0.
        for t in (np.arange(segments)+.5)*h-6:
            z=.5+1j*t
            v=kron(power(ab,z),I)@kron(I,power(b,-z),I)@kron(I,power(bc,z))
            assert abs(norm(v)-1)<1e-11
            loss+=h*np.pi*norm(v-power(q,z))**2/(1+np.cosh(2*np.pi*t))
        vals.append(loss)
    assert abs(vals[1]-vals[0])<1e-10 and vals[-1]<gap+1e-9
    return vals[-1]/gap

print("recovery: 6 full-rank instances, t in [-6,6], 300/600 midpoint mesh,",
      "max integrated squared loss / CMI =",max(recovery() for _ in range(6)))

def cutoff():
    # Direct spectral coefficient check of (7) using an explicit compact window.
    n=10
    s=state(n)
    sig=state(n)
    x,P=eigh(s)
    y,Q=eigh(sig)
    lam=1.
    gap=np.log(x)[None,:]-np.log(y)[:,None]
    def bump(z):
        return np.exp(-1/np.maximum(1e-5,z))
    a=bump(2-np.abs(gap)/lam)
    b=bump(np.abs(gap)/lam-1)
    chi=a/(a+b)
    qp=Q.conj().T@P
    U=Q@(chi*qp)@P.conj().T
    Y=U@power(s,.5)@U.conj().T
    V=Q@(np.exp(gap/4)*chi*qp)@P.conj().T
    p4=power(sig,.25)
    err=norm(Y-p4@V@V.conj().T@p4)
    assert err<1e-11
    # Test smoothing step independently, with M chosen for nonzero positive part.
    M=2.
    B=M*sig
    v,Q0=eigh(s-B)
    A=B+(Q0*np.maximum(v,0))@Q0.conj().T
    delta=np.maximum(v,0).sum()
    H=power(A,.5)
    G=power(A,-.5)@power(H@B@H,.5)@power(A,-.5)
    u=G@s@G
    assert norm(G@A@G-B)<1e-10 and abs(np.trace(A@(np.eye(n)-G@G))-delta)<1e-10
    assert np.linalg.eigvalsh(B-u).min()>-1e-10
    assert norm(u-s,"nuc")<=2*np.sqrt(delta)+1e-10
    return err

print("two-sided cutoff coefficient identity and positive-part smoothing, 20 trials,",
      "max Frobenius residual =",max(cutoff() for _ in range(20)))

def sector():
    # A,C both 2, W=2 sectors of 2x2; scramble W before testing a retained qubit Z.
    mix=[.37,.63]
    scr=unitary(8)
    aa,cc=state(2),state(2)
    a=kron(aa,cc)
    params=[]
    joint=np.zeros((32,32),complex)
    for j,p in enumerate(mix):
        l,r=state(4),state(4)
        wl,wr=decrease(l,2,2),decrease(r,2,2)
        h=scr[:,4*j:4*j+4]
        v=kron(np.eye(4),h)
        joint+=p*v@reorder(kron(l,r),(2,2,2,2),(0,2,1,3))@v.conj().T
        params.append((l,r,wl,wr,h))
    sig=kron(a,decrease(joint,4,8))
    pairs=rng.standard_normal((2,2))
    def integrand(x,y,tt):
        t,u=tt
        return power(y,-1j*t)@power(x,1j*(t+u))@power(y,-1j*u)
    mats=[power(sig,.25)@integrand(joint,sig,tt)@power(sig,.25) for tt in pairs]
    direct=mats[0]@mats[1].conj().T
    # Cross-test an off-diagonal Z entry with different frequencies.
    E=kron(np.array([[0.,1.],[0.,0.]]),np.eye(4))
    stripped=power(a,-.25)@np.einsum("ab,ibja->ij",E,direct.reshape(4,8,4,8))@power(a,-.25)
    reduced=stripped.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4)
    via=np.zeros((4,4),complex)
    for p,(l,r,wl,wr,h) in zip(mix,params):
        def reshapeM(t,b,w):
            d=kron(b,w)
            u,v=(integrand(t,d,tt) for tt in pairs)
            m=u@power(d,.5)@v.conj().T
            assert norm(m)<=1+1e-10
            return m.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4)
        left,right=reshapeM(l,aa,wl),reshapeM(r,cc,wr)
        f=power(kron(wl,wr),.25)
        f=f@h.conj().T@E@h@f
        assert norm(f)<=1+1e-10
        via+=p*left@f.reshape(2,2,2,2).transpose(2,0,3,1).reshape(4,4)@right.T
    res=norm(via-reduced)
    assert res<1e-10 and norm(reduced,"nuc")<=1+1e-10
    return res,norm(reduced,"nuc")

print("sector contraction with scrambled retained Z and two frequencies, 20 trials,",
      "max residual, max nuclear norm / bound =",np.max([sector() for _ in range(20)],axis=0))

# Negative control for the unproved shared-memory route. A SWAP transmits every
# observable without attenuation when the two wires coincide.
for d in (2,3,5):
    S=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    cols=[]
    for X in np.eye(d*d).reshape(d*d,d,d):
        V=S@kron(X,np.eye(d)/np.sqrt(d))@S@kron(np.eye(d)/np.sqrt(d),np.eye(d))
        cols.append(decrease(V,d,d).ravel())
    assert np.allclose(cols,np.eye(d*d))
    print("negative control, shared SWAP dimension", d, "transfer Frobenius norm",norm(cols))


# Integer geometry of strips and retained arms.
def geometry(L,r):
    grid=set(product(range(L), repeat=2))
    generated=set()
    todo=[(0,L,0,L)]
    count=0
    max_z=0
    while todo:
        i,j,k,l=todo.pop(0)
        n1,n2=j-i,l-k
        assert abs(n1-n2)<=1
        R1=range(max(0,i-r),min(L,j+r))
        R2=range(max(0,k-r),min(L,l+r))
        q=set(product(range(i,j),range(k,l)))
        buf=set(product(R1,R2))-q
        assert buf<=generated
        if min(n1,n2)<=10*r:
            generated.update(q)
            continue
        a=i+(n1-r)//2
        b=k+(n2-r)//2
        todo.extend((x,y,u,v) for x,y in ((i,a),(a+r,j)) for u,v in ((k,b),(b+r,l)))
        S={(x,y) for x,y in q if a<=x<a+r or b<=y<b+r}
        assert not generated&S
        generated.update(S)
        R=buf|S
        row=[range(R1.start,i),range(a,a+r),range(j,R1.stop)]
        col=[range(R2.start,k),range(b,b+r),range(l,R2.stop)]
        bands=lambda ranges: set().union(*map(set,ranges))
        assert R==set(product(bands(row),R2))|set(product(R1,bands(col)))
        arms=[]
        d=(max(n1,n2)+r-1)//r
        for flip,x,y,Y in [(False,row,col,R2),(True,col,row,R1)]:
            keep=[v for v in Y if all(abs(v-u)>r for u in bands(y))]
            while keep:
                seg=[keep.pop(0)]
                while keep and keep[0]==seg[-1]+1:
                    seg.append(keep.pop(0))
                for start in range(0,len(seg),d+r):
                    vals=seg[start:start+d]
                    for band in x:
                        if band:
                            ar=set(product(vals,band)) if flip else set(product(band,vals))
                            arms.append(ar)
        for idx,ar in enumerate(arms):
            assert ar<=R and len(ar)<=d*r
            def limits(t):
                return [(min(c),max(c)) for c in zip(*t)]
            for ar2 in arms[:idx]:
                assert sum(max(0,c-b,a-d2) for (a,b),(c,d2) in zip(limits(ar),limits(ar2)))>r
        max_z=max(max_z,len(R-set().union(*arms)))
        count+=1
    assert generated==grid
    print("geometry L,r =",L,r,"internal crosses =",count,"max junction area / r^3 =",max_z/r**3)

for geom in [(98,2),(105,2),(201,3)]:
    geometry(*geom)

def flags(L,t):
    h=L//t
    b=t*t//2
    bits={}
    for i,k in product(range(h),repeat=2):
        for pos in range(2*b):
            bits[i*t+pos//t,k*t+pos%t]=((i if pos<b else k),pos%b)
    count=0
    def dist(x,lo,hi): return max(0,x-hi,lo-x)
    for i,k in product(range(L),repeat=2):
        for j,l in product(range(i,L),range(k,L)):
            if (j-i+1)*(l-k+1)==L*L:
                continue
            count+=1
            A,B,C=set(),set(),set()
            for (x,y),bit in bits.items():
                d=dist(x,i,j)+dist(y,k,l)
                (A if d==0 else B if d<=4*t else C).add(bit)
            boundary=sum(x==i>0 or y==k>0 or x==j<L-1 or y==l<L-1
                         for x in range(i,j+1) for y in range(k,l+1))
            assert 2*boundary>=j-i+l-k+2 and len(A)<=5*t*boundary
            assert not (A-B) or not (C-B)
    print("coarse flag check L,t =",L,t,"proper rectangles =",count)

flags(11,2)
flags(14,3)
