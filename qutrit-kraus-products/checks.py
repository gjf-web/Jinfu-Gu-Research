"""Exact finite field ranks of equal-length spans, and lift identities.
A witnessed rank modulo p gives a lower bound in characteristic zero.
Calculations omit common nonzero factors and conjugating similarities.
"""
import numpy as np
import sys
from itertools import combinations, combinations_with_replacement
from math import prod, isqrt

p = 65521
assert all(p % j for j in range(2, isqrt(p)+1))
print("Python",sys.version.split()[0],"NumPy",np.__version__,"field",p)
def inv(z): return pow(int(z),-1,p)

def compress(rows):
    n,a,b=rows.shape
    X=rows.reshape(n,-1).copy()%p
    out=0
    for j in range(X.shape[1]):
        ok=np.flatnonzero(X[out:,j])
        if ok.size==0: continue
        i=ok[0]+out
        X[[out,i]]=X[[i,out]]
        X[out]=X[out]*inv(X[out,j])%p
        if out+1<n:
            idx=out+1+np.flatnonzero(X[out+1:,j])
            X[idx,j:]=(X[idx,j:]-X[idx,j,None]*X[out,None,j:])%p
        out+=1
        if out==n:break
    return X[:out].reshape(out,a,b)

def lift(A):
    # coordinates x_i x_j on squares x tensor x
    ij=list(combinations_with_replacement(range(len(A)),2))
    return np.array([[A[i,k]*A[j,l]+(k!=l)*A[i,l]*A[j,k] for k,l in ij] for i,j in ij],dtype=np.int64)%p

def ranks(A,B,uplift,expected):
    if uplift:
        LA,LB=lift(A),lift(B)
        G=np.array([LA,LB,(lift(A+B)-LA-LB)%p])
    else:
        G=np.array([A,B])%p
    d=A.shape[0]
    X=np.eye(G.shape[1],dtype=np.int64)[None]
    seq=[]
    for _ in range(d*d-1):
        X=compress(np.concatenate([X@g%p for g in G]))
        seq.append(len(X))
        if len(X)==expected:break
    assert seq[-1]==expected,seq
    return seq

def separator(d):
    s=d//2
    ix=list(range(1,s+1))
    if d%2:ix.append(0)
    js=sorted(set(ix)|{-j for j in ix})
    J=np.array([[int(i==-j) for j in js] for i in js],dtype=np.int64)
    b={i:inv(prod(i*i-k*k for k in ix if k!=i)) for i in ix}
    # In odd dimension rescale the b's so u_0=1, avoiding square roots.
    c=inv(2*b[0]) if d%2 else 1
    u=np.array([1 if i>=0 else c*b[-i]%p for i in js],dtype=np.int64)
    v=u*np.array(js)%p
    for a in [u,v]:
        for b in [u,v]:
            assert int(a@J@b)%p==0
    B=(np.outer(u,v)-np.outer(v,u))@J%p
    assert not ((B@B)%p).any()
    assert not ((B.T@J+J@B)%p).any()
    assert np.count_nonzero(B)==d*(d-1)
    ht={j:0 if j==0 else (5**abs(j))*(1 if j>0 else -1) for j in js}
    pairs=[(i,j) for i,j in combinations(js,2) if i!=-j]
    powers={ht[i]+ht[j] for i,j in pairs}
    assert len(powers)==len(pairs) and 0 not in powers
    A=np.diag([pow(2,ht[i],p) for i in js]).astype(np.int64)
    assert not ((A@J@A-J)%p).any()
    for i in js:
        for j in js:
            if i==j:continue
            k=next(k for k in js if k not in {i,-i,j,-j})
            def unit(i,j):
                Z=np.zeros((d,d),dtype=np.int64)
                Z[js.index(i),js.index(j)]=1
                return Z
            def X(i,j):return unit(i,j)-unit(-j,-i)
            assert np.array_equal(X(i,k)@X(k,j),unit(i,j))
    return A,A@B%p

F=np.array([[1,1],[1,-1]],dtype=np.int64)
Z=np.diag([1,-1])
S=np.eye(4,dtype=np.int64)[[0,2,1,3]]
for d in (2,3,4,5):
    e=d*(d+1)//2
    if d==2:
        A,B=F,F@Z
    elif d==3:
        A=np.array([[1,0,1],[1,2,0],[0,0,3]],dtype=np.int64)
        B=np.roll(np.eye(3,dtype=np.int64),1,axis=0)
    elif d==4:
        a=np.array([[0,3],[5,0]],dtype=np.int64)
        b=np.diag([0,4])
        A=np.kron(a,np.eye(2,dtype=np.int64))@S
        B=np.kron(b,np.eye(2,dtype=np.int64))@S
        assert np.array_equal(A.T@A+B.T@B,25*np.eye(4))
        assert len(compress(np.array([a@a,a@b,b@a,b@b])))==4
    else:
        A,B=separator(d)
    print("d",d,"ordinary",ranks(A,B,False,d*d))
    expected=e*e if d<4 else (e-1)**2+1
    print("d",d,"second",ranks(A,B,True,expected),"ambient",e*e)
for d in range(6,15):separator(d)
print("Form, root separation and matrix unit checks passed in dimensions 5 through 14.")
print("Upper rank obstructions and the general claims require the analytic proof.")
