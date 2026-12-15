"""Binary history algebra and cluster constants. Python 3, run with assertions."""
from fractions import Fraction as Q
from itertools import product
assert __debug__
def pair(x,y):
    return (((x>>1)&y&5)^((y>>1)&x&5)).bit_count()%2
def span(r,x):
    return r|frozenset(u^x for u in r)
def dim(r):
    assert len(r)>0 and len(r)&(len(r)-1)==0
    return len(r).bit_length()-1
E=frozenset(range(16))
def perp(r):
    return frozenset(x for x in E if not any(pair(x,y) for y in r))
def cut(r,v,visible):
    u=frozenset(x for x in r if not pair(x,v))
    return span(u,v) if visible else u
def rank(r):
    return (dim(r)-dim(r&perp(r)))//2
spaces={frozenset([0])}
for _ in range(4):
    spaces={span(r,x) for r in spaces for x in E}
assert len(spaces)==67
count=0
for r,v in product(spaces,range(1,16)):
    j=r&perp(r)
    for visible in (True,False):
        u=cut(r,v,visible)
        loss=rank(r)-rank(u)
        assert loss==int(v in perp(j)-perp(r))
        if visible and perp(r)<=r: assert perp(u)<=u
        if v not in perp(r):assert dim(u)<=dim(r)-int(not visible)
        count+=1
print('two-qubit subspaces',len(spaces),'single steps',count)
# Compose a two-measurement relation, including repeated vectors.
count=0
for v,w in product(range(1,16),repeat=2):
    B=cut(cut(frozenset([0]),w,True),v,True)
    F=cut(cut(frozenset([0]),v,True),w,True)
    A=span(span(frozenset([0]),v),w)
    assert len(B)==len(F)
    for r in spaces:
        u=cut(cut(r,v,True),w,True)
        assert dim(u)<=dim(r)+dim(B&perp(r))
        if len(A&perp(r&perp(r)))==1:assert rank(u)==rank(r)
        count+=1
print('cluster bounds',count)
q=Q(1,1000)
x=Q(108,100)
assert x**10>2
assert Q(11,10)*x*(2/(1-2*q*x)-1/(1-q*x))<Q(13,10)
assert Q(11,10)*(1-q)*(4/(1-4*q)-4/(1-2*q)+1/(1-q))<2
assert (1-q)*Q(7,20)>Q(3,10)
assert (1-q)*Q(28,10)-Q(13,40)>Q(3,10)
assert Q(421,1000)**4>Q(1,32)
assert Q(421,1000)+Q(3,2048)+Q(8,4096)+Q(1,64)<Q(1,2)
print('geometric moment and median margins passed')
