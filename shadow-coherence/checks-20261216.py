"""Exact finite tests of single-message deletion, including unreachable histories."""
import sys
from math import comb, factorial
import sympy as sp

print(sys.version.split()[0], sp.__version__)
x,y=sp.symbols("x y")
def norm(p):
    return sum(sp.expand(c*sp.conjugate(c))*factorial(a)*factorial(b)
               for (a,b),c in sp.Poly(p,x,y).terms())
def gamma(p):
    v = [sp.Poly(p.diff(z),x,y).as_dict() for z in [x,y]]
    return sp.Matrix(2,2,lambda i,j:sum(sp.conjugate(c)*v[j].get((a,b),0)*factorial(a)*factorial(b)
                for (a,b),c in v[i].items())/norm(p))
# Overall covariance scale cancels in every ratio. Use diag(4,1).
def Z(t): return factorial(t)*sum(4**j for j in range(t+1))
slots=(1,2,1,1)
t=sum(slots)
def ray(s,h,r):
    u,v,w= (2*x,y,sp.Integer(1)) if sum(h)%2==0 else (2*x+sp.I*y,2*x-sp.I*y,sp.Rational(1,2))
    return (u**r*v**(s-r)).expand(), w**s * comb(s,r)
def bit(h,r): return (r+int(len(h)>1 and h[-2]))%2
def records(missing):
    def step(j,h,polys,weights):
        if j==len(slots):
            yield h,polys,weights
            return
        if j==missing:
            for m in [0,1]:
                yield from step(j+1,h+[m],polys+[sp.Integer(1)],weights/2)
        else:
            for r in range(slots[j]+1):
                p,w=ray(slots[j],h,r)
                yield from step(j+1,h+[bit(h,r)],polys+[p],weights*w)
    return list(step(0,[],[],sp.Integer(1)))
full=records(-1)
assert sum(w*norm(sp.prod(p)) for h,p,w in full)==Z(t)
print('full leaf count',len(full))
for j,s in enumerate(slots):
    lhs=rhs=exact=wrong=0
    for h,ps,w in full:
        a=ps[j]
        b=sp.prod(ps[:j]+ps[j+1:])
        g=gamma(b)
        f=1+sp.trace(gamma(a)*g*g)
        lhs+=w*norm(a)*norm(b)*f/Z(t)
    deleted=records(j)
    assert sum(w*norm(sp.prod(ps)) for h,ps,w in deleted)==Z(t-s)
    for h,ps,w in deleted:
        b=sp.prod(ps)
        g=gamma(b)
        for r in range(s+1):
            a,wa=ray(s,h[:j],r)
            f=1+sp.trace(gamma(a)*g*g)
            wt=w*norm(b)/Z(t-s)*wa*norm(a)/Z(s)*f*sp.Rational(Z(t-s)*Z(s),Z(t))
            rhs+=2*wt
            exact+=2*wt*int(bit(h[:j],r)==h[j])
            wrong+=wt
    assert sp.simplify(lhs-exact)==0 and lhs<=rhs
    print('slot',j+1,'exact',lhs,'domination',rhs,'independent replacement bias',lhs-wrong)
# Pointwise domination by twice a reference mixture of the two frames.
u,v=sp.Rational(3,5),sp.Rational(4,5)*sp.I
for s in (1,2):
    means=[]
    for h in ([0],[1]):
        a=sp.zeros(2)
        mass=0
        for r in range(s+1):
            p,w=ray(s,h,r)
            z=p.subs({x:u/2,y:v})
            prob=sp.expand(w*z*sp.conjugate(z))
            a+=prob*gamma(p)
            mass+=prob
        assert mass==1
        means.append(a)
    for a in means:
        assert (sum(means,sp.zeros(2))-a).is_positive_semidefinite
print('frame domination holds for both sizes')

# Exact stopped affinity on a feedback path. The same two input labels h=0,1
# have opposite response probabilities depending on the past. Both rare
# and common messages occur; arbitrarily high ratios are not ruled out.
from itertools import product
lhs=rhs=stopped_mean=pcross=pcross_true=0
def truebit(z,h):
    a=sp.Rational(9,10) if z==(sum(h)%2) else sp.Rational(1,10)
    return a if len(h)%2==0 else a**2
for z in [0,1]:
    for hist in product([0,1],repeat=6):
        ref=tru=sp.Rational(1,2)
        L=sp.Integer(1)
        cost=0
        for step,b in enumerate(hist):
            h=hist[:step]
            p=truebit(z,h)
            q=(truebit(0,h)+truebit(1,h))/2
            ph=p if b==1 else 1-p
            qh=q if b==1 else 1-q
            ref*=qh
            tru*=ph
            if L<=2:
                cost+=sp.sqrt(L)*((sp.sqrt(p)-sp.sqrt(q))**2+
                             (sp.sqrt(1-p)-sp.sqrt(1-q))**2)
                L*=ph/qh
        lhs+=ref*(sp.sqrt(L)-1)**2
        rhs+=ref*cost
        stopped_mean+=ref*L
        if L>2:
            pcross+=ref*L
            pcross_true+=tru
assert sp.expand(lhs-rhs)==0 and stopped_mean==1 and pcross==pcross_true
print("Hellinger stopped identity",sp.expand(lhs-rhs),"true crossing probability",pcross)
