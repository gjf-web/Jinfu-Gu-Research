"""Exact six-variable comparison certificate. Python 3 standard library."""
from fractions import Fraction as Q
from math import isqrt
assert __debug__

def upper(v, low, high, c, aligned):
    X,Y,W,D,P,M=v
    root=Q(1+isqrt(int(high*10**8)),10000)
    assert root**2>=high
    cost= -Q('.41')*M*M+Q('.276')*X*X-Q('5.2')*W*W
    cost-=c*(Q('.99')*X*X+Q('.99')*Y*Y-2*(Q('1.004')-Q('.9')*low)*X*Y)
    cost+=Q('2.3')*high*D*D+(0 if aligned else Q('5.6'))*D*P-60*P*P
    cost+=Q('1.25')*root*M*W+Q('1.2')*P*W
    cost+=(Q('.54')*high*D+Q('.81')*P)*(X+Y)
    cost+=M*(Q('.49')*root*Y+Q('.43')*high*D+Q('.64')*P)
    cost+=Q('.02')*high*D*D+Q('.09')*D*P+Q('.2')*P*P+Q('.03')*high*D*Y+Q('.04')*P*Y
    cost-=Q('1.99')*(Q('1.13')*D-(Q('1.9') if aligned else 0)*P-Q('.19')*(X+Y))**2
    cost+=sum(t*t for t in v)/100
    return cost+Q('.29')*(M*M-Q('1.40')**2*X*X)
def pivots(form):
    e=[[Q(int(j==i)) for j in range(6)] for i in range(6)]
    f=[form(x) for x in e]
    A=[[(f[i]+f[j]-form([a+b for a,b in zip(x,y)]))/2 for j,y in enumerate(e)] for i,x in enumerate(e)]
    while A:
        p=A[0][0]
        yield p
        A=[[A[i][j]-A[i][0]*A[0][j]/p for j in range(1,len(A))] for i in range(1,len(A))]

for align in (False, True):
    for c in [Q('.9'),Q('2.35')]:
        tests=[list(pivots(lambda v:upper(v,Q(i,100),Q(i+1,100),c,align))) for i in range(10)]
        minima=list(map(min,zip(*tests)))
        print("aligned",align,"c",float(c),"lower bounds floor 1e-6",[int(z*10**6) for z in minima])
        assert all(z>Q(1,20) for z in minima)

