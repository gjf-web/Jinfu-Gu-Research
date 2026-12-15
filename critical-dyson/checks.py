"""Finite algebra and quadrature checks for two fluctuation scales. Single-thread BLAS."""
from itertools import combinations
import math
import sys
import numpy as np
import scipy
from scipy.integrate import quad
seed = 470215
print(sys.version.split()[0], np.__version__, scipy.__version__, seed)
rng = np.random.default_rng(seed)

def fourth():
    # Enumerate a projection DPP and compare its contracted cumulant with (5).
    from itertools import product, permutations
    m, n, d = 11, 5, 4
    Q = np.linalg.qr(rng.normal(size=(m,n)))[0]
    K = Q @ Q.T
    v = rng.normal(size=(m,d))
    p, yy = [], []
    for s in combinations(range(m), n):
        p.append(np.linalg.det(Q[list(s)])**2)
        yy.append(v[list(s)].sum(0))
    p, yy = np.array(p), np.array(yy)
    Y = yy - p @ yy
    S = Y.T @ (p[:,None]*Y)
    norm2 = (Y**2).sum(1)
    lhs = p @ (norm2-p@norm2)**2 - 2*np.trace(S@S)
    gram = v@v.T
    rhs = 0.
    for j in range(1,5):
        for cuts in combinations((1,2,3),j-1):
            groups = np.split(np.arange(4), cuts)
            block = np.repeat(np.arange(j),list(map(len,groups)))
            coeff = (-1)**(j-1)/j/math.prod(math.factorial(len(q)) for q in groups)
            # Each contraction of tensor coordinates replaces two multipliers by a Gram entry.
            idx = np.array(list(product(range(m),repeat=j)))
            trace_weight = np.prod(K[idx,np.roll(idx,1,axis=1)],axis=1)
            for perm in permutations(range(4)):
                order = np.argsort(perm)
                a,b,c,d0 = block[order]
                rhs += coeff*(trace_weight @ (gram[idx[:,a],idx[:,b]]*gram[idx[:,c],idx[:,d0]]))
    print("DPP total mass, LHS, contracted fourth cumulant, residual",p.sum(),lhs,rhs,abs(lhs-rhs))
    assert abs(p.sum()-1)<1e-12 and abs(lhs-rhs)<1e-10

rho = 8/(3*math.pi**2)
def predicted(a):
    # Gaussian f, E=0. Integrate the clipped squared semicircle analytically over space.
    def kernel(k):
        c = abs(k)/(2*math.pi*a)
        x = 2*math.sqrt(max(0, 1-(math.pi*c)**2))
        return math.exp(-k*k)*(1+2*(x*c*c-(4*x-x**3/3)/(4*math.pi**2))/rho)
    return 2*quad(kernel,0,10,points=[2*a],epsabs=1e-12,epsrel=1e-12)[0]

def grid(n, a, den):
    dx = 1/(n*den)
    x = np.arange(-4*n*den,4*n*den+1)*dx
    A = [np.exp(-n*x*x/4)*(n/(2*np.pi))**.25]
    for j in range(n-1):
        A.append((np.sqrt(n)*x*A[-1]-(np.sqrt(j)*A[-2] if j else 0))/np.sqrt(j+1))
    Q = np.stack(A,axis=1)*np.sqrt(dx)
    orth = np.max(abs(Q.T@Q-np.eye(n)))
    assert orth<1e-12
    K = Q@Q.T
    diag = K.diagonal()
    V = np.diag(diag)-K**2
    F = np.exp(-0.5*((x[:,None]+x[None,:])*(n/a))**2)
    VF = V@F
    h = F@diag
    T = n*rho*a
    return np.array([np.sum(VF*VF.T)/T, 2*(h@(V@h))/T])

def dyson():
    err=0.
    for n in (2,4,8,16,32,64):
        for _ in range(20):
            x = np.sort(rng.normal(size=n))
            z = rng.normal()+1j*rng.uniform(.3,1.6)
            T = rng.uniform(1,32)
            q = 1/(x-z)
            diff = x[:,None]-x[None,:]
            np.fill_diagonal(diff,np.inf)
            direct = (-q**2@(1/diff).sum(1)+(q**3).sum())/T**2
            pde = q.sum()*(q**2).sum()/T**2
            err = max(err,abs(direct-pde)/(1+abs(pde)))
    assert err<2e-10
    print("max relative Itô residual (denominator 1+absolute value)",err)

def noise():
    # Integrate a smoothed single upper-half-plane test against its conjugate.
    for t in (.1,1.,5.):
        eta=.73
        c=quad(lambda s: quad(lambda x: (x*x+(eta+np.pi*s)**2)**(-2),-np.inf,np.inf,
                               epsabs=1e-12,epsrel=1e-12)[0],0,t,epsabs=1e-12,epsrel=1e-12)[0]
        answer=(eta**(-2)-(eta+np.pi*t)**(-2))/4
        print("white noise time, covariance, residual",t,c,abs(c-answer))
        assert abs(c-answer)<1e-11
fourth()
dyson()
noise()
for a in (.65,1.4):
    print("a, Gaussian limiting variance",a,predicted(a))
    for n in (12,24,48,96):
        q = grid(n,a,2)
        # The narrow Gaussian requires extra points with smaller a.
        q2 = grid(n,a,3)
        print("N, doubly centered, single-list sum, mesh discrepancy",n,*q2,max(abs(q-q2)))
        assert max(abs(q-q2))<1e-6
