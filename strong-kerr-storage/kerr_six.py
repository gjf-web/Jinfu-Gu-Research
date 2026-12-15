"""Interval verification of tangent and derivative bounds in the local proof."""
from fractions import Fraction as Q
from math import isqrt
from math import factorial
assert __debug__
S=10**25
class I:
 def __init__(self,x,y=None):
  if y is None:
   a=Q(x)*S; self.l=int(a//1); self.u=int(-(-a//1))
  else:self.l=x;self.u=y
  assert self.l<=self.u
 def __add__(a,b):
  b=iv(b);return I(a.l+b.l,a.u+b.u)
 __radd__=__add__
 def __neg__(a):return I(-a.u,-a.l)
 def __sub__(a,b):return a+-iv(b)
 def __rsub__(a,b):return -a+b
 def __mul__(a,b):
  b=iv(b);v=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
  return I(min(v)//S,-(-max(v)//S))
 __rmul__=__mul__
 def __truediv__(a,b):
  b=iv(b);assert b.l>0
  return a*I(S*S//b.u,-(-S*S//b.l))
 def __rtruediv__(a,b):return iv(b)/a
 def __pow__(a,n):
  assert n>=0
  b=I(1)
  for _ in range(n):b=b*a
  return b
 def __repr__(a):return str((a.l/S,a.u/S))
 def above(a,b):return a.l>iv(b).u
 def below(a,b):return a.u<iv(b).l
def iv(a):return a if isinstance(a,I) else I(a)
def box(a,b):return I(iv(a).l,iv(b).u)
def rt(a):
 a=iv(a);assert a.l>=0
 return I(isqrt(a.l*S),isqrt(a.u*S)+1)
# Fixed test and outward bounds. The largest argument of sinc is below 2.63.
c=sum(Q(1,5)**i/i for i in range(1,41))
chi=box(c,c+Q(1,5)**41*Q(5,4)/41)
eta=I('.8');g=I('.2');t=rt(eta)
def k(j,r):
 x=j*Q(r)/2
 assert 0<x<Q('2.63')
 def sinc(n):
  return sum((-x*x)**l/factorial(2*l+1) for l in range(n+1))
 si=box(sinc(19),sinc(18))
 return chi/g*rt((g*g+4*eta*x*x*si*si)/(chi*chi+4*x*x))
r='1.04813726'
l=I('.96463');s=I('.00559944')
p=1/(3+3*s*s);z=rt(p)*l;w=rt(1-z*z);beta=1-s*s
V=rt(eta**3*beta+eta**6*s*s)
d=l*rt(1-p)-V*w
Z=rt(1-p*(1-V*V+d*d))
h=rt(3*eta**2*k(2,r)**2*beta+6*eta**5*k(5,r)**2*s*s)
B=3*eta*g*g*beta+g**3*beta*z*z+20*g**3*eta**6*s*s*w*w*beta/V**2
B-=2*g**3*rt(20)*eta**3*s*beta*z*w*k(3,r)**3/V
B+=s*s*(6*eta*g**5+g**6*z*z)
G=g*l*l+2*g*l*h-d*d-2*t*(1-Z)/p-B
print('six-photon lower test G at',r,G)
assert G.above('0.0000000005')
M=I('1.146197')
r='1.0482'
loss=g*I('.945')*I('.9936')*(M**2-3*eta**2*k(2,r)**2)/M
print('mandatory coherence subtraction at',r,loss)
dlo=I('.945')*rt('.66')-t**3*rt(1-I('.328')*I('.945')**2)
assert dlo.above('.165')
ratio=t/rt(1-I('.328')*I('.488'))
assert (ratio+(1+ratio)*dlo*rt(1-I('.34')*I('.985')**2)/t**3).above('1.34')
r0=Q('1.048')
for n in (6,7):
 x=Q(n-1)*r0/2
 assert x>=Q('2.62') and Q(n-1)*Q('1.05')/2<=Q('3.15')
 assert (rt(n)*t**(n-1)*chi*rt(g*g+4*eta*I('.53')**2)/(g*(n-1)*r0)).below('.36')
assert (rt(8)*t**7*9*chi/(7*r0)).below('.36')
C=I('.189')*(M-I('.36')**2/M)-I('.096')+(eta**3-eta**6)*I('1.34')-I('.008')*I('.34')*I('.985')**2
assert C.above('.43')
pmax=I('.34')*I('.985')**2
assert rt(pmax).below('.575') and rt(pmax*(1-pmax)).below('.471')
assert (rt(M/'.189')/'1.13').below('2.2') and (I('.915')/'1.13').below('.82')
assert (2*rt(I('.008')*I('.017'))*I('.575')).below('.014')
assert (I('.014')*I('.82')+(I('.014')*I('2.2'))**2/4).below('.012')
for n,P in [(6,I('.08192')),(7,35*g**3*eta**4),(8,I(1))]:
 cross=2*rt(I('.008')*P)*I('.471')*(9*chi/((n-3)*r0))**3
 print('third-loss cross bound starting at',n,cross)
 assert cross.below('.00630')
C+=I('.05')*I('.328')-I('.022')-I('.012')
assert C.above('.41')
# Three units of excess energy cost .05 * .328, not three times that.
top=I('.000007')+I('.00630')**2/(4*I('.41'))
print('upper cost',top)
assert top.below('.0000313') and loss.above('.0000326')
