"""Scalar bounds are exact. Matrix checks are finite floating-point stress tests."""
from fractions import Fraction as Q
import numpy as np
import sys

assert __debug__
D = Q(1,4096)
r = Q(1,64)
assert r*r == D
assert (1-Q(3,2)*D-2*r-2*D)/2>Q('.48')
assert 3+4*(1+Q('.708'))*Q('3.874')<30
assert Q('.708')**2>Q(1,2) and Q('3.874')**2>15
m=Q(3,2)*D
sm=Q('1.225')*r
sl=Q('1.733')*r
assert sm**2>=m and sl**2>=2*m
assert m+2*(Q('1.415')*r+r)*sm<31*D and Q('1.415')**2>=2
assert 4*D+3*m+4*sm<6*r and 3*r+31*D<4*r
assert 2*sl+D*(sl+2*sm)+(4*D+D*(2+2*m+4*sm)+D*D*m)/(2*r)<9*r
assert 62*D+(31*D)**2<63*D
upper=(1+31*D)*(2*r+2*D+246*D+m)+121*D
lower=Q('.48')**2-79*D
assert upper<Q('.13')<Q('.21')<lower
print('exact scalar checks passed, (9) upper and lower:',float(upper),float(lower))
print(sys.version.split()[0],np.__version__)
rng=np.random.default_rng(2915)
def ran(*a): return rng.normal(size=a)
def cm(*a):return ran(*a)+1j*ran(*a)
def J(n):return np.kron([[0.,-1.],[1.,0.]],np.eye(n))
def realify(H):return np.block([[H.real,-H.imag],[H.imag,H.real]])
def nuc(A):return np.linalg.svd(A,compute_uv=False).sum()
def frm(Z):return np.column_stack((Z.real,-Z.imag))
errs=[]
for n in [1,2,3,4,5,7,9,11,15]:
 for _ in range(50):
  j=J(n)
  Z=cm(12,n)
  ratios=rng.uniform(size=n)
  C=frm(Z*np.sqrt(1+ratios))
  weights=(1-ratios)/(1+ratios)**2
  gram=((Z*ratios/(1+ratios))@Z.conj().T+(Z.conj()/(1+ratios))@Z.T)
  errs.append(np.max(abs(gram.imag-(C@j*np.tile(weights,2))@C.T)))
  R=ran(2*n,2*n)
  minus=(R+j@R@j)/2
  anti=(minus-minus.T)/2
  u=np.linalg.svd(anti)[2][-1]
  if n%2: errs.append(np.linalg.norm(anti@u))
  elif n==2:
   A=np.array([[0.,1.],[-1.,0.]])
   assert np.linalg.matrix_rank(np.kron(np.diag([1.,-1.]),A))==4
  v=R@u
  errs.append(abs(-v@j@R@j@u-(np.linalg.norm((R-minus)@u)**2-np.linalg.norm(minus@u)**2)))
print('450 realification and orientation tests, max residual',max(errs))
assert max(errs)<1e-11
errs=[]
j=J(2)
for k in [1e-6,.01,.25,.8,1.,1.2,7.,10.,1e5,1e7]:
 p=np.array([1,1,k])/(2+k)
 rho=np.diag(p)
 xi=abs(k-1)/(1+k)
 fac=np.sqrt(k/(2*(1+k)))
 Y=np.zeros((8,3,3),complex)
 Y[0,0,0]=1/np.sqrt(2*p[0]);Y[0,1,1]=-Y[0,0,0]
 Y[1,0,1]=1/np.sqrt(2*p[0]);Y[2,0,1]=1j*Y[1,0,1]
 for a in [0,1]:
  Y[a+3,a,2]=fac/np.sqrt(p[a]+p[2])
  Y[a+5,a,2]=-1j*Y[a+3,a,2]
 Y+=np.triu(Y,1).conj().transpose(0,2,1)
 X=Y.copy();X[3:]/=1+xi
 G=np.einsum('i,aij,bji->ab',p,X,X)
 t=np.trace(G).real+nuc(G.imag)
 cost=np.einsum('i,aij,aji->',p,X,Y).real
 errs.extend([abs(t-cost),abs(cost-3-min(k,1))])
 K=(rho@Y+Y@rho)/2
 V=cm(100,3)
 lhs=np.linalg.norm(np.einsum('vi,aij,vj->va',V.conj(),K,V),axis=1)**2
 rhs=(abs(V)**2@p)*(abs(V[:,:2])**2).sum(axis=1)/2
 errs.append(np.max(np.abs(lhs/rhs-1)))
 for _ in range(100):
  L=cm(2,2);H=L.conj().T@L
  V=ran(8,4);V/=np.linalg.norm(V,2)
  A=V@realify(L)
  B=ran(8,4)
  assert np.sum(A*B)**2 <= 2*np.trace(H).real/(1+xi)*(np.sum(B**2)+xi*nuc(B@j@B.T))+1e-10
print('10 qutrit spectra, 1000 vector equality checks and 1000 dual checks, max equality residual',max(errs))
assert max(errs)<1e-11
