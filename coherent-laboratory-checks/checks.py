"""Finite checks for #50. Run with python -B checks.py in a NumPy environment."""
import os
for variable in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[variable]="1"
import platform
import numpy as np

seed=2026121550
rng=np.random.default_rng(seed)
print("Python",platform.python_version(),"NumPy",np.__version__,"seed",seed)
print("CPU",platform.machine(),"single thread, float64 / complex128")
from functools import reduce

def kron(*ops):
    return reduce(np.kron,ops)

I=np.eye(2)
H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
CX=np.eye(4)[[0,1,3,2]]
SWAP=np.eye(4)[[0,2,1,3]]
P=kron(I,Z,Z,I)
Q=kron(Z,I,X,Z)
pi=np.pi
errors={}
def check(label,diff):
    value=np.max(np.abs(diff))
    errors[label]=max(value,errors.get(label,0.))
    assert value<2e-11,(label,value)
def gate(state,op,axes,dims):
    # Apply a gate independently to all columns (all computational basis states).
    shape=state.shape
    order=list(axes)+[i for i in range(len(dims)+1) if i not in axes]
    moved=state.reshape(*dims,-1).transpose(order)
    out=op @ moved.reshape(len(op),-1)
    return out.reshape(moved.shape).transpose(np.argsort(order)).reshape(shape)
