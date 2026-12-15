"""Prime-dimensional weighted elimination and small independent tests.
Python >= 3.10, standard library. Run python3 checks.py with assertions.
Site order is 0,...,m-1. For the tests each measurement is (variable,axis).
"""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")

def insert(basis,row,expiry,d):
    # Coefficients followed by any number of augmented columns.
    z=tuple(v%d for v in row)
    for i,item in enumerate(basis):
        if not z[i]:
            continue
        if item is None or expiry>item[0]:
            scale=pow(z[i],-1,d)
            basis[i]=(expiry,tuple(t*scale%d for t in z))
            if item is None:
                return None
            expiry,z=item
        v=basis[i][1]
        z=tuple((a-z[i]*b)%d for a,b in zip(z,v))
    return z[len(basis):]

def form(row,x,d):
    return sum(a*b for a,b in zip(row,x))%d

def solution(basis,d):
    n=len(basis)
    x=[0]*n
    for j in reversed(range(n)):
        if basis[j] is not None:
            z=basis[j][1]
            x[j]=(z[n]-form(z,x,d))%d
    return x

def pairing(q,p,d):
    return (q[1]*p[0]-q[0]*p[1])%d

def embedded(i,p,n):
    return [p[l%2] if l//2==i else 0 for l in range(2*n)]

def dynamic(G,I,M,d):
    n,m=len(G),len(M)
    free=[i for i in range(n) if i not in I]
    D=len(free)
    rows=[v for i in range(n) for v in
          ([int(i==j) for j in free],[G[i][j]%d for j in free])]
    def cmd(i,a):
        return [pairing(a,(x,y),d) for x,y in zip(*rows[2*i:2*i+2])]
    fixed=[i for i in range(m) if not M[i][0]]
    variable=[i for i in range(m) if M[i][0]]
    b=[None]*D
    for i in fixed:
        if insert(b,cmd(i,M[i][1]),m,d) is not None:
            return None
    # Solve simultaneously for isolated axes on all variable sites.
    aug=[embedded(i,M[i][1],n) for i in fixed+variable]
    b=[None]*(D+len(fixed))
    possible=[True]*len(variable)
    for j,row in enumerate(rows):
        tail=insert(b,row+[v[j] for v in aug],m,d)
        if tail is not None:
            possible=[a and not t for a,t in zip(possible,tail)]
    assert all(z is not None for z in b)
    expiry={}
    for h,i in enumerate(variable):
        if not possible[h]:
            expiry[i]=m
            continue
        x=solution([(m,z[:len(b)]+(z[len(b)+h],)) for _,z in b],d)
        expiry[i]=max((j for j,t in zip(fixed,x[D:]) if t),default=-1)
    b=[None]*D
    out=[]
    for j,(var,p) in enumerate(M):
        b=[a if a and a[0]>j else None for a in b]
        constraints=list(zip(rows[2*j:2*j+2],p)) if var else [(cmd(j,p),-1)]
        c=b.copy()
        for z,u in constraints:
            if any(insert(c,z+[u],m,d) or ()):
                return None
        x=solution(c,d)
        out.append(tuple(form(z,x,d) for z in rows[2*j+2:]))
        end=expiry[j] if var else m
        if end>j+1:
            for z,_ in constraints:
                insert(b,z+[0],end,d)
    return out

def grid(G,I,M,d):
    # Brute force physical stabilizers, no isolation tests or row elimination.
    labels=[]
    for x in product(range(d),repeat=len(G)):
        if any(x[i] for i in I):
            continue
        labels.append(list(zip(x,[form(row,x,d) for row in G])))
    common=[]
    axes=[]
    for j,(var,p) in enumerate(M):
        axes.append([q for q in product(range(d),repeat=2) if pairing(q,p,d)==d-1]
                    if var else [p])
        feasible=None
        for Q in product(*axes):
            A={tuple(c for w in s[j+1:] for c in w) for s in labels
               if pairing(Q[-1],s[j],d)==d-1 and all(
                   pairing(Q[i],s[i],d)==0 for i in range(j))}
            feasible=A if feasible is None else feasible.intersection(A)
            if not feasible:
                return None
        common.append(feasible)
    return common

def cross(d,G,I,M):
    R=dynamic(G,I,M,d)
    A=grid(G,I,M,d)
    assert (R is None)==(A is None),(d,G,I,M)
    if R is not None:
        assert all(x in Y for x,Y in zip(R,A))
    return R is not None

def orders():
    R=Random(480315)
    G=[[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]]
    X,Z=(1,0),(0,1)
    for d in (2,3,5):
        assert cross(d,G,{0},[(1,Z),(1,X),(0,X)])
        yes=0
        for _ in range(180):
            n=R.randint(2,4 if d==5 else 5)
            G0=[[0]*n for i in range(n)]
            for i,j in combinations(range(n),2):
                G0[i][j]=G0[j][i]=R.randrange(d)
            W=list(product(range(d),repeat=2))[1:]
            U=[(R.randrange(2),R.choice(W)) for i in range(R.randint(1,n))]
            I={i for i in range(n) if R.randrange(4)==0}
            yes+=cross(d,G0,I,U)
        print("prime",d,"random comparisons",180,"feasible",yes,"plus logical shadow")

def budget(C):
    # Three outcomes, six triples, k=2. Enumerate all absolute X components
    # on triple outputs with total support <=4. Optimize each common offset
    # at the element outputs by a mode. No zero-outcome convention.
    assert all(sum(i in S for S in C)==3 for i in range(6))
    cover=any(set(a).isdisjoint(b) for a,b in combinations(C,2))
    total=good=0
    for k in range(5):
        for active in combinations(range(18),k):
            for values in product((1,2),repeat=k):
                total+=1
                y=[list(range(3)) for _ in range(6)]
                for h,a in zip(active,values):
                    j,r=divmod(h,3)
                    for i in C[j]:
                        y[i][r]=(y[i][r]-a)%3
                cost=k+sum(3-max(u.count(t) for t in range(3)) for u in y)
                if cost<=4:
                    good+=1
                    ones=[C[h//3] for h,a in zip(active,values) if a==1]
                    assert all(sum(i in S for S in ones)==1 for i in range(6))
    assert bool(good)==cover
    print("cover",cover,"assignments",total,"meet budget",good)

if __name__=="__main__":
    orders()
    budget([(i,(i+1)%6,(i+2)%6) for i in range(6)])
    budget([(0,1,2),(0,1,3),(0,4,5),(1,4,5),(2,3,4),(2,3,5)])
    print("PASS. Complexity bounds and arbitrary phase rigidity are analytic.")
