"""Start from a high-harmonic pose-level solution, truncate the fold series and re-optimise."""
import sys, json, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.ideal import IdealArticulatedFourier, evaluate_poses
src=sys.argv[1]; Hsrc=sys.argv[2]; tag=sys.argv[3]; Hs=[int(v) for v in sys.argv[4].split(',')]; fe=int(sys.argv[5]); seed=int(sys.argv[6]) if len(sys.argv)>6 else 0
_EV=None; _PH=None
def init():
    global _EV,_PH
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
    es=cma.CMAEvolutionStrategy(z0.tolist(),sigma,{'bounds':[0,1],'seed':sd,'verbose':-9,'maxfevals':fe,'popsize':40})
    while not es.stop():
        Z=es.ask(); X=[(H,fam.lo+np.asarray(z)*span) for z in Z]
        F=pool.map(obj,X); es.tell(Z,F)
    return fam.lo+np.asarray(es.result.xbest)*span, -es.result.fbest
if __name__=='__main__':
    d=json.load(open(f'runs/{src}.json')); xs=np.array(d[Hsrc]['x']); init(); res={}
    with get_context('fork').Pool(4,initializer=init) as pool:
        for H in Hs:
            x0=xs[:10+1+2*H].copy()
            cands=[run(pool,H,x0,sg,fe//3,seed*100+H*10+i) for i,sg in enumerate((0.03,0.07,0.12))]
            x,f=max(cands,key=lambda t:t[1]); x,f=run(pool,H,x,0.02,fe//3,seed*100+H*10+9)
            print(f'H{H}',round(f,4),flush=True); res[H]=(x.tolist(),f)
    ws=Windshield(); families.set_windshield(ws); ev=Evaluator(ws,h=3.0,cfg=EvalConfig(n_steps=720)); out={}
    for H,(x,f) in res.items():
        fam=IdealArticulatedFourier(H=H); pts,beta,th=fam.poses(np.array(x),ev.phis); r=evaluate_poses(ev,fam.compiled(),pts)
        rr={k:v for k,v in r.items() if not k.startswith('_')}; print(H,json.dumps(rr)); out[H]={'x':x,'names':fam.names,'res':rr,'H':H}
    json.dump(out,open(f'runs/{tag}.json','w'),indent=1)
