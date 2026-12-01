import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.ideal import IdealArticulatedFourier, evaluate_poses
seed=int(sys.argv[1]); tag=sys.argv[2]; H=int(sys.argv[3]); maxfe=int(sys.argv[4]) if len(sys.argv)>4 else 50000
fam=IdealArticulatedFourier(H=H)
_EV=None; _COMP=None; _PH=None
def init():
    global _EV,_COMP,_PH
    ws=Windshield(); families.set_windshield(ws)
    _EV=Evaluator(ws,h=6.0,cfg=EvalConfig(n_steps=240)); _COMP=fam.compiled(); _PH=_EV.phis
def obj(x):
    pts,beta,th=fam.poses(x,_PH)
    r=evaluate_poses(_EV,_COMP,pts)
    return -(r['cov_dlo']+0.15*r['cov_glass']-_EV.penalty(r))
if __name__=='__main__':
    rng=np.random.default_rng(seed); span=fam.hi-fam.lo; init()
    best=None
    # several restarts from randomised hand seeds; keep the best
    with get_context('fork').Pool(4,initializer=init) as pool:
        for rs in range(4):
            x0=np.array([0,30,385,17,140,0, 745,40, 300,0]+[130.0]+[0.0]*(2*H),float)
            x0[11]=40*rng.normal(); 
            if H>=2: x0[13]=45+20*rng.normal(); x0[14]=30*rng.normal()
            x0[:10]+=rng.normal(0,1,10)*np.array([40,20,20,5,15,3,60,25,50,15])
            x0=fam.clip(x0); z0=(x0-fam.lo)/span
            es=cma.CMAEvolutionStrategy(z0.tolist(),0.15,{'bounds':[0,1],'seed':seed*10+rs+1,'verbose':-9,'maxfevals':maxfe//4,'popsize':32})
            t0=time.time()
            while not es.stop():
                Z=es.ask(); X=[fam.lo+np.asarray(z)*span for z in Z]
                F=pool.map(obj,X); es.tell(Z,F)
            print(f'restart {rs} best {-es.result.fbest:.4f} t={time.time()-t0:.0f}',flush=True)
            if best is None or es.result.fbest<best[0]: best=(es.result.fbest, fam.lo+np.asarray(es.result.xbest)*span)
    xb=best[1]
    ws=Windshield(); families.set_windshield(ws); ev=Evaluator(ws,h=3.0,cfg=EvalConfig(n_steps=720))
    pts,beta,th=fam.poses(xb,ev.phis); r=evaluate_poses(ev,fam.compiled(),pts)
    out={k:v for k,v in r.items() if not k.startswith('_')}
    print(json.dumps(out)); print(json.dumps(fam.describe(xb)))
    json.dump({'x':xb.tolist(),'names':fam.names,'res':out,'H':H},open(f'runs/{tag}.json','w'),indent=1)
