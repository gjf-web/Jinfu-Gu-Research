"""Small checks of the positive prefix operator and heralded Bell removal."""
import sys
from itertools import product
from math import ceil
import numpy as np
from scipy.linalg import eigvalsh

print("Python",sys.version.split()[0],"NumPy",np.__version__,"seed 2315")
rng=np.random.default_rng(2315)
def mat(m,n):
    return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def dagger(a): return a.conj().T
def tp_maps(d,k):
    q=np.linalg.qr(mat(d*k,d))[0]
    return q.reshape(k,d,d)
def low(a): return eigvalsh(a)[0]
def partial(a,n):
    return a.reshape(n,n,n,n).transpose(0,3,2,1).reshape(n*n,n*n)
def bell(n):
    u=np.eye(n).reshape(-1)/np.sqrt(n)
    return np.outer(u,u)
tests=0; gaps=[]
for n in range(2,6):
    I=np.eye(n*n)
    for _ in range(6):
        # A successful filtered branch has one product Kraus operator.
        L,R=(tp_maps(n,2)[0] for _ in range(2))
        V=np.kron(L,R)
        X=V@bell(n)@dagger(V)
        a=np.trace(X).real
        S=V@dagger(V)/(a*n);X/=a
        w=np.trace(S).real; M=ceil(1+w)
        assert w<=n/a+1e-10
        assert np.linalg.norm(partial(X,n))>1e-9
        for sign in [-1,1]:
            assert low(partial(S+sign*X,n))>-1e-10
            B=partial(sign*X/M+(1-sign/M)*S/w,n)
            gaps.append(low(B))
            assert low(B)>-1e-10
        tests+=1
print("Product-filter branches",tests,"smallest eigenvalue of conjugate Choi block %.7g"%min(gaps))

# Arbitrary small instruments test the operator recurrence alone.
def prefix(K,y,r):
    W=np.zeros_like(K[0])
    for seq in product(range(len(y)),repeat=r):
        V=np.eye(len(W))
        record=score=0
        for i in seq:
            V=K[i]@V
            score+=y[i]
            record=max(record,score)
        W+=record*dagger(V)@V
    return W
low_gaps=[];residual=[]
for d in (2,3,4):
    for i in range(8):
        K=tp_maps(d,3)
        y=np.array([-2.2,-.1,2.7])
        W=np.zeros((d,d),dtype=complex)
        for r in range(1,6):
            Wp=prefix(K,y,r)
            diff=Wp-sum(dagger(k)@(W+a*np.eye(d))@k for a,k in zip(y,K))
            low_gaps.append(low(diff))
            # Slack equals the positive part of the negative initial
            # increment plus best suffix, integrated over histories.
            slack=np.zeros_like(W)
            for seq in product(range(3),repeat=r):
                V=np.eye(d)
                for j in seq: V=K[j]@V
                value=y[seq[0]]+max([0.]+list(np.cumsum(y[list(seq[1:])])))
                slack+=max(0,-value)*dagger(V)@V
            residual.append(np.linalg.norm(slack-diff))
            W=Wp
print("Maximum-prefix recursions",len(low_gaps),"minimum slack %.7g, largest identity residual %.7g"%(min(low_gaps),max(residual)))
assert min(low_gaps)>-1e-10 and max(residual)<1e-10
