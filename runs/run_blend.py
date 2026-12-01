"""Cam -> pin-jointed linkage continuation (see wipersim/blend.py)."""
import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.blend import BlendEightBar, evaluate_blend, fold_fit_cost
from wipersim.render import render_design

src = sys.argv[1]; tag = sys.argv[2]; seed = int(sys.argv[3]); nfit = int(sys.argv[4]) if len(sys.argv) > 4 else 10
fe = int(sys.argv[5]) if len(sys.argv) > 5 else 16000
d = json.load(open(f'results/designs/{src}.json')); H = d['kw']['H']; xc = np.array(d['x'])
if d['spec']['meta'].get('mirrored'): raise SystemExit('source design must be in the unmirrored orientation')
_EV = None
def init():
    global _EV
    ws = Windshield(); families.set_windshield(ws)
    _EV = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
def obj(args):
    sg, sg2, x, lam = args
    fam = BlendEightBar(H=H, sign=sg, sign2=sg2)
    r, pen = evaluate_blend(_EV, fam, fam.compiled(), x, lam)
    return -(r['cov_dlo'] + 0.15 * r['cov_glass'] - _EV.penalty(r) - pen)
def fitobj(args):
    sg, sg2, x = args
    return fold_fit_cost(BlendEightBar(H=H, sign=sg, sign2=sg2), x, _EV.phis)

if __name__ == '__main__':
    rng = np.random.default_rng(seed); init()
    fam0 = BlendEightBar(H=H); nl = 11; ng = 13 + fam0.ncam
    lo, hi = fam0.lo, fam0.hi; span = hi - lo
    with get_context('fork').Pool(4, initializer=init) as pool:
        # ---- stage 0: seed the linkage from earlier coupler-anchor fits, then refine the fold match
        fits = []
        for fn in ('runs/fit8_chainx_s6.json', 'runs/fit8b_chainx_s6.json'):
            try:
                F = json.load(open(fn))
                for Hk, lst in F.items(): fits += lst
            except Exception as e:
                print('no', fn, e)
        cands = []
        for fit in fits:
            geo = xc[:13].copy(); geo[2] = fit['mx']; geo[3] = fit['mdepth']
            ph1 = BlendEightBar.primary_phase_deg(geo[0], geo[1], geo[2], geo[3], geo[5], geo[6], geo[8])
            psi2 = (math.degrees(fit['chi2']) - ph1 + 180) % 360 - 180
            link = np.array([fit['s'], fit['c'], math.degrees(fit['zeta']), fit['r2'], psi2, fit['g2x'], fit['g2depth'], fit['l2'], fit['k2'], fit['qx'], fit['qy']])
            x0 = fam0.clip(np.concatenate([geo, xc[13:], link]))
            for sg in (1, -1):
                sg2 = int(fit['sign2'])
                # refine link parameters + motor position (indices 2, 3) for fold match
                idx = np.array([2, 3] + list(range(ng, ng + nl)))
                z0 = ((x0 - lo) / span)[idx]
                es = cma.CMAEvolutionStrategy(z0.tolist(), 0.06, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': 12000, 'popsize': 24})
                def full(z):
                    xx = x0.copy(); xx[idx] = lo[idx] + np.clip(np.asarray(z), 0, 1) * span[idx]; return xx
                while not es.stop():
                    Z = es.ask(); es.tell(Z, pool.map(fitobj, [(sg, sg2, full(z)) for z in Z], chunksize=6))
                cands.append((es.result.fbest, sg, sg2, full(es.result.xbest)))
        cands.sort(key=lambda t: t[0])
        for f, sg, sg2, xb in cands[:6]:
            pts, mech = BlendEightBar(H=H, sign=sg, sign2=sg2).poses(xb, _EV.phis, 0.0)
            print('fit', round(f, 5), sg, sg2, {k: round(v, 2) for k, v in mech.items()}, flush=True)
        # ---- continuation on the best few fits
        results = []
        for f, sg, sg2, x in cands[:3]:
            fam = BlendEightBar(H=H, sign=sg, sign2=sg2); t0 = time.time()
            for lam in (0.2, 0.4, 0.6, 0.8, 0.92, 1.0, 1.0):
                z0 = (fam.clip(x) - lo) / span
                es = cma.CMAEvolutionStrategy(z0.tolist(), 0.02 if lam < 1 else 0.03, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 40})
                while not es.stop():
                    Z = es.ask(); X = [(sg, sg2, lo + np.clip(np.asarray(z), 0, 1) * span, lam) for z in Z]
                    es.tell(Z, pool.map(obj, X, chunksize=5))
                x = lo + np.clip(np.asarray(es.result.xbest), 0, 1) * span
                r, pen = evaluate_blend(_EV, fam, fam.compiled(), x, lam)
                print(f'  sign {sg:+d}{sg2:+d} lam {lam:.2f} score {-es.result.fbest:.4f} cov {r["cov_dlo"]:.4f} trans {r["min_trans_deg"]:.1f} fail {r["fail_frac"]:.3f} gap {r["fold_gap_deg"]:.1f} t={time.time()-t0:.0f}s', flush=True)
            results.append((-es.result.fbest, sg, sg2, x))
    results.sort(key=lambda t: -t[0])
    sc, sg, sg2, x = results[0]
    fam = BlendEightBar(H=H, sign=sg, sign2=sg2)
    x8 = fam.to_eightbar(x)
    f8 = families.EightBarArticulated(sign=sg, sign2=sg2)
    ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    m = f8.build(f8.clip(x8), name=tag); r = render_design(ev, m, f'runs/{tag}.png')
    res = {k: v for k, v in r.items() if not k.startswith('_')}
    print('exact rig:', json.dumps(res))
    json.dump({'family': 'EightBarArticulated', 'kw': {'sign': sg, 'sign2': sg2}, 'x': f8.clip(x8).tolist(), 'names': f8.names,
               'res': res, 'spec': m.spec, 'blend_x': x.tolist(), 'all': [(s_, a, b, xx.tolist()) for s_, a, b, xx in results]},
              open(f'runs/{tag}.json', 'w'), indent=1)
