"""Uniform Kerr certificate. Run python3 bridge.py without -O."""
from fractions import Fraction as Q
from math import isqrt
from math import factorial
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
r=Q('1.048')
def sinc(x):return box(*[sum((-x*x)**j/factorial(2*j+1) for j in range(N+1)) for N in (11,10)])
def kceil(j):
 x=j*r/2
 return rt((I('.224')**2+4*x*x*sq(sinc(x)))/(I('.224')**2+4*x*x))
assert kceil(1).below('.96') and kceil(2).below('.83')
@lru_cache(None)
def mbox(lo,hi):return center(base(lo,hi),p0)[1]
def check_root(g):
 b=base(g.l,g.u);g,e,t,u,L,l=b
 D,M,fl,fp,flp=center(b,p0)
 # lower sinc envelope via chi/g >= sum
 H=I(1)/12
 for i in range(11,0,-1):H=I(1)/i+g*H
 lower=rt(3)*e*rt((sq(g*H)+4*r*r*sq(t*H*sinc(r)))/(sq(g*H)+4*r*r))
 return l.above('.964') and l.u<=S and D.above(0) and M.above('.999') and M.below('1.147') and (lower-M).above(0) and fl.above('-.001') and fl.below('.001')
def check_center(g,p):
 d,m,f,a,b=center(base(g.l,g.u),p)
 return d.above(0) and a.above('1.5' if p.u<=p0.u else '1.25') and a.below('2.15') and b.above(0) and b.below('3.2' if p.u<=p0.u else '5.7')
def cost(g,p,l,local=False):
 g,e,t,u,L,lam=base(g.l,g.u)
 M=mbox(g.l,g.u)
 if M.l<=0:return False
 lmin=t**3/rt(1-p+p*t**6)
 if l.u<lmin.l:return True
 l=I(max(lmin.l,l.l),l.u)
 a=I(0) if not p.l else pos(3-I(1)/I(p.l,p.l))
 if a.l>S:return True
 om=pos(1-a)
 w=rt(1-p);v=rt(1-p*sq(l))
 d=pos(l*w-t**3*v)
 if (1-p*(g*u+sq(d))).l<=0:return False
 Z=rt(1-p*(g*u+sq(d)))
 U=t/Z+(1+t/Z)*d*v/t**3
 D=e+t*Z-p*g*2*e
 ja=l*rt(2*e)*I('.96')+rt(2*e**3*I('2.78')*om)+g*rt(3*e*om)
 jy=g*rt(3*e**3*I('5.1')*om)+2*g*g*t
 A=l*M+2*e-3*e*g-e**2*U-g*g*p*sq(l)-I('1.25')*p*g*sq(ja)/D
 C=l*M-3*e*g+e**3*U-g*g*p*sq(l)-5*p*g*sq(jy)/D
 C4=C-l*sq(I('1.28'))*e**3/M
 C5=C-l*sq(I('1.08'))*e**4/M
 C6=C-l*sq(I('.95'))*e**5/M
 if local:return A.above('.66') and C4.above('.32') and C5.above('.68') and C6.above('.84') and D.above('1.48') and ja.below('4.1') and jy.below('.72')
 return A.above('.33') and C4.above('.18') and C5.above('.4') and D.above(1)
def cover(fun,*args):
 stack=[args];count=0
 while stack:
  s=stack.pop();count+=1
  if fun(*s):continue
  j=max(range(len(s)),key=lambda k:(s[k].u-s[k].l)*[4,1,1][k]);x=s[j]
  if x.u-x.l<10**7:raise ValueError(fun,s,center(base(s[0].l,s[0].u),p0))
  mid=(x.l+x.u)//2
  for q in (I(x.l,mid),I(mid,x.u)):stack.append(s[:j]+(q,)+s[j+1:])
 print(fun.__name__,args,count,flush=True)
if __name__=='__main__':
 g=box(0,'.2')
 cover(check_root,g)
 cover(check_center,g,box(0,p0))
 cover(check_center,g,box(p0,'.5'))
 cover(cost,g,box(0,'.5'),box('.71','1.36'))
 def local(*x):return cost(*x,local=True)
 cover(local,g,box('.31','.34'),box('.93','1.03'))

