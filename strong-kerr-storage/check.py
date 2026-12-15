"""High precision finite Fock check. Python 3 with mpmath 1.3.0."""
import mpmath as mp
import sys
print(sys.version, mp.__version__)
mp.mp.dps = 90
m=mp.mpf
root=mp.findroot(lambda r: mp.sqrt(3)*mp.sin(r)-r,1.7)
slope=(mp.sqrt(3)*mp.cos(root)-1)/root
k0=lambda j: abs(mp.sinc(j*root/2))
A=4-6*k0(5)**2
B=mp.sqrt(m(40)/9)*k0(3)**3
alpha=B/A
print('r*, A, B, alpha, correction')
for a in [root,A,B,alpha, B**2/A/(-2*slope)]: print(mp.nstr(a,24))
def test(g, finite=False):
    eta=1-g
    chi=-mp.log(eta)
    t=mp.sqrt(eta)
    p0=m(1)/3
    def k(j,r):
        return chi*(1-eta*mp.exp(-1j*j*r))/(g*(chi+1j*j*r))
    def F(l,r):
        z=l*mp.sqrt(p0)
        w=mp.sqrt(1-z*z)
        leak=z*mp.sqrt(1-p0)-t**3*w*mp.sqrt(p0)
        Z=mp.sqrt(1-leak**2-p0*(1-eta**3))
        return g*l*l+2*g*l*mp.sqrt(3)*eta*abs(k(2,r))-leak**2/p0-2*t*(1-Z)/p0-3*eta*g*g-g**3*z*z
    l,r=mp.findroot((F, lambda l,r: mp.diff(lambda q:F(q,r),l)),(1-g/3,root-3*g))
    def margin(u):
        p=m(1)/(3+3*u*u)
        z=l*mp.sqrt(p)
        w=mp.sqrt(1-z*z)
        x={0:mp.sqrt(1-p),3:mp.sqrt(p*(1-u*u)),6:mp.sqrt(p)*u*mp.exp(-3j*mp.arg(k(3,r)))}
        norm=lambda d: mp.sqrt(mp.fsum(abs(a)**2 for a in d.values()))
        tail={i:x[i]*t**i for i in [3,6]}
        h={i-1:x[i]*mp.sqrt(i)*t**(i-1)*k(i-1,r) for i in [3,6]}
        # Recovery output environment labels e, q, f (tail), hperp and four.
        U={0:{0:{'e':w},1:{'q':z}},1:{0:{},1:{'e':1}},4:{0:{'four':1},1:{}}}
        for i,j,sgn in [(3,6,-1),(6,3,1)]:
            v=mp.conj(tail[i])/norm(tail)
            U[i]={0:{'e':z*v,'f':sgn*tail[j]/norm(tail)},1:{'q':-w*v}}
            U[i-1]={0:{'q':mp.conj(h[i-1])/norm(h),'hperp':sgn*h[j-1]/norm(h)},1:{}}
        for i in U:
            for j in U:
                assert abs(sum(mp.conj(a)*U[j][b].get(e,0) for b in (0,1) for e,a in U[i][b].items())-int(i==j))<m('1e-77')
        # Entanglement fidelity from sums of squared traces before averaging.
        J=0
        for loss in range(7):
            terms=[]
            for b,word in enumerate([x,{1:1}]):
                for i,xi in word.items():
                    if i<loss: continue
                    for e,v in U[i-loss][b].items():
                        terms.append((i,e,v*xi*mp.sqrt(mp.binomial(i,loss)*g**loss*eta**(i-loss))))
            J+=mp.fsum(mp.conj(a)*b*k(j-i,r)**loss for i,e,a in terms for j,f,b in terms if e==f)
        assert abs(J.imag)<m('1e-77')
        return (J.real-(1+t)**2)/p
    if finite:
        l,r=m('.96463'),m('1.04813726')
        gain=margin(m('.00559944'))
        print('finite-loss witness from Kraus traces',mp.nstr(gain,24))
        assert m('6.32643703123881e-10')<gain<m('6.32643703123888e-10')
        return
    assert abs(margin(0))<m('1e-77')
    ratio=margin(alpha*g*g)/(g**5*B**2/A)
    twice=margin(2*alpha*g*g)/(g**5*B**2/A)
    print(*(mp.nstr(x,16) for x in (g,r,l,ratio,twice)))
    assert abs(ratio-1)<100*g and abs(twice)<250*g
print('loss r3 lambda gain/prediction double-amplitude-gain/prediction')
for i in range(2,10): test(m(10)**(-i))
test(m('.2'),True)
