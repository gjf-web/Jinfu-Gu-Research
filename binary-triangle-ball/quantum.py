import ball as b
from fractions import Fraction as Q
assert __debug__
b.rho=Q(4,10**6);b.eta=8*b.rho
E,D=b.test(b.box(b.L,b.U),0)
assert b.eta*D.l>E and E<142*10**12 and D.l>451*10**16
print('f',E,D)
for j,t in enumerate([b.L,b.U]):
 z=b.I(t)
 E,D=b.test(z,1)
 c=(-1)**j*b.evaluate(z,[b.J(a) for a in b.W],b.J(0))[1].x
 if j==0:
  assert c.l>E+max(-D.l,D.h)*b.eta
  assert c.l>467*10**11 and E<932*10**10 and max(-D.l,D.h)<19*10**15
  print('lower',c,E,D)
 else:
  G=[b.evaluate(z,[b.J(w+b.box(-b.rho,b.rho),int(i==l)) for i,w in enumerate(b.W)],b.J(b.box(-b.eta,b.eta)))[1].d for l in range(8)]
  x=[sum(G[i] for i in range(8) if i.bit_count()==n)/[1,3,3,1][n] for n in range(4)]
  dif=max(a.h for a in x)-min(a.l for a in x)
  print('upper',c,dif,D)
  assert c.l>dif*b.rho+max(-D.l,D.h)*b.eta
assert c.l > 804*10**10 and dif < 1581*10**15 and max(-D.l,D.h)<22*10**15
# A rational local point, using the architecture of Don et al., Appendix D
from itertools import product
a,beta,c,d,p,q,u=(Q(i,10**8) for i in [11855399,86550057,62208736,63643259,15540074,0,55220369])
alpha=[a,(1-a)*beta,(1-a)*(1-beta)]
A=[[p,1],[1,u]]
B=[[0,1,1],[0,0,1]]
C=[[1,1],[1,0],[q,0]]
P=[Q(0)]*8
for i,j,k in product(range(3),range(2),range(2)):
 prob=alpha[i]*[c,1-c][j]*[d,1-d][k]
 for x,y,z in product([0,1],repeat=3):
  P[4*x+2*y+z]+=prob*[A[j][k],1-A[j][k]][x]*[B[k][i],1-B[k][i]][y]*[C[i][j],1-C[i][j]][z]
tv=sum(abs(s-t) for s,t in zip(b.W,P))/2
assert Q(1094386,10**8)<tv<Q(1094388,10**8)
assert sum(P)==1 and min(P)>0 and tv<Q(10944,10**6)
print('local TV',tv, float(tv))
