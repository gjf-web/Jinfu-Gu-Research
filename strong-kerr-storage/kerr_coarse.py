"""Only integer arithmetic in proof. Units 1/D. Intervals [a,b] closed."""
from math import isqrt,factorial
from fractions import Fraction as Q
assert __debug__
D=10**8
def mul(*args):
 z=D
 for a in args:z=(z*a+D-1)//D
 return z
def div(x,y):assert y>0;return (x*D+y-1)//y
def sq(x):assert x>=0;return isqrt(D*x)+1
def lo(*args):
 z=D
 for a in args:z=z*a//D
 return z
def sl(x):return isqrt(D*x)
t=sl(8*D//10);g=D//5
def sincover(x,n):
 return sum((-x*x)**j/factorial(2*j+1) for j in range(n+1))
c=sum(Q(1,5)**j/j for j in range(1,25))
cp=c+Q(1,5)**25*Q(5,4)/25
def ceil(x):return -((-x*D)//1)
def getM(r):
 f=sincover(r,8)
 return mul(sq(3*D),4*D//5,sq(ceil((cp**2+4*r*r*20*cp*cp*f*f)/(c*c+4*r*r)))),mul(2*D,t+1,t+1,t+1,ceil(3*cp/r))
def bound(box):
 (p,P),(l,L),(a,A),(y,Y)=box
 if a+y>D or lo(p,3*D-A+y)>D or lo(p,l,l)>D:return -D
 b=max(0,D-A-Y);B=D-a-y
 U=48800000-mul(12800000,A)+lo(10240000,y)
 V=48800000-lo(12800000,a)+mul(51200000,Y)
 # lower bound on d^2/p
 x=max(0,lo(l,sl(D-P))-mul(sq(D-U),sq(D-lo(p,l,l))))
 d=max(lo(x,x),lo(max(0,lo(l,l)-D),U))
 m=sq(mul(M3,M3,B)+mul(M4,M4,Y))
 # positive term plus linear b allowance
 gain=mul(g,L,L)+mul(2*g,L,m)
 cost=lo(t,U)+lo(D+t,d)+lo(t,p,U,U)//4+lo(32000000,a)+lo(9600000,b)
 # lambda=z/sqrt p, recovery leakage b (in text) scaled by sqrt p
 j=mul(g,L,sq(160000000),sq(A))+sq(mul(32000000,A,40960000,D-a))+sq(mul(9600000,B,4000000*A//D+31*Y//100+2))
 den=t+80000000-mul(P,mul(32000000,A)+mul(9600000,B))-mul(t+1,P,V)//2-1
 return gain-cost+div(mul(P,j,j),den)
# rigorous coarse localization
def prove():
 stack=[((0,D//2),(0,2*D),(0,D),(0,D))]
 count=0
 while stack:
  box=stack.pop()
  count+=1
  (p,P),(l,L),(a,A),(y,Y)=box
  if P<=36*D//100 and l>=88*D//100 and L<=105*D//100 and A+Y<=10*D//100:continue
  ub=bound(box)
  if ub<0:continue
  widths=[(v-u)*w for (u,v),w in zip(box,(1,3,1,1))]
  if max(widths)<16:print('unresolved',box,ub,count);return False
  i=widths.index(max(widths));a,b=box[i];d=(a+b)//2
  for seg in ((a,d),(d,b)):stack.append(box[:i]+(seg,)+box[i+1:])
 print('localization nodes',count);return True
if __name__=='__main__':
 r=Q(1048,1000);M3,M4=getM(r)
 print('M',M3,M4,flush=True)
 assert prove()
