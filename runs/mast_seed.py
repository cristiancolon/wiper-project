"""Seeds for the upright-blade-on-a-four-bar layout, by three-position synthesis.

Three blade positions are prescribed: standing along the driver-side pillar inside the black
band (park), upright at the centreline, and standing along the passenger-side pillar.  For any
two points chosen on the blade's carrier, the body pivots that make them move on circles
through their three positions are the centres of those circles.  A symmetric pair of carrier
points (p to either side of the blade, q along it from its lower end) gives a symmetric four-bar.
Every candidate is run through the rig; the best are saved for polishing.

usage: mast_seed.py <out tag>
"""
import sys, json, math, itertools
import numpy as np
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, _bilinear
from wipersim import families
from wipersim.families import cowl_v

tag = sys.argv[1]
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240, park_any=1))
g = ev.grid
sdf = lambda x, y: _bilinear(g.sdf_glass, g.u0, g.v0, g.h, x, y, -1e6)
P = ws.p
Cb = np.array([-P.bottom_corner_u * ws._scale, P.bottom_corner_v]); Ct = np.array([-P.top_corner_u, P.top_corner_v])
d = (Ct - Cb) / np.linalg.norm(Ct - Cb); nrm = np.array([d[1], -d[0]])           # along the pillar, and into the glass
tilt = math.atan2(d[1], d[0])                                                     # blade direction at park


def circumcentre(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    D = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(D) < 1e-9:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / D
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / D
    return np.array([ux, uy])


def park_pose(L, inset):
    """Lowest position of a blade of length L lying ``inset`` mm inside the pillar edge."""
    for s in np.arange(0, 400, 2.0):
        lo = Cb + inset * nrm + s * d; hi = lo + L * d
        if all(sdf(*(lo + t * (hi - lo))) >= 12.5 for t in np.linspace(0, 1, 25)):
            return lo
    return None


def world(O, ang, pt):
    """Point pt = (x across the blade, y along it) of the carrier, for blade lower end O and direction ang."""
    c, s = math.cos(ang - math.pi / 2), math.sin(ang - math.pi / 2)
    return O + np.array([c * pt[0] - s * pt[1], s * pt[0] + c * pt[1]])


rows = []
for L, inset, vC in itertools.product((700.0, 740.0, 780.0, 820.0), (17.0,), (30.0, 60.0, 90.0)):
    OL = park_pose(L, inset)
    if OL is None:
        continue
    OR = np.array([-OL[0], OL[1]]); OC = np.array([0.0, vC])
    poses = [(OL, tilt), (OC, math.pi / 2), (OR, math.pi - tilt)]
    for p, q in itertools.product(np.arange(60, 801, 60.0), np.arange(-900, 301, 60.0)):
        A = [world(O, a, (-p, q)) for O, a in poses]; B = [world(O, a, (p, q)) for O, a in poses]
        A0 = circumcentre(*A); B0 = circumcentre(*B)
        if A0 is None or B0 is None:
            continue
        dep1 = cowl_v(A0[0]) - A0[1]; dep2 = cowl_v(B0[0]) - B0[1]
        if dep1 < 15 or dep2 < 15 or abs(A0[0]) > 899 or abs(B0[0]) > 899 or dep1 > 1600 or dep2 > 1600:
            continue
        a1 = np.linalg.norm(A[0] - A0); a2 = np.linalg.norm(B[0] - B0)
        if a1 > 2000 or a2 > 2000:
            continue
        th = np.unwrap([math.atan2(*(Ak - A0)[::-1]) for Ak in A])
        if (th[1] - th[0]) * (th[2] - th[1]) <= 0 or abs(th[2] - th[0]) > math.radians(125):
            continue
        cr = [float((B0 - Ak)[0] * (Bk - Ak)[1] - (B0 - Ak)[1] * (Bk - Ak)[0]) for Ak, Bk in zip(A, B)]
        if not (all(c > 0 for c in cr) or all(c < 0 for c in cr)):
            continue
        sign = 1 if cr[0] > 0 else -1
        fam = families.MastFourBar(sign=sign)
        for mx, mdepth in ((A0[0] - 250, dep1 + 150), (A0[0] + 250, dep1 + 150), (A0[0], dep1 + 300)):
            if abs(mx) > 899:
                continue
            x = np.array([A0[0], dep1, B0[0], dep2, a1, a2, 2 * p, math.degrees(th[0]), math.degrees(th[2] - th[0]), 80.0,
                          p, -q, 90.0, L, mx, mdepth])
            try:
                r = ev.evaluate(fam.build(x))
            except Exception:
                continue
            sc = r['cov_dlo'] - ev.penalty(r)
            rows.append({'score': float(sc), 'cov': float(r['cov_dlo']), 'feasible': bool(r['feasible']), 'sign': sign, 'x': x.tolist(),
                         'L': L, 'vC': vC, 'p': float(p), 'q': float(q), 'park': float(r['park_viol_mm']), 'out': float(r['blade_out_mm']),
                         'link': float(r['link_out_mm']), 'trans': float(r['min_trans_deg']), 'asm': bool(r['assembled'])})
rows.sort(key=lambda r: -r['score'])
json.dump(rows[:40], open(f'runs/{tag}.json', 'w'))
print(len(rows), 'candidates run')
for r in rows[:12]:
    print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k != 'x'})
