"""Python 3, no packages. Steady pressure network in SI units. See README."""
import csv, math as m, itertools as it
from pathlib import Path
rho,mu=1.15,1.9e-5
duct=.120*.130
def simulate(w,g,b,n,head):
    # Vane width at the narrowest end of its rotated bounding box
    a=m.radians(g)
    y=36+(1 if w>120 else -1)*(22*m.cos(a)+m.sin(a))
    clearance=(w+(120-w)*y/80-118)/2
    gap=(.160-.001*n)/(n+1)
    area=.240*gap*(n+1)
    inlet=.170*w/1000
    guide=(.130+.040*36/80)*(w+(120-w)*36/80)/1000
    free=guide-3*.118*(.044*m.sin(a)+.002*m.cos(a))
    angle=m.radians(b)
    vent=.096*(.096-4*(.023*m.cos(angle)+.002*m.sin(angle)))
    # Trial loss coefficients, not measurements. Pressure = R*Q + K*Q².
    upstream=rho/2*(.5/inlet**2+1/free**2+1/duct**2)
    linear=12*mu*.120/(gap**2*area)
    downstream=rho/2*(1/duct**2+1/area**2+1/(m.pi*.072**2)**2)
    # At the tee, solve for pressure such that inlet = cartridge + vent.
    def flows(p):
        q=2*p/(linear+m.sqrt(linear**2+4*downstream*p))
        return q,.6*vent*m.sqrt(2*p/rho)
    low,high=0,head
    for _ in range(60):
        p=(low+high)/2
        q,v=flows(p)
        if p+upstream*(q+v)**2>head: high=p
        else: low=p
    assert abs(p+upstream*(q+v)**2-head)<1e-8
    re=rho*q/area*2*gap/mu
    return dict(width_mm=w,guide_deg=g,vent_deg=b,sheets=n,head_Pa=head,
        fit='interference' if clearance<0 else 'width OK',
        side_clearance_mm=clearance,sheet_area_m2=2*.240*.120*n,
        gap_mm=gap*1000,open_pct=100*area/(.24*.16),
        cartridge_L_s=q*1000,bypass_L_s=v*1000,inlet_L_s=(q+v)*1000,
        tee_Pa=p,channel_Re=re,entry_length_mm=.05*re*2*gap*1000)
if __name__=='__main__':
    grid=list(it.product([90,110,130,150,170],[0,15,30,45],[0,25,50,75],[12,20,28,36]))
    assert len(set(grid))==320
    for name,cases,heads in [('grid',grid,[5]),('sensitivity',grid,[1,10]),('baseline',[(140,20,35,n) for n in [12,20,28,36]],[1,5,10])]:
        rows=[simulate(*case,h) for h in heads for case in cases]
        with Path(__file__).with_name(name+'.csv').open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0])
            writer.writeheader()
            for r in rows:
                writer.writerow({k:round(x,5) if isinstance(x,float) else x for k,x in r.items()})
        print(name,len(rows),sum(r['fit']=='width OK' for r in rows))
