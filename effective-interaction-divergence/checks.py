"""Finite checks of the templates, the logarithm, tag inversion and the square cutoff."""
import itertools
import math
import platform

import numpy as np
import scipy
from scipy.integrate import quad_vec
from scipy.linalg import eigh, expm
from scipy.special import expit

print("Python", platform.python_version(), "NumPy", np.__version__, "SciPy", scipy.__version__)
z, u, v, b, e, o = (0, 0), (4, 0), (0, 4), (-4, 0), (1, 0), (2, 0)
add = lambda x, y: (x[0]+y[0], x[1]+y[1])
ps = [(b,), ((0, -4),), (b, (0, -4))]
offs = [t for t in itertools.product(range(4), repeat=2) if t not in (z, e, o)]
tags = dict(zip(itertools.product(ps, range(2), range(2)), offs))
templates = {k: (z, u, v, *k[0], t) for k, t in tags.items()}
templates["control"] = (z, u, v, b, e, o)
assert max(map(len, templates.values())) <= 6
assert sum(map(len, templates.values())) <= 78
assert max(sum(abs(x[i]-y[i]) for i in range(2)) for a in templates.values()
           for x, y in itertools.product(a, a)) <= 12

def check_regions(m):
    sites = {(4*i, 4*j) for i in range(m) for j in range(m)}
    full = sites | {add(x, d) for x in sites for d in (u, v)} | {b, e, o}
    wanted = {(z, "control")}
    for i in range(m):
        for j in range(m):
            if i+j == 0:
                continue
            x = (4*i, 4*j)
            par = tuple(d for d in ps[2] if add(x, d) in sites)
            for c in range(2):
                key = (par, (i+j) % 2, c)
                full.add(add(x, tags[key]))
                wanted.add((x, key))
    actual = {(x, key) for x in full for key, shape in templates.items()
              if all(add(x, d) in full for d in shape)}
    assert actual == wanted
    assert {x for x in full if (x[0] % 4, x[1] % 4) == e} == {e}

for m in range(1, 11):
    check_regions(m)
print("All allowed tags simultaneously, both masks and exact supports, M=1..10 passed")

def diagrams(m):
    shapes = sorted(itertools.combinations_with_replacement(range(m+1), m), key=sum)
    idx = {s: j for j, s in enumerate(shapes)}
    raised = np.zeros((len(shapes), len(shapes)))
    cells = {}
    for j, shape in enumerate(shapes):
        for row, col in enumerate(shape):
            now = list(shape)
            now[row] += 1
            if tuple(now) in idx:
                i = idx[tuple(now)]
                raised[i, j] = 1
                cells[i, j] = (col, m-row-1)
    return raised, cells

def response(a, beta):
    size = len(a)
    g = np.eye(size+1)
    g[1:, 1:] = expm(-beta*a)
    perm = np.arange(size+1)
    perm[[0, 1]] = [1, 0]
    g = (g + g[np.ix_(perm, perm)]) / 2
    values, basis = eigh(g)
    assert values.min() > 0
    return -(basis[1:] @ (np.log(values)*basis[0])) / beta

def integral(a, beta):
    vals, basis = eigh(a)
    def integrand(y):
        vec = expit(beta*vals - y)
        h = 1/(1+(1+math.exp(y))*np.dot(basis[0]**2, vec))
        return h*(vec-expit(-y))/beta
    out, err = quad_vec(integrand, -50, 50, epsabs=1e-12, epsrel=1e-12)
    return basis @ (out*basis[0]), err

for m in (2, 3, 4):
    up, cells = diagrams(m)
    a = up+up.T
    start = np.eye(len(a))[0]
    ranks = [start]
    for n in range(1, m*m+1):
        ranks.append(up@ranks[-1]/math.sqrt(n))
    for beta in (.12, .6, 1.1):
        exact = response(a, beta)
        integ, quaderr = integral(a, beta)
        err = np.linalg.norm(exact[1:]-integ[1:])
        print("M=%d beta=%g log/resolvent residual %.3g quadrature estimate %.3g"
              % (m, beta, err, quaderr))
        assert err < 5e-10
    for t in (.4, 1.2, 2.8):
        proj = math.exp(-t*t/2)*sum((1j*t)**n/math.sqrt(math.factorial(n))*x
                                    for n, x in enumerate(ranks))
        err = np.linalg.norm(expm(1j*t*a)@start-proj)
        k = m+1
        bound = 2*t**(k+1)/((k+1)*math.factorial(k))
        assert err <= bound + 1e-12
        print("M=%d t=%g cutoff residual %.3g bound %.3g" % (m, t, err, bound))
    if m == 2:
        tags2 = sorted(set(cells.values())-{z})
        ms = np.zeros((8, len(a)))
        for mask in range(8):
            reduced = up.copy()
            for entry, cell in cells.items():
                if cell != z and not (mask >> tags2.index(cell)) & 1:
                    reduced[entry] = 0
            ms[mask] = response(reduced+reduced.T, .9)
        mob = ms.copy()
        for j in range(3):
            for mask in range(8):
                if mask & (1<<j):
                    mob[mask] -= mob[mask ^ (1<<j)]
        assert np.linalg.norm(mob.sum(axis=0)-ms[-1]) < 1e-12
        for n in range(2, 5):
            w = ranks[n]/np.linalg.norm(ranks[n])
            weights = mob@w
            assert max(abs(weights[j]) for j in range(8) if j.bit_count() < n-1) < 1e-12
            cost = sum(abs(weights[j])*2**j.bit_count() for j in range(8))
            rhs = abs(ms[-1]@w)*2**(n-1)
            assert cost >= rhs - 1e-12
            print("M=2 n=%d tag cost %.9g lower %.9g" % (n, cost, rhs))

