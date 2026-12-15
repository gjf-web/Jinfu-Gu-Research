"""Exchange-only Lie closures and small moment checks. Python 3.10+.
All symbolic tests are exact. Finite-field ranks are lower bounds.
"""
from itertools import product, permutations
from math import comb
from fractions import Fraction
if not __debug__:
    raise RuntimeError("enable assertions")
def swap(x,j,k):
    return x^((1<<j)|(1<<k)) if ((x>>j)^(x>>k))&1 else x

# Phase as a power of -i. Apply a conjugated swap and its commutator.
def pulse(x,word):
    phase=0
    for j,k,t in word:
        y=swap(x,j,k)
        if y!=x:phase+=t
        x=y
    return x,phase%4
def inv(word):return [(j,k,-t) for j,k,t in word[::-1]]
for a,b,c,d in permutations(range(4)):
    T=[(a,c,-1),(c,b,1),(a,c,1)]
    W=[(c,d,1)]
    for x in range(16):
        f=lambda j:(x>>j)&1
        s=((f(a)^f(b))&(f(c)^f(d)))
        assert pulse(x,inv(T)+inv(W)+T+W)==(x,2*s)
print("four-site phase / all orderings",24*16)

# Direct commutator closure in ambient 2^n by 2^n matrices modulo 101.
# Each exchange can be multiplied by i without changing the dimension
# of the complex Lie span of the skew generators. Its entries are integral.
p=101
def add(r,k,a):
    v=(r.get(k,0)+a)%p
    if v:r[k]=v
    else:r.pop(k,None)
def dimension(n,edges):
    N=1<<n
    basis={}
    queue=[]
    def insert(v):
        while v:
            k=min(v)
            if k not in basis:
                z=pow(v[k],-1,p)
                v={j:a*z%p for j,a in v.items()}
                basis[k]=v
                queue.append(v)
                return
            a=v[k]
            for j,c in basis[k].items():add(v,j,-a*c)
    actions=[]
    for j,k in edges:
        seq={x:swap(x,j,k) for x in range(N) if swap(x,j,k)!=x}
        actions.append(seq)
        insert({x*N+y:1 for x,y in seq.items()})
    for r in queue:
        for G in actions:
            v={}
            for index,z in r.items():
                a,b=divmod(index,N)
                if a in G:add(v,G[a]*N+b,z)
                if b in G:add(v,a*N+G[b],-z)
            insert(v)
    return len(basis)
def forecast(n,edges):
    colors=[0]*n
    colors[0]=1
    for _ in range(n):
        for u,v in edges:
            if not colors[u]:colors[u]=-colors[v]
            if not colors[v]:colors[v]=-colors[u]
    assert all(colors)
    bip=all(colors[u]!=colors[v] for u,v in edges)
    so=lambda n:n*(n-1)//2
    su=lambda n:n*n-1
    res=sum((so if bip else su)(comb(n,r)) for r in range(1,(n+1)//2))
    if n%2==0:
        m=comb(n,n//2)//2
        res+=(2*su(m) if not bip else (su(m) if colors.count(1)%2 else 2*so(m)))
    return res
for n in (4,5,6):
    star=[(0,j) for j in range(1,n)]
    cases=[('star',star),('star+edge',star+[(1,2)])]
    if n>=5:cases.append(('broom',star[:-1]+[(1,n-1)]))
    for name,edges in cases:
        D=dimension(n,edges)
        print("qubits",n,name,"full rank",D,"predicted",forecast(n,edges))
        assert D==forecast(n,edges)
# Dicke diagonal and root-of-unity phase cancellation modulo k+1.
for k,answer in [(2,Fraction(1,6)),(3,Fraction(1,4)),(4,Fraction(11,40))]:
    assert all((j-l)%(k+1)!=0 for j in range(k+1) for l in range(j))
    assert sum(abs(Fraction(comb(k,j),2**k)-Fraction(1,k+1)) for j in range(k+1))/2==answer
M=comb(14,7)
print("M",M,"equator",M-1)
for budget in (M,M//2):
    k=max(j for j in range(M) if (j+1)*((j+2)//2)<=budget)
    print("budget",budget,"complex order",k)
print("PASS finite checks only")
