import sympy as s
print('sympy',s.__version__)
a,c,X,Y=s.symbols('a c X Y',real=True)
def test(case,M,l,a0,subs):
 j,i,k=(c,a,s.Integer(1)) if case==3 else (a,s.Integer(1),c)
 wi=2/((i+j)+(j-i if case==3 else i-j)*l)
 wk=2/((k+j)+(j-k if case==3 else k-j)*l)
 u=(k+i)/(k+i-l*(k-i))
 r=M-i*wi-k*wk
 hj=1+(i+j)*wi+(k+j)*wk-2*j*u/(i+k)-M
 hi=1+(i+j)*wi-i*wk+2*u-M
 hk=1+(k+j)*wk-k*wi+2*u-M
 si=j*wi+2*u+2*j*i*wi*(2*wi-wk)/r-M
 sk=j*wk+2*u+2*j*k*wk*(2*wk-wi)/r-M
 d=2*j*wi*wk/r-2*u/(i+k)
 if case==3:
  terms=[r,-hj,-hi,-hk,-si,-sk,-d]
 else:
  terms=[r,-hk,-hj-j*hk/k,-hi-i*hk/k,hj*hi+hk*(i*hj+j*hi)/k,-si,-sk,-d]
 for f in terms:
  f=s.cancel(f)
  z=s.cancel(f.subs({a:a0,c:subs}))
  p,q=map(lambda z:s.Poly(z,X,Y),s.fraction(z))
  if q.coeff_monomial(1)<0:p,q=-p,-q
  ok=min(p.coeffs())>=0 and min(q.coeffs())>=0 and q.coeff_monomial(1)>0 and p.coeff_monomial(1)>0
  if not ok:raise RuntimeError(f)
  print('OK' if ok else 'FAIL',p.total_degree(),q.total_degree(),min(p.coeffs()),min(q.coeffs()))
print('lower')
test(1,s.Rational(39,8),s.Rational(1,5),s.Rational(2,5)*X/(1+X),1+Y)
print('upper')
test(3,s.Rational(39,8),s.Rational(1,5),(s.Rational(2,5)+X)/(1+X),1+Y)
print('wedge')
test(4,s.Integer(4),s.Rational(1,2),X/(1+X),1+s.Rational(7,10)*Y/((1+X)*(1+Y)))
print('wedge boundary')
test(4,s.Integer(4),s.Rational(1,2),X/(1+X),1+s.Rational(7,10)/(1+X))
