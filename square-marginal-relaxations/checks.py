"""Deterministic local-law, defect-count and projection checks. All discrete arithmetic."""
import collections
import fractions
import itertools
import platform
import random

print("Python", platform.python_version(), "seed 251215")
rng = random.Random(251215)

def tile_row(z):
    p, q = (2, 1) if z < 3 else (1, 3)
    t = p*z/q
    assert 1 <= t < 6
    before = None
    for i in range(-20, 21):
        floor = lambda w: w.numerator//w.denominator
        c = p*floor(i*z)-q*floor(i*t)
        d = p*floor((i+1)*z)-q*floor((i+1)*t)
        x = floor((i+1)*z)-floor(i*z)
        y = floor((i+1)*t)-floor(i*t)
        assert c == before or before is None
        assert abs(c) <= 4 and abs(d) <= 4 and p*x+c-d == q*y
        assert 1 <= x <= 6 and 1 <= y <= 6
        before = d
    return t

z = fractions.Fraction(1)
for _ in range(150):
    z = tile_row(z)
print("Wang plane construction: 150 rows x 41 columns passed")

def axis(r):
    for pos, x, bits in itertools.product(range(r), range(2), range(1 << r)):
        yield tuple((int(i == pos), x ^ int(i > pos), (bits >> i) & 1) for i in range(r))

def rule(a, b):
    return a[0] and b[0] and (a[2]^b[2]) != a[1]*b[1]

for r in range(2, 6):
    valid = [(a, b) for a, b in itertools.product(axis(r), repeat=2)
             if not any(rule(x, y) for x, y in itertools.product(a, b))]
    assert len(valid) == r*r*2**(2*r+1)
    assert sum(a[0][0]*b[0][0] for a, b in valid)*r*r == len(valid)
    # Matching opposite single-step shifts in either axis implies arbitrary rectangle overlaps.
    for k in (0, 1):
        projections = []
        for i in (0, 1):
            projections.append(collections.Counter(
                (pair[k][i:i+r-1], pair[1-k]) for pair in valid))
        assert projections[0] == projections[1]
    print("r=%d exact marked law on %d assignments, overlaps and reward passed" % (r, len(valid)))

def charge_test(g, L):
    east, north = (1, 0), (0, 1)
    def move(p, i, j):
        return (p[0]+i) % L, (p[1]+j) % L
    bad_site = {p for p, t in g.items() if t is not None and rule(*t)}
    bad_edges = set()
    for p, a in g.items():
        for k, d in enumerate((east, north)):
            b = g[move(p, *d)]
            if a is None or b is None:
                bad = a != b
            else:
                bad = a[1-k] != b[1-k] or b[k][1] != a[k][1]^a[k][0]
            if bad:
                bad_edges.add((p, d))
    def marked(p, k):
        return g[p] is not None and g[p][k][0]
    assigned = collections.Counter()
    for p in g:
        if not (marked(p, 0) and marked(p, 1)):
            continue
        w = next(i for i in range(1, L+1) if marked(move(p, i, 0), 0))
        h = next(j for j in range(1, L+1) if marked(move(p, 0, j), 1))
        pts = set()
        for i, j in itertools.product(range(w+1), range(h+1)):
            q = move(p, i, j)
            if q in bad_site:
                pts.add((i, j))
            for d in (east, north):
                if i+d[0] <= w and j+d[1] <= h and (q, d) in bad_edges:
                    pts.update(((i, j), (i+d[0], j+d[1])))
        assert pts
        i, j = min(pts, key=lambda t: (sum(t), t[0]))
        q = move(p, i, j)
        assigned[q] += 1
        assert assigned[q] <= 4
        if i:
            assert i == next(a for a in range(1,L+1) if marked(move(q, -a, 0), 0))
        if j:
            assert j == next(a for a in range(1,L+1) if marked(move(q, 0, -a), 1))
    assert sum(assigned.values()) <= 8*(len(bad_edges)+len(bad_site))
    return sum(assigned.values())

tested = 0
for L in range(2, 10):
    sites = list(itertools.product(range(L), repeat=2))
    for _ in range(250):
        def sample_axis():
            bit = rng.randrange(2)
            out = []
            for j in range(L):
                flag = rng.randrange(2)
                out.append((flag, bit, rng.randrange(2)))
                bit ^= flag
            return out
        a, b = sample_axis(), sample_axis()
        grid = {(i, j): (a[i], b[j]) for i,j in sites}
        for __ in range(rng.randrange(1+L*L)):
            grid[rng.choice(sites)] = rng.choice((None, (rng.choice(a), rng.choice(b))))
        tested += charge_test(grid, L)
print("2000 tori with L=2..9 and", tested, "charged crossings passed (no tile defects used)")

# Include singleton faces twice. Restrict to nonempty supports.
L, m = 12, 3
boxes = []
for x, y, w, h in itertools.product(range(L), range(L), range(1,m+1), range(1,m+1)):
    px = [(x+i)%L for i in range(w)]
    py = [(y+i)%L for i in range(h)]
    points = set(itertools.product(px,py))
    faces = [{p for p in points if p[k]==v} for k, arr in enumerate((px,py))
             for v in (arr[0],arr[-1])]
    boxes.append((points, [points.difference(*[faces[j] for j in range(4) if mask>>j&1])
                           for mask in range(16)]))
window = list(itertools.product([11,0,1], repeat=2))
for mask in range(1,1<<9):
    support = {x for i,x in enumerate(window) if mask>>i&1}
    values = [sum((-1)**j.bit_count() for j, region in enumerate(sub) if support <= region)
              for points, sub in boxes if support <= points]
    assert all(x in (0,1) for x in values) and sum(values)==1
print("All 511 nonempty supports of a wrapping 3x3 square passed face inversion")
print("PASS. The strip transport, norm estimates and thermodynamic limit are analytic.")
