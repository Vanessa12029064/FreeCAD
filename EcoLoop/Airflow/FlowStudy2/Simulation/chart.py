import csv,matplotlib.pyplot as plt
from pathlib import Path
out=Path(__file__).resolve().parent
rows=list(csv.DictReader((out/'scenarios.csv').open()))
fig,axes=plt.subplots(1,2,figsize=(10,4.8),sharey=True)
for shape,color,label in [('broad','#007469','Fastest near center'),('ring','#ab4909','Fastest in a ring')]:
    def flows(g,s):
        return [float(x['cartridge_L_s']) for x in rows if x['profile']==shape and int(x['gap_mm'])==g and int(x['left_mm'])==s]
    print(shape,sum(a>b for a,b in zip(flows(500,60),flows(500,40))))
    data=[r for r in rows if r['profile']==shape and [float(r[k]) for k in ['disk_speed_m_s','spread','recovery']]==[4.5,.12,.5]]
    for ax,key,fixed,value,title in [(axes[0],'left_mm','gap_mm',500,'Left shift (mm) at 500 mm clearance'),(axes[1],'gap_mm','left_mm',40,'Clearance (mm) at 40 mm shift')]:
        pts=[(int(r[key]),float(r['cartridge_L_s'])) for r in data if int(r[fixed])==value]
        print(pts)
        ax.plot(*zip(*pts),marker='o',color=color,label=label,lw=2)
        ax.set_xlabel(title)
for a in axes:
    a.set_ylim(0,21);a.set_yticks([0,5,10,15,20]);a.grid(axis='y',alpha=.2);a.spines[['top','right']].set_visible(False)
    a.axhline(20,color='#566473',ls='--',lw=1)
axes[0].set_ylabel('Modeled cartridge flow (L/s)')
axes[0].legend(frameon=False,loc='lower left')
axes[1].text(600,18.6,'20 L/s study target',ha='right')
fig.suptitle('The preferred intake position depends on the fan’s air pattern',fontweight='bold',fontsize=15)
fig.text(.5,.03,'Illustrative model   •   4.5 m/s equivalent speed   •   0.12 spread   •   50% pressure recovery   •   20 sheets',ha='center',fontsize=10)
fig.tight_layout(rect=[0,.07,1,.96])
fig.savefig(out/'Comparison.png',dpi=160)
