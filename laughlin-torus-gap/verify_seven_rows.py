"""Independent exact replay of the seven-row published certificate.
Source: openai/math, A-Fock-space-inequality-and-the-Laughlin-spectral-gap-
September-24-2026, verification/rows.txt (blob eb01ff68d5554a223e77b6c30cc12f9794766d85),
08-arithmetic.tex (blob 34fd61b949f15491125fa2015454fd9bfc8d87f7).
Uses exact rational Schur complements rather than the published characteristic recurrence.
This checks the finite algebraic input, NOT the analytic torus descent or Lean.
"""
from fractions import Fraction as Q
from functools import lru_cache as cache
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path
import hashlib

P=10**7
EPS=Q(3,10**6)
fact=cache(factorial)
@cache
def pow2(n):
    return Q(2**n) if n>=0 else Q(1,2**(-n))

def read_rows(path):
    raw=path.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()
    assert blob=='eb01ff68d5554a223e77b6c30cc12f9794766d85', blob
    rows=[]
    for line in raw.decode().splitlines():
        if not line.strip(): continue
        tokens=line.split()
        if not line[0].isspace():
            t,ell=map(int,tokens[:2]); tokens=tokens[2:]; rows.append((t,ell,{}))
        t,ell,A=rows[-1]
        for entry in tokens:
            pj,a=entry.split(':'); p,j=map(int,pj); a=int(a)
            assert (p,j) not in A and 0<=p<=7 and 0<=j<=8 and 0<=p+j-t<=8
            A[p,j]=a
    assert len(rows)==7
    print('source blob',blob, 'SHA256',hashlib.sha256(raw).hexdigest())
    return rows

@cache
def U(c,z,T,p):
    if not (0<=z<=T and 0<=p<=T):return 0
    return sum((-1)**(z-h)*comb(z,h)*comb(T-z,p-h)*c**(p-h)
               for h in range(max(0,p+z-T),min(p,z)+1))

@cache
def V(r,D,T,p,j,k):
    return U(1,r,j+k,j)*U(1,D-r,T-r,p) if 0<=r<=j+k else 0

def three_margin(m,rows):
    e=Q(0)
    for t,ell,A in rows:
        for T in range(max(m,t),16):
            X=sum(a*U(2,m,T,p) for (p,j),a in A.items() if p+j==T)
            e+=Q(2**m*comb(T,m),3**T*2**t*comb(T,t))*X*(X+2*ell*U(2,m,T,t))
    return Q(3,2)*(3*m-1)*Q(-1,2)**m-e/P**2

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def psd_rank(M):
    """Exact test by symmetric Schur complements: zero pivot requires zero row."""
    M=[row[:] for row in M]; n=len(M); rank=0
    assert M==[list(x) for x in zip(*M)]
    for i in range(n):
        a=M[i][i]
        if a<0: raise AssertionError(('negative diagonal',i,a))
        if not a:
            assert all(M[i][j]==0 for j in range(i+1,n)), ('zero diagonal nonzero row',i)
            continue
        rank+=1
        for j in range(i+1,n):
            for k in range(j,n):
                M[j][k]-=M[i][j]*M[i][k]/a
                M[k][j]=M[j][k]
    return rank

