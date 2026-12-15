"""Finite, independent tests for (3), (5), (6), (10), (12). No optimisation oracle."""
import math
import platform
import numpy as np

SEED = 260321
rng = np.random.default_rng(SEED)
print("Python", platform.python_version(), "NumPy", np.__version__, "seed", SEED)


def complex_matrix(rows, cols):
    return rng.standard_normal((rows, cols)) + 1j*rng.standard_normal((rows, cols))


def unitary(d):
    return np.linalg.qr(complex_matrix(d, d))[0]


def state(d):
    m = complex_matrix(d, d)
    m = m @ m.conj().T + np.eye(d)*0.2
    return m / np.trace(m).real


def functional(m, f):
    vals, u = np.linalg.eigh(m)
    assert min(vals) > 0
    return (u * f(vals)) @ u.conj().T


def power(m, t):
    return functional(m, lambda x: x**t)


def rel_psd(a, b):
    return np.linalg.eigvalsh(a-b)[0] / max(np.linalg.norm(a), np.linalg.norm(b))


def test_pair(oblique):
    # S embeds as the first six coordinates in C^12.
    # P fixes D and resets B on S, and replaces S^perp by a fixed point.
    # Q replaces every state by J omega J^*.  The two transient actions drop
    # out for the P-fixed probes.  J need not coincide with the S embedding.
    u, v, z = (unitary(6) for _ in range(3))
    cosines = np.linspace(.41, .99, 6) if oblique else np.ones(6)
    J = np.vstack((u*cosines, v*np.sqrt(1-cosines**2))) @ z
    assert np.linalg.norm(J.conj().T @ J - np.eye(6)) < 1e-13
    V = J[:6].conj().T
    w, l = np.linalg.eigh(state(6))
    tau = np.array([.62, .38])
    L = np.max(abs(np.log(w[:, None]/tau)))
    def kernel(t):
        m = V.conj().T @ ((l * w**t) @ l.conj().T) @ V
        return np.einsum('abcb,b->ac', m.reshape(3, 2, 3, 2), tau**(1-t))
    c0 = np.linalg.eigvalsh(kernel(0))[0]
    eps = .00001
    c_eps = np.linalg.eigvalsh(kernel(eps))
    # Evaluate (sum lambda^-1/t)^-t with a stable rescaling.
    ce = c_eps[0] * sum((c_eps[0]/c_eps)**(1/eps))**(-eps)
    assert abs(c0-ce) < 5e-5
    assert (.10 < c0 < .99) if oblique else abs(c0-1) < 1e-12
    errors, residuals, smooth, smooth_trans = [], [], [], []
    for t in ([.2, .5, .8, 1] if oblique else [-1., -.3, .2, .5, .8, 1]):
        a = 1-t
        K = kernel(t)
        W = power(K, -1/t)
        weights, basis = np.linalg.eigh(W)
        for r in [1, 2, 3]:
            chosen = weights[-r:]
            eta = chosen / sum(chosen)
            # Direct physical overlap in two unrelated ambient eigenbases.
            psi = np.sqrt(eta)[:, None] * basis[:, -r:].T
            rho_modes = np.vstack((np.kron(psi.reshape(-1, 1), np.eye(2))
                                  .reshape(r, 6, 2), np.zeros((r, 6, 2))))
            rho_modes = rho_modes.reshape(2, r, 6, 2).transpose(1, 0, 2, 3).reshape(r*12, 2)
            sigma_modes = np.kron(np.eye(r), J @ l)
            overlap = abs(rho_modes.conj().T @ sigma_modes)**2
            actual = tau**a @ overlap @ np.kron(eta, w)**t
            errors.append(abs(actual*sum(chosen)**t-1))
            for _ in range(6):
                Y = state(r*3)
                marginal = np.einsum('abcb->ac', Y.reshape(r, 3, r, 3))
                bound = sum(chosen)*np.kron(marginal, np.linalg.inv(W))
                residuals.append(rel_psd(bound, Y))
    for m in [1, 3, 10]:
        def f(y):
            return (1+y**(-1/m))**(-m)
        def F(y):
            s = np.zeros((3, 3), dtype=complex)
            for b in range(2):
                physical = (l * f(y*w/tau[b])) @ l.conj().T
                s += tau[b] * J[b:6:2] @ physical @ J[b:6:2].conj().T
            return s
        for y in np.geomspace(1e-5, 1e5, 21):
            G = sum(math.comb(m,k)*y**(-k/m)*np.linalg.inv(kernel(k/m))
                    for k in range(m+1))
            smooth.append(rel_psd(np.exp(L*L/(4*m))*G, np.linalg.inv(F(y))))
        for a in [-.8, .43, 2.]:
            # Use the exact minimum on the binomial mesh, a stronger check
            # than the all-t minimum for this one smoothed inequality.
            d_grid = min([c0] + [np.exp(a*t)*np.sum(np.linalg.eigvalsh(kernel(t))
                          **(-1/t))**(-t) for t in np.arange(1,m+1)/m])
            Y = state(6)
            marginal = np.einsum('abcb->ac', Y.reshape(2, 3, 2, 3))
            vals, U = np.linalg.eigh(marginal)
            lhs = sum(np.kron(np.outer(u, u.conj()), F(y))
                      for y, u in zip(vals, U.T))
            rhs = d_grid*np.exp(-L*L/(4*m))*functional(Y*np.exp(-a),f)
            smooth_trans.append(rel_psd(lhs,rhs))
    print("oblique", oblique, "c(0), c(1e-5)", round(c0,10), round(ce,10))
    print("max overlap relative error %.2e, min relative margins" % max(errors),
          "index %.4g, smooth inverse %.4g, transfer %.4g" %
          (min(residuals), min(smooth), min(smooth_trans)))
    assert max(errors) < 1e-11 and min(residuals+smooth+smooth_trans)>-1e-11


test_pair(False)
test_pair(True)
assert sum(sorted((x*y for x in (7,2,1) for y in (7,2,1)),reverse=True)[:4]) == 84 > 9**2
print("strict superadditivity, exact integers", 84, ">", 9**2)
mu = math.log(10)-.7*math.log(7)-.2*math.log(2)-math.log(2)
print("zero-shift Gaussian transition, rate", mu, "limiting retained fraction 1/2")
for n in [50, 100, 200, 400]:
    # Exact r=floor(exp(n*mu)) for multiples of ten, then integer counting.
    # Only the rate is used as asymptotic input.
    r = (10**n) // (7**(7*n//10) * 2**(12*n//10))
    budget = r*2**n
    types = sorted(((7**i * 2**j, math.comb(n,i)*math.comb(n-i,j))
                 for i in range(n+1) for j in range(n-i+1)),reverse=True)
    assert sum(p*c for p,c in types)==10**n
    mass = 0
    for weight, count in types:
        take = min(count,budget)
        mass += weight*take
        budget -= take
        if not budget:
            break
    print("n",n,"r",r,"retained %.9f" % (mass/10**n))
