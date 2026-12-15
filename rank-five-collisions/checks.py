"""Same-state block threshold. Adapted from Jinfu Gu's rank-five
Born--Mellin exact algebra certificate (prior author research package).
Only rows 1..8 enter elimination. Rows 9 and 10 test the projection error.

Self-contained: Python 3 + SymPy, no cache or external data required.
Recomputes the weighted jets through degree 21, two nonsymmetric critical
shapes, and the unified two-point symmetric chart. These finite algebraic
identities support the accompanying analytic proof; this script alone does
not prove chart coverage, uniform remainders, or a spectral inverse exponent.
"""
import sympy as S

s,v,x,y,w,k=S.symbols('s v x y w k')
def moment(i):
    return S.rf(5,i)**2/S.rf(10,2*i)
def beta_image(i):
    return S.prod((5+j)*(6+j)-v for j in range(i))/S.rf(11,2*i)
BB=S.Matrix(11,11,lambda i,j:beta_image(j).expand().coeff(v,i))
for degree in (7,8):
    GG=S.Matrix(degree+1,11,lambda i,j:moment(i+j))
    proj=BB[:degree+1,:degree+1]*GG[:,:degree+1].inv()*GG*BB.inv()
    assert proj[:,:degree+1]==S.eye(degree+1)
    assert list(proj[0,:])==[1]+[0]*10
    print("Moment projection",degree,"verified. First omitted column",list(proj[:,degree+1]))
variables=(x,y,w,k);weights=(2,3,4,5);N=21
h=[S.Integer(1),S.Integer(0)]
for i in range(2,N+1):
    h.append(S.expand(sum(p*h[i-j] for j,p in zip(weights,variables) if i>=j)))
