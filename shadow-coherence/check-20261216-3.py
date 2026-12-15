"""Exact local checks. Python 3.13 with SymPy 1.14. No optimization flags."""
from math import comb
from sympy import Matrix, I, Rational as R, eye, zeros, trace, symbols, simplify, sqrt
import sympy as sp
import sys

print(sys.version.split()[0], sp.__version__)

def inner(a,b):
    return (a.H*b)[0].expand().simplify()

def unit(v):
    return v / sqrt(inner(v,v))

def multiset(k,n):
    if n==1:
        yield (k,)
    else:
        for start in range(k+1):
            for rest in multiset(k-start,n-1):
                yield (start,*rest)

tests=0
for d in [3,5,7,11,13,17,19]:
    for slope in range(d):
        for phase in range(d):
            exponents=[(slope*i*i+phase*i)%d for i in range(d)]
            # Coefficients of the squared absolute sum by power of a d-th root.
            counts=[0]*d
            for i in exponents:
                for j in exponents:
                    counts[(i-j)%d]+=1
            assert len(set(counts[1:]))==1
            assert counts[0]-counts[1]==(d if slope else d*d if phase==0 else 0)
            tests+=1
print("Prime-basis squared character sums",tests)

d,t= symbols('d t', positive=True, integer=True)
m=d+t-1
p=t/m
p2=t*(t-1)/(m*(m-1))
mean=t-d*p
variance=d*p*(1-p)+d*(d-1)*(p2-p*p)
assert simplify(variance - d*t*(d-1)*(t-1)/(m*m*(m-1)))==0
assert simplify(mean-t*(t-1)/m)==0
comps=0
for n in range(2,9):
    for k in range(1,11):
        data=[k-sum(z>0 for z in c) for c in multiset(k,n)]
        assert len(data)==comb(n+k-1,k)
        mu=R(sum(data),len(data))
        var=R(sum(z*z for z in data),len(data))-mu**2
        assert mu==mean.subs({d:n,t:k})
        assert var==variance.subs({d:n,t:k})
        comps+=len(data)
print("Haar count identities, weak compositions",comps)

# Test (7) via an explicit non-real prefix. Gamma_{ij} uses conjugation in slot i.
from math import factorial
z=symbols('z0:4')
def poly_inner(f,g):
    A=sp.Poly(f,*z).as_dict()
    B=sp.Poly(g,*z).as_dict()
    result=0
    for a,v in A.items():
        y=sp.conjugate(v)*B.get(a,0)
        for r in a:
            y*=factorial(r)
        result+=y
    return simplify(result)

f=sp.sympify(1)
for factor in [z[0]+I*z[3],3*z[1]-z[2]*I,z[2]**2+2*I*z[1]*z[0],2*z[2]+z[0]-z[3]]:
    f=(f*factor).expand()
    norm=poly_inner(f,f)
    G=Matrix(4,4,lambda i,j:poly_inner(f.diff(z[i]),f.diff(z[j]))/norm)
    cov=Matrix(4,4,lambda i,j:poly_inner(z[j]*f,z[i]*f)/norm)
    assert cov==eye(4)+G
    assert trace(G)==sp.Poly(f,*z).total_degree()
print("Posterior covariance identities including a joint factor",4)

# Explicit nearly orthogonal columns with imaginary off-diagonal entries.
delta=R(1,1024)
assert 14*delta/(1-7*delta)<R(1,32)
assert 32*R(8,9)**3>6
n=4
V=eye(n)
seq=[unit(V[:,0])]
for j in range(1,n):
    a=2**17
    h=(a*a-1)*V[:,j]+(2*a)*I**j*V[:,j-1]
    seq.append(unit(h))
steps=0
for sign in (-1,1):
    tau=0
    X=seq[0]
    for v in seq[1:]:
        r=X.cols
        G=X.H*X
        B=delta*eye(r)+sign*(G-eye(r))+tau*eye(r)
        A=B.inv()
        g=X.H*v
        test=inner(g,A*g)
        assert 0<=test<=delta/128
        h=simplify(16/delta*inner(g,A**3*g)/trace(A**3))
        H=(B+h*eye(r)).inv()
        c=simplify(1/(delta+tau+h-inner(g,H*g)))
        assert 0<c<=2/delta
        b=(-sign*H*g).col_join(Matrix([1]))
        update=sp.diag(H,0)+c*b*b.H
        X=X.row_join(v)
        tau+=h
        target=(delta+tau)*eye(r+1)+sign*(X.H*X-eye(r+1))
        assert (update*target-eye(r+1)).applyfunc(simplify)==zeros(r+1)
        assert simplify(trace(update**2)-trace(A**2))<=8/delta**2
        assert tau<delta
        steps+=1
print("Complex two-sign barrier insertions",steps)


# Weighted extension. Count collisions in a fixed decomposition by summing
# the grouped Dirichlet-multinomial weights over every small count vector.
from math import prod
groups=0
for dims in [(1,2),(2,3,1),(1,1,3,2),(3,1,2,3,1)]:
    n=sum(dims)
    for N in range(1,10):
        data=list(multiset(N,len(dims)))
        pm=[R(prod(comb(s+r-1,s) for s,r in zip(a,dims)),comb(N+n-1,N)) for a in data]
        assert sum(pm)==1
        for k in range(1,N+1):
            for i,r in enumerate(dims):
                left=sum(x*comb(a[i],k) for x,a in zip(pm,data))
                right=comb(N,k)*R(comb(r+k-1,k),comb(n+k-1,k))
                assert left==right
                groups+=1
print("Reserved sector factorial moments",groups)
for sign in (-1,1):
    X=seq[0].row_join(eye(4)[:,1])
    Sinv=sp.diag(R(1,5),R(1,3))
    A=Sinv.inv()/delta
    v=seq[2]
    g=X.H*v
    assert inner(g,A*g)<delta/128
    h=simplify(16/delta*inner(g,A**3*g)/trace(A**3))
    H=(Sinv*delta+h*eye(2)).inv()
    c=simplify(1/(delta+h-inner(g,H*g)))
    b=(-sign*H*g).col_join(Matrix([1]))
    update=sp.diag(H,0)+c*b*b.H
    X=X.row_join(v)
    target=delta*sp.diag(Sinv,1)+sign*(X.H*X-eye(3))+h*eye(3)
    assert (update*target-eye(3)).applyfunc(simplify)==zeros(3)
    assert simplify(trace(update**2)-trace(A**2))<=8/delta**2
    assert h<delta/5
print("Weighted barrier insertions",2)
print("All finite checks passed")
