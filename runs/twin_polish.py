"""Polish seeds of the two-upright-blade layout in the rig (parking in any black band allowed).

usage: twin_polish.py <seed json> <index> <out tag> [evals] [sigma] [lead0]
"""
import sys, json, numpy as np
from wipersim import families, optimize

src, k, tag = sys.argv[1], int(sys.argv[2]), sys.argv[3]
fe = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
sg = float(sys.argv[5]) if len(sys.argv) > 5 else 0.01
lead0 = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
d = json.load(open(src)); row = d[k] if isinstance(d, list) else d
sign = row.get('sign', row.get('kw', {}).get('sign', 1))
fam = families.TwinMast(sign=sign)
x = list(row['x'])
if len(x) == 17:
    x.append(lead0)
opts = {'cfg': dict(park_any=1), 'w_glass': 0.0}
x, f = optimize.run_cma(fam, np.array(x), sigma0=sg, maxfevals=fe, seed=3 + k, opts=opts, h=6.0, n_steps=240)
ev, m, r = optimize.report(fam, x, h=4.0, n_steps=480, opts=opts)
res = {kk: v for kk, v in r.items() if not kk.startswith('_')}
print(tag, 'score %.4f' % f, {kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in res.items()
                              if kk in ('cov_dlo', 'feasible', 'park_viol_mm', 'link_out_mm', 'blade_out_mm', 'min_clear_mm', 'min_trans_deg', 'zone_A', 'zone_B', 'zone_C')})
print(dict(zip(fam.names, [round(float(v), 1) for v in x])))
json.dump({'family': 'TwinMast', 'kw': {'sign': sign}, 'x': [float(v) for v in x], 'score': float(f), 'res': res}, open(f'runs/{tag}.json', 'w'))
