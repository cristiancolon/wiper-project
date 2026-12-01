"""Manufacturing-tolerance check of the final designs.

Every length and pivot coordinate of a design gets a uniform random error of +/- t mm and every
angle +/- 0.4 t degrees (t = 0.5, 0.25, 0.1, 0.05), and the rig is re-run.  A tolerance level
passes when, in every sample, the wipers still do not touch, each blade stays on the glass and
the linkage still assembles.  The loosest passing level is the build accuracy the design needs.
Also records the root-sum-square blade-end movement at t = 0.5 mm (wipersim/robust.py).

usage: tolerance.py <design id> [<design id> ...]      env SAMPLES (default 150)
writes results/tolerance.json
"""
import sys, json, os, numpy as np
from wipersim import families
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.linkage import Mechanism, mirror_spec
from wipersim.robust import sensitivity, tolerance_vector, ANGLE_KEYS

LEVELS = (0.5, 0.25, 0.1, 0.05)
n = int(os.environ.get('SAMPLES', 150))
ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
OUT = os.environ.get('TOL_OUT', 'results/tolerance.json')
try:
    allr = json.load(open(OUT))
except Exception:
    allr = {}
for did in sys.argv[1:]:
    d = json.load(open(f'results/designs/{did}.json'))
    if 'x' not in d or d.get('family', '').startswith('Cam'):
        continue
    fam = getattr(families, d.get('family') or d['spec']['meta']['family'])(**d.get('kw', {}))
    names = d['names']; x0 = np.array(d['x'], float)
    is_ang = np.array([any(a in nm for a in ANGLE_KEYS) for nm in names])
    mirrored = bool(d['spec']['meta'].get('mirrored'))
    def run(x):
        m = fam.build(x)
        if mirrored: m = Mechanism.from_spec(mirror_spec(m.spec))
        return ev.evaluate(m)
    edge = ev.cfg.edge_margin
    out = {'design': did, 'samples': n, 'rss_mm_at_0.5': sensitivity(fam, x0)[0], 'levels': {}, 'needs_mm': None}
    for t in LEVELS:
        rng = np.random.default_rng(0); rows = []
        for k in range(n):
            x = x0 + np.where(is_ang, rng.uniform(-0.4 * t, 0.4 * t, len(x0)), rng.uniform(-t, t, len(x0)))
            r = run(x)
            rows.append([r['assembled'], r['cov_dlo'], r['min_clear_mm'], edge - r['blade_out_mm'] if r['blade_out_mm'] > 0 else edge,
                         -r['park_viol_mm'], r['min_trans_deg'], r['zone_B'], r['zone_C']])
        a = np.array(rows, float)
        lv = {'assembled_frac': float(a[:, 0].mean()), 'cov_dlo': [float(a[:, 1].min()), float(np.median(a[:, 1])), float(a[:, 1].max())],
              'min_gap_mm': [float(a[:, 2].min()), float(np.median(a[:, 2]))],
              'blade_inside_edge_mm': [float(a[:, 3].min()), float(np.median(a[:, 3]))],
              'park_margin_mm': [float(a[:, 4].min()), float(np.median(a[:, 4]))],
              'min_trans_deg': float(a[:, 5].min()), 'zone_B_min': float(a[:, 6].min()), 'zone_C_min': float(a[:, 7].min()),
              'touch_frac': float((a[:, 2] <= 0).mean()), 'off_glass_frac': float((a[:, 3] <= 0).mean())}
        lv['pass'] = bool(lv['assembled_frac'] == 1.0 and lv['touch_frac'] == 0.0 and lv['off_glass_frac'] == 0.0)
        out['levels'][str(t)] = lv
        if lv['pass'] and out['needs_mm'] is None:
            out['needs_mm'] = t
        print(did, 't', t, 'pass', lv['pass'], 'cov', [round(100 * v, 1) for v in lv['cov_dlo']], 'gap min %.1f' % lv['min_gap_mm'][0],
              'inside edge min %.1f' % lv['blade_inside_edge_mm'][0], 'park min %.1f' % lv['park_margin_mm'][0], 'trans min %.1f' % lv['min_trans_deg'], flush=True)
    allr[did] = out
    json.dump(allr, open(OUT, 'w'), indent=1)
    print(did, 'rss at 0.5 mm: %.1f mm; build accuracy needed: +/- %s mm' % (out['rss_mm_at_0.5'], out['needs_mm']), flush=True)
