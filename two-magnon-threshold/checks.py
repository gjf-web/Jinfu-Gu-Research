"""Selected finite identities and crossover evaluations. Single-thread BLAS."""
import platform
import numpy as np
import scipy
from scipy.sparse import csr_matrix, eye
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from scipy.integrate import quad

print(platform.python_version(), platform.machine(), 'numpy', np.__version__,
      'scipy', scipy.__version__, 'complex128, single thread, no sampling')


def K(v):
    # entire K, both signs
    return np.sinc(np.sqrt(np.asarray(v,dtype=complex))/(2*np.pi)).real**2


def ring(N,T,a):
    L = N-1
    k = 2*np.pi*np.arange(L)/L
    d = 4*np.sin(k/2)**2
    return .5*a**2*np.mean(np.cos(k/2)**2*K(T*d*(T*d-2*a*np.cos(k))))


def checks(N,T,a):
    lam = a/T
    L = N-1
    D = 2**N
    idx = np.arange(D)
    I = eye(D,format='csr')
    b = []
    for i in range(N):
        c = idx[(idx>>i)&1 == 1]
        b.append(csr_matrix((np.ones(len(c)),(c^(1<<i),c)),shape=(D,D)))
    b = b+b
    n = [x.T@x for x in b]
    Z = [x+x.T for x in b]
    # Exchange matrix by direct bit interchange, independent of lowering formulas.
    swap = []
    for i in range(N):
        j = (i+1)%N
        mask = ((idx>>i)^(idx>>j))&1
        swap.append(I[idx^(mask<<i)^(mask<<j)])
    F = sum((I-u)*.5 for u in swap)
    V = sum(Z[i]@Z[i+1] for i in range(N))*.25
    H = F-lam*V
    phi = np.zeros(D)
    phi[0] = 1
    psi = expm_multiply(-1j*T*H,phi)
    vel = -1j*(H@psi)

    def ev(O):
        return np.vdot(psi,O@psi)

    def dot(O):
        return np.vdot(vel,O@psi)+np.vdot(psi,O@vel)

    P = [b[0]@b[r] for r in range(1,N)]
    B = [b[0].T@b[r] for r in range(1,N)]
    Avec = np.array(list(map(ev,P)))
    Zvec = np.array(list(map(ev,B)))
    n0 = ev(n[0]).real
    ln = np.diag(np.ones(L-1),1)+np.diag(np.ones(L-1),-1)
    Dp = np.diag(ln.sum(axis=0))-ln
    Bp = np.eye(L)-Dp/2
    Hp = Dp-lam*Bp
    src = np.zeros(L)
    src[[0,-1]] = 1

    def Q(i,j):
        return n[i]@b[j]-n[j]@b[i]

    currents = np.zeros((L+1,2),complex)
    for r in range(2,N):
        currents[r-1] = [ev(Q(0,1)@b[r]-b[0]@Q(r-1,r)),
                          ev(-Q(0,1).T@b[r]-b[0].T@Q(r-1,r))]
    q = -np.diff(currents,axis=0)
    corr = np.zeros((L,2),complex)
    for r in range(1,N):
        for j in [1,N-1]:
            if j!=r:
                value = lam*.5*ev(n[0]@Z[j]@b[r])
                corr[r-1] += np.array([value,-value])
        for j in [r-1,(r+1)%N]:
            if j!=0:
                corr[r-1] += lam*.5*np.array([ev(b[0]@n[r]@Z[j]),
                                               ev(b[0].T@n[r]@Z[j])])
    for j in [0,L-1]:
        corr[j,0] += lam*.5*(n0+Avec[j]+Zvec[j])
        corr[j,1] -= 1j*lam*.5*Avec[j].imag
    iprime = 1j*np.array([list(map(dot,P)),list(map(dot,B))]).T
    iprime_lin = np.array([Hp@Avec-lam*(Bp@Zvec)-lam*src/4,
                           1j*lam*(Bp@Avec.imag)]).T
    defect = np.max(np.abs(iprime-iprime_lin-q-corr))
    dep = abs(dot(n[0])-lam*Avec[0].imag)
    eps = abs(ev(F)/N-lam*ev(V)/N)
    # Numerical integration of the forced linear equation via augmented matrix.
    M = np.zeros((3*L+2,3*L+2))
    M[:L,L:2*L] = Hp
    M[L:2*L,:L] = -Hp
    M[L:2*L,2*L:3*L] = M[2*L:3*L,L:2*L] = lam*Bp
    M[L:2*L,-1] = lam*src/4
    M[-2,L] = 2*lam
    pred = expm(T*M)[-2,-1]
    return [defect,dep,eps,abs(pred-ring(N,T,a))], 2*n0, pred


res = []
for N in (5,6,8,10,12):
    for T in (.6,2.2,5.):
        for a in (-.9,.6):
            e, actual, pred = checks(N,T,a)
            res.append(e)
            if N==12 and T==5.:
                print('N,T,a,full loss,linear prediction',N,T,a,actual,pred)
print('30 tests, maxima: pair equation, count, energy, ring formula',
      np.max(res,axis=0))
assert np.max(res)<2e-12


def continuum(a,R):
    return .5*a**2/np.pi*quad(lambda u: K(u*u*(u*u-2*a)),0,R,
                              limit=5000,epsabs=1e-11,epsrel=1e-11)[0]


for a in (-1.,1.):
    f1,f2 = continuum(a,40.),continuum(a,80.)
    # K <= 8/u^4 above either cutoff.
    bound = a*a*4/(3*np.pi*40**3)
    assert abs(f2-f1) < bound+1e-10
    print('a, cutoff-40, cutoff-80, cutoff-40 tail bound',a,f1,f2,bound)
    for T in (64,256,1024,4096):
        print('T, sqrt(T) linear prediction at N=T+1 and 2T+1',T,
              *(np.sqrt(T)*ring(N,T,a) for N in (T+1,2*T+1)))
for b in (5.,12.,40.):
    print('b, continuum ratios to stable and unstable asymptotes at cutoff 80',b,
          continuum(-b,80.)*2*np.sqrt(2)/b**1.5,
          continuum(b,80.)*2*np.sqrt(2*np.pi)*np.exp(-b))
print('Finite tests passed. No inference of long-time many-body errors.')
