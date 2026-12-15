"""Exhaustive short support patterns, and rational sanity checks. Python 3."""
from itertools import product
from fractions import Fraction as Q

def centers(S,k):
    return {x+i for x in S for i in range(1-k,k,2)}
def cover(S,k):
    return {x+i for x in S for i in range(-k,k+1)}
def gap(S,x,k,d=1):
    return next((i-1 for i in range(1,k+1) if x+2*i*d in S),k)
def mirror(S,m):
    return S|{-x for x in S} if m else S
def directions(S,k):
    return sum(gap(S,x,k,d)==k for x in S for d in (-1,1))
def right_cost(S,y,k):
    return 3+sum(gap(S,x,k) for x in (y-1,y+1) if x in S)
n=0
for m,r in product([0,1],repeat=2):
    G=list(range(r,8,2))
    for emit in product(*([(),(-1,1)] if x==0 and m else [(),(-1,),(1,),(-1,1)] for x in G)):
        S=mirror({x for x,v in zip(G,emit) if v},m)
        T=mirror({x+j for x,v in zip(G,emit) for j in v},m)
        Y={x+j for x in G for j in [-1,1]}
        if m:Y={abs(y) for y in Y}
        for k in range(1,7):
            CT=centers(T,k)
            assert len(cover(T,k)-cover(S,k))<=directions(S,k)
            assert len(cover(S,k))<=3*len(centers(S,k))
            assert 2*(len(centers(S,k+1))-len(centers(S,k)))==directions(S,k)
            for flip in product([0,1],repeat=len(Y)):
                B=mirror({y for y,z in zip(sorted(Y),flip) if z},m)
                J=T-B
                U=T^B
                CJ=centers(J,k)
                assert len(CT-CJ)<=sum(right_cost(S,y,k) for y in T-J)
                assert len(cover(U,k)-cover(T,k))<=3*len(centers(U,k)-CJ)
                for y in T-J:
                    paid=sum(max(x for x in T if abs(x-z)<=k-1)==y for z in CT-CJ)
                    assert paid<=right_cost(S,y,k)
                n+=1
print('finite child, birth and removal cases',n)
for K in range(2,101):
    a=[Q(0)]+[Q(2**(i-1),2**K-1) for i in range(1,K+1)]+[Q(0)]
    assert sum(a)==1
    for i in range(1,K):
        assert (3*a[i]-a[i+1])/4==a[i]/4
print('weights',99)
assert Q(31,64)*Q(3,8)>=Q(1,8)+Q(3,2)*Q(1,2**26)*2**21
assert Q(31,64)*Q(1,4)*Q(1,2**22)>=Q(3,2)*Q(1,2**26)
mu=Q(1,2**13)
p=Q(1,2**30)
nu=Q(1,2**110)
ph=2**47
assert Q(2,2**35)+5*(mu/2**14*p+2**12*nu*ph)<mu/2**18
assert 36*ph*nu<=Q(1,16*2**35)
assert 2**12*nu<=mu/2**26
print('uniform upper arithmetic OK')