def setup(i,A,B):
    # Gate construction on external x,a,b and private A,B systems.
    dims=[2,2,2,len(A)//2,len(B)//2]
    n=int(np.prod(dims))
    h=gate(np.eye(n),H,[0],dims)
    p=gate(h,CX,[0,1],dims)
    p=gate(p,A,[1,3],dims)
    p=gate(p,CX,[1,2],dims)
    if i:
        p=gate(p,X,[2],dims)
    p=gate(p,B,[2,4],dims)
    if i:
        p=gate(p,kron(Z,Z),[0,2],dims)
    q=gate(h,CX,[0,2],dims)
    q=gate(q,H,[2],dims)
    q=gate(q,B,[2,4],dims)
    q=gate(q,CX,[2,0],dims)
    if i:
        q=gate(q,X,[0],dims)
    q=gate(q,CX,[0,1],dims)
    q=gate(q,A,[1,3],dims)
    if i:
        q=gate(q,Z,[1],dims)
    # First Hadamard on the order bit, then order-controlled circuit.
    return np.block([[p,p],[q,-q]])/np.sqrt(2.)
def randu(n):
    z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    q,r=np.linalg.qr(z)
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def run(A,B):
    dA=len(A)//2
    dB=len(B)//2
    d=dA*dB
    U,V=setup(0,A,B),setup(1,A,B)
    check("full unitary",U.conj().T@U-np.eye(len(U)))
    check("full unitary",V.conj().T@V-np.eye(len(V)))
    alt=U.conj().T @ V[:,:d]
    check("zero initial exterior component",alt[:d,:])
    # Vectorized private matrix blocks in AI,AO,BI,BO order.
    At=A.reshape(2,dA,2,dA)
    Bt=B.reshape(2,dB,2,dB)
    K=np.column_stack([kron(At[a,:,x,:],Bt[b,:,z,:]).ravel()
        for x,a,z,b in np.ndindex((2,2,2,2))])
    for theta in [0.,1e-7,.031,.25,pi/8]:
        c,s=np.cos(theta),np.sin(theta)
        # Explicit coherent path flag after running the branch-one U0^dagger U1.
        arms=np.stack([c*np.eye(len(U),d),s*alt],axis=0)
        arms[:,d:,:]=arms[::-1,d:,:].copy()
        check("path erasure",arms[1])
        out=U@arms[0]
        check("terminal isometry",out.conj().T@out-np.eye(d))
        check("coherent sum",out-c*U[:,:d]-s*V[:,:d])
        t=(np.cos(2*theta)+np.sin(2*theta))/2
        W=(np.eye(16)+t*(P+Q))/4.
        rows=out.reshape(16,-1)
        check("full private Choi",rows.T@rows.conj()-K@W@K.conj().T)
        if np.array_equal(A,SWAP) and np.array_equal(B,SWAP):
            # All Bell-pair inputs, reorder axes to AI,AO,BI,BO.
            probes=.5*rows.reshape(16,2,2,2,2).transpose(0,1,3,2,4).reshape(16,-1)
            rho=probes.T@probes.conj()
            check("swap Choi normalization",rho-W/4)
            delta=rho-(np.eye(16)+.5*(P+Q))/16.
            check("witness and trace norm",np.trace(delta@(P+Q)/np.sqrt(2))
                  -np.sum(np.abs(np.linalg.eigvalsh(delta))))
            check("distance formula",np.sum(np.abs(np.linalg.eigvalsh(delta)))-np.sqrt(2)*(t-.5))

run(SWAP,SWAP)
run(np.eye(4),np.eye(4))
for _ in range(6):
    for da,db in [(1,1),(1,2),(2,2),(3,2),(2,4)]:
        run(randu(2*da),randu(2*db))
print("32 unitary pairs x 5 angles. Gate implementations versus contracted process matrices.")

def counts(T,u,eps,M,w):
    m=(T-10)//2
    b=sum(u)
    h=lambda k:1/(1/eps+w(k)/M)
    L=np.sum(h(np.arange(1.,T+1)))
    D=2*u[2]*np.arange(1.,m+1)+2*(u[0]+u[1])
    hs=h(D)
    total=hs.sum()
    assert L<=6*b*total+1e-12
    angles=hs[::-1]/(4*max(total,total**.5))
    state=np.zeros((2,m+1))
    state[0,0]=1.
    for a in angles:
        c,s=np.cos(a),np.sin(a)
        state=np.array([[c,-s],[s,c]])@state
        state[1]=np.roll(state[1],1)
    check("prefix norm",np.sum(state**2)-1)
    check("unchecked amplitudes",state.sum(axis=1)-np.array([np.cos(angles.sum()),np.sin(angles.sum())]))
    # Final arms of equal excess can be added in probability by V0^dagger V1=0.
    bins=2*u[2]*np.arange(m+1)+2*sum(u[:2])*np.arange(2)[:,None]
    pmf=np.bincount(bins.ravel(),weights=(state**2).ravel())
    check("success bin",pmf[0]-np.prod(np.cos(angles)**2))
    check("underflow",state[1,0])
    tail=np.cumsum(pmf[::-1])[::-1]
    check("tail comparison",np.maximum(tail[D[:-1].astype(int)+1]-np.cumsum(angles**2)[:-1][::-1],0))
    cost=np.dot(w(np.arange(1.,len(pmf))),pmf[1:])
    budget=np.dot(w(D[::-1]),angles**2)
    assert cost<=budget*(1+1e-10)
    assert pmf[1:].sum()<=eps/16+1e-11
    assert budget<=M/16+1e-11
    theta=angles.sum()
    exact=(np.cos(2*theta)+np.sin(2*theta)-1)/np.sqrt(2)
    assert exact+1e-12 >= min(1.,np.sqrt(L))/(4*np.sqrt(12*b))
    return exact/min(1.,np.sqrt(L))
ratios=[]
for u in [(1,1,1),(5,6,8)]:
    for w in [lambda k:k**2,lambda k:k**.6,lambda k:k*np.log1p(k)**2,
              lambda k:1.+10**8*(k>2*sum(u)),lambda k:k**0.]:
        for T in [16,17,59,203,1010,2059]:
            for eps in [1.,.03,1e-4,1e-8]:
                for mult in [1.,1000.,np.inf]:
                    ratios.append(counts(T,u,eps,mult*eps*w(float(2*sum(u))),w))
print(len(ratios),"counter cases (2 readouts x 5 weights x 6 grids x 4 tolerances x 3 budgets)")
print("observed constructive distance / min(1,sqrt(L))",min(ratios),max(ratios))
for key,value in errors.items():
    print(key,"max absolute residual",f"{value:.4g}")
print("PASS. Finite checks only. No optimization over arbitrary networks, testers or extensions.")
