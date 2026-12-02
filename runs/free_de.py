"""Global search (differential evolution, then CMA polish) for a free-blade-size family.

usage: free_de.py <family> <out tag> [park_any 0|1] [generations] [seed]
"""
import sys, os, json, numpy as np
from wipersim import families, optimize

famname, tag = sys.argv[1], sys.argv[2]
park_any = int(sys.argv[3]) if len(sys.argv) > 3 else 0
gens = int(sys.argv[4]) if len(sys.argv) > 4 else 250
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
kw = json.loads(os.environ.get('KW', '{}'))
fam = getattr(families, famname)(**kw)
opts = {'cfg': dict(park_any=park_any), 'w_glass': 0.0}
x, f = optimize.run_de(fam, popsize=12, maxiter=gens, h=8.0, n_steps=180, seed=seed, opts=opts)
print('DE', f, flush=True)
x, f = optimize.run_cma(fam, x, sigma0=0.02, maxfevals=30000, seed=seed, opts=opts, h=6.0, n_steps=240)
ev, m, r = optimize.report(fam, x, h=3.0, n_steps=720, opts=opts)
res = {kk: v for kk, v in r.items() if not kk.startswith('_')}
keys = ('cov_dlo', 'cov_glass', 'feasible', 'park_viol_mm', 'link_out_mm', 'blade_out_mm', 'min_clear_mm', 'min_trans_deg', 'zone_A', 'zone_B', 'zone_C')
print(tag, 'score %.4f' % f, {kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in res.items() if kk in keys})
print(dict(zip(fam.names, [round(float(v), 1) for v in x])))
json.dump({'family': famname, 'kw': kw, 'x': [float(v) for v in x], 'score': float(f), 'res': res, 'cfg': {'park_any': park_any}}, open(f'runs/{tag}.json', 'w'))
