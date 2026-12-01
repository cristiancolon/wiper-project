"""Cam-steered fold variant: start from a pose-level solution, add the real crank-rocker sweep, polish."""
import sys, json, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.render import render_design
src = sys.argv[1]; H = sys.argv[2]; tag = sys.argv[3]; fe = int(sys.argv[4]) if len(sys.argv) > 4 else 25000
d = json.load(open(f'runs/{src}.json'))[H]; xi = np.array(d['x'])
fam = families.CamArticulated(H=int(H))
ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
best = None
for mx, md in ((xi[0] - 260, 160), (xi[0] - 320, 260), (xi[0] + 260, 200), (xi[0] - 150, 320)):
    x = np.concatenate([[xi[0], xi[1], mx, md, xi[2], xi[3], xi[4], xi[5], 70.0, xi[6], xi[7], xi[8], xi[9]], xi[10:]])
    r = ev.evaluate(fam.build(fam.clip(x)))
    sc = r['cov_dlo'] + 0.15 * r['cov_glass'] - ev.penalty(r)
    print('seed motor', mx, md, 'score', round(sc, 3), 'cov', round(r['cov_dlo'], 3), 'trans', round(r['min_trans_deg'], 1), flush=True)
    if best is None or sc > best[0]: best = (sc, fam.clip(x))
x, f = optimize.run_cma(fam, best[1], sigma0=0.02, maxfevals=fe, seed=3)
print('CMA', f, flush=True)
ev2, m, r = optimize.report(fam, x)
m.spec['name'] = tag
json.dump({'family': 'CamArticulated', 'kw': {'H': int(H)}, 'x': x.tolist(), 'names': fam.names,
           'res': {k: v for k, v in r.items() if not k.startswith('_')}, 'spec': m.spec}, open(f'runs/{tag}.json', 'w'), indent=1)
render_design(ev2, m, f'runs/{tag}.png')
print(json.dumps({k: v for k, v in r.items() if not k.startswith('_')}))
