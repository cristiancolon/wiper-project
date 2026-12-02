"""Seeds for the two-upright-blade layout (families.TwinMast).

Start from the ideal motion found by the bound search: the left blade's carrier point moves on a
circle about a pivot below the glass while the blade turns slowly from parallel-to-the-pillar to
upright.  The main arm is that circle.  The control arm is found by three-position synthesis: for
a second point F on the blade carrier, the body pivot is the centre of the circle through F's
positions at park, mid-travel and the centre of the glass.  Every candidate is run through the rig.

usage: twin_seed.py <bound json> <out tag>
"""
import sys, json, math, itertools
import numpy as np
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim.families import cowl_v

src, tag = sys.argv[1], sys.argv[2]
cov0, b = json.load(open(src))
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240, park_any=1))
P_ = ws.p
Cb = np.array([-P_.bottom_corner_u * ws._scale, P_.bottom_corner_v]); Ct = np.array([-P_.top_corner_u, P_.top_corner_v])
dd = (Ct - Cb) / np.linalg.norm(Ct - Cb); nn = np.array([dd[1], -dd[0]]); tilt = math.atan2(dd[1], dd[0])
L, f, kappa = b['L'], b['f'], b['kappa']
C = np.array([b['cx'], b['cy']]); R = b['R']
lo0 = Cb + b['inset'] * nn + b['s0'] * dd; att0 = lo0 + f * L * dd
psi0 = math.atan2(att0[0] - C[0], att0[1] - C[1])


def pose(psi):
    att = C + R * np.array([math.sin(psi), math.cos(psi)])
    ang = tilt - kappa * (psi - psi0)
    return att, ang


# end of travel: blade just short of the centreline
psi_end = psi0
for p in np.linspace(psi0, psi0 + math.radians(110), 2000):
    att, ang = pose(p)
    d = np.array([math.cos(ang), math.sin(ang)])
    if max((att - f * L * d)[0], (att + (1 - f) * L * d)[0]) > -15.0:
        break
    psi_end = p
poses = [pose(p) for p in (psi0, 0.5 * (psi0 + psi_end), psi_end)]
print('ideal coverage %.1f%%, blade %.0f mm, arm swing %.1f deg' % (100 * cov0, L, math.degrees(psi_end - psi0)))


def body_pt(att, ang, pt):
    """pt = (across the blade, along the blade) measured from the carrier point"""
    c, s = math.cos(ang - math.pi / 2), math.sin(ang - math.pi / 2)
    return att + np.array([c * pt[0] - s * pt[1], s * pt[0] + c * pt[1]])


def circumcentre(a, b_, c):
    ax, ay = a; bx, by = b_; cx, cy = c
    D = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(D) < 1e-9:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / D
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / D
    return np.array([ux, uy])


E = [p[0] for p in poses]
thE = np.unwrap([math.atan2(*(e - C)[::-1]) for e in E])
dep1 = cowl_v(C[0]) - C[1]
rows = []
for fx, fy in itertools.product(np.arange(-700, 701, 50.0), np.arange(-1000, 801, 50.0)):
    if abs(fx) < 1 and abs(fy) < 1:
        continue
    F = [body_pt(att, ang, (fx, fy)) for att, ang in poses]
    P2 = circumcentre(*F)
    if P2 is None:
        continue
    dep2 = cowl_v(P2[0]) - P2[1]
    a2 = float(np.linalg.norm(F[0] - P2))
    if dep2 < 15 or dep2 > 1600 or abs(P2[0]) > 899 or a2 > 2000 or a2 < 100:
        continue
    cr = [float((P2 - e)[0] * (fk - e)[1] - (P2 - e)[1] * (fk - e)[0]) for e, fk in zip(E, F)]
    if not (all(c > 0 for c in cr) or all(c < 0 for c in cr)):
        continue
    sign = 1 if cr[0] > 0 else -1
    h = math.hypot(fx, fy)
    # carrier frame: origin E, x towards F.  Blade lower end is at (0, -f L) in blade coordinates.
    ax_ang = math.atan2(fy, fx)                      # direction of F in blade coordinates (x across, y along)
    lowx, lowy = 0.0, -f * L
    c, s = math.cos(-ax_ang), math.sin(-ax_ang)
    mount = (c * lowx - s * lowy, s * lowx + c * lowy)
    bang = 90.0 - math.degrees(ax_ang)
    fam = families.TwinMast(sign=sign)
    for mx, mdepth in ((0.0, 500.0), (0.0, 900.0), (-300.0, 700.0), (300.0, 700.0)):
        x = np.array([C[0], dep1, P2[0], dep2, R, a2, h, math.degrees(thE[0]), math.degrees(thE[2] - thE[0]), 90.0,
                      mount[0], mount[1], bang, L, mx, mdepth, 90.0])
        try:
            r = ev.evaluate(fam.build(x))
        except Exception as ex:
            continue
        sc = r['cov_dlo'] - ev.penalty(r)
        rows.append({'score': float(sc), 'cov': float(r['cov_dlo']), 'feasible': bool(r['feasible']), 'sign': sign, 'x': x.tolist(),
                     'fx': float(fx), 'fy': float(fy), 'park': float(r['park_viol_mm']), 'out': float(r['blade_out_mm']), 'link': float(r['link_out_mm']),
                     'clear': float(r['min_clear_mm']), 'trans': float(r['min_trans_deg']), 'asm': bool(r['assembled'])})
# rank: no contact between the two halves first, then coverage less the other shortfalls
for r in rows:
    r['rank'] = r['cov'] - 0.004 * max(0.0, r['park']) - 0.02 * max(0.0, 30.0 - r['trans']) - 0.03 * r['link'] - 0.004 * r['out'] - (0.5 if r['clear'] < 5 else 0.0)
rows.sort(key=lambda r: -r['rank'])
json.dump(rows[:60], open(f'runs/{tag}.json', 'w'))
ok = [r for r in rows if r['clear'] >= 5]
print('candidates whose halves stay apart:', len(ok))
json.dump(ok[:60], open(f'runs/{tag}_apart.json', 'w'))
for r in ok[:10]:
    print('  apart', {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items() if k != 'x'})
print(len(rows), 'candidates run')
for r in rows[:12]:
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items() if k != 'x'})
