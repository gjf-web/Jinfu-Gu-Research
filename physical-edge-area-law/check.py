#!/usr/bin/env python3
"""B1 R20. Exact finite checks and diagnostic float64/complex128 tests.
Run: OPENBLAS_NUM_THREADS=1 python3 check.py  (Python >=3.10, NumPy).
No numerical output is used in the analytic proof.
"""
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np

def check_exponents():
    ell, beta = F(99999,100000), F(499999,500000)
    slack = beta*(3-ell)-2
    decay = 3*beta/2-1
    assert slack == F(599998,10**11) and decay == F(499997,10**6)
    print("exact: beta*(3-ell)-2 =",slack,"; 3*beta/2-1 =",decay)

def check_cuts():
    for L in [1,2,3]:
        n = 2*L*L
        row = 2*L
        target = sum(1<<i for i in range(0,n,2))
        horiz = sum(1<<i for i in range(n) if i%row!=row-1)
        vert = (1<<(n-row))-1
        def boundary(c):
            return (((c>>1)^c)&horiz).bit_count()+(((c>>row)^c)&vert).bit_count()
        assert boundary(target)==L*(2*L-1)
        for h in range(L):
            c=sum(1<<i for i in range(n) if i%row<2*h+1)
            assert (boundary(c),(target^c).bit_count())==(L,L*L-L)
        cost=min(boundary(c)+(target^c).bit_count() for c in range(1<<n))
        assert cost==L*L
        print("exact: L =",L,"cuts =",1<<n,"even boundary =",boundary(target),"min(b_H+k) =",cost)
    for r in [2,4,10,100]:
        L=r*r
        b=(L//r)**2
        print("exact: r, L, b, interleaved b_H, odd prefix (b_H,k) =",r,L,b,L*(2*L-1),(L,L*L-L))

def check_fold():
    count=0
    for t in range(1,13):
        for length in range(1,t+1):
            for left in (-8,0,5):
                right=left+length-1
                counts={}
                for x in range(left-5*t,right+5*t+1):
                    y=abs(2*x-left-right)//2
                    assert max(0,left-x,x-right)==max(0,y-(length-1)//2)
                    counts[y]=counts.get(y,0)+1
                    count+=1
                assert max(counts.values())<=2
        def fold(u,v):
            return (u,v) if u+v>=4*t else (4*t-v,4*t-u)
        for u,v in product(range(6*t+1),repeat=2):
            a,b=fold(u,v)
            assert a+b>=4*t and max(a,b)-(t-1)//2 >= t
            for w,z in [fold(u+1,v),fold(u,v+1)]:
                assert abs(w-a)+abs(z-b)<=1
    print("exact: interval-point distance tests =",count,"; second folds t=1..12 passed")

def check_partition():
    # Integer endpoints, both included. Actual w grows too slowly relative to t
    # for the asymptotic constant, so this checks arbitrary legal (t,w) pairs.
    def separated(r,s):
        return max(0,r[0]-s[1],s[0]-r[1],r[2]-s[3],s[2]-r[3])
    total=0
    for t,w in [(37,1),(71,2),(130,4)]:
        assert t>32*w
        for mask in range(1,16):
            grid=np.zeros((2*t,2*t),dtype=bool)
            count=np.zeros_like(grid,dtype=int)
            cells=set()
            cores=set()
            corners=set()
            strips=set()
            def add(R, value):
                x,X,y,Y=R
                count[max(x,0):X+1,max(y,0):Y+1]+=value
            for i,j in product(range(2),repeat=2):
                if not (mask>>(2*i+j))&1:
                    continue
                a,b=i*t,j*t
                cells.add((a,b))
                grid[a:a+t,b:b+t]=True
                cores.add((a+w+1,a+t-w-1,b+w+1,b+t-w-1))
                for x,y in product((a,a+t),(b,b+t)):
                    corners.add((x-3*w,x+3*w,y-3*w,y+3*w))
                for x in (a,a+t):
                    strips.add((x-w,x+w,b+3*w+1,b+t-3*w-1))
                for y in (b,b+t):
                    strips.add((a+3*w+1,a+t-3*w-1,y-w,y+w))
            for group in [cores,strips,corners]:
                assert all(separated(R,S)>w for R,S in combinations(group,2))
            for R in cores:
                add(R,1)
                x,X,y,Y=R
                assert grid[x-w:X+w+1,y-w:Y+w+1].all()
            for R in corners: # corner overrides core
                x,X,y,Y=R
                count[max(x,0):X+1,max(y,0):Y+1]=1
            for R in strips:
                add(R,1)
                x,X,y,Y=R
                assert any(a-t<=x-w and X+w<a+2*t and b-t<=y-w and Y+w<b+2*t
                           for a,b in cells)
            assert np.all(count[grid]==1)
            total+=int(grid.sum())
    print("exact: 45 selected-cell patterns, membership tests =",total)

def check_heat_bath():
    theta=0.25
    for L in (4,6,8):
        bits = np.arange(2**L)[:,None] >> np.arange(L) & 1
        z = 1-2*bits
        prob=0.5*np.prod((1+theta*z[:,1:]*z[:,:-1])/2,axis=1)
        gs=np.sqrt(prob)
        H=np.zeros((2**L,2**L))
        for j in range(L):
            for a in np.nonzero(bits[:,j]==0)[0]:
                ix=[a,a+(1<<j)]
                v=gs[ix]/np.linalg.norm(gs[ix])
                H[np.ix_(ix,ix)]+=np.eye(2)-np.outer(v,v)
        lam=np.linalg.eigvalsh(H)
        r=L//2
        corr=prob@(z[:,0]*z[:,r])
        assert np.linalg.norm(H@gs)<1e-12 and abs(lam[0])<1e-12 and lam[1]>=0.5-1e-12
        assert abs(corr-theta**r)<1e-12
        print("float64: L=%d chain gap=%.10f corr=%.10f (tol 1e-12)"%(L,lam[1],corr))

def check_joint_test():
    # Complex amplitude conventions, row indices (U,Y,U'), column indices (E,Z).
    # Test the lift and exact contraction against ALL EJ=EZ matrix units via
    # the cross marginal. This does not test the infinite family LR estimate.
    rng=np.random.default_rng(27122026)
    u,y,z=2,3,4
    d=u*y*u
    def gram(omega,axis):
        x=np.moveaxis(omega,axis,0).reshape(omega.shape[axis],-1)
        return x@x.conj().T
    errs=[]
    for j in range(80):
        omega=rng.normal(size=(u,y,z))+1j*rng.normal(size=(u,y,z))
        omega/=np.linalg.norm(omega)
        p,v=np.linalg.eigh(gram(omega,0))
        q,w=np.linalg.eigh(gram(omega,2))
        omega=np.einsum('au,bz,uyz->ayb',v.conj().T,w.conj().T,omega)
        a,W=np.linalg.eigh(gram(omega,1))
        keep=W[:,j%y:]
        Yproj=keep@keep.conj().T
        chi=np.diag(np.sqrt(p))
        psi=np.einsum('uyz,ke->uykez',omega,chi).reshape(d,u*z)
        phi=np.zeros((u,y,u,u,z),dtype=complex)
        phi[0,:,0,:,:]=omega.transpose(1,0,2)
        phi=phi.reshape(d,u*z)
        f=np.kron(np.kron(np.eye(u),Yproj),np.eye(u))@phi
        f[:,:(j%u)*z]=0
        f[:,np.arange(u*z)%z<(j%z)]=0
        D=np.sqrt(np.kron(p,q))
        V=psi/D[None,:]
        lift=(f/D[None,:])@V.conj().T
        errs.extend([np.linalg.norm(V.conj().T@V-np.eye(u*z)), np.linalg.norm(lift@psi-f)])
        right=(lift.conj().T@phi).reshape(u,y,u,u,z)
        xi=np.einsum('uyz,uykez->ke',omega.conj(),right)
        projected=np.einsum('uyz,ke->uykez',omega,xi).reshape(d,u*z)
        # Coefficient matrices describe kets. Tr_local |projected><psi|
        # uses transpose followed by complex conjugation, not a plain Gram.
        m=projected.T@psi.conj()
        mE=np.trace(m.reshape(u,z,u,z),axis1=1,axis2=3)
        errs.append(np.linalg.norm(m-np.kron(mE,gram(omega,2))))
        # Arbitrary spectator ket, including an unnormalized one.
        xi=rng.normal(size=(u,u))+1j*rng.normal(size=(u,u))
        m=np.einsum('uyz,ke->uykez',omega,xi).reshape(d,u*z).T@psi.conj()
        errs.append(np.linalg.norm(m-np.kron(xi.T@chi.conj(),gram(omega,2))))
    assert max(errs)<1e-11
    print("complex128: 80 cases U=2,Y=3,Z=4; seed 27122026; 320 residuals < 1e-11")
    print("max Frobenius residual %.3e"%max(errs))

if __name__=="__main__":
    print("NumPy",np.__version__)
    check_exponents()
    check_cuts()
    check_fold()
    check_partition()
    check_heat_bath()
    check_joint_test()
    print("PASS. Finite tests are not a proof or a Lean build.")