print("PASS. Finite tests only. Pole and asymptotic estimates are analytic arguments.")

# A separate exact finite check of the eight-state pair model.
def pair_model(m):
    positions = [(i, j) for i in range(m+1) for j in range(m+1)
                 if (i+j) % 2 == 0 and i+j != 0]
    loc = {p: i for i, p in enumerate(positions)}
    seed = loc[1, 1]
    options, sites = {}, {}
    for p in positions:
        i, j = p
        base = (3*(i+j)-6, 3*(i-j))
        optional = min(i, j) > 0 and p != (1, 1)
        options[p] = optional
        for copy in range(1+optional):
            x = add(base, (copy, 0))
            assert x not in sites
            sites[x] = p
    hidden = (0, 1)
    sites[hidden] = None
    assert {x for x in sites if (x[0] % 6, x[1] % 6) == hidden} == {hidden}
    edges = set()
    for x, y in itertools.permutations(sites, 2):
        dx, dy = y[0]-x[0], y[1]-x[1]
        p, q = sites[x], sites[y]
        code = ("odd" if dy == 0 and abs(dx-6) <= 1 else
                "even" if dy == 6 and abs(dx) <= 1 else
                "seed" if (dx,dy) == (0,1) else None)
        if p is None or q is None:
            assert (code == "seed") == (p == (1, 1) and y == hidden)
            assert code in (None, "seed")
        else:
            target = ("odd" if q == add(p, (1,1)) else
                      "even" if q == add(p, (1,-1)) else None)
            assert code == target
            if code:
                edges.add((loc[p], loc[q], code))

    def encode(word):
        x, y = 0, m
        res = ['A']*len(positions)
        for t, a in enumerate(word):
            if a == "E":
                x += 1
            else:
                y -= 1
            if t % 2:
                continue
            if x+y:
                res[loc[x,y]] = a+word[t+1]
                for k in range(1, min(x,y)+1):
                    if (x-k, y-k) in loc:
                        res[loc[x-k,y-k]] = 'B'
            else:
                res[seed] = 's'
        return tuple(res)

    def neighbors(arr, gate):
        if gate and arr[seed] in (gate, "ES"):
            a = list(arr)
            a[seed] = "ES" if arr[seed] == gate else gate
            yield tuple(a)
        for i, j, kind in edges:
            l, r = arr[i], arr[j]
            a = list(arr)
            if kind == "odd":
                if (l, r) == ("SE", "A"):
                    a[i], a[j] = "B", "ES"
                elif (l, r) == ("B", "ES"):
                    a[i], a[j] = "SE", "A"
                else:
                    continue
            else:
                if len(l) != 2 or len(r) != 2 or l[1] == r[0]:
                    continue
                a[i], a[j] = l[0]+r[0], l[1]+r[1]
            yield tuple(a)

    empty = "S"*m + "E"*m
    vacuum = tuple("z" if t == "s" else t for t in encode(empty))
    assert not list(neighbors(vacuum, "s"))
    assert not list(neighbors(vacuum, None))
    assert not list(neighbors(encode(empty), "z"))
    def flip(arr):
        return tuple("z" if v == "s" else "s" if v == "z" else v for v in arr)

    encoded = {}
    transitions = 0
    for inds in itertools.combinations(range(2*m), m):
        word = ''.join("S" if i in inds else "E" for i in range(2*m))
        n = sum(i-t for t, i in enumerate(inds))
        a = encode(word)
        assert a not in encoded
        encoded[a] = word
        ntags = sum(options[p] and a[loc[p]] != "A" for p in positions)
        assert ntags >= (n+2)//3 - 1
        desired = sorted(encode(word[:i]+word[i:i+2][::-1]+word[i+2:])
                         for i in range(2*m-1) if word[i] != word[i+1])
        actual = sorted(neighbors(a, "s"))
        assert desired == actual
        assert sorted(flip(b) for b in neighbors(flip(a), "z")) == desired
        transitions += len(actual)
    assert len(encoded) == math.comb(2*m, m)
    print("Pair M=%d: %d paths, %d directed flips, both sectors, all site pairs and tag bound passed"
          % (m, len(encoded), transitions))
for m in (1, 3, 5, 7):
    pair_model(m)
print("PASS. No path evolution under arbitrary tag deletion is assumed.")
