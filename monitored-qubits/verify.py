"""Tests finite path combinatorics. Verifies rational sufficient bounds for all W>=4096."""
from itertools import product
from collections import defaultdict
from platform import python_version
from math import comb
from fractions import Fraction as Q

def topology(w,h,parity):
    faces = {(x,y):((x,y),(x+1,y),(x+1,y+1),(x,y+1))
             for x in range(w) for y in range(h)}
    step = ((0,-1),(1,0),(0,1),(-1,0))
    free = [(x,y) for y in range(1,h) for x in range(w+1)]
    c = {(x,y):y//h for x in range(w+1) for y in (0,h)}
    groups = defaultdict(dict)
    stats=[0,0,0]
    for bits in product((0,1),repeat=len(free)):
        c.update(zip(free,bits))
        signs=0
        for row in range(h):
            s=c[0,row+1]-c[0,row]
            if not s: continue
            x,y,e=0,row,3
            known={(0,row),(0,row+1)}
            trace=[]
            visits=[]
            for k in range(w):
                corners=faces[x,y]
                visits.append((x,y))
                for v in corners:
                    if 0<v[1]<h and v not in known:
                        trace.append(c[v])
                        known.add(v)
                changes=[j for j in range(4) if c[corners[j]]!=c[corners[(j+1)%4]]]
                assert e in changes
                if len(changes)==2:
                    changes.remove(e)
                    z=changes[0]
                else:
                    assert len(changes)==4
                    z=(e-1 if not c[corners[e]] else e+1)%4
                x,y,e=x+step[z][0],y+step[z][1],(z+2)%4
                if x<0: break
                assert x<w or k+1==w
            if x<0: continue
            signs+=s
            black=tuple(sorted({f for f in visits if (sum(f)+parity)%2==0}))
            stats[0]+=1
            stats[1]+=len(visits)>len(set(visits))
            assert 4*len(black)>=w and 2*len(black)<=w and len(trace)<=w+2*len(black)
            leaf=tuple(trace)
            if leaf in groups[row,s]:
                assert groups[row,s][leaf]==(black,tuple(visits))
                continue
            groups[row,s][leaf]=(black,tuple(visits))
            high={v for f in visits for v in faces[f] if 0<v[1]<h and c[v]}
            for flags in product((0,1),repeat=len(black)):
                charged=high.copy()
                for dirty,f in zip(flags,black):
                    if not dirty: charged.difference_update(faces[f])
                assert len(charged)<=3*sum(flags)+w//2+2
                stats[2]+=1
        assert signs==1
    for g in groups.values():
        assert sum(Q(1,4**(len(v[0])+w//2)) for v in g.values())<=1
        for leaf in g:
            assert not any(leaf[:i] in g for i in range(len(leaf)))
    print('strip',w,h,'parity',parity,'colorings',2**len(free),'retained, repeated, dirty checks',stats)

def scalar():
    # exp(32) > (27/10)^32. exp(W/128)/(W+2) increasing.
    W=4096
    assert Q(27,10)**32>4096*100000*(W+2)
    # Normalized log union prefactor bounded by 100000*(W+2)-1.
    # L<4096(W+2), log 2<1, log 4<2, log 9<3.
    assert 1+1+2*4096*(W+2)*(1+2)+2*3+1<100000*(W+2)
    # concrete unknown weight 2^-24 L. entropy <= x log(e*3/x), log(2)<0.7
    # log(3)<1.1, checked by finite exponential sums.
    from math import factorial
    assert sum(Q(7,10)**k/factorial(k) for k in range(12))>2
    assert sum(Q(11,10)**k/factorial(k) for k in range(12))>3
    x=Q(1,2**24)
    assert 3*4096*(W+2)*x*(1+Q(11,10)+24*Q(7,10))<Q(W,32)-Q(7,10)
    print('rational endpoint comparisons PASS')

if __name__=='__main__':
    print('Python',python_version())
    scalar()
    for w,h in [(4,4),(6,3)]:
        for parity in (0,1): topology(w,h,parity)
