"""Exact combinatorial checks of constrained-flip examples, no dynamics."""
from platform import python_version
from collections import deque
from functools import reduce
from operator import xor

def bit(x, i):
    return (x >> i) & 1

def parity(x):
    return x.bit_count() & 1

def quad(z):
    return (bit(z,0) & bit(z,1)) ^ (bit(z,2) & bit(z,3))

def cell(x):
    t=bit(x,4)
    y=(x&15) ^ (15*t)
    return y | ((t^quad(y))<<4)

def inverse(z):
    t=bit(z,4)^quad(z)
    return ((z&15) ^ (15*t)) | (t<<4)

def rank(rows):
    basis={}
    for v in rows:
        while v:
            p=v.bit_length()
            if p not in basis:
                basis[p]=v
                break
            v ^= basis[p]
    return len(basis)

print("Python",python_version(),"deterministic integer checks")
for x in range(32):
    assert inverse(cell(x)) == x and cell(x^31) == cell(x)^16
for m in (1,2):
    d=1<<(5*m)
    z=[sum(cell((x>>(5*i))&31)<<(5*i) for i in range(m)) for x in range(d)]
    assert len(set(z))==d
    good=[s for s in range(d) if all(parity(z[x]^z[x^s])==0 for x in range(d))]
    assert good==([0] if m==1 else [0,1023])
    print("cells",m,"all parity-preserving translations",good)
for m in (5,6,7,13):
    n=5*m
    motion=[1]+[3<<i for i in range(n-1)]+[1<<(n-1)]
    g=sum(16<<(5*i) for i in range(m))
    assert rank(motion[:-1])==n and reduce(xor,motion)==0
    assert len(set(motion))==len(motion)
    assert parity(motion[-1]&g)==1
    bulk=[1023<<(5*i) for i in range(m-1)]
    assert rank(bulk)==m-1
    print("n",n,"logical basis rank",n,"unique negative relation length",n+1,
          "bulk parity-preserving subspace rank",rank(bulk))

def ring(n):
    labels=[]
    for i in range(n):
        change=1 << i
        j=(i+1)%n
        k=(i+2)%n
        labels.append((change,j,1))
        labels.append((change|(1<<j),k,0))
    for s,j,t in labels:
        assert any(bit(x,j)!=t for x in range(1<<n))
    ahead=labels[0:6]
    maxlen=0
    for x in range(1<<n):
        dist={x:0}
        q=deque([x])
        while q and (x^1) not in dist:
            z=q.popleft()
            for s,j,t in ahead:
                if bit(z,j)==t and (z^s) not in dist:
                    dist[z^s]=dist[z]+1
                    q.append(z^s)
        maxlen=max(maxlen,dist[x^1])
    assert maxlen<=5
    print("ring",n,"no covered mask, longest local shortest path to bit 0",maxlen)
for n in range(7,12):
    ring(n)
