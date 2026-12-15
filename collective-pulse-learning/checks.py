"""Deterministic and seeded finite checks for #43. No sampled protocol or optimization."""
import platform
from itertools import permutations, product
from math import pi
import numpy as np
import scipy
from numpy.linalg import norm, eigvalsh
from scipy.integrate import solve_ivp

print("Python", platform.python_version(), "NumPy", np.__version__, "SciPy", scipy.__version__, "seed 4315")
rng = np.random.default_rng(4315)
I = np.eye(4, dtype=complex)
S = I[3:, :].T @ I[3:, :]
P = I-S
e = np.eye(3)
sx, sy, sz = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
diff = np.array([(np.kron(a,np.eye(2))-np.kron(np.eye(2),a))/2 for a in (sx,sy,sz)])
s = np.array([0,1,-1,0])/np.sqrt(2)
basis = np.column_stack([a@s for a in diff]+[s])
def adj(A): return A.conj().T
def cross(z):
    X = np.zeros((4,4),complex)
    X[:3,3] = z
    return X+adj(X)
def J(v):
    X = np.zeros((4,4),complex)
    X[:3,:3] = 1j*np.cross(v,e).T
    return X
assert norm(adj(basis)@basis-I)<1e-14
for i in range(3): assert norm(adj(basis)@diff[i]@basis-cross(e[i]))<1e-14
group=[]
for perm in permutations(range(3)):
    for signs in product((1,-1), repeat=3):
        U=I.copy()
        U[:3,:3]=e[list(perm)]*signs
        if np.linalg.det(U).real>0: group.append(U)
assert len(group)==24
errs=[]
for j in range(6):
    lam = rng.uniform(-2,2)
    z = rng.normal(size=3)+1j*rng.normal(size=3)
    b = rng.normal(size=3)
    A = np.zeros((4,4),complex)
    A[:3,:3] = rng.normal(size=(3,3))
    A = A+adj(A)
    H = lam*S+A-np.trace(A)*P/3+J(b)+cross(z)
    for i,k in product(range(3),repeat=2):
        f = rng.uniform(-1,1)
        v = e[k]
        drift = sum((1+f*g[k,i])*g@H@adj(g)/24 for g in group)
        field = sum(g@(H+f*g[k,2]*cross(e[2]))@adj(g)/24 for g in group)
        errs += [norm(drift-lam*S-f*(cross(z[i]*v)+b[i]*J(v))/3),norm(field-lam*S-f*cross(v)/3)]
assert max(errs)<2e-14
print("signed-permutation average (108 comparisons) max residual %.4g"%max(errs))
trip=[]
for v in [*e,*[(e[i]+e[(i+1)%3])/np.sqrt(2) for i in range(3)]]:
    w=e[np.argmin(abs(v))]
    for sign in [-1,1]:
        t=np.r_[w+sign*1j*np.cross(v,w),0]/np.sqrt(2)
        trip.append(np.outer(t,t.conj()))
def check_span(L,d):
    sv=np.linalg.svd(np.array(L).reshape(len(L),16),compute_uv=False)
    assert np.sum(sv>1.e-9)==d
    return sv[d-1]
check_span(trip,9)
pauli=[adj(basis)@np.kron(a,b)@basis for a,b in product([np.eye(2),sx,sy,sz],repeat=2)][1:]
lin=np.array([[np.trace(E@(-1j*(H@X-X@H))).real for H in pauli] for X in trip for E in trip+[cross(v) for v in e]])
assert np.linalg.matrix_rank(lin,tol=1e-9)==14
print("short-time singular values (min nonzero, kernel)",np.linalg.svd(lin,compute_uv=False)[-2:])
rho=.13
def mixer(lam,g,a,l,b,k=0):
    # Integrate the isolated singlet and v transition, plus a real rotation on the complement.
    def integ(w): return l*np.exp(1j*w*l/2)*np.sinc(w*l/(2*pi))
    choose = (abs(integ(lam+g)+integ(lam-g))>=abs(integ(lam+g)-integ(lam-g)))
    f = np.cos if choose else np.sin
    V = (cross(e[k]*a)+b*J(e[k]))/3
    def rhs(t,y):
        return (-1j*(lam*S+f(g*t)*V) @ y.reshape(4,4)).ravel()
    sol=solve_ivp(rhs,(0,l),I.ravel(),rtol=3.e-12,atol=1.e-13,method='DOP853')
    assert sol.success
    return sol.y[:,-1].reshape(4,4)
minimum=[]
for lam, q in product((-1.9,-.04,0,.5,1.78),(.003,.03,.4,1)):
    l=rho/q
    K=[mixer(lam,lam,q,l,0,k) for k in range(3)]
    # Explicit rotations, plus all products g K h reduced by choosing a spanning subfamily.
    spanning=[]
    for U in group:
        trial=spanning+[U]
        if np.linalg.matrix_rank(np.array(trial).reshape(len(trial),16),tol=1e-9)>len(spanning):
            spanning=trial
    assert len(spanning)==10
    smallest=[check_span(trip+[u@x@adj(u) for x in trip for u in gates],16) for gates in (K,[adj(g) for g in K])]
    smallest.append(check_span(spanning+[r@K[0]@s for r in spanning for s in spanning],16))
    minimum.append(smallest)
    a=q*rng.uniform(.5,1)*np.exp(1j*rng.uniform(-pi,pi))
    g=lam+rng.uniform(-.25,.25)/l
    U=mixer(lam,g,a,l,rng.uniform(-2,2))
    y=U@(I[:,0]+1j*I[:,1])/np.sqrt(2)
    t=y[:3]; b=y[3]
    score=abs(b)**2*eigvalsh(np.real(np.outer(t,t.conj())))[1]
    assert score>(rho/40)**2
    X=np.outer(t,t.conj())
    c=t[np.argmax(np.real(np.diag(X)))]
    t0=t*np.conj(c)/abs(c)
    T=np.column_stack((t0.real,-t0.imag))
    w=np.linalg.lstsq(T,(t*b.conjugate()).real,rcond=None)[0]
    d=t0*(w[0]+1j*w[1])
    assert norm(d-t*b.conjugate())<1.e-12
    M=np.column_stack((d.real,-d.imag))
    for tau in (.1,1,100,10000):
        ang=lam*tau
        cs=np.linalg.lstsq(M,(np.exp(1j*ang)*t*b.conjugate()).real,rcond=None)[0]
        assert abs(cs[0]+1j*cs[1]-np.exp(1j*ang))<1.e-12
    print("lambda %5.2f q %.3g score %.6g"%(lam,q,score))
