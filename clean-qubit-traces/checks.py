"""Finite spot checks. Fixed-order quadrature and floating point, not asymptotic certificates."""
import sys
from itertools import product
import numpy as np
import scipy
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.linalg import hadamard, eigvalsh, eigh_tridiagonal

rng=np.random.default_rng(421215)
print("Python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__,"seed",421215)


def jacobi(nodes,w,q):
    basis=[]; off=[]; diag=[]
    z=np.sqrt(w)
    z/=np.linalg.norm(z)
    for i in range(q):
        basis.append(z)
        y=nodes*z
        diag.append(y@z)
        for _ in (0,1):
            for b in basis:
                y-=b*(b@y)
        if i+1<q:
            off.append(np.linalg.norm(y))
            z=y/off[-1]
    return np.array(diag),np.array(off)


def sensitivity():
    for n,d in [(300,8),(560,16),(1280,32),(2700,64)]:
        lam=2*np.pi*np.arange(1,d+1)/n
        nu=lam+np.pi/n
        diff=lam[:,None]-lam
        np.fill_diagonal(diff,1.)
        r=-np.prod((lam[:,None]-nu)/diff,axis=1)
        assert min(r)>0 and abs(r.sum()-np.pi*d/n)<1e-13
        a,b=jacobi(lam,r,d)
        step=2.**(-np.ceil(np.log2(n)))
        gap=0.
        for i in (0,1):
            ai=a.copy(); ai[0]+=i*r.sum()
            vals=eigh_tridiagonal(ai,b,eigvals_only=True)
            assert abs(vals-[lam,nu][i]).max()<1e-12
            vals=eigh_tridiagonal(np.rint(ai/step)*step,np.rint(b/step)*step,eigvals_only=True)
            gap+=(-1)**i*np.cos(n*vals).mean()
        assert gap>=2*np.cos(1.5)
        print("rank-one sensitivity n,d",n,d,"rounded gap",gap)


def pencil(q,count=1200):
    z,w=roots_legendre(count)
    v=(z+1)*22.5
    a=np.arccos(v/(2*np.sinh(v)))
    da=(v/np.tanh(v)-1)/(2*np.sinh(v)*np.sin(a))
    rho=2*np.sin(a)*np.cosh(v)-a
    drho=(v/np.tanh(v)-1)*da+2*np.sin(a)*np.sinh(v)
    weights=22.5*w*2*v*drho/(np.pi*rho**2)
    assert abs(weights.sum()-1)<5e-10
    td,te=jacobi(rho**-2,weights,q)
    nodes,V=eigh_tridiagonal(td,te)
    a=nodes**(-.5); w=V[0]**2
    d,e=jacobi(np.r_[-a,a],np.tile(w*a*a/2,2),2*q)
    assert abs(d).max()<1e-10
    off=np.r_[np.sqrt(w@(a*a)),e]
    def residual(E,x):
        t=2*x-E
        return E-t*np.sum(w/(1-t*t*nodes))
    r=np.sqrt(3)-np.pi/3
    xs=np.linspace(-.33,.33,151)
    roots=[brentq(residual,2*x-r+.001,2*x+r-.001,args=(x,),xtol=1e-14) for x in xs]
    err=max(abs(roots-np.arcsin(xs)))
    B=np.diag(off,1)+np.diag(off,-1)
    assert max(abs(eigvalsh(B+np.diag([0]+[.2]*(2*q)))-eigvalsh(
        np.block([[np.zeros((1,1)),np.tile(a*np.sqrt(w/2),2)[None,:]],
                  [np.tile(a*np.sqrt(w/2),2)[:,None],np.diag(.2+np.r_[-a,a])]]))))<5e-10
    print("quadrature q,count",q,count,"mass error",abs(weights.sum()-1),"branch uniform sample error",err)
    return B,err


def filter(B):
    d=64; D=6.
    av=[]
    for shift in (0,.5):
        vals=[]
        for x in np.cos(2*np.pi*(np.arange(d)+shift)/d):
            E=eigvalsh(B+np.diag([0]+[2*x]*(len(B)-1)))
            vals.extend(np.cos(d*E)*np.exp(-.5*D*D*(E*E+x*x)))
        av.append(np.mean(vals))
    print("filtered normalized trace gap d=64, D=6",av[0]-av[1])
    assert av[0]>0>av[1]


def gadget(B,n):
    # Work in phase units. Check the full auxiliary spectra on a small block.
    d=8; m=len(B); p=d*m
    gamma=n*2.**(-np.ceil(np.log2(n)))
    rnd=lambda x: np.rint(x/gamma)*gamma
    L=gamma*np.floor(n/(2*gamma))
    def make(signs):
        T=np.zeros((p,p)); A=np.zeros_like(T)
        Bp=np.zeros((p,d*(m-1))); Bm=np.zeros((p,p))
        for i in range(d):
            for j in range(m-1):
                x=i*m+j; y=x+1
                T[x,y]=T[y,x]=(d+.07)*B[j,j+1]
                A[x,y]=A[y,x]=(np.ceil(T[x,y]/gamma)+3)*gamma
                Bp[[x,y],i*(m-1)+j]=np.sqrt(L*(A[x,y]-T[x,y]))
        s=(Bp**2).sum(1)/L
        for i in range(d):
            for j in range(m):
                x=i*m+j; y=((i+1)%d)*m+j
                t=(d+.07)*(j>0)+.375
                b=t-rnd(t)
                alpha=(np.sqrt(s[x]+2*b)+np.sqrt(s[x]-2*b))/2
                T[x,y]=T[y,x]=signs[i]*t
                A[x,y]=A[y,x]=signs[i]*rnd(t)
                Bm[[x,y],x]=np.sqrt(L)*np.array([alpha,signs[i]*b/alpha])
        err=abs(A-Bp@Bp.T/L+Bm@Bm.T/L-T).max()
        assert err<1e-11
        Bp,Bm=rnd(Bp),rnd(Bm)
        c=Bp.shape[1]
        U=np.block([[A,Bp,Bm],[Bp.T,L*np.eye(c),np.zeros((c,p))],
                    [Bm.T,np.zeros((p,c)),-L*np.eye(p)]])
        assert np.count_nonzero(U,axis=1).max()<=8 and np.allclose(U,rnd(U))
        evals=eigvalsh(U)
        assert abs(evals).max()<=n
        ref=np.r_[-L+eigvalsh(-Bm.T@Bm/L),eigvalsh(T),L+eigvalsh(Bp.T@Bp/L)]
        return evals,ref,err
    signs=np.ones(d)
    ep,ref,err=make(signs)
    signs[:4]=-1
    eq,_,_=make(signs)
    assert max(abs(ep-eq))<n*1e-12
    signs[2]*=-1
    em,ref2,_=make(signs)
    assert max(abs(np.array([sum(np.cos(ref[:p])),sum(np.cos(ref2[:p]))])))<=p
    delta=max(abs(ep-ref))
    assert delta<.1
    print("gadget n",n,"sparsity <=8, rounding-free identity error",err,
          "same parity spectral residual",max(abs(ep-eq)),"three-band residual",delta,
          "signed trace gap sample",np.mean(np.cos(ep)-np.cos(em)))
    return delta


def compression():
    M=64; r=4; W=hadamard(M)[:,:r]/np.sqrt(M)
    E=np.diag((np.arange(M)%2).astype(float))
    a=eigvalsh(W.T@E@W)
    assert np.allclose(a,[0,0,1,1])
    print("diagonal obstruction without permutation:",a)
    G=rng.normal(size=(M,M))+1j*rng.normal(size=(M,M))
    D=G@G.conj().T; D/=eigvalsh(D)[-1]
    for A in [E,D]:
        mu=np.trace(A)/M
        s=[]
        for j in range(4000):
            U=W[rng.permutation(M)]*rng.choice([-1,1],size=(M,1))
            s.append(abs(U.T@A@U-mu*np.eye(r))**2)
        val=np.mean(s,axis=0).max()
        assert val<4/M
        print("compression, maximum empirical second moment",val,"bound",4/M)


def borrowed():
    for n in (2,4,8):
        tested=0
        for flags in product((0,1),repeat=n):
            for dirty in product((0,1),repeat=int(np.log2(n))):
                buf=list(dirty)+[1]
                def apply(lo,hi,target,controls=(),depth=0):
                    if hi-lo==1:
                        buf[target]^=flags[lo]*all(buf[u] for u in controls)
                    else:
                        mid=(lo+hi)//2
                        for _ in (0,1):
                            apply(lo,mid,depth,(),depth+1)
                            apply(mid,hi,target,controls+(depth,),depth+1)
                apply(0,n,-1)
                assert buf==list(dirty)+[1^all(flags)]
                tested+=1
        print("AND length",n,"exhaustive dirty recursive toggles",tested)
    # Uniform random binary linear form collision fraction.
    for n in range(1,7):
        a=np.arange(2**n,dtype=np.int64)
        for y in a[1:]:
            assert sum(int(i&y).bit_count()%2 for i in a)==len(a)//2
    print("all nonzero differences at 1..6 bits give exactly half collisions")


sensitivity()
for q in (4,8,12):
    B,e=pencil(q)
    filter(B)
    if q>=8: assert e<1e-10
B,_=pencil(4,800)
assert gadget(B,1000000)>gadget(B,100000000)
compression()
borrowed()
print("Passed. Finite tests only. No search over all matrices or oracle protocols.")
