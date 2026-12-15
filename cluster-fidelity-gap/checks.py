"""Exact upper certificates, direct cross-checks and binary gate identities.
Python 3.10+, NumPy. Use python3 checks.py, with assertions enabled.
"""
from collections import defaultdict
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("assertions required")
S = 1 << 44

def adjacency(x,n):
    return ((x << 1) ^ (x >> 1)) & ((1 << n)-1)

def upper(n,r,t):
    # Rows x encode current time-strings. Columns y encode the previous site.
    T=t-1
    assert 1<=T<=11
    def allowed(i):
        if i==0 or i==n+1:
            return np.array([0],dtype=np.int64)
        k=abs(i-r)
        assert k<T
        return np.arange(1<<k,1<<T,1<<(k+1),dtype=np.int64)
    v=np.full((len(allowed(1)),1),S,dtype=np.int64)
    for i in range(1,n+1):
        y,x,z=(allowed(a) for a in (i-1,i,i+1))
        assert v.shape==(x.size,y.size)
        w=np.zeros((x.size,1<<T),dtype=np.int64)
        w[:,y]=v
        for j in range(T):
            m=1<<j
            active=(x & m)!=0
            if not active.any():
                continue
            u=w[active].reshape(active.sum(),-1,2,m)
            pair=(u[:,:,0,:]+u[:,:,1,:]+1)//2
            u[:,:,0,:]=pair
            u[:,:,1,:]=pair
            w[active]=u.reshape(active.sum(),-1)
        v=w[np.arange(x.size)[:,None],z[None,:]^adjacency(x,T)[:,None]].T.copy()
        assert v.min()>=0 and v.max()<=S
    return int(v.sum())

def direct(n,r,t):
    # Exact independent time propagation with a common power-of-two denominator.
    weights={(1<<(r-1),0):1}
    for _ in range(t-1):
        nxt=defaultdict(int)
        for (x,y),c in weights.items():
            a=adjacency(x,n)^y
            b=x
            while True:
                nxt[a^b,x]+=c<<(n-x.bit_count())
                if not b:break
                b=(b-1)&x
        weights=nxt
    return sum(c for (x,y),c in weights.items() if not x),1<<(n*(t-1))

def square():
    count=0
    for n in range(5,14):
        values=[]
        for r in range(1,(n+1)//2+1):
            for t in range(n-r+2,n):
                u=upper(n,r,t)
                values.append(u)
                if n<=8:
                    num,den=direct(n,r,t)
                    # For the first four widths no rounding is needed.
                    assert u*den==S*num
                assert (u==11*S//512 if n==5 else u<11*S//512)
                count+=int(n>5)
        print("width",n,"cases",len(values),"max numerator",max(values),"scale",S,flush=True)
    assert count==54

def step(n,d,x,y):
    return adjacency(x,n)^(d&x)^y,x

def inv(n,d,x,y):
    return y,x^adjacency(y,n)^(d&y)

def tr(w,z):
    a,b=w
    x,y=z
    if ((a&y)^(b&x)).bit_count()%2:
        return a^x,b^y
    return z

def keys():
    n=3
    U=range(1<<n)
    ntests=0
    for g in product(U,repeat=3):
        def run(bits,z):
            for d in bits:z=step(n,d,*z)
            return z
        for j in range(3):
            keys=list(g)
            keys[j]^=2
            w=(0,2)
            for d in reversed(g[:j]):
                w=inv(n,d,*w)
            w=step(n,0,*w)
            if j==0:assert w==(2,0)
            if j==1 and g[0]&2==0:assert w==(0,2)
            if j==2 and g[0]&5==0 and g[1]&2==0:assert w==(2,5)
            for z in product(U,repeat=2):
                u=run(keys,z)
                for d in reversed(g):u=inv(n,d,*u)
                assert step(n,0,*u)==tr(w,step(n,0,*z))
                ntests+=1
    print("three-layer toggle comparisons",ntests)

def fronts():
    total=0
    for n in range(1,5):
        for r in range(n):
            K=max(r+1,n-r)
            T=K
            # Only enumerate masks outside the selected source bits.
            non=[(j,i) for j in range(T) for i in range(n) if j!=abs(i-r)]
            for label in range(1<<len(non)):
                bits=[0]*T
                for l,(j,i) in enumerate(non):bits[j]|=((label>>l)&1)<<i
                def plane():
                    delta=set()
                    for b in range(1<<n):
                        D=bits.copy()
                        for i in range(n):D[abs(i-r)]|=b&(1<<i)
                        z=(1<<r,0)
                        for d in D:z=step(n,d,*z)
                        if b==0:base=z
                        delta.add((z[0]^base[0],z[1]^base[1]))
                    return delta
                W=plane()
                assert len(W)==1<<n
                assert all(((a&y)^(b&x)).bit_count()%2==0 for a,b in W for x,y in W)
                while len({x for x,y in W})<1<<n:
                    y=next(y for x,y in W if not x and y)
                    i=(y&-y).bit_length()-1
                    assert abs(i-r)!=T-1
                    before=len({x for x,y in W})
                    bits[-1]^=1<<i
                    W=plane()
                    assert len({x for x,y in W})==2*before
                total+=1
    print("first-arrival planes and final-layer repairs",total)

if __name__=="__main__":
    square()
    keys()
    fronts()
    print("PASS. The conditional entropy argument is analytic.")
