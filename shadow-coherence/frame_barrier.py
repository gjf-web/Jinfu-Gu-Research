"""Independent finite checks for low-order design proof. No asymptotic claims from scans."""
from fractions import Fraction as Q
import sys
import numpy as np
seed=601512
rng=np.random.default_rng(seed)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'seed',seed)
def z(*shape):return (rng.normal(size=shape)+1j*rng.normal(size=shape))/np.sqrt(2)
def adj(a):return a.conj().T
def H(a):return (a+adj(a))/2
def tr(a):return np.trace(a).real
def fn(a):return np.linalg.norm(a,'fro')
# Both signs, nontrivial weighted Gram deviations, random rotated old eigenbases.
err=[]; growth=[]; nchecks=0
for n in [1,2,5,11,26]:
 for it in range(40):
    s=int(rng.integers(1,12))
    delta=1/2048
    past=rng.integers(1,12,n)
    E=H(z(n,n)); E=E*delta*.65/np.linalg.norm(E,2)
    E=E/np.sqrt(past[:,None]*past[None,:])
    g=z(n);g*=rng.random()*.3*delta/np.sqrt(s*np.vdot(g,past*g).real)
    f=rng.uniform(-1,1)*delta/(4*s)
    for sign in [1,-1]:
        A=np.diag(delta/past)+sign*E
        R=np.linalg.inv(A)
        vals,V=np.linalg.eigh(R)
        entry=abs((adj(V)@g)[::-1])**2
        m=max(np.cumsum(entry)/np.arange(1,n+1))
        tau=20*s*m/delta
        B=A+tau*np.eye(n)
        S=np.linalg.inv(B)
        assert np.vdot(g,R@g).real<delta/(4*s)
        d=1/(delta/s+sign*f+tau-np.vdot(g,S@g).real)
        v=np.r_[-sign*S@g,1.]
        new=np.block([[B,(sign*g)[:,None]],[(sign*g.conj())[None,:],np.array([[delta/s+sign*f+tau]])]])
        P=np.linalg.inv(new)
        pred=np.pad(S,[(0,1),(0,1)])+d*np.outer(v,v.conj())
        err.append(fn(P-pred)/fn(P))
        assert np.linalg.eigvalsh(new)[0]>0 and 0<d<=2*s/delta
        growth.append(((tr(P)-tr(R))*delta/(2*s),(fn(P)**2-fn(R)**2)*delta**2/(8*s*s)))
        for p in [1,2]:
            Bp=np.linalg.matrix_power(S,p+1)
            assert np.vdot(g,Bp@g).real<=m*tr(Bp)*(1+1e-10)
        nchecks+=1
print('Schur tests',nchecks,'max relative inverse error',max(err),'max normalized trace increments',np.max(growth,axis=0))
assert max(err)<1e-11 and np.max(growth)<1
# Fock derivative of full product including exceptional factors. For linear
# factors the exact Gaussian norm equals the permanent of their Gram.
from itertools import permutations
def perm(A):
    return sum(np.prod(A[range(len(A)),p]) for p in permutations(range(len(A)))).real if len(A) else 1.
def gram(V):
    n,t=V.shape;K=adj(V)@V
    # For complex factors compute minor phases as well.
    def per(A):
        return sum(np.prod(A[range(len(A)),p]) for p in permutations(range(len(A)))) if len(A) else 1.
    B=np.array([[per(np.delete(np.delete(K,j,axis=0),i,axis=1)) for j in range(t)] for i in range(t)])
    return V@B@adj(V)/perm(K)
from scipy.linalg import expm
import scipy
print('SciPy',scipy.__version__)
err=[];err2=[];wrong=[]
for n in [5,9]:
 for _ in range(16):
    C0=np.diag(np.linspace(.21,1.79,n)**.5)
    A=z(n,n);A=(A-adj(A))/2;A/=fn(A)
    V=z(n,4); X=C0@V; t=1e-4
    def lognorm(t,freeze):
        U=expm(A*t)
        Z=U@C0@adj(U)@V
        if freeze:Z[:,-1]=X[:,-1]
        return np.log(perm(adj(Z)@Z))
    deriv=2*tr(np.linalg.solve(C0,A@C0-C0@A)@gram(X))
    err.append(abs((lognorm(t,False)-lognorm(-t,False))/(2*t)-deriv))
    wrong.append(abs((lognorm(t,True)-lognorm(-t,True))/(2*t)-deriv))
    y=z(n); Y=np.column_stack((X,y))
    err2.append(abs(perm(adj(Y)@Y)/perm(adj(X)@X)-np.vdot(y,(np.eye(n)+gram(X))@y).real))
print('Fock identities count',len(err),'max score error h=1e-4',max(err),'max insertion error',max(err2),'max error when exceptional factor frozen',max(wrong))
assert max(err)<1e-7 and max(err2)<1e-10 and max(wrong)>.01
# Prime-dimensional MUB, exact symbolic directional probabilities.
# Test vector is a basis vector. All other bases have squared overlaps 1/n.
for n in [7,31,127,509,2039]:
    p=Q(1,n+1)
    mean=p+(1-p)/n
    var=p*(1-p)*(1-Q(1,n))**2
    assert mean==Q(2,n+1)
    T=int(n**.75)
    distinct=Q(1)
    for i in range(T):distinct*=Q(n-i,n)
    print('n',n,'MUB tilted n*variance',float(n*var),'1-design collision lower at T',T,float(1-distinct))
print('MUB example tests conditioning on the actual input. The 1-design collision invalidates only this frame criterion.')
