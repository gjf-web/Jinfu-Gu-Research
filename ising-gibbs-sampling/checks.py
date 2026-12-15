"""Finite falsification tests for #75. Single-thread BLAS, no asymptotic estimates."""
from itertools import combinations
import platform
import numpy as np
import scipy
from scipy.linalg import eigh

seed = 751215
rng = np.random.default_rng(seed)
print(platform.python_version(), np.__version__, scipy.__version__, "seed", seed)


def finite(N, edges, beta, h):
    a = np.arange(1 << N)
    spins = 1 - 2 * ((a[:, None] >> np.arange(N)) & 1)
    E = -sum(spins[:, i]*spins[:, j] for i, j in edges)
    H = np.diag(E.astype(float))
    for i, field in enumerate(h):
        H[a, a ^ (1 << i)] = -field
    d, V = eigh(H)
    s = np.exp(-beta*(d-d[0])/2)
    s /= np.linalg.norm(s)
    S = (V*s) @ V.T
    p = (S*S).sum(axis=0)
    q = np.exp(-beta*E)
    return a, spins, S, p, q/q.sum()


def rows():
    defects = []
    gaps, norms = [], []
    for N in (2, 3, 4):
        edges = [(i, i+1) for i in range(N-1)]
        if N == 4:
            edges += [(0, 3)]
        for beta in (.7, 1.0):
            for h in (0., .01, .05):
                a, z, S, p, _ = finite(N, edges, beta, h*rng.random(N))
                I = np.eye(len(a))
                flip = [a ^ (1 << i) for i in range(N)]
                D = [np.linalg.solve(S, S[f, :]) for f in flip]
                B = [np.linalg.solve(S, z[:, i, None]*S) for i in range(N)]
                F = rng.normal(size=S.shape) + 1j*rng.normal(size=S.shape)
                f = (F*S).sum(axis=1)/p
                F0 = f[:, None]*S
                rhs = 2*sum(p[t] @ abs(f-f[t])**2 for t in flip)
                lhs = 0.
                for i, t in enumerate(flip):
                    for P in (I[t], np.diag(z[:, i]), 1j*z[:, i, None]*I[t]):
                        lhs += np.linalg.norm(P@F0 - F0@np.linalg.solve(S, P@S))**2
                defects += [abs(lhs-rhs)/max(1., rhs)]
                for x in a:
                    v = S[:, x]
                    Q = [(I - z[x, i]*B[i].T)/2 for i in range(N)]
                    G = sum(q.T@q for q in Q)
                    gaps += [np.linalg.eigvalsh(G)[1]]
                    defects += [np.linalg.norm(G@v)]
                    W = []
                    for i, t in enumerate(flip):
                        vi = S[:, t[x]]
                        y = D[i]@vi
                        W += [(y - v*(p[t[x]]/p[x]))/np.sqrt(p[t[x]])]
                        projected = (F[t[x]] - F[x]@D[i]) @ vi
                        predict = (f[t[x]]-f[x])*p[t[x]] - (F[x]-F0[x]) @ y
                        defects += [abs(projected-predict), np.linalg.norm(Q[i]@Q[i]-Q[i])]
                    W = np.array(W)
                    norms += [np.linalg.norm(W@W.T, ord=2)]
                    for i, j in combinations(range(N), 2):
                        xi, xj = flip[i][x], flip[j][x]
                        corr = p[flip[i][xj]] - p[xi]*p[xj]/p[x]
                        comm = D[i].T@D[j]-D[j]@D[i].T
                        cross = corr + S[:, xi] @ comm @ S[:, xj]
                        defects += [abs(W[i]@W[j] - cross/np.sqrt(p[xi]*p[xj]))]
    print("row residual, minimum row gap, maximum projected Gram norm",
          max(defects), min(gaps), max(norms))
    assert max(defects) < 1e-9 and min(gaps) > .5


