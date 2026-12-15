"""Local checks. Uses no downloaded data. Run with single-threaded BLAS."""
import sys
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

print("Python",sys.version.split()[0],"NumPy",np.__version__,"SciPy", scipy.__version__)
seed=631215
print("seed",seed)
rng=np.random.default_rng(seed)
worst=np.zeros(5)
nc=0
def adj(a):return a.conj().T
def norm(a):return np.linalg.norm(a)
def comm(a,b):return a@b-b@a
def tensor(n,i,p):
    return np.kron(np.eye(2**i),np.kron(p,np.eye(2**(n-1-i))))
def moduli(m):
    u,s,v=np.linalg.svd(m)
    return (adj(v)*s)@v,(u*s)@adj(u)
def random_m(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
# Check (3), projected frequency product, and skew sign recurrences
# by full matrix diagonalization. Energies here include the scalar term.
for n in (2,3,4):
    for h in (.21,.95):
        beta=1.7
        X=[tensor(n,i,[[0,1],[1,0]]) for i in range(n)]
        Z=[tensor(n,i,np.diag([1.,-1.])) for i in range(n)]
        H=-sum(Z[i]@Z[j] for i in range(n) for j in range(i))/n-h*sum(X)
        E,U=np.linalg.eigh(H)
        w=E[:,None]-E[None,:]
        rho=np.exp(-beta*E)
        rho/=rho.sum()
        sandwich=(rho[:,None]*rho[None,:])**.25
        R=[np.exp(-w*w)*(adj(U)@z@U) for z in Z]
        J=[np.exp(-beta*w/4)*r for r in R]
        D=sum(adj(j)@j for j in J)/(2*np.cosh(beta*w/4))
        def form(m):
            return np.vdot(m,D@m+m@D-sum(r@m@r for r in R)).real
        for _ in range(4):
            nc+=1
            M=random_m(2**n)
            M/=norm(M)
            B=M/sandwich
            qr=form(M)
            # Independent time integral, with tails suppressed by sech.
            def integrand(t):
                return sum(norm(sandwich*comm(r*np.exp(1j*t*w),B))**2 for r in R)/(beta*np.cosh(2*np.pi*t/beta))
            integ,err=quad(integrand,-13,13,epsabs=1.e-11,epsrel=1.e-11,limit=300)
            assert err<1.e-9
            m1,m2=moduli(M)
            worst[0]=max(worst[0],abs(integ-qr))
            worst[1]=max(worst[1],form(m1)+form(m2)-2*qr)
            L=random_m(2**n)
            for z in (0.,w[0,-1],w[-2,1]):
                m=np.exp(-(w-z)**2)
                chosen=abs(w-z)<1.e-11
                left=sandwich*(L@(m*B))
                right=(L*np.exp(-beta*w/4-w*w))@M
                worst[2]=max(worst[2],norm((left-right)*chosen))
# In one spin compare a spectrally truncated sign with the excised resolvent.
# Use a common-parent Z coupling between adjacent spins.
def solve(n,j,h):
    m=np.arange(-j,j+1)
    t=h*np.sqrt((j-m[:-1])*(j+m[:-1]+1))
    E,V=eigh_tridiagonal(-2*m*m/n,-t,lapack_driver='stev')
    P=(V.T*np.sign(m))@V
    O=P*(abs(E[:,None]-E[None,:])<=1)
    return m,E,V,P,O
for n in (15,16,31,32):
    for h in (.26,.84):
        j=n/2
        m,E,U,P,O=solve(n,j,h)
        s,F,V,Q,A=solve(n,j-1,h)
        Z=(U[1:-1].T*np.sqrt(1-(s/j)**2))@V
        worst[3]=max(worst[3],norm(P@Z-Z@Q))
        for a,ea in enumerate(E):
            d=E-ea
            Y=np.divide(Z,d[:,None],out=np.zeros_like(Z),where=abs(d[:,None])>1)
            worst[4]=max(worst[4],norm((P-O)[a]@Z+((ea-E)*P[a])@Y))
print("trials",nc,"max errors or positive violation (form, modulus, projection, intertwining, resolvent)")
print(worst)
assert max(worst)<2.e-10
def action(h,r):
    return r*np.arccosh(r/h)-np.sqrt(r*r-h*h)
# Continuum action quadrature, along with finite-volume central growth.
for h,r in ((.41,.8),(.32,.99),(.75,.9)):
    x0=np.sqrt(r*r-h*h)
    S,err=quad(lambda x:np.log(np.sqrt(r*r-x*x)/h),0,x0,epsabs=1.e-13,epsrel=1.e-13)
    assert abs(S-action(h,r))<1.e-11 and err<1.e-10
    print("bottom action",h,r,round(S,9))
# Work on half intervals to avoid loss of parity when splittings round to zero.
h=.64
print("n, rate from center-to-well amplitude ratio, continuum action")
for n in (80,160,320,640,1280):
    j=n//2
    m=np.arange(j+1)
    t=h*np.sqrt((j-m[:-1])*(j+m[:-1]+1))
    t[0]*=np.sqrt(2)
    # Obtain the central ratio of the lowest positive mode by starting
    # the recurrence from the center to moderate cancellation.
    E=eigh_tridiagonal(-2*m*m/n,-t,eigvals_only=True,select='i',select_range=(0,0))[0]
    # Starting at the Neumann edge, stop just at the well center.
    u0,u1=1.,-E/t[0]
    for k in range(1,int(j*np.sqrt(1-h*h))):
        u0,u1=u1,((-2*k*k/n-E)*u1-t[k-1]*u0)/t[k]
    assert u1>0
    print(n,round(2*np.log(u1)/n,9),round(action(h,1.),9))
print("Finite checks only. No estimate of a mixing time from the barrier test.")
