"""Finite checks of edge signs, delayed switching, and exact terminal correction."""
import sys
import numpy as np
import scipy
from scipy.linalg import expm

print("Python", sys.version.split()[0], "numpy", np.__version__, "scipy", scipy.__version__)
rng = np.random.default_rng(20261215)
print("seed", 20261215)
worst = np.zeros(4)
samples = 0
for m in (8, 16, 64):
    for delta in (.45, .08, 1.2):
        h = 2
        r = np.arange(m)
        speed = 2*np.sqrt(1+r)
        # Take saturated interior resources. Opposite rotations are permitted.
        a = rng.uniform(.05, .95, m+1)
        beta, alpha = 1-a[:-1], a[1:]
        d = np.sqrt(alpha*beta)*rng.choice([-1, 1], m)
        skew = np.diag(speed*d, 1)-np.diag(speed*d, -1)
        left = -np.sqrt(r)-.75*delta
        right = left+.25*delta
        v0 = np.abs(rng.normal(size=m+1))
        v0[-1] = 0
        v0 *= 1.e-6/np.linalg.norm(v0)
        v0[-1] = np.sqrt(1-1.e-12)
        w0 = np.eye(m+1)[-1]
        error = np.linalg.norm(v0-w0)
        reserve = (8+8/delta)*error
        knots = np.unique(np.r_[left[h:], right[h:]])
        for s in .5*(knots[:-1]+knots[1:]):
            v,w = (expm((s+np.sqrt(m)+delta)*skew) @ np.column_stack((v0,w0))).T
            c = np.clip(4*(s-left)/delta,0,1)*(r>=h)
            dc = (4/delta)*((c>0)&(c<1))
            x,y = v*v, w*w
            X,Y = np.cumsum(x)[:-1], np.cumsum(y)[:-1]
            prob = np.diff(np.r_[0, c*X+(1-c)*Y, 1])
            corr = dc*(X-Y)/(2*speed)
            A = alpha*(c*x[1:]+(1-c)*y[1:])+abs(corr)
            B = beta*(c*x[:-1]+(1-c)*y[:-1])+abs(corr)
            Z = d*(c*v[:-1]*v[1:]+(1-c)*w[:-1]*w[1:])+corr
            waiting = np.zeros(m+1)
            waiting[h] = s>=left[h]
            waiting[h+1:m] = (s>=left[h+1:])&(s<=right[h:-1])
            waiting[m] = s<=right[m-1]
            demand = np.r_[0,A]+np.r_[B,0]
            derivative = lambda z: np.cumsum(2*z*(skew@z))[:-1]
            current = c*derivative(v)+(1-c)*derivative(w)+dc*(X-Y)
            worst = np.maximum(worst,[abs(np.linalg.norm(v-w)-error),
                                       (Z*Z-A*B).max(),
                                       (demand-prob-reserve*waiting).max(),
                                       abs(current-2*speed*Z).max()])
            samples += 1
print("seam samples", samples, "max isometry, PSD, node, flux errors",worst)
assert worst.max()<1.e-12

tailerr=0
for m in (8,32,128):
    for u in (0.,.2,.8,.997):
        h=2
        target=(1-u)*u**np.arange(m+1)
        G=target.copy()
        G[-1]=u**m
        z=G.copy()
        z[h]+=1.e-3
        z/=1.001
        # Hold the lower block exact apart from the added reserve at h.
        weight=G[:h+1].sum()/z[:h+1].sum()
        deficit=G[h+1:]-weight*z[h+1:]
        assert deficit.min()>=0 and abs(deficit.sum()+weight-1)<1.e-14
        g=G.copy()
        for r in range(m,0,-1):
            amount=(1-u**r)*u**(m+1)/(1-u**(m+1))
            assert amount<=g[r]+1.e-14
            g[r]-=amount
            g[r-1]+=amount
        tailerr=max(tailerr,abs(g-target/(1-u**(m+1))).max())
for eps in (1.e-2,1.e-6,1.e-15):
    for j in range(1,19):
        z=np.zeros(j+1)
        z[0]=1
        angle=np.arcsin(eps**(.5/j))
        for i in range(j):
            z[i:i+2]=z[i]*np.array([np.cos(angle),np.sin(angle)])
        for i in range(j-1,0,-1):
            assert np.arctan2(z[i],z[i-1])<=angle+1.e-14
            z[i-1:i+1]=np.linalg.norm(z[i-1:i+1]),0
        tailerr=max(tailerr,abs(z[0]**2-1+eps),abs(z[j]**2-eps))
print("12 tails and 54 vertex packets, maximum error",float(tailerr))
assert tailerr<1.e-12
