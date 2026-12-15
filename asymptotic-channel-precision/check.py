"""Local arithmetic and finite tensor checks for The largest advantage over parallel probes."""
from itertools import permutations,product
from math import factorial
import sys
import numpy as np
rng=np.random.default_rng(371512)
print("Python",sys.version.split()[0],"NumPy",np.__version__,"seed",371512)
def z(*s):return rng.normal(size=s)+1j*rng.normal(size=s)
def adj(m):return m.T.conj()
def op(m):return np.linalg.norm(m,ord=2)
for p in range(1,7):
 d=2**p
 A=[]
 for j in range(p):
  a=np.zeros((d,d),dtype=np.int64)
  for k in range(d):
   a[k^(1<<j),k]=(-1)**((k>>(j+1)).bit_count())
  A.append(a)
 I=np.eye(d,dtype=np.int64)
 for i,a in enumerate(A):
  assert (a==a.T).all() and np.trace(a)==0
  for j,b in enumerate(A):
   assert np.array_equal(a@b+b@a,2*(i==j)*I)
   assert np.trace(a@b)==d*(i==j)
 U=[]
 for k in range(d):
  v=I
  for j in range(p):
   if k>>j&1:v=v@A[j]
  assert np.array_equal(v.T@v,I)
  U.append(v)
 for j,a in enumerate(A):
  for k,v in enumerate(U):
   assert np.array_equal(v@a,(-1)**((k>>(j+1)).bit_count())*U[k^(1<<j)])
 print("exact intertwining",p,"parameters",d,"labels",p*d,"identities")
# Two slots. A_i B_i Choi order. Normalized process with anticommuting Pauli strings.
I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1])
def kron(*a):
 m=a[0]
 for n in a[1:]:m=np.kron(m,n)
 return m
Q=(np.eye(16)+(kron(Z,Z,Z,I)+kron(Z,I,X,Z))/np.sqrt(2))/4
assert np.linalg.eigvalsh(Q)[0]>-1e-14
# Formal vector of substitutions M, N as 16 x (dim E_M dim E_N)
def pair(M,N):
 return kron(M.transpose(2,0,1).reshape(4,-1),N.transpose(2,0,1).reshape(4,-1))
def bracket(M,N):return np.vdot(M,Q@N)
def mul(V,P):return np.einsum("bea,ac->bec",V,P)
def env(H,V):return np.einsum("fe,bea->bfa",H,V)
def iso():return np.linalg.qr(z(4,2))[0].reshape(2,2,2)
def test():
 V=iso()
 V2=iso()
 base=pair(V,V2)
 assert abs(bracket(base,base)-1)<1e-12
 H=z(2,2);H=(H+adj(H))/2
 h=env(H,V)
 S=adj(V.reshape(4,2))@h.reshape(4,2)
 t=z(2);t/=np.linalg.norm(t)
 P=np.outer(t,t.conj());M=I-P
 vp=mul(V,P);vm=mul(V,M)
 hx=env(H,vm)
 x=mul(V,P@S@M)
 diff=pair(hx-x,vm)
 both=abs(bracket(pair(vp,vp),diff))
 single=abs(bracket(pair(vp,V),diff))
 flagged=np.concatenate([vm,vp],axis=1)
 ins=np.concatenate([x,0*x],axis=1)
 y1=pair(ins,flagged);y2=pair(flagged,ins)
 orth=abs(bracket(y1,y2))
 yy=y1+y2
 xx=pair(x,vm)+pair(vm,x)
 assert bracket(xx,xx).real<=bracket(yy,yy).real+1e-12
 return both,single,orth
a,b,c=np.max([test() for _ in range(120)],axis=0)
assert max(a,c)<1e-12 and b>.01
print("120 two-slot tests: uniform signs residual",a,"single-bra failure",b,"flag orthogonality",c)
# Exact analytic failure of changing the ket against a single marked bra.
Q=(np.eye(16)+kron(Z,Z,Z,I))/4
V=np.zeros((2,2,2))
V[0,0,0]=V[1,1,1]=1
P=(I+(np.sqrt(3)*X+Z)/2)/2
vp=mul(V,P);vm=mul(V,I-P)
s=bracket(pair(vp,V),pair(vm,vm))
b=bracket(pair(vp,vp),pair(vm,vm))
assert abs(s+3/32)<1e-14 and abs(b)<1e-14
print("asymmetric replacement counterexample",s,b)
# Conditional mixture proof. Direct contraction of permutation integrals, D=4.
for m,k in ((2,1),(2,2),(3,2),(4,2)):
 D=4
 v=z(*([D]*m))
 v=sum(v.transpose(t) for t in permutations(range(m)))
 v/=np.linalg.norm(v)
 mat=v.reshape(D**k,-1)
 target=mat@adj(mat)
 inp=np.kron(v.ravel()[:,None],np.eye(D**k))
 errs=[];bad=0
 for a in permutations(range(m+k)):
  if any(i>=m for i in a[m:]):
   bad+=1
   continue
  out=inp.reshape([D]*(m+k)+[D**k]).transpose(a+(m+k,)).reshape(inp.shape)
  errs.append(op(adj(inp)@out-target))
 assert max(errs)<1e-12 and len(errs)+bad==factorial(m+k)
 print("permutation contraction",m,k,"full swaps",len(errs),"partial",bad,"max error",max(errs))
