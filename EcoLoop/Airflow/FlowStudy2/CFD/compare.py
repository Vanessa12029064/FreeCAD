"""Run in this directory with Python 3, numpy, scipy, matplotlib."""
from jet import solve,flow,R
import numpy as np,csv
import matplotlib.pyplot as plt
rows=[]; checks=[]
fig,ax=plt.subplots(1,2,figsize=(10,4.6),sharey=True)
for i,shape in enumerate(['broad','ring']):
    for nu in [.003,.01,.025]:
        vals=[]
        for n in [600,1200,2400]:
            r,u=solve(shape,nu,n,n//3)
            f=[flow(r,u,s)[2] for s in [40,60]]
            checks.append([shape,nu,n,n//3,*f])
            vals.append(f)
        assert np.max(np.abs(np.diff(vals,axis=0)))<.01
        for eta in [.25,.5,.75]:
            for drift in [-50,0,50]:
                a,b=[flow(r,u,s,eta,drift) for s in [40,60]]
                rows.append([shape,nu,eta,drift,*a,*b,b[2]-a[2]])
        if nu==.01:
            x=np.linspace(0,.32,401)
            h=(x/(R+.12*.555))**2
            old=4.5*R/(R+.12*.555)*np.sqrt((2 if i else 2/np.sqrt(np.pi))*h**i*np.exp(-h*h))
            panel=ax[i]
            panel.plot(x*1000,old,'--',color='#ac4a14',label='Earlier assumed profile')
            panel.plot(x*1000,np.interp(x,r,u),color='#006c74',lw=2.4,label='Jet calculation')
            for s,c in [(40,'#5f4388'),(60,'#1e518b')]:
                center=np.hypot(210.5-s,49.1)
                panel.axvline(center,color=c,lw=1,ls=':')
                panel.text(center+(4 if s==40 else -4),.35,str(s)+' mm',ha='left' if s==40 else 'right',color=c,fontsize=9)
            panel.set(title=['Center-weighted discharge','Ring-shaped discharge'][i],xlabel='Distance from fan axis (mm)',ylim=(0,5.2),xlim=(0,320))
            panel.spines[['top','right']].set_visible(False)
            panel.grid(axis='y',alpha=.15)
ax[0].set_ylabel('Modeled air speed (m/s)')
ax[1].legend(frameon=False,loc='upper right')
fig.suptitle('Where is the fastest air at the scoop?',weight='bold',fontsize=15)
fig.text(.5,.02,'Dotted lines mark scoop centers. Flow estimates use the entire opening. Assumed discharge speed 4.5 m/s equivalent.',ha='center',fontsize=9)
fig.tight_layout(rect=[0,.06,1,.97])
fig.savefig('Profiles.png',dpi=170)
for name,labels,data in [('pairs','shape mixing_m2_s recovery drift_mm mean40_m_s Pa40 flow40_L_s mean60_m_s Pa60 flow60_L_s gain_L_s',rows),('checks','shape mixing_m2_s cells steps flow40_L_s flow60_L_s',checks)]:
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(labels.split())
        for row in data:w.writerow([row[0]]+[round(v,6) for v in row[1:]])
for d in (-50,0,50):
    test=[row for row in rows if row[3]==d]
    print(d,sum(row[-1]>0 for row in test),max(max(row[6],row[9]) for row in test))
for row in rows:
    if row[1:4]==[.01,.5,0]:print(row)
