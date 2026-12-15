"""Small dense cross-checks of #06. No gate synthesis, oracle or Monte Carlo estimates."""
import platform
from itertools import product
from functools import reduce
import numpy as np
import scipy
from scipy.linalg import expm

print("Python", platform.python_version(), "NumPy", np.__version__, "SciPy", scipy.__version__)
rng = np.random.default_rng(6051)
print("seed 6051, k=2")
pauli = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
def kron(seq):
    return reduce(np.kron, seq)
def conjugate(U, X):
    return U.conj().T @ X @ U
for n in (2, 3, 4, 5):
    d = 2**n
    labels = np.array(list(product(range(4), repeat=n)))
    w = (labels != 0).sum(axis=1)
    allops = np.array([kron(pauli[word]) for word in labels])
    Q = allops[w == 1]
    def coeff(X):
        return np.einsum("pji,ij->p", allops, X) / d
    def make(x):
        return np.einsum("p,pji->ji", x, allops)
    def g(x):
        return max(np.abs(x) @ (labels != 0))
    def norm(X):
        return np.linalg.norm(X.ravel())/np.sqrt(d)
    def weight(X):
        return w @ np.abs(coeff(X))**2
    ratios = []
    for case in range(4):
        x = rng.normal(size=len(w))*((w>0)&(w<=2))
        x /= g(x)
        y = rng.uniform(size=len(w))*x if case < 3 else x - np.sign(x)*np.minimum(abs(x), 1e-5)
        H, G, D = make(x), make(y), make(x-y)
        eta = max(abs(x-y))
        deriv = 1j*(D @ Q - Q @ D)
        assert abs(norm(deriv)**2 - 8*weight(D)) < 5e-14
        for s in (.0625,.03125,.015625):
            U, V = expm(-1j*H*s), expm(-1j*G*s)
            R = U @ V.conj().T
            z = np.trace(R)/d
            lhs = max(abs((coeff(R)+1j*s*z*(x-y))[1:]))
            e = norm(conjugate(U,Q)-conjugate(V,Q)-s*deriv)
            wr = weight(conjugate(U,D))/(weight(D)*np.exp(4*s*g(x)))
            ratios.append((lhs/(s*s*eta), e/(s*s*norm(D)), wr))
            assert norm(R-np.eye(d)) <= s*norm(D)+1e-13
            assert wr <= 1+1e-12
            if case == 3:
                print(n, "small residual s, ratios",s, *["%.7g"%u for u in ratios[-1]])
    print(n, "max ratios (4), (8), growth", np.max(ratios, axis=0))
    if n != 2:
        continue
    # Use non-negligible two-qubit perturbations and long oracle times.
    s = .0625
    G = H*.3
    L = 37
    A = expm(-1j*H*L)
    C = expm(-1j*H*(L+s)) @ expm(1j*G*s)
    R = A.conj().T @ C
    assert norm(R - expm(-1j*H*s) @ expm(1j*G*s)) < 1e-12
    z = np.trace(R)/d
    for r in (1,2,3,7,16,32,64):
        K = 2**((r+1).bit_length())
        j = np.arange(r+1)
        a = np.sqrt(2/(r+2))*np.sin((j+1)*np.pi/(r+2))
        c = np.cos(np.pi/(r+2))
        theta = 2*np.pi*np.arange(K)/K
        F = np.exp(1j*np.outer(j,theta))/np.sqrt(K)
        Y = np.zeros(len(w))
        Y2 = np.zeros(len(w))
        for settings in product(list(product((1,2,3),(-1,1))),repeat=n):
            axes, signs = np.array(settings).T
            probs = np.array([0,.5,.25,.25])[axes]
            rho = kron([(pauli[0]+v*pauli[q])/2 for q,v in settings])
            score = np.prod(np.where(labels==0,1,(labels==axes)*signs/probs),axis=1)
            chi = np.conj(z)*np.trace(rho @ R)
            # Independent evaluation with the two full branch unitaries.
            chk = np.trace(np.kron(C,A) @ np.kron(rho,np.eye(d)/d) @ np.kron(A,C).conj().T)
            assert abs(chk-chi) < 1e-13
            diff = j[:,None]-j[None,:]
            clock = np.outer(a,a)*chi**np.maximum(diff,0)*np.conj(chi)**np.maximum(-diff,0)
            dist = np.diag(F.conj().T @ clock @ F).real
            assert np.min(dist)>-1e-12 and abs(sum(dist)-1)<1e-12
            assert abs(dist @ np.exp(1j*theta)-c*chi)<1e-12
            Y -= np.prod(probs/2)*score*(dist @ np.sin(theta))/c
            Y2 += np.prod(probs/2)*score**2*(dist @ np.sin(theta)**2)/c**2
        err = max(abs(Y + np.imag(np.conj(z)*coeff(R))))
        print("r", r, "moment residual %.3g, max second moment %.6g" % (err,max(Y2)))
        assert err < 1e-12
        assert max(Y2) <= 2*4**(2*n)*(1-c*abs(z)**2)/c**2+1.e-11
print("All finite checks passed")
