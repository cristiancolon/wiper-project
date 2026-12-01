"""Re-polish the cam-steered variant with a cap on blade-tip speed (coverage vs speed trade-off)."""
import sys, json, numpy as np
from wipersim import families, optimize
from wipersim.render import render_design
src = sys.argv[1]; tag = sys.argv[2]; limit = float(sys.argv[3]); fe = int(sys.argv[4]) if len(sys.argv) > 4 else 30000
d = json.load(open(f'runs/{src}.json'))
fam = families.CamArticulated(**d['kw'])
opts = {'speed_limit': limit, 'w_speed': 0.5}
x = np.array(d['x'])
for sg in (0.05, 0.02):
    x, f = optimize.run_cma(fam, x, sigma0=sg, maxfevals=fe // 2, seed=5, opts=opts)
    print('CMA', sg, f, flush=True)
ev2, m, r = optimize.report(fam, x)
m.spec['name'] = tag
json.dump({'family': 'CamArticulated', 'kw': d['kw'], 'x': x.tolist(), 'names': fam.names,
           'res': {k: v for k, v in r.items() if not k.startswith('_')}, 'spec': m.spec}, open(f'runs/{tag}.json', 'w'), indent=1)
render_design(ev2, m, f'runs/{tag}.png')
print(json.dumps({k: v for k, v in r.items() if not k.startswith('_')}))
