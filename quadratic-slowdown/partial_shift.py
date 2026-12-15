"""Exact checks of group controls, lifting, and signed walks. No dynamics."""
from collections import deque
from itertools import product
from platform import python_version
from fractions import Fraction as Q
assert __debug__
G=tuple(range(16))
z=8
c=2
s=4
def mul(x,y):
    a=(x&3)+(-1 if x&4 else 1)*(y&3)
    return (a&3)|((x^y)&12)
inv={x:next(y for y in G if mul(x,y)==0) for x in G}
def central(x):
    return all(mul(x,y)==mul(y,x) for y in G)
HL=tuple(x for x in G if bool(x&4)==bool(x&8))
HR=(0,c,s,s^c)
def sign(k):
    return -1 if k&c else 1
assert all(mul(mul(x,y),t)==mul(x,mul(y,t)) for x,y,t in product(G,repeat=3))
assert all(mul(x,inv[x])==mul(inv[x],x)==0 for x in G)
assert all(mul(x,z)==mul(z,x)==x^z for x in G)
assert central(c) and not central(s)
assert set(HL)&set(HR)=={0,c}
assert {mul(h,k) for h in HL for k in HR}==set(G)
assert all(mul(x,y) in HL for x,y in product(HL,repeat=2))
assert all(mul(x,y) in HR and sign(mul(x,y))==sign(x)*sign(y) for x,y in product(HR,repeat=2))
assert all(inv[x]==x for x in HR)
assert not [(h,k) for h,k in product(HL,HR) if all(mul(mul(h,p),k)==mul(z,p) for p in G)]
print("Python",python_version(),"exact integer and rational checks")
print("group",len(G),"left",len(HL),"right",len(HR),"common",sorted(set(HL)&set(HR)))
print("boundary pairs covering every product with same left and right choice",0)
print("noncommuting products",mul(1,s),mul(s,1))
assert mul(1,s)!=mul(s,1)
def prefix(x):
    p=0
    out=[]
    for g in x:
        p=mul(p,g)
        out.append(p)
    return tuple(out)
def actions(m):
    return [(i,h) for i in range(m-1) for h in G if h]+[(-1,h) for h in HL if h]+[(m-1,k) for k in HR if k]
def step(x,a):
    i,h=a
    y=list(x)
    weight=1
    if i<0: y[0]=mul(h,y[0])
    elif i==len(x)-1:
        weight=sign(h) if x[i]&z else 1
        y[i]=mul(y[i],h)
    else: y[i],y[i+1]=mul(y[i],h),mul(inv[h],y[i+1])
    return tuple(y),weight
def shifted(x):return tuple(t^z for t in x)
m=3
moves=actions(m)
num=0
for x in product(G,repeat=m):
    p=prefix(x)
    target=set()
    for a in moves:
        i,h=a
        y,f=step(x,a)
        assert y not in target and y!=x
        target.add(y)
        assert step(y,(i,inv[h]))==(x,f)
        assert step(shifted(x),a)==(shifted(y),f*(sign(h) if i==m-1 else 1))
        preds=[mul(h,w) for w in p] if i<0 else list(p)
        if i>=0:preds[i]=mul(p[i],h)
        assert tuple(preds)==prefix(y)
        num+=1
    for omit in range(0,m,2):
        y=x
        for j in list(range(0,omit,2))+list(range(omit+1,m-1,2)):
            y=step(y,(j,z))[0]
        assert tuple(a^b for a,b in zip(x,y))==tuple(z if j!=omit else 0 for j in range(m))
print("cells",m,"exhaustive edges",num,"checked target distinctness, Hermiticity, shift, prefix and misses")
def shortest(allowed):
    start=(0,)*m
    dist={(start,1):0}
    queue=deque(dist)
    while queue:
        x,f=queue.popleft()
        for a in allowed:
            i,h=a
            y=step(x,a)[0]
            node=y,f*(sign(h) if i==m-1 else 1)
            if node in dist:continue
            dist[node]=dist[x,f]+1
            queue.append(node)
    return len(dist),dist.get((start,-1))
print("signed lift, state count and shortest negative return",shortest(moves))
assert shortest(moves)==(2*len(G)**m,m+1)
for cut in range(-1,m):
    assert shortest([a for a in moves if a[0]!=cut])[1] is None
print("all cuts prevent a negative return")
# For a Hermitian imaginary field on the second internal z edge the ratio
# for d_2=0 is (1-i*eps)/(1+i*eps). A neighboring z move reverses its sign angle.
eps=Q(1,20)
a,b=(1-eps**2)/(1+eps**2),-2*eps/(1+eps**2)
assert a*a+b*b==1 and b!=0
print("new phase, real and imaginary",a,b,"square indicating nonzero local flux",a*a-b*b,2*a*b)
for m in (5,7,11,101):
    # only the fourth bit of a missed cell is wrong
    d=(m+1)//2
    print("cells",m,"sum of squared miss probabilities",d*Q(1,d)**2)
