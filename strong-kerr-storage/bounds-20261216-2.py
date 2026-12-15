"""Kerr competition certificate. Integer interval helpers and M0 formula adapted from bridge.py in the earlier transition certificate. Run python3 bounds.py without -O."""
from fractions import Fraction as Q
from math import isqrt
assert __debug__
S=10**15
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
from functools import lru_cache
def pos(a):return I(max(0,a.l),max(0,a.u))
def sq(a):return I(0 if a.l<=0<=a.u else min(a.l*a.l,a.u*a.u)//S,-(-max(a.l*a.l,a.u*a.u)//S))
def inter(a,b):return I(max(a.l,b.l),min(a.u,b.u))
p0=I(1)/3
@lru_cache(None)
def base(lo,hi):
 g=I(lo,hi);e=1-g;t=rt(e);u=1+e+e*e
 L=-I(1)/3+g*(I('.70825')+g*(I('.49138')-g*(I('.50724')+g*I('.45996'))))
 lam=1+g*L
 return g,e,t,u,L,lam
def center(b,p):
 g,e,t,u,L,l=b
 w=rt(1-p);v=rt(1-p*l*l)
 D=L*(w+p*(l+1)/(v+w))+u*v/(1+t**3)
 Y=u+g*sq(D);Z=rt(1-p*g*Y)
 J=l*(-p*L*(l+1)/(v+w)+w*(u/(1+t**3)-L*t**3))/(w*v)
 h=w+t**3*p*l/v
 hp=-1/(2*w)+t**3*l/v+t**3*p*l**3/(2*v**3)
 fp=(1+t/Z)*D*J-t*sq(Y)/(Z*sq(1+Z))-g*sq(l)
 flp=-2*sq(g)*l+(1+t/Z)*(J*h-2*D*hp)-D*t*h*g*(Y-p*g*D*J)/Z**3
 M=(g*sq(D)+2*t*Y/(1+Z)+3*e*g-(1-g*g*p)*sq(l))/(2*l)
 fl=2*((1-g*g*p)*l+M-(1+t/Z)*D*h)
 return D,M,fl,fp,flp
def fac(x):return float(x.l/S)
def check(g,j):
 b=base(g.l,g.u);g,e,t,u,L,l=b
 M=center(b,p0)[1];M=box('-0.001','0.001')+M
 p=box('.3288','.334')
 ll=L+box(Q(j,1000),Q(j+14,1000))
 la=1+g*ll
 s=rt(1-p)
 k=rt(1-p*la**2)
 D=ll*(s+p*(la+1)/(k+s))+u*k/(1+t**3)
 z=la*rt(p)
 rp=I('.81')*g+I('.0006')*rt(g)
 Y=u+I('.042')+g*I('1.22')**2
 Z=rt(1-p*g*Y)
 W=rt(3*e*g+I('.0001'))
 a=rt(1-(I('.04')*g)**2)
 k0=t*a/rt(1-p*g*u)
 k1=t/Z
 dmax=D+I('.10')
 H=(1+k1)*dmax
 Hmin=(1+k0)*D
 rp2=I('.81')**2*g+I('.001')
 Z0=rt(1-p*g*(u+g*sq(D)))
 Htest=(D+I('.026'))**2+rp2/(1+t*I('.96'))
 Wpen=e+t*Z-I('.001')-g*p*(I('.51')+I('2.54')*(3*e*e+I('.06')+I('1.03')*I('1.4')))
 v=box('1.47','2.37')
 coef=k/(I('.992')*t**3)
 A=(v+rp/2)*coef
 B=(2+rp/I('1.47'))*rp*coef
 C=W*W*p*g/Wpen
 C0=I('1.003')*(z*g*rp+rt(3*e*g)*W)+I('.0008')*(A*e**3+B*g*g+C*(3*e*g+g*g))
 def cost(n):
  diff=k*v*(e**n/(I('.992')*t**3)-I('.994')*t**3)+rp/2*coef*e**n
  d=1+e+e**2+e**3
  if n==2:
   U=la*(M-I('.30')*2*e*I('.96')**2/M)
   return U+I('1.4')*e-k1*e*e-diff-C0-C*g
  if n==4:
   U=la*M*(1-I('.82')*e)
   return U+k0*e**3-diff-C0-(B+C)*(4*g*g*e+g**3)-C*(6*g*e**2)-I('.005')*d
  slope=k0+A*g-(B+C)/e**3-I('.005')
  U=la*M*(1-I('.58')*e*e)
  return slope,U+e**3*(1+e)*slope-C0-I('.005')*u-k*v*t**3*(1/I('.992')-I('.994'))-rp/2*coef*e**3
 lo=Hmin*(la*(-ll)*(1+la)/s+la**2*D)/sq(k)-t*sq(Y)/(Z*sq(1+Z))
 hi=H*(la*(-ll)*(1+la)/s+la**2*dmax)/sq(k)-t*sq(u)/(Z0*sq(1+Z0))
 delta=2*(I('.81')*rt(g)+I('.0006'))*(I('.88')*rt(g)+I('.76')*(I('1.39')*rt(g)+I('.0006')))
 return [la,k,D,Hmin,H,Y,Z,k0,k1,Htest-dmax**2,Wpen,cost(2),cost(4),*cost(5),lo,hi,delta]
if __name__=='__main__':
 values=[check(box(Q(i,2000),Q(i+1,2000)),j) for i in range(400) for j in range(-56,56,14)]
 print('g cells 400; offset cells 8; p whole interval; mesh 1e-15')
 labels="lambda k d b_min b_max Y_max Z_min kappa_min kappa_max test_gap pgW X2 X4 slope X5 P_min P_max vloss".split()
 limits=[('.953','1.0001'),('.816','.838'),('.745','1.035'),('1.47',None),(None,'2.37'),(None,'3.05'),('.902',None),('.975',None),(None,'1.001'),(None,'0'),('.99',None),('.25',None),('.39',None),('.48',None),('.54',None),('1.22',None),(None,'3.04'),(None,'.64')]
 for name,(lo,hi),x in zip(labels,limits,zip(*values)):
  val=I(min(y.l for y in x),max(y.u for y in x))
  print(name,val)
  assert lo is None or val.above(lo)
  assert hi is None or val.below(hi)

# The additional window (3a) reaches 1.048 at one fifth loss.
if __name__ == '__main__':
 from math import factorial
 g=Q(1,5)
 d=iv(g)
 r=Q(131,125)
 ch0=sum(g**i/i for i in range(1,26))
 chi=box(ch0,ch0+g**26/(26*(1-g)))
 sn=sum((-1)**i*r**(2*i+1)/factorial(2*i+1) for i in range(10))
 sine=box(sn,sn+r**21/factorial(21))
 m=rt(3)*(1-d)*chi/d*rt((sq(d)+4*(1-d)*sq(sine))/(sq(chi)+4*r**2))
 m0=center(base(d.l,d.u),p0)[1]
 diff=m-m0
 print("g=1/5, r=1.048, m3-M0",diff)
 assert diff.above('.00001482') and diff.below('.00001484')
 # Endpoint majorants for the widened localization inequalities.
 l,h=Q('.2'),Q('.8')
 assert (l/Q('.015')+Q('1.37'))*l/1000**2 < Q('.000003')
 b1=Q('.000006')+Q('1.82')**2*h**2*l**3/(4*Q('.40'))
 assert b1<Q('.01061') and b1<Q('.635')*Q('.27')**2
 assert b1*l*l<Q('.635')*Q('.026')**2
 assert Q(1,3)-b1/Q('.55')>Q('.31')
 assert (Q('.000006')+Q('1.82')**2*h**2*l**3/(4*Q('.22')))*l<Q('.022')*Q('.18')
 b2=Q('.000006')+Q('1.18')**2*h**3*l**3/(4*Q('.73'))
 assert b2<Q('.00196') and b2<Q('.635')*Q('.056')**2
 assert b2*l < (Q('.53')-Q('.00014'))*Q('.0008')
 assert (Q('.000006')+Q('1.18')**2*h**3*l**3/(4*Q('.52')))*l<Q('.003')*Q('.21')
 rem=Q('.237')-Q('1.18')*Q('.716')*l/Q('.73')
 assert h**3<Q('.716')**2
 assert rem>0 and rem**2 > (l/Q('.015')+Q('1.37'))/(1000**2*Q('.73'))
 assert Q('.73')*Q('.047')**2>Q('.000006')*l+Q('1.18')*Q('.716')*l*l*Q('.047')
 assert Q('.000421')+Q('1.36')*(2*l/1000+(l/1000)**2/Q('.999'))<Q('.001')
 print("Expanded-window scalar comparisons passed")
