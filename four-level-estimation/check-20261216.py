"""Exact signs of the mixed skew certificate for three-level estimation."""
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
  scaled=sp.cancel(f.subs({a:(a0+a1*X)/(1+X),
                           c:(c0+c1*Y)/(1+Y) if c1 else c0+Y}))
  p,q=[sp.Poly(f,X,Y) for f in sp.fraction(scaled)]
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
 Q=sp.Rational
 print(sp.__version__)
 good = signs(0,Q(1,3),Q(9,2),'.36 .31 1.36 1.82 .29 .32')
 good &= signs(Q(1,3),Q(2,3),Q(9,2),'.30 .45 1.34 2.38 .66 .2')
 good &= signs(0,Q(1,16),4,".51 .28 1.23 2.50 .14 .41",1,10)
 good &= signs(0,Q(1,16),4,".563 .399 1.26 3.31 .032 .045",10)
 assert good
