"""Small identity checks for the inverse-square construction. No large-size inference."""
from itertools import product,combinations
from math import comb
import numpy as np
from scipy.special import logsumexp
import sys, scipy
print(sys.version.split()[0], np.__version__, scipy.__version__)
pairs=list(combinations(range(4),2))
spins=np.array(list(product([-1.,1.],repeat=4)))
J=np.array([1.25 if j-i==1 else 2/(j-i)**2 for i,j in pairs])
wt=np.exp(sum(w*spins[:,i]*spins[:,j] for w,(i,j) in zip(J,pairs)))
wt/=wt.sum()
M=spins.mean(axis=1)
mag2=wt@(M*M)
edge=1-np.exp(-2*J)
mass=second=0.
for state in product([0,1], repeat=6):
 groups=list(range(4))
 for (i,j),b in zip(pairs,state):
  if b:groups=[groups[i] if x==groups[j] else x for x in groups]
 p=np.where(state,edge,1-edge).prod()*2**len(set(groups))
 mass+=p
 second+=p*sum((groups.count(x)/4)**2 for x in set(groups))
assert abs(second/mass-mag2)<2e-14
T=M[:,None]*M[None,:]
law=wt[:,None]*wt[None,:]*np.exp(T)
law/=law.sum()
corr=np.sum(law*T)
assert corr>=mag2**2/np.cosh(1)
print('Illustrative four-spin interval, nearest coupling 1.25')
print('spin and cluster second moments',mag2,second/mass,'tilted correlation',corr)
print('The following signs model independent unit-magnitude intervals, not the finite chain.')
for m in (1,4,8):
 H=np.ones((1,1))
 while len(H)<m:H=np.block([[H,H],[H,-H]])
 O=H/np.sqrt(m)
 assert np.max(abs(O.T@O-np.eye(m)))<2e-14
 s=np.array(list(product([-1.,1.],repeat=m)))
 E=(s@O)@s.T
 lam=.1
 logZ=logsumexp(lam*E)-2*m*np.log(2)
 tilted=np.exp(lam*E-logZ-2*m*np.log(2))
 ref=np.full(2**m,2.**-m)
 mask=(E>=lam*m/3).astype(float)
 assert logZ>=.487*m*lam**2
 assert max(tilted.sum(axis=1)/ref)<=np.exp(.013*m*lam**2)
 assert np.max(ref@mask)<=np.exp(-m*lam**2/18)
 assert np.sum(tilted*(1-mask))<=np.exp((1/3-.487)*m*lam**2)
 # Exercise the weighted trace estimate on a nonuniform product reference.
 base=np.prod(np.where(s>0,.55,.45),axis=1)
 signed=tilted*(-1.)**np.arange(2**m)
 keep=np.abs(signed).sum(axis=1)<=base*1.2
 Q=keep[:,None]*signed
 C=(Q@mask.T)*base[None,:]/base[:,None]
 assert abs(np.trace(C)-(Q*mask).sum())<2e-14
 assert np.max(np.abs(C).sum(axis=1))<=1.2*np.max(base@mask)+2e-14
 print('shells',m,'logZ/(lambda^2*m)',logZ/(lam**2*m),'mask probability',np.sum(tilted*mask))
# Count the terms after expanding a rank-r polynomial and compare coefficients.
from math import factorial
for r,k in ((1,8),(2,5),(4,4),(6,3)):
 u=np.arange(1,r+1)/(2*r)
 v=(-1.)**np.arange(r)/r
 lhs=sum((u@v)**j/factorial(j) for j in range(k+1))
 rhs=0.;count=0
 for a in product(range(k+1),repeat=r):
  if sum(a)>k:continue
  rhs+=np.prod([(u[i]*v[i])**j/factorial(j) for i,j in enumerate(a)])
  count+=1
 assert abs(lhs-rhs)<2e-14 and count==comb(r+k,k)
 print('rank, degree, terms, absolute error',r,k,count,abs(lhs-rhs))
