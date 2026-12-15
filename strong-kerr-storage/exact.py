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
 return mul(sq(3*D),4*D//5,sq(ceil((cp**2+4*r*r*f*f)/(c*c+4*r*r)))),mul(2*D,t+1,t+1,t+1,ceil(3*cp/r))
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
 j=mul(g,L,sq(160000000),sq(A))+sq(mul(32000000,A,40960000,D-a))+sq(mul(9600000,B,4000000*A//D+Y+1))
 den=t+80000000-mul(P,mul(32000000,A)+mul(9600000,B))-mul(t+1,P,V)//2-1
 return gain-cost+div(mul(P,j,j),den)
def prove():
 stack=[((0,D//2),(0,2*D),(0,D),(0,D))]
 count=0
 best=-D
 while stack:
  box=stack.pop()
  count+=1
  ub=bound(box)
  if ub<0:
   best=max(best,ub)
   continue
  widths=[(v-u)*w for (u,v),w in zip(box,(1,3,1,1))]
  if max(widths)<16:print('unresolved',box,ub,count);return False
  i=widths.index(max(widths));a,b=box[i];d=(a+b)//2
  for seg in ((a,d),(d,b)):stack.append(box[:i]+(seg,)+box[i+1:])
 print('boxes',count,'worst certified upper in units 1/D',best);return True
if __name__=='__main__':
 r=Q(110,100);M3,M4=getM(r)
 print('M',M3,M4,flush=True)
 assert prove()
 assert max(M3,M4)<114*D//100 and 3*D*D<=(D+t)*(18*D//10)
 assert (D+t)*18>=34*D and (t+8*D//10)*19>=32*D
 assert 4*D+4*114*D//100-3*34*D//10-18*t//10+19*D//100<0
 r=Q(1045,1000)
 p=Q(1,3);l=Q(965,1000);eta=Q(4,5)
 def root(a):
  x=isqrt(a.numerator*D*D//a.denominator)
  return Q(x,D),Q(x+1,D)
 assert sincover(r,9)>Q(1,2)
 k=root((c*c+4*r*r*20*c*c*sincover(r,9)**2)/(cp*cp+4*r*r))[0]
 m=root(3*eta**2)[0]*k
 t0,t1=root(eta)
 x,X=root(1-p);y,Y=root(1-p*l*l)
 delta=max(abs(l*x-eta*t1*Y),abs(l*X-eta*t0*y))
 U=p*(1-eta**3);R=(1-root(1-U-p*delta**2)[0])**2
 gain=(l*l+2*l*m)/5-t1*U/p-(1+t1)*delta**2-t1*R/p-3*eta/25-p*l*l/125
 assert gain>Q(4,10000)
 print("strict gain/p above",gain*D//1,"units 1/D")
