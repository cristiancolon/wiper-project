"""How still the parked blades are: blade-end movement away from the parked pose over one motor turn.

usage: rest_motion.py [design id ...]      (default: twin_toggle twin_max twin_still)
env:   SAMPLES (default 100): as-built samples per tolerance level (+/- 0.1 and 0.25 mm, angles +/- 0.4 t degrees,
       drawn as in tolerance.py)
Writes results/rest_motion.json with, per design and blade (the larger of the two blade ends is used):
  still_1mm_deg    width of the motor-angle range around the park angle in which the blade stays within 1 mm
                   of its parked pose
  still_0p1mm_deg  the same within 0.1 mm
  backoff_mm       largest excursion after which the blade comes back to within 1 mm of its parked pose
                   before its sweep: for the toggle drives, how far the waiting blade backs off and returns
  window_mm        dwell drives only: largest movement inside the drive's rest window
  curve_mm         movement against motor angle, every 0.5 degree from the park angle
and, per tolerance level, the worst and median of these over the as-built samples.
"""
import sys, os, json, numpy as np
from wipersim import families
from wipersim.linkage import compile_spec, solve_points
from wipersim.robust import as_built

ids = sys.argv[1:] or ['twin_toggle', 'twin_max', 'twin_still']
NS = int(os.environ.get('SAMPLES', 100))


def measure(spec, n=7200):
    c = compile_spec(spec)
    park = float(c.park_phi)
    phis = np.radians(np.arange(n) * 360.0 / n)
    pts, ok, _, _ = solve_points(c.ops, c.par, np.concatenate([[park], park + phis]), c.aux)
    if not ok.all():
        return None
    deg = np.arange(n) * 360.0 / n                         # motor angle after the park angle
    sdeg = (deg + 180.0) % 360.0 - 180.0
    win = spec['meta'].get('rest_window_deg')
    rows = []
    for k, (ia, ib) in enumerate(c.blades):
        d = np.maximum(np.linalg.norm(pts[1:, ia] - pts[0, ia], axis=1), np.linalg.norm(pts[1:, ib] - pts[0, ib], axis=1))

        def still(lim):
            a = 0
            while a < n and d[a] < lim: a += 1              # forwards from park
            b = 0
            while b < n and d[-1 - b] < lim: b += 1         # backwards from park
            return (a + b) * 360.0 / n
        far = int(np.argmax(d))                             # far point of the sweep
        back = 0.0
        for seq in (d[:far + 1], d[far + 1:][::-1]):        # both ways in time from the park angle
            back_i = np.nonzero((seq < 1.0) & (np.diff(seq, prepend=seq[0]) < 0))[0]     # coming back, within 1 mm
            if len(back_i):
                back = max(back, float(seq[:back_i[-1] + 1].max()))
        r = {'blade': k, 'still_1mm_deg': still(1.0), 'still_0p1mm_deg': still(0.1), 'backoff_mm': back,
             'window_mm': None, 'curve_mm': [round(float(v), 3) for v in d[::n // 720]]}
        if win:                                             # left blade: the window; right blade: its mirror in time
            lo, hi = win if k == 0 else (-win[1], -win[0])
            r['window_mm'] = float(d[(sdeg >= lo) & (sdeg <= hi)].max())
        rows.append(r)
    return rows


out = {}
for did in ids:
    D = json.load(open(f'results/designs/{did}.json'))
    rows = measure(D['spec'])
    out[did] = {'nominal': rows, 'as_built': {}}
    for r in rows:
        print(did, 'blade', r['blade'], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ('curve_mm', 'blade')})
    fam = getattr(families, D['family'])(**D.get('kw', {}))
    build, x0, names, kinds = as_built(fam, D['x'])
    is_ang = np.array([k == 'ang' for k in kinds]); active = np.array([k != 'none' for k in kinds])
    for t in (0.1, 0.25):
        rng = np.random.default_rng(0); S = []
        for _ in range(NS):
            e = x0 + active * np.where(is_ang, rng.uniform(-0.4 * t, 0.4 * t, len(x0)), rng.uniform(-t, t, len(x0)))
            m = build(e)
            rr = measure(m.spec, 3600)
            if rr is None:
                continue
            S.append([[r['still_1mm_deg'], r['backoff_mm'], r['window_mm'] if r['window_mm'] is not None else np.nan] for r in rr])
        S = np.array(S, float)                              # (samples, blades, 3)
        lv = {'samples': int(len(S)), 'still_1mm_deg_min': float(S[:, :, 0].min()), 'still_1mm_deg_median': float(np.median(S[:, :, 0])),
              'backoff_mm_max': float(S[:, :, 1].max()), 'backoff_mm_median': float(np.median(S[:, :, 1]))}
        if not np.isnan(S[:, :, 2]).all():
            lv.update({'window_mm_max': float(np.nanmax(S[:, :, 2])), 'window_mm_median': float(np.nanmedian(S[:, :, 2]))})
        out[did]['as_built'][str(t)] = lv
        print(did, 'as built +/-', t, {k: round(v, 2) for k, v in lv.items()}, flush=True)
json.dump(out, open('results/rest_motion.json', 'w'))
