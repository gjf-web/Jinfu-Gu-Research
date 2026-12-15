"""Finite identities for independent Bell inputs. These are small-instance algebra checks."""
import itertools as it
import sys
import numpy as np

rng = np.random.default_rng(741215)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'seed 741215')
I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
pauli = np.array([X,Y,Z])
axes = np.repeat(np.arange(3),2)
signs = np.tile([1,-1],3)
proj = (I+signs[:,None,None]*pauli[axes])/2
overlap = np.einsum('aij,bji->ab',proj,proj).real
worst = 0
for p in (.002,.02,.2,1/3):
    probs = np.array([p,p,1-2*p])
    K = 1+(axes[:,None]==axes)*(signs[:,None]*signs)/probs[axes]
    M = K * probs[axes]/2
    worst = max(worst,abs(M@M-M).max())
    for degree in range(4,18,2):
        actual = np.diag(M @ (overlap**(degree//2)) @ M.T)
        a = (1+sum(probs**2))/2+(1-sum(probs**2))*2**(-degree//2)
        worst=max(worst,abs(actual-a).max())
print('projection and biased Hermite factors max error',float(worst))
assert worst<1e-12

def unitary(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(a)[0]

# Principal-square-root intertwiner, including opposite subspaces.
err=0
for d in (2,4,8):
    S=np.diag([1,-1]*(d//2))
    for j in range(25):
        if j==0:
            B,U = -S,np.kron(np.eye(d//2),X)
        else:
            V=unitary(d)
            B=V@S@V.conj().T
            e,Q=np.linalg.eig(S@B)
            U=Q@np.diag(np.sqrt(e))@np.linalg.inv(Q)
        err=max(err,np.linalg.norm(U@B-S@U),np.linalg.norm(U.conj().T@U-np.eye(d)))
        R=U-np.eye(d)
        assert np.linalg.eigvalsh((B-S)@(B-S)-R.conj().T@R).min()>-1e-9
print('75 intertwiners max error',float(err))
assert err<1e-9

def kron(bs):
    return __import__('functools').reduce(np.kron,bs)

def bloch(x):
    return np.einsum('i,aij,j->a',x.conj(),pauli,x).real/np.vdot(x,x).real

def moments(u):
    x,y,z=u
    return np.array([x*y,x*z,y*z,x*x*y,y*z*z,x*y*y,x*z*z,x*x*z,y*y*z,x*y*z])

n=4
d=2**n
psi=unitary(d)[:,0]
v=unitary(d)[:,0]
evec=[np.linalg.eigh(P)[1][:,1] for P in proj]
p=.21
pr=np.array([p,p,1-2*p])
den=pr[axes]
rows=[]
rng= np.random.default_rng(741216)
B=np.array([unitary(2) for _ in range(3)])
B=np.array([x@Z@x.conj().T for x in B])
P=(I+signs[:,None,None]*B[axes])/2
# One active site. Solve the ten moment equations, compare physical score
# to expanded squares and verify exact cancellation on the ideal kernel.
for r in it.product(range(6),repeat=n-1):
    prob=np.prod(den[list(r)])
    block=psi.reshape(2,-1)@kron([evec[i] for i in r]).conj()
    t=np.vdot(block,block).real
    u=bloch(block)
    g=moments(u)
    rows.append((prob,t,u,g,kron([P[i] for i in r])))
weights=[prob*t*(d*t)**4 for prob,t,*_ in rows]
G=np.array([r[3] for r in rows])
b=G.T@weights
A=G.T@np.diag(weights)@G
h=1-G@np.linalg.solve(A,b)
moment_resid=np.linalg.norm(G.T@(weights*h))/sum(weights)
assert moment_resid<1e-12
S=J=corr=0.
for (prob,t,u,g,remote),z in zip(rows,h):
    factor=prob*(d*t)**4*z
    M=I-np.einsum('j,jab->ab',u,B)
    S+=factor*np.vdot(v,np.kron(M@M,remote)@v).real
    J+=factor*sum(den[a]*(1-u[axes[a]]*signs[a]/den[a])*np.vdot(v,np.kron(P[a],remote)@v).real for a in range(6))
    corr+=factor*sum(u[a]*u[b]*np.vdot(v,np.kron(B[a]@B[b]+B[b]@B[a],remote)@v).real for a,b in it.combinations(range(3),2))
print('signed small-instance balancing residual, square expansion relative error',
      float(moment_resid),abs(S-2*J-corr)/max(1,abs(S)))
assert abs(S-2*J-corr)<1e-8*max(1,abs(S))
print('small-instance minimum relative weight',float(h.min()),'(positivity only guaranteed on good large instances)')

for n in (3,4,5,6):
    d=2**n
    z=unitary(d)[:,0]
    worst=0
    mixed=float('inf')
    syncgap=float('inf')
    for f in range(2**(n-1)):
        H=np.zeros((d,d),complex)
        for i in range(n):
            for x in range(d):
                if x&(1<<i):continue
                idx=[x,x+(1<<i)]
                w=z[idx]
                if f&(1<<i):w=w.conj()
                t=np.vdot(w,w).real
                H[np.ix_(idx,idx)] += (d*t)**4*(I-np.outer(w,w.conj())/t)
        e=np.linalg.eigvalsh(H)
        if f: mixed=min(mixed,e[0])
        else:
            syncgap=e[1]
            worst=np.linalg.norm(H@z)
    print('n, uncorrected synchronized residual, gap, min mixed energy',
          n,float(worst),float(syncgap),float(mixed))
    assert worst<1e-9 and mixed>1e-7 and syncgap>1e-7
