"""Exact finite checks. Run python3 -B checks.py; no third-party dependencies."""
import sys
from fractions import Fraction as Q
from math import comb, factorial as fac

print("Python", sys.version.split()[0], "integer and rational arithmetic, no RNG")

def multiply(a,b):
    z = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j] += x*y
    return z

def bernstein(k,j):
    return [0]*j+[comb(k,j)*(-1)**i*comb(k-j,i) for i in range(k-j+1)]

def at_zero(d,p):
    # Apply the differential factors as a bidiagonal operator in the monomial basis.
    for shift in [0,-d]+[i*(d-1-i) for i in range(1,d-1)]:
        r=[(j*(j+d-1)+shift)*x for j,x in enumerate(p)]
        for j,x in enumerate(p[1:],1):
            r[j-1] -= j*j*x
        p=r
    return Q(p[0],fac(d-1)*fac(d-2))

def legendre(n):
    return [comb(n,j)*comb(n+j,j)*(-1)**j for j in range(n+1)]

def integrated(p):
    return sum(Q(x,i+1) for i,x in enumerate(p))

def inner(a,b):
    return integrated(multiply(a,b))

def fields(p):
    # Integrals against s log s and (1-s) log(1-s).
    H=[Q(0)]
    for i in range(1,len(p)+2):
        H.append(H[-1]+Q(1,i))
    return (-sum(Q(x,(i+2)**2) for i,x in enumerate(p)),
            sum(Q(x,(i+1)*(i+2))*(1-H[i+2]) for i,x in enumerate(p)))

ng=0
for d in range(2,13):
    for k in range(2,31):
        vals=[at_zero(d,bernstein(k,j)) for j in range(k+1)]
        for j,val in enumerate(vals):
            target=0 if j>d else (-1)**j*d*d*(d-1)*comb(k,j)*comb(k+d-2-j,d-j)
            assert val==target
            ng+=1
        assert sum(vals)==0
        assert sum(map(abs,vals))==d*d*(d-1)*sum(2**i*comb(k,i)*comb(d-2,i-2) for i in range(2,min(k,d)+1))
print("projector sector checks",ng,"d=2..12 k=2..30; zero trace and norm OK")

ng=0
for k in range(2,25):
    for n in range(k+2):
        g=legendre(n)
        a=[inner(g,bernstein(k,j)) for j in range(k+1)]
        beta=0 if n>k else Q(fac(k)*fac(k+1),fac(k-n)*fac(k+n+1))
        assert (k+1)*sum(x*x for x in a)==beta/(2*n+1)
        ng+=1
print("Durrmeyer norm identities",ng,"k=2..24 incl. null direction OK")

for d,M in [(2,3),(3,3),(4,3),(5,3),(2,5),(3,5),(4,5)]:
    p=[d-1]
    for _ in range(d-2):
        p=multiply(p,[1,-1])
    root=[1,Q(-4,3)] if M==3 else [1,-4,Q(16,5)]
    for _ in range(2*(d+1)):
        p=multiply(p,root)
    n=len(p)-1+8
    assert n%2==d%2
    p=multiply(p,legendre(n))
    for j in range(8):
        assert integrated([0]*j+p)==0
    left,right=fields(p)
    base=Q(d-1,(n-1)*n*(n+1)*(n+2))
    assert left>=base and right>=0
    k=16
    v=[abs(inner(p,bernstein(k,j))) for j in range(k+1)]
    assert 0<sum(v)**2<=Q(fac(k)*fac(k+1),fac(k-8)*fac(k+9))*inner(p,p)
    print(f"d={d} M={M} n={n} exact through 7, k=16 nonzero trace bound OK, field/base {float(left/base):.6f} + {float(right/base):.6f}")
