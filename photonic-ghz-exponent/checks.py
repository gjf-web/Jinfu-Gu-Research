"""Exact finite checks. Python 3.13, standard library, assertions enabled."""
from itertools import combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")


def circulant(n, r, s):
    return [(i,(i+j)%n) for i in range(n) for j in (r,s)]


def words(edges):
    n=len(edges)//2
    ports=[[] for _ in range(n)]
    for i,(a,b) in enumerate(edges):
        assert a!=b
        ports[a].append((i,0))
        ports[b].append((i,1))
    assert all(len(p)==4 for p in ports)
    out=[]
    def go(w, bits):
        j=len(w)
        if j==n:
            out.append(w)
            return
        for I in combinations(range(4),2):
            b=bits.copy()
            for a,(r,t) in enumerate(ports[j]):
                val=(a in I)^t
                if b.setdefault(r,val)!=val:
                    break
            else:
                z=next(i for i in [1,2,3] if (0 in I)==(i in I))
                go(w+(z,),b)
    go((),{0:1})
    assert len(out)==len(set(out))
    return out


def tally(edges):
    n=len(edges)//2
    C=words(edges)
    by_size=[0]*(n+1)
    for w in C:
        marks=bytearray(1<<n)
        for v in C:
            if v!=w:
                marks[sum((a==b)<<i for i,(a,b) in enumerate(zip(v,w)))]=1
        for i in range(n):
            d=1<<i
            for j in range(0,1<<n,2*d):
                for k in range(j,j+d):
                    marks[k]|=marks[k+d]
        for t,m in enumerate(marks):
            if not m:
                by_size[t.bit_count()]+=1
    # Independent uniqueness tally by restricted-word multiplicities.
    encoded=[sum(x<<(2*i) for i,x in enumerate(w)) for w in C]
    companion=[0]*(n+1)
    for t in range(1<<n):
        m=sum(3<<(2*i) for i in range(n) if (t>>i)&1)
        unique=sum(z==1 for z in Counter(x&m for x in encoded).values())
        assert unique*(2**(n-t.bit_count())) <= 2**t.bit_count()*3**(n-t.bit_count())
        companion[t.bit_count()]+=unique
    assert by_size==companion
    return len(C),by_size


def splice(A,B):
    n=len(A)//2
    a,b=A[0]
    c,d=B[0]
    return A[1:]+[(u+n,v+n) for u,v in B[1:]]+[(a,c+n),(b,d+n)]


def optical():
    # Multiply all amplitudes by 4. A double has an extra sqrt(2).
    H=lambda r,u: (-1)**((r&u).bit_count())
    pairs=list(combinations(range(4),2))
    def amp(s,r,u,v):return H(s,u)*H(r,v)+H(s,v)*H(r,u)
    for u,v in pairs:
        i,j=sorted(set(range(4))-{u,v})
        assert sum(2*(H(s,u)*H(s,v))**2 for s in range(4))==8
        assert sum(amp(s,r,u,v)**2 for s,r in pairs)==8
        for s,r in pairs:
            assert abs(amp(s,r,u,v))==abs(amp(s,r,i,j))
            assert (amp(s,r,u,v)!=0)==(((s^r)&(u^v)).bit_count()%2==0)
    print("all six input port pairs have split mass 1/2")


if __name__=='__main__':
    optical()
    for n,u in enumerate([23,76,252,742,2298,6788],3):
        assert sum(tally(circulant(n,1,2))[1])==u
    print("earlier periodic sequence recovered through N=8")
    A=[(0,1)]*4
    B=circulant(5,1,2)
    for G,H in [(A,A),(A,B),(B,B)]:
        a,x=tally(G)
        b,y=tally(H)
        c,z=tally(splice(G,H))
        assert a*b==c
        assert z==[sum(u*v for i,u in enumerate(x) for j,v in enumerate(y) if i+j==k)
                   for k in range(len(x)+len(y)-1)]
    print("spliced blocks match by each reveal count")
    m,hist=tally(circulant(12,2,3))
    print("pairs",m,"by reveal count",hist,"sum",sum(hist))
    assert (m,sum(hist))==(254,648958)
    assert 648958*10**(5*24)>8**12*61749**24
    assert 648958*10**(5*24)<8**12*61750**24
    print("PASS exact finite checks, no universal limit inferred from finite data")
