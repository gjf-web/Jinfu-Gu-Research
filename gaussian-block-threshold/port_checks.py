"""Finite checks of identities for the Gaussian port extractor.

Run with OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -B port_checks.py.
These checks do not certify the probability bounds or the full tomography proof.
"""
import sys
import numpy as np
import scipy
from scipy.linalg import eigh, expm, norm, schur
from math import sqrt

SEED = 181512
rng = np.random.default_rng(SEED)
print('Python', sys.version.split()[0], 'NumPy', np.__version__, 'SciPy', scipy.__version__, 'seed', SEED)


def sym(a):
    return (a+a.T)/2


def sym_power(a, p):
    e, o = np.linalg.eigh(sym(a))
    assert e.min() > 0
    return (o*e**p) @ o.T


def abs_skew(a):
    e, o = np.linalg.eigh(1j*(a-a.T)/2)
    return sym(((o*abs(e)) @ o.conj().T).real)


def ratio(x, y):
    return eigh(sym(x), sym(y), eigvals_only=True)[-1]


def geom(a, b):
    t = sym_power(a, .5)
    h = np.linalg.inv(t)
    return sym(t @ sym_power(h @ b @ h, .5) @ t)


def commutator(m):
    return np.kron(np.array([[0., 1.], [-1., 0.]]), np.eye(m))


def symplectic(m):
    return expm(commutator(m) @ sym(rng.normal(size=(2*m, 2*m))) / sqrt(m))


geom_errors = []
for m in [2, 3, 5, 8]:
    omega = commutator(m)
    for _ in range(20):
        s, f = symplectic(m), symplectic(m)
        occ = rng.uniform(1, 20, m)
        occ[0] = 1
        u = s @ np.diag(np.tile(occ, 2)) @ s.T
        p = f @ f.T
        c = max(1., ratio(p, u))
        t = sym_power(u+p, .5)
        v, _ = np.linalg.qr(rng.standard_normal(t.shape))
        w = t @ v @ np.diag(rng.uniform(.99, 1.01, 2*m)) @ v.T @ t
        j = omega @ np.linalg.inv(w) @ omega.T
        x = geom(w, j)
        geom_errors.append([norm(x @ omega @ x - omega, 2),
                            norm(x @ np.linalg.solve(w, x)-j, 2)/norm(j, 2),
                            ratio(x, u)/(2*sqrt(c+1))])
err = np.max(geom_errors, axis=0)
assert np.all(err < [1e-7, 1e-7, 1.])
print('Refinements', len(geom_errors), 'max symplectic error, relative Riccati error, fraction of bound', err)

# Displace the two-mode copy rotation back to vacuum. For its fourth
# central moment only the state reached after TWO applications is needed.
# The number-preserving quadratic and the two linear terms raise total
# number by at most one each time, so truncation at occupation 3 is exact.
a = np.diag(np.sqrt(np.arange(1, 4)), 1)
left, right = np.kron(a, np.eye(4)), np.kron(np.eye(4), a)
vac = np.eye(16)[0]
moments = []
for _ in range(50):
    x, p, y, q = rng.normal(size=4)
    la = left + (x + 1j*p)/sqrt(2)*np.eye(16)
    ra = right + (y + 1j*q)/sqrt(2)*np.eye(16)
    # Use the physical quadrature expression to avoid spurious
    # same-mode commutators at the truncation boundary.
    lq, lp = (la+la.conj().T)/sqrt(2), (la-la.conj().T)/(1j*sqrt(2))
    rq, rp = (ra+ra.conj().T)/sqrt(2), (ra-ra.conj().T)/(1j*sqrt(2))
    op = lq @ rp-lp @ rq
    mu, v = x*q-p*y, (x*x+p*p+y*y+q*q)/2
    diff = op - mu*np.eye(16)
    moments.append([abs(vac @ op @ vac-mu), abs(norm(diff @ vac)**2-v),
                    abs(norm(diff @ diff @ vac)**2-(3*v*v+v))])
err = np.max(moments, axis=0)
assert np.max(err) < 1e-10
print('Displaced Fock tests', len(moments), 'max mean, variance, fourth central errors', err)

# Scale-free version of the single deletion step, including a degeneracy.
checks = []
for m in [2, 3, 5, 10]:
    k = 2*m-1
    for rep in range(30):
        q, _ = np.linalg.qr(rng.normal(size=(k, k)))
        levels = np.full(m-1, 1.) if rep == 0 else 10.**np.linspace(0, -7, m-1)
        a = np.zeros((k, k))
        for i, lev in enumerate(levels):
            a[2*i, 2*i+1], a[2*i+1, 2*i] = lev, -lev
        a = q @ a @ q.T
        z = rng.normal(size=(k, k))
        z -= z.T.copy()
        b = .9/(100*m)
        z *= b/norm(z, 2)
        _, basis = schur(a+z, output='real')
        # For a skew matrix its real Schur form is block diagonal.
        # Use a top vector paired with its normalized skew image.
        t = a+z
        top = basis[:, np.argmax(np.sum((t @ basis)**2, axis=0))]
        partner = t @ top/norm(t @ top)
        rot, _ = np.linalg.qr(np.column_stack((top, partner)), mode='complete')
        h = rot.T @ a @ rot
        d, f, c = h[:2, :2], h[:2, 2:], h[2:, 2:]
        w = np.linalg.solve(d, f)
        tri = np.eye(k)
        tri[:2, 2:] = w
        comp = c+f.T @ w
        diag = np.zeros_like(h)
        diag[:2, :2], diag[2:, 2:] = d, comp
        bound = (1+1/(10*m))*(abs_skew(c)+6*b*b*np.eye(k-2))
        checks.append([norm(h-tri.T @ diag @ tri, 2), norm(f, 2)/b,
                       norm(comp-c, 'fro')/(3*b*b),
                       ratio(abs_skew(h)[2:, 2:], bound)])
err = np.max(checks, axis=0)
assert np.all(err < [1e-10, 1.+1e-9, 1., 1.])
print('Odd skew deletions', len(checks), 'max Schur error, fractions of cross, shift and compression bounds', err)