def endpoints():
 # Closed scalar consequences used after the subdivision.
 j=I('1.048')
 H=I('.2')**24/(25*I('.8'))+sum(I('.2')**(k-1)/k for k in range(1,25))
 assert (H*I('1.8')).below('2.01') and (H/5).below('.224')
 for k,b in ((3,'.64'),(4,'.48')):
  assert (I('2.01')/(j*k)).below(b)
 assert (rt(5)*I('.48')).below('1.08') and (rt(6)*I('2.01')/(j*5)).below('.95')
 assert (rt(35)*I('.48')**3).below('1.18')
 assert (rt(20)*I('.64')**3).below('1.18') and (rt(10)*I('.83')**3).below('1.82')
 assert (2*I('1.147')*I('1.36')+I('1.36')**2-I('3.4')*(I('1.36')**2-1)-I('.894')*I('2.44')).below(0)
 assert (I('1.5')-I('3.2')**2/12/I('.9')).above('.55')
 assert ((I('2.15')+I('5.7')**2/(24*I('.9')))/30).below('.13')
 assert (I('.001')**2/I('.36')).below('.000003')
 for fac,B,b,budget,lp,upper in [('1.82','.4','.18','.00213','.31','.022'),('1.18','.73','.21','.000421','.329','.003')]:
  c=I(fac)*I('.2')**2*(I('.8') if B=='.4' else rt(I('.8')**3))
  assert (I('.0000006')+c*c/(4*I(B))).below(budget)
  assert (p0-I(budget)/I('.11')).above(lp)
  assert ((I('.0000006')+c*c/(4*(I(B)-b)))/b).below(upper)
  assert rt(I(budget)*I('.2')/I('.65')).below('.026' if B=='.4' else '.012')
 assert (rt(I('.34'))*I('1.03')).below('.601')
 assert (2*I('1.82')*I('.8')*I('.04')*I('.601')).below('.071')
 assert (I('.071')*I('1.31')+sq(I('.071')*I('1.21'))).below('.11')
 assert (rt(I('.000421')*I('.34')*I('.2')/I('1.48'))+I('.34')*I('.2')*rt(I('.003')*(sq(I('4.1'))+sq(I('.72'))))/I('1.48')).below('.016')
 assert (1/I('.329')-3*I('.997')).below('.049')
 assert rt(I('.000421')/(I('.75')*I('.95')*I('.996'))).below('.025')
 assert (rt(I('.003'))*I('1.28')).below('.071')
 assert (I('1.91')*rt(I('.049'))*I('.116')).below('.05')
 assert (I('1.9')*(-I('.34')*I('.98')+I('1.75')*I('.037')+I('.05'))).below('-.415')
 assert (2*I('1.91')*rt(I('.049')*(3*sq(I('.11'))+I('1.2')*sq(I('.016'))+I('.03')))+I('.049')).below('.27')
 print('Endpoint checks passed')
if __name__=='__main__':endpoints()

def enclose(q):
 # Fixed rational loss. Certified bisection of the reference root, then (1).
 g=I(q);e=1-g
 H=sum(q**j/(j+1) for j in range(24))
 h=box(H,H+q**24/(25*(1-q)))
 M=mbox(g.l,g.u)
 def delta(x):
  return rt(3)*e*rt((sq(g*h)+4*x*x*sq(rt(e)*h*sinc(x)))/(sq(g*h)+4*x*x))-M
 lo,hi=Q('1.048'),Q('1.75')
 assert delta(lo).above(0) and delta(hi).below(0)
 for _ in range(32):
  m=(lo+hi)/2
  d=delta(m)
  if d.above(0):lo=m
  elif d.below(0):hi=m
  else:raise AssertionError('insufficient precision')
 err=Q('1.7')*(Q('.000003')*q+Q('1.18')**2*(1-q)**3*q**4/Q('2.92'))
 def decimal(z,up):
  u=10**7
  k=-((-z*u)//1) if up else (z*u)//1
  return f'{k//u}.{k%u:07d}'
 print(q,decimal(lo,False),decimal(hi,True),decimal(hi+err,True))
if __name__=='__main__':
 print('loss, reference lower, reference upper, threshold upper')
 for q in ['.01','.05','.10','.15','.20']:enclose(Q(q))