# Rational scalar comparisons for the low-Kerr uniqueness form.
# Initial localization, sphere multipliers and H_p are analytic inputs
# together with the separate moving-center interval certificate.
def scalars():
    g=Q('.1'); sg=Q('.317'); eta=Q('.9'); tau=Q('.853')
    p=Q('.3304'); ph=Q(1,3)
    A=Q('.816'); Ah=Q('.819'); k=Q('.816'); kh=Q('.834')
    l=Q('.961'); z=Q('.578')
    assert sg**2>g and tau**2<eta**3 and Q('.948')**2<eta
    assert A*A<1-ph and Ah**2>1-p and k*k<1-ph and kh**2>1-p*l*l
    assert z*z>ph and l<1-g*Q('.384')
    U,V=Q('.096'),Q('.127')
    s=Q('.999')
    assert Q('.94')**2*Q('.018')<V*V
    assert 1-U*U*g>s*s and 1-(Q('.03')*g)**2>s*s
    assert Q('.018')+3*U*U<Q('.214')**2
    assert Q('4.473')**2>20
    assert z+kh*Q('4.473')*sg*U+kh/s*U*Q('.214')<Q('.712')
    R,W=Q('.226'),Q('.52')
    assert Q('.712')*sg<R and 3*eta*g+Q('.00001')<W*W
    ib,im,iy=Q('.168'),Q('.104'),Q('.006')
    assert z*R/(A*l)<ib and ib/(Q('1.99')*k)<im
    assert (im*g*g+U*V*sg)/(tau*s)<iy and Q('.06')/k<Q('.074')
    assert tau-Q('.074')*g>U*V*g
    du,dy=Q('.097'),Q('.128')
    assert U/s<du and (V*V+iy*iy)/(1-g*(V*V+iy*iy))<dy*dy
    assert eta**3*(1+eta+eta**2)*(1-g*du**2)>Q('1.4')**2
    assert du**2<eta**2
    assert eta**(-3)+Q('.28')*du**2*g/Q('1.4')**2<Q('1.18')**2
    assert max(dy+U,du+V)<Q('.225')
    assert 4*Q('.027')/81<Q('.001334')
    Z=Q('.93')
    assert Q('.03')**2/(1+s)<Q('.00046')
    assert Q('1.5')*kh+Q('.06')<Q('1.32')
    assert 3+Q('.018')*g+g*Q('1.32')**2<Q('3.18')
    assert (ph*Q('3.18')/(1+Z)+Q('.00046')*g)**2/(s*Z)<Q('.35')
    # Retain .001g E(delta u) in addition to the matrix gap.
    assert (p*p-Q('.001'))/Q('.001334')-1/p-Q('.35')/p**3>65
    blo,bhi,br=Q('1.4'),Q('2.8'),Q('1.39')
    assert blo*k*tau>Q('.9') and bhi*kh<Q('2.35')
    assert blo**2-(ib*g)**2*g>br**2
    assert Q('.99')-1/(Q('1.732')*s)>Q('.41') and Q('1.732')**2<3
    assert (z*g*g*Q('.712')+3*eta*g+Q('.00001'))/s<Q('.276')
    kl,kp=Q('.41'),Q('.614')
    assert ph/k<kl and 1/(2*k)<kp and ph-p<Q('.003')
    assert kl*Q('.10')/k<Q('.10') and kp*Q('.003')/k<Q('.004')
    assert Q('.003')/s<Q('.0031')
    assert (1+1/s)*Q('.0031')**2/p<Q('.001')
    assert (eta+Q('.948')*Z)/ph-Q('.31')*g-Q('.001')>Q('5.2')
    assert (1+1/s)*Q('.06')/p**2<Q('1.2') and 2*W*Q('1.18')<Q('1.25')
    assert ib*im*g**3/br<Q('.001')
    mf=tau-Q('.075')*g
    assert p*mf/kh**3>Q('.47') and mf*l/kh>1/(2*A)
    assert (1+Q('.001')*g)*(1+ph/(2*k**2))/k-1/(2*Ah)<Q('.96')
    assert ph*Q('.768')/((A+k)*k)<Q('.193')
    assert (Q('1.575')+Q('1.152')+3*Q('.193'))/(4*A**3)<Q('1.7')
    assert 3+Q('.018')*g<Q('1.733')**2
    assert 1+Q('1.733')/l-br*Q('.47')<Q('2.3')
    assert 2*bhi*Q('.96')<Q('5.6') and bhi*Q('1.7')<5
    bm=bhi*Q('.225')+ib*g
    assert 2*kl*bm<Q('.54') and 2*kp*bm<Q('.81')
    assert A+p*l*(tau-Q('.074')*g)/kh>Q('1.13')
    assert -Q('.384')*(Ah+2*ph/(A+k))+Q('1.45')*k>0
    assert Q('1.5')*kh+kh*Q('.074')<Q('1.32')
    assert (Q('.768')/A+Q('1.32'))/(2*k*k)<Q('1.9')
    assert kh*Q('.225')<Q('.19')
    assert ph/k**2<Q('.72')**2 and 1/(4*p*k**2)<Q('1.08')**2
    cf=2*R*Q('1.18')
    assert cf*kh<Q('.49') and cf*Q('.72')<Q('.43') and cf*Q('1.08')<Q('.64')
    assert 1/(64*p**3)<Q('.67')**2 and 1/(4*p)<Q('.88')**2
    assert 1/(8*k**3)<Q('.24') and 1/k+ph/(2*k**3)<Q('1.54')
    assert ph/(2*k**3)<Q('.31')
    assert (R+z*sg)/k<Q('.51') and g*g+g*Q('.214')**2<Q('.122')**2
    assert 2*R*Q('.51')*g*Q('.31')<Q('.02')
    assert 2*R*(sg*g*Q('.88')+Q('.51')*g*Q('1.54'))<Q('.09')
    assert 2*R*(sg*Q('.67')+Q('.51')*Q('.24'))<Q('.2')
    assert 2*R*Q('.122')*kl<Q('.03') and 2*R*Q('.122')*kp<Q('.04')
    print("Low-Kerr scalar comparisons passed.")

scalars()
