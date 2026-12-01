"""Chain: optimise the 1-harmonic fold, then add harmonics one at a time (warm start)."""
import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.ideal import IdealArticulatedFourier, evaluate_poses
seed=int(sys.argv[1]); tag=sys.argv[2]; Hmax=int(sys.argv[3]); fe=int(sys.argv[4]) if len(sys.argv)>4 else 40000
FAM=None; _EV=None; _COMP=None; _PH=None
def init():
    global _EV,_COMP,_PH
    ws=Windshield(); families.set_windshield(ws)
    _EV=Evaluator(ws,h=6.0,cfg=EvalConfig(n_steps=240)); _PH=_EV.phis
def obj(args):
    H,x=args
    fam=IdealArticulatedFourier(H=H)
    pts,beta,th=fam.poses(x,_PH)
    r=evaluate_poses(_EV,fam.compiled(),pts)
    return -(r['cov_dlo']+0.15*r['cov_glass']-_EV.penalty(r))
def run(pool,H,x0,sigma,fe,sd):
    fam=IdealArticulatedFourier(H=H); span=fam.hi-fam.lo
    z0=(fam.clip(x0)-fam.lo)/span
    es=cma.CMAEvolutionStrategy(z0.tolist(),sigma,{'bounds':[0,1],'seed':sd,'verbose':-9,'maxfevals':fe,'popsize':36})
    while not es.stop():
        Z=es.ask(); X=[(H,fam.lo+np.asarray(z)*span) for z in Z]
        F=pool.map(obj,X); es.tell(Z,F)
    return fam.lo+np.asarray(es.result.xbest)*span, -es.result.fbest
if __name__=='__main__':
    rng=np.random.default_rng(seed); init()
    with get_context('fork').Pool(4,initializer=init) as pool:
        best=None
        for rs in range(4):
            # hand seed: central post, forearm folded back over the long blade at park (beta = 178 deg)
            x0=np.array([0,30,385,17,140,0, 745,35, 260,0, 178.0, 50+15*rng.normal(), 25*rng.normal()],float)
            x0[:10]+=rng.normal(0,1,10)*np.array([25,8,12,2,12,2,30,6,30,6])
            x,f=run(pool,1,x0,0.08,fe//2,seed*100+rs)
            print('H1 restart',rs,round(f,4),flush=True)
            if best is None or f>best[1]: best=(x,f)
        x,f=run(pool,1,best[0],0.04,fe//2,seed*100+50); print('H1 polish',round(f,4),flush=True)
        res={1:(x.tolist(),f)}
        for H in range(2,Hmax+1):
            x0=np.concatenate([x,[0.0,0.0]])
            cands=[]
            for rs in range(2):
                xr=x0.copy(); xr[-2:]=rng.normal(0,25,2)
                if H==2 and rs==0: xr[-2]=40.0; xr[11]=xr[11]*0.3
                cands.append(run(pool,H,xr,0.06,fe//2,seed*100+H*10+rs))
            x,f=max(cands,key=lambda t:t[1])
            x,f=run(pool,H,x,0.03,fe//2,seed*100+H*10+9)
            print(f'H{H}',round(f,4),flush=True); res[H]=(x.tolist(),f)
    ws=Windshield(); families.set_windshield(ws); ev=Evaluator(ws,h=3.0,cfg=EvalConfig(n_steps=720))
    out={}
    for H,(x,f) in res.items():
        fam=IdealArticulatedFourier(H=H); pts,beta,th=fam.poses(np.array(x),ev.phis); r=evaluate_poses(ev,fam.compiled(),pts)
        rr={k:v for k,v in r.items() if not k.startswith('_')}
        print(H,json.dumps(rr)); print(json.dumps(fam.describe(x)))
        out[H]={'x':x,'names':fam.names,'res':rr,'H':H}
    json.dump(out,open(f'runs/{tag}.json','w'),indent=1)
