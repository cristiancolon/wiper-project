"""Optimise the eight-bar articulated linkage, seeded from coupler-anchor fits of pose-level solutions."""
import sys, json, time, math, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.ideal import IdealArticulatedFourier
from wipersim.realise import eightbar_seed
from wipersim.render import render_design

chain = sys.argv[1]; fits = sys.argv[2]; tag = sys.argv[3]; seed = int(sys.argv[4]); maxiter = int(sys.argv[5])
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
d = json.load(open(f'runs/{chain}.json')); F = json.load(open(f'runs/{fits}.json'))
seeds = {}
for H, flist in F.items():
    fi = IdealArticulatedFourier(H=int(H))
    for k, fit in enumerate(flist):
        x, sg2 = eightbar_seed(fi, d[H]['x'], fit)
        for sg in (1, -1):
            fam = families.EightBarArticulated(sign=sg, sign2=sg2)
            r = ev.evaluate(fam.build(fam.clip(x)))
            sc = r['cov_dlo'] + 0.15 * r['cov_glass'] - ev.penalty(r)
            print(f"H{H} fit{k} sign{sg:+d} sign2{sg2:+d} err {fit['fold_err_deg']:.1f} seed score {sc:.3f} cov {r['cov_dlo']:.3f} asm {r['assembled']} trans {r['min_trans_deg']:.0f}", flush=True)
            seeds.setdefault((sg, sg2), []).append((sc, fam.clip(x)))
best = None
order = sorted(seeds, key=lambda k: -max(s for s, _ in seeds[k]))[:2]
for (sg, sg2) in order:
    fam = families.EightBarArticulated(sign=sg, sign2=sg2)
    ss = [x for sc, x in sorted(seeds[(sg, sg2)], key=lambda t: -t[0])[:6]]
    x, f = optimize.run_de(fam, seeds=np.array(ss), popsize=12, maxiter=maxiter, seed=seed, h=6.0, n_steps=240, init_sigma=0.04)
    print('DE', sg, sg2, f, flush=True)
    x, f = optimize.run_cma(fam, x, sigma0=0.025, maxfevals=20000, seed=seed)
    print('CMA', sg, sg2, f, flush=True)
    if best is None or f > best[1]:
        best = (x, f, sg, sg2)
x, f, sg, sg2 = best
fam = families.EightBarArticulated(sign=sg, sign2=sg2)
ev2, m, r = optimize.report(fam, x)
m.spec['name'] = tag
json.dump({'family': 'EightBarArticulated', 'kw': {'sign': sg, 'sign2': sg2}, 'x': x.tolist(), 'names': fam.names,
           'res': {k: v for k, v in r.items() if not k.startswith('_')}, 'spec': m.spec}, open(f'runs/{tag}.json', 'w'), indent=1)
render_design(ev2, m, f'runs/{tag}.png')
print(json.dumps({k: v for k, v in r.items() if not k.startswith('_')}))
print(json.dumps(fam.describe(x)))
