"""Small exact enumeration for reflected support windows. No inference on asymptotics."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
def powers(s):
    return (z for j in range(len(s)+1) for z in combinations(s,j))
def reflected(s,b):
    return set(s)|{2*b-x for x in s} if b is not None else set(s)
def centers(s,k):
    return {x-k+1+2*i for x in s for i in range(k)}
def extent(s,k):
    return {y for x in s for y in range(x-k,x+k+1)}
gates=rows=0
for r in (0,1):
    for edge in (None,0):
        for ini in powers(list(range(r,r+10,2))):
            S=reflected(ini,edge)
            counts={k:{} for k in (2,3,4)}
            for emit in product(*[([(-1,1)] if x==edge else [(-1,),(1,),(-1,1)]) for x in ini]):
                p=prod((Q(1) if x==edge else Q(3 if len(a)==2 else 1,5)) for x,a in zip(ini,emit))
                T=reflected({x+j for x,a in zip(ini,emit) for j in a},edge)
                for k in counts:
                    for y in centers(T,k):
                        counts[k][y]=counts[k].get(y,Q(0))+p
                    gaps=sum(not any(x+2*t*i in S for i in range(1,k+1)) for x in S for t in (-1,1))
                    assert len(extent(T,k)-extent(S,k))<=gaps
                    assert len(extent(S,k))<=3*len(centers(S,k))
                    assert 2*(len(centers(S,k+1))-len(centers(S,k)))==gaps
                    rows+=1
            for k in counts:
                for y in centers(S,k+1):
                    need=Q(1) if y in centers(S,k-1) else Q(4,5)
                    assert counts[k].get(y,Q(0))>=need
                gates+=1
print('parent-window tests',gates,'children and directed gaps',rows)
for k in range(2,100):
    a=[Q(0)]+[Q(2*3**(i-1),3**k-1) for i in range(1,k+1)]+[Q(0)]
    assert sum(a)==1
    for i in range(1,k):
        assert (3*a[i-1]+a[i+1])/4-a[i]==(-a[1]/4 if i==1 else 0)
    assert 3*a[k-1]/4-a[k]==-3*a[k]/4
print('geometric weights OK')
