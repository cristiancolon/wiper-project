"""Stage 0 for the control-arm fold drive: how closely can it reproduce the cam fold?"""
import sys, json, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim import families
from wipersim.blend import BlendControlArm, fold_fit_cost
src = sys.argv[1]; seed = int(sys.argv[2]); nrest = int(sys.argv[3]); fe = int(sys.argv[4]) if len(sys.argv) > 4 else 12000
d = json.load(open(f'results/designs/{src}.json')); H = d['kw']['H']; xc = np.array(d['x'])
phis = np.linspace(0, 2*np.pi, 240, endpoint=False)
def init():
    ws = Windshield(); families.set_windshield(ws)
def fitobj(args):
    sg, x = args
    return fold_fit_cost(BlendControlArm(H=H, sign=sg), x, phis)
if __name__ == '__main__':
    init(); rng = np.random.default_rng(seed); fam0 = BlendControlArm(H=H); ng = 13 + fam0.ncam; nl = len(fam0.lo) - ng
    lo, hi = fam0.lo, fam0.hi; span = hi - lo; res = []
    with get_context('fork').Pool(4, initializer=init) as pool:
        for sg in (1, -1):
            for rs in range(nrest):
                es = cma.CMAEvolutionStrategy(rng.uniform(0.1, 0.9, nl).tolist(), 0.27, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 24})
                while not es.stop():
                    Z = es.ask(); es.tell(Z, pool.map(fitobj, [(sg, np.concatenate([xc, lo[ng:] + np.clip(np.asarray(z), 0, 1) * span[ng:]])) for z in Z], chunksize=6))
                xb = np.concatenate([xc, lo[ng:] + np.clip(np.asarray(es.result.xbest), 0, 1) * span[ng:]])
                pts, mech = BlendControlArm(H=H, sign=sg).poses(xb, phis, 0.0)
                res.append((es.result.fbest, sg, xb.tolist(), mech))
    res.sort(key=lambda t: t[0])
    for f, sg, xb, mech in res[:8]:
        print(round(f, 5), sg, {k: round(v, 2) for k, v in mech.items()}, [round(v, 1) for v in xb[ng:]], flush=True)
    json.dump([{'cost': f, 'sign': sg, 'x': xb, 'mech': mech} for f, sg, xb, mech in res[:10]], open(f'runs/fit_ctrl_{src}.json', 'w'), indent=1)