print("minimum singular values (preparation, readout, word)",np.min(minimum,axis=0))
# Identity (2) for constant coupling and exact real-frequency solution.
a=.72; t=1.2
for cutoff in (20,80,320,1280):
    x=np.linspace(-cutoff,cutoff,100*cutoff+1)
    w=np.hypot(a,x/2)
    f=np.exp(-1j*x*t/2)*(np.cos(w*t)+1j*x/(2*w)*np.sin(w*t))
    ratio=np.trapezoid(2*(1-f.real),x)/(2*pi*a*a*t)
    print("band",cutoff,"integral ratio",ratio)
assert abs(ratio-1)<.002
# Intermediate laws for instantaneous kicks, including exact support zeros.
from scipy.special import rel_entr
h_ratio = 0.
kl_ratio = 0.
count = 0
for a in (0.,1e-7,.001,.08,.125,.12501,.2,2.):
    for m in range(300):
        r=rng.dirichlet(.3*np.ones(4))
        if m%3==0:
            r[:3]=0.;r[3]=1.
        ref=np.sqrt(r)
        if m%2:
            unk=ref+10**rng.uniform(-6,0)*rng.normal(size=4)
            unk=abs(unk)/norm(unk)
        else: unk=ref.copy()
        z=rng.normal(size=4)
        z-=z@unk*unk
        z/=norm(z)
        actual=abs(np.cos(a)*unk+np.sin(a)*z)
        assert norm(actual-unk)<=a+1.e-13
        if a>.125:
            q=actual.copy(); star=np.ones(4)/4
        else:
            y=np.clip(actual,ref-a,ref+a)
            q=y/norm(y);star=(r+a*a)/(1+4*a*a)
        baseline=norm(unk-ref)**2
        err=norm(q-actual)**2
        kl=sum(rel_entr(q*q,star))
        assert err<=4*baseline+1.e-14 and kl<=16*a+1.e-13
        if baseline>1.e-18: h_ratio=max(h_ratio,err/baseline)
        if a>0: kl_ratio=max(kl_ratio,kl/a)
        count+=1
print("intermediate laws",count,"max Hellinger and KL ratios",h_ratio,kl_ratio)
# Compare the four acquisition regimes at zero parameters, boundaries and nearby points.
costs=[]
for eps in (1.e-2,1.e-4,1.e-8):
    for mu in (0.,eps**3,eps**2,eps*.99,eps,2*eps,1.):
        for sig in (0.,1.,np.sqrt(mu),np.sqrt(.99*mu),np.sqrt(mu*eps),np.sqrt(1.01*mu*eps)):
            if mu==sig==0: continue
            acquisition = 1/sig**2 if mu==0 else np.log1p(min(mu/sig**2 if sig>0 else np.inf,1/eps))/mu
            target = acquisition+1/(eps**2+mu*eps)
            if mu>=eps: val=1/(mu*eps)+1/mu**2
            elif mu<=sig*sig: val=1/sig**2+1/eps**2
            else:
                w=max(eps,sig*sig/mu)
                val=(1+np.log(1/w))/mu+1/eps**2
                if w>eps:
                    val += np.log(2/sig)/sig+w/(sig*sig)+1/eps+(1+np.log(2/eps))**2/sig
            costs.append(val/target)
print("kick budget boundary tests",len(costs),"unscaled cost ratios",min(costs),max(costs))
assert max(costs)<12
# Mixed peak and area bounds. Ratios concern symbolic costs, not run times.
joint=[]
for eps in (1.e-2,1.e-4,1.e-8):
    for mu in (0.,eps**3,eps**2,eps*.99,eps,2*eps,1.):
        for nu in (mu,np.sqrt(mu),1.,1.01,20.,1.e8):
            b=min(nu,1.)
            for sig in (0.,1.,np.sqrt(mu*b),np.sqrt(.99*mu*b),np.sqrt(mu*eps),np.sqrt(1.01*mu*eps)):
                if mu==sig==0: continue
                logterm = 1/sig**2 if mu==0 else np.log1p(min(mu/sig**2 if sig>0 else np.inf,1/eps))/mu
                target=logterm+1/(sig**2+mu*nu)+1/(eps**2+mu*eps)
                if mu>=eps: val=1/(mu*eps)+1/mu**2
                elif mu*b<=sig*sig: val=1/sig**2+1/eps**2
                else:
                    w=max(eps,sig*sig/mu)
                    val=(1+np.log(1/w))/mu+1/eps**2+1/(mu*b)
                    if w>eps:
                        val+=np.log(2/sig)/sig+w/sig**2+1/eps+(1+np.log(2/eps))**2/sig
                    assert rho/mu >= rho/b and b*(rho/b)<=mu*(rho/mu)+1.e-14
                joint.append(val/target)
print("peak and area boundary tests",len(joint),"unscaled cost ratios",min(joint),max(joint))
assert max(joint)<12
print("All finite checks passed")
