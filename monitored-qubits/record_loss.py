"""Exact binary linear algebra checks for the local Pauli test. Python standard library."""
import itertools as it
import random
import sys
assert __debug__
seed=52152026
rng=random.Random(seed)

def sym(a,b):
    return (((a>>1)&b&5)^((b>>1)&a&5)).bit_count()%2

def basis(rows):
    piv={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j not in piv:
                piv[j]=x
                break
            x^=piv[j]
    return list(piv.values())

def orth(rows,bit):
    z=next((x for x in rows if x&bit),0)
    return [(x^z if x&bit else x) for x in rows if x!=z]

# All local symplectic gates, as tables of actions.
gates=[]
for c in it.permutations(range(1,16),4):
    if all(sym(c[i],c[j])==int(i//2==j//2) for i in range(4) for j in range(i)):
        table=[0]
        for v in c: table += [a^v for a in table]
        gates.append(table)
assert len(gates)==720
assert all(sym(g[x],g[y])==sym(x,y) for x in range(16) for y in range(16) for g in gates)

# Enumerate all binary subspaces and paired Z-test ranks.
spaces={frozenset({0})}
for a in range(1,16):
    spaces.update([s | frozenset(x^a for x in s) for s in spaces])
assert len(spaces)==67
for s in spaces:
    rows=basis(s)
    for g in gates:
        z=len(basis(g[x]&5 for x in rows))
        x=len(basis(g[x]&10 for x in rows))
        assert x+z>=len(rows)
        singles=sum(bool(any(g[v]&b for v in rows)) for b in (1,4))
        assert singles>=z
print('Python',sys.version.split()[0],'seed',seed)
print('two-site subspaces',len(spaces),'symplectic gates',len(gates),'rank tests',len(spaces)*len(gates))

def word(a,b):
    return ((1<<(2*b))-1)^((1<<(2*a))-1)

def act(v,layers,low,high):
    for j,g in layers:
        if low<=j and j+1<high:
            x=(v>>(2*j))&15
            v^=(x^g[x])<<(2*j)
    return v

def test(n,h,off,p,nu):
    full=word(0,n)
    layers=[]
    for t in range(h):
        pairs=[(j,rng.choice(gates)) for j in range((off+t)%2,n-1,2)]
        tested={j for j in range(n) if rng.random()<p}
        visible={j for j in tested if rng.random()<nu}
        layers.append((pairs,tested,visible))
    # Propagate the full linear space of entire histories including arbitrary
    # toggles at visible sites. The latest slice is in the low bits.
    histories=[1<<i for i in range(2*n)]
    for pairs,tested,visible in layers:
        histories=[(v<<(2*n))|act(v&full,pairs,0,n) for v in histories]
        for j in tested:
            histories=orth(histories,1<<(2*j))
        histories.extend(2<<(2*j) for j in visible)
    checks=clear=clipped=0
    for a in range(0,n,4*h):
        b=min(a+4*h,n)
        bound=lambda r:(max(0,a-2*h+r),min(n,b+2*h-r))
        l,r=bound(0)
        if any(l<=j<r for _,_,visible in layers for j in visible):continue
        V=[1<<i for i in range(2*l,2*r)]
        for t,(pairs,tested,_) in enumerate(layers):
            V=[act(v,pairs,l,r) for v in V]
            for j,_ in pairs:
                if l<=j and j+1<r:
                    for u in {j,j+1}&tested:
                        V=orth(V,1<<(2*u))
            l,r=bound(t+1)
            V=basis(v&word(l,r) for v in V)
            extra=[(v>>(2*n*(h-t-1)))&word(l,r) for v in histories]
            assert len(basis(V+extra))==len(V)
            checks+=1
        if not V:
            clear+=1
            clipped+=int(bound(0)!=(0,n))
            for v in histories:
                assert all(not ((v>>(2*n*t))&word(a,b)) for t in range(h+1))
    return checks,clear,clipped

assert 16*512*19**256 *32 <= 20**256
stats=[0]*3
for n in [2,3,4,5,8,12,17,26,37]:
    for h in [2,4,6,8]:
        for off in [0,1]:
            for p,nu in [(.45,.04),(.85,.01),(1,0)]:
                for _ in range(4):
                    for j,x in enumerate(test(n,h,off,p,nu)):stats[j]+=x
assert min(stats)>0
print('subspace containments, cleared cells, cleared cells using proper subregions',stats)
