"""Axisymmetric jet, streamfunction finite volumes. SI units."""
from pathlib import Path
import sys,csv
import numpy as np
from scipy.linalg import solve_banded
sys.path.append(str(Path(__file__).resolve().parent.parent/'Simulation'))
from position import head,rho,R
def march(q,u,nu,xend,steps):
    # q = integral u*r dr. No momentum flux at either edge.
    dq=q[1]-q[0]
    dt=xend/steps
    w=u.copy()
    for _ in range(steps):
        r2=np.cumsum(2*dq/np.maximum(w,1e-12))
        face=nu*r2[:-1]*(w[:-1]+w[1:])*.5*dt/dq**2
        diag=1+np.r_[0,face]+np.r_[face,0]
        w=solve_banded((1,1),[np.r_[0,-face],diag,np.r_[-face,0]],w)
    assert abs(w.sum()/u.sum()-1)<1e-7 and w.min()>=0
    r=np.sqrt(np.cumsum(2*dq/np.maximum(w,1e-12))-dq/np.maximum(w,1e-12))
    return r,w
def solve(shape,nu,N=1200,steps=400):
    # Start with the previous study's two smooth profiles at the fan plane.
    r=np.linspace(0,1,40001)
    h=(r/R)**2
    p=int(shape=='ring')
    u=4.5*np.sqrt((2 if p else 2/np.sqrt(np.pi))*h**p*np.exp(-h*h))
    flux=r*u
    psi=np.r_[0,np.cumsum((flux[1:]+flux[:-1])*.5*r[1])]
    q=(np.arange(N)+.5)*.22/N
    start=np.interp(q,psi,u,right=0)
    err=abs(2*start.sum()*.22/N/(R*4.5)**2-1)
    assert err<.002
    return march(q,start,nu,.555,steps)
def flow(r,u,shift,eta=.5,drift=0):
    t=(np.arange(100)+.5)/100-.5
    a=np.hypot(.2105-(shift+drift)/1000+.14*t[:,None],.0491+.17*t)
    vel=np.interp(a,r,u)
    pressure=eta*rho*np.mean(vel**2)/2
    supply=.0238*vel.mean()
    lo,hi=0,supply
    for _ in range(45):
        trial=(lo+hi)/2
        need,total=head(trial,500,shift)
        if need>pressure or total>supply:hi=trial
        else:lo=trial
    return vel.mean(),pressure,lo*1000
def check(N):
    # Exact constant-viscosity Schlichting jet in streamfunction space
    nu=.015
    q=(np.arange(N)+.5)*.22/N
    def exact(x):return 2/x*np.maximum(1-q/(4*nu*x),0)**2
    r,w=march(q,exact(1),nu,.555,N//3)
    return np.sum(abs(w-exact(1.555)))/exact(1.555).sum()
if __name__=='__main__':
    for n in (600,1200,2400):print(n,check(n))
    for shape in ('broad','ring'):
        for nu in (.003,.01,.025):
            for n in (600,1200,2400):
                r,u=solve(shape,nu,n,n//3)
                print(shape,nu,n,[round(flow(r,u,s)[2],3) for s in (40,60)],round(r[u.argmax()],3))
