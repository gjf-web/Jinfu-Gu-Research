"""Run with numpy, one BLAS thread. Monte Carlo is illustrative only."""
import sys, numpy as np
seed=5120515
rng=np.random.default_rng(seed)
print(sys.version.split()[0],np.__version__,seed)
def frame(n,k):
    # Complex Gaussian QR. Phases do not matter for the tested observables.
    a=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
    return np.linalg.qr(a)[0]
def dag(x): return x.conj().T
for n,k in ((4,2),(8,3),(16,4)):
    V=frame(n,k)
    data={}
    I=np.eye(k)
    for depth in range(4):
        for z in range(2**depth):
            rec=format(z,f'0{depth}b') if depth else ''
            A=data[rec[:-1]][4][int(rec[-1])] if rec else np.eye(n)
            q=np.vdot(A,A).real/n
            Z=dag(A@V)@(A@V)/q
            M=frame(2*n,n)@A
            data[rec]=[A,q,Z,None,[M[:n],M[n:]]]
    err=0.
    for rec in reversed(data):
        A,q,Z,_,_=data[rec]
        if len(rec)==3:
            a=np.linalg.eigvalsh(Z)[0]
        else:
            children=[data[rec+d] for d in '01']
            a=sum(c[1]*c[3] for c in children)/q
            err=max(err,np.linalg.norm(sum(c[1]*c[2] for c in children)-q*Z))
        data[rec][3]=a
        F=np.sqrt(q*a)*np.linalg.pinv(A@V)
        err=max(err,np.linalg.norm(F,ord=2)-1,
                -np.linalg.eigvalsh(Z-a*I)[0],
                np.linalg.norm(np.kron(I,F@A@V-np.sqrt(q*a)*I)))
    # Prefix-free stopping set with depths 1,2,3.
    p=sum(data[s][1]*data[s][3] for s in ('0','10','110','111'))
    err=max(err,abs(p-data[''][3]))
    print(n,k,'success',round(p,8),'residual below 2e-11',err<2e-11)
    assert err<2e-11
trials=4096
print('K r N, mean normalized failure, SEM, second moment, prediction, z-score')
for k in (2,4):
    for r in (k,2*k,4*k):
        n=2*r
        a=[]
        for _ in range(trials):
            V=frame(n,k)[:r]
            Z=dag(V)@V*(n/r)
            a.append(((1-np.linalg.eigvalsh(Z)[0])/np.sqrt(k/r),abs(Z[0,1])**2))
        mean,off=np.mean(a,axis=0)
        err,offerr=np.std(a,ddof=1,axis=0)/np.sqrt(trials)
        exact=n*(n-r)/(r*(n*n-1))
        print(k,r,n,*(f'{x:.6f}' for x in [mean,err,off,exact,(off-exact)/offerr]))
        assert abs(off-exact)<6*offerr
for n in (16,256,65536):
    a=n**(-.75)
    print('spike',n,'joint',1-a,'worst conditional',(1-a)/(1-a+n*a))
