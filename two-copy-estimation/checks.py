"""Reproduce finite checks for the spin model. Set BLAS/OpenMP threads to one."""
import sys
from math import isqrt, sqrt
from fractions import Fraction as Q
from collections import Counter
import numpy as np
import scipy
from scipy.optimize import root, brentq

print('Python', sys.version.split()[0], 'NumPy', np.__version__, 'SciPy', scipy.__version__)
scale = 10**8

def plateau(n):
    l = 0 if n <= 5 else (1 if n <= 9 else 2)
    q = [(i+1)*(n-i) for i in range(n)]
    d = n+1-2*l
    x = [isqrt(i * scale**2) for i in q[l:n-l]]
    low = Q(sum(x), scale*d)
    high = low + Q(len(x), scale*d)
    assert (not l or low**2>q[l-1]) and high**2<q[l]
    assert int(1000*low)==int(1000*high)
    print(f'n={n:2d}  l={l}  floor(1000r)={int(low*1000)}')
    return tuple(d*r*r+2*sum(q[:l]) for r in (low, high))

table = {n:plateau(n) for n in (*range(1,10),11,12)}
table[0]=(0,0)
def sectors(m):
    counts = Counter({0:1})
    for _ in range(m):
        new = Counter()
        for k, v in counts.items():
            for a in (-3,-1,1,3):
                new[k+a] += v
        counts = new
    ladder = {k:counts[k]-counts[k+2] for k in range(3*m+1) if counts[k]>counts[k+2]}
    assert sum((k+1)*v for k,v in ladder.items())==4**m
    print('ladders', m, ladder)
    return ladder

models = [sectors(m) for m in range(1,6)]
assert models[0]=={3:1} and models[1]=={0:1,2:1,4:1,6:1}
assert models[2]=={1:2,3:4,5:3,7:2,9:1} and 12 in models[3] and 11 in models[4]
values=[]
for m, multiplicity in enumerate(models[:3],1):
    values.append(tuple(sum(c*table[n][j] for n,c in multiplicity.items())/(2*4**m)
                        for j in range(2)))
for name,(lo,hi),(left,right) in zip('fgh',values,[(9330,9331),(20510,20511),(31795,31797)]):
    assert left < lo*10000 < hi*10000 < right
    print(f'{name} bounds from integer square roots  {float(lo):.11f}  {float(hi):.11f}')
p=Q(1,100)
delta=p/500
def faces(f,g,h):
    return p*f,p*(1-p)*f+p*p*g/2,p*(1-p)**2*f+p*p*(1-p)*g+p**3*h/3
lower,upper = [faces(*side) for side in zip(*values)]
margin = delta*(lower[2]-upper[1])/(2*upper[1]+delta)
assert lower[1]>upper[0] and margin>Q(9,10**9)>p**3/384
assert delta/lower[1]<Q(3,1000)
print('M=3 lower bound on distance to center, radius', float(margin),float(p**3/384))
print('exact rational inequalities passed')

def shift(n):
    return np.diag([sqrt((i+1)*(n-i)) for i in range(n)],1)

def spin3(eta):
    q=lambda x: 3/(1+x)**2-1/(1-x)**2+eta**2*(1/x**2-3/(1-x)**2)
    rho = brentq(q, .25, .30,xtol=1.e-15)
    x,y,z,b=sqrt(3)/(1+rho),eta*sqrt(3)/(1-rho),1/(1-rho),eta/rho
    P=np.diag([1,1-rho,rho,0])
    X=np.array([[0,x,0,0],[y,0,z,0],[0,b,0,x],[x*b/y-z,0,y,0]])
    return P,X,np.eye(4)[0],np.eye(4)[-1]

T=shift(4)
I=np.eye(5)
a0,b0=(I[0]+I[4])/sqrt(2),(I[0]-I[4])/sqrt(2)
r=(4+2*sqrt(6))/5
beta0=2-2/r
def spin4(eta):
    def evaluate(parameters, full=False):
        beta,tau=parameters
        v=np.cos(tau)*a0+np.sin(tau)*I[2]
        u,w=(v+b0)/sqrt(2),(v-b0)/sqrt(2)
        P=np.diag([.5,beta,.5,1-beta,.5])+.5*(np.outer(u,u)-np.outer(w,w))
        # Solve the odd matrix equations directly, without diagonalizing P.
        odd=np.where((np.indices((5,5)).sum(axis=0)%2).ravel())[0]
        A=np.eye(25)+np.kron(P,I)-np.kron(I,P)
        X=np.zeros(25)
        X[odd]=np.linalg.solve(A[np.ix_(odd,odd)],(T+eta*T.T).ravel()[odd])
        X=X.reshape(5,5)
        C=X@X.T-X.T@X
        if full:
            return P,X,u,w
        return np.array([C[1,1], C[0,2]-np.tan(tau)/sqrt(2)*C[0,0]])
    sol=root(evaluate,[beta0,0.],tol=1e-12)
    assert np.linalg.norm(sol.fun)<1.e-11
    return evaluate(sol.x,True)

def residual(n,eta):
    P,X,u,w=(spin3 if n==3 else spin4)(eta)
    C=X@X.T-X.T@X
    lam=u@C@u
    Pi=np.eye(n+1)-np.outer(u,u)-np.outer(w,w)
    Y=X@X.T+lam*np.outer(w,w)
    target=shift(n)+eta*shift(n).T
    err=max(np.linalg.norm(M) for M in
        [C-lam*(np.outer(u,u)-np.outer(w,w)),X+P@X-X@P-target,
         P@(Y-X@X.T),(np.eye(n+1)-P)@(Y-X.T@X)])
    obstruction=np.stack([Pi@X@u,Pi@X.T@w],axis=1)
    sv=np.linalg.svd(obstruction,compute_uv=False)
    assert lam>0 and err<1e-10 and sv[1]>eta
    print(f'n={n}, eta={eta:g}, lambda={lam:.9f}, residual={err:.3g}, sigma_min/eta={sv[1]/eta:.9f}')
    return sv[1]/eta

e=(sqrt(6)/(1.5-beta0)-2/beta0)/(r*(1/(1.5-beta0)+1/(1+beta0)+1/beta0+2))
slope=(2+r*e)/beta0+2*r*e
print('spin-two linear coefficient',slope)
for n in (3,4):
    for eta in (1e-2,1e-3,1e-4,1e-5,1e-6):
        ratio=residual(n,eta)
assert abs(ratio-slope)<2e-5
print('Float64 checks passed. The analytic implicit-branch argument is separate.')
