"""Make a finished design tolerant of manufacturing errors, keeping as much coverage as possible.

The blade-end movement caused by +/-0.5 mm on every length and pivot coordinate and +/-0.2 deg
on every angle (root-sum-square, worst motor angle; wipersim/robust.py) is pushed below an
allowance in stages.  Each stage is an elitist CMA-ES polish in the exact rig.

usage: run_robust.py <src json (results/designs/<id>.json or runs/<tag>.json)> <out tag> <evals/stage> <allow1> <allow2> ...
writes runs/<out tag>.json  (family, kw, x, score) after every stage
"""
import sys, json, numpy as np
from wipersim import families, optimize
from wipersim.robust import sensitivity

src, tag, fe = sys.argv[1], sys.argv[2], int(sys.argv[3])
allows = [float(v) for v in sys.argv[4:]]
d = json.load(open(src))
fam = getattr(families, d['family'])(**d.get('kw', {}))
x = np.array(d['x'], float)
base = {'cfg': dict(clearance=12.5, park_margin=12.5, edge_margin=14.0, min_trans_deg=34.0),
        'zone_targets': {'A': 0.82, 'B': 0.95, 'C': 0.995}, 'w_zone': 6.0,
        'mirror': bool(d.get('spec', {}).get('meta', {}).get('mirrored'))}
print('start sensitivity rss %.1f mm' % sensitivity(fam, x)[0], flush=True)
for k, allow in enumerate(allows):
    opts = dict(base, robust={'allow': allow, 'w': 0.02})
    last = k == len(allows) - 1
    x, f = optimize.run_cma_elitist(fam, x, sigmas=(0.03, 0.015, 0.008) if not last else (0.015, 0.008, 0.004, 0.002),
                                    maxfevals=fe, seed=11 + k, opts=opts, h=4.0, n_steps=480)
    rss = sensitivity(fam, x)[0]
    ev, m, r = optimize.report(fam, x, h=4.0, n_steps=480)
    print('allow %.0f -> score %.4f cov %.2f rss %.1f clear %.1f park %.1f out %.1f trans %.1f feasible %s' % (
        allow, f, 100 * r['cov_dlo'], rss, r['min_clear_mm'], r['park_viol_mm'], r['blade_out_mm'], r['min_trans_deg'], r['feasible']), flush=True)
    json.dump({'family': d['family'], 'kw': d.get('kw', {}), 'x': x.tolist(), 'score': f, 'allow': allow, 'rss': rss,
               'cov_dlo': r['cov_dlo'], 'mirrored': base['mirror']}, open(f'runs/{tag}.json', 'w'))
