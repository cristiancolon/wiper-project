import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.ideal import IdealArticulated, evaluate_poses

seed=int(sys.argv[1]); tag=sys.argv[2]; K=int(sys.argv[3]) if len(sys.argv)>3 else 12
maxfe=int(sys.argv[4]) if len(sys.argv)>4 else 60000
fam=IdealArticulated(K=K)
_EV=None; _COMP=None; _PH=None
def init():
    global _EV,_COMP,_PH
    ws=Windshield(); families.set_windshield(ws)
    _EV=Evaluator(ws,h=6.0,cfg=EvalConfig(n_steps=240)); _COMP=fam.compiled(); _PH=_EV.phis
def obj(x):
    pts,beta,th=fam.poses(x,_PH)
    r=evaluate_poses(_EV,_COMP,pts)
    s=r['cov_dlo']+0.15*r['cov_glass']-_EV.penalty(r)
    # smoothness of the fold function (deg per rad of crank) keeps it realisable by a linkage
    db=np.diff(np.append(beta,beta[0]))/(2*math.pi/len(beta))
    s-=2e-5*max(0.0,np.abs(db).max()-260.0)
    return -s
def seed_x(rng):
    # hand estimate: central post, fan 17..163 deg, hinge just beyond the D tip, forearm folded
    # back at both reversals and opening towards the top corners
    x=np.array([0,30,385,17,146,0, 745,40, 260,0]+[0]*K,float)
    ph=np.arange(K)*2*math.pi/K
    beta=175-150*np.sin(ph)**2*(1+0.3*np.cos(ph))
    x[10:]=beta
    x[:10]+=rng.normal(0,1,10)*np.array([20,10,10,3,5,2,20,15,20,8])
    return fam.clip(x)
if __name__=='__main__':
    rng=np.random.default_rng(seed)
    span=fam.hi-fam.lo
    x0=seed_x(rng); z0=(x0-fam.lo)/span
    init()
    es=cma.CMAEvolutionStrategy(z0.tolist(),0.12,{'bounds':[0,1],'seed':seed+1,'verbose':-9,'maxfevals':maxfe,'popsize':40})
    t0=time.time(); it=0
    with get_context('fork').Pool(4,initializer=init) as pool:
        while not es.stop():
            Z=es.ask(); X=[fam.lo+np.asarray(z)*span for z in Z]
            F=pool.map(obj,X); es.tell(Z,F); it+=1
            if it%50==0: print(f'it {it} best {-es.result.fbest:.4f} sigma {es.sigma:.4f} t={time.time()-t0:.0f}',flush=True)
    xb=fam.lo+np.asarray(es.result.xbest)*span
    ws=Windshield(); families.set_windshield(ws)
    ev=Evaluator(ws,h=3.0,cfg=EvalConfig(n_steps=720))
    pts,beta,th=fam.poses(xb,ev.phis); r=evaluate_poses(ev,fam.compiled(),pts)
    out={k:v for k,v in r.items() if not k.startswith('_')}
    print(json.dumps(out)); print(json.dumps(fam.describe(xb)))
    json.dump({'x':xb.tolist(),'names':fam.names,'res':out,'K':K},open(f'runs/{tag}.json','w'),indent=1)
