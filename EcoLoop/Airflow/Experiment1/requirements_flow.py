"""Run beside airflow.py with Python 3. Only the optional plot needs matplotlib."""
from airflow import simulate,rho
from math import sqrt,pi
from pathlib import Path
import csv,sys

def required(n,target):
    # Invert the same monotone pressure model used for the original screen.
    lo,hi=0,100
    for _ in range(45):
        p=(lo+hi)/2
        result=simulate(140,20,35,n,p)
        if result['cartridge_L_s']<target:lo=p
        else:hi=p
    assert abs(result['cartridge_L_s']-target)<1e-7
    return [n,target,result['inlet_L_s'],p,sqrt(2*p/rho),sqrt(4*p/rho)]

def overlap(x,r,steps=5000):
    # Midpoint strips across the projected mouth in upright CAD coordinates, mm.
    dz=170/steps
    total=0
    for i in range(steps):
        z=244+(i+.5)*dz
        dx=sqrt(max(0,r*r-(z-279.9)**2))
        total+=max(0,min(x+70,-172.5+dx)-max(x-70,-172.5-dx))*dz
    return [x,r,100*total/(140*170),100*total/(pi*r*r)]

def save(name,header,rows):
    with Path(__file__).with_name(name+'.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        for row in rows:writer.writerow([round(a,5) for a in row])
rows=[required(n,t) for t in (10,20,30) for n in (12,20,28,36)]
save('pressure_targets','sheets cartridge_L_s inlet_with_bypass_L_s pressure_Pa ideal_speed_m_s half_recovery_speed_m_s',rows)
save('alignment','center_x_mm radius_mm mouth_overlap_pct disk_overlap_pct',[overlap(x,r) for x in (38,18,-2,-22) for r in (182.5,185,196)])
assert overlap(500,185)[2]==0 and abs(overlap(-172.5,185)[2]-100)<1e-6
if '--plot' in sys.argv:
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle,Rectangle
    fig,axes=plt.subplots(1,2,figsize=(9,4))
    for ax,x,title in zip(axes,[38,-2],['Current scoop','40 mm farther left']):
        ax.add_patch(Circle((-172.5,279.9),185,fc='#b9dee9',ec='#225978'))
        ax.add_patch(Rectangle((x-70,244),140,170,fc='#eb812960',ec='#b04b08',lw=2))
        ax.set(xlim=(-380,140),ylim=(55,485),aspect='equal')
        ax.axis('off')
        ax.set_title(title+' · %.1f%% overlap'%overlap(x,185)[2],weight='bold')
    fig.text(.5,.04,'Orange inlet area inside the blue reference circle (185 mm radius). Geometry only, not airflow.',ha='center')
    fig.savefig(Path(__file__).with_name('Alignment.png'),dpi=160)
