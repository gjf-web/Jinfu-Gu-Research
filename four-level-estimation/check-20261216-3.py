"""Exact scalar checks for the simultaneous qutrit test. Use Python 3 without -O."""
from fractions import Fraction as Q
from math import isqrt

assert __debug__
mesh = 10**10

def lower_z(num, den):
    """Certified lower bound for min(1, sqrt(num / den))."""
    assert den > 0
    if num <= 0:
        return Q(0)
    if num >= den:
        return Q(1)
    return Q(isqrt(num * mesh**2 // den), mesh)

def verify_line(lo, hi, varying, depth=0):
    # Only d >= 1/10, with x = a.
    assert depth < 30
    d, D = lo, hi
    e, E = [u - 4*u**3/3 for u in (d,D)]
    sigma = (5-3*d)/(5+3*d) if varying else Q(2,3)
    z1 = lower_z((1-D)*(1-2*D+4*D**3/3), (1-e)*sigma**2)
    z2 = lower_z(4*d**4/3, (1-e)*sigma**2)
    gap = 2*d*z2/(1+z2) - (1-d)*(1-z1)/(1+z1) - 4*D**3/3
    if gap > D**3/10:
        return 1
    mid = (lo+hi)/2
    return verify_line(lo,mid,varying,depth+1)+verify_line(mid,hi,varying,depth+1)

def verify_box(a,A,d,D,depth=0):
    # x = 3 d/5. Closed box for a and d, skipping empty intersections.
    assert depth < 52
    if D < 5*a/3 or d > 1-5*a/3:
        return 0
    # h1 decreases, h2 increases.
    h1, H1 = (1+3*D/5)*(1-D), (1+3*d/5)*(1-d)
    h2, H2 = a*(d+Q(5,3)), A*(D+Q(5,3))
    y,Y = 2*(1+a)*a*d*d, 2*(1+A)*A*D*D
    # r1 = (1-h2/(h1+h2)) (1-h2/(h1+y)) / sigma^2
    # r2 = (h2/(h1+h2)) (y/(h1+y)) / sigma^2.
    z1 = lower_z((1+a)**2*h1*(h1+y-H2), (1-a)**2*(h1+H2)*(h1+y))
    z2 = lower_z((1+a)**2*h2*y, (1-a)**2*(H1+h2)*(H1+y))
    # e-d = (d-5a/3)(6d-1)/(5s) - 2ad^2
    term = ((D-5*a/3)/(1+a) if 6*d < 1 else max(0,d-5*A/3)/(1+A))
    gap = term*(6*d-1)/5-2*A*D*D + 2*d*z2/(1+z2) - (1-d)*(1-z1)/(1+z1)
    if gap > D**3/10:
        return 1
    if 2*(A-a) > D-d:
        m = (a+A)/2
        return verify_box(a,m,d,D,depth+1) + verify_box(m,A,d,D,depth+1)
    m = (d+D)/2
    return verify_box(a,A,d,m,depth+1) + verify_box(a,A,m,D,depth+1)

def run():
    for varying,upper in [(False,Q(1,2)),(True,Q(1,3))]:
        count=verify_line(Q(1,10),upper,varying)
        print('x=a, d >= 1/10, variable sigma bound',varying,'certified intervals',count)
    count=verify_box(Q(1,16),Q(1,5),Q(5,48),Q(43,48))
    print('x=3d/5, certified boxes meeting the range',count)
    print('All active cells verify e minus tilt cost > d^3/10.')

if __name__ == '__main__':
    run()

# Last two rows from Three spectral scales, now with a smaller target.
import sympy as sp
X,Y,a,c=sp.symbols('X Y a c')
def signs(a0,a1,M,values,c0=1,c1=None):
 t,z,r,s,x,y=map(sp.Rational,values.split())
 assert t>0 and z>0 and t+z<=1 and r>0 and s>0 and x>0 and y>0
 A=1+a+(t-z)*(1-a)
 C=1+c+(z-t)*(c-1)
 H=a+c+(t+z)*(c-a)
 w,u,v=2/A,2/C,2/H
 w1,u3=(1-x)*w,(1-y)*u
 v1,v3=(1+t-z)*v/2,(1-t+z)*v/2
 h1=1+(1+a)*w+(a+c)*v-a*u-M
 h2=1+(1+a)*w+(1+c)*u-v-M
 h3=1+(1+c)*u+(a+c)*v-c*w-M
 S1=w+c*v+a*x*w+r+2*c*a*v3*(2*v3-u3)/s-M
 S2=a*w+c*u+x*w+y*u+2*a*w1*(2*w1-v1)/r+2*c*u3*(2*u3-v3)/s-M
 S3=u+a*v+c*y*u+s+2*a*c*v1*(2*v1-w1)/r-M
 E12=2*c*u3*v3/s-x*w
 E23=2*a*w1*v1/r-y*u
 terms=[A*(1-x)-2*t*(1-a),C*(1-y)-2*z*(c-1),-h1-a*h3/c,-h2-h3/c,
        h1*h2+(a*h2+h1)*h3/c,-S1,-S2,-S3,-E12,-E23]
 print('a',a0,a1,'c',c0,c1,'M',M,'parameters',values)
 good=True
 for k,f in enumerate(terms,1):
  f=sp.cancel(f)
  num,den=(sp.Poly(z,a,c) for z in sp.fraction(f))
  du,dv=(max(num.degree(t),den.degree(t)) for t in [a,c])
  def transformed(t):
   out=0
   for (i,j),coef in t.terms():
    out+=coef*(a0+a1*X)**i*(1+X)**(du-i)*((c0+c1*Y)**j*(1+Y)**(dv-j) if c1 else (c0+Y)**j)
   return sp.Poly(out,X,Y)
  p,q=transformed(num),transformed(den)
  if q.coeff_monomial(1)<0:p,q=-p,-q
  ok=(min(p.coeffs())>0 and min(q.coeffs())>0 and
     p.coeff_monomial(1)>0 and q.coeff_monomial(1)>0 and
     p.degree(X)==q.degree(X) and p.coeff_monomial(X**p.degree(X))>0 and
     q.coeff_monomial(X**q.degree(X))>0)
  print(k,'OK' if ok else 'FAIL',p.total_degree(),q.total_degree(),min(p.coeffs()),min(q.coeffs()))
  good &= bool(ok)
 if not good:print('Failure on this block')
 return good
if __name__=='__main__':
 print('SymPy',sp.__version__)
 assert signs(0,sp.Rational(1,16),sp.Rational(39999,10000),'.51 .28 1.23 2.50 .14 .41',1,10)
 assert signs(0,sp.Rational(1,16),sp.Rational(39999,10000),'.563 .399 1.26 3.31 .032 .045',10)
