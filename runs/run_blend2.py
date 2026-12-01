"""Cam -> pin-jointed linkage continuation for a chosen fold-drive model (relay / coupler / ctrl)."""
import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim import blend as B
from wipersim.render import render_design

model = sys.argv[1]; src = sys.argv[2]; tag = sys.argv[3]; seed = int(sys.argv[4]); nfit = int(sys.argv[5]); fe = int(sys.argv[6])
ncont = int(sys.argv[7]) if len(sys.argv) > 7 else 3
CLS = {'relay': B.BlendRelay, 'coupler': B.BlendEightBar, 'ctrl': B.BlendControlArm, 'sixbar': B.BlendSixBar, 'relay2': B.BlendDoubleRelay}[model]
SIGN3 = 1
if src.startswith('ideal:'):
    # ideal:<runs json>:<H key>  -> pose-level solution (harmonic sweep); add a motor position and lever
    _, fn, hk = src.split(':')
    dd = json.load(open(f'runs/{fn}.json'))[hk]; H = dd['H']; xi = np.array(dd['x'])
    xc = np.concatenate([[xi[0], xi[1], xi[0] - 300.0, 260.0, xi[2], xi[3], xi[4], xi[5], 70.0, xi[6], xi[7], xi[8], xi[9]], xi[10:]])
else:
    d = json.load(open(f'results/designs/{src}.json')); H = d['kw']['H']; xc = np.array(d['x'])
    assert not d['spec']['meta'].get('mirrored')
_EV = None
def init():
    global _EV
    ws = Windshield(); families.set_windshield(ws)
    _EV = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
def obj(args):
    sg, sg2, x, lam = args
    fam = CLS(H=H, sign=sg, sign2=sg2)
    r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, lam)
    return -(r['cov_dlo'] + 0.15 * r['cov_glass'] - _EV.penalty(r) - pen)
def fitobj(args):
    sg, sg2, x = args
    return B.fold_fit_cost(CLS(H=H, sign=sg, sign2=sg2), x, _EV.phis)
if __name__ == '__main__':
    rng = np.random.default_rng(seed); init()
    fam0 = CLS(H=H); ng = 13 + fam0.ncam; nl = len(fam0.lo) - ng
    lo, hi = fam0.lo, fam0.hi; span = hi - lo
    with get_context('fork').Pool(4, initializer=init) as pool:
        cands = []
        for sg in (1, -1):
            for sg2 in ((1,) if model == 'sixbar' else (1, -1)):
                for rs in range(nfit):
                    es = cma.CMAEvolutionStrategy(rng.uniform(0.1, 0.9, nl).tolist(), 0.27, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': 14000, 'popsize': 28})
                    mk = lambda z: np.concatenate([xc, lo[ng:] + np.clip(np.asarray(z), 0, 1) * span[ng:]])
                    while not es.stop():
                        Z = es.ask(); es.tell(Z, pool.map(fitobj, [(sg, sg2, mk(z)) for z in Z], chunksize=7))
                    cands.append((es.result.fbest, sg, sg2, mk(es.result.xbest)))
        cands.sort(key=lambda t: t[0])
        for f, sg, sg2, xb in cands[:8]:
            pts, mech = CLS(H=H, sign=sg, sign2=sg2).poses(xb, _EV.phis, 0.0)
            print('fit', round(f, 5), sg, sg2, {k: round(v, 2) for k, v in mech.items()}, [round(v, 1) for v in xb[ng:]], flush=True)
        json.dump([{'cost': f, 'sign': sg, 'sign2': sg2, 'x': xb.tolist()} for f, sg, sg2, xb in cands[:12]], open(f'runs/{tag}_fits.json', 'w'))
        results = []
        for f, sg, sg2, x in cands[:ncont]:
            fam = CLS(H=H, sign=sg, sign2=sg2); t0 = time.time()
            for lam in (0.2, 0.4, 0.6, 0.75, 0.87, 0.95, 1.0, 1.0):
                z0 = (fam.clip(x) - lo) / span
                es = cma.CMAEvolutionStrategy(z0.tolist(), 0.02 if lam < 1 else 0.03, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 40})
                while not es.stop():
                    Z = es.ask(); X = [(sg, sg2, lo + np.clip(np.asarray(z), 0, 1) * span, lam) for z in Z]
                    es.tell(Z, pool.map(obj, X, chunksize=5))
                x = lo + np.clip(np.asarray(es.result.xbest), 0, 1) * span
                r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, lam)
                print(f'  sign {sg:+d}{sg2:+d} lam {lam:.2f} score {-es.result.fbest:.4f} cov {r["cov_dlo"]:.4f} trans {r["min_trans_deg"]:.1f} fail {r["fail_frac"]:.3f} gap {r["fold_gap_deg"]:.1f} t={time.time()-t0:.0f}s', flush=True)
            results.append((-es.result.fbest, sg, sg2, x))
    results.sort(key=lambda t: -t[0])
    json.dump([(s_, a, b, xx.tolist()) for s_, a, b, xx in results], open(f'runs/{tag}_blend.json', 'w'))
    sc, sg, sg2, x = results[0]
    fam = CLS(H=H, sign=sg, sign2=sg2)
    if model == 'relay':
        f8 = families.EightBarRelay(sign=sg, sign2=sg2); x8 = fam.to_family(x)
    elif model == 'sixbar':
        f8 = families.SixBarArticulated(sign=sg); x8 = fam.to_family(x)
    elif model == 'coupler':
        f8 = families.EightBarArticulated(sign=sg, sign2=sg2); x8 = fam.to_eightbar(x)
    else:
        raise SystemExit('no exact family for this model yet')
    ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    m = f8.build(f8.clip(x8), name=tag); r = render_design(ev, m, f'runs/{tag}.png')
    res = {k: v for k, v in r.items() if not k.startswith('_')}
    print('exact rig:', json.dumps(res))
    json.dump({'family': type(f8).__name__, 'kw': ({'sign': sg} if model == 'sixbar' else {'sign': sg, 'sign2': sg2}), 'x': f8.clip(x8).tolist(), 'names': f8.names, 'res': res, 'spec': m.spec},
              open(f'runs/{tag}.json', 'w'), indent=1)
