"""Independent checks on the real one-Majorana block. This is not the full Liouvillian."""
import itertools, sys, numpy as np
print(sys.version.split()[0],np.__version__)
q=2**-.5
def build(bits,eps):
    m=len(bits)
    x,y,a,b,d=np.eye(5*m).reshape(5,m,5*m)
    rows=[]
    A=np.zeros((5*m,5*m))
    def couple(e,r):
        A[:]+=2*(np.outer(e,r)-np.outer(r,e))
    for j in range(m):
        row=x[j]-bits[j]*y[j]/2-(q*x[j+1] if j+1<m else 0)
        rows.append(row)
        couple(a[j],row)
        if j:
            row=y[j]-q*y[j-1]
            rows.append(row)
            couple(b[j],row)
    R=np.array(rows)
    couple(d[0],x[0]-eps*y[0])
    R0=R[:,:2*m]
    ratio=sum(bin*2**(-1-j) for j,bin in enumerate(bits))
    sol=np.linalg.solve(np.vstack([R0,y[0,:2*m]]),np.eye(2*m)[-1])
    assert abs(sol[0]-ratio)<1.e-13
    R=R/np.linalg.norm(R,axis=1)[:,None]
    Z=np.vstack([R,a,b,d])
    D=2*Z.T@Z
    eig=np.linalg.eigvals(A-D)
    rate=-eig.real.max()
    return rate,np.linalg.svd(R0,compute_uv=False)[-1]
k=0
least=1
for m in range(1,8):
    for digits in itertools.product((0,1),repeat=m):
        alpha=sum(b*2**(-j-1) for j,b in enumerate(digits))
        rate,s=build(digits,alpha)
        assert abs(rate)<1e-12
        least=min(s,least)
        k+=1
print("resonant blocks",k,"smallest row singular value",least)
for m in (4,8,16,32):
    digits=[0,1,0,1]*(m//4)
    alpha=sum(b*2**(-j-1) for j,b in enumerate(digits))
    rates=[build(digits,alpha+d)[0]/d**2 for d in [1e-2,1e-3,1e-4]]
    assert min(rates)>0 and max(rates)<10 and abs(rates[-1]-rates[-2])<.02
    print("m",m,"rate/detuning^2",*[round(float(z),7) for z in rates])
