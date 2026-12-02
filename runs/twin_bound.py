"""Upper bound for two mirror-image blades, each carried along a circular arc about a centre BELOW the glass,
parked along its own pillar and meeting the other 30 mm apart.  Random search."""
import math, numpy as np, json
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, sweep_raster
ws = Windshield(); ev = Evaluator(ws, h=8.0, cfg=EvalConfig(n_steps=8)); g = ev.grid
W = g.w * g.dlo; DLO = W.sum()
S = g.sdf_glass; SD = g.sdf_dlo
def bil(A, x, y):
    fx = (x - g.u0) / g.h - 0.5; fy = (y - g.v0) / g.h - 0.5
    i = np.clip(np.floor(fx).astype(int), 0, g.nu - 2); j = np.clip(np.floor(fy).astype(int), 0, g.nv - 2)
    tx = np.clip(fx - i, 0, 1); ty = np.clip(fy - j, 0, 1)
    v = (A[j, i] * (1 - tx) + A[j, i + 1] * tx) * (1 - ty) + (A[j + 1, i] * (1 - tx) + A[j + 1, i + 1] * tx) * ty
    out = (fx < -1) | (fx > g.nu) | (fy < -1) | (fy > g.nv)
    return np.where(out, -1e6, v)
T = np.linspace(0, 1, 11)
def trial(cx, cy, R, f, kappa, d0, L, psi0, n=81):
    """left blade: attach point = c + R (sin psi, cos psi) (arm pointing up from a centre below), psi from psi0 (park) clockwise"""
    psi = psi0 + np.linspace(0, math.radians(110), n)
    att = np.stack([cx + R * np.sin(psi), cy + R * np.cos(psi)], 1)
    ang = math.radians(d0) - kappa * (psi - psi0)
    d = np.stack([np.cos(ang), np.sin(ang)], 1)
    lo = att - f * L * d; hi = att + (1 - f) * L * d
    P = lo[:, None, :] + T[None, :, None] * (hi - lo)[:, None, :]
    sd = bil(S, P[..., 0], P[..., 1])
    ok = (sd.min(1) >= 12.0) & (P[..., 0].max(1) <= -15.0)
    if not ok[0]: return None
    # parked inside a black band: every point at least 10 mm outside the see-through area
    if bil(SD, P[0, :, 0], P[0, :, 1]).max() > -10.0: return None
    k = 0
    while k < n - 1 and ok[k + 1]: k += 1
    if k < 3: return None
    pts = np.stack([lo[:k + 1], hi[:k + 1]], 1)
    m = sweep_raster(np.ascontiguousarray(pts), np.array([[0, 1]]), g.nv, g.nu, g.u0, g.v0, g.h, 0.0).any(axis=0)
    both = m | m[:, ::-1]
    return float((W * both).sum() / DLO), float(pts[k, 0, 0]), float(pts[k, 1, 0])
rng = np.random.default_rng(0)
best = None; tried = 0
import time; t0 = time.time()
# park pose: blade along the left pillar, 14-24 mm inside the edge
P_ = ws.p; Cb = np.array([-P_.bottom_corner_u * ws._scale, P_.bottom_corner_v]); Ct = np.array([-P_.top_corner_u, P_.top_corner_v])
dd = (Ct - Cb) / np.linalg.norm(Ct - Cb); nn = np.array([dd[1], -dd[0]]); tilt = math.degrees(math.atan2(dd[1], dd[0]))
while time.time() - t0 < 420:
    L = rng.uniform(600, 780); inset = rng.uniform(14, 24); s0 = rng.uniform(40, 140); f = rng.uniform(0, 1)
    lo0 = Cb + inset * nn + s0 * dd; att0 = lo0 + f * L * dd
    cx = rng.uniform(-899, 600); cy = -rng.uniform(20, 2500); kappa = rng.uniform(-0.3, 1.2)
    R = math.hypot(att0[0] - cx, att0[1] - cy); psi0 = math.atan2(att0[0] - cx, att0[1] - cy)
    r = trial(cx, cy, R, f, kappa, tilt, L, psi0); tried += 1
    if r and (best is None or r[0] > best[0]):
        best = (r[0], dict(L=L, inset=inset, s0=s0, f=f, cx=cx, cy=cy, R=R, kappa=kappa, inner_x=r[1:]))
print('tried', tried, 'best twin frown bound %.1f%%' % (100 * best[0]), {k: (round(v, 2) if isinstance(v, float) else v) for k, v in best[1].items()})
json.dump([best[0], best[1]], open('/tmp/claude-0/-home-user-wiper-project/54fac563-ab22-58c9-8822-7bcbc85c62c1/scratchpad/slide/twinbound.json', 'w'))
