"""Check finite Gibbs ratios, extrapolation weights and the Drude mesh crossover."""
from fractions import Fraction
from math import comb, factorial, prod
from itertools import product
import sys
import numpy as np
import scipy
from scipy.linalg import eigh, norm

print("Python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
H=.67*X+.12*Z
terms=[(.16,2.4,Z),(.21,3.1,X)]
def gibbs(H,terms,L=None):
    d=L or 2
    n=len(terms)
    bath=d**n
    indices=np.indices([d]*n).reshape(n,-1)
    free=np.array([z for x,z,A in terms])@indices
    out=np.kron(H,np.eye(bath))+np.kron(I,np.diag(free))
    for j,(x,z,A) in enumerate(terms):
        T=np.diag(np.sqrt(np.arange(1,d,dtype=float)),1)
        g=np.sqrt(x*z) if L else np.sqrt(x*z/np.tanh(z/2))
        site=np.kron(np.eye(d**j),np.kron(T+T.T,np.eye(d**(n-1-j))))
        out+=g*np.kron(A,site)
    E,U=eigh(out)
    return np.trace(((U*np.exp(-E))@U.T).reshape(2,bath,2,bath),axis1=1,axis2=3)/np.exp(-free).sum()

def f(x,z):
    return np.cosh(np.sqrt((z/2)**2+x*z/np.tanh(z/2)))/np.cosh(z/2)

for B in (H,-.7*I):
    modes=[(x,z,I if B is not H else A) for x,z,A in terms]
    spin=gibbs(B,modes)
    osc=gibbs(B,modes,12)
    delta=norm(gibbs(B,modes,10)-osc,2)
    defect=norm(osc-spin,2)
    upper=np.exp(norm(B,2))*(np.exp(sum(x for x,z,A in modes))-prod(f(x,z) for x,z,A in modes))
    print("two modes: L10 to L12 %.4g, spin error %.8g, sharp bound %.8g"%(delta,defect,upper))
    assert defect<=upper+1e-8 and delta<1e-6
    if B is not H:assert abs(defect-upper)<1e-8

# At fixed z the one-mode defect is quadratic in mass.
for z in (.0001,.7,12.):
    x=.5
    u=z/2
    c=(np.sinh(u)*np.cosh(u)-u)/(2*u*np.sinh(u)**2)
    cs=[(x-m*np.log(f(x/m,z)))*m/x**2 for m in (100,1000,10000)]
    print("z",z,"scaled deficits",np.round(cs,7),"expected %.7g"%c)
    assert abs(cs[-1]-c)<1e-4

def rule(K):
    D=8*K**3
    m=[2*D]+[(D+j*j-1)//(j*j) for j in range(1,K+1)]
    c=[prod(Fraction(a,a-b) for b in m if b!=a) for a in m]
    assert len(set(m))==len(m)
    assert sum(c)==1
    for r in range(1,K+1):
        assert sum(w/a**r for a,w in zip(m,c))==0
    return m,c
for K in (1,2,4,8,16,32):
    m,c=rule(K)
    print("K",K,"total copies",sum(m),"weight norm %.6g"%float(sum(map(abs,c))))

# Exact decomposition into total-spin sectors for m identical bath spins.
def copies(m,x,z):
    total=np.zeros((2,2))
    for k in range(m//2+1):
        dim=m-2*k+1
        mult=comb(m,k)-(comb(m,k-1) if k else 0)
        j=np.arange(1,dim)
        T=np.diag(np.sqrt(j*(dim-j)),1)
        free=z*np.arange(dim)
        op=np.kron(H,np.eye(dim))+np.kron(I,np.diag(free))
        op+=np.sqrt(x*z/(m*np.tanh(z/2)))*np.kron(Z,T+T.T)
        E,U=eigh(op)
        W=np.trace(((U*np.exp(-E))@U.T).reshape(2,dim,2,dim),axis1=1,axis2=3)
        total+=float(mult)*np.exp(-k*z-m*np.log1p(np.exp(-z)))*W
    return total
x,z=.49,1.6
for m in (1,2,3,4):
    assert norm(copies(m,x,z)-gibbs(H,[(x/m,z,Z)]*m),2)<1e-12
ref=gibbs(H,[(x,z,Z)],36)
assert norm(ref-gibbs(H,[(x,z,Z)],30),2)<1e-12
for K in (1,2,3):
    ms,cs=rule(K)
    data=[copies(m,x,z) for m in ms]
    estimate=sum(float(c)*W for c,W in zip(cs,data))
    err=norm(estimate-ref,2)
    plain=norm(data[0]-ref,2)
    print("K",K,"largest single bath error %.5g, extrapolated %.5g"%(plain,err))
    assert err<plain

# Drude static term. Truncate u=Lz at 90. Here L>=16 and the omitted tail is exponential.
def scaled(L,b):
    u=(np.arange(int(90/b))+.5)*b
    weights=2/np.pi*(np.arctan((u+b/2)/L)-np.arctan((u-b/2)/L))
    return L*L*weights@(np.expm1(u/L)/np.expm1(u))
for b in (.02,.5,3.,10.,30.):
    u=(np.arange(int(90/b))+.5)*b
    limit=2/np.pi*b*np.sum(u/np.expm1(u))
    vals=[scaled(L,b) for L in (16,256,4096)]
    print("mesh product",b,"scaled mass",np.round(vals,7),"limit %.7g"%limit)
    assert abs(vals[-1]-limit)<.001
print("Finite checks passed. No claim of interval arithmetic or universal numerical proof.")
# The normalized probes. Two diagonal ratios and a transverse magnetization.
P=np.diag([0.,1.])
for scale in (1.,.5):
    op=gibbs(0*Z,[(x,z,np.sqrt(scale)*P)])
    assert abs(op[1,1]/op[0,0]-f(x*scale,z))<1e-13
b=.8
s,w=np.polynomial.hermite.hermgauss(64)
for z in (.9,2.,8.,32.):
    v=x*z/(2*np.sinh(z/2))
    y=np.sqrt(b*b+4*v*s*s)
    cap=np.dot(w,b*np.sinh(y)/y)/np.dot(w,np.cosh(y))
    assert cap<np.tanh(b)
    def mag(L):
        op=gibbs(b*X,[(x,z,Z)],L)
        return -np.trace(X@op)/np.trace(op)
    got=mag(56)
    assert abs(got-mag(48))<1e-11 and got<cap
    print('transverse z',z,'magnetization %.9f static cap %.9f bare %.9f'%(got,cap,np.tanh(b)))
print("Normalized probes passed.")
