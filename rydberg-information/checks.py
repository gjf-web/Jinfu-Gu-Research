"""PXP Choi certificate. Python 3.13, NumPy, SciPy. Keep assertions enabled.
All decisions and all arithmetic on amplitudes, matrices and intervals are integer or rational."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial,comb
import numpy as np
from scipy.sparse import csr_matrix
if not __debug__:
    raise RuntimeError("assertions required")
n=25
c=12
S=2**50
def basis(n):
    b=np.array([0,1],dtype=np.int64)
    for j in range(1,n):
        b=np.concatenate([b,b[b<(1<<(j-1))]+(1<<j)])
    return b
b=basis(n)
d=len(b)
assert d==196418 and d<444**2 and np.all(np.diff(b)>0) and not np.any(b&(b>>1))
u=[];v=[]
for i in range(n):
    x=np.flatnonzero((b>>i)&1)
    y=np.searchsorted(b,b[x]-(1<<i))
    assert np.all(b[x]-b[y]==1<<i)
    u.append(x);v.append(y)
one,zero=u[c],v[c]                    # matched environments for the coherence
allzero=np.flatnonzero(1-((b>>c)&1))
u=np.concatenate(u);v=np.concatenate(v)
A=csr_matrix((np.ones(len(u),dtype=np.int64),(u,v)),shape=(d,d))
A=A-A.T
assert A.dtype==np.int64 and np.max(np.diff(A.indptr))<=n
assert A.nnz==2*len(u) and np.all(abs(A.data)==1)
del u,v
print("dimension",d,"signed hops",A.nnz,flush=True)
neel=sum(1<<j for j in range(0,n,2))
z=np.zeros((d,2),dtype=np.int64)
for j in range(2):
    ii=int(np.searchsorted(b,neel^(j<<c)))
    assert b[ii]==neel^(j<<c)
    z[ii,j]=S
# The componentwise pre-multiplication bounds guarantee no signed overflow.
# For dot products split each argument at 2^20, and check the two squared norms.
def split(x):
    hi=x>>20
    lo=x-(hi<<20)
    # Cauchy bounds each dot by (2.1*2^30)^2. See proof in the article.
    return [lo,hi]
def inner(x,y):
    return sum(int(np.dot(a,b))<<(20*(i+j)) for i,a in enumerate(x) for j,b in enumerate(y))
def norm2(x):
    a=split(x)
    return inner(a,a)
def step(x,t,p,allterms=False):
    a,b=t.numerator,t.denominator
    rho=n*t/2
    assert a<=7 and rho<=Q(35,8) and 7*n*17*S<2**63 and 100*S<2**63
    assert max(rho**k/factorial(k) for k in range(p+1))<16
    v=x
    if allterms:out=[v]
    else:out=v.copy()
    for j in range(1,p+1):
        assert -17*S<=v.min() and v.max()<=17*S
        v=(a*(A@v))//(2*b*j)
        assert v.dtype==np.int64
        if allterms:out.append(v)
        else:
            assert -90*S<=out.min() and out.max()<=90*S
            out+=v
    return out
def err(t,p):
    rho=n*t/2
    return Q(444*p*81,S)+Q(100001,100000)*rho**(p+1)/factorial(p+1)
assert 25*err(Q(7,20),25)+max(err(Q(1,50),7),err(Q(3,20),16))<Q(3,10**8)
def polygram(x,t,p):
    vectors=step(x,t,p,True)
    for j,R in enumerate(vectors):
        assert (n*t/2)**j/factorial(j)<2
        for k in range(2):
            assert norm2(np.ascontiguousarray(R[:,k]))*100<441*S*S
    entries=[[None]*4 for j in range(4)]
    for aa,bb,ii,jj in [(0,0,one,one),(0,1,one,zero),(1,1,allzero,allzero)]:
        V=[[split(r[ii,k]) for r in vectors] for k in range(2)]
        W=V if aa==bb else [[split(r[jj,k]) for r in vectors] for k in range(2)]
        for i,j in [(0,0),(0,1),(1,0),(1,1)]:
            coeff=[0]*(2*p+1)
            for l,y in enumerate(V[i]):
                for m,z in enumerate(W[j]):
                    coeff[l+m]+=inner(y,z)
            entries[2*aa+i][2*bb+j]=entries[2*bb+j][2*aa+i]=coeff
    return entries
def add(*polys):
    o=[0]*max(map(len,polys))
    for a in polys:
        for j,x in enumerate(a):o[j]+=x
    return o
def mul(a,b):
    o=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):o[i+j]+=x*y
    return o
def sc(a,c):return [x*c for x in a]
def sq(a):return mul(a,a)
def det(M):
    r=len(M)
    o=[0]
    for pi in permutations(range(r)):
        a=[1]
        for i in range(r):a=mul(a,M[i][pi[i]])
        sign=(-1)**sum(pi[i]>pi[j] for i in range(r) for j in range(i+1,r))
        o=add(o,sc(a,sign))
    return o
def certify(a):
    # Transform to Bernstein on [-1,1] using binomial coefficients.
    m=len(a)-1
    h=factorial(m)
    w=[sum(a[k]*(h//comb(m,k))*sum((-1)**(k-i)*comb(j,i)*comb(m-j,k-i)
                for i in range(k+1)) for k in range(m+1)) for j in range(m+1)]
    assert min(w)>0
def tail(t):return 2*(t/2)**13/factorial(13)*t**4/(14*15*16*17)
U=2*S*S
def collapse(R):
    assert tail(Q(492,100))<Q(4,10**7)
    # Lower bound on the smallest partial-transpose eigenvalue.
    M=[[add(sc(R[(i//2)*2+j%2][(j//2)*2+i%2],10**6),[-4*U*(i==j)]) for j in range(4)] for i in range(4)]
    for l in range(1,5):
        certify(det(M[:l]))
    # Half trace distance of the actual binary outputs.
    Y=[add(R[i][j],sc(R[i+1][j+1],-1)) for i in [0,2] for j in [0,2]]
    certify(add([(21*U)**2],sc(add(*map(sq,Y)),-2*100**2)))
    print('collapse: all shifted leading minors positive, trace distance below .21 on polynomial',flush=True)
def revival(R):
    assert tail(Q(89,10))<Q(95,10000)
    v=[3,-1,1,3]
    F=add(*(sc(R[i][j],v[i]*v[j]) for i in range(4) for j in range(4)))
    certify(add(sc(F,100),[-61*20*U]))
    B=[add(R[i][j],R[i+1][j+1]) for i in [0,2] for j in [0,2]]
    db=add(*map(sq,B))
    dj=add(*(sq(x) for row in R for x in row))
    certify(add(sc(db,100),sc(dj,-100),[-4*U*U]))
    guess=add(R[0][0],R[3][3])
    certify(add(sc(guess,100),[-81*U]))
    print('revival: Bell fraction > .61, purity difference > .04, guessing > .81 on polynomial',flush=True)
for k in range(1,26):
    z=step(z,Q(7,20),25)
    if k==14:collapse(polygram(z,Q(1,50),7))
    if k==25:revival(polygram(z,Q(3,20),16))
print('PASS two windows [4.88,4.92] and [8.6,8.9], finite certificate with tail budgets')

# Bell-diagonal recurrence followed by hashing.
dist=[Q(3,5)]+[Q(2,15)]*3
Y=Q(1)
for _ in range(5):
    a,b,c,d=sorted(dist,reverse=True)
    p=(a+d)**2+(b+c)**2
    dist=[t/p for t in (a*a+d*d,2*a*d,b*b+c*c,2*b*c)]
    assert sum(dist)==1
    Y*=p/2
ref=[9336,404,185,75]
upper=[992,46296,57564,70589]
assert sum(ref)==10000
assert all(x**10000*2**m>=10000**10000 for x,m in zip(ref,upper))
assert sum(p*m for p,m in zip(dist,upper))<4400
assert Y>Q(358,100000) and Q(358,100000)*Q(56,100)>Q(2,1000)
assert 5**500 < 2**365 * 4**400
print('PASS five-round yield > .00358, entropy < .44, two-way rate > .002')
