"""Polish a run with slightly stricter margins, then verify at fine resolution with the nominal rules.

usage: finalize.py <run tag> <design id> <rank> "<name>" "<tag line>" "<blurb>" [polish evals]
env:   ELITIST, SPEED_LIMIT, ROBUST_W, ZT, MIRROR as below;  PARK_ANY=1 for designs that park on the side bands
"""
import sys, json, math, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.render import render_design

run, did, rank, name, tagline, blurb = sys.argv[1:7]
fe = int(sys.argv[7]) if len(sys.argv) > 7 else 12000
d = json.load(open(f'runs/{run}.json'))
fam = getattr(families, d['family'])(**d.get('kw', {}))
x = np.array(d['x'])
import os
cfgx = dict(park_any=1) if os.environ.get('PARK_ANY') else {}     # PARK_ANY=1: parked parts may sit in any black band (sides too)
strict = {'cfg': dict(clearance=12.5, park_margin=12.5, edge_margin=14.0, min_trans_deg=32.0, **cfgx)}
if os.environ.get('SPEED_LIMIT'):
    strict.update({'speed_limit': float(os.environ['SPEED_LIMIT']), 'w_speed': 0.5})
if os.environ.get('ROBUST_W'):       # soft penalty on tolerance sensitivity (mm of blade-end movement above 8 mm)
    strict['robust'] = {'allow': 8.0, 'w': float(os.environ['ROBUST_W'])}
if os.environ.get('ZT'):             # wiped fractions of legal areas A, B, C to reach
    strict['zone_targets'] = dict(zip('ABC', [float(v) for v in os.environ['ZT'].split(',')])); strict['w_zone'] = 6.0
if os.environ.get('MIRROR'):         # score the left-right mirror image (the orientation the design is used in)
    strict['mirror'] = True
if fe > 0:
    if os.environ.get('ELITIST'):
        x, f = optimize.run_cma_elitist(fam, x, maxfevals=fe, seed=7, opts=strict, h=3.0, n_steps=720)
    else:
        x, f = optimize.run_cma(fam, x, sigma0=0.012, maxfevals=fe, seed=7, opts=strict, h=3.0, n_steps=720)
    print('polished score', f)
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=2.0, cfg=EvalConfig(n_steps=1440, **cfgx))
m = fam.build(x, name=name)
r = render_design(ev, m, f'results/{did}.png', title=name)
res = {k: v for k, v in r.items() if not k.startswith('_')}
res['feasible_final'] = bool(res['feasible'])
print(json.dumps(res))
json.dump({'id': did, 'rank': int(rank), 'kind': d['family'], 'name': name, 'tag': tagline, 'blurb': blurb,
           'spec': m.spec, 'res': res, 'x': x.tolist(), 'names': fam.names, 'family': d['family'], 'kw': d.get('kw', {}),
           'links': m.spec['meta'].get('links'), 'joints': m.spec['meta'].get('joints'), 'cfg': cfgx},
          open(f'results/designs/{did}.json', 'w'), indent=1)
