"""Exact finite checks on the new carrier equations and the compact bump function."""
from itertools import product
from math import factorial, log, exp
import platform
print("Python", platform.python_version())
# Check the projected necessary equations over a prime field. A modular lower
# rank bound together with the rational number direction proves this finite
# rank over C as well. This is not a full many-site commutator calculation.
def rank_test(L):
    p=1000003
    d=32                  # 0=b, 1..29=old symbols, 30 and 31=polarized
    piv={}
    def var(x,i,j):return (x*d+i)*d+j
    def equation(positive,negative):
        row={}
        def put(a,v):
            row[a]=(row.get(a,0)+v)%p
            if not row[a]:del row[a]
        for k in positive:put(k,1)
        for k in negative:put(k,-1)
        while row:
            t=min(row)
            if t not in piv:
                scale=pow(row[t],-1,p)
                piv[t]={a:v*scale%p for a,v in row.items()}
                return
            scale=row[t]
            for a,v in piv[t].items():put(a,-v*scale)
    for i,j in product(range(L),repeat=2):
        x=i*L+j
        for y,k in ((((i+1)%L)*L+j,30),(i*L+(j+1)%L,31)):
            for u in range(d):
                if u!=0:
                    equation([var(y,u,0)],[])
                    equation([var(y,0,u)],[])
                if u!=k:
                    equation([var(x,u,k)],[])
                    equation([var(x,k,u)],[])
            equation([var(y,0,0)],[var(x,k,k)])
            equation([var(x,k,k),var(y,0,0)],[var(x,0,0),var(y,k,k)])
        for a,b in product(range(30),repeat=2):
            equation([var(x,a,c) for c in (b+1,b-1) if 0<=c<30],
                     [var(x,c,b) for c in (a+1,a-1) if 0<=c<30])
    print("Projected additive equations",L,"by",L,"variables",L*L*d*d,"rank mod",p,len(piv))
    assert len(piv)==L*L*d*d-1
for L in (3,5):rank_test(L)
# R^4 f(u)=max(R^2-|u|^2,0)^3. Check all offsets near its support.
origin=(0,0)
axes=((1,0),(0,1))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
for R in (3,8,32,128):
    def scaled(x):return max(0,R**2-x[0]**2-x[1]**2)**3
    largest=0
    for x in product(range(-R-2,R+3),repeat=2):
        for i,e in enumerate(axes):
            for a in (origin,axes[1-i]):
                q=add(x,e)
                delta=scaled(add(x,a))+scaled(add(q,e))-scaled(q)-scaled(add(q,a))
                largest=max(largest,abs(delta))
    assert largest<=60*R**4
    assert 2*scaled(axes[0])>=R**6
    print("Radius",R,"max absolute swap change",largest,"/",R**4)
print("Weighted sums (floating point display)",
      528*exp(-8),16*33**2*exp(-12),8-(12+1/8)*log(2)+2*log(3/2))
