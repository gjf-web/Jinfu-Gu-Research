"""Rational test of open and closed path formulas in the Gibbs construction.
Run python3 -B paths.py with assertions. Small fixed-product algebra only.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
import sys

assert __debug__
print("Python",sys.version.split()[0],"exact rational arithmetic")
n,m,tau=3,2,F(1,8)
transverse=(F(1,2),F(0),F(3,5))
longitudinal=(F(-1,4),F(2,7),F(1,3))
terms=(((0,1),F(1,3)),((1,2),F(-1,2)),((0,2),F(1,4)),((0,1,2),F(-1,5)))
lam=F(1,64)
def site(i,b,a):
 return (1-tau*longitudinal[i]*(-1)**a) if a==b else tau*transverse[i]
def adj(A):return tuple(zip(*A))
def mul(A,B):
 cols=adj(B)
 return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in cols) for row in A)
def inv(A):
 s=len(A)
 P=[list(row)+[F(j==i) for j in range(s)] for i,row in enumerate(A)]
 for j in range(s):
  assert P[j][j]>0
  P[j]=[x/P[j][j] for x in P[j]]
  for i in range(s):
   if i!=j:P[i]=[x-P[i][j]*y for x,y in zip(P[i],P[j])]
 return tuple(tuple(row[s:]) for row in P)

def ep(x):return tuple(2*z[-1]+z[0] for z in x)
def endpoints(k):return tuple(product(range(4),repeat=k))
def diag(sets,seq,offset=0):
 return prod(1-tau*J*prod((-1)**seq[i-offset] for i in Z) for Z,J in sets)
def inner(lo,hi):return [(Z,J) for Z,J in terms if min(Z)>=lo and max(Z)<hi]
def factors(sets,x):
 return prod(diag(sets,[z[t] for z in x]) for t in range(m))
@lru_cache(None)
def open_list(lo,hi):
 sets=inner(lo,hi)
 ret={}
 for x in product(tuple(product(range(2),repeat=m+1)),repeat=hi-lo):
  a=prod(site(i+lo,z[t+1],z[t]) for i,z in enumerate(x) for t in range(m))
  if a:
   ret[x]=a*prod(diag(sets,[z[t] for z in x],lo) for t in range(m))
 return ret
@lru_cache(None)
def closed(lo,hi):
 d=open_list(lo,hi)
 return tuple((x,y,a*b) for x,a in d.items() for y,b in d.items() if ep(x)==ep(y))
@lru_cache(None)
def Z(lo,hi):return sum(v for _,_,v in closed(lo,hi))
@lru_cache(None)
def C(i,x,y):return factors([(s,h) for s,h in terms if min(s)<i<=max(s)],x+y)
@lru_cache(None)
def F_i(i,x,b):return factors([(s,h) for s,h in terms if max(s)==i-1],x+b)

# Check path sums against direct multiplication of two entire spin gates.
spins=tuple(product(range(2),repeat=n))
gate=tuple(tuple(prod(site(i,b[i],a[i]) for i in range(n))*diag(terms,a)
                 for a in spins) for b in spins)
A=mul(gate,gate)
actual={tuple(2*bi+ai for ai,bi in zip(a,b)):A[j][k]
        for j,b in enumerate(spins) for k,a in enumerate(spins)}
def column(i,y):
 out=dict.fromkeys(endpoints(i),F(0))
 for x,a in open_list(0,i).items():out[ep(x)]+=a*C(i,x,y)
 return out
assert actual==column(n,())
assert Z(0,n)==sum(x*x for x in actual.values())
print("m",m,"tau",tau,"beta",2*m*tau,"states",len(actual),
      "closed paths",len(closed(0,n)),"Z'",Z(0,n))

# Choose 4 supported probe paths per interior cut for deterministic checks.
def probes(i):
 ys=tuple(open_list(i,n))
 return tuple(ys[s*(len(ys)-1)//3] for s in range(4))
Y=[((),)]+[probes(i) for i in range(1,n)]+[((),)]
B=[];D={};T={};ng=nt=0
for i in range(n+1):
 cols=[column(i,y) for y in Y[i]]
 B.append(tuple(tuple(col[e] for col in cols) for e in endpoints(i)))
 if 0<i<n:
  G=mul(adj(B[i]),B[i])
  for a,y in enumerate(Y[i]):
   for b,z in enumerate(Y[i]):
    assert G[a][b]==sum(v*C(i,x,y)*C(i,xp,z) for x,xp,v in closed(0,i))
    ng+=1
  # P=B(B^tB+lambda M Z_L I)^-1 B^t in unnormalized coordinates.
  D[i]=inv([[x+(lam*len(Y[i])*Z(0,i) if a==b else 0)
              for b,x in enumerate(row)] for a,row in enumerate(G)])
 if i==0:continue
 q=sum(v*u*F_i(i,x,b)*F_i(i,xp,bp)
       for x,xp,v in closed(0,i-1) for b,bp,u in closed(i-1,i))
 assert q==Z(0,i)
 print("q",i,q/(Z(0,i-1)*Z(i-1,i)))
 for e in range(4):
  T[i,e]=mul(adj(B[i-1]),B[i][e::4])
  for a,z in enumerate(Y[i-1]):
   for c,y in enumerate(Y[i]):
    # Both sides of Eq. (5) multiplied by sqrt(Zprev Znew) and column scales.
    total=sum(v*u*C(i-1,xp,z)*F_i(i,x,b)*C(i,x+b,y)
              for x,xp,v in closed(0,i-1)
              for b,u in open_list(i-1,i).items() if ep(b)==(e,))
    assert total==T[i,e][a][c]
    nt+=1
print("Gram entries",ng,"neighbor overlaps",nt)

phi=actual.copy()
for i in reversed(range(1,n)):
 P=mul(mul(B[i],D[i]),adj(B[i]))
 phi={e+t:sum(a*phi[f+t] for a,f in zip(row,endpoints(i)))
      for row,e in zip(P,endpoints(i)) for t in endpoints(n-i)}
for word in endpoints(n):
 value=((F(1),),)
 for i,e in enumerate(word,1):
  value=mul(value,T[i,e])
  if i<n:value=mul(value,D[i])
 assert value[0][0]==phi[word]
assert any(x for x in phi.values()) and any(phi[k]!=v for k,v in actual.items())
print("all",len(phi),"ordered products match two nested positive contractions")
print("Only finite path identities checked. No mixing or complexity claim tested.")
