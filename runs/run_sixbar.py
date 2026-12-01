"""Optimise the real six-bar articulated linkage, seeded from pose-level solutions."""
import sys, json, time, math, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.ideal import IdealArticulatedFourier
from wipersim.realise import fit_drag_link, sixbar_seed
from wipersim.render import render_design

chain = sys.argv[1]; tag = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
maxiter = int(sys.argv[4]) if len(sys.argv) > 4 else 250
smaxes = [float(v) for v in sys.argv[5].split(',')] if len(sys.argv) > 5 else [400.0]
only = sys.argv[6].split(',') if len(sys.argv) > 6 else None
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
d = json.load(open(f'runs/{chain}.json'))
seeds = {1: [], -1: []}
for H, rec in d.items():
    if only and H not in only: continue
    fi = IdealArticulatedFourier(H=int(H))
    for rs, smx in enumerate(smaxes):
        fit = fit_drag_link(fi, rec['x'], seed=seed * 10 + rs, restarts=60, s_max=smx)
        x = sixbar_seed(fi, rec['x'], fit)
        for sg in (1, -1):
            fam = families.SixBarArticulated(sign=sg)
            r = ev.evaluate(fam.build(fam.clip(x)))
            sc = r['cov_dlo'] + 0.15 * r['cov_glass'] - ev.penalty(r)
            print(f"H{H} fit{rs} sign{sg:+d} fold_err {fit['fold_err_deg']:.1f}deg  seed score {sc:.3f} cov {r['cov_dlo']:.3f} asm {r['assembled']}", flush=True)
            seeds[sg].append((sc, fam.clip(x)))
best = None
for sg in (1, -1):
    fam = families.SixBarArticulated(sign=sg)
    ss = [x for sc, x in sorted(seeds[sg], key=lambda t: -t[0])[:6]]
    x, f = optimize.run_de(fam, seeds=np.array(ss), popsize=14, maxiter=maxiter, seed=seed, h=6.0, n_steps=240, init_sigma=0.05)
    print('DE', sg, f, flush=True)
    x, f = optimize.run_cma(fam, x, sigma0=0.03, maxfevals=15000, seed=seed)
    print('CMA', sg, f, flush=True)
    if best is None or f > best[1]:
        best = (x, f, sg)
x, f, sg = best
fam = families.SixBarArticulated(sign=sg)
ev2, m, r = optimize.report(fam, x)
m.spec['name'] = tag
json.dump({'family': 'SixBarArticulated', 'kw': {'sign': sg}, 'x': x.tolist(), 'names': fam.names,
           'res': {k: v for k, v in r.items() if not k.startswith('_')}, 'spec': m.spec}, open(f'runs/{tag}.json', 'w'), indent=1)
render_design(ev2, m, f'runs/{tag}.png')
print(json.dumps({k: v for k, v in r.items() if not k.startswith('_')}))
print(json.dumps(fam.describe(x)))
