"""Run with Python 3 and numpy. SI internally. No measurements or CFD."""
import csv, math as m, itertools
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
rho=1.15
R=.185
gaps=[50,150,250,350,400,450,500,550,600,650]
shifts=[0,20,40,60]
# Uniform momentum-equivalent disk speed, spread slope, effective pressure recovery, radial shape
reference=(4.5,.12,.5,'broad')
cases=list(itertools.product([3,4.5,6],[.06,.12,.18],[.25,.5,.75],['broad','ring']))
def sample(g,s,k,shape,n=80):
    # CAD X,Z of mouth relative to the centre of the 185 mm ring.
    t=(np.arange(n)+.5)/n-.5
    x=.2105-s/1000+.140*t
    z=.0491+.170*t
    width=R+k*(g+55)/1000
    r2=(x[:,None]**2+z[None,:]**2)/width**2
    # Squared speed relative to disk speed. Integral over plane equals pi R².
    power=0 if shape=='broad' else 1
    u2=(R/width)**2*2/m.gamma((power+1)/2)*r2**power*np.exp(-r2**2)
    return np.sqrt(u2).mean(),u2.mean()
def head(q,g,s):
    # Reproduce Experiment 1, adding Darcy friction for extra path only.
    duct=.12*.13
    dh=2*duct/.25
    a=m.radians(20)
    free=.148*.131-3*.118*(.044*m.sin(a)+.002*m.cos(a))
    b=m.radians(35)
    vent=.096*(.096-4*(.023*m.cos(b)+.002*m.sin(b)))
    extra=m.hypot(.282+s/1000,.253)-m.hypot(.282,.253)
    up=.5*rho*(.5/.0238**2+1/free**2+(1+.03*extra/dh)/duct**2)
    area=.24*.14
    loss=12*1.9e-5*.12/(area*(.14/21)**2)
    down=.5*rho*((1+.03*(g-50)/1000/dh)/duct**2+1/area**2+1/(m.pi*.072**2)**2)
    tee=loss*q+down*q*q
    total=q+.6*vent*m.sqrt(2*tee/rho)
    return tee+up*total**2,total
def model(g,s,case,n=80):
    u,k,eta,shape=case
    mean,square=sample(g,s,k,shape,n)
    available=.5*rho*eta*square*u*u
    supply=.0238*mean*u
    lo,hi=0.,supply
    for _ in range(42):
        q=(lo+hi)/2
        required,total=head(q,g,s)
        if required>available or total>supply:hi=q
        else:lo=q
    p,f=head(.020,g,s)
    speed=max(m.sqrt(2*p/(rho*eta*square)),f/(.0238*mean))
    assert total<=supply+1e-9 and required<=available+1e-7
    assert (speed<=u)==(q>=.020)
    return [g,s,u,k,eta,shape,available,1000*q,1000*total,1000*supply,speed]
def save(name,labels,rows):
    with (out/name).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(labels.split())
        for row in rows:w.writerow([round(x,5) if isinstance(x,float) else x for x in row])
if __name__=='__main__':
    assert abs(head(.02,50,0)[0]-5.29108)<.00001
    summary=[];allrows=[];error=0
    for g,s in itertools.product(gaps,shifts):
        runs=[model(g,s,c) for c in cases]
        allrows.extend(runs)
        ref=runs[cases.index(reference)]
        error=max(error,abs(ref[7]-model(g,s,reference,160)[7]))
        flows=[r[7] for r in runs]
        summary.append([g,s,ref[7],ref[-1],min(flows),max(flows),sum(q>=20 for q in flows),len(flows)])
    assert len(allrows)==2160 and error<.01
    print('Max reference grid difference L/s',error)
    save('positions.csv','B14_gap_mm B13_left_mm reference_L_s speed_for_20_L_s_m_s min_L_s max_L_s cases_ge_20_L_s cases',summary)
    save('scenarios.csv','gap_mm left_mm disk_speed_m_s spread recovery profile available_Pa cartridge_L_s inlet_L_s incident_L_s speed_for_20_L_s_m_s',allrows)
