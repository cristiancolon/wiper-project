"""Re-polish a finished design with a cap on blade-tip speed (elitist), then verify at fine resolution."""
import sys, json, os, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.linkage import Mechanism, mirror_spec
src, did, rank, limit, name, tagline, blurb = sys.argv[1:8]
fe = int(sys.argv[8]) if len(sys.argv) > 8 else 6000
d = json.load(open(f'results/designs/{src}.json'))
fam = getattr(families, d['family'])(**d.get('kw', {}))
opts = {'cfg': dict(clearance=12.0, park_margin=12.0, edge_margin=13.5, min_trans_deg=32.0), 'speed_limit': float(limit), 'w_speed': 0.5}
x = np.array(d['x'])
for sig in ((0.02, 0.012), (0.008, 0.005, 0.003)):
    x, f = optimize.run_cma_elitist(fam, x, sigmas=sig, maxfevals=fe, seed=3, opts=opts, h=4.0, n_steps=480)
ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=2.0, cfg=EvalConfig(n_steps=1440))
m = fam.build(x, name=name); r = ev.evaluate(m)
res = {k: v for k, v in r.items() if not k.startswith('_')}; res['feasible_final'] = bool(res['feasible'])
print(json.dumps(res))
json.dump({'id': did, 'rank': int(rank), 'kind': d['family'], 'name': name, 'tag': tagline, 'blurb': blurb, 'spec': m.spec, 'res': res,
           'x': x.tolist(), 'names': fam.names, 'family': d['family'], 'kw': d.get('kw', {}), 'links': m.spec['meta'].get('links'), 'joints': m.spec['meta'].get('joints')},
          open(f'results/designs/{did}.json', 'w'), indent=1)
