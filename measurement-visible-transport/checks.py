"""Independent finite checks of the stabilizer reduction, atom and interpolation."""
import os
for name in ("OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import platform
from fractions import Fraction
from collections import Counter
from math import prod
from itertools import product
import numpy as np

seed=2026121512
rng=np.random.default_rng(seed)
print("Python",platform.python_version(),"NumPy",np.__version__,platform.machine())
print("single thread, seed",seed,"complex128, integer enumeration, rational interpolation")

def F(n):
    return prod(2**i+1 for i in range(1,n+1))
def spaces(n):
    # Local labels are the two bits x,z for I,X,Z,Y. Apply local H,S
    # and nearest-neighbor CNOT to the full initial diagonal subgroup.
    transforms=[]
    for i in range(n):
        mask=1<<(2*i)
        transforms.append([x ^ (3*mask if ((x^(x>>1))&mask) else 0) for x in range(4**n)])
        transforms.append([x ^ ((x&mask)<<1) for x in range(4**n)])
        if i:
            transforms.append([x ^ ((x&(mask>>2))<<2) ^ ((x&(mask<<1))>>2)
                               for x in range(4**n)])
    diagonal=tuple(sum((2*b)<<(2*i) for i,b in enumerate(bits))
                   for bits in product([0,1],repeat=n))
    diagonal=tuple(sorted(diagonal))
    seen={diagonal}
    pending=[diagonal]
    while pending:
        L=pending.pop()
        yield L
        for tab in transforms:
            child=tuple(sorted(map(tab.__getitem__,L)))
            if child not in seen:
                seen.add(child)
                pending.append(child)

for n in range(1,6):
    count=separable=0
    if n==5:
        good=Counter()
        conditioned=Counter()
    for S in spaces(n):
        count+=1
        separable+=int(S[1]<4)
        if n==5 and not any(x in (4,8,12) for x in S):
            # N=4, a=m=1, A and R in the first two digits, B on 3 qubits.
            cosets=Counter(x&15 for x in S if not (x&(16+64+256)))
            L=tuple(sorted(cosets))
            assert len(L)==4 and set(cosets.values())=={cosets[0]}
            r=cosets[0].bit_length()-1
            assert cosets[0]==1<<r
            conditioned[r]+=1
            if S[1]>=16:
                good[L]+=1
    assert count==F(n)
    assert separable==F(1)*F(n-1)
    print("n",n,"Lagrangians",count,"product 1|rest",separable,
          "fraction",Fraction(separable,count))
assert len(good)==15 and len(set(good.values()))==1
print("N=4,m=a=1, R mixed, r counts",sorted(conditioned.items()))
print("AR mixed:",len(good),"orientations, multiplicity per orientation",next(iter(good.values())))

bound=Fraction()
for ell in (1,2,5,13):
    for j in range(12):
        nodes=[1<<b for b in range(j+1)]
        for r in range(18):
            x=1<<r
            q=sum(Fraction(1,z**ell)*prod(Fraction(x-y,z-y) for y in nodes if y!=z)
                  for z in nodes)
            b=Fraction(x**(ell-1)*prod(x-y for y in nodes),2**(j*(j+1)//2))
            if r<=j:
                assert q*x**ell==1 and b==0
            else:
                assert b>0
                bound=max(bound,abs(1-q*x**ell)/b)
print("864 exact interpolation/majorant grid points. Largest observed ratio",float(bound))

def dagger(x):
    return x.conj().T
H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
S=np.diag([1.,1j])
X=np.array([[0,1],[1,0]])
Z=np.diag([1.,-1.])
CX=np.eye(4)[[0,1,3,2]]
def gate(psi,op,targets,n):
    shape=psi.shape
    order=targets+[i for i in range(n+1) if i not in targets]
    moved=psi.reshape(*([2]*n),-1).transpose(order)
    out=op@moved.reshape(len(op),-1)
    return out.reshape(moved.shape).transpose(np.argsort(order)).reshape(shape)
def clifford(n,cols):
    x=cols.copy()
    for _ in range(20*n):
        a,b=map(int,rng.choice(n,2,replace=False))
        x=gate(x,H,[a],n)
        if rng.integers(2):
            x=gate(x,S,[b],n)
        x=gate(x,CX,[a,b],n)
    return x
def haar(d):
    q,r=np.linalg.qr(rng.standard_normal((d,d))+1j*rng.standard_normal((d,d)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def moments(rows):
    ans=[np.zeros((2**k,2**k),complex) for k in range(1,4)]
    for row in rows:
        p=np.vdot(row,row).real
        if p<1e-20:
            continue
        v=row/np.sqrt(p)
        w=np.array([1.])
        for A in ans:
            w=np.kron(w,v)
            A+=p*np.outer(w,w.conj())
    return ans
def defect(M):
    rank=round(np.log2(len(M)))+1
    ev=np.linalg.eigvalsh(M)
    return 1-np.minimum(np.maximum(ev,0.),1/rank).sum()

errs={}
def check(key,delta):
    err=float(np.max(np.abs(delta)))
    errs[key]=max(errs.get(key,0.),err)
    assert err<1e-10,(key,err)
tested=0
repeat=0
for _ in range(150):
    # Four physical qubits. The two columns encode a logical qubit.
    enc=clifford(4,np.eye(16,dtype=complex)[:,[0,8]])
    # Bell encoder blocks on A,R indexed by the B record.
    blocks=enc.reshape(2,8,2).transpose(1,0,2).reshape(8,4)/np.sqrt(2)
    if np.linalg.norm(blocks.T@blocks.conj()-np.eye(4)/4)>1e-10:
        continue
    tested+=1
    basis=[]
    for w in blocks:
        if np.linalg.norm(w)<1e-10:
            continue
        z=w/np.linalg.norm(w)
        if not any(abs(np.vdot(z,y))>1-1e-10 for y in basis):
            basis.append(z)
    repeat+=int(sum(np.linalg.norm(w)>1e-10 for w in blocks)>len(basis))
    assert len(basis)==4
    check("conditional basis orthogonality",np.array(basis)@dagger(np.array(basis))-np.eye(4))
    v=haar(2)[:,0]
    actual=moments((enc@v).reshape(2,-1).T)
    model=moments((np.array(basis).reshape(4,2,2)@v)/np.sqrt(2))
    for k,(x,y) in enumerate(zip(actual,model),1):
        check("physical vs contracted model M"+str(k),x-y)
print("finite encoders tested",tested,"of 150, including",repeat,"with repeated rays")
assert tested and repeat

from functools import reduce
pauli=np.array([reduce(np.kron,ops) for ops in product((np.eye(2),X,Z,1j*X@Z),repeat=4)])
def xi4(v):
    return np.sum(np.abs((pauli @ v)@v.conj())**4)/16
samples=[]
violations=[]
bell=CX@np.kron(H,np.eye(2))
for t in range(1024):
    U=haar(4)
    v=U.reshape(-1)/2
    samples.append(xi4(v))
    if t<48:
        # All columns of a random four-qubit Clifford rotate the R basis.
        C=clifford(4,np.eye(16,dtype=complex))
        for split in (True,False):
            b=np.kron(np.eye(2),C)
            if not split:
                b=b@np.kron(bell,np.eye(8))
            row=(b.T.reshape(32,2,16)@v)/np.sqrt(2)
            M=moments(row)
            check("model first moment",M[0]-np.eye(2)/2)
            for k in (2,3):
                gap=1-2/(k+1)-defect(M[k-1])
                if split:
                    check("product orientation atom",gap)
                else:
                    violations.append(gap)
        # Directly act on halves of two maximally entangled pairs in a
        # scrambled complement, followed by a final Clifford.
        before=clifford(2,np.eye(4,dtype=complex)).T/2
        after=clifford(4,(U@before).reshape(16))
        check("injection purity",xi4(after)-samples[-1])
for key,val in errs.items():
    print(key,"max residual",f"{val:.5g}")
print("nonproduct orientation sampled minimum strict deficit",min(violations))
assert min(violations)>1e-10
print("Haar Choi purity, 1024 draws",np.mean(samples),"standard error",
      np.std(samples,ddof=1)/np.sqrt(len(samples)),"analytic",59/224)
print("PASS. Finite counts and examples. No numerical inference of TV bounds or genericity.")
