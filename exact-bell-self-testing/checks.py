"""Finite diagnostics for the Bell construction. Python 3.13 and NumPy, seed 71115."""
import numpy as np
from itertools import product
if not __debug__:raise RuntimeError('enable assertions')
rng=np.random.default_rng(71115)
def cn(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def iso(m,n):return np.linalg.qr(cn(m,n),mode='reduced')[0]
def adj(a):return a.conj().T
def check(a,b,tol=2e-11):
    assert np.linalg.norm(a-b)<tol,(a,b)
def square(a):return a@a
def reflection(d):
    v=iso(d,d//2)
    return np.eye(d)-2*v@adj(v)
for a,b,l in product([2,3,5],[2,6],[0,.6,1.99]):
    i=np.eye(a*b)
    z,w=[np.kron(reflection(a),np.eye(b)) for _ in range(2)]
    f,g=[np.kron(np.eye(a),reflection(b)) for _ in range(2)]
    c,s=(f+g)/2,(f-g)/2
    L,K=(z@w+w@z)/2,(z@w-w@z)/(2j)
    h=l*z+2*(z@c+w@s)
    q=l*(c+L@s)+2j*K@c@s
    check(square(h),(4+l*l)*i+4*q)
    check(((4+l*l)/4)**2*i-square(q),((4-l*l)/4)**2*square(L)+4*(i-square(L))@square(square(s)-(4-l*l)/8*i))
print('tilted identities on 18 reflection tuples')
for c in [0.001,.3,.75,.999999,1.]:
    k=3 if c==1 else 4
    v,a,b=np.eye(k,dtype=complex)[:3]
    t=v if c==1 else c*v+np.sqrt(1-c**2)*np.eye(k)[3]
    if c==1:
        Q=np.fft.fft(np.eye(k))/np.sqrt(k)
    else:
        z=np.array([v+t,1j*(v-t),a+b,1j*(a-b)]).T
        H=np.kron([[1,1],[1,-1]],[[1,1],[1,-1]])/2
        Q=(z/np.linalg.norm(z,axis=0))@H
    check(adj(Q)@Q,np.eye(k),1e-9)
    check((adj(Q)@v)*(adj(Q)@t),(adj(Q)@a)*(adj(Q)@b),1e-9)
print('principal pair factorization at five overlaps including one')
for n,eps in product([4,16,64],[1.,1e-4,1e-12,0.]):
    weights=np.geomspace(1,1e-8,n)
    weights[-n//2:]*=eps
    x=iso(2*n,n)*weights
    y=iso(3*n,n)@(np.diag(weights)+1e-6*cn(n,n)/n)
    h=adj(x)@x-adj(y)@y
    a,s,b=np.linalg.svd(y@adj(x),full_matrices=False)
    u=a@b
    check(adj(u)@u,np.eye(2*n))
    assert np.linalg.norm(u@x-y)**2<=np.sum(abs(np.linalg.eigvalsh(h)))+1e-12
print('weighted polar comparison for 12 spectra including rank loss')
# Fixed nonprojective effect compressed from a binary projection.
for p in [.1,.5,.99]:
    j=np.array([np.sqrt(p),np.sqrt(1-p)])
    F=np.outer(j,j)
    check(F@F,F)
    assert abs(np.linalg.norm(F[:,0])**2-p**2-p*(1-p))<1e-12
    for s in [0,.25,.5,.75,1]:
        vals=[]
        for t in [1e-2,1e-6,1e-12]:
            r=np.array([1-t,t])
            X=F-p*np.eye(2)
            vals.append(np.linalg.svd((r**s)[:,None]*X*(r**(1-s))[None,:],compute_uv=False).sum())
        if s in [0,1]:assert vals[-1]>.99*np.sqrt(p*(1-p))
        else:assert vals[-1]<.01*vals[0]
print('three dilation examples show the endpoint singularity for a fixed embedding')
print('PASS numerical probes only, no dimension-uniform conclusion from finite data')
