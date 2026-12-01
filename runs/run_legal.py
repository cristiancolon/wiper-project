"""Re-polish a finished design so that it also meets the legal vision areas (and optionally a tip-speed cap).

usage: run_legal.py <src id> <new id> <rank> "<name>" "<tag line>" "<blurb>" [evals] [speed limit mm/rad]
The design is scored in the orientation stored in results/designs/<src>.json (mirrored or not).
Elitist: the result is never worse than the start under the same objective.
"""
import sys, json, numpy as np
from wipersim import families, optimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.linkage import Mechanism, mirror_spec
from wipersim.render import render_design

src, did, rank, name, tagline, blurb = sys.argv[1:7]
fe = int(sys.argv[7]) if len(sys.argv) > 7 else 5000
d = json.load(open(f'results/designs/{src}.json'))
fam = getattr(families, d['family'])(**d.get('kw', {}))
mirrored = bool(d['spec']['meta'].get('mirrored'))
opts = {'cfg': dict(clearance=12.5, park_margin=12.5, edge_margin=14.0, min_trans_deg=32.0),
        'zone_targets': {'A': 0.82, 'B': 0.95, 'C': 0.995}, 'w_zone': 6.0, 'mirror': mirrored}
import os
if os.environ.get('ZT'):
    opts['zone_targets'] = dict(zip('ABC', [float(v) for v in os.environ['ZT'].split(',')]))
if os.environ.get('PEN_SCALE'):
    opts['pen_scale'] = float(os.environ['PEN_SCALE'])
if len(sys.argv) > 8:
    opts.update(speed_limit=float(sys.argv[8]), w_speed=0.5)
x = np.array(d['x'])
if not os.environ.get('FINE'):      # FINE=1: only the fine-resolution stage (repairs brief overruns between coarse time steps)
    for sig in ((0.02, 0.012), (0.008, 0.005, 0.003)):
        x, f = optimize.run_cma_elitist(fam, x, sigmas=sig, maxfevals=fe, seed=5, opts=opts, h=4.0, n_steps=480)
    x, f = optimize.run_cma_elitist(fam, x, sigmas=(0.004, 0.002), maxfevals=fe, seed=6, opts=opts, h=3.0, n_steps=720)
x, f = optimize.run_cma_elitist(fam, x, sigmas=(0.004, 0.002, 0.001), maxfevals=max(600, fe // 3), seed=8, opts=opts, h=3.0, n_steps=1440)
ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=2.0, cfg=EvalConfig(n_steps=1440))
m = fam.build(x, name=name)
if mirrored:
    m = Mechanism.from_spec(mirror_spec(m.spec))
r = render_design(ev, m, f'results/{did}.png', title=name)
res = {k: v for k, v in r.items() if not k.startswith('_')}; res['feasible_final'] = bool(res['feasible'])
print(did, 'dlo %.2f' % (100 * res['cov_dlo']), 'A/B/C', [round(100 * res['zone_' + k], 1) for k in 'ABC'], 'feasible', res['feasible'],
      'clear %.1f park %.1f out %.1f trans %.1f tip %.0f' % (res['min_clear_mm'], res['park_viol_mm'], res['blade_out_mm'], res['min_trans_deg'], max(res['max_tip_speed_mm_per_rad'])))
json.dump({'id': did, 'rank': int(rank), 'kind': d['family'], 'name': name, 'tag': tagline, 'blurb': blurb, 'spec': m.spec, 'res': res,
           'x': x.tolist(), 'names': fam.names, 'family': d['family'], 'kw': d.get('kw', {}),
           'links': m.spec['meta'].get('links'), 'joints': m.spec['meta'].get('joints')},
          open(f'results/designs/{did}.json', 'w'), indent=1)
