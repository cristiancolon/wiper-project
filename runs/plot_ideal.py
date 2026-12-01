import sys, json, math, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.ideal import IdealArticulated, IdealArticulatedFourier, evaluate_poses
tag=sys.argv[1]
d=json.load(open(f'runs/{tag}.json'))
if len(sys.argv)>2: d=d[sys.argv[2]]
x=np.array(d['x']); fam=IdealArticulatedFourier(H=d['H']) if 'H' in d else IdealArticulated(K=d['K'])
out=tag+('_H'+sys.argv[2] if len(sys.argv)>2 else '')
ws=Windshield(); families.set_windshield(ws); ev=Evaluator(ws,h=3.0,cfg=EvalConfig(n_steps=720)); g=ev.grid
pts,beta,th=fam.poses(x,ev.phis); r=evaluate_poses(ev,fam.compiled(),pts); cov=r['_cov']
fig,ax=plt.subplots(1,2,figsize=(19,8),gridspec_kw={'width_ratios':[1.6,1]})
a=ax[0]; ext=[g.u0,g.u0+g.nu*g.h,g.v0,g.v0+g.nv*g.h]
a.fill(ws.glass_xy[:,0],ws.glass_xy[:,1],color='#3a3a3a'); a.fill(ws.dlo_xy[:,0],ws.dlo_xy[:,1],color='#f3f6f7')
img=np.zeros((g.nv,g.nu,4)); 
for b,c in enumerate([(0.12,0.47,0.71),(0.85,0.37,0.01)]):
    m=cov[b]&g.glass; img[m,:3]=c; img[m,3]=0.35
both=(cov.sum(0)>1)&g.glass; img[both,:3]=(0.4,0.25,0.6); img[both,3]=0.45
miss=np.zeros((g.nv,g.nu,4)); miss[(~cov.any(0))&g.dlo]=(0.85,0.1,0.1,0.6)
a.imshow(miss,origin='lower',extent=ext,zorder=3); a.imshow(img,origin='lower',extent=ext,zorder=4)
N=len(pts)
for k in range(0,N,20):
    col='C0' if k<N//2 else 'C2'
    a.plot(pts[k,[2,3],0],pts[k,[2,3],1],color='#1f77b4',lw=.6,alpha=.6)
    a.plot(pts[k,[6,7],0],pts[k,[6,7],1],color='#d95f02' if k<N//2 else '#8c2d04',lw=.9,alpha=.8)
    a.plot(pts[k,[4,5],0],pts[k,[4,5],1],color='k',lw=.3,alpha=.4)
a.plot(pts[0,[2,3],0],pts[0,[2,3],1],color='#1f77b4',lw=4); a.plot(pts[0,[6,7],0],pts[0,[6,7],1],color='#d95f02',lw=4)
a.plot(pts[0,[0,1,4],0],pts[0,[0,1,4],1],'k-',lw=2); a.set_aspect('equal'); a.set_xlim(-800,800); a.set_ylim(-150,1080)
a.set_title(f"{out}: DLO {100*r['cov_dlo']:.1f}%  glass {100*r['cov_glass']:.1f}%  clear {r['min_clear_mm']:.0f}  park {r['park_viol_mm']:.0f}  out {r['blade_out_mm']:.1f}")
ax[1].plot(np.degrees(ev.phis),beta,label='fold beta (deg)'); ax[1].plot(np.degrees(ev.phis),th,label='arm theta (deg)'); ax[1].legend(); ax[1].grid(alpha=.3); ax[1].set_xlabel('motor angle')
fig.tight_layout(); fig.savefig(f'runs/{out}.png',dpi=70)
print({k:v for k,v in r.items() if not k.startswith('_')}); print(fam.describe(x))
