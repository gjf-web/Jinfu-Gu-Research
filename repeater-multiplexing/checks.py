"""Finite tests of the multiplexing expansion, NumPy 2.4, Python 3.13, no Monte Carlo."""
from fractions import Fraction as F
from math import comb,exp,pi,sqrt
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
c=sqrt(2/pi)
def choose(N,p,k):
    return max(0,int((N*p-(1+p)*k)/(2*p)+F(1,2)))

count=0
for N in range(2,14,2):
    for p in [F(1,3),F(1,2),F(4,5)]:
        for k in range(N+1):
            means=[abs(k+p*(2*a+k-N)) for a in range(N-k+1)]
            assert means[choose(N,p,k)]==min(means)
            for a in range(N-k+1):
                b=N-k-a
                for X in range(a+1):
                    for Y in range(b+1):
                        M=min(k+X,Y)
                        old=[F(i+1,k+1) for i in range(k)]
                        left=[F(2,3)*w for w in old]+[1]*X
                        Wp=sum(left[M:])+Y-M
                        r=sum(left[:M])
                        S=X+Y
                        K=abs(k+X-Y)
                        assert K==k+S-2*M
                        assert Wp==F(2,3)*sum(old)+S-M-r
                        fresh=K-max(0,k-Y)
                        assert fresh<=Wp<=K
                        L=N*p/16
                        if k>=L:
                            assert max(0,K-L)-(k-L)<=2*fresh-min(k-L,S)
                        count+=1
print('Inventory and drift checks',count)

def affine(N,p,z,rule):
    # Solve average-reward equations using coefficients of each ordered initial link.
    idx={};n=0
    for k in range(N):
        for t in range(k+1):
            idx[k,t]=n;n+=1
    L=np.zeros((n,n));R=np.zeros(n)
    def pmf(a,x):return comb(a,x)*p**x*(1-p)**(a-x)
    for k in range(N):
        a=rule(N,p,k);b=N-k-a
        L[idx[k,0],0]=1.
        for i in range(k+1):
            if k:L[idx[k,i],idx[k,i]]=1.
        for X in range(a+1):
            for Y in range(b+1):
                prob=pmf(a,X)*pmf(b,Y)
                K=abs(k+X-Y);H=max(0,k-Y)
                assert K<N
                row=idx[k,0]
                R[row]+=prob*max(0,min(k+X,Y)-k)
                if K:
                    L[row,idx[K,0]]-=prob
                    for i in range(H+1,K+1):L[row,idx[K,i]]-=prob
                for i in range(1,k+1):
                    row=idx[k,i]
                    if i<=Y:R[row]+=prob*z
                    else:L[row,idx[K,i-Y]]-=prob*z
    sol=np.linalg.solve(L,R)
    assert np.max(abs(L@sol-R))<1e-10
    return sol[0]
dyn=lambda N,p,k: N//2 if k==0 else 0
assert abs(affine(4,.5,.5,dyn)-2761/5880)<1e-12
assert abs(affine(4,.5,.5,choose)-1345/2744)<1e-12
for z in [0,.6,1.]:
    print('Small size FIFO gain',z,round(affine(10,.4,z,choose),9))

def gauss(p,v):
    M=int(12*sqrt(v)+1)
    j=np.arange(-M,M+1)
    y=(1-p)/(2*p)*j
    return np.sum((2*p*(y-np.rint(y)))**2*np.exp(-j*j/(2*v)))/sqrt(2*pi*v)
def prediction(p,N):
    B=p*(1-p);v=N*B
    v0=c*sqrt(v)-c*c*B/2
    v1=v0+c/sqrt(v)*(B/4-1/8+(c*c/4-1/8)*B*B+gauss(p,v)/2)
    return v0,v1

def stationary_cost(N,p,rule):
    # Floating count-chain diagnostic, omitting no count below saturation.
    pmfs=[np.ones(1)]
    for _ in range(N):pmfs.append(np.convolve(pmfs[-1],[1-p,p]))
    L=np.eye(N);index=np.arange(N+1)
    for k in range(N):
        a=rule(N,p,k);b=N-k-a
        vals=np.convolve(pmfs[a],pmfs[b][::-1])
        K=abs(index[:len(vals)]+k-b)
        assert K.max()<N
        L[:,k]-=np.bincount(K,weights=vals,minlength=N)
    U=L.copy(); U[0]=1
    rhs=np.zeros(N);rhs[0]=1
    h=np.linalg.solve(U,rhs)
    assert min(h)>-1e-10 and np.linalg.norm(L@h,1)<1e-10
    return (h@index[:-1]).item()

for p in [1/3,.5,.8]:
    for N in [128,512,1024]:
        v0,v1=prediction(p,N)
        opt=stationary_cost(N,p,choose)
        baseline=stationary_cost(N,p,dyn)
        print('Perfect memory',round(p,5),N,'count, centered error, corrected error, DynMux',
              *[round(s,7) for s in (opt,opt-v0,opt-v1,baseline)])
        if N==1024:
            assert abs(opt-v1)<.002 and opt<baseline
for p,h,l in [(1/3,1,1),(.5,1,2),(.4,3,4)]:
    R=gauss(p,100)
    assert abs(R-4*p*p/l*sum(min(j,l-j)**2/l**2 for j in range(l)))<1e-12
    print('Residue test',h,l,round(R,9))
print('PASS finite checks only')
