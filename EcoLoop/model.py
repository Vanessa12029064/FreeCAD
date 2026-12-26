"""One solar window, one bed, one sequential cycle. Python 3."""
import csv
from dataclasses import dataclass, replace, asdict
from pathlib import Path
from math import isfinite

@dataclass(frozen=True)
class Case:
    ambient_C: float = 35
    ppm: float = 425
    flow_m3_s: float = .02
    pressure_Pa: float = 100
    fan_eff: float = .4
    uptake_fraction: float = .20
    bed_kg: float = 1
    swing_mol_kg: float = .8
    pv_m2: float = .12
    sun_W_m2: float = 600
    pv_eff: float = .20
    derate: float = .8
    aux_W: float = 1
    load_h: float = 3
    regen_h: float = 1
    source_C: float = 50
    approach_K: float = 5
    target_C: float = 80
    available_W: float = 500
    recovery: float = .10
    heat_capacity_kJ_K: float = 3
    desorb_kJ_mol: float = 100
    recycled_share: float = .8

def simulate(c):
    for key,value in asdict(c).items():
        if not isfinite(value) or (value < 0 and not key.endswith('_C')):
            raise ValueError(key)
    if min(c.ambient_C,c.source_C) <= -273.15 or c.target_C <= c.ambient_C:
        raise ValueError("temperature")
    if not 0 < c.fan_eff <= 1 or max(c.pv_eff,c.derate,c.recovery,
            c.uptake_fraction,c.recycled_share) > 1 or c.ppm > 1e6 or not c.desorb_kJ_mol:
        raise ValueError("check efficiencies, concentration and heat")
    pv = c.sun_W_m2*c.pv_m2*c.pv_eff*c.derate
    load = c.flow_m3_s*c.pressure_Pa/c.fan_eff+c.aux_W
    # Fixed flow, no battery. Ideal gas at one atmosphere.
    feed = c.flow_m3_s*3600*c.load_h*101325/(8.314*(273.15+c.ambient_C))*c.ppm*1e-6
    held = min(feed*c.uptake_fraction,c.bed_kg*c.swing_mol_kg) if pv >= load else 0
    margin = c.source_C-c.approach_K-c.target_C
    heat = c.available_W*c.recovery*c.regen_h*3.6
    warmup = c.heat_capacity_kJ_K*(c.target_C-c.ambient_C)
    released = min(held,max(0,heat-warmup)/c.desorb_kJ_mol) if margin >= 0 else 0
    # Four 2 mm aluminum walls. Dimensions in metres.
    frame = (.2*.3-.196*.296)*.1*2700
    return dict(pv_W=pv,demand_W=load,feed_g=feed*44.01,loaded_g=held*44.01,
                margin_K=margin,heat_budget_kJ=heat,full_cycle_need_kJ=warmup+held*c.desorb_kJ_mol,
                releasable_g=released*44.01,remaining_g=(held-released)*44.01,
                frame_kg=frame,recycled_frame_kg=frame*c.recycled_share)

if __name__ == '__main__':
    rows = []
    for temp in (50,70,85,95):
        for sun in (200,600,900):
            for loss in (50,100,250):
                case = replace(Case(),source_C=temp,sun_W_m2=sun,pressure_Pa=loss)
                rows.append({**asdict(case),**simulate(case)})
    with Path(__file__).with_name('sweep.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(simulate(Case()))
