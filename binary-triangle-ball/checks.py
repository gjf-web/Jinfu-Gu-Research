"""Exact integer intervals for the two-selector Bell bound. Run python3 checks.py."""
from fractions import Fraction as Q
from math import isqrt,comb
from itertools import product,permutations
if not __debug__: raise RuntimeError("assertions must be enabled")
D=10**90
class I:
    def __init__(self,a,b=None):
        if b is not None: self.l,self.h=a,b
        elif isinstance(a,I): self.l,self.h=a.l,a.h
        else: self.l,self.h=(a*D)//1,-((-a*D)//1)
        assert isinstance(self.l,int) and isinstance(self.h,int) and self.l<=self.h
    def __neg__(self):return I(-self.h,-self.l)
    def __add__(self,y):
        if isinstance(y,J):return NotImplemented
        y=I(y);return I(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,J):return NotImplemented
        y=I(y); p=[a*b for a in (self.l,self.h) for b in (y.l,y.h)]
        return I(min(p)//D,-((-max(p))//D))
    __rmul__=__mul__
    def inv(self):
        if self.h<0:return -(-self).inv()
        assert self.l>0,self
        return I(D*D//self.h,-((-D*D)//self.l))
    def __truediv__(self,y):
        if isinstance(y,J):return NotImplemented
        return self*I(y).inv()
    def __rtruediv__(self,y):return self.inv()*y
    def sqrt(self):
        assert self.l>0,self
        return I(isqrt(self.l*D),isqrt(self.h*D)+1)
    def __repr__(self):return f"[{self.l},{self.h}]/{D}"
def box(a,b):return I(I(a).l,I(b).h)
def hull(a):return I(min(x.l for x in a),max(x.h for x in a))
def mag(a):return max(abs(a.l),abs(a.h))
class J:
    # Value, t, v, tt and tv derivatives
    def __init__(self,x,a=0,b=0,c=0,d=0):
        if isinstance(x,J):self.x,self.a,self.b,self.c,self.d=x.x,x.a,x.b,x.c,x.d
        else:self.x,self.a,self.b,self.c,self.d=map(I,(x,a,b,c,d))
    def __neg__(s):return J(-s.x,-s.a,-s.b,-s.c,-s.d)
    def __add__(s,o):
        o=J(o);return J(s.x+o.x,s.a+o.a,s.b+o.b,s.c+o.c,s.d+o.d)
    __radd__=__add__
    def __sub__(s,o):return s+(-o)
    def __rsub__(s,o):return -s+o
    def __mul__(s,o):
        o=J(o);return J(s.x*o.x,s.x*o.a+s.a*o.x,s.x*o.b+s.b*o.x,
                       s.x*o.c+2*s.a*o.a+s.c*o.x,s.x*o.d+s.a*o.b+s.b*o.a+s.d*o.x)
    __rmul__=__mul__
    def unary(s,u,g,h):return J(u,g*s.a,g*s.b,g*s.c+h*s.a*s.a,g*s.d+h*s.a*s.b)
    def inv(s):
        z=s.x.inv();return s.unary(z,-z*z,2*z*z*z)
    def __truediv__(s,o):return s*J(o).inv()
    def __rtruediv__(s,o):return s.inv()*o
    def sqrt(s):
        z=s.x.sqrt();return s.unary(z,1/(2*z),-1/(4*z*z*z))
def data(t,v):
    m=v/3;R=(1-m)/2;r=R.sqrt();s=1-r;u=m/R;q=-m/r;H=1-u;w=1-t
    l=(H+(H*(4*w-3*H)).sqrt())/(2*w);k=(1-l*l).sqrt()
    z=(u-t)/(w*k);Z=(q+t)/(w*k)
    x=(1-z*z).sqrt();X=(1-Z*Z).sqrt()
    zz=r*z+s*Z;xx=r*x+s*X
    gap=t*(r-s)*(r-s)+w*(zz*zz-l*xx*xx)+m
    return gap,r,s,l,k,z,Z,x,X
t0=Q('.127653014953083958313624504349472700630810503896487211586153')
v0=Q('.624508937205290864658855010748431392185230687496002873524828')
rad=Q(1,10**50)
t=box(t0-rad,t0+rad);v=box(v0-rad,v0+rad)
G=data(J(t,1),J(v,0,1))[0]
G0=data(J(t0,1),J(v0,0,1))[0]
# Inverse of midpoint Jacobian, contraction and self-map
det=G0.a*G0.d-G0.b*G0.c
assert det.h<0
for b1,b2,e,f in ((G0.d/det,-G0.b/det,1,0),(-G0.c/det,G0.a/det,0,1)):
    assert mag(e-b1*G.a-b2*G.c)+mag(f-b1*G.b-b2*G.d)<D//10
    assert mag(b1*G0.x+b2*G0.a)<D*rad/10
assert G.c.l>0 and G.b.l>0
# Continuous branch covering the observed noise visibility up to the optimum
lo=I(Q('.6245'))
assert data(I(Q('.115')),box(Q('.6245'),v))[0].l>0
assert data(t,J(box(Q('.6245'),v),0,1))[0].b.l>0
for i in range(14):data(box(Q(115+i,1000),Q(116+i,1000)),box(Q('.6245'),v))
_,r,s,l,k,z,Z,x,X=data(t,v)
xc=z*Z+x*X
d=r*s;e=s*s
def det3(A):
    a,b,c=A[0];d,e,f=A[1];g,h,i=A[2]
    return a*(e*i-f*h)+b*(f*g-i*d)+c*(d*h-e*g)
M=[[k*x,0,(1+l)*z*x],[0,k*X,0],[-2*l*z,-2*l*Z,-k*x*x]]
L=[-d*(x*Z+l*z*X),-d*(X*z+l*Z*x)-e*(1+l)*Z*X,k*(2*d*x*X+e*X*X)]
a,b,c=[det3([[L[i] if j==h else g for j,g in enumerate(row)] for i,row in enumerate(M)])/det3(M) for h in range(3)]
def show(g):
    q=D//10**15
    return f'[{g.l//q},{-(-g.h//q)}] * 10^-15'
print('Contraction passed. Enclosures for t,v,r,a,b,c,x_star:')
for g in (t,v,r,a,b,c,xc):print(show(g))
def params(w): # w=y-1
    y=1+w;p=r*y;q=r/y;delta=(p-q)/2
    d1=p-r*r;d2=q-r*r;e=1-p-q+r*r
    h=d1+d2-e-c-2*a+2*b+delta*delta
    return h,a-Q(17,10)*delta,a+Q(17,10)*delta,b+Q(3,2)*delta,b-Q(3,2)*delta,c,d1,d2,e
def dualval(w):
    h,A,B,C,D,c,f,g,e=params(w)
    R=r*r;m=1-2*R;u=m/R
    return (h+(A+B+c)*u-2*m)*e-u*(C*f*(1-r/(1+w))+D*g*(1-r*(1+w)))
def det4(h,A,B,C,D,c,f,g,e,x,y):
    # In Pauli coordinates use dot products with Grams [[1,x],[x,1]], [[1,y],[y,1]]
    u=A+x*C;v=C+x*A;U=B+y*D;V=D+y*B
    s=c*U+f*V;t=g*U+e*V;p=c*u+g*v;q=f*u+e*v
    a=A*u+C*v;b=B*U+D*V
    T=c*c+f*f+g*g+e*e+2*x*(c*g+f*e)+2*y*(c*f+g*e)+2*x*y*(c*e+f*g)
    z=h*h-a-b-T
    return z*z+8*h*(u*s+v*t)-4*(s*s+t*t+2*x*s*t+p*p+q*q+2*y*p*q+a*b+(c*e-f*g)*(c*e-f*g)*(1-x*x)*(1-y*y))
def bern(v):
    # Convert values at equidistant nodes into Bernstein coefficients.
    n=len(v)-1;d=[]
    for i in range(n+1):
        d.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    # d_i multiplies binomial(n*z,i).
    u=[Q(1)];m=[I(0) for _ in range(n+1)]
    for i in range(n+1):
        for j,y in enumerate(u):m[j]+=d[i]*y
        u=[(n*a-i*b)/(i+1) for a,b in zip([0]+u,u+[0])]
    return [sum(m[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
def collect(n,F):
    return bern([F(I(Q(9*j,100*n))) for j in range(n+1)])
vpol=collect(8,lambda w:dualval(w)*(1+w)*(1+w)*(1+w))
assert all(g.h<0 for g in vpol[2:]) and all(g.l<=0<=g.h for g in vpol[:2])
# Endpoints A1=A0, B1=B0, w=0
h,A,B,C,E,c,f,g,e=params(I(0))
assert all((h+(A+C)*p+(B+E)*q+(c+f+g+e)*p*q).l>0 for p,q in product((-1,1),repeat=2))
a0=box(Q(577,1000),Q(630,1000))
m0=box(v0/3-rad,Q(1,3))
y0=box(1,Q(109,100))
assert (2*m0*(a0+1/a0)*(Q(109,100)+Q(100,109))-6*m0+a0*a0-1).h>0
assert (2*(v/3)*(r+1/r)*(Q(109,100)+Q(100,109))-6*(v/3)+r*r-1).l>0
# evaluate the derivative in m using rectangular covers
for i in range(16):
    m=J(box(Q(208+8*i,1000),Q(216+8*i,1000)),0,1)
    R=(1-m)/2;R0=R.sqrt()
    for j in range(12):
        y=box(1+Q(9*j,1200),1+Q(9*(j+1),1200))
        h,A,B,C,E,c,f,g,e=params(y-1)
        p=R0*y;q=R0/y;u=m/R
        V=(A+B+c)*u-u*(C*(p-R)/(1-p)+E*(q-R)/(1-q))-2*m
        assert V.b.h<-D
print('Projected bound and visibility monotonicity passed.')


def detpol(x,y):
    def F(w):
        s=(1+w)*(1+w)
        return det4(*[z*s for z in params(w)],x,y)
    return collect(16,F)
def trans(ax,dct,fn):
    ks=[m for m in dct if m[ax]==0];out={}
    def at(k,i):return k[:ax]+(i,)+k[ax+1:]
    n=max(m[ax] for m in dct)
    for k0 in ks:
        v=fn([dct[at(k0,i)] for i in range(n+1)])
        for i,V in enumerate(v):out[at(k0,i)]=V
    return out
def diff(v):
    return [(len(v)-1)*(b-a) for a,b in zip(v,v[1:])]
def half(v):
    L=[];R=[]
    while v:
        L.append(v[0]);R.append(v[-1])
        v=[I((a.l+b.l)//2,-(-(a.h+b.h)//2)) for a,b in zip(v,v[1:])]
    return L,R[::-1]
def split(dct,k):
    buf={}
    def keep(v):
        z=len(buf); l,r=half(v);buf[z]=r;return l
    L=trans(k,dct,keep)
    rit=iter(buf.values())
    R=trans(k,dct,lambda v:next(rit))
    return L,R
F={(i,j,k):v for i,j in product(range(3),repeat=2) for k,v in enumerate(detpol(i-1,j-1))}
F=trans(1,trans(0,F,bern),bern)
def deriv(F,k):
    return trans(k,F,diff)
def pos_hess(F):
    A=[]
    for j in range(3):
        H=deriv(F,j)
        A.append([hull(list(deriv(H,k).values())) for k in range(3)])
    return A[0][0].l>0 and (A[0][0]*A[1][1]-A[0][1]*A[1][0]).l>0 and det3(A).l>0
cc=(1+xc)/2
counts=[0,0,0,0]
def visit(F,a,b,z,step):
    counts[-1]=max(step,counts[-1])
    if min(v.l for v in F.values())>0:counts[0]+=1;return
    if z==0:
        if a==b==0:
            if (min(v.l for v in deriv(F,0).values())>0 and min(v.l for v in deriv(F,1).values())>0
                and min(v.l for v in deriv(deriv(F,2),2).values())>0):
                counts[1]+=1;return
        elif a==b and cc.l*2**step>a*D and cc.h*2**step<(a+1)*D and pos_hess(F):
            counts[2]+=1;return
    assert step<22 and max(v.h for v in F.values())>=0,(a,b,z,step)
    for i,U in enumerate(split(F,0)):
        for j,V in enumerate(split(U,1)):
            for k,H in enumerate(split(V,2)):visit(H,2*a+i,2*b+j,2*z+k,step+1)
visit(F,0,0,0,0)
print('determinant leaves (strict Bernstein, corner, stationary point), maximum level',counts)
assert counts[1:3]==[1,1]
# Corner kernel is only ++. Interior kernel is simple by nonzero principal minor
h,A,B,C,E,c,f,g,e=params(I(0))
assert all((h+(A-C)*p+(B-E)*q+(c-f-g+e)*p*q).l>0 for p,q in ((1,-1),(-1,1),(-1,-1)))
s=(1-xc*xc).sqrt()
d11=h+2*a+2*b*xc+c+2*f*xc+e*xc*xc
d12=s*(b+f+e*xc)
d22=h-c-2*f*xc-e*xc*xc
d23=e*s*s
assert det3([[d11,d12,d12],[d12,d22,d23],[d12,d23,d22]]).l>0
print('Both kernels simple. Exact interval checks passed.')

# Independent identity check for det4. No interval operations or Pauli trace formula
# on the left. Multiply the raw matrix by 25 and use the 24-term Leibniz expansion.
# The determinant is homogeneous of degree four in the nine Bell coefficients.
# Its restriction to sum(coefficients)=4 has degree <=4 in the first eight.
# On that hyperplane use every integral point of the degree-four simplex.
# The products of binomial(x_i, k_i), sum k_i<=4, give a triangular evaluation
# matrix with ones on the diagonal, so all 495 values determine the restriction.
# Homogeneity then determines the polynomial everywhere. Each local cosine enters
# with degree <=4 after eliminating the sine: conjugation by the corresponding Z
# independently negates that sine, forcing even powers. Five nodes per axis
# suffice without assuming the sharper degree-two claim from det4.
def compositions(total,n):
    if n==1:
        yield (total,)
    else:
        for k in range(total+1):
            for tail in compositions(total-k,n-1):
                yield (k,)+tail
coeffs=list(compositions(4,9))
assert len(coeffs)==len(set(coeffs))==comb(12,4)
perms=[]
for tperm in permutations(range(4)):
    invs=sum(tperm[i]>tperm[j] for i in range(4) for j in range(i+1,4))
    perms.append(((-1)**invs,tperm))
def evaluate_direct(cfs,matrices):
    mat=[sum(cij*aij for cij,aij in zip(cfs,entries)) for entries in matrices]
    return sum(sign*mat[i]*mat[4+j]*mat[8+k]*mat[12+l]
               for sign,(i,j,k,l) in perms)
def plane(c,s):
    assert c*c+s*s==25
    return ((c,s),(s,-c))
def kron(u,v):
    return [u[i//2][j//2]*v[i%2][j%2] for i in range(4) for j in range(4)]
identity=((5,0),(0,5))
pauli=plane(5,0)
nodes=[(-4,3),(-3,4),(0,5),(3,4),(4,3)]
assert len(set(c for c,s in nodes))==5
tested=0
for pair1,pair2 in product(nodes,repeat=2):
    P=plane(*pair1)
    Qp=plane(*pair2)
    matrices=list(zip(kron(identity,identity),kron(pauli,identity),kron(identity,pauli),
                      kron(P,identity),kron(identity,Qp),kron(pauli,pauli),
                      kron(pauli,Qp),kron(P,pauli),kron(P,Qp)))
    xi,eta=Q(pair1[0],5),Q(pair2[0],5)
    for cfs in coeffs:
        direct=evaluate_direct(cfs,matrices)
        assert direct==25**4*det4(*cfs,xi,eta),(pair1,pair2,cfs)
        tested+=1
assert tested==12375
print('Leibniz determinant = Gram polynomial, exact interpolation nodes',tested,
      '(5 x 5 Pythagorean pairs x 495 simplex points)')
