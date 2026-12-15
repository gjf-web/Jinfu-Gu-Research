"""Finite matrix and reversible-flow checks. No bath dimension bound is inferred."""
import numpy as np
from scipy.linalg import expm
from math import comb
from fractions import Fraction as Fr
rng=np.random.default_rng(41015)
I=np.eye(3)
A=np.zeros((3,3))
A[0,1:]=[.8,.6]
K=np.diag([.7,.3,-.3]).astype(complex)
K[1,2]=.2j
K[2,1]=-.2j
H=np.diag([0,1,1])
V=A.T@A
W=I-V-np.diag([1,0,0])
Kc=(K[0,0]+np.trace(V@K))*(I-W)/2+np.trace(W@K)*W
assert np.linalg.norm(A@Kc-Kc@A)<1e-14 and np.linalg.norm(K@Kc-Kc@K)>.01
def adj(x):return x.conj().T
def comm(A,x):return A@x-x@A
def dissipator(A,x):
    a=adj(A)@A
    return A@x@adj(A)-(a@x+x@a)/2
def draw(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def tr(x):return np.trace(x)
def partial(x):return np.trace(x.reshape(3,2,3,2),axis1=1,axis2=3)
def unit(i,j):return np.outer(I[i],I[j])
for q in (.1,.7):
    gamma=np.diag([1,q,q])/(1+2*q)
    inv=np.linalg.inv(gamma)
    sigma=np.diag([1,q])/(1+q)
    S=np.kron(I,sigma)
    Gamma=np.kron(gamma,sigma)
    def M(x):
        y=x@gamma
        return (-1j*comm(K,y)+dissipator(A,y)+q*dissipator(A.T,y))@inv
    def tilted(x):
        c=comm(A,x)
        d=comm(A.T,x)
        return -1j*comm(K,x)-(A.T@c-q*c@A.T+q*A@d-d@A)/2
    x=draw(3)
    assert np.linalg.norm(M(x)-tilted(x))<1e-13
    v=np.kron(A,[[0,0],[1,0]])
    levels=np.diag(np.kron(H,np.eye(2))+np.kron(I,np.diag([0,1])))
    p=draw(6)*(levels[:,None]==levels[None,:])
    YY=draw(3)
    errors=[]
    for h in (1e-2,1e-3,1e-4,1e-5):
        U=np.kron(expm(-1j*h*K),np.eye(2))@expm(-1j*np.sqrt(h*(1+q))*(v+v.T))
        assert np.linalg.norm(comm(U,Gamma))<1e-13
        def Y(x):return U@np.kron(x,np.eye(2))@adj(U)
        f=partial(S@Y(x))
        errors.append(np.linalg.norm((f-x)/h-M(x)))
        assert abs(tr(gamma@(f-x)))<1e-13
    assert max(np.diff(np.log10(errors)))<-.98
    residual=0.
    for i in range(3):
        for j in range(3):
            y=Y(unit(i,j))
            a=np.kron(YY@inv,np.eye(2))
            Z=1j*(y@a-q**(H[i,i]-H[j,j])*a@y)
            residual=max(residual,abs(1j*tr(np.kron(YY,sigma)@comm(p,y))-tr(Gamma@p@Z)))
    assert residual<1e-12
    b=np.kron(I,[[0,0],[1,0]])/np.sqrt(sigma[0,0])
    y=Y(x)
    word=partial(S@adj(b)@y)
    out=partial(S@comm(np.kron(A.T,np.eye(2))@adj(b),y))
    assert np.linalg.norm(out-(A.T@word-q*word@A.T))<1e-13
    # Noise acts on the first of two factors. Test the reset with a spectator.
    def reset(z):
        return np.einsum('ij,jris->rs',gamma,z.reshape(3,2,3,2))
    z=draw(6)
    zz=sum(np.kron(unit(i,j),z[2*i:2*i+2,2*j:2*j+2]) for i in range(3) for j in range(3))
    assert np.linalg.norm(zz-z)<1e-14
    zout=sum(np.kron(partial(S@Y(unit(i,j))),z[2*i:2*i+2,2*j:2*j+2]) for i in range(3) for j in range(3))
    assert np.linalg.norm(reset(zout)-reset(z))<1e-13
    print('q',q,'cell errors',*(format(v,'.5g') for v in errors),'representer < 1e-12')
# Explicit reversible binary type swaps for pi=(2,1)/3 and epsilon=1/6.
# The target transition probabilities are 2/5,4/5.
target=Fr(4,15)
for n in (2,8,32,128):
    flow=Fr()
    for j in range(n+2):
        size=comb(n+1,j)
        a=size*(n+1-j)//(n+1)
        z=min(2*a,4*(size-a))//5
        assert 0<=z<=min(a,size-a)
        flow+=Fr(2**(n+1-j)*z,3**(n+1))
    print('copies',n,'flow %.8f'%flow,'shortfall %.8f'%(target-flow))
    assert flow<=target
