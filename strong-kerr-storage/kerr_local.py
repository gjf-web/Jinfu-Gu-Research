"""Interval verification of tangent and derivative bounds in the local proof."""
from fractions import Fraction as Q
from math import isqrt
from kerr_coarse import c,cp,sincover
assert __debug__
S=10**13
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
t=rt('.8');g=I('.2');u=I('.488');chi=box(c,cp);r0=Q('1.048')
def M3(r):
 x=I(r)
 si=box(sincover(r,9),sincover(r,8))
 return rt(I('1.92')*(chi**2+80*chi**2*x*x*si**2)/(chi**2+4*x*x))
M=I('1.146197')
assert M3(r0).below(M) and M3(r0).above('1.146196')
assert (rt(5)*t**4*9*chi/(4*r0)).below('.69')
assert (2*t**3*3*chi/r0).below('.915')
assert (I('.0512')*(M/rt('1.92'))**6).below('.017')
assert (I('.08192')*(3*chi/r0)**6).below('.017')
assert ((9*chi/(4*r0))**6).below('.017')
def terms(p,l):
 q=rt(1-p);v=rt(1-p*l*l)
 d=l*q-t**3*v
 if not d.above(0):return [I(0)]*7
 Y=u+d*d;Z=rt(1-p*Y)
 F=(g-I('.008')*p)*l*l+2*g*l*M-d*d-2*t*Y/(1+Z)-I('.096')
 fl=2*(g-I('.008')*p)*l+2*g*M-2*d*(1+t/Z)*(q+t**3*p*l/v)
 fp=(1+t/Z)*d*(l/q-t**3*l*l/v)-t*Y**2/Z/(1+Z)**2-I('.008')*l*l
 U=t/Z+(1+t/Z)*d*v/t**3
 A=g*l*M+I('.224')-I('.128')*U-I('.008')*p*l*l
 E=g*l*(M-I('.915')**2/M)-I('.096')+I('.1024')*U-I('.008')*p*l*l
 H=E+g*l*(I('.915')**2-I('.69')**2)/M
 D=I('.8')+t*Z-I('.12')*p
 return F,fl,fp,A,E,H,D
ll=I('.96464')
F,fl=terms(I(Q(1,3)),ll)[:2]
print('base, derivative',F,fl)
assert F.below('.0000065') and fl.above('-.0001') and fl.below('.0001')
assert (F+2*g*ll*(M3(r0)-M)).above('.000005')
assert M3(Q('1.05')).below('1.14545')
def certify(pl,pu,xl,xu,bounds):
 stack=[(box(pl,pu),box(xl,xu))];cnt=0
 while stack:
  p,l=stack.pop();cnt+=1
  v=terms(p,l)[2:]
  if v[0].below('.10') and all(x.above(y) for x,y in zip(v,bounds)):continue
  if max(p.u-p.l,l.u-l.l)<1000:raise ValueError(p,l,v)
  if p.u-p.l>l.u-l.l:
   mid=(p.l+p.u)//2;stack.extend([(I(p.l,mid),l),(I(mid,p.u),l)])
  else:
   mid=(l.l+l.u)//2;stack.extend([(p,I(l.l,mid)),(p,I(mid,l.u))])
 print('tangent cells',cnt,bounds)
certify('0','.36','.88','1.05',['.009','.230','.094','.149','1.54'])
certify('.29','.34','.945','.985',['.050','.254','.119','.177','1.56'])
assert M3(Q('1.05')).above('1.14')
for P,den,A,Y,ca,cy in [('.36','1.54','.690','.190','.170','.030'),('.34','1.56','.674','.188','.155','.022')]:
 assert (I(P)/den*(I(A)**2/ca+I(Y)**2/cy)).below(1)
assert (I('.012')**2/(4*I('.155'))+I('.000007')).below('.00024')
assert (g*I('.945')*I('.9936')*(M**2-I('1.14545')**2)/M).above('.00024')
assert (I('.2')*(1/I('.328')-3*I('.9936'))).below('.014')
print('all interval checks passed')
