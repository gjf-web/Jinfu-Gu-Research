"""Finite checks of the bulk order tests and the end-residue lower bound."""
import platform
import numpy as np
import scipy
from scipy.sparse import csr_matrix, eye, diags, kron
from scipy.sparse.linalg import expm_multiply

print(platform.python_version(), platform.machine(), 'numpy', np.__version__,
      'scipy', scipy.__version__, 'complex128, single thread, no sampling')
N = 8
dim = 2**N
x = np.arange(dim)
z = np.array([1-2*((x >> j) & 1) for j in range(N)])
Ebond = -z*np.roll(z, -1, axis=0)
E = Ebond.sum(axis=0)
H = diags(E, dtype=complex, format="csr")
t = np.pi/4


def flip(mask, weight=1.):
    return csr_matrix((np.broadcast_to(weight, (dim,)), (x ^ mask, x)),
                      shape=(dim, dim), dtype=complex)


def check_coefficients(V, orders):
    # Triangular evolution simultaneously computes U0 through U3 as full matrices.
    assert np.max(np.abs((V-V.getH()).toarray())) < 1e-14
    shift = diags(np.ones(3), -1, shape=(4, 4))
    big = kron(eye(4), H) + kron(shift, V)
    initial = np.zeros((4*dim,dim), dtype=complex)
    initial[:dim] = np.eye(dim)
    ys = expm_multiply(-1j*big, initial, start=0, stop=3*t, num=4, traceA=0.)
    for j, p in enumerate(orders, 1):
        U = ys[j].reshape(4, dim, dim)
        R = np.exp(1j*j*t*E)[:,None]*U
        assert np.max(np.abs(R[0]-np.eye(dim))) < 1e-12
        R[:,x,x] = 0.
        assert np.max(np.abs(R[:p])) < 3e-12
        assert np.max(np.abs(R[p])) > 1e-3
        loss = (np.abs(R[p])**2).sum(axis=0)/2
        print(' j', j, 'order', p, 'mean loss coefficient/site', round(loss.mean()/N,10))
        if j == 1:
            base = loss
            if p > 1:
                i,k = V.nonzero()
                edges = i != k
                i,k = i[edges],k[edges]
                assert np.all((E[i]-E[k])%8 == 0) and np.all(E[i]!=E[k])
                w = np.abs(V.toarray()[i,k])**2
                delta = E[i]-E[k]
                d = np.bincount(i, weights=w/delta, minlength=dim)
                r = U.diagonal(axis1=1,axis2=2)*np.exp(1j*t*E)
                assert np.max(np.abs(r[2]-r[1]**2/2+1j*t*d)) < 1e-11
                assert abs(E@d-w.sum()/2) < 1e-11
                assert abs(d@d-(w*(d[i]-d[k])/delta).sum()/2) < 1e-11
        elif j == 3:
            assert np.min(loss-base) >= -1e-11 and np.max(loss-9*base) <= 1e-10


for a in (0., .23):
    print('selected cell, alpha',a)
    V = a*H
    for j in [0,4]:
        mask = (1 << (j+1)) | (1 << (j+3))
        V = V-flip(mask, abs(Ebond[j:j+4].sum(axis=0))==4)
    p = 2 if a else 3
    check_coefficients(V, (p,p,p))
print('overlapping complex interactions')
V = sum(flip((1<<j) | (1<<((j+1)%N)),1j*z[j]*.34)+flip(1<<j,.21)
        for j in range(N))
check_coefficients(V,(1,1,1))
print('overlapping energy-4 transition selected by equal neighbors')
V = sum(flip(1<<j,z[(j-1)%N]==z[(j+1)%N]) for j in range(N))
check_coefficients(V,(1,2,1))

# Four-residue bound with three end bonds (all eight assignments).
e = z[:3,:8].sum(axis=0)
angles = np.arange(48)*np.pi/24
worst = []
for parity in (0,1):
    for r in (0.,.25,.7,1.):
        w = np.exp(1j*(angles[:,None]-t*(e+parity)))
        v = r*np.exp(1j*(angles[:,None]-3*t*(e+parity)))
        L = np.mean((2*(.375*w.imag[:,None,:]-.125*v.imag[None,:,:]))**2,axis=-1)
        worst.append(np.min(L)/(.375-.125*r)**2)
assert min(worst) > 1-1e-12
print('end-residue lower bound, minimum measured squared ratio',min(worst))
print('Finite examples passed. No numerical claim on the thermodynamic limit.')

# Check the phase and parity factor in (7) by enumerating open-chain records.
max_error=0.
for length in range(7,13):
    spins=1-2*((np.arange(2**length)[:,None] >> np.arange(length))&1)
    energies=-np.sum(spins[:,1:]*spins[:,:-1],axis=1)
    central=length//2
    ix=np.where(spins[:,central]==1)[0]
    for A,B in [(1,1),(1,-1),(2,-1),(0,1),(.3-.6j,.4+.2j)]:
        weight=np.real(A*np.exp(-1j*t*energies)+B*np.exp(-3j*t*energies))
        lhs=np.mean((weight[ix]-weight[ix^(1<<central)])**2)
        rhs=abs(A+(-1)**(length-1)*np.conj(B))**2
        max_error=max(max_error,abs(lhs-rhs))
assert max_error<1e-13
print("open chain phase and parity max error",max_error)
