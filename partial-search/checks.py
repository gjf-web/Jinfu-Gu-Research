"""Finite checks. Use Python 3.12, CVXPY 1.9.4 and Clarabel. No randomness."""
import sys, math as m
import numpy as np
import cvxpy as cp
import clarabel

def solve(k,b,T):
    d2=[1/(k*b),(k-1)/(k*b),(b-1)/b]
    x=cp.Variable((T+1,3),nonneg=True)
    z=cp.Variable(nonneg=True)
    cons=[x[0]==[1,0,0],cp.sum(x,axis=1)==1]
    if T: # expose the zero-support face at the first step
        w0=cp.Variable(nonneg=True)
        cons += [w0<=4*d2[0],x[1,1]==d2[1]*w0,x[1,2]==d2[2]*w0]
    for t in range(1,T):
        w=cp.Variable(nonneg=True)
        for i in range(3):
            s=x[t,i]; y=d2[i]*w
            cons+=[cp.SOC(s+y,cp.hstack([s-y,s-x[t+1,i]+y]))]
    a,c=x[T,0],x[T,1]
    cons+=[cp.SOC(a+c,cp.hstack([a-c,2*z]))]
    problem=cp.Problem(cp.Maximize(x[T,2]+(a+(k-1)*c+2*m.sqrt(k-1)*z)/k),cons)
    value=problem.solve(solver="CLARABEL",tol_feas=1e-8,tol_gap_rel=1e-8,tol_gap_abs=1e-8)
    assert problem.status=='optimal',problem.status
    err=max(np.max(abs(np.array(co.violation()))) for co in cons)
    assert err<2e-6
    return value,err

print('Python',sys.version.split()[0],'numpy',np.__version__,'cvxpy',cp.__version__,'Clarabel',clarabel.__version__)
print('K b T, success, max constraint violation')
for k,b,T,p in [(2,3,1,17/18),(2,4,1,7/8),(2,4,2,1),(3,2,1,25/27),
                (3,3,1,193/243),(4,2,1,13/16),(4,25,2,None),(16,64,4,None),
                (2,40,4,None),(3,64,5,None),(8,36,9,None)]:
    v,e=solve(k,b,T)
    if p is not None: assert abs(v-p)<2e-6
    s=2*m.asin(1/m.sqrt(b))*T
    if s<=m.acos(1-k/(2*(k-1))):
        theory=1-(1-1/k)*(1-2/k*(1-m.cos(s)))**2
        assert abs(v-theory)<2e-6,(v,theory)
    print(k,b,T,'%.9f %.3g'%(v,e))

def check(k,b):
    a=1/m.sqrt(k); c=m.sqrt(1-a*a)
    h=2*m.asin(1/m.sqrt(b)); theta=2*m.asin(a/m.sqrt(b))
    t=m.acos(1-1/(2*c*c))
    A=lambda s:c*(1-2*a*a*(1-m.cos(s)))
    B=lambda s:a*(1-2*c*c*(1-m.cos(s)))
    C=lambda s:2*a*c*m.sin(s)
    q=int(t/h);s=q*h
    E=B(s)*c/m.sqrt(b-a*a)+C(s)*m.sqrt((b-1)/(b-a*a))
    gap=0
    for j in range(17):
        phi=m.atan2(A(t),C(t))*j/16
        goal=max(0,A(t)*m.cos(phi)-C(t)*m.sin(phi))
        L=t/h+phi/theta
        lo=max((t+phi/a)/h,(a*t+phi)/theta-(1+m.pi/h)*(a*h/theta-1))
        psi=m.acos(goal/m.hypot(A(s),E))-m.atan2(E,A(s))
        g=m.ceil(psi/theta)
        assert m.ceil(lo-1e-8)<=g+q and g+q-m.ceil(lo-1e-8)<=1
        gap=max(gap,abs(q+psi/theta-L)/h)
        def out(n):
            x=m.cos(n*theta); v=c*m.sin(n*theta)/m.sqrt(b-a*a)
            w=m.sqrt((b-1)/(b-a*a))*m.sin(n*theta)
            J=w*m.sin(s)+(a*x-c*v)*(1-m.cos(s))
            return c*(x-a*J)-a*(v+c*J),(x-a*J)**2-(v+c*J)**2/(k-1)
        f,r=out(g)
        assert f<=goal+1e-10
        if f<-1e-12:
            f0,r0=out(g-1)
            assert r<0 and r0>=-1e-12 and f0>=-1e-12
    return gap
grid=[check(k,b) for k in (3,4,5,17,256,4096,10**6) for b in (64,128,256,1024,4096)]
print('brackets and crossings:',17*len(grid),'max continuous rounding shift / h: %.7g'%max(grid))
