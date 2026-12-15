"""Finite independent checks for the thermal memory crossover, not an asymptotic proof."""
import sys
import numpy as np
import scipy
from scipy.linalg import expm
from itertools import product

seed=311215
rng=np.random.default_rng(seed)
print("Python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__,"seed",seed)


def synd(x,v):
    b=x[:,:-1]^x[:,1:]
    b[:-1]^=v
    b[1:]^=v
    return b


def parity(x):
    return np.bitwise_xor.reduce(x[:,0])


def coarse():
    count=0
    for L,lens in [(15,[3,5,7]),(27,[3,7,5,7,5]),(43,[7,9,7,11,9])]:
        edges=np.cumsum([0]+lens)
        for _ in range(500):
            x=rng.integers(2,size=(L,L))
            v=rng.integers(2,size=(L-1,L-1))
            b=synd(x,v)
            xp=np.column_stack((np.zeros(L,dtype=int),np.bitwise_xor.accumulate(b,axis=1)))
            q=x^xp
            reps=[0]+[rng.integers(a,c) for a,c in zip(edges[1:-1],edges[2:])]
            maj=np.column_stack([2*xp[:,a:c].sum(1)>c-a for a,c in zip(edges[:-1],edges[1:])])
            h=maj^q[:,reps]
            vc=np.column_stack([np.bitwise_xor.reduce(v[:,a:c],axis=1) for a,c in zip(reps,reps[1:])])
            assert np.array_equal(synd(h,vc),maj[:,1:]^maj[:,:-1])
            assert parity(h)^parity(maj)==parity(x)
            count+=1
    print("coarse syndrome and left offset randomized arrays:",count)


def affinity():
    # Binary channel on a random tree with shared prefixes. Internal observations allowed.
    worst=1.
    for _ in range(400):
        parents=[0,1,1,2,2,3,3]
        p=rng.uniform(.03,.45,len(parents))
        obs=sorted(set([4,5,6,7]+list(rng.choice([1,2,3],rng.integers(4),replace=False))))
        prob=np.zeros(2**len(obs)); a=[1.]
        for j,z in enumerate(parents):
            a.append(a[z]*(1-2*p[j]))
        for bits in product(range(2),repeat=len(parents)):
            x=[0]+list(bits)
            w=np.prod([p[j] if x[j+1]!=x[z] else 1-p[j] for j,z in enumerate(parents)])
            prob[sum(x[i]<<j for j,i in enumerate(obs))]+=w
        A2=np.sqrt(prob*prob[::-1]).sum()**2
        bound=np.prod([1-a[i]**2 for i in obs])
        assert A2>=bound-1e-12
        worst=min(worst,A2-bound)
        overlap=np.minimum(prob,prob[::-1]).sum()
        B=sum(a[i]**2 for i in obs)
        assert overlap>=1-np.sqrt(B)-1e-12
    print("tree affinity exact finite sums: 400, minimum A² minus bound",worst)


def transformation():
    # A left-to-right path moves down once. Enumerate changes via physical updates.
    # No vertical arrows close to the selected edge during the first half.
    count=0
    for _ in range(300):
        L=19
        row=1; col=9
        p=np.zeros((4,L),int)
        p[row,:col+1]=1
        p[row+1,col+1:]=1
        target=np.zeros((3,L-1),int); target[row,col]=1
        assert not synd(p,target).any() and parity(p)==1
        d=np.zeros_like(p); v=np.zeros_like(target)
        origin=np.arange(4*L).reshape(4,L)
        marked=set()
        early_cols={row:[col],row+1:[col]}
        # Early isolated selected fair event, plus arbitrary copying before and after.
        for i in range(300):
            for r,C in early_cols.items():
                for c in C:
                    marked.update(origin[r,c:c+2])
            if i==130:
                v[row,col]^=1
            r=int(rng.integers(4)); j=int(rng.integers(L-1))
            a,b=(j,j+1) if rng.integers(2) else (j+1,j)
            origin[r,a]=origin[r,b]
            d[r,a]^=synd(d,v)[r,j]
        cut=p^d
        for r,j in np.ndindex(p.shape):
            if origin[r,j] not in marked:
                assert cut[r,j]==p.flat[origin[r,j]]
        # Complement relative observations by copying the cut values, without
        # inserting the correction into physical D before vertical observations.
        for _ in range(200):
            j=int(rng.integers(L-1))
            if rng.integers(3):
                r=int(rng.integers(4))
                a,b=(j,j+1) if rng.integers(2) else (j+1,j)
                cut[r,a]=cut[r,b]
                d[r,a]^=synd(d,v)[r,j]
            else:
                r=int(rng.integers(3)); u=r+int(rng.integers(2))
                v[r,j]^=synd(d^cut,v)[u,j]
        assert np.array_equal(d^cut,p) and np.array_equal(v,target)
        count+=1
    print("law translation algebra: early isolated toggle and arbitrary late arrow sequences:",count)


def dynamics(L,delta,beta,t):
    n=L*(L-1)
    dim=1<<(n+1)
    G=np.zeros((dim,dim))
    for k in range(dim):
        for vert in (False,True):
            for r,j in np.ndindex((L-1,L-1) if vert else (L,L)):
                if vert:
                    touched=[r*(L-1)+j,(r+1)*(L-1)+j]
                else:
                    touched=[r*(L-1)+a for a in (j-1,j) if 0<=a<L-1]
                w=sum(1-2*((k>>i)&1) for i in touched)
                prob=(delta if vert else 1)/(1+np.exp(2*beta*w))
                change=sum(1<<i for i in touched)
                if not vert and j==0: change+=1<<n
                G[k^change,k]+=prob
                G[k,k]-=prob
    P=expm(t*G)[:,0].reshape(2,-1)
    assert abs(P.sum()-1)<2e-13 and P.min()>-1e-13
    return P.max(axis=0).sum()


def linebias(L,beta,t):
    G=np.zeros((1<<L,)*2)
    for k in range(1<<L):
        for j in range(L):
            a=sum(1-2*(((k>>i)^(k>>j))&1) for i in (j-1,j+1) if 0<=i<L)
            rate=1/(1+np.exp(2*beta*a))
            G[k^(1<<j),k]+=rate; G[k,k]-=rate
    P=expm(t*G)[:,0]
    return .5*abs(P-P[::-1]).sum()


coarse(); affinity(); transformation()
for t in (.2,1.,3.,7.):
    s=[dynamics(3,d,.7,t) for d in (0,.15,1.)]
    residual=abs(s[0]-(1+linebias(3,.7,t)**3)/2)
    assert residual<1e-12
    print("L=3 betaJ=.7 sector optimal success t",t,"delta=0,.15,1",list(map(float,s)),
          "independent row residual",residual)
print("All finite checks passed. No lifetime extrapolation.")
