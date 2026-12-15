"""Outward integer interval verification of an open quantum patch in the binary triangle.
Run python3 ball.py (without -O). Pure Python, no external data or libraries.
"""
from math import isqrt
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("assertions must be enabled")
D=10**18

class I:
    """Endpoints in integer multiples of 1/D; two arguments denote raw integers."""
    def __init__(self,a,b=None):
        if b is not None: self.l,self.h=a,b
        elif isinstance(a,I): self.l,self.h=a.l,a.h
        else:
            assert isinstance(a,(int,Q))
            self.l,self.h=(a*D)//1,-((-a*D)//1)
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

class J:
    """An interval value and derivative intervals along one line segment."""
    def __init__(self,x,d=0):
        if isinstance(x,J):self.x,self.d=x.x,x.d
        else:self.x,self.d=I(x),I(d)
    def __neg__(self):return J(-self.x,-self.d)
    def __add__(self,y):
        y=J(y);return J(self.x+y.x,self.d+y.d)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        y=J(y);return J(self.x*y.x,self.x*y.d+self.d*y.x)
    __rmul__=__mul__
    def inv(self):
        v=self.x.inv();return J(v,-self.d*v*v)
    def __truediv__(self,y):return self*J(y).inv()
    def __rtruediv__(self,y):return self.inv()*y
    def sqrt(self):
        z=self.x.sqrt();return J(z,self.d/(2*z))

v=Q(1249,2000);m=v/3;R0=(1-m)/2;H=1-m/R0
rho=Q(1,2000000);eta=Q(1,100000)
L=Q(115,1000);U=Q(1276,10000)
assert rho<(1-v)/8
W=[(1-v)/8+(m if i.bit_count()==1 else 0) for i in range(8)]
sign=lambda i,b: 1-2*((i>>b)&1)
def evaluate(t,p,e):
    w=1-t
    ell=(H+(H*(4*w-3*H)).sqrt())/(2*w)+e
    k=(1-ell*ell).sqrt()
    R=sum(p[1::2]);r=R.sqrt();s=1-r
    assert w.l>0 and s.x.l>0 and ell.x.l>0
    def moment(bits,part=False):
        return sum(sign(i&bits,0)*sign(i&bits,1)*sign(i&bits,2)*x
                   for i,x in enumerate(p) if (not part) or i%2)
    def axis(b):
        u0=moment(b,True)/R; u1=(moment(b)-r*u0)/s
        z=[(u0-t)/(w*k),(u1+t)/(w*k)]
        return z,[(1-a*a).sqrt() for a in z]
    za,xa=axis(4);zb,xb=axis(2)
    def E(i,j):
        return t*((-1)**(i+j))+w*(za[i]*zb[j]-ell*xa[i]*xb[j])
    f=E(0,0)-moment(6,True)/R
    g=R*E(0,0)+r*s*(E(0,1)+E(1,0))+s*s*E(1,1)-moment(6)
    return f,g-Q(9,20)*f

def test(T,first):
    # Gradient wrt all eight entries, then deviation along e.
    dx=box(-rho,rho);de=box(-eta,eta)
    p=[I(a)+dx for a in W]
    grad=[evaluate(T,[J(a,int(i==j)) for j,a in enumerate(p)],J(de))[first].d
          for i in range(8)]
    err=(max(g.h for g in grad)-min(g.l for g in grad))*rho/D
    return I(err).h,evaluate(T,[J(a) for a in p],J(de,1))[first].d
if __name__=='__main__':
    e0,d0=test(box(L,U),0)
    print("f",e0,d0)
    assert d0.l*eta>e0
    for t,sgn in ((L,1),(U,-1)):
        err,d=test(I(t),1)
        q=sgn*evaluate(I(t),[J(a) for a in W],J(0))[1].x
        print('t',t,'base signed g',q,'error bound',err,d)
        assert q.l>err+max(-d.l,d.h)*eta
