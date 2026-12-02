"""Polish a seed of one of the free-blade-size families in the rig (parking in any black band allowed).

usage: free_polish.py <family> <seed json> <index> <out tag> [evals] [sigma] [seed]
env:   PARK_ANY=0 to accept parking in the lower band only (default 1: any black band)
         ROBUST_W, ROBUST_ALLOW: tolerance-sensitivity penalty;  MC_T, MC_N, MC_W: worst rule shortfall over fixed build-error sets;  SPEED_LIMIT, W_SPEED: blade-tip speed cap;  CLEAR, EDGE, TRANS: strict margins
         ELITIST=1 for the never-worse local polish;  H, N: grid size (mm) and motor positions;  KW: json of family arguments
       STRICT=1: polish with slightly stricter margins (as finalize.py does)
"""
import sys, os, json, numpy as np
from wipersim import families, optimize

famname, src, k, tag = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
fe = int(sys.argv[5]) if len(sys.argv) > 5 else 60000
sg = float(sys.argv[6]) if len(sys.argv) > 6 else 0.02
seed = int(sys.argv[7]) if len(sys.argv) > 7 else 3
d = json.load(open(src)); row = d[k] if isinstance(d, list) else d
kw = dict(row.get('kw', {}))
if 'sign' in row:
    kw['sign'] = row['sign']
kw.update(json.loads(os.environ.get('KW', '{}')))
fam = getattr(families, famname)(**kw)
x0 = np.array(row['x'], float)
if len(x0) < len(fam.lo):               # seeds written before a parameter was added: the new ones start at zero
    x0 = np.concatenate([x0, np.zeros(len(fam.lo) - len(x0))])
x = fam.clip(x0)
PARK = int(os.environ.get('PARK_ANY', 1))        # 1: parked parts may sit on any black band; 0: lower band only
cfg = dict(park_any=PARK)
if os.environ.get('STRICT'):
    cfg.update(clearance=float(os.environ.get('CLEAR', 12.5)), park_margin=12.5, edge_margin=float(os.environ.get('EDGE', 14.0)),
               min_trans_deg=float(os.environ.get('TRANS', 32.0)))
opts = {'cfg': cfg, 'w_glass': 0.0}
if os.environ.get('ZT'):
    opts['zone_targets'] = dict(zip('ABC', [float(v) for v in os.environ['ZT'].split(',')])); opts['w_zone'] = 6.0
if os.environ.get('ROBUST_W'):       # penalty on blade-end movement (mm, RSS at +/-0.5 mm) above ROBUST_ALLOW
    opts['robust'] = {'allow': float(os.environ.get('ROBUST_ALLOW', 8.0)), 'w': float(os.environ['ROBUST_W']), 'n': 90}
if os.environ.get('MC_T'):           # also score the design built with MC_N fixed sets of dimension errors of +/- MC_T mm
    opts['mc'] = {'t': float(os.environ['MC_T']), 'n': int(os.environ.get('MC_N', 6)), 'w': float(os.environ.get('MC_W', 1.0)), 'h': 8.0, 'n_steps': 180,
                  'cfg': dict(park_any=PARK, clearance=5.0, park_margin=10.0, edge_margin=10.0, min_trans_deg=30.0)}
if os.environ.get('SPEED_LIMIT'):    # blade-tip speed cap, mm per radian of motor rotation
    opts.update({'speed_limit': float(os.environ['SPEED_LIMIT']), 'w_speed': float(os.environ.get('W_SPEED', 0.3))})
h = float(os.environ.get('H', 6.0)); n = int(os.environ.get('N', 240))
if os.environ.get('ELITIST'):
    x, f = optimize.run_cma_elitist(fam, x, sigmas=(sg, 0.6 * sg, 0.35 * sg), maxfevals=fe, seed=seed, opts=opts, h=h, n_steps=n)
else:
    x, f = optimize.run_cma(fam, x, sigma0=sg, maxfevals=fe, seed=seed, opts=opts, h=h, n_steps=n)
ev, m, r = optimize.report(fam, x, h=3.0, n_steps=720, opts={'cfg': dict(park_any=PARK)})
res = {kk: v for kk, v in r.items() if not kk.startswith('_')}
keys = ('cov_dlo', 'cov_glass', 'feasible', 'park_viol_mm', 'link_out_mm', 'blade_out_mm', 'min_clear_mm', 'min_trans_deg', 'zone_A', 'zone_B', 'zone_C')
print(tag, 'score %.4f' % f, {kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in res.items() if kk in keys},
      'extra_pen %.4f' % m.spec['meta'].get('extra_penalty', 0.0))
from wipersim.robust import sensitivity
rss = sensitivity(fam, x)[0]
print('sensitivity rss %.1f mm' % rss, 'tip speed', [round(v) for v in res['max_tip_speed_mm_per_rad']])
print(dict(zip(fam.names, [round(float(v), 1) for v in x])))
json.dump({'family': famname, 'kw': kw, 'x': [float(v) for v in x], 'score': float(f), 'res': res, 'cfg': {'park_any': PARK}}, open(f'runs/{tag}.json', 'w'))