def small_box():
    L = 3
    edges = [(j, i) for i in range(9) for j in range(i)
             if i-j == L or (i-j == 1 and i % L)]
    for beta in (.7, 1.1):
        for h in (.02, .05):
            a, z, _, p, q = finite(9, edges, beta, np.full(9, h))
            cross = np.all(z == 1, axis=1)
            for x in a:
                reach = {i for i in [0, 3, 6] if z[x, i] == 1}
                es = edges + [(0,4), (1,5), (3,7), (4,8)]
                for _ in range(9):
                    reach |= {i for i,j in es+[(t,s) for s,t in es]
                              if z[x,i] == 1 and j in reach}
                cross[x] = bool(reach & {2,5,8})
            cuts = np.array([z[:,i] != z[:,j] for i,j in edges]).T
            maxcost = 0.
            for cut in cuts[1:len(a)//2]:
                mask = cuts[:,cut].all(axis=1)
                maxcost = max(maxcost, np.log(p[mask].sum()/q[mask].sum())/cut.sum()/h**2)
            print("3x3 beta, h, crossing probability, max log(cut ratio)/(k h^2)",
                  beta, h, p[cross].sum(), maxcost)
            assert abs(p[cross].sum()-.5) < 1e-11


def check_geometry(L, i, j):
    # Plant a horizontal plus row and vertical minus column off the central pivot.
    # Delete the specified box and trace every disagreement line through triangles.
    R = range(L)
    z = rng.integers(2, size=(L,L))
    z[:, j], z[i,:] = 1, 0
    def interval(a):
        return range(a-2 if a >= 5 else 0, a+3 if a <= L-6 else L)
    xx, yy = interval(i), interval(j)
    cut = {(x,y) for x in xx for y in yy}
    arcs = {}
    for x in range(L-1):
        for y in range(L-1):
            a,b,c,d = (x,y),(x+1,y),(x+1,y+1),(x,y+1)
            for tri in ((a,b,c),(a,d,c)):
                if not cut.isdisjoint(tri):
                    continue
                pairs = [tuple(sorted((u,v))) for u,v in combinations(tri,2) if z[u] != z[v]]
                if pairs:
                    u,v = pairs
                    arcs.setdefault(u, []).append(v)
                    arcs.setdefault(v, []).append(u)

    def side(edge):
        for dim in range(2):
            for sign,r in enumerate((0,L-1)):
                if all(v[dim] == r for v in edge):
                    return 2*dim+sign
        return None
    targets = []
    for edge in arcs:
        if len(arcs[edge]) != 1 or side(edge) is not None:
            continue
        a,b = edge,arcs[edge][0]
        while len(arcs[b]) == 2:
            a,b = b,next(u for u in arcs[b] if u!=a)
        if side(b) is not None:
            targets.append(side(b))
    dist = [i,L-1-i,j,L-1-j]
    far = int(np.argmax(dist))
    req = [s for s in range(4) if s//2 != far//2 and dist[s] >= 5]
    for s in req:
        assert s in targets or far in targets,(i,j,targets)
        targets.remove(s if s in targets else far)
    return len(req)


rows()
small_box()
for L in (15, 21, 31):
    count = sum(check_geometry(L, i,j) for i in range(L) for j in range(L))
    print("side, planted pivots, required disjoint paths verified", L,L*L,count)



def segment_test():
    """Full first-arrival sum, even when the other source has occupied degree 3."""
    from functools import lru_cache
    edges = []
    t = np.exp(-.94)  # beta=.47, hence 3t>1
    for x in range(3):
        for y in range(2):
            i = 2*x+6*y
            edges.append((i,i+1,1.))
            if x < 2:
                edges.append((i,i+3,t))
            if y < 1:
                edges.append((i+1,i+6,t))
    N = 12
    neighbors = [[] for _ in range(N)]
    for i,j,w in edges:
        neighbors[i].append((j,w))
        neighbors[j].append((i,w))

    @lru_cache(None)
    def parity_sum(deleted):
        co = {0:1.}
        for i,j,w in edges:
            edge = (1<<i)|(1<<j)
            if deleted & edge:
                continue
            new = co.copy()
            for mask,value in co.items():
                key = mask ^ edge
                new[key] = new.get(key,0.)+w*value
            co = new
        return co

    def walk(start, end, deleted):
        if start == end:
            return parity_sum(deleted)[0]
        deleted |= 1<<start
        return sum(w*walk(i,end,deleted) for i,w in neighbors[start] if not (deleted >> i)&1)
    errors = []
    for mask in [0] + [1<<i for i in range(N)]:
        for start in range(N):
            if (mask >> start)&1 or sum(1 for i,w in neighbors[start] if not (mask >> i)&1) > 2:
                continue
            for end in range(N):
                if start == end or (mask >> end)&1:
                    continue
                sums = parity_sum(mask)
                charge = walk(start,end,mask)
                odd = sums.get((1<<start)|(1<<end),0.)
                errors.append(abs(charge-odd)/sums[0])
    print("beta=.47 split dual first-arrival checks and maximum residual", len(errors), max(errors))
    assert max(errors)<1e-12


segment_test()
