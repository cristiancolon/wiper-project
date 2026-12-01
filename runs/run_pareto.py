"""Trace coverage against tolerance sensitivity for a design: maximise  coverage - lam * (rss - 6 mm)
for increasing lam, each stage an elitist polish started from the previous one (exact rig).

usage: run_pareto.py <src json> <out tag> <evals/stage> <lam1> <lam2> ...
"""
import sys, json, numpy as np
from wipersim import families, optimize
from wipersim.robust import sensitivity

src, tag, fe = sys.argv[1], sys.argv[2], int(sys.argv[3])
lams = [float(v) for v in sys.argv[4:]]
d = json.load(open(src))
fam = getattr(families, d['family'])(**d.get('kw', {}))
x = np.array(d['x'], float)
base = {'cfg': dict(clearance=12.5, park_margin=12.5, edge_margin=14.0, min_trans_deg=34.0),
        'zone_targets': {'A': 0.82, 'B': 0.95, 'C': 0.995}, 'w_zone': 6.0,
        'mirror': bool(d.get('spec', {}).get('meta', {}).get('mirrored') or d.get('mirrored'))}
front = []
for k, lam in enumerate(lams):
    opts = dict(base, robust={'allow': 6.0, 'w': lam})
    x, f = optimize.run_cma_elitist(fam, x, sigmas=(0.012, 0.006, 0.003), maxfevals=fe, seed=21 + k, opts=opts, h=4.0, n_steps=480, verbose=False)
    rss = sensitivity(fam, x)[0]
    ev, m, r = optimize.report(fam, x, h=4.0, n_steps=480)
    print('lam %.4f -> cov %.2f rss %.1f clear %.1f park %.1f out %.1f trans %.1f zones %s feasible %s' % (
        lam, 100 * r['cov_dlo'], rss, r['min_clear_mm'], r['park_viol_mm'], r['blade_out_mm'], r['min_trans_deg'],
        [round(100 * r['zone_' + z], 1) for z in 'ABC'], r['feasible']), flush=True)
    front.append({'lam': lam, 'cov_dlo': r['cov_dlo'], 'rss': rss, 'x': x.tolist(), 'feasible': bool(r['feasible'])})
    json.dump({'family': d['family'], 'kw': d.get('kw', {}), 'mirrored': base['mirror'], 'front': front}, open(f'runs/{tag}.json', 'w'))
