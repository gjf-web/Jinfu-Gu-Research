"""Finite-field and integer checks. Run with ordinary Python 3, no random input."""
import sys
from fractions import Fraction as Q
from itertools import permutations,combinations_with_replacement,product
from collections import Counter
from math import prod
print("Python",sys.version.split()[0])

def rank(columns):
    pivots={}
    for x in columns:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)

def dot(x,y):
    return (x&y).bit_count() % 2

def mul(A,x):
    return sum(dot(v,x)<<i for i,v in enumerate(A))

def symmetric(n):
    positions=list(combinations_with_replacement(range(n),2))
    for mask in range(1<<len(positions)):
        rows=[0]*n
        for k,(i,j) in enumerate(positions):
            if mask>>k&1:
                rows[i]|=1<<j
                rows[j]|=1<<i
        yield tuple(rows)

def pairs(n):
    a=tuple(1+i%3 for i in range(n))
    generators=sorted({tuple(sum((v>>j&1)<<i for i,v in enumerate(s)) for j in (0,1))
                       for s in permutations(a)})
    events={X:set() for X in generators}
    witnesses=set()
    tested=0
    for M in symmetric(n):
        A=tuple(row&~(1<<i) for i,row in enumerate(M))
        full=rank(M)==n
        images=[mul(M,x) for x in range(1<<n)]
        for X in generators:
            B=tuple(images[u] for u in X)
            events[X].add((A,B))
            if not full:
                continue
            witnesses.add((A,B))
            assert rank(B)==2
            bad={x for x in range(1,1<<n) if images[x] in (B[0], B[1], B[0]^B[1])}
            assert len(bad)==3
            for t in range(1<<n):
                good=all(t & x for x in bad)
                assert good == (rank([u&t for u in X])==2)
                tested+=1
    sizes=set(map(len,events.values()))
    assert sizes=={1<<(n*(n+1)//2)}
    universe=(1<<(n*(n-1)//2))*(1<<(2*n))
    cnt=Counter()
    for X,Y in product(generators, repeat=2):
        W=(X[0]^Y[0],X[1]^Y[1])
        s=rank(W)
        allowed=0
        for h in range(1<<n):
            HY=(h&Y[0], h&Y[1])
            if rank([x|(y<<n) for x,y in zip(W,HY)])!=s:
                continue
            if dot(W[0],HY[1])!=dot(W[1],HY[0]):
                continue
            allowed+=1
        actual=Q(len(events[X]&events[Y]),universe)*(1<<(2*n))
        rhs=Q(allowed,1<<n)*(1<<(n*(2-s)+s*(s-1)//2))
        assert actual==rhs
        cnt[s]+=1
    full_instances=(1<<(n*(n-1)//2))*((1<<n)-1)*((1<<n)-2)
    print('k=2 n=',n,'pair counts by rank',dict(sorted(cnt.items())),
          'pattern tests',tested,'witnessed full-rank (A,B)',len(witnesses),'/',full_instances)

for n in (2,3,4):
    pairs(n)

def F(j,a):
    return prod((1<<j)-(1<<i) for i in range(a))
def G(j,a):
    return F(j,a)//F(a,a)
for m in range(1,31):
    P=0
    for s in range(m+2):
        P+=(-1)**s*(1<<(s*(s-1)//2))*G(m,s)
        assert P==(-1)**s*(1<<(s*(s+1)//2))*G(m-1,s)
        if s%2==0:
            assert 0<=P<=(1<<(s*(s+1)//2))*G(m,s+1)
print('subspace inclusion-exclusion: all m=1..30 through m+1')

def prescription_test(n):
    # U = span(e0), H = identity, R(e0) = e1+e2. Enumerate M and kernel pairs.
    H=tuple(1<<i for i in range(n))
    space=list(range(1<<n))
    matrices=[M for M in symmetric(n) if M[0]==6]
    size=len(matrices)
    assert size==1<<(n*(n-1)//2)
    tally=Counter()
    expected=Counter()
    for M in matrices:
        keys=[x for x in space if x and not mul(M,x)]
        keys2=[y for y in space if y and mul(M,y)==y]
        for x,y in product(keys,keys2):
            tally[(x,y)] += 1
    # Independently enforce symmetry and consistency of the prescribed maps.
    for x,y in product(space[1:],repeat=2):
        col=(1,x,y)
        row=(6,0,mul(H,y))
        if any(dot(col[i],row[j])!=dot(col[j],row[i]) for i in range(3) for j in range(i)):
            continue
        t=rank(col)-1
        if rank([v|(w<<n) for v,w in zip(col,row)])!=1+t:
            continue
        expected[x,y]=size>>(t*(n-1)-t*(t-1)//2)
    assert tally==expected
    totals=Counter()
    for (x,y),m in tally.items():
        totals[3-rank((1,x,y))]+=m
    assert totals[1]>0
    print('prescribed H=I n=',n,'extensions',size,'ordered nonzero kernel pairs by overlap',dict(sorted(totals.items())))

for n in (3,4,5,6):
    prescription_test(n)
for k in range(2,15):
    for s in range((1<<k)-1):
        cut=s
        ranks=[]
        while cut:
            r=(cut+1).bit_length()-1
            cut-= (1<<r)-1
            ranks.append(r)
        assert max(Counter(ranks).values(),default=0)<=2
        assert sum(1<<r for r in ranks)<=s+2*k
print('greedy simplex deletions checked for all remainders, k=2..14')
for n in range(1,5):
    weights=[Q(1,3**((x|z).bit_count())) for x,z in product(range(1<<n),repeat=2)]
    assert sum(weights)==1<<n and sum(x*x for x in weights)==Q(4,3)**n
    assert sum(w1*w2*(-1)**(dot(v1>>n,v2)+dot(v1,v2>>n))
               for v1,w1 in enumerate(weights) for v2,w2 in enumerate(weights))==Q(8,3)**n
print('Pauli weighted symplectic sums checked, n=1..4')
print('All finite checks passed. The asymptotic estimates require the analytic proof.')
