"""Hypothetical screens only. Run with Python 3, standard library."""
import csv, math as m
from pathlib import Path
def write(name,header,rows):
    with Path(__file__).with_name(name+'.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        for row in rows:w.writerow([round(x,6) for x in row])
# From FlowStudy2 position.py, generalized to other sheet counts and thicknesses.
def pressure(q,n,t):
    duct=.12*.13
    dh=2*duct/.25
    a=m.radians(20)
    free=.148*.131-3*.118*(.044*m.sin(a)+.002*m.cos(a))
    b=m.radians(35)
    vent=.096*(.096-4*(.023*m.cos(b)+.002*m.sin(b)))
    extra=m.hypot(.342,.253)-m.hypot(.282,.253)
    up=.575*(.5/.0238**2+1/free**2+(1+.03*extra/dh)/duct**2)
    height=.16-n*t/1000
    area=.24*height
    loss=12*1.9e-5*.12/(area*(height/(n+1))**2)
    down=.575*((1+.03*.45/dh)/duct**2+1/area**2+1/(m.pi*.072**2)**2)
    tee=loss*q+down*q*q
    total=q+.6*vent*m.sqrt(2*tee/1.15)
    return tee+up*total**2
def flow(n,t,p):
    lo,hi=0,.1
    for _ in range(55):
        q=(lo+hi)/2
        if pressure(q,n,t)>p:hi=q
        else:lo=q
    assert abs(pressure(q,n,t)-p)<1e-7
    return q
# Gas at 35 C and 1 atm. 425 ppm wet mole fraction assumed.
gas=101325*425e-6*44.01/(8.31446*308.15)
assert abs(flow(20,1,2.96108)*1000-14.5869)<.001
rows=[]
for p in [1,2.96108,5]:
    base=flow(20,1,p)
    for n,t in [(20,1),(20,.7),(24,.7),(28,.7),(36,.7)]:
        q=flow(n,t,p)
        area=n*.24*.12
        rows.append([p,n,t,area*2,area*t,(160-n*t)/(n+1),q*1000,gas*q*3600,100*(base/q-1)])
write('cartridges','Pa sheets mm two_faces_m2 solid_L gap_mm flow_L_s incoming_CO2_g_h relative_efficiency_gain_needed_pct',rows)
# What operating power would cancel assumed durable removal? All values editable.
rows=[]
for g in [10,25,50,100]:
    for intensity in [.05,.4,.7]:
        for life_kg in [0,20,50]:
            days=180*5
            net_before_power=g*days/1000-life_kg
            rows.append([g,intensity,life_kg,net_before_power,net_before_power*1000/(10*days*intensity)])
write('budget','durable_g_per_day kgCO2e_per_kWh other_lifecycle_kgCO2e five_year_kg_before_power break_even_W',rows)
