"""Run python fleet.py. Positive net means climate benefit, in CO2e."""
import csv, itertools, pathlib
root = pathlib.Path(__file__).resolve().parent
with (root/'inputs.csv').open() as f:
    rows = {int(r['sheets']): r for r in csv.DictReader(f)
            if float(r['Pa']) == 2.96108 and (r['sheets'],r['mm']) in [('20','1'),('28','0.7')]}
days, hours, years, grid = 180, 10, 5, 0.4
# One drawer in capture at a time. 2 h average from Fig. 16, approximate.
def result(n, basis, cycles, utilization, stored, watts, footprint):
    r = rows[n]
    transit = (4.608-float(r['solid_L']))/float(r['flow_L_s'])
    area = float(rows[20]['two_faces_m2'])/2/0.0254**2
    key = 'two_faces_m2' if basis=='area' else 'solid_L'
    scale = float(r[key])/float(rows[20][key])
    supply = 2*float(r['incoming_CO2_g_h'])
    grams = min(supply, area*0.17*2*0.04401*scale*utilization)
    gross = grams*cycles*days/1000
    durable = gross*stored
    per_watt = hours*days*grid/1000
    burden = footprint/years + watts*per_watt
    net = durable-burden
    assert 0 <= durable <= gross <= supply*cycles*days/1000
    return [n,basis,cycles,utilization,stored,watts,footprint,transit,gross,durable,burden,net,net*10,(durable-footprint/years)/per_watt]
with (root/'fleet.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('sheets basis cycles_day lab_fraction storage_fraction extra_W lifetime_kgCO2e transit_s gross_kgCO2_y stored_kgCO2_y burden_kgCO2e_y net_kgCO2e_y net_10000_tCO2e_y break_even_W'.split())
    for args in itertools.product([20,28],['area','volume'],[2,3,5],[0.25,0.5,1],[0,0.8,1],[0,2,5],[20,50]):
        data=result(*args)
        w.writerow([round(x,5) if isinstance(x,float) else x for x in data])
        if args[2:]==(3,0.5,0.8,5,20) or args==(28,'area',5,0.5,0.8,5,20): print(data)
