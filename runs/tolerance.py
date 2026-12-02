"""Manufacturing-tolerance check of the final designs.

Every length and pivot coordinate of a design gets a uniform random error of +/- t mm and every
angle +/- 0.4 t degrees (t = 0.5, 0.25, 0.1, 0.05), and the rig is re-run.  A tolerance level
passes when, in every sample, the wipers still do not touch, each blade stays on the glass and
the linkage still assembles.  The loosest passing level is the build accuracy the design needs.
`needs_mm_hidden` is the loosest level at which, in addition, no parked blade or arm shows over the
see-through area in any sample (it matters most for the designs that park on the narrow side bands).
Also records the root-sum-square blade-end movement at t = 0.5 mm (wipersim/robust.py).

usage: tolerance.py <design id> [<design id> ...]      env SAMPLES (default 150)
writes results/tolerance.json
"""
import sys, json, os, numpy as np
from wipersim import families
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.linkage import Mechanism, mirror_spec
from wipersim.robust import sensitivity, as_built

LEVELS = (0.5, 0.25, 0.1, 0.05)
n = int(os.environ.get('SAMPLES', 150))
ws = Windshield(); families.set_windshield(ws)
_evs = {}
OUT = os.environ.get('TOL_OUT', 'results/tolerance.json')
try:
    allr = json.load(open(OUT))
except Exception:
    allr = {}
for did in sys.argv[1:]:
    d = json.load(open(f'results/designs/{did}.json'))
    if 'x' not in d or d.get('family') == 'CamArticulated':     # an ideal fold joint has no parts to mis-build
        continue
    fam = getattr(families, d.get('family') or d['spec']['meta']['family'])(**d.get('kw', {}))
    key_ = json.dumps(d.get('cfg', {}), sort_keys=True)       # side-band parking designs carry cfg = {park_any: 1}
    if key_ not in _evs:
        _evs[key_] = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720, **d.get('cfg', {})))
    ev = _evs[key_]
    build, x0, names, kinds = as_built(fam, d['x'])
    is_ang = np.array([k == 'ang' for k in kinds]); active = np.array([k != 'none' for k in kinds])
    mirrored = bool(d['spec']['meta'].get('mirrored'))
    def run(x):
        m = build(x)
        if mirrored: m = Mechanism.from_spec(mirror_spec(m.spec))
        return ev.evaluate(m)
    edge = ev.cfg.edge_margin
    out = {'design': did, 'samples': n, 'rss_mm_at_0.5': sensitivity(fam, d['x'])[0], 'levels': {}, 'needs_mm': None, 'needs_mm_hidden': None}
    for t in LEVELS:
        rng = np.random.default_rng(0); rows = []
        for k in range(n):
            x = x0 + active * np.where(is_ang, rng.uniform(-0.4 * t, 0.4 * t, len(x0)), rng.uniform(-t, t, len(x0)))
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
        lv['shows_frac'] = float((a[:, 4] < 0).mean()); lv['pass_hidden'] = bool(lv['pass'] and lv['shows_frac'] == 0.0)
        out['levels'][str(t)] = lv
        if lv['pass'] and out['needs_mm'] is None:
            out['needs_mm'] = t
        if lv['pass_hidden'] and out['needs_mm_hidden'] is None:
            out['needs_mm_hidden'] = t
        print(did, 't', t, 'pass', lv['pass'], 'cov', [round(100 * v, 1) for v in lv['cov_dlo']], 'gap min %.1f' % lv['min_gap_mm'][0],
              'inside edge min %.1f' % lv['blade_inside_edge_mm'][0], 'park min %.1f' % lv['park_margin_mm'][0], 'trans min %.1f' % lv['min_trans_deg'], flush=True)
    # second analysis for cam designs: the cam, the roller arm and the spacing between motor shaft and
    # follower pivot are one machined unit held to +/-0.05 mm (0.02 deg); everything else, including
    # where that unit sits in the car, gets +/- t.
    if hasattr(fam, 'CAM_UNIT'):
        U = fam.CAM_UNIT; out['cam_unit_levels'] = {}; out['needs_mm_with_precise_cam_unit'] = None
        for t in LEVELS:
            rng = np.random.default_rng(1); rows = []
            for k in range(n):
                x = x0.copy()
                for i, nm in enumerate(names):
                    if nm in U['replaced'] or (kinds[i] == 'none' and nm not in U['placement'] and nm not in U['len']):
                        continue
                    if nm in U['len']: x[i] += rng.uniform(-0.05, 0.05)
                    elif nm in U['ang']: x[i] += rng.uniform(-0.02, 0.02)
                    elif nm in U['placement']: x[i] += rng.uniform(-t, t)
                    elif kinds[i] == 'ang': x[i] += rng.uniform(-0.4 * t, 0.4 * t)
                    else: x[i] += rng.uniform(-t, t)
                r = run(x)
                rows.append([r['assembled'], r['cov_dlo'], r['min_clear_mm'], edge - r['blade_out_mm'] if r['blade_out_mm'] > 0 else edge, -r['park_viol_mm']])
            a = np.array(rows, float)
            lv = {'cov_dlo': [float(a[:, 1].min()), float(np.median(a[:, 1])), float(a[:, 1].max())], 'min_gap_mm': float(a[:, 2].min()),
                  'blade_inside_edge_mm': float(a[:, 3].min()), 'park_margin_mm': float(a[:, 4].min()),
                  'pass': bool(a[:, 0].all() and (a[:, 2] > 0).all() and (a[:, 3] > 0).all())}
            out['cam_unit_levels'][str(t)] = lv
            if lv['pass'] and out['needs_mm_with_precise_cam_unit'] is None:
                out['needs_mm_with_precise_cam_unit'] = t
            print(did, 'precise cam unit, rest t', t, 'pass', lv['pass'], 'gap min %.1f inside edge min %.1f park min %.1f' % (lv['min_gap_mm'], lv['blade_inside_edge_mm'], lv['park_margin_mm']), flush=True)
    allr[did] = out
    json.dump(allr, open(OUT, 'w'), indent=1)
    if OUT == 'results/tolerance.json':      # the viewer reads the summary from the design file
        d['tol'] = {'needs_mm': out['needs_mm'], 'rss_mm': out['rss_mm_at_0.5'], 'needs_mm_precise_cam': out.get('needs_mm_with_precise_cam_unit'),
                    'needs_mm_hidden': out['needs_mm_hidden']}
        json.dump(d, open(f'results/designs/{did}.json', 'w'), indent=1)
    print(did, 'rss at 0.5 mm: %.1f mm; build accuracy needed: +/- %s mm (parked parts also stay hidden: +/- %s mm)' % (out['rss_mm_at_0.5'], out['needs_mm'], out['needs_mm_hidden']), flush=True)
