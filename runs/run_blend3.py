"""Cam -> ten-bar (two relay levers in series) continuation.  See blend.BlendDoubleRelay."""
import sys, json, time, math, itertools, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim import blend as B
from wipersim.render import render_design

src = sys.argv[1]; tag = sys.argv[2]; seed = int(sys.argv[3]); nfit = int(sys.argv[4]); fe = int(sys.argv[5])
ncont = int(sys.argv[6]) if len(sys.argv) > 6 else 3
d = json.load(open(f'results/designs/{src}.json')); H = d['kw']['H']; xc = np.array(d['x'])
assert not d['spec']['meta'].get('mirrored')
_EV = None
def init():
    global _EV
    ws = Windshield(); families.set_windshield(ws)
    _EV = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
def mk(sg):
    return B.BlendDoubleRelay(H=H, sign=sg[0], sign2=sg[1], sign3=sg[2])
def obj(args):
    sg, x, lam = args
    fam = mk(sg)
    r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, lam)
    return -(r['cov_dlo'] + 0.15 * r['cov_glass'] - _EV.penalty(r) - pen)
def fitobj(args):
    sg, x = args
    return B.fold_fit_cost(mk(sg), x, _EV.phis)
if __name__ == '__main__':
    rng = np.random.default_rng(seed); init()
    fam0 = mk((1, 1, 1)); ng = 13 + fam0.ncam; nl = len(fam0.lo) - ng
    lo, hi = fam0.lo, fam0.hi; span = hi - lo
    with get_context('fork').Pool(4, initializer=init) as pool:
        cands = []; t0 = time.time()
        for sg in itertools.product((1, -1), repeat=3):
            for rs in range(nfit):
                es = cma.CMAEvolutionStrategy(rng.uniform(0.1, 0.9, nl).tolist(), 0.27, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': 22000, 'popsize': 32})
                full = lambda z: np.concatenate([xc, lo[ng:] + np.clip(np.asarray(z), 0, 1) * span[ng:]])
                while not es.stop():
                    Z = es.ask(); es.tell(Z, pool.map(fitobj, [(sg, full(z)) for z in Z], chunksize=8))
                cands.append((es.result.fbest, sg, full(es.result.xbest)))
        cands.sort(key=lambda t: t[0])
        print('fit stage', round(time.time() - t0), 's', flush=True)
        for f, sg, xb in cands[:8]:
            pts, mech = mk(sg).poses(xb, _EV.phis, 0.0)
            print('fit', round(f, 5), sg, {k: round(v, 2) for k, v in mech.items()}, [round(float(v), 1) for v in xb[ng:]], flush=True)
        json.dump([{'cost': f, 'sign': sg, 'x': xb.tolist()} for f, sg, xb in cands[:16]], open(f'runs/{tag}_fits.json', 'w'))
        results = []
        for f, sg, x in cands[:ncont]:
            fam = mk(sg); t0 = time.time()
            for lam in (0.2, 0.4, 0.6, 0.75, 0.87, 0.95, 1.0, 1.0):
                z0 = (fam.clip(x) - lo) / span
                es = cma.CMAEvolutionStrategy(z0.tolist(), 0.02 if lam < 1 else 0.03, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 44})
                while not es.stop():
                    Z = es.ask(); X = [(sg, lo + np.clip(np.asarray(z), 0, 1) * span, lam) for z in Z]
                    es.tell(Z, pool.map(obj, X, chunksize=5))
                x = lo + np.clip(np.asarray(es.result.xbest), 0, 1) * span
                r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, lam)
                print(f'  sign {sg} lam {lam:.2f} score {-es.result.fbest:.4f} cov {r["cov_dlo"]:.4f} trans {r["min_trans_deg"]:.1f} fail {r["fail_frac"]:.3f} gap {r["fold_gap_deg"]:.1f} rms {r["fold_rms_deg"]:.1f} t={time.time()-t0:.0f}s', flush=True)
            results.append((-es.result.fbest, sg, x))
    results.sort(key=lambda t: -t[0])
    json.dump([(s_, sg, xx.tolist()) for s_, sg, xx in results], open(f'runs/{tag}_blend.json', 'w'))
    sc, sg, x = results[0]
    fam = mk(sg); f8 = families.TenBarDoubleRelay(sign=sg[0], sign2=sg[1], sign3=sg[2]); x8 = fam.to_family(x)
    ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    m = f8.build(f8.clip(x8), name=tag); r = render_design(ev, m, f'runs/{tag}.png')
    res = {k: v for k, v in r.items() if not k.startswith('_')}
    print('exact rig:', json.dumps(res))
    json.dump({'family': 'TenBarDoubleRelay', 'kw': {'sign': sg[0], 'sign2': sg[1], 'sign3': sg[2]}, 'x': f8.clip(x8).tolist(), 'names': f8.names, 'res': res, 'spec': m.spec},
              open(f'runs/{tag}.json', 'w'), indent=1)
