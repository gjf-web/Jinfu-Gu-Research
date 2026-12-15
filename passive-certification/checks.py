"""Local finite checks for the passive experiment. Python 3.13, NumPy 2.4."""
import math
from fractions import Fraction as Q
import numpy as np

for j in range(2, 13):
    a = 1 - Q(j, j*j+j-1)
    g = 1 - a*Q(j, j-1)
    assert a*(j+1)-j == g == -Q(1,j*j+j-1)
    assert (1-a)*j - g*(j-1) == 1
    assert g > -Q(1,3)
    assert 1-Q(1,j) < a < 1-Q(1,j+1)
print("collision balance verified in rationals, j=2,...,12")

def lagrange(nodes):
    vals = [math.prod(Q(y)/(y-x) for y in nodes if y != x) for x in nodes]
    return [v/sum(map(abs,vals)) for v in vals]

def power(t,r):
    v = np.ones((1,1))
    for _ in range(r):
        v = np.kron(v,t)
    return v

X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
I = np.eye(2)
def diff(r):
    return sum(power((I+sign*Z)/2,r)-power((I+sign*X)/2,r)
               for sign in (-1,1))/2

for nodes,den in (([1,3],2),([1,2,3],7),([1,Q(3,2),Q(5,2),3],26)):
    j = len(nodes)
    v = lagrange(nodes)
    assert sum(v)==Q(1,den)
    for r in range(1,j):
        assert sum(a*x**r for a,x in zip(v,nodes)) == 0
    # Poisson block r has trace norm |sum(v/x Pr[N=r])| times
    # the trace norm of the difference of two Pauli basis moments.
    ratios = []
    norms = [np.abs(np.linalg.eigvalsh(diff(r))).sum() for r in range(j+2)]
    for t in (.02,.01,.005):
        d = 0.
        for r in range(j+2):
            d += abs(sum(float(a/x)*math.exp(-t*x)*(t*x)**r/math.factorial(r)
                         for a,x in zip(v,nodes)))*norms[r]/2
        ratios.append(d/t**(j+1))
    assert min(ratios)>0 and max(ratios)<1.15*min(ratios)
    print("B=3, j",j,"E",sum(v),"truncated distance/t^(j+1)",np.round(ratios,7))
# Direct two-qubit calculation on the Cartesian spin-one subspace.
S = np.array([[-1,1j,0],[0,0,1],[0,0,1],[1,1j,0]])/math.sqrt(2)
rng = np.random.default_rng(815)
max_err = 0.
for _ in range(512):
    M = rng.normal(size=(3,3)) + 1j*rng.normal(size=(3,3))
    O = M+M.conj().T
    O /= np.linalg.norm(O,ord=2)
    full = S@O@S.conj().T
    def f(r):
        P = (I+sum(t*s for t,s in zip(r,(X,Y,Z))))/2
        return np.trace(full@np.kron(P,P)).real
    b = np.array([(f(r)-f(-r))/2 for r in np.eye(3)])
    l,_,u = np.linalg.eigvalsh(O.real)
    A = (u-l)/4
    assert b@b <= 16*(.5-A)+1.e-13 and A*A+b@b/32 <= .25+1.e-13
    r = rng.normal(size=3)
    r /= np.linalg.norm(r)
    max_err=max(max_err,abs(f(r)-b@r-(np.trace(O).real-r@O.real@r)/2))
assert max_err < 1.e-13
print("512 spin-one tests, max identity residual %.2g" % max_err)
