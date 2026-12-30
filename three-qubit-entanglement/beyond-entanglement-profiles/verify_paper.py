"""Offline finite certificate adapted from the E7 independent audit, revision 1. Run with python3 -B, assertions on."""
import os

THREADS = ("OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "OPENBLAS_NUM_THREADS",
           "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "VECLIB_NUM_THREADS",
           "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS", "NUMEXPR_MAX_THREADS")
for key in THREADS:
    os.environ[key] = "1"

import ast
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent


def gate():
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert all(os.environ[k] == "1" for k in THREADS)
    tree = ast.parse(Path(__file__).read_bytes())
    bad = {"float", "complex", "Decimal", "numpy", "scipy", "mpmath", "sympy",
           "truediv", "__truediv__", "eval", "exec", "__import__", "pow"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str, type(None))
        if isinstance(node, (ast.Name, ast.Attribute)):
            assert getattr(node, "id", getattr(node, "attr", None)) not in bad
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert not isinstance(node.right, ast.UnaryOp)
        if isinstance(node, ast.Import):
            assert {a.name for a in node.names} <= {"os", "ast"}
        if isinstance(node, ast.ImportFrom):
            allowed = {"collections": {"Counter"}, "fractions": {"Fraction"},
                       "functools": {"lru_cache"}, "hashlib": {"sha256"},
                       "itertools": {"combinations", "permutations", "product"},
                       "math": {"comb", "gcd", "lcm"}, "pathlib": {"Path"}}
            assert not node.level and {a.name for a in node.names} <= allowed[node.module]
    print("PASS AST, exact arithmetic, threads=1")
# Dense arithmetic in Z[r] for r^2 = -1 or 2. No eigenvalue routine.
Z, E, I = (0, 0), (1, 0), (0, 1)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(n, a):
    return n*a[0], n*a[1]


def mul(a, b, r=-1):
    return a[0]*b[0]+r*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def bar(a):
    return a[0], -a[1]


def norm(a):
    return a[0]**2+a[1]**2


def trans(a):
    return [list(row) for row in zip(*a)]


def adj(a):
    return [[bar(x) for x in row] for row in trans(a)]


def total(seq):
    t = Z
    for x in seq:
        t = add(t, x)
    return t


def mm(a, b, r=-1):
    assert len(a[0]) == len(b)
    cols = trans(b)
    return [[total(mul(x, y, r) for x, y in zip(row, col)) for col in cols] for row in a]


def diag(values):
    return [[x if i == j else Z for j in range(len(values))] for i, x in enumerate(values)]


def tr(a):
    return total(row[i] for i, row in enumerate(a))


def shift(a, c):
    return [[add(x, (c, 0)) if i == j else x for j, x in enumerate(row)]
            for i, row in enumerate(a)]


def exact(n, d):
    q, rem = divmod(n, d)
    assert not rem
    return q


def char(a, r=-1):
    """Faddeev-LeVerrier, descending coefficients, final matrix must vanish."""
    b = diag([E]*len(a))
    coeffs = [1]
    for k in range(1, len(a)+1):
        c = mm(a, b, r)
        real, extra = tr(c)
        assert not extra
        coeffs.append(exact(-real, k))
        b = shift(c, coeffs[-1])
    assert all(x == Z for row in b for x in row)
    return tuple(coeffs)


