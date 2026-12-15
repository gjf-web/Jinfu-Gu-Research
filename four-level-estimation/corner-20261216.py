"""Exact algebra for the finite-spectrum lower construction."""
import sympy as S
I=S.I
A,C,B,D,g=S.symbols('A C B D g',positive=True)
z=S.symbols('x:6',real=True)
q=S.Matrix([z[0]+I*z[1],z[2]+I*z[3],z[4]+I*z[5]])
m=[S.expand(x*S.conjugate(x)) for x in q]
e0,e1,e2,e3,e4=(S.eye(5)[:,j] for j in range(5))
p=[A*A,1,C*C]
d11=A*B*e0
d22=D*e1
d12=B*(e3-I*e4)/2
d13=-C*B*(e1+I*e2)/2
d23=C*D*(e3+I*e4)/2
U=d11*m[0]+d22*m[1]
for i,j,d in [(0,1,d12),(0,2,d13),(1,2,d23)]:
 v=d*S.conjugate(q[i])*q[j]
 U+=v+v.conjugate()
assert S.expand(U.dot(U)-A**2*B**2*m[0]**2-(m[1]+C*C*m[2])*(B**2*m[0]+D**2*m[1]))==0
print('quartic identity OK')
x11=B/A*e0
x22=D*e1
k=x11.dot(d11)+x22.dot(d22)
G=x11*x11.T*A**2+x22*x22.T
for i,j,d,x in [(0,1,d12,g*(e3-I*e4)),(0,2,d13,-B/(2*C)*(e1+I*e2)),(1,2,d23,g/C*(e3+I*e4))]:
 k+=2*S.re(x.conjugate().dot(d))
 G+=p[i]*x*x.H+p[j]*x.conjugate()*x.T
assert S.simplify(k-(B**2+D**2+B**2+2*g*(B+D)))==0
assert S.simplify(S.trace(G)-B**2-D**2-B**2*(A**2+C**2)/(2*C**2)-2*g**2*(A**2+2+1/C**2))==0
H=G.applyfunc(S.im)
print('imaginary upper entries',H[1,2],H[3,4])
assert S.simplify(H[1,2]-B**2*(1-A**2/C**2)/4)==0
assert S.simplify(H[3,4]-g**2*(A**2-1/C**2))==0
for i in range(5):
 for j in range(i+1,5):
  if (i,j) not in [(1,2),(3,4)]:assert H[i,j]==0
b=(5+S.sqrt(5))/10
assert S.simplify(2+b+2*S.sqrt(b*(1-b))-(5+S.sqrt(5))/2)==0
print('pairing, trace and imaginary blocks OK')
