"""Upper bound for two mirror-image upright blades whose strokes are STAGGERED in time.

Each blade is carried along a circular arc about a centre below the glass and parks along its own
pillar inside the side black band.  The left blade is at its outermost position `lam` degrees of
motor rotation before the park angle and the right blade as long after it, so the two reach the
middle of the glass one after the other and each may travel past the middle.  The travel along the
arc follows u**2 with u = (1 - cos)/2: the motion of a rocker driven through a toggle, which stays
close to its end position for a long time.  At the park angle both blades must lie in the black band;
at every motor angle they must stay 30 mm apart (centre lines).  Random search, then refinement.

usage: twin_stagger_bound.py [seconds] [out json]      env MAXR: longest arm allowed (mm)
"""
import sys, os, math, json, time
import numpy as np
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, sweep_raster

secs = float(sys.argv[1]) if len(sys.argv) > 1 else 400.0
out = sys.argv[2] if len(sys.argv) > 2 else 'runs/twin_stagger_bound.json'
MAXR = float(os.environ.get('MAXR', 1e9))
ws = Windshield(); ev = Evaluator(ws, h=8.0, cfg=EvalConfig(n_steps=8)); g = ev.grid
W = g.w * g.dlo; DLO = W.sum()
S = g.sdf_glass; SD = g.sdf_dlo


def bil(A, x, y):
    fx = (x - g.u0) / g.h - 0.5; fy = (y - g.v0) / g.h - 0.5
    i = np.clip(np.floor(fx).astype(int), 0, g.nu - 2); j = np.clip(np.floor(fy).astype(int), 0, g.nv - 2)
    tx = np.clip(fx - i, 0, 1); ty = np.clip(fy - j, 0, 1)
    v = (A[j, i] * (1 - tx) + A[j, i + 1] * tx) * (1 - ty) + (A[j + 1, i] * (1 - tx) + A[j + 1, i + 1] * tx) * ty
    o = (fx < -1) | (fx > g.nu) | (fy < -1) | (fy > g.nv)
    return np.where(o, -1e6, v)


T = np.linspace(0, 1, 11)
PH = np.linspace(0, 2 * math.pi, 72, endpoint=False)


def seg_dist(p1, q1, p2, q2):
    """min distance between segments p1q1 and p2q2 (arrays [n,2]) by sampling"""
    a = p1[:, None, :] + T[None, :, None] * (q1 - p1)[:, None, :]
    b = p2[:, None, :] + T[None, :, None] * (q2 - p2)[:, None, :]
    d = np.linalg.norm(a[:, :, None, :] - b[:, None, :, :], axis=-1)
    return d.reshape(len(p1), -1).min(1)


def trial(cx, cy, R, f, kappa, d0, L, psi0, travel, lam, n=97, best=0.0):
    """left blade: carrier point = c + R (sin psi, cos psi); psi from psi0 (park) clockwise by `travel` rad"""
    def pose(s):
        psi = psi0 + s * travel
        att = np.stack([cx + R * np.sin(psi), cy + R * np.cos(psi)], 1)
        ang = math.radians(d0) - kappa * (psi - psi0)
        d = np.stack([np.cos(ang), np.sin(ang)], 1)
        return att - f * L * d, att + (1 - f) * L * d
    lo, hi = pose(np.linspace(0, 1, n))
    P = lo[:, None, :] + T[None, :, None] * (hi - lo)[:, None, :]
    if bil(S, P[..., 0], P[..., 1]).min() < 12.0:
        return None
    spark = (0.5 * (1 - math.cos(lam))) ** 2
    lp, hp = pose(np.array([spark]))
    Pp = lp[0][None, :] + T[:, None] * (hp[0] - lp[0])[None, :]
    if bil(SD, Pp[:, 0], Pp[:, 1]).max() > -10.0:       # parked inside a black band
        return None
    pts = np.stack([lo, hi], 1)
    m = sweep_raster(np.ascontiguousarray(pts), np.array([[0, 1]]), g.nv, g.nu, g.u0, g.v0, g.h, 0.0).any(axis=0)
    cov = float((W * (m | m[:, ::-1])).sum() / DLO)
    if cov <= best:
        return cov, None
    l1, h1 = pose((0.5 * (1 - np.cos(PH + lam))) ** 2); l2, h2 = pose((0.5 * (1 - np.cos(PH - lam))) ** 2)
    l2 = l2 * np.array([-1.0, 1.0]); h2 = h2 * np.array([-1.0, 1.0])
    gap = float(seg_dist(l1, h1, l2, h2).min())
    return cov, gap


P_ = ws.p; Cb = np.array([-P_.bottom_corner_u * ws._scale, P_.bottom_corner_v]); Ct = np.array([-P_.top_corner_u, P_.top_corner_v])
dd = (Ct - Cb) / np.linalg.norm(Ct - Cb); nn = np.array([dd[1], -dd[0]]); tilt = math.degrees(math.atan2(dd[1], dd[0]))


def run(p, best=0.0):
    L, inset, s0, f, cx, cy, kappa, trav, lam = p
    if not (300 <= L <= 800 and 12 <= inset <= 25 and 0 <= f <= 1 and cy < -20 and abs(cx) < 899 and 0.05 < trav < 2.6 and 0 <= lam <= 1.2):
        return None
    lo0 = Cb + inset * nn + s0 * dd; att0 = lo0 + f * L * dd
    R = math.hypot(att0[0] - cx, att0[1] - cy); psi0 = math.atan2(att0[0] - cx, att0[1] - cy)
    if R > MAXR:
        return None
    r = trial(cx, cy, R, f, kappa, tilt, L, psi0, trav, lam, best=best)
    if r is None or r[1] is None or r[1] < 30.0:
        return None
    return r[0], dict(L=L, inset=inset, s0=s0, f=f, cx=cx, cy=cy, R=R, kappa=kappa, travel_deg=math.degrees(trav), lam_deg=math.degrees(lam), gap=r[1])


rng = np.random.default_rng(1)
best = (0.0, None, None); tried = 0; t0 = time.time()
while time.time() - t0 < 0.55 * secs:
    p = np.array([rng.uniform(600, 780), rng.uniform(14, 24), rng.uniform(20, 140), rng.uniform(0, 1),
                  rng.uniform(-899, 600), -rng.uniform(20, 2500), rng.uniform(-0.4, 1.2), rng.uniform(0.2, 2.0), rng.uniform(0.0, 1.0)])
    r = run(p, best[0]); tried += 1
    if r and r[0] > best[0]:
        best = (r[0], r[1], p)
print('random: tried', tried, 'best %.2f%%' % (100 * best[0]), flush=True)
sc = np.array([20, 2, 15, 0.05, 40, 60, 0.05, 0.06, 0.08])
while time.time() - t0 < secs:
    p = best[2] + rng.normal(0, 1, 9) * sc * rng.choice([0.1, 0.3, 1.0])
    r = run(p, best[0]); tried += 1
    if r and r[0] > best[0]:
        best = (r[0], r[1], p)
print('tried', tried, 'best staggered bound %.2f%%' % (100 * best[0]), {k: (round(v, 2) if isinstance(v, float) else v) for k, v in best[1].items()})
json.dump([float(best[0]), {k: float(v) for k, v in best[1].items()}], open(out, 'w'))