def polynomial(*factors):
    p = [1]
    for f in factors:
        q = [0]*(len(p)+len(f)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(f):
                q[i+j] += x*y
        p = q
    return tuple(p)


def two(k):
    return Q(1, 1 << k)


def local_probes():
    # Zero extension and multiplicativity at t=pi/(2 ln 4), up to global phase.
    def spectral(a):
        if a == 0:
            return Z
        b = E
        while a != 1:
            a = exact(a, 4)
            b = mul(b, (0, 2))
        return b
    eig = [4, 1, 1, 0]
    for a, b in product(eig, repeat=2):
        assert norm(spectral(a)) == a and spectral(a*b) == mul(spectral(a), spectral(b))
    rot = [[(5, 0), Z, Z, Z], [Z, (3, 0), (0, 4), Z],
           [Z, (0, 4), (3, 0), Z], [Z, Z, Z, (5, 0)]]
    root = diag(list(map(spectral, eig)))
    assert mm(mm(rot, root), adj(rot)) == diag([scale(25, spectral(x)) for x in eig])
    for k in (1, 7, 40, 500):
        assert two(k)**2 == Q(1, 4**k)
    # Two noncommuting, rank-deficient marginals with eigenvalues (16,1,0)/17.
    # V below is 25 times a 3 by 2 isometry. K is its top compression.
    v = [[(15, 0), (0, 12)], [(0, 20), (9, 0)], [Z, (20, 0)]]
    assert mm(adj(v), v) == diag([(625, 0)]*2)
    k = v[:2]
    r = diag([(16, 0), E, Z])
    t = mm(mm(v, diag([(16, 0), E])), adj(v))
    assert mm(r, t) != mm(t, r)
    def pairing(left, right):
        return total(scale(norm(k[i][j]), mul(bar(left[i]), right[j]))
                     for i, j in product(range(2), repeat=2))
    d = 17*625
    s = [(4, 0), E]
    f0, tmp = pairing(s, s)
    assert not tmp and f0 < d
    uv = mm(mm(diag(s), k), diag(s))
    det = char(uv)[-1]
    # The trace norm squared is Frobenius norm squared plus twice |det|.
    assert 0 < sum(norm(x) for row in uv for x in row)+2*abs(det) < 17*f0
    fp = pairing([(8, 0), E], [(2, 0), E])[0]
    fm = pairing([(2, 0), E], [(8, 0), E])[0]
    assert f0*f0 <= fp*fm and max(fp, fm) <= d
    phase = [(0, 4), E]
    rt = diag(phase+[Z])
    tt = mm(mm(v, diag(phase)), adj(v))
    ft = tr(mm(adj(rt), tt))
    assert ft == pairing(phase, phase) and ft[1] and norm(ft) <= d*d
    assert tr(mm(rt, rt)) != tr(mm(adj(rt), rt)) == (17, 0)
    # A strict 3 by 2 contraction and its two common-space embeddings.
    x = mm(v, diag([(3, 0), (4, 0)]))
    u = x + diag([(100, 0), (75, 0)])
    w = diag([(125, 0)]*3)+[[Z]*3]*2
    assert mm(adj(u), u) == diag([(125**2, 0)]*2)
    assert mm(adj(w), w) == diag([(125**2, 0)]*3)
    assert mm(adj(w), u) == [[scale(125, a) for a in row] for row in x]
    # Bad mutations: 2I, a one-point cancellation, branch-dependent input
    # truncation, and Q,D in the wrong order for X=diag(10,1), Q=|+><+|.
    assert norm(mul((2, 0), E)) > 1
    for phase, want in ((E, (4, 0)), (I, Z)):
        l = diag([scale(2, phase), E])
        h = diag([E, scale(2, phase)])
        assert tr(mm(adj(l), h)) == want  # divide by 5; swapped probabilities 4:1
    q, cut, xx = [[E, E], [E, E]], diag([Z, E]), diag([(10, 0), E])
    assert 1+Q(norm(q[1][0]), 4) > 1  # measure Z, input |0>, P0=|0><0|, P1=|+><+|
    good, bad = (mm(mm(a, b), xx) for a, b in ((q, cut), (cut, q)))
    assert sum(norm(x) for row in good for x in row) == 2 < 4 < sum(norm(x) for row in bad for x in row) == 101
    print("PASS lift probes: zero, degeneracy, product, rectangle, noncommutation, mutations")


# Reshape all computational basis amplitudes, keeping the requested order.
def flatten(vector, keep):
    n = len(vector).bit_length()-1
    assert len(vector) == 1 << n
    rest = [i for i in range(n) if i not in keep]
    def pack(bits, positions):
        out = 0
        for pos in positions:
            out = 2*out+bits[pos]
        return out
    a = [[Z]*(1 << len(rest)) for _ in range(1 << len(keep))]
    for bits, z in zip(product((0, 1), repeat=n), vector):
        a[pack(bits, keep)][pack(bits, rest)] = z
    return a


def marginal(vector, keep):
    a = flatten(vector, keep)
    return mm(a, adj(a))


def lift(vector, keep, phase):
    # Diagonalize the SMALL complement Gram. Form both projectors from the
    # lifted right eigenvectors; do not use the paper's projector polynomials.
    a = flatten(vector, keep)
    g = mm(adj(a), a)
    q = exact(tr(g)[0], 5)
    assert q > 0 and char(g) == (1, -5*q, 4*q*q)
    projectors = []
    for h, weight in ((4, scale(2, phase)), (1, E)):
        col = next(c for c in trans(shift(g, -(5-h)*q)) if any(map(norm, c)))
        y = [[s] for s in col]
        assert mm(g, y) == [[scale(q*h, s)] for s in col]
        u = mm(a, y)
        den = sum(norm(b[0]) for b in u)
        assert den == h*q*sum(map(norm, col))
        projectors.append((mm(u, adj(u)), den, weight))
    common = lcm(*(den for _, den, _ in projectors))
    n = len(a)
    w = [[total(scale(exact(common, den), mul(m[i][j], weight))
                for m, den, weight in projectors) for j in range(n)] for i in range(n)]
    raw, row = mm(a, adj(a)), mm(w, adj(w))
    raw2 = mm(raw, raw)
    for i, j in product(range(n), repeat=2):
        assert scale(q, row[i][j]) == scale(common**2, raw[i][j])
        for (p, den, _), (a2, a1, div) in zip(projectors, ((1, -1, 12), (-1, 4, 3))):
            num = add(scale(a2, raw2[i][j]), scale(a1*q, raw[i][j]))
            assert scale(den, num) == scale(div*q*q, p[i][j])
    coeff = [value for line in w for value in line]
    fac = gcd(*(t for pair in coeff for t in pair))
    return [(exact(x, fac), exact(y, fac)) for x, y in coeff]


def second(w, swapped=False):
    vv = lift(w, (2, 0, 1) if swapped else (0, 2, 3), E)
    mat = marginal(vv, (2, 5))
    n, rem = tr(mat)
    assert n > 0 and not rem
    return [[(exact(25920*x, n), exact(25920*y, n)) for x, y in row] for row in mat]


# Independent minus-log enclosure: geometric integral series on [1/2,1].
TERMS = 72
LC = lcm(*range(1, TERMS+1))


def integral(p):
    assert Q(1, 2) <= p <= 1
    r = 1-p
    a, b = r.numerator, r.denominator
    t, power = 0, 1
    for j in range(TERMS, 0, -1):
        t = a*(t+power*(LC//j))
        power *= b
    low = Q(t, LC*power)
    return low, low+Q(a**(TERMS+1), (TERMS+1)*power*(b-a))


LOG2 = integral(Q(1, 2))


@lru_cache(None)
def neglog(p):
    assert 0 < p <= 1
    k = 0
    while 2*p < 1:
        k += 1
        p *= 2
    lo, hi = integral(p)
    return lo+k*LOG2[0], hi+k*LOG2[1]


def sign_at(poly, p):
    a, b = p.numerator, p.denominator
    t, power = 0, 1
    for coeff in poly:
        t = a*t+power*coeff
        power *= b
    return (t > 0)-(t < 0)


def trace_sum(mat):
    # Newton recurrence for tr[(25920 I-M)^j], no entropy diagonalization.
    d = 25920
    c = char(shift([[scale(-1, z) for z in row] for row in mat], d))
    sums = [4]
    for k in range(1, 258):
        v = -k*c[k] if k <= 4 else 0
        v -= sum(c[j]*sums[k-j] for j in range(1, min(k, 5)))
        assert 0 < v < d*sums[-1]
        sums.append(v)
    low = sum(Q(d*sums[k]-sums[k+1], k*d**(k+1)) for k in range(1, 257))
    return low, low+Q(sums[257], 257*d**257)


def entropy(mat, roots, lower, upper):
    c = char(mat)
    left = right = 0
    prev = 0
    for i, k in enumerate(roots):
        a, b = Q(k, 10**8), Q(k+1, 10**8)
        assert prev < a < b < 1 and a-two(18) > Q(1, 20)
        prev = b
        s = 1-2*(i % 2)
        assert sign_at(c, 25920*a) == s == -sign_at(c, 25920*b)
        for _ in range(32):
            mid = (a+b)*Q(1, 2)
            sign = sign_at(c, 25920*mid)
            assert sign
            if sign == s:
                a = mid
            else:
                b = mid
        left += a*neglog(b)[0]
        right += b*neglog(a)[1]
    low, high = trace_sum(mat)
    assert Q(lower, 10**6) < min(low, left) <= max(low, left) <= min(high, right)
    assert max(high, right) < Q(upper, 10**6)
    print("char(M)", c, "roots +- -+ +- -+; entropy times 10^15 in",
          (left*10**15)//1, -((-right*10**15)//1))
    return left, right


def partial_transpose(mat):
    return [[mat[2*(i//2)+j%2][2*(j//2)+i%2] for j in range(4)] for i in range(4)]


def odd_witness(vector):
    # Try the chiral pair as a qubit counterexample to the stronger claim.
    a, b, r = (marginal(vector, keep) for keep in ((0,), (1,), (0, 1)))
    assert char(partial_transpose(r))[-1] < 0
    def contract(x, swap):
        def loc(i, k):
            return 2*k+i if swap else 2*i+k
        return [[total(mul(r[loc(i, k)][loc(j, l)], x[l][k])
                       for k, l in product(range(2), repeat=2)) for j in range(2)] for i in range(2)]
    return tr(mm(mm(a, contract(b, False)), contract(contract(a, True), False)))


def chiral():
    psi = [E, Z, Z, Z, I, E, E, E]
    phi = list(map(bar, psi))
    assert odd_witness(psi) == (4049, 1) and odd_witness(phi) == (4049, -1)
    for v in (psi, phi):
        assert [char(marginal(v, (i,))) for i in range(3)] == [(1, -5, k) for k in (3, 4, 4)]
        assert [v[i] for i in (0, 2, 1, 3, 4, 6, 5, 7)] == v
    w, z = (lift(v, (0, 1), I) for v in (psi, phi))
    assert flatten(w, (0, 1)) == trans(flatten(z, (0, 1)))
    for size in (1, 2):
        for keep in combinations(range(4), size):
            assert char(marginal(w, keep)) == char(marginal(z, keep))
    x, y = second(w), second(z)
    specs = [(10817, (3063, 3146), 4565, 4735, (493, -1932), (2121, 2038), 5633),
             (10881, (2979, -2886), 4557, 4671, (357, 1764), (2205, -2298), 5697)]
    for mat, (a, b, c, d, e, f, g) in zip((x, y), specs):
        assert mat == [[(a, 0), b, bar(b), (c, 0)], [bar(b), (d, 0), e, bar(f)],
                       [b, bar(e), (d, 0), f], [(c, 0), f, bar(f), (g, 0)]]
    ax = entropy(x, (6252212, 10680581, 12553292, 70513912), 919074, 919076)
    ay = entropy(y, (5290291, 11451833, 13234376, 70023498), 920827, 920829)
    assert ay[0]-ax[1] > Q(1751, 10**6) > Q(1, 600)
    assert char(x) != char(y)
    assert char(x) == (1,-25920,158456248,-357612288768,266809382411536)
    assert char(y) == (1,-25920,159981048,-358024520448,253420597839888)
    assert second(z, True) == x and second(w, True) == y
    minus = [second(lift(v, (0, 1), bar(I))) for v in (psi, phi)]
    assert minus == [trans(y), trans(x)]
    assert len({char(second(lift(v, (0, 1), E))) for v in (psi, phi)}) == 1
    print("PASS chiral; zero or unilateral time flip kills gap; bilateral keep-swap reverses it")


# Construct every E and tangent to E as actual sparse Kronecker products.
def walsh(i, j):
    return 1-2*((i & j).bit_count() % 2)


def kron_to(out, a, b, weight):
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[(i, k), (j, l)] += weight*x*y


def cubic():
    d, L, m = 26, 8, 3
    sites, ids = range(6), range(4)
    cells = list(product(range(3), range(3, 6)))
    probes = [(j, c) for j in range(1, 4) for c in cells[:-1]]
    h = len(probes)
    assert h == 24 and d == 6*m+L
    mark = [(12, 13), (20, 21), (22, 23), (24, 25)]
    p, q = (37, 41, 43, 47, 53, 59), (61, 67, 71, 73)
    assert len(set(p+q)) == 10 and all(t % 2 and all(t % i for i in range(2, t)) for t in p+q)
    assert sum(Q(1, t*(L+2)) for t in p) < Q(1, 2*d)
    rows = []
    for l in sites:
        u = [0]*d
        u[l], u[6+l] = 1, -1
        u[12:20] = [walsh(l+1, k) for k in range(L)]
        assert not sum(u)
        rows.append(u)
    for i, j in product(sites, repeat=2):
        assert sum(a*b for a, b in zip(rows[i], rows[j])) == (L+2)*(i == j)
    den = lcm(d, *((L+2)*t for t in p))
    base = exact(den, d)
    nodes = {}
    for u in product((-1, 1), repeat=6):
        dd = {(i, j): base+sum(u[l]*rows[l][i]*rows[l][j]*exact(den, (L+2)*p[l])
                               for l in sites) for i, j in product(range(d), repeat=2)}
        assert 2*min(dd.values()) > base and max(dd.values()) < den
        nodes[u] = {ij: x*x for ij, x in dd.items()}
    # A0 = 6 sqrt(2) X0; Aj = 2 Xj. Keep both tensor orders, including
    # the dependent last cell, until after the z character projection.
    matrices = [{pos: (3 if j == 0 else walsh(k, j)) for k, pos in enumerate(mark)} for j in ids]
    matrices[0].update(dict.fromkeys(cells, 2))
    sizes = [72, 4, 4, 4]
    for i, j in product(ids, repeat=2):
        dot = sum(x*matrices[j].get(pos, 0) for pos, x in matrices[i].items())
        assert dot == sizes[i]*(i == j)
    common = lcm(*(s*t for s, t in zip(sizes, q)))
    weights = [exact(common, s*t) for s, t in zip(sizes, q)]
    parts = [Counter() for _ in ids]
    for j in ids:
        kron_to(parts[j], matrices[j], matrices[j], weights[j])
    support = set().union(*parts)
    assert not ({i for i, _ in support} & {j for _, j in support})
    tangents = []
    for j, cell in probes:
        b = {cell: 2, cells[-1]: -2}
        assert all(sum(x*a.get(pos, 0) for pos, x in b.items()) == 0 for a in matrices)
        der = Counter()
        kron_to(der, b, matrices[j], weights[j])
        kron_to(der, matrices[j], b, weights[j])
        assert len(der) == 16 and der.keys() <= support
        tangents.append(der)
    cross = {(j, col): Counter() for j in range(1, 4) for col in range(h)}
    for z in product((-1, 1), repeat=4):
        e = {ij: sum(z[j]*parts[j][ij] for j in ids) for ij in support}
        for col, ((k, _), der) in enumerate(zip(probes, tangents)):
            for ij, value in der.items():
                v = 2*e[ij]*value*z[k]*z[0]
                for j in range(1, 4):
                    cross[j, col][ij] += v*z[j]
    zden = 16*common**2
    @lru_cache(None)
    def kernel(x, y):
        # x,y are integer squared nodes, both scaled by den^2.
        lx, ux = neglog(Q(x, den**2))
        if x == y:
            return 2-ux, 2-lx
        ly, uy = neglog(Q(y, den**2))
        return sorted((1+(-x*ux+y*ly)*Q(1, x-y), 1+(-x*lx+y*uy)*Q(1, x-y)))
    assert kernel(base**2, base**2)[0] < 0
    diag_bounds, signs = [], Counter()
    for row, (j, (a, b)) in enumerate(probes):
        corners = []
        for s, t in product((-1, 1), repeat=2):
            u = [1]*6
            u[a], u[b] = s, t
            corners.append((s*t, nodes[tuple(u)]))
        for col, (k, _) in enumerate(probes):
            formal = Counter()
            for sign, table in corners:
                for (r, c), val in cross[j, col].items():
                    formal[tuple(sorted((table[r], table[c])))] += sign*val
            nz = {key: value for key, value in formal.items() if value}
            if row != col:
                assert not nz
                continue
            assert j == k and len(nz) == 4
            low = high = 0
            for pair, value in nz.items():
                fac = Q(value, zden)
                assert abs(fac) == Q(2, m*4*q[0]*q[j])
                l, u = sorted(fac*v for v in kernel(*pair))
                low += l
                high += u
            # Second, logarithm-free bound by the signed rectangular area.
            xi, yi = (a, mark[0][0]), (b, mark[0][1])
            first, last = corners[0][1], corners[-1][1]
            area = (last[xi]-first[xi])*(last[yi]-first[yi])
            sides = (first[xi], first[yi], last[xi], last[yi])
            lo, hi = sorted(-area*Q(2, 6*m*4*q[0]*q[j]*edge**2) for edge in (min(sides), max(sides)))
            assert lo < low <= high < hi and lo*hi > 0
            signs[1 if low > 0 else -1] += 1
            diag_bounds.append(min(abs(lo), abs(hi)))
    assert len(diag_bounds) == h and signs == {-1: 15, 1: 9}
    # Beyond the leading jet: uniform resolvent remainder at a concrete eps.
    # ||E||, ||E'|| <= 1, A0 >= a0 I, Delta <= 3 eps. See audit report.
    assert sum(Q(1, t) for t in q) < 1 and all(8 < t*t for t in q[1:])
    eps, inv = two(80), (2*d)**2
    row_error = 4*h*d*d*(8*inv+36*inv**2)*eps
    assert 6*eps*inv < 1 and row_error < Q(1, 10**10) < Q(1, 10**8) < min(diag_bounds)
    # Mutant: move both special markers outside T; nodes become constant.
    assert all(not sum(block.values()) for block in cross.values())
    # Mutant: keep norm and cell zero unchanged, destroy other cell entries.
    corrupt = matrices[0].copy()
    for cell, x in zip(cells[1:5], (4, 0, 0, 0)):
        corrupt[cell] = x
    assert sum(t*t for t in corrupt.values()) == 72 and corrupt[cells[0]] == 2
    assert corrupt[cells[2]] == 0 != corrupt[cells[-1]]
    assert all(corrupt[pos] == matrices[0][pos] for pos in mark)
    assert sum(x*corrupt.get(pos, 0) for pos, x in {cells[2]: 1, cells[-1]: -1}.items()) == -2
    for dim in range(25, 4097):
        m0 = (dim-5)//10
        size = 6*m0+(1 << (2*m0).bit_length())
        h0 = m0*(m0*m0-1)
        assert 3*m0+2 <= size <= 10*m0 <= dim-5 and 6*dim*(h0//(12*dim)) < h0
        assert h0-2*(dim-1)-15 == h0-3*(dim-1)-15+dim-1
    print("PASS Jacobian 24x24: 552 formal zeros, diagonal signs (Tr f)", dict(signs),
          "min > 1e-8, row remainder < 1e-10 at eps=2^-80")


def gate_cost_probe():
    # A rank-one support rotated off its old line has no positive mixture
    # fraction there: det(25 sigma - t |0><0|) is negative for every t>0.
    u = [[(4, 0), (-3, 0)], [(3, 0), (4, 0)]]
    rho = diag([E, Z])
    sigma25 = mm(mm(u, rho), adj(u))
    assert mm(adj(u), u) == diag([(25, 0)]*2)
    for t in (1, 5, 25):
        bad = [r[:] for r in sigma25]
        bad[0][0] = add(bad[0][0], (-t, 0))
        assert char(bad)[-1] == -9*t
    # On the two eigenspaces of the product reflection. Each outcome is
    # (cos(theta) I +/- i sin(theta) P) times one half; correct a wrong sign.
    a = (4, 3)
    for j in range(6):
        for b in (a, bar(a)):
            assert mul(mul(b, b), bar(b)) == scale(norm(b), b)
            assert sum(Q(norm(z), 4*norm(b)) for z in (b, bar(b))) == Q(1, 2)
        a = mul(a, a)
    for j in range(1, 12):
        assert sum(two(k+1) for k in range(j))+two(j) == 1
    print("PASS support mismatch and gate correction probes")


# Qutrit checks use integer entries of A = 4 rho and a polynomial for 4 sqrt(rho).
STAR = ((0, 0, 0), (1, 1, 0), (2, 0, 1), (0, 2, 2))
PATH = ((0, 0, 0), (1, 1, 0), (0, 2, 1), (2, 2, 2))
LABS = list(permutations(range(3)))
EDGES = list(combinations(range(3), 2))
TABLE = (("0011", "0220"), ("0021", "0210"), ("0022", "0110"),
         ("0011", "0222"), ("0122", "0010"), ("0021", "1022"))


def edge_data(state, i, j):
    t = 3-i-j
    a = [[0]*9 for _ in range(9)]
    for x, y in product(state, repeat=2):
        if x[t] == y[t]:
            a[3*x[i]+x[j]][3*y[i]+y[j]] += 1
    return a


def flags(a):
    (x, y), = [(i, j) for i, j in combinations(range(9), 2) if a[i][j]]
    ii, jj = [x//3, y//3], [x % 3, y % 3]
    assert ii[0] != ii[1] and jj[0] != jj[1]
    label = {3*r+c: 3*i+j for i, r in enumerate(ii) for j, c in enumerate(jj)}
    noise = [i for i in range(9) if a[i][i] and i not in label]
    assert len(noise) == 2
    # Forward: project both labs, relabel success, reset everything else to 22.
    out = [[0]*9 for _ in range(9)]
    for i, j in product(range(9), repeat=2):
        if i in label and j in label:
            out[label[i]][label[j]] = a[i][j]
        elif i == j:
            out[8][8] += a[i][i]
    assert out == [[int(i in (0, 4) and j in (0, 4))+2*(i == j == 8)
                    for j in range(9)] for i in range(9)]
    # Backward: map the Bell support back, split the failure coin in half.
    rev = [[0]*9 for _ in range(9)]
    for i, j in product(label, repeat=2):
        rev[i][j] = out[label[i]][label[j]]
    for i in noise:
        rev[i][i] = exact(out[8][8], 2)
    assert rev == a
    def words(indices):
        return ''.join(str(i//3)+str(i % 3) for i in indices)
    return words((x, y)), words(noise)


def realign(a):
    indices = range(9)
    sq = [[sum(a[i][k]*a[k][j] for k in indices) for j in indices] for i in indices]
    s = [[(4*a[i][j]-2*sq[i][j], sq[i][j]-a[i][j]) for j in indices] for i in indices]
    assert mm(s, s, 2) == [[(4*x, 0) for x in row] for row in a]
    z = [[s[3*(i//3)+j//3][3*(i % 3)+j % 3] for j in indices] for i in indices]
    c = char(mm(z, trans(z), 2), 2)
    opts = {"S": (4, 4, [(1, -8)]), "M": (5, 2, [(1, -6)]*2),
            "T": (4, 3, [(1, -10, 8)])}
    found, = [k for k, (n, l, rem) in opts.items()
              if polynomial(*([(1, 0)]*n+[(1, -2)]*l+rem)) == c]
    return found


def qutrit():
    counts = Counter()
    placements = []
    for idx, state in enumerate((STAR, PATH)):
        for perm in LABS:
            data = [tuple(x[i] for i in perm) for x in state]
            if not idx:
                assert any({tuple(f[i][s[i]] for i in range(3)) for s in data} == set(STAR)
                           for f in product(LABS, repeat=3))
            types = []
            for i, j in EDGES:
                assert len({(x[i], x[j]) for x in data}) == 4
                assert sorted(Counter(x[3-i-j] for x in data).values()) == [1, 1, 2]
                a = edge_data(data, i, j)
                pair, noise = flags(a)
                if perm == LABS[0]:
                    assert (pair, noise) == TABLE[3*idx+EDGES.index((i, j))]
                kind = realign(a)
                assert kind == ("S" if not idx else "M" if {perm[i], perm[j]} == {1, 2} else "T")
                counts[kind] += 1
                types.append(kind)
            if idx:
                placements.append(types.index("M"))
    assert counts == {"S": 18, "M": 6, "T": 12}
    for n in range(1, 6):
        for seq in product(placements, repeat=n):
            assert 3*max(Counter(seq).values()) >= n
    # A single lab's flag need not suffice; inserting |011> contaminates AB.
    a = edge_data(PATH, 0, 1)
    assert sum(a[i][i] for i in range(6)) == 3
    bad = edge_data((PATH[0], PATH[1], (0, 1, 1), PATH[3]), 0, 1)
    assert sum(bad[i][i] for i in (0, 1, 3, 4)) == 3
    # Explicit subset mixture for each Bell branch through three copies.
    for j in range(4):
        d = 2**j
        for k in range(1, d+2):
            size = min(d, k)
            rows = [0]*d
            for subset in combinations(range(d), size):
                for i in subset:
                    rows[i] += size
            assert all(Q(x, comb(d, size)*size) == Q(size, d) for x in rows)
    for n in range(1, 33):
        assert sum(j*comb(n, j) for j in range(n+1)) == n*2**(n-1)
    print("PASS 36 forward and reverse flags, nine-root polynomials", dict(counts))


def ppt2(a):
    # For real symmetric H: det(t I+H) has nonnegative coefficients iff H>=0.
    mat = partial_transpose(a)
    es = [sum(mat[i][i] for i in range(4))]
    for k in (2, 3, 4):
        val = 0
        for sites in combinations(range(4), k):
            for image in permutations(sites):
                sign = sum(x > y for x, y in combinations(image, 2)) % 2
                val0 = 1-2*sign
                for i, j in zip(sites, image):
                    val0 *= mat[i][j]
                val += val0
        es.append(val)
        if val < 0:
            return False
    return True


def qubit_attack():
    # All real signed supports modulo global sign. The continuous proof is separate.
    stats = Counter()
    for v in product((-1, 0, 1), repeat=8):
        if next((x for x in v if x), 0) != 1:
            continue
        stats['tested'] += 1
        dets = []
        for keep in EDGES:
            rows = flatten(v, keep)
            a = [[x*u+y*w for u, w in rows] for x, y in rows]
            if not ppt2(a):
                break
            x, y = trans(rows)
            dets.append(sum(t*t for t in x)*sum(t*t for t in y)-sum(s*t for s, t in rows)**2)
        else:
            assert len(set(dets)) == 1
            stats['full' if dets[0] else 'product'] += 1
    assert stats == {'tested': 3280, 'product': 64, 'full': 144}
    # Nonorthogonal B factors in |000> + |101> + |111>, AC goes NPT.
    witness = [E, Z, Z, Z, Z, E, Z, E]
    pt = partial_transpose(marginal(witness, (0, 2)))
    assert char([[pt[i][j] for j in (1, 2)] for i in (1, 2)]) == (1, 0, -1)
    print("PASS qubit hunt; all-edge PPT subset", dict(stats))


def rates():
    # pi between 3 and 4 (alternating arctan bound), natural logs throughout.
    assert 3 < 4*sum(Q(1-2*(i % 2), 2*i+1) for i in range(8)) < 4
    assert Q(2, 3) < LOG2[0] < LOG2[1] < Q(7, 10)
    assert 3 > 4*LOG2[1]*two(24) and 4 < (2-two(24))*4*LOG2[0]
    assert 4*4 < 32*LOG2[0] and neglog(Q(1, 20))[1] < 3
    assert Q(3, 25) > Q(1, 10) and 2*LOG2[1] < 2
    assert 85**2 < 7**2*36*5 and 2*28*two(24) < two(18)
    assert Q(1, 600)-24*two(18) > two(10)
    def end(g, width):
        return min(width**2*two(4), (g-2*width)*two(1))
    def sep(eta, v):
        return min(v*v*two(4), v, eta-6*v)
    weight = 2*two(24)*two(32)
    assert weight == two(55) and end(two(10), two(12)) == two(28)
    eta = two(28)*two(1)*weight*two(2)
    assert eta == two(86) and sep(eta, two(90)) == two(184) > 3*two(186)
    assert 4**2 < 17 < Q(17, 4)**2 and (5-Q(17, 4))*two(4) > two(5)
    assert 5*LOG2[1] < 4 and Q(11, 108) > two(4)
    assert 2*LOG2[0] > 1 and (4-3)*two(4)*2*LOG2[0] > two(4)  # even the end edges
    assert neglog(Q(2, 3))[0] > 0  # K=3/2 is not an integer budget
    # Unequal GHZ weights: a two-outcome LOCC from uniform to (1/4,3/4).
    p = (Q(1, 4), Q(3, 4))
    assert all(p[i]+p[1-i] == 1 for i in range(2))
    assert sum(a*neglog(a)[1] for a in p) < LOG2[0]
    assert end(Q(11, 324), two(6)) == two(16)
    b = sep(two(17), two(21))
    assert b == two(46) and 3**3 < 2**5 and 3**4 < 2**7
    alpha, beta = b*two(1), b*b*two(4)
    assert 0 < beta == alpha*two(49) < alpha < 1
    assert alpha*b >= 5*beta and alpha+beta <= min(b, Q(1, 4))
    # Linear pieces: m/n=0,1-b/5,1,2 and the slope at infinity.
    for ratio in (0, 1-b*Q(1, 5), 1, 2):
        bound = min(0, 5*max(0, 1-ratio)-b, Q(7, 4)-ratio)
        assert bound <= alpha*(1-ratio)-beta
    assert -1 < -alpha
    print("PASS exponent chains: eta 2^-86, F 2^-184; F 2^-46, all-length slopes")


def four_level():
    # Directly reduce the six physical bits. Entries of each marginal are scaled by 8.
    def put(v, bits, amp):
        pos = 0
        for bit in bits:
            pos = 2*pos+bit
        assert v[pos] == Z
        v[pos] = amp
    x = [Z]*64
    for i, j in product(range(2), repeat=2):
        put(x, (0,i,0,j,i,j), E)
        put(x, (1,j,1,i,i,j), E)
    for i,j in combinations(range(3),2):
        a = marginal(x, (2*i,2*i+1,2*j,2*j+1))
        assert mm(a,a) == [[scale(2,z) for z in row] for row in a]
        pt = [[a[4*(p//4)+q%4][4*(q//4)+p%4] for q in range(16)] for p in range(16)]
        if i == 0 and j == 1:
            roots = [1]*8+[2,-2]+[0]*6
            assert Q(sum(map(abs,roots)),8) == Q(3,2)
        else:
            roots = [1]*12+[-1]*4
        assert char(pt) == polynomial(*[(1,-k) for k in roots])
    for phase in (E, I, scale(-1,E), bar(I)):
        v = [Z]*64
        for i,j,k in product(range(2),repeat=3):
            put(v,(i,j,j,k,k,i),phase if i*j*k else E)
        for i,j in permutations(range(3),2):
            a = marginal(v, (2*i,2*i+1,2*j,2*j+1))
            assert tr(a) == (8,0) and mm(a,a) == [[scale(2,z) for z in row] for row in a]
            t = [[a[4*(p//4)+q//4][4*(p%4)+q%4] for q in range(16)] for p in range(16)]
            b = mm(t,adj(t))
            assert tr(mm(b,b)) == (8*(7+phase[0]),0)
    print("PASS four-level partial transposes and 24 ordered triangle moments")




def main():
    gate()
    local_probes()
    chiral()
    cubic()
    gate_cost_probe()
    qutrit()
    four_level()
    qubit_attack()
    rates()
    for name in ("paper.tex", "supplemental.tex", "references.tex", "verify_paper.py"):
        path = HERE.joinpath(name)
        if path.is_file():
            print(sha256(path.read_bytes()).hexdigest(), name)
    print("PASS independent finite checks")


if __name__ == "__main__":
    main()
