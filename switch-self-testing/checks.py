"""Local finite checks. Python + NumPy, single thread, no optimizer, no network."""
import sys, itertools
import numpy as np

rng = np.random.default_rng(551215)
print(sys.version.split()[0], np.__version__, "seed 551215")
def dag(A):
    return A.conj().T
def iso(n,k):
    return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
t = np.kron
eig = np.linalg.eigvalsh
H = 4*np.eye(4)-2*t(X,X)-2*t(Z,Z)
ao = np.unique(np.r_[np.linspace(0,np.pi,113),2*np.pi/3])
gap = 1.
for a,b in itertools.product(ao,repeat=2):
    A = np.cos(a)*Z+np.sin(a)*X
    B = np.cos(b)*X+np.sin(b)*Z
    D = 3*np.sqrt(3)*np.eye(4)-t(Z,X+2*B)-2*t(A,X-B)
    gap = min(gap,eig((64/np.sqrt(3))*D-H)[0])
print(len(ao)**2,"weighted deficits, minimum margin",gap)
assert gap > -1e-11
# Independent dense Hamiltonian certificate: two slots, one control.
def op(word):
    m = np.ones((1,1))
    for j in range(8):
        m = np.kron(m,word.get(j,I))
    return m
Id = np.eye(256)
D = np.zeros_like(Id)
orders = [[1,2,0],[2,0,1]]
target = np.zeros(256)
for c,perm in enumerate(orders):
    for i,j in enumerate(perm):
        for p in X,Z:
            D += 2*op({0:np.diag(I[c])}) - 2*op({0:np.diag(I[c]),i+1:p,j+5:p})
    for bits in itertools.product([0,1],repeat=3):
        out = [bits[perm.index(j)] for j in range(3)]
        target[int(''.join(map(str,[c,*bits,c,*out])),2)] = .25
f = []
for z in range(256):
    b=list(map(int,format(z,'08b')))
    f.append((-1.)**sum(b[i+1]*b[j+5] for p in orders for i,j in enumerate(p)))
U=op({j:(X+Z)/np.sqrt(2) for j in range(5,8)})
G=(U*np.array(f))@U.T
D += 4*Id-2*op({0:Z,4:Z})-2*op({0:X,4:X})@G
print("conditional Hamiltonian residual and first two eigenvalues",np.linalg.norm(D@target),eig(D)[:2])
assert np.linalg.norm(D@target)<1e-10 and eig(D)[1]>4-1e-10

# Three-slot deterministic process f(a,b,c) = ((1-b)c, (1-c)a, (1-a)b).
# Its measure/prepare version keeps outgoing classical bits in the purification.
xs = np.array(list(itertools.product([0,1],repeat=3)))
ys = (1-np.roll(xs,-1,axis=1))*np.roll(xs,1,axis=1)
fixed=[]
for fun in itertools.product([0,1],repeat=6):
    fixed.append(sum(np.all(xs==np.array(fun).reshape(3,2)[np.arange(3),ys],axis=1)))
assert set(fixed)=={1}
def amp(l):
    return np.prod(np.array([a[xs[:,i],ys[:,i]] for i,a in enumerate(l)]),axis=0)
def moments(v,w):
    return np.array([np.linalg.norm(amp(v[:i]+[w[i]-v[i]]+v[i+1:])) for i in range(3)])
def norm(a):
    return np.linalg.norm(a)
z=np.exp(2j*np.pi*(np.arange(1024)+.5)/1024)
checks=[]
for rep in range(120):
    v=[iso(2,2) for _ in range(3)]
    p=[(lambda u:u@dag(u))(iso(2,1)) for _ in range(3)]
    w=[(I-2*P)@V for V,P in zip(v,p)]
    e=moments(v,w)
    lam=np.array([.2,1.,5.]) if rep%2 else np.array([2.,2.,.7])
    a=(lam-1)/(lam+1)
    betas=(z[:,None]-a)/(1-z[:,None]*a)
    values = np.ones((len(z),8),complex)
    for i,(V,P) in enumerate(zip(v,p)):
        values *= V[xs[:,i],ys[:,i]]+(betas[:,i,None]-1)*(P@V)[xs[:,i],ys[:,i]]
    energies=np.sum(abs((values-amp(v))/(z[:,None]-1))**2,axis=1)
    checks.append([np.max(abs(np.sum(abs(values)**2,axis=1)-1)),
                   abs(np.mean(energies)-.25*sum(lam*e**2)),
                   max(norm(amp(v)-amp(w))-sum(e),0)])
print("64 deterministic wirings, 120 reflective trials, max norm, energy and sum-bound excess",
      np.max(checks,axis=0))
assert np.max(checks)<1e-10

errors=[]
for rep in range(120):
    v=np.eye(6)[:,:3]
    s=np.array([0.,.4,.9]) if rep%2 else rng.random(3)
    u=iso(3,3); l=iso(3,3)
    w=np.vstack((l*s,l*np.sqrt(1-s*s)))@dag(u)
    C=dag(v)@w
    U=(l*(s>0))@dag(u)
    a=np.vstack((v,v*0))
    b=np.vstack((w@dag(U),w@(np.eye(3)-U@dag(U))))
    errors.append([norm(dag(b)@b-np.eye(3)),norm(dag(a)@b-(l*s)@dag(l)),
                   max(0,eig(dag(b-a)@(b-a)-2*dag(w-v)@(w-v))[-1])])
print("120 polar corrections, max isometry, positive overlap, weighted local bound excess",np.max(errors,axis=0))
assert np.max(errors)<1e-10

for M in (2,5,15):
    theta = np.arange(1,M+1)*1e-5
    out = np.array([1.,0.])
    for j,t0 in enumerate(theta):
        v=np.array([np.cos(t0),(-1)**j*np.sin(t0)])
        out=(2*np.outer(v,v)-I)@out
    print("ordered reflection count and sharpness ratio",M,norm(out-[1.,0.])/(2*sum(np.sin(theta))))
