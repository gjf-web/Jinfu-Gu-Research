"""Kerr competition certificate. Integer interval helpers and M0 formula adapted from bridge.py in the earlier transition certificate. Run python3 check.py without -O."""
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
from itertools import product
def peak(x):return I(0,max(abs(x.l),abs(x.u)))
def wide(a,b):return I(min(a.l,b.l),max(a.u,b.u))
def hat(g,tau):
 b=base(g.l,g.u);g,e,t,u,L,l=b
 M=center(b,p0)[1]
 de=tau*(rt(3)*e-M)
 if de.u<0:return
 lh=L+de/(3-I('3.4')*g)
 lam=1+g*lh
 return (g,e,t,u,lh,lam),de,L,M
def station(g,tau,i):
 (g,e,t,u,lh,lam),de,L,M=hat(g,tau)
 ll=L+(lh-L)*box(Q(i,4),Q(i+1,4));l=1+g*ll;v=rt(1-p0*sq(l));w=rt(1-p0)
 h=w+t**3*p0*l/v
 d=ll*(w+p0*(l+1)/(v+w))+u*v/(1+t**3)
 Z=rt(1-p0*g*(u+g*sq(d)))
 A=(1+t/Z)*(sq(h)+g*d*t**3*p0/v**3)+t*p0*sq(g*d*h)/Z**3-g*(1-g*g*p0)
 fl=2*de*(1-A/(3-I('3.4')*g))
 return fl
def penalty(g,p,l,local=False):
 e=1-g;t=rt(e);lo=t**3/rt(1-p+p*t**6)
 if l.u<lo.l or (p*sq(l)).l>S:return True
 l=I(max(l.l,lo.l),l.u)
 a=I(0) if not p.l else pos(3-I(1)/I(p.l,p.l))
 k=rt(pos(1-p*sq(l)));d=pos(l*rt(1-p)-k*t**3)
 Z2=1-p*(g*(1+e+e**2)+sq(d))
 if Z2.l<=0:return False
 Z=rt(Z2)
 U=t/Z+(1+t/Z)*d*k/t**3
 C=e+t*Z-2*p*g*e
 if not C.above('1.25'):return False
 A=l*rt(2*e*p)+rt(2*e**3*pos(1-2*p*a))+g*rt(3*e*p*pos(1-a))
 B=rt(3*g*p*pos(1-a))/e
 ca=I('.999')*l+2*e-3*e*g-e**2*U-I('1.4')*g/C*sq(A)
 cb=U-l*(4*e-3)/(rt(3)*sq(e))-3*g/sq(e)-I('3.5')*g/C*sq(B)
 if local:return ca.above('1.01') and cb.above('.27') and C.above('1.62') and A.below('2.4') and B.below('.36')
 return ca.above('.60') and cb.above('.16')
def stationtest(g,s):
 return peak(sum(station(g,s,i) for i in range(4))/4).below('.011') and hat(g,s)[0][-2].below('-.05')
def deriv(g,s,p):
 b,_,_,_=hat(g,s)
 d,_,_,a,c=center(b,p)
 return d.above('0') and a.below('2.5') and (p.l>=p0.l or a.above('1.5')) and peak(c).below('3.3' if p.u<=p0.u else '5.85')
def adaptive(f,*vec):
 start=[float(v.u-v.l) for v in vec]
 def run(v,step):
  if f(*v):return 1
  if step>48:raise ValueError(f.__name__,v)
  i=max(range(len(v)),key=lambda i:(v[i].u-v[i].l)/start[i])
  a=v[i];m=(a.l+a.u)//2
  return sum(run(v[:i]+(b,)+v[i+1:],step+1) for b in [I(a.l,m),I(m,a.u)])
 return run(vec,0)
def local(g,p,l):return penalty(g,p,l,True)
if __name__=='__main__':
 g=box(0,'.1');s=box(0,1)
 for f,v in [(penalty,(g,box(0,'.5'),box('.85','1.6'))),(local,(g,box('.28','.336'),box('.938','1.029'))),(stationtest,(g,s)),(deriv,(g,s,box(0,Q(1,3)))),(deriv,(g,s,box(Q(1,3),'.5')))]:
  print(f.__name__,adaptive(f,*v),flush=True)
