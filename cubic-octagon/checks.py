"""Run with Python 3.13, NumPy, SymPy, Apple Clang and the original A45 verification.zip as argument.
Requires assertions. Run in an environment matching the original binary64 handoffs."""
import os, platform, hashlib, tempfile, zipfile
if not __debug__: raise RuntimeError("Enable assertions")
import subprocess as compiler, sys, glob, math
from fractions import Fraction as F
from pathlib import Path
S=2**92

def inp(rad):
    a=[F(t) for t in '.4087516346815 .5995603251884 .7805692449555 .4343423852822 .9880353506451 .2967582931931'.split()]
    for i,v in enumerate(a):
        x=v*(1+i%2);h=F(rad)*(1+i%2)*[1850,1600,2450,1950,4100,2850][i]/10**6
        def taylor(start):return sum((-1)**j*x**(2*j+start)/math.factorial(2*j+start) for j in range(25))
        c,s=taylor(0),taylor(1)
        t=[c,s,-c,-s]
        for j in range(2):
            yield [*(math.floor(S*t[(j-k)%4]*h**k/math.factorial(k)) for k in range(7)),14+math.ceil(2*S*h**7/math.factorial(7))]
    T=[(1,0),(0,1),(F(3,5),F(4,5)),(F(3,5),-F(4,5)),(F(4,5),F(3,5))]
    for row in [(1,0,1,0)]+[(*t,0,1) for t in T]+[(*t,F(3,5),F(4,5)) for t in T[:4]]:
        yield [math.floor(x*S) for x in row]
def build():
    s=(P/'jet.cpp').read_text().replace('a.e=14','a.e=rd()')
    s=s.replace('int pairs;','int pairs;int deg[N];').replace('lookup[idx[j]]=j;', ' {lookup[idx[j]]=j;for(auto a:idx[j])deg[j]+=a;}')
    s=s.replace('for(int i=0;i<N;i++){\n C x=v[i];','''I tail[8]={};
 for(int j=0;j<N;j++)tail[deg[j]]+=mag(b.v[j].r)+mag(b.v[j].i);
 for(int j=5;j>=0;j--)tail[j]+=tail[j+1];
 for(int i=0;i<N;i++){
 C x=v[i];t.e+=mul(mag(x.r)+mag(x.i),tail[7-deg[i]])+1;''')
    assert "tail[7-deg[i]]" in s and "deg[j]+=a" in s and "a.e=rd()" in s
    Path("model.cpp").write_text(s)
    compiler.check_call("clang++ -O3 -std=c++20 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all model.cpp -o model".split())
import numpy as np,math
from itertools import product
from fractions import Fraction as Q
import sympy as sp
from pathlib import Path
T=[(1,0),(0,1),(Q(3,5),Q(4,5)),(Q(3,5),-Q(4,5)),(Q(4,5),Q(3,5))]
samples=[(1,0,1,0)]+[(*t,0,1) for t in T]+[(*t,Q(3,5),Q(4,5)) for t in T[:4]]
E=[e[::-1] for e in product(range(7),repeat=6) if sum(e)<=6]
def forms(u,v,c,s):
    return [c*c]+[u**(3-j)*v**j*c*s for j in range(4)]+[u**(4-j)*v**j*s*s for j in range(5)]
M=[[Q(x) for x in row] for row in sp.Matrix([forms(*r) for r in samples]).inv().tolist()]
den=math.lcm(*(x.denominator for row in M for x in row))
R=[[int(den*x) for x in row] for row in M]
z=den*2**92
def interpolate(d,off):
    data=[[int(x) for x in (Path(d)/f'joint{j}.txt').read_text().split()] for j in range(10)]
    assert len(E)==924 and all(len(r)==2775 for r in data)
    assert all(y[off]>=0 for y in data)
    noise=[sum(abs(x)*y[off] for x,y in zip(row,data)) for row in R]
    p=[[sum(x*y[i+1+off] for x,y in zip(row,data)) for i in range(924)] for row in R]
    return noise,p
def pos(v,depth=0):
    if min(v)>0:return 1
    if depth>=25 or min(v[0],v[-1])<=0:return 0
    left=[];right=[]
    for j in range(7):
        left.append(v[0]<<(6-j));right.append(v[-1]<<(6-j))
        v=[x+y for x,y in zip(v,v[1:])]
    a=pos(left,depth+1);b=pos(right[::-1],depth+1)
    return a+b if a and b else 0