fall=[S.prod(s-j for j in range(i))/S.rf(5,i) for i in range(N+1)]
jet=[]
for i in range(N+1):
    poly=S.Poly(0,v)
    for j in range((i+2)//2):
        l=i-j
        q=fall[j]*fall[l].subs(s,1-s)
        if j!=l:q+=fall[l]*fall[j].subs(s,1-s)
        poly+=S.Poly(S.rem(S.expand(q),s*s-s-v,s),v)*h[j]*h[l]
    jet.append(poly.as_expr().expand())

def C(j,i):return jet[2*j+i].coeff(v,j)
def D(p,a):return S.expand(sum(S.diff(p,z)*b for z,b in zip(variables,a)))

P=[C(j,0) for j in range(1,10)]
B=[C(j,1) for j in range(1,10)]
expected_P=[
 x/15,
 (15*w+29*x*x)/12600,
 (35*w*x+28*x**3-5*y*y)/529200,
 (-600*k*y+635*w*w+2642*w*x*x+1251*x**4-724*x*y*y)/1397088000,
 (-625*k*k-3100*k*x*y+3390*w*w*x+5859*w*x**3-315*w*y*y+1923*x**5-2203*x*x*y*y)/163459296000,
]
assert all(S.expand(a-b)==0 for a,b in zip(P,expected_P))
print('SymPy',S.__version__,'; weighted jets through degree 21 and P1..P5 verified.',flush=True)

# General first odd response: solve four velocities, then classify shapes.
J4=S.Matrix(P[:4]).jacobian(variables)
assert S.factor(J4.det())==-y*y/S.Integer(1552611836160000)
velocity=(J4.inv()*(-S.Matrix(B[:4]))).applyfunc(S.factor)
res=[S.factor(D(P[j],velocity)+B[j]) for j in range(4,9)]
K,W,Y=S.symbols('K W Y')
shape=[]
for q in res:
    numerator=S.fraction(q)[0]
    py=S.Poly(S.expand(numerator.subs({x:1,k:K*y,w:W})/y**3),y)
    assert all(m[0]%2==0 for m,c in py.terms())
    p=S.expand(sum(c*Y**(m[0]//2) for m,c in py.terms()))
    shape.append(S.Poly(p,K,W,Y).primitive()[1].as_expr())
yc=S.diff(shape[0],Y); yexpr=-shape[0].subs(Y,0)/yc
assert S.expand(yc-2970*(10925*K+3694))==0
red=[S.Poly(S.resultant(shape[0],p,Y),K,W).primitive()[1].as_expr() for p in shape[1:]]
gb=S.groebner(red[:3],W,K,order='grevlex').fglm('lex')
expected_elim=(35*K+4)**2*(925*K+44)*(1075*K+416)*(10925*K+3694)**2
assert S.Poly(gb.polys[-1].as_expr(),K).monic()==S.Poly(expected_elim,K).monic()
expected_relation=(10925*K+3694)**2*(18758884375*K**3+13060509000*K**2+2839715760*K-1263211200*W-20159488)
assert S.Poly(gb.polys[-2].as_expr(),W,K).monic()==S.Poly(expected_relation,W,K).monic()
exceptional=-S.Rational(3694,10925)
assert list(S.groebner([p.subs(K,exceptional) for p in shape[:4]],W,Y,order='lex'))==[1]
expected_shapes=[
 (-S.Rational(4,35),-S.Rational(4,25),S.Integer(0)),
 (-S.Rational(44,925),-S.Rational(692,6845),S.Rational(7056,253265)),
 (-S.Rational(416,1075),-S.Rational(1832,9245),S.Rational(1764,397535)),
]
for kv,wv,yv in expected_shapes:
    assert S.factor(yexpr.subs({K:kv,W:wv}))==yv
    assert all(S.expand(p.subs({K:kv,W:wv,Y:yv}))==0 for p in shape)
assert S.factor((S.diff(P[2],w)*S.Rational(5,6)*k+B[2]).subs(y,0))==-k*x/49896
print('Nonsymmetric leading-shape elimination and excluded divisor verified.',flush=True)

# The two nonzero-odd physical shapes and their analytic-IFT algebra.
z=S.symbols('z');avel=S.symbols('a1:5');b2=S.symbols('b2_1:5');b3=S.symbols('b3_1:5')
cases=[
 ((185,420,-3460,-3696),(-11,-6,-1,4,14),(90,5695,93120,558140),
  -S.Rational(509156494140625,3380775457937669141445574262784),S.Rational(568179931640625,3929116152962)),
 ((215,210,-9160,-17472),(-12,-7,-2,8,13),(45,27595,41340,-537340),
  -S.Rational(1562161865234375,157359730405826054583648547504128),S.Rational(1809559070068359375,1043223831698048)),
]
for base,roots,vel_expected,det_expected,c8_expected in cases:
    point=dict(zip(variables,base));vel=velocity.subs(point)
    assert list(vel)==list(vel_expected)
    assert S.expand(S.prod(z-root for root in roots)-(z**5-base[0]*z**3-base[1]*z**2-base[2]*z-base[3]))==0
    assert all(S.factor((D(P[j],vel)+B[j]).subs(point))==0 for j in range(9))
    equations=S.Matrix([D(P[j],avel)+B[j] for j in range(7)])
    JJ=equations.jacobian([y,w,k,*avel]).subs(point).subs(dict(zip(avel,vel)))
    assert S.factor(JJ.det())==det_expected
    third=[]
    for j in range(1,9):
        p0,p1,p2,p3=[C(j,i) for i in range(4)]
        q=D(p0,b3)+D(D(p0,vel),b2)+D(D(D(p0,vel),vel),vel)/6
        q+=D(p1,b2)+D(D(p1,vel),vel)/2+D(p2,vel)+p3
        third.append(S.expand(q.subs(point)))
    sol=S.solve([b2[0],*third[:7]],b2+b3)
    assert len(sol)==8
    assert S.factor(third[7].subs(sol))==c8_expected
    print('Physical roots',roots,'; IFT determinant',det_expected,'; C8 coefficient',c8_expected,flush=True)

# Direct unified midpoint/secant chart; no Jacobian/secant coordinate mixing.
# x±=t²±t³ eps a, w±=t4 W±t5 eps b,
# y±=t4 m±t³ eps, k±=t6 n±t5 eps r, h=t², E=eps².
hh,m,n,WW,a,b,r=S.symbols('hh m n WW a b r')
U=(a,b,r,m,n);allvars=U+(WW,)
point={a:S.Rational(3,14),b:S.Rational(8,7),r:-S.Rational(4,35),m:S.Rational(7,25),n:-S.Rational(4,125),WW:-S.Rational(4,25)}
sub={x:hh,y:hh**2*m,w:hh**2*WW,k:hh**3*n}
Q=[S.expand(sum(jet)).coeff(v,j) for j in range(1,11)]
def op(q):return a*S.diff(q,x)+S.diff(q,y)+hh*b*S.diff(q,w)+hh*r*S.diff(q,k)
F0=[];F1=[];F2=[];FE=[]
for j,q in enumerate(Q,1):
    body=S.Poly(S.expand(op(q).subs(sub,simultaneous=True)),hh)
    assert all(body.nth(i)==0 for i in range(j-1))
    F0.append(body.nth(j-1));F1.append(body.nth(j));F2.append(body.nth(j+1))
    if j>=4:
        third=S.Poly(S.expand(op(op(op(q))).subs(sub,simultaneous=True)/6),hh)
        assert all(third.nth(i)==0 for i in range(j-4))
        FE.append(third.nth(j-4))
    else:FE.append(S.Integer(0))
F0,F1,F2,FE=map(S.Matrix,(F0,F1,F2,FE))
assert F0.subs(point)==S.zeros(10,1)
# The symmetric leading equations have only the stated critical point.
first3=S.solve(list(F0[:3,0]),(a,b,r))
assert S.expand(first3[a]-S.Rational(3,14))==0
assert S.expand(first3[b]-(-4*WW/S.Integer(7)-11*m/S.Integer(14)+S.Rational(89,70)))==0
assert S.expand(first3[r]-(-24*WW/S.Integer(35)-33*m/S.Integer(35)+S.Rational(1,25)))==0
left=[S.factor(p.subs(first3)) for p in F0[3:8,0]]
n_expr=S.solve(left[0],n)[0]
critical_gb=S.groebner([S.fraction(S.factor(p.subs(n,n_expr)))[0] for p in left[1:]],m,WW,order='lex')
assert len(critical_gb.polys)==2
assert S.expand(critical_gb.polys[0].as_expr()-(15*WW+5*m+1))==0
assert S.expand(critical_gb.polys[1].as_expr()-(25*WW+4)**2)==0
assert n_expr.subs({m:S.Rational(7,25),WW:-S.Rational(4,25)})==-S.Rational(4,125)
J=F0[:5,0].jacobian(U).subs(point)
assert S.factor(J.det())==S.Rational(1,21384059472868764672000000)
uz=J.inv()*(-F0[:5,0].diff(WW).subs(point));uh=J.inv()*(-F1[:5,0].subs(point));ue=J.inv()*(-FE[:5,0].subs(point))
assert list(uz)==[0,S.Rational(25,14),S.Rational(15,7),-3,S.Rational(9,5)]
Z=[*uz,S.Integer(1)];H=[*uh,S.Integer(0)]
def der(p,V):return sum(S.diff(p,q)*vv for q,vv in zip(allvars,V))
assert der(F0[8],Z).subs(point)==0 and der(F0[8],H).subs(point)+F1[8].subs(point)==0
print("Rows 9,10 vanish at the symmetric point and the two first derivatives of row 9 along the branch vanish.")
def der2(p,V,T):return sum(S.diff(p,q,ss)*vv*tt for q,vv in zip(allvars,V) for ss,tt in zip(allvars,T))
cbase=S.Matrix([der2(p,Z,Z).subs(point)/2 for p in F0])
ebase=S.Matrix([(der(p,Z)+der2(q,Z,H)).subs(point) for p,q in zip(F1,F0)])
fbase=S.Matrix([(p+der(q,H)+der2(ss,H,H)/2).subs(point) for p,q,ss in zip(F2,F1,F0)])
uzz=J.inv()*(-cbase[:5,0]);uhz=J.inv()*(-ebase[:5,0]);uhh=J.inv()*(-fbase[:5,0])
cs=[];ds=[];es=[];fs=[]
for i in range(5,8):
    grad=S.Matrix([F0[i]]).jacobian(U).subs(point)
    assert S.factor(F1[i].subs(point)+(grad*uh)[0])==0
    assert S.factor(F0[i].diff(WW).subs(point)+(grad*uz)[0])==0
    cs.append(S.factor(cbase[i]+(grad*uzz)[0]))
    es.append(S.factor(ebase[i]+(grad*uhz)[0]))
    fs.append(S.factor(fbase[i]+(grad*uhh)[0]))
    ds.append(S.factor(FE[i].subs(point)+(grad*ue)[0]))
expected_c=[S.Rational(331,4754849299200),S.Rational(859,379436974076160),S.Rational(35291,1001713611561062400)]
expected_d=[-S.Rational(269,346707761400000),-S.Rational(1697,77468382207216000),-S.Rational(148033,511291322567625600000)]
expected_e=[S.Rational(4637,742945203000000),S.Rational(1,5455192050000),S.Rational(410857,156517751806416000000)]
expected_f=[-S.Rational(6391551263,7149144996118125000000),-S.Rational(48782959,1766259351982125000000),-S.Rational(752874682331,1823203553490028710000000000)]
assert (cs,ds,es,fs)==(expected_c,expected_d,expected_e,expected_f)
assert S.factor(cs[0]*ds[1]-cs[1]*ds[0])==S.Rational(12923,55810679219414961633792000000)
print('Unified five-variable IFT and all three quadratic response jets verified.',flush=True)

uu,V=S.symbols('uu V')
P6=41804653515625*uu**2+3748121877500*uu-465931537500*V-536890306092
P7=2351176953125*uu**2+190380190000*uu-22750406250*V-28684379892
P8=37768772838671875*uu**2+2814100311522500*uu-310386342337500*V-442690313210628
denoms=[600528179673922500000000,1038560498965489500000000,1072043689452136881480000000000]
for c,dd,e,f,p,den in zip(cs,ds,es,fs,[P6,P7,P8],denoms):
    assert S.expand(c*uu**2+dd*V+e*uu+f-p/den)==0
assert S.expand(447097*P6-18631932*P7+665*P8)==79200*(115663029625*V+180708864)
assert list(S.groebner([P6,P7,P8],uu,V,order='lex'))==[1]
print('Positive identity: 447097 P6 - 18631932 P7 + 665 P8',flush=True)
print(' = 79200 (115663029625 V + 180708864).',flush=True)
print('All exact assertions passed. Analytic proof obligations are separate.',flush=True)
