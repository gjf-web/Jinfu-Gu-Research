"""Finite checks for the strip Hamiltonian. No random draws. Python and mpmath."""
from fractions import Fraction
from itertools import product
from math import comb
import platform
import mpmath as mp

print("Python", platform.python_version(), "mpmath", mp.__version__)
mp.mp.dps = 70
for t in (mp.mpf(1)/4, mp.mpf(1)/64):
    f = lambda k: mp.sqrt(1+t*t+2*t*mp.cos(k))
    f0 = mp.quad(f, [0,mp.pi])/mp.pi
    energies = []
    for n in range(2,13):
        grid = lambda sign: sum(f((2*k+sign)*mp.pi/n) for k in range(n))
        favored = grid((n-1)%2)
        assert favored > grid(n%2)
        energies.append(favored-n*f0)
    assert all(x>y>0 for x,y in zip(energies,energies[1:]))
    print("t", t, "favored grid, M=2..12, positive decreasing corrections", mp.nstr(energies[-1],10))
    for n in (3,6):
        def integrand(y):
            c = 1+t*t+y*y
            b = 2*t/(c+mp.sqrt(c*c-4*t*t))
            return mp.log1p(b**n)
        a = 2*mp.quad(integrand, [0,1,mp.inf])/mp.pi
        assert abs(a-energies[n-2]) < mp.mpf("1e-55")
        print("M",n,"band sum vs integral",mp.nstr(abs(a-energies[n-2]),4))
for w in range(257):
    mass = Fraction(4+2*w, 2**w)+sum(Fraction(2*r,2**r) for r in range(1,w+1))
    assert mass == 4
    pos = list(range(w))
    for r in range(w,0,-1):
        assert sum(a!=w-1-i for i,a in enumerate(pos))<=r
        for j in range(r-1):
            pos[j],pos[j+1] = pos[j+1],pos[j]
            assert pos[r:]==list(range(w-1-r,-1,-1))
        assert pos[r-1:]==list(range(w-r,-1,-1))
print("Clock weights and stage permutations w=0..256 verified")

def inspect_profiles(L):
    def shifts(seq):
        return tuple((seq[(j+1)%L]-seq[j]+1)%L-1 for j in range(L))
    def step_legal(s):
        return all(abs(s[j])<=1 and abs(s[j]+s[j-1])<=1 for j in range(L))
    def values():
        for h in range(L):
            for steps in product(range(-1,2),repeat=L-1):
                row=[h]
                for u in steps: row.append((row[-1]+u)%L)
                if step_legal(shifts(row)):yield tuple(row)
    def interval(start,w):return frozenset((start+i)%L for i in range(w))
    profiles=list(values())
    print("L",L,"vertical profiles",len(profiles), "fix H[0]=0 by row symmetry")
    total=0
    for H in profiles:
        if H[0]!=0:continue
        fields={}
        for p in profiles:
            if any(u==-1 and H[p[y]]!=y for y,u in enumerate(shifts(p))):continue
            low=next((p[y] for y,u in enumerate(shifts(p)) if u==1),p[0])
            assert all((a-low)%L<=1 for a in p)
            fields[p]=low
        assert all(list(fields.values()).count(i)==L for i in range(L))
        accepted={}
        cnt=[0]*L
        for s,e in product(fields,repeat=2):
            w=tuple((a-b)%L for a,b in zip(e,s))
            intervals=[interval(a,b) for a,b in zip(s,w)]
            if any(len(intervals[y]^intervals[y-1])>2 for y in range(L)):continue
            W=(fields[e]-fields[s])%L
            assert all(abs(a-W)<=1 for a in w)
            B=sum(x in intervals[y] for x,y in enumerate(H))
            assert abs(B-W)<=1
            accepted[(s,e)]=B
            cnt[W]+=1
        assert all(c==L**3 for c in cnt[1:-1])
        start=((0,)*L,(0,)*L)
        stack=[start]
        seen={start}
        while stack:
            node=stack.pop()
            for a,y,h in product(range(2),range(L),(-1,1)):
                child=list(node)
                row=list(child[a])
                row[y]=(row[y]+h)%L
                child[a]=tuple(row)
                child=tuple(child)
                if child in accepted:
                    assert abs(accepted[node]-accepted[child])<=1
                    if child not in seen:stack.append(child);seen.add(child)
        assert len(seen)==len(accepted)
        total+=len(accepted)
    print("connected legal endpoint states at fixed H, summed",total)
for n in (5,6):inspect_profiles(n)