def post(g,p,l,show=False,extra=False):
 e=1-g;t=rt(e);T=t**3;u=1+e+e**2
 s=rt(1-p);la=1+g*l;k=rt(1-p*sq(la));z=rt(p)*la
 d=l*(s+p*(la+1)/(k+s))+u*k/(1+T)
 R=I('1.06')*g
 d1=d+I('.06')
 W=rt(3*e*g+I('.00001'))
 Y=u+I('.014')+g*sq(d1)
 Z=rt(1-p*g*Y)
 Z0=rt(1-p*g*(u+g*sq(d)))
 km=t*rt(1-sq(I('.03')*g))/rt(1-p*g*u)
 kp=t/Z
 b0=(1+km)*d;b1=(1+kp)*d1
 v=wide(b0,b1)
 J=I('1.06')**2*g/(1+I('.96')*t)-I('.052')*(2*d+I('.068'))
 Wpen=e+t*Z-I('.001')-p*g*(I('.31')+I('4.13')*I('6.3'))
 C1=(v+R/2)*k/(I('.99')*T)
 C2=(2+R/I('1.2'))*R*k/(I('.99')*T)
 C3=sq(W)*p*g/Wpen
 C0=I('1.01')*(z*g*R+rt(3*e*g)*W)+I('.0063')*(C1*e**3+C2*g*g+C3*(3*e*g+g*g))
 def loss(n):return k*v*(e**n/(I('.99')*T)-I('.99')*T)+R/2*k/(I('.99')*T)*e**n
 c2=la*(I('.995')*I('.999')-I('.21')*2*e/(I('.996')*I('.999')))+I('1.58')*e-kp*e*e-loss(2)-C0-C3*g
 slope=km-la*(4*e-3)/(I('.996')*rt(3)*sq(e))-I('.005')
 tail=slope+C1*g-(C2+C3)/T**2
 c9=tail*sum(e**j for j in range(3,9))-loss(3)-C0-I('.005')*u
 def cost(n):
  from math import comb
  return slope*sum(e**j for j in range(3,n))-loss(n)-C0-I('.005')*u-sum(comb(n,j)*g**(j-1)*e**(n-j)*(C3+(C2 if j>=3 else 0)) for j in range(2,n+1))
 J0=la*(-l)*(1+la)/s
 lo=(1+km)*(J0*wide(d,d1)+sq(la*d))/sq(k)-t*sq(Y)/(Z*sq(1+Z))
 hi=(1+kp)*(J0*wide(d,d1)+sq(la*d1))/sq(k)-t*sq(u)/(Z0*sq(1+Z0))
 checks=[d-I('.60'),k-I('.8'),I('.855')-k,I('.59')-z,Z-I('.93'),b0-I('1.2'),-J,Wpen-I('.85'),c2-I('.40'),tail,c9,lo-I('.40'),I('5.8')-hi]+[cost(n) for n in range(4,9)]
 if extra:return b0.above("1.4") and b1.below("2.8") and km.above(".99") and lo.above("1.14")
 if show:return checks
 return all(x.l>0 for x in checks)
if __name__=='__main__':
 print('projection',adaptive(post,g,box('.300','.336'),box('-.494','.11')))


def tight(g,p,l):
 b=base(g.l,g.u);g,e,t,u,L,lam=b
 a=e**3*u
 h=(2*e**3-1)/a
 M=center(b,p0)[1]
 T=t**3
 la=1+g*l
 z=rt(p)*la
 k=rt(1-sq(z));s=rt(1-p)
 d=l*(s+p*(la+1)/(k+s))+u*k/(1+T)
 Z=rt(1-p*g*(u+g*sq(d)))
 U=t/Z+(1+t/Z)*g*d*k/T
 C=e+t*Z-2*p*g*e
 c=U-la*M*h-(3*e*g+g*g*p*la**2)/a-3*p*sq(g)/sq(e)/C
 Y=(T/rt(a)+I('1.06')*g*rt(1+3/a)/(I('1.2')*T))/I('.99')
 H=sq(2*z*k)
 R=20/u
 P=sq(Y/T)
 E=I('.018')
 crit=c-I('.0002')/E-rt(H*(R*g**3/E+sq(g)*P))
 return c.above('.63') and (Y/T).below('.94') and crit.above(0) and (2*lam/(3*e**3)-la*h).above(0)

if __name__=='__main__':
 print('symmetric',adaptive(tight,g,box('.300',Q(1,3)),box('-.494','.11')))

def more(g,p,l):
 return post(g,p,l,extra=True)
if __name__=='__main__':
 print('extra',adaptive(more,g,box('.3304',Q(1,3)),box('-.384','0')))
