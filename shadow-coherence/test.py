"""Finite stress tests. Complex Fock integrals are finite coefficient contractions,
not sampling. Gaussian integer cases use exact integers, other arithmetic is float64.
Run OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 test.py.
"""
import sys
from itertools import combinations_with_replacement as comb
from math import factorial, prod
import numpy as np
import scipy
from scipy.linalg import eigh
assert __debug__
seed=601509
rng=np.random.default_rng(seed)
print('Python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__,'seed',seed)
def cn(*dims):
    return rng.standard_normal(dims)+1j*rng.standard_normal(dims)
def weight(a):return prod(factorial(int(j)) for j in a)
def deg(A):return max(map(sum,A))
def add(*args):
    P={}
    for F in args:
        for a,c in F.items():P[a]=P.get(a,0)+c
    return {a:c for a,c in P.items() if c!=0}
def times(A,B):
    F={}
    for a,c in A.items():
        for b,d in B.items():
            v=tuple(i+j for i,j in zip(a,b))
            F[v]=F.get(v,0)+c*d
    return {a:c for a,c in F.items() if c!=0}
def power(A,n):
    F={(0,)*len(next(iter(A))):1}
    for _ in range(n):F=times(F,A)
    return F
def diff(A,i):
    return {a[:i]+(a[i]-1,)+a[i+1:]:a[i]*c for a,c in A.items() if a[i]}
def allmon(d,n):
    for a in comb(range(d),n):
        yield tuple(a.count(j) for j in range(d))
def linear(v,shift=0):
    A={a:x for a,x in zip(allmon(len(v),1),v) if x!=0}
    if shift!=0:A[(0,)*len(v)]=shift
    return A
def norm(A):
    return sum(weight(a)*abs(x)**2 for a,x in A.items())
def exactnorm(A):
    # Gaussian integer coefficients computed exactly using binary64 when all
    # intermediate additions/multiplications remain below 2**53 (bounds below).
    assert all(abs(x)<2**45 and x.real==int(x.real) and x.imag==int(x.imag) for x in A.values())
    return sum(weight(a)*(int(x.real)**2+int(x.imag)**2) for a,x in A.items())
def gamma(P):
    d=len(next(iter(P)))
    rows={a:i for i,a in enumerate(allmon(d,deg(P)-1))}
    R=np.zeros((len(rows),d),complex)
    for j in range(d):
        for a,x in diff(P,j).items():R[rows[a],j]=x*np.sqrt(float(weight(a)))
    G=R.conj().T@R/norm(P)
    assert abs(G.trace()-deg(P))<1e-10
    return G
def ratio(P,c,t):
    ev=np.linalg.eigvalsh(gamma(P))[::-1]
    return max(np.cumsum(ev)/(c*(np.arange(1,len(ev)+1)+t)))
def matrix(dims,sizes,eps,style):
    n=sum(dims); grp=np.repeat(np.arange(len(dims)),dims)
    f=np.repeat(sizes,dims)**.5
    if style=='common':
        W=np.ones((n,n),complex)
    elif style=='anti':
        W=-np.ones((n,n),complex)
    else:
        W=cn(n,n); W=W+W.conj().T
    W[grp[:,None]==grp[None,:]]=0
    W*=eps/np.linalg.norm(W,2)
    G=np.eye(n)+W/f[:,None]/f[None,:]
    V=np.linalg.cholesky(G).conj().T
    error=np.linalg.norm((V.conj().T@V-np.eye(n))*f[:,None]*f[None,:],2)
    assert abs(error-eps)<1e-12 and error<=1/32+1e-14
    return V,error
def makeA(V,dims,sizes,kind):
    d=V.shape[0]
    A={(0,)*d:1}
    offset=0
    for n,s in zip(dims,sizes):
        z=[linear(V[:,j].conjugate()) for j in range(offset,offset+n)]
        offset+=n
        if n==1:
            B=power(z[0],s)
        elif kind=='entangled':
            assert n==s==2
            B=add(power(z[0],2),{a:1j*x for a,x in times(*z).items()},
                  {a:-x for a,x in power(z[1],2).items()})
        else:
            parts=[]
            for a in allmon(n,s):
                P={(0,)*d:complex(cn())}
                for x,m in zip(z,a):P=times(P,power(x,m))
                parts.append(P)
            B=add(*parts)
        A=times(A,B)
    return A
def local_optimum(A,c,t,k):
    # Alternate over all D of the fixed degree and rank-k projectors.
    # Each conditional optimization is exact up to eigensolver error.
    # The returned joint value is only a lower estimate of the maximum.
    d=len(next(iter(A)))
    basis=list(allmon(d,t)); n=deg(A)+t
    rows={a:i for i,a in enumerate(allmon(d,n))}
    sub={a:i for i,a in enumerate(allmon(d,n-1))}
    M=np.zeros((len(rows),len(basis)),complex)
    L=np.zeros((d,len(sub),len(basis)),complex)
    for j,b in enumerate(basis):
        for a,x in times(A,{b:1}).items():
            M[rows[a],j]=x*np.sqrt(float(weight(a)))
            for i,h in enumerate(a):
                if h:
                    r=a[:i]+(h-1,)+a[i+1:]
                    L[i,sub[r],j]=x*h*np.sqrt(float(weight(r)))
    gram=M.conj().T@M
    E=(L.reshape(d*len(sub),-1).conj().T@L.reshape(d*len(sub),-1))
    assert np.linalg.norm(E-n*gram)/np.linalg.norm(gram)<1e-11
    x=cn(len(basis))
    prev=0
    for _ in range(12):
        F=np.moveaxis(L@x,0,-1)
        vals,U=eigh(F.conj().T@F)
        U=U[:,-k:]
        R=(U.T@L.reshape(d,-1)).reshape(k*len(sub),-1)
        vals,W=eigh(R.conj().T@R,gram)
        x=W[:,-1]
        assert vals[-1]+1e-9>=prev
        prev=vals[-1]
    P=times(A,dict(zip(basis,x)))
    got=np.linalg.eigvalsh(gamma(P))[-k:].sum()
    assert got+1e-9>=prev
    return got/(c*(k+t))
print('Column order: frame, degrees, factor type, maximal weighted Gram error, number of products, max KyFan/[c(k+t)]')
best=0
for dims,sizes,kind in [([1]*6,[1]*6,'linear'),([1]*5,[2,1,2,1,2],'powers'),
                        ([2,2],[2,2],'entangled'),([2]*3,[2]*3,'entangled'),
                        ([2,1,2],[2,1,3],'random')]:
    c=max(sizes); d=sum(dims)
    for style in ['common','anti','random']:
        records=[]
        for eps in [0,.5/32,.999999/32]:
            V,error=matrix(dims,sizes,eps,style)
            A=makeA(V,dims,sizes,kind)
            records.append(ratio(A,c,0))
            for t in [1,2,3]:
                # D overlaps the first factor, all factors or a generic direction.
                for v in [V[:,0],V.sum(axis=1),cn(d)]:
                    records.append(ratio(times(A,power(linear(v.conj()),t)),c,t))
                D={a:x for a,x in zip(allmon(d,t),cn(len(list(allmon(d,t)))))}
                records.append(ratio(times(A,D),c,t))
        best=max(best,max(records))
        print(style,sizes,kind,'%.10f'%error,len(records),'%.9f'%max(records))
        if style=='random' and d<=5:
            for t in [1,2]:
                print(' alternating t=',t,'k=1,2:',*[round(local_optimum(A,c,t,k),8) for k in [1,2]])
print('Largest fixed-test ratio',best)
print('Failure without Gram hypothesis, identical columns, c=1, t=1, k=1')
for n in [2,4,8,16,32,64]:
    P=power(linear([1,0]),n+1)
    v=ratio(P,1,1)
    assert abs(v-(n+1)/2)<1e-10
    print(n,'error',n-1,'ratio',v)
print('Translated and nonhomogeneous tests with Gaussian integer coefficients')
def randz():
    z=rng.integers(-2,3,2)
    return complex(int(z[0]),int(z[1]))
def poly(d,s):
    return {a:randz() for n in range(s+1) for a in allmon(d,n)}
def translate(A,z):
    d=len(z);Q=[]
    for a,x in A.items():
        P={(0,)*d:x}
        for i,j in enumerate(a):
            if j:P=times(P,power(linear(np.eye(d,dtype=int)[i].tolist(),z[i]),j))
        Q.append(P)
    return add(*Q)
def marked(A,D):
    d=len(next(iter(A)))
    left=sum(exactnorm(times(diff(A,i),D)) for i in range(d))
    right=deg(A)*exactnorm(times(A,D))
    assert left<=right
    return left/right
# At d<=3 and degrees<=4 and <=3, translates have coefficient 1-norm
# at most 35*3*4**4, 20*3*4**3, so all integer operations fit binary64.
values=[]
for d in [2,3]:
    for s in [1,2,3,4]:
        for _ in range(25):
            z=[randz() for i in range(d)]
            A=poly(d,s); A[(s,)+(0,)*(d-1)]=1+1j
            D=poly(d,3); D[(3,)+(0,)*(d-1)]=1
            values.append(marked(translate(A,z),translate(D,z)))
            values.append(marked(translate(A,z),D))
print('count',len(values),'largest marked ratio',max(values))
A=power(linear([1,0]),4); D=power(linear([0,1],2j),3)
assert marked(A,D)==1
print('Disjoint support equality passed')

# A permutation-symmetric direction reduces the same contraction to integers.
# Orthogonal A=prod_i z_i, common x=sum_i z_i/sqrt(n), N=occupation in x.
# E[(N)_l] = ||partial_x^l A||^2/||A||^2 = l! (n)_l/n^l.
# Gram matrix diag=1, offdiag=1/(32(n-1)) tilts by s^N where
# s=33(n-1)/(32(n-1)-1).  Multiplication by x^t adds t and tilts by
# (N+t)!/N!. Hence new mean = (t+1)*E[s^N C(N+t+1,t+1)]/E[s^N C(N+t,t)]-1.
from math import comb as choose
def moments(n,t):
    # P(s)=sum_l (n)_l ((s-1)/n)^l and E[s^N C(N+t,t)]
    # = [z^t](1+z)^t P(s(1+z)), with common denominator factored out.
    d=32*(n-1)-1
    u=33*(n-1)
    # (s-1)/n=1/d, s/(s-1)=u/n.
    coeff=[choose(t,j)*u**j*n**(t-j) for j in range(t+1)]
    total=0;falling=1
    for l in range(n+1):
        total=d*total+falling*sum(choose(l,j)*coeff[j] for j in range(min(t,l)+1))
        falling*=n-l
    return total  # den d^n * n^t
from fractions import Fraction
def meanfield(n,t):
    return Fraction((t+1)*moments(n,t+1),n*moments(n,t))-1
for n in [2,4,6]:
    V,error=matrix([1]*n,[1]*n,1/32,'common')
    A=makeA(V,[1]*n,[1]*n,'linear')
    x=V.sum(axis=1);x/=np.linalg.norm(x)
    for t in [0,1,2,3]:
        G=gamma(times(A,power(linear(x.conj()),t)))
        val=(x.conj()@G@x).real
        assert abs(val-float(meanfield(n,t)))<1e-10
print('Symmetric threshold test exact integer KyFan lower bounds (c=k=1); n, t, directional occupation/(1+t)')
for n,t in [(6,3),(64,8),(256,12),(1024,16),(4096,24)]:
    val=meanfield(n,t)/(t+1)
    print(n,t,float(val),'>2?',val>2)
print('Iterated limit n then t is 64/31. All tests passed.')
