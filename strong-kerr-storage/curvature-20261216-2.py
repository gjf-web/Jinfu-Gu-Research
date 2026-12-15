"""Exact six-variable comparison certificate. Python 3 standard library."""
from fractions import Fraction as Q
from math import isqrt
assert __debug__

def upper(v, low, high, c, aligned):
    X,Y,W,D,P,M=v
    root=Q(1+isqrt(int(high*10**8)),10000)
    assert root**2>=high
    cost= -Q('.975')*M*M-Q('.08')*X*X-Q('4.55')*W*W
    cost-=c*(Q('.994')*X*X+Q('.992')*Y*Y-2*(Q('1.004')-Q('.9')*low)*X*Y)
    cost+=Q('1.75')*high*D*D+(0 if aligned else Q('4.7'))*D*P-46*P*P
    cost+=Q('1.96')*root*M*W+Q('1.6')*P*W
    cost+=(Q('.65')*high*D+Q('.91')*P)*(X+Y)
    cost+=M*(Q('.87')*root*Y+Q('.75')*high*D+Q('1.13')*P)
    cost+=Q('.06')*high*D*D+Q('.35')*D*P+Q('.5')*P*P+Q('.12')*high*D*Y+Q('.14')*P*Y
    cost-=Q('1.97')*(Q('1.06')*D-(Q('1.62') if aligned else 0)*P-Q('.24')*(X+Y))**2
    return cost+Q('.5')*(M*M-Q('1.11')**2*X*X)

def pivots(form):
    e=[[Q(int(j==i)) for j in range(6)] for i in range(6)]
    f=[form(x) for x in e]
    A=[[(f[i]+f[j]-form([a+b for a,b in zip(x,y)]))/2 for j,y in enumerate(e)] for i,x in enumerate(e)]
    while A:
        p=A[0][0]
        yield p
        A=[[A[i][j]-A[i][0]*A[0][j]/p for j in range(1,len(A))] for i in range(1,len(A))]

for align in (False, True):
    for c in [Q('.85'),Q('2')]:
        tests=[list(pivots(lambda v:upper(v,Q(i,100),Q(i+1,100),c,align))) for i in range(20)]
        minima=list(map(min,zip(*tests)))
        print("aligned",align,"c",float(c),"lower bounds floor 1e-6",[int(z*10**6) for z in minima])
        assert all(z>0 for z in minima)
