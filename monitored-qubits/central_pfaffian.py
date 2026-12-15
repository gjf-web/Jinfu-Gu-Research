"""Exact integer interval Pfaffian for two finite corner matrices, no external packages."""
from fractions import Fraction as F
from math import comb
from platform import python_version

n=96
w=F(11,10)
z=F(6,5)
unit=1<<256

def ball(x):
    return int(x*unit//1),int(-((-x*unit)//1))

def mul(x,y):
    a=x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]
    return min(a)//unit,-((-max(a))//unit)

def div(x,y):
    assert 0 < y[0] <= y[1]
    return mul(x,(unit**2//y[1],-((-unit**2)//y[0])))

def total(se):
    B=[[ball(F(1)) for j in range(2*n)] for i in range(2*n)]
    for x in range(se,se+n):
        P=[F(comb(x+l-1,l),1)*F(2,5)**(x+l) if x else F(l==0) for l in range(n+1)]
        for y in range(1,n+1):
            K=sum(P[l]*(F(1,2**abs(l-y))-F(se,2**(l+y))) for l in range(n+1))
            i=x-se
            j=2*n-y
            B[i][j]=ball(1-(-1)**(i+j)*K*9*w**(x+y+2))
    prod=ball(F(1))
    for k in range(0,2*n,2):
        pivot=B[k][k+1]
        assert pivot[0]>0
        prod=mul(prod,pivot)
        for i in range(k+2,2*n):
            for j in range(i+1,2*n):
                a=mul(B[k][i],B[k+1][j]); b=mul(B[k][j],B[k+1][i])
                lo,hi=div((b[0]-a[1],b[1]-a[0]),pivot)
                B[i][j]=(B[i][j][0]+lo,B[i][j][1]+hi)
    print('SE' if se else 'NW', 'upper*10^6 rounded up',-((-prod[1]*10**6)//unit))
    return F(prod[1],unit)

print('Python',python_version())
NW=total(0)
SE=total(1)
print('tail',float(9*w*w*(208*(w/z)**96+F(1,10**5))))
b=1024
eup=F(272,100)
assert 4*w*NW*SE<F(27,10)**23
res=2*n*n*w**(2*n)*(F(2,3)**b+F(1,2**b)+F(1,2**(4*b-2*n)))+3*(2*b+1)*F(24,25)**b
assert res<F(1,10**5)
assert 9*w*w*(208*(w/z)**n+F(1,10**5))<1
s=F(1,2**13)
q=F(1,2**12)
cost=eup**24*(w**(-442)+F(1,2**70))
assert 2*442+140==b and cost<s*s
assert 2*b*b*F(1,2**33)==q
assert 256*(s+8*q)==F(17,32)
assert 8*F(17,32)**64*eup**32<1
print('residual',float(res),'clean cost squared',float(cost),'budget',float(s*s))
print('PASS all inequalities use rational endpoints')
