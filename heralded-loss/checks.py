"""Finite diagnostics for the squared-logarithm tradeoff. Python 3.13, NumPy."""
from math import comb, factorial as fac, sqrt, gcd, prod
from itertools import product
from collections import Counter
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def poly(q, k, l, r=1):
    # Monomial z1^(k-l) z2^l times ideal G. Differentiate Q term by term.
    n = 2*q+r
    total = 0
    for j in range(q+1):
        m = j+l
        if m > n-r:
            continue
        num = comb(n+1, m)*fac(m)*fac(n+k-m)
        assert num % fac(k+r) == 0
        total += (-1)**j*comb(q, j)*(num//fac(k+r))
    return total


def partitions(total, m):
    if m==1:
        yield (total,)
        return
    for i in range(total+1):
        for tail in partitions(total-i, m-1):
            yield (i,)+tail


def exact_minimum():
    # Test the unrestricted homogeneous herald polynomial by row reduction.
    # Each column is a monomial, rows are actual derivative evaluations.
    # The ideal functional must be in the span of the error rows when
    # d < 2q, even if the herald polynomial need not factor into linear forms.
    cases=0
    for m in range(1,7):
        for r in range(1,m+1):
            d=m-r
            columns=list(partitions(d,m))
            def row(b):
                return [prod(fac(1+i)//fac(1+i-j) if j<=1+i else 0
                             for i,j in zip(b,t)) for t in columns]
            pivots={}
            def dependent(a):
                for i in range(len(a)):
                    if not a[i]:
                        continue
                    if i not in pivots:
                        pivots[i]=a
                        return False
                    h=pivots[i]
                    a=[h[i]*x-a[i]*y for x,y in zip(a,h)]
                    g=gcd(*a) or 1
                    a=[x//g for x in a]
                return True
            for k in range(1,d//2+2):
                for b in partitions(k,m):
                    dependent(row(b))
            assert dependent(row((0,)*m))
            cases+=1
    print("source minimum, integer elimination for 1 <= r <= m <= 6",cases)
    cases=0
    for q in range(1,17):
        for r in range(1,9):
            assert poly(q,0,0,r)==(-1)**q*fac(q)*fac(q+r)//fac(r)
            assert all(poly(q,k,l,r)==0 for k in range(1,q+1) for l in range(k+1))
            assert poly(q,q+1,0,r)!=0
            cases+=1
    print("matching single-mode r-photon construction (q,r) cases",cases)


def enumerate_signal(columns, n_herald):
    # Subset DP, discarding monomials with any herald exponent above one.
    # Degree fixes the unrecorded signal exponent throughout.
    state = {0: 1+0j}
    for v in columns:
        new = {}
        for m, c in state.items():
            new[m] = new.get(m, 0j)+c*v[0]
            for i, t in enumerate(v[1:]):
                if m >> i & 1:
                    continue
                u = m | (1 << i)
                new[u] = new.get(u, 0j)+c*t
        state = new
    return state.get((1 << n_herald)-1, 0j)


def filter_check(q):
    # Reconstruct contractions and enumerate true optical amplitudes.
    n = 2*q+1
    A = np.array([[1, 0]]*(q+1)+[[1, -1]]*q).T/sqrt(2*n)
    roots = np.roots([comb(n+1, j) for j in range(n)])
    assert max(abs(roots)) < 4
    B = np.array([[1/sqrt(2), 0]]+
                 [[1/sqrt(34*(n-1)), -r/sqrt(34*(n-1))] for r in roots])
    for x in [A, B]:
        assert np.linalg.norm(x, ord=2) <= 1
        d, v = np.linalg.eigh(np.eye(x.shape[1])-x.conj().T@x)
        U = np.vstack((x, np.diag(np.sqrt(d))@v.conj().T))
        assert np.linalg.norm(U.conj().T@U-np.eye(x.shape[1])) < 1e-12
    cols = list((B@A).T)
    ideal = fac(q)*fac(q+1)*(-1)**q * (2*n)**(-n/2) * (34*(n-1))**(-q)/sqrt(2)
    val = enumerate_signal(cols, n-1)
    assert abs(val/ideal-1) < 1e-10
    assert abs(ideal) >= 100**(-n)
    seen = 0
    for k in range(1, q+1):
        for l in range(k+1):
            val = enumerate_signal(cols+[cols[0]]*(k-l)+[cols[-1]]*l, n-1)
            assert abs(val/ideal) < 1e-10
            # Equivalent input occupations by identical column types
            seen += comb(q+k-l, q)*comb(q-1+l, q-1)
    assert seen == comb(n+q, q)-1
    nextval = enumerate_signal(cols+[cols[0]]*(q+1), n-1)
    predicted = poly(q, q+1, 0)*(2*n)**(-(n+q+1)/2)*(34*(n-1))**(-q)*2**(-(q+2)/2)
    assert abs(nextval/predicted-1) < 1e-9
    print("two contractions, sector nulls, first survivor", q, seen)


def fourier_check():
    # Actual five-mode Fourier columns in row order, no symbolic Bell input.
    a = np.exp(2j*np.pi*np.outer(np.arange(5), np.arange(5))/5)/sqrt(5)
    d = Counter()
    for out in product(range(5), repeat=5):
        if out.count(0) != 3:
            continue
        d[tuple(sorted(out))] += np.prod(a[list(out), np.arange(5)])
    support = {u for u, v in d.items() if abs(v)>1e-12}
    assert support == {(0,0,0,1,4), (0,0,0,2,3)}
    assert all(abs(d[u]+5**(-1.5)) < 1e-12 for u in support)
    assert abs(6*sum(abs(v)**2 for v in d.values())-12/125)<1e-12
    print("five-mode Fourier Bell check", sorted(support), "12/125")


def converse_check():
    # Independent test of the finite converse using every selected source
    # added up to d extra photons in one input of a random isometry.
    rng = np.random.default_rng(661215)
    tests = 0
    for n in [3, 4, 5]:
        d = n-1
        for _ in range(8):
            sample = rng.normal(size=(n+2,n))+1j*rng.normal(size=(n+2,n))
            U = np.linalg.qr(sample)[0]
            # Keep four modes, count each other mode once. Use a direct
            # occupation recurrence with bosonic creation coefficients.
            def push(waves, col, maxcount):
                out = Counter()
                for state, c in waves.items():
                    for j, v in enumerate(col):
                        if j >= 4 and state[j] >= maxcount:
                            continue
                        t = list(state)
                        t[j] += 1
                        out[tuple(t)] += c*v*sqrt(t[j])
                return out
            psi = {(0,)*(n+2):1}
            for v in U.T:
                psi=push(psi,v,1)
            def project(w):
                return {x[:4]:c for x,c in w.items() if sum(x[4:])==n-2}
            norm2=lambda w:sum(abs(c)**2 for c in w.values())
            p0=norm2(project(psi))
            z=np.sum(abs(U[:4])**2,axis=0)
            assert n*max(z) >= sqrt(p0)
            i=int(np.argmax(z))
            parts=[psi]
            for t in range(d):
                parts.append(push(parts[-1],U[:,i],1))
            residue=Counter()
            for t in range(d+1):
                w=project(parts[t])
                for j in range(d-t):
                    w=push(w,U[:4,i],1)
                for x,c in w.items():
                    residue[x]+=(-1)**t*comb(d,t)*c
            assert norm2(residue)<1e-23
            for a in [.01,.25,.97]:
                w=a*z[i]
                D=1/((d+1)*(d+2)*sum(comb(d,t)**2*w**(-t)/((t+1)*(t+2)) for t in range(1,d+1)))
                assert sum(a**t/fac(t)*norm2(project(parts[t])) for t in range(1,d+1)) >= p0*D
                tests+=1
    print("creation identity and finite converse, seed 661215", tests)


if __name__ == '__main__':
    count=0
    for q in range(1,33):
        assert poly(q,0,0)==(-1)**q*fac(q)*fac(q+1)
        for k in range(1,q+1):
            for l in range(k+1):
                assert poly(q,k,l)==0
                count+=1
        assert poly(q,q+1,0)!=0
    print("integer finite differences up to q=32",count)
    for q in range(1,5):
        filter_check(q)
    exact_minimum()
    fourier_check()
    converse_check()
    print("PASS finite diagnostics, no all-size verification")
