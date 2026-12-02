"""Upper bounds for one blade carried along a circular arc (pivot below = frown path, pivot above = smile path),
with blade direction = vertical + kappa * (arm angle).  kappa = 1 is a plain arm, kappa = 0 a parallelogram."""
import math, itertools, numpy as np, json
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, sweep_raster, _bilinear
ws = Windshield(); ev = Evaluator(ws, h=8.0, cfg=EvalConfig(n_steps=8)); g = ev.grid
W = g.w * g.dlo; DLO = W.sum()
sdfv = np.vectorize(lambda x, y: _bilinear(g.sdf_glass, g.u0, g.v0, g.h, x, y, -1e6))
def poses(cy, R, f, kappa, L, n=121, pmax=math.radians(85)):
    """centre (0, cy); attachment at distance R from it; cy < 0: arm points up (frown); cy > 0: arm hangs down (smile)"""
    up = 1.0 if cy < 0 else -1.0
    psi = np.linspace(-pmax, pmax, n)
    att = np.stack([R * np.sin(psi), cy + up * R * np.cos(psi)], 1)
    ang = math.pi / 2 - up * kappa * psi           # frown: plain arm blade leans with the arm; smile: leans the other way
    d = np.stack([np.cos(ang), np.sin(ang)], 1)
    lo = att - f * L * d; hi = att + (1 - f) * L * d
    ok = np.ones(n, bool)
    for t in np.linspace(0, 1, 9):
        p = lo + t * (hi - lo); ok &= sdfv(p[:, 0], p[:, 1]) >= 12.0
    # largest contiguous run of valid poses containing the middle
    mid = n // 2
    if not ok[mid]: return None
    i0 = mid
    while i0 > 0 and ok[i0 - 1]: i0 -= 1
    i1 = mid
    while i1 < n - 1 and ok[i1 + 1]: i1 += 1
    pts = np.stack([lo[i0:i1 + 1], hi[i0:i1 + 1]], 1)
    return pts
def cov(pts):
    m = sweep_raster(np.ascontiguousarray(pts), np.array([[0, 1]]), g.nv, g.nu, g.u0, g.v0, g.h, 0.0)
    return float((W * m.any(axis=0)).sum() / DLO)
best = {}
for name, cys in (('pivot below the glass (frown)', (-60, -200, -500, -1000, -2000, -4000)), ('virtual pivot above (smile)', (1200, 1538, 2000, 2600, 3400, 4200))):
    b = None
    for cy, f, kappa, L in itertools.product(cys, (0.0, 0.5, 1.0), (0.0, 0.25, 0.5, 0.75, 1.0), (500, 600, 700, 760, 820, 900, 1000)):
        for h_att in ((60, 150, 250, 400, 550, 700, 850) ):
            R = abs(h_att - cy)                     # attachment height at the centre pose = h_att
            p = poses(cy, R, f, kappa, L)
            if p is None or len(p) < 3: continue
            c = cov(p)
            if b is None or c > b[0]: b = (c, dict(cy=cy, R=R, attach_frac=f, kappa=kappa, L=L, att_height_centre=h_att, end_lo=p[0, 0].round().tolist(), end_hi=p[0, 1].round().tolist()))
    best[name] = b; print(name, 'best coverage %.1f%%' % (100 * b[0]), b[1], flush=True)
    # also the best with kappa fixed
    for kf in (0.0, 1.0):
        bb = None
        for cy, f, L, h_att in itertools.product(cys, (0.0, 0.5, 1.0), (500, 600, 700, 760, 820, 900, 1000), (60, 150, 250, 400, 550, 700, 850)):
            p = poses(cy, abs(h_att - cy), f, kf, L)
            if p is None or len(p) < 3: continue
            c = cov(p)
            if bb is None or c > bb[0]: bb = (c, dict(cy=cy, attach_frac=f, L=L, att_height_centre=h_att))
        print('   kappa', kf, '%.1f%%' % (100 * bb[0]), bb[1], flush=True)
json.dump({k: [v[0], v[1]] for k, v in best.items()}, open('/tmp/claude-0/-home-user-wiper-project/54fac563-ab22-58c9-8822-7bcbc85c62c1/scratchpad/slide/arcbound.json', 'w'))
