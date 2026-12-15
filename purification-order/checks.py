"""Finite and symbolic diagnostics for optimal purification trees. Python 3.13, SymPy 1.14."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from sympy import symbols, cancel, expand, sqrt, simplify
from math import prod
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")

def B(x,y):
    return (x+y+4*x*y)/(3*(1+x*y))

def Q(x):
    return B(x,x)

def C(x,y):
    return max(x,y,B(x,y))

a,b,c,d,s,t,i,j,u,v=symbols('a b c d s t i j u v')
A=1+s
R=1+(1+i)*s
G=1+t
H=1+(1+j)*t
L=(A+R+4)*(G+H+4)*(A*R*G*H+1)-3*(A*G+R*H+4)*(A*R+1)*(G*H+1)
coefs={(1,1):56+28*(i+j)+8*i*j,
       (2,1):44+44*i+22*j+16*i*j+2*i**2*(1-j),
       (3,1):4+6*i+2*j+2*i**2*(1-j),
       (3,2):2+2*j-j**2+3*i*(1-j**2)+i**2*(1-2*j-2*j**2),
       (2,2):34+34*(i+j)+28*i*j+i**2+j**2-2*i*j*(i+j+i*j),
       (3,3):-(2+3*(i+j)+i**2+j**2+6*i*j+3*i*j*(i+j)+2*i**2*j**2)}
for (m,n),z in list(coefs.items()):
    coefs[n,m]=z.xreplace({i:j,j:i})
assert expand(L-sum(s**m*t**n*z for (m,n),z in coefs.items()))==0
assert cancel(B(1/a,1/b)-(a+b+4)/(3*(1+a*b)))==0
assert cancel(B(a,2*a/(1+4*a-3*a*a))-a)==0
def numerator(expr):
    return cancel(expr).as_numer_denom()[0]
T=19*a*b*b*c+4*a*b*b+8*a*b*c+4*a*b+a*c+4*b*b*c+b*b+4*b*c+3
es=[sum(prod(k) for k in combinations((a,b,c,d),r)) for r in range(1,5)]
J=21*es[3]+5*es[2]+es[1]+es[0]-3
assert expand(numerator(B(B(a,b),c)-B(a,B(b,c)))-2*(c-a)*T)==0
assert expand(numerator(B(B(a,b),B(c,d))-B(B(a,d),B(b,c)))+8*(a-c)*(b-d)*J)==0
assert expand(J.subs({k:F(1,3) for k in (a,b,c,d)}))==0
assert cancel(3*(1+a*a)*(1+(a-u)*(a+v))*(Q(a)-B(a-u,a+v))-((1+4*a-a*a)*(u-v)+(4-2*a)*u*v))==0
assert cancel((Q(a)-B(a-u,a))/(B(a,a+v)-Q(a))-u*(1+a*a+a*v)/(v*(1+a*a-a*u)))==0
assert simplify(4*a*a+6*a-9).subs(a,3*(sqrt(5)-1)/4).expand()==0
print("Symbolic product, rotation, recombination, corner and noise identities passed")
grid=[F(0),F(1,4),F(1,3),F(3,5),F(4,5),F(9,10),F(1)]
for x,y,r,h in product(grid,repeat=4):
    assert C(x*r,y*h)<=C(x,y)*C(r,h)
print("Optional recurrence product comparisons",len(grid)**4)
# Dynamic program for arbitrary subtrees on an interval with unequal pools.
# Each link holds a tuple of distinct leaf indices, in canonical order.
@lru_cache(None)
def route(pool):
    candidates=[]
    if len(pool)==1:
        candidates.extend(grid[x] for x in pool[0])
    for b in range(1,len(pool)):
        candidates.append(route(pool[:b])*route(pool[b:]))
    splits=[range(1,2**len(link)-1) for link in pool]
    for masks in product(*splits):
        if not masks[0]&1:
            continue
        def take(positive):
            return tuple(tuple(x for i,x in enumerate(link) if bool(w>>i&1)==positive)
                         for w,link in zip(masks,pool))
        candidates.append(B(route(take(True)),route(take(False))))
    return max(candidates)
links=list(combinations(range(len(grid)),3))
for r,h in product(links,repeat=2):
    assert route((r,h))==route((r,))*route((h,))
print("Two-link unequal-pool dynamic programs",len(links)**2)
for x in [F(167,500),F(1,2),F(4,5),F(999,1000)]:
    values=[None,x]
    for n in range(2,129):
        terms=[B(values[j],values[n-j]) for j in range(1,n//2+1)]
        assert max(terms)==terms[-1] and terms.count(terms[-1])==1
        assert terms[-1]>values[-1]
        values.append(terms[-1])
    assert values[128]>Q(values[63])
print("Unique half splits on four exact families through 128 leaves")
assert B(F(1),F(1,9))==F(7,15)>B(F(1),F(1,3))**2==F(4,9)
for alpha,eta,x in [(F(1),F(4,5),F(1)),(F(19,20),F(1),F(21,25))]:
    y=eta*x*x
    assert alpha*Q(x)<=x and alpha*Q(y)>y
print("Pruning obstruction and two independent attenuation mechanisms passed")
