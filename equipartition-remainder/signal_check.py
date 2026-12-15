"""Deterministic quadrature and a separate small-system check of the sequential test."""
from math import sqrt, pi, exp
from pathlib import Path
import scipy, sys, numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from scipy.linalg import expm
from numpy.linalg import eigh, norm
print(sys.version.split()[0],np.__version__,scipy.__version__)
def phi(x):return exp(-x*x/2)/sqrt(2*pi)
def hermfun(X,f):
 d,U=eigh(X)
 return (U*f(d))@U.conj().T
def pair(c):
 a=np.diag([1.,0.])
 b=np.outer([c,sqrt(1-c*c)],[c,sqrt(1-c*c)])
 t=(a+b)/2
 w=(a+3*b)/4
 A=hermfun(t,np.log);B=hermfun(w,np.log);H=A-B
 g=np.trace((a-b)@H)/2
 V=sum(np.trace(x@H@H)-np.trace(x@H)**2 for x in (a,b))/2
 assert g>0 and V>0 and norm(A@B-B@A)>1e-4
 return t,w,A,B,g,V
m=-1.
a=phi(m)/ndtr(m)
b=m+a
v=1-a*b
xs=np.linspace(-3,3,301)
cols=[xs]
for c in [.25,.5]:
 t,w,A,B,g,V=pair(c);s=sqrt(V);q=sqrt(V+g*g*v)
 def one(x):
  return quad(lambda z:ndtr((q*x-g*(z+a))/s)*phi(z),-np.inf,m,epsabs=1e-14,epsrel=1e-13)[0]/ndtr(m)-ndtr(x)
 def two(x):
  y=(q*x-g*b)/s
  return ndtr(y)+quad(lambda z:ndtr((q*x-s*z)/g-a)*phi(z),y,np.inf,epsabs=1e-14,epsrel=1e-13)[0]/ndtr(m)-ndtr(x)
 vals=np.array([one(x) for x in xs]);diff=max(abs(two(x)-y) for x,y in zip(xs,vals))
 assert diff < 1e-11
 print('overlap',c,'gamma',g,'s',s,'m',m,'b',b,'u',g*sqrt(v)/q,'max delta',diff,'H',vals[[100,150,200]])
 assert (np.sign(vals[[100,150,200]])==[-1,-1,1]).all()
 cols.append(100*vals)
np.savetxt('curves.csv',np.array(cols).T,delimiter=',',header='x,quarter_pp,half_pp',comments='',fmt='%.15g')
# Tensor powers, non-real changes of basis, and compact cosine pointers.
# The numerical kernel need only be H1. The analytic proof uses a smooth bump.
def power(a,n):
 z=np.eye(1)
 for i in range(n):z=np.kron(z,a)
 return z
def test(n):
 tau,omega,*_=pair(.5)
 U=expm(1j*np.array([[.3,.1],[.1,-.9]]))
 tau=power(U@tau@U.conj().T,n);omega=power(U@omega@U.conj().T,n)
 ea,X=eigh(tau); eb,Y=eigh(omega);aa,bb=np.log(ea),np.log(eb);w=n**(1/3);r=.15*n
 cuts=np.unique(np.r_[bb-w,bb+w,aa-r])
 nodes,weights=np.polynomial.legendre.leggauss(40)
 T=0;upper=0;total=0
 for l,h in zip(cuts[:-1],cuts[1:]):
  for b,v in zip((l+h)/2+(h-l)/2*nodes,(h-l)/2*weights):
   z=(b-bb)/w
   K=(Y*(np.cos(z*pi/2)*(abs(z)<1)/sqrt(w)))@Y.conj().T
   T+=v*K@(X*(aa>=b+r))@X.conj().T@K
   upper+=v*exp(-r-b)*K@tau@K
   total+=v*K@K
 err=norm(total-np.eye(2**n));slack=eigh(upper-T)[0][0]
 beta=np.trace(T@omega).real
 print('n',n,'normalization error',err,'operator slack',slack,'beta',beta,'tilted bound',np.trace(upper@omega).real)
 assert err<1e-11 and slack>=-1e-11 and beta<=np.trace(upper@omega).real+1e-11<=exp(w-r)+1e-10
for n in [1,2,3,4]:test(n)
