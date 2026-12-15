"""Finite symbolic checks for 60.md. No stochastic or asymptotic certification."""
import sys, itertools
from functools import lru_cache
from math import comb, factorial
import sympy as sp

if not __debug__:
    raise RuntimeError('assertions required')
print(sys.version.split()[0], sp.__version__)
Q, I, mat = sp.Rational, sp.I, sp.Matrix
w1,w2=sp.symbols("w1 w2")
w=mat([w1,w2])
def test_form(v):
    return sp.expand((v.H*w)[0])
def terms(p):
    return sp.Poly(p,w1,w2).terms()
def ip(p,q):
    coeffs=dict(terms(p))
    return sp.expand(sum(sp.conjugate(coeffs.get((i,j),0))*c*factorial(i)*factorial(j)
                    for (i,j),c in terms(q)))
def cov_ip(H,k,r,s):
    # E_H conjugate(w1^r w2^(k-r)) w1^s w2^(k-s)
    return sp.expand(factorial(r)*factorial(k-r)*sum(
        comb(s,l)*comb(k-s,r-l)*H[0,0]**l*H[0,1]**(s-l)*
        H[1,0]**(r-l)*H[1,1]**(k-s-r+l)
        for l in range(max(0,s+r-k),min(s,r)+1)))
def psd(M):
    assert (M-M.H).applyfunc(sp.expand)==sp.zeros(M.rows)
    for t in range(1,M.rows+1):
        for sub in itertools.combinations(range(M.rows),t):
            assert sp.expand(M.extract(sub,sub).det())>=0
def check4(A,H,B):
    for k in range(4):
        ps=[A*w1**i*w2**(k-i) for i in range(k+1)]
        psd(mat(k+1,k+1,lambda i,j: B*cov_ip(H,k,i,j)-ip(ps[i],ps[j])))

C=sp.diag(Q(8,5),Q(2,5))
n=256
# Two active modes and 127 spectator modes of each eigenvalue.
@lru_cache(None)
def series(i,j,m):
    return sum(comb(n//2+i+k-1,k)*C[0,0]**k*
               comb(n//2+j+m-k-1,m-k)*C[1,1]**(m-k)
               for k in range(m+1))
def moment(p,m):
    return sp.expand(factorial(m)*sum(sp.expand(c*sp.conjugate(c))*factorial(i)*factorial(j)
                       *series(i,j,m) for (i,j),c in terms(p)))
def rayset(h):
    # Unnormalized active rays and weights satisfying sum w vv* = C on these modes.
    phase=I**(sum((i+1)*bit for i,bit in enumerate(h))%4)
    if len(h)==1 and h[0]==0:
        return [(mat([2,0]),Q(2,5)),(mat([0,1]),Q(2,5))]
    return [(mat([2,phase]),Q(1,5)),(mat([2,-phase]),Q(1,5))]

paths=coeffs=0
for history in itertools.product([0,1], repeat=3):
    A=sp.Integer(1)
    H=sp.eye(2);B=sp.Integer(1)
    for j,b in enumerate(history):
        rays=rayset(history[:j])
        assert sum((q*v*v.H for v,q in rays),sp.zeros(2))==C
        # Predictive normalization (3), with spectator contribution counted separately.
        m=3-j
        active=sum(q*moment(A*test_form(v),m) for v,q in rays)
        spec=sum(c*sp.conjugate(c)*factorial(i)*factorial(k)*factorial(m)*
              sum((n//2-1)*C[l,l]*series(i+(l==0),k+(l==1),m) for l in (0,1))
              for (i,k),c in terms(A))
        assert sp.expand(active+spec-moment(A,m+1))==0
        v,_=rays[b]
        h=sp.expand((v.H*H*v)[0])
        H=(H+H*v*v.H*H/h).applyfunc(sp.expand)
        A=sp.expand(A*test_form(v))
        B*=h
    check4(A,H,B)
    E=w1+(1-I)*w2
    F=sp.expand(A*E)
    assert ip(F,F)>=ip(A,A)*ip(E,E)
    u=sum(sp.expand(c*sp.conjugate(c))*factorial(i)*factorial(j)*(C[0,0]*i+C[1,1]*j)
          for (i,j),c in terms(F))/ip(F,F)
    # Noncommuting covariance with a positive test. Exact power sums for (9).
    Y=mat([[1,I],[-I,1]])/128
    R=(H.inv()-Y).inv().applyfunc(sp.expand)
    psd(R-sp.eye(2))
    G=R*C
    det1,det2=sp.expand(sp.trace(G)),sp.expand(G.det())
    a=mat([1,1+I])
    e0=sp.expand((a.H*R*a)[0])
    e1=sp.expand((a.H*R*C*R*a)[0]/e0-det1)
    # Ratio of generating functions with and without the H_Y,E reweighting.
    # For a linear extra factor the exact ratio is
    # det(I-zC) (1+e1 z) / (1-det1 z+det2 z^2)^2.
    den=[1,-2*det1,det1**2+2*det2,-2*det1*det2,det2**2]
    num=[1,e1-sp.trace(C),C.det()-e1*sp.trace(C),e1*C.det()]
    b=[]
    for m in range(1,7):
        assert moment(F,m)>=ip(F,F)*moment(1,m)*(1+u/(n+2*m))**m
        while len(b)<=m:
            k=len(b)
            b.append((num[k] if k<len(num) else 0)-sum(den[j]*b[k-j] for j in range(1,min(k,4)+1)))
            assert b[-1]>=0
        x=Q(m,n)
        psd(R.inv()-x*C)
        rat=(1-x*sp.trace(C)+x*x*C.det())*(1+x*e1)/(1-x*det1+x*x*det2)**2
        exact=sum(b[j]*series(0,0,m-j) for j in range(m+1))/series(0,0,m)
        assert exact<=rat
        coeffs+=1
    paths+=1
print('prefix normalizations',3*paths,'Fock Gram PSD',4*paths,'moment comparisons',coeffs)

# A repeated ray must not be allowed to double the covariance indefinitely.
H=1;bad=0
for j in range(20):
    accept=all(H<=4**i or Q(20,n)**max(0,i-2)>=1 for i in range(8))
    if accept:H*=2
    else:bad+=1
assert H==128 and bad==13
print('repeated ray: accepted',20-bad,'set aside',bad,'final covariance',H)

# Obstruction for an unrestricted quadratic seed on two modes.
A=(w1**2+w2**2)/2
assert ip(A,A)==1 and ip(A*A,A*A)==4
# A more pronounced violation needs >=3 modes: for A=sum(z_i^2)/sqrt(2d)
# E|A|^4 = 2+4/d, but covariance inflation (1+2/d)I gives (1+2/d)^2.
for r in [3,4,8,16]:
    lhs=Q(24*r+16*comb(r,2),4*r*r)
    assert lhs==2+Q(4,r) and lhs>(1+Q(2,r))**2
print('quadratic-seed failure in dimensions 3,4,8,16')