def test(w,q):
    a=w[0]+q
    if a<=0:return 0
    v=[0]*7
    for j,t in enumerate(w[5:]):
        v[j]+=4*a*t
        v[j+2]+=4*a*t
    for j,t in enumerate((1,3,3,1)):
        v[2*j]+=4*a*q*t
    for i,t in enumerate(w[1:5]):
        for j,r in enumerate(w[1:5]):
            v[i+j]-=t*r
    t=[pos([x*(60//math.comb(6,j))*s**j for j,x in enumerate(v)]) for s in (1,-1)]
    return sum(t) if min(t)>0 else 0
def early(p,deg):
    B=[[sum((-1)**(k-i)*math.comb(j,i)*math.comb(deg-j,k-i) for i in range(k+1))/Q(math.comb(deg,k)) for k in range(deg+1)] for j in range(deg+1)]
    mult=math.lcm(*(v.denominator for row in B for v in row))
    B=np.array([[int(v*mult) for v in row] for row in B],dtype=object)
    a=np.zeros((deg+1,)*6+(10,),dtype=object)
    for m,t in enumerate(E):
        if max(t)<=deg:a[t]=[y[m] for y in p]
    for i in range(6):a=np.tensordot(B,a,axes=(1,5))
    return a.reshape(-1,10).tolist(),mult**6

def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def localize():
    for kind in ('local','zoom'):
        compiler.check_call(['clang++','-O3','-std=c++17','-mcpu=native','-ffp-contract=off',str(P/(kind+'.cpp')),'-o',kind])
    centers=list(map(Q,'.4087516346815 .5995603251884 .7805692449555 .4343423852822 .9880353506451 .2967582931931'.split()))
    widths=[1850,1600,2450,1950,4100,2850]
    for k,gate,r,scale,digest in [(1,'.816630',8,'19','9b76a381ccc538358f5b56a35b371ec578cc8ab108b6475b118e5ff343837846'),
                                  (2,'.816874',16,'2.3','bdac956e4f749da97bfc8d7392f0ba13551d70b1c2366ac07b98d3f575203811')]:
        d=Path('run'+str(k));d.mkdir()
        t=(P/f'box{k}.txt').read_text()
        compiler.run(['../local','4',gate],input=t,cwd=d,check=True,text=True,stdout=compiler.DEVNULL)
        assert sha(d/'local.dat')==digest
        h=compiler.check_output(['../zoom','4',gate,str(r)],cwd=d,text=True).splitlines()[-1]
        x=h.split()
        print(digest,h,flush=True)
        assert x[:3]==['factor',str(r),'active'] and int(x[3])>0 and x[4]=='lo' and x[11]=='hi'
        assert len(t.strip().splitlines())==6
        for j,row in enumerate(t.strip().splitlines()):
            a,b,n=map(int,row.split())
            def f(i):return (a+Q((b-a)*i,n*r))/10**6
            def contains(h,l,u):
                assert max(centers[j]-l,u-centers[j])<=widths[j]*Q(h)/10**6
            if k==2:contains('13',Q(a,10**6),Q(b,10**6))
            contains(scale,f(int(x[j+5])-3),f(int(x[j+12])+3))
def bounds():
    build()
    for scale in ('19','13','2.3'):
        d=Path('model'+scale);d.mkdir()
        compiler.run(['../model'],cwd=d,input=''.join(' '.join(map(str,r))+'\n' for r in inp(scale)),text=True,check=True)
        if scale!='2.3':
            w=[1,Q(1,2),Q(1,5),Q(1,5),Q(1,2),1,Q(33,100),Q(1,4),Q(33,100),1]
            err,p=interpolate(d,1850)
            cost=sum(v*(e+sum(map(abs,row))) for v,e,row in zip(w,err,p))/z
            print('defect',scale,'upper in millionths',math.ceil(cost*10**6),flush=True)
            assert cost<Q('.055' if scale=='19' else '.0281')
        else:
            err,p=interpolate(d,0)
            residual=sum(err)+sum(sum(abs(t) for i,t in enumerate(row) if max(E[i])>3) for row in p)
            w,m=early(p,3)
            q=math.floor(((2*Q('.81686')-1)*z-residual)*m)
            leaves=[test(v,q) for v in w]
            print('joint',scale,len(w),sum(leaves),min(leaves),'residual in trillionths',math.ceil(Q(residual,z)*10**12))
            assert len(w)==4096 and min(leaves)>0
def arithmetic():
    b=Q('.8168765648'); m=14292
    assert m==420*34+12 and 9528==280*34+8
    assert Q('.8143')+Q('.000871')+Q('.001184')+Q('.000310')+Q('.0000001')<Q('.816666')
    assert Q('.816630')+Q('.000031072')<Q('.816666')
    assert Q('.816841')+Q('.000031072')<Q('.8168721')
    assert Q('.816874')+Q('.00000023430')<Q('.81687424')
    for a,d in [('.816666',16*(1-Q('.816666'))),('.8168721',Q('.055')),('.81687424',Q('.0281'))]:
        assert m*(b-Q(a))-d>Q('.00003312')
    assert 2*(b-Q('.81686'))>Q('.00003312')
    print('PASS conditional 9528-vertex witness and gap coefficient .00003312')
if __name__=='__main__':
    path=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('verification.zip')).resolve()
    assert sha(path)=='552e8938d2df42d6cee9349d592632ca02c17b5687d44bc4f7aaa756eac74a4a'
    assert platform.machine()=='arm64' and platform.system()=='Darwin'
    old=Path.cwd()
    with tempfile.TemporaryDirectory() as wd:
        os.chdir(wd)
        try:
            with zipfile.ZipFile(path) as f:
                for filename in f.namelist():
                    if filename.startswith('2026-12-15-r6') and filename.endswith(('.cpp','.hpp','box1.txt','box2.txt')):f.extract(filename)
            P=next(Path('.').glob('*r61*'))
            localize()
            bounds()
            arithmetic()
        finally:os.chdir(old)
