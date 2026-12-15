import sympy as S
a,c,X,Y=S.symbols('a c X Y',real=True)
D=1-a; s=1+a;f=1-1/c
k=3/(s+c);q=S.cancel(1-k*s/2)
t=S.factor((1/(2-k*a)-a)/D)
print('t',t)
for E in [S.Rational(1,2)-t,2*q*D-t*f/(1-t*f),2*q*D-a*(t*D/(1-t*D)-k*D/2)]:
 E=S.factor(E)
 print(E)
 u=S.cancel(E.subs(c,2-a+Y).subs(a,X/(1+X)))
 for h in S.fraction(u):
  p=S.Poly(h,X,Y)
  assert min(p.coeffs())>0
  print(p.total_degree(), min(p.coeffs()))

print('finite-spectral bounds OK')
h1=1+(1+a)+(a+c)/c-a-4
h2=1+(1+a)+(1+c)-1/c-4
h3=1+(1+c)+(a+c)/c-c-4
assert S.factor(h1+a*h3/c-(a-c)*(a+c)/c**2)==0
assert S.factor(h1*h2+(a*h2+h1)*h3/c-(a-c)*(a+c-2)*(a+c+1)/c**2)==0
print('wedge determinant OK')
I=S.I
A,C,B,D,V,W=S.symbols('A C B D V W',positive=True)
z=S.symbols('z:6',real=True)
x=S.Matrix([z[0]+I*z[1],z[2]+I*z[3],z[4]+I*z[5]])
m=[S.expand(t*t.conjugate()) for t in x]
e0,e1,e2,e3,e4,e5,e6=(S.eye(7)[:,i] for i in range(7))
n=e3-I*e4
f=e5+I*e6
g=e1+I*e2
G=A*D+B*W
d1=A*B*e0
d2=D*(-W*e0+V*e1)
d12=(B*V*n+G*f)/2
d13=-C*B*g/2
d23=C*D*n.conjugate()/2
U=d1*m[0]+d2*m[1]
for i,j,d in [(0,1,d12),(0,2,d13),(1,2,d23)]:
    r=x[i].conjugate()*x[j]*d
    U+=r+r.conjugate()
F=(A**2*m[0]+m[1]+C**2*m[2])*(B**2*m[0]+D**2*m[1])
assert S.rem(S.expand(U.dot(U)-F),W**2+V**2-1,W)==0
print('low and cross interference identity OK')
for branch in [1,2]:
    w,v=(1,0) if branch==1 else (A,V)
    D12=d12.subs({W:w,V:v})
    G0=G.subs(W,w)
    u=v*(B+D)/2
    X12=u*n+G0*f/2
    X13=-B*g/(2*C)
    X23=D*n.conjugate()/(2*C) if branch==1 else v*X12.conjugate()/C
    R=S.zeros(7);k=0
    for i,j,d,r in [(0,1,D12,X12),(0,2,d13,X13),(1,2,d23,X23)]:
        p=[A**2,1,C**2]
        R+=p[i]*r*r.H +p[j]*r.conjugate()*r.T
        k+=2*S.re(r.conjugate().dot(d))
    if branch==1:
        assert S.simplify(k-(B**2+D**2+G0**2))==0
    else:
        assert S.simplify(k-(B**2+4*u**2+G0**2))==0
        r=X12
        block=R-B**2*(A**2*g*g.H+C**2*g.conjugate()*g.T)/(4*C**2)
        target=(1+V**2/C**2)*r.conjugate()*r.T+(A**2+V**2)*r*r.H
        assert (block-target).applyfunc(S.simplify)==S.zeros(7)
    print('pairing branch',branch,'OK')