def four_matrix(D,rows):
    rs=list(range(1,D+1,2)); n=len(rs)
    u=[Q(1,fact(r)*fact(D-r)) for r in rs]
    Y=[[Q(0) for _ in rs] for _ in rs]
    for t,ell,A in rows:
        for ((p,j),a),((q,l),b) in product(A.items(),repeat=2):
            i=p+j-t; k=q+l-t; T=p+j+k
            if T<D:continue
            scale=-Q(a*b*fact(i)*fact(k)*fact(t),P**2*fact(T-D))
            # factor rational powers of two into row/column, preserving signs
            left=[pow2((r-1)//2)*V(r,D,T,p,j,k) for r in rs]
            right=[pow2((s-1)//2)*V(s,D,T,q,l,i) for s in rs]
            scale*=pow2(2-2*T+p+q-t)
            for aidx,lv in enumerate(left):
                if lv:
                    for bidx,rv in enumerate(right):
                        if rv: Y[aidx][bidx]+=scale*lv*rv
    Z=[[Q(0) for _ in rs] for _ in rs]
    for A in combinations(range(D+2),4):
        if sum(A)!=D+1:continue
        L=[]
        for r in rs:
            accum=0
            for x,y in combinations(A,2):
                j,k=tuple(b for b in A if b not in (x,y)); p=x+y-1
                if p<0:continue
                permutation=(x,y,j,k)
                sign=(-1)**sum(a>b for a,b in combinations(permutation,2))
                accum+=sign*(x-y)*fact(p)*fact(j)*fact(k)*V(r,D,D,p,j,k)
            L.append(pow2((1-2*D+r)//2)*accum)
        f=prod(fact(x) for x in A)
        for i,li in enumerate(L):
            for j,lj in enumerate(L):
                Z[i][j]+=li*lj/f
    B=[[(2*(r==1)+EPS)*u[i]*(i==j)-u[i]*Y[i][j]*u[j] for j,s in enumerate(rs)] for i,r in enumerate(rs)]
    M=matmul(matmul(Z,B),Z)
    assert M==[list(x) for x in zip(*M)]
    return M

def tail_bounds(T=15,K=201):
    # exact rational finite sum of improved tail, geometric majorant afterwards
    # c_m=1/max_p Bin(m,1/3)(p); use c_m<=m+1 for remainder.
    def term(m):return Q(3,2)*(3*m-1)*Q(1,2**m)*Q(3**m,max(comb(m,p)*2**(m-p) for p in range(m+1)))
    lower=sum((term(m) for m in range(T+2,K+1,2)),Q(0))
    a=K+2
    # ratio of successive terms of (3/2)(3m-1)(m+1)2^-m is <=1/2 for m>=5
    upper=lower+2*Q(3,2)*(3*a-1)*(a+1)*Q(1,2**a)
    return lower,upper

def main():
    rows=read_rows(Path(__file__).with_name('openai_rows.txt'))
    eta=Q(sum(ell**2 for _,ell,_ in rows),P**2)
    assert eta==Q(93527408868499,10**14)
    print('eta',eta)
    floors=[]
    for m in [2,*range(4,16)]:
        margin=three_margin(m,rows); assert margin>0
        floors.append(int(10**6*margin))
    assert floors==[1298313,211317,249,250,249,250,250,250,249,250,250,6470,250]
    print('3-body margin floors',floors)
    ranks=[]
    for D in range(1,24):
        rank=psd_rank(four_matrix(D,rows)); ranks.append(rank)
        print('4-body block',D,'PSD exact, rank',rank,flush=True)
    assert ranks==[0,0,0,0,1,0,1,1,2,1,3,2,4,3,5,4,6,5,7,6,8,7,9]
    simple_tail=Q(61,4096)
    block_price=EPS*sum((D+1)**2//4 for D in range(1,24))
    stair_price=EPS*144
    print('block allowance',block_price,'stair allowance',stair_price)
    print('simple block gamma',1-eta-simple_tail-block_price)
    print('simple staircase gamma',1-eta-simple_tail-stair_price)
    lo,hi=tail_bounds()
    # round outwards to short exact rational bounds (the detailed sums are exact)
    denom=10**12; lo12=Q((lo*denom).numerator//(lo*denom).denominator,denom)
    hi12=Q(-((-hi*denom).numerator//(-hi*denom).denominator),denom)
    assert lo12<=lo<=hi<=hi12
    gamma=1-eta-hi12-stair_price
    assert gamma>Q(3,50)
    print('product tail enclosure',lo12,hi12)
    print('certified limiting budget >=',gamma,'=',float(gamma),'>3/50')
    print('PASS finite arithmetic; conditional on analytic descent only')

if __name__=='__main__': main()
