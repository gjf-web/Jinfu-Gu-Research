"""Finite checks of the cut-graph and Poisson arguments, no packages required.

Only the listed finite examples are verified. The mixing estimate is analytic.
Run Python 3 with assertions enabled. No random choices.
"""
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions.")


def rank(rows):
    base = {}
    for row in rows:
        v = [Fraction(t) for t in row]
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j in base:
                v = [a - x*b for a, b in zip(v, base[j])]
            else:
                base[j] = [a/x for a in v]
                break
    return len(base)


def loops(m, left):
    # All adjacent pair flips. Four local increment values per bond.
    # Optional left flip with two values. Keep both old orientations.
    d = 4*(m-1) + 2
    pot = {}
    residual = set()
    minima = []
    for root in range(1 << m):
        if root in pot:
            continue
        minima.append(tuple((root >> j) & 1 for j in range(m)))
        pot[root] = (0,)*d
        stack = [root]
        while stack:
            x = stack.pop()
            edges = [(x ^ (3 << j), 4*j+((x >> j) & 3))
                     for j in range(m-1)]
            if left:
                edges.append((x ^ 1, d-2+(x & 1)))
            for y, k in edges:
                z = list(pot[x])
                z[k] += 1
                if y in pot:
                    residual.add(tuple(a-b for a, b in zip(z, pot[y])))
                else:
                    pot[y] = tuple(z)
                    stack.append(y)
    return rank(sorted(residual)), minima


reps = {}
for m in range(1, 9):
    rb, words = loops(m, False)
    rh, left = loops(m, True)
    assert len(words) == 2 and len(left) == 1
    assert rb == max(0, 4*(m-1)-m)
    assert rh-rb == (2 if m > 1 else 1)
    for w in words:
        for k in reps:
            assert all(w[i:i+k] in reps[k] for i in range(m+1-k))
    reps[m] = words
    print("length", m, "bulk components", len(words), "bulk row rank", rb,
          "extra left rank", rh-rb)


def cut_test(n):
    # Pair moves plus facilitated duplicates. The latter do not commute
    # with all other moves. The mask pairs are not required to commute.
    steps = [(3 << i, 0, i, i+1) for i in range(n-1)]
    steps += [(3 << i, 1 << (i-1), i-1, i+1) for i in range(1, n-1)]
    steps += [(1, 0, 0, 0), (1 << (n-1), 0, n-1, n-1)]
    cut = [e for e in steps if e[2] < 1 or e[3] >= n-1]
    core = n//2 - 1
    target = next(e for e in steps if e[2:]==(core, core+1))
    labels = range(1 << n)
    # The parity term is undetectable within the block. It makes the
    # omitted-edge source depend on each spin in the interior.
    def phi(x):
        return 37*(-1)**sum(x >> i & 1 for i in range(1,n-1)) + sum(
            i*(-1)**(x >> i & 1) for i in range(1,n-1))

    def laplace(terms, f):
        return [sum(2*(f[x]-f[x ^ mask]) for mask, ctrl, lo, hi in terms
                    if not ctrl or x & ctrl) for x in labels]

    b = laplace(cut, [phi(x) for x in labels])
    assert any(b[x] != b[x ^ (1 << core)] for x in labels)
    assert any(b[x] != b[x ^ (1 << (core+1))] for x in labels)
    # An omitted-label source is invariant under all interior moves
    # whose windows miss its window. Iterate the support of move defects.
    def meet(u, v):
        return u[2] <= v[3] and v[2] <= u[3]
    active = {u for u in steps if any(meet(u,v) for v in cut)}
    first_possible = None
    first_actual = None
    for k in range(n):
        for u in steps:
            mask, ctrl, lo, hi = u
            defect = any(b[x] != b[x ^ mask] for x in labels
                         if not ctrl or x & ctrl)
            if defect:
                assert u in active
                if u == target and first_actual is None:
                    first_actual = k
        if target in active and first_possible is None:
            first_possible = k
        if first_actual is not None:
            break
        active |= {u for u in steps if any(meet(u,v) for v in active)}
        b = laplace(steps, b)
    assert 0 < first_possible <= first_actual
    print("width", n, "first allowed and observed Laplacian powers",
          first_possible, first_actual)


for size in [10, 12, 14]:
    cut_test(size)

# Exact unstable scalar recursion. A fit at the far end can be large
# despite exponentially small physical-end error.
for length in [12, 30, 60]:
    wave = [Fraction(2**i, 2**length) for i in range(length+1)]
    assert all(b == 2*a for a,b in zip(wave, wave[1:]))
    assert wave[-1] == 1 and max(wave[:length//2+1]) == Fraction(1,2**(length//2))
    print("unstable length", length, "initial", wave[0],
          "first-half error to zero", wave[length//2])
