"""Finite consistency checks, not a proof about accumulating pulses."""
import numpy as np

I = np.eye(3, dtype=complex)
def E(i, j):
    return np.outer(I[i], I[j])

P, U, V = (E(i, i) for i in range(3))
K, M, N = E(0, 1), E(0, 2), E(1, 2)
def channel(units):
    d = len(units)
    J = np.block(units)
    S = np.array(units).reshape(d*d, d*d).T
    assert np.linalg.norm(J - J.conj().T) < 1e-13
    assert np.linalg.eigvalsh(J).min() > -1e-12
    assert np.linalg.norm(S @ np.eye(d).ravel() - np.eye(d).ravel()) < 1e-13
    return S

# Local plateau in rescaled time, L=1. Test a finite nonnegligible amplitude.
freq, amp = 24., .03
def F(t):
    return amp * np.exp(1j * freq * t)
def h(t):
    return np.exp(-.5 * amp * (freq - 1) * t)
def A(t):
    B = h(t) * (M + F(t)*K)
    return (h(t)**2 * U + B + B.conj().T).ravel()

def cutoff(x):
    if x <= 4: return 1.
    if x >= 5: return 0.
    a, b = np.exp(-1/(5-x)), np.exp(-1/(x-4))
    return a/(a+b)

def pulse(t, s):
    z = np.exp(1j * (t-s) * cutoff(freq*(t-s)))
    a = h(t)/h(s)
    r = a*(F(t)-z*F(s))
    assert abs(r) <= 1-a*a+1e-13
    B, C, D = a*z*K, a*M+r*K, a*np.conj(z)*(a*N+r*U)
    S = channel([[P, B, C], [B.conj().T, a*a*U, D],
                 [C.conj().T, D.conj().T, V+(1-a*a)*U]])
    assert abs(np.linalg.det(S)-a**10) < 1e-12
    assert np.linalg.norm(S @ A(s) - A(t)) < 1e-12
    assert np.linalg.norm(S @ K.ravel() - a*z*K.ravel()) < 1e-12
    return S

grid = np.linspace(0, 1/3, 49)
for t in grid:
    for s in grid[grid <= t]:
        pulse(t, s)
u, t = 3.5/freq, 7/freq
defect = (pulse(t, u) @ pulse(u, 0) - pulse(t, 0)) @ K.ravel()
assert abs(np.linalg.norm(defect)-h(t)*abs(np.exp(1j*t)-1)) < 1e-12
print(f"plateau pairs=1225, determinant/Choi/transport passed, phase defect={np.linalg.norm(defect):.8f}")

def qubit(src, dst):
    l, u = src
    b, a = (np.array(dst)-l)/(u-l)
    assert 0 <= b < a <= 1
    z = np.sqrt(a-b)
    return channel([[np.diag([a, b]), np.array([[0., z], [0., 0.]])],
                    [np.array([[0., 0.], [z, 0.]]), np.diag([1-a, 1-b])]])
bands = [(-1, 1), (-1, .9), (-.6, .9), (-.5, .55), (.1, .25), (.1, .10001)]
count = 0
for i, x in enumerate(bands):
    for j, y in enumerate(bands[:i+1]):
        for z in bands[:j+1]:
            assert np.linalg.norm(qubit(y, x) @ qubit(z, y)-qubit(z, x)) < 1e-11
            count += 1
print(f"qubit triples={count}, Choi and composition passed")
for s in [0., .001, .5, .98]:
    for t in [0., .001, .5, .98]:
        p = (t-s)/(1-s) if s<=t else 1-t/s
        T = np.sqrt(p)*E(0 if s<=t else 2, 1)
        D = P+V+np.sqrt(1-p)*U
        S = channel([[D @ E(i,j) @ D + T.conj().T @ E(i,j) @ T
                      for j in range(3)] for i in range(3)])
        assert np.linalg.norm(S @ (P+s*U).ravel()-(P+t*U).ravel()) < 1e-12
        if t == 0 < s:
            assert np.linalg.norm(S.conj().T @ U.ravel()-V.ravel()) < 1e-12
print("rank-two transfers=16, endpoint face passed")
