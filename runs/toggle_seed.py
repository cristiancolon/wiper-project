"""Seeds for the staggered two-upright-blade layout with toggle drives (families.TwinToggle).

Start from the ideal motion of twin_stagger_bound.py.  The main arm is the bound's circle.  The
control arm comes from three-position synthesis (as in twin_seed.py).  The toggle stage is sampled
at random and kept when it turns the arm through the required swing with good transmission angles.
Every combination is run through the rig.

usage: toggle_seed.py <bound json> <out tag>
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
C = np.array([b['cx'], b['cy']]); R = b['R']; trav = math.radians(b['travel_deg']); lam = b['lam_deg']
lo0 = Cb + b['inset'] * nn + b['s0'] * dd; att0 = lo0 + f * L * dd
psi0 = math.atan2(att0[0] - C[0], att0[1] - C[1])
u = lambda a: np.array([math.cos(a), math.sin(a)])


def pose(s):
    psi = psi0 + s * trav
    return C + R * np.array([math.sin(psi), math.cos(psi)]), tilt - kappa * (psi - psi0)


poses = [pose(s) for s in (0.0, 0.5, 1.0)]
th_park = math.degrees(math.pi / 2 - psi0); swing = -b['travel_deg']
print('ideal coverage %.2f%%, blade %.0f mm, arm %.0f mm, swing %.1f deg, stagger %.1f deg' % (100 * cov0, L, R, swing, lam))


def body_pt(att, ang, pt):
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


# ---- toggle stage candidates: (lv, loff, gamma, rj, link, delta)
def toggle(lv, loff, gamma, rj, link, sdir, n=400):
    """swing the intermediate lever away from the toggle in direction sdir; return (delta for the required
    arm swing, min transmission angle at N, largest arm speed ratio) or None"""
    thp = math.radians(th_park); lo = math.radians(loff); g = math.radians(gamma)
    N0 = C + lv * u(thp + lo); Rp = N0 + (link + rj) * u(g); J0 = N0 + link * u(g)
    al0 = g + math.pi if rj > 0 else g
    cr = (C[0] - J0[0]) * (N0[1] - J0[1]) - (C[1] - J0[1]) * (N0[0] - J0[0]); sg = 1 if cr > 0 else -1
    mu_min = 90.0; prev = None; tot = 0.0
    for k in range(1, n + 1):
        d = sdir * math.radians(170.0) * k / n
        J = Rp + abs(rj) * u(al0 + d)
        v = C - J; dist = np.linalg.norm(v)
        if dist > link + lv - 1e-6 or dist < abs(link - lv) + 1e-6:
            return None
        a = (link * link - lv * lv + dist * dist) / (2 * dist); hh = math.sqrt(max(0.0, link * link - a * a))
        e = v / dist; nrm = np.array([-e[1], e[0]])
        N = J + a * e + sg * hh * nrm
        ang = math.atan2(N[1] - C[1], N[0] - C[0]) - lo
        if prev is None:
            prev = thp
        da = (ang - prev + math.pi) % (2 * math.pi) - math.pi
        tot += da; prev = ang
        cosmu = ((N - J) @ (N - C)) / (link * lv); mu = math.degrees(math.acos(max(-1.0, min(1.0, cosmu)))); mu = min(mu, 180 - mu)
        if k > 3:
            mu_min = min(mu_min, mu)
        if abs(tot) >= abs(math.radians(swing)):
            if tot * swing < 0:
                return None
            return math.degrees(d), mu_min, Rp
    return None


rng = np.random.default_rng(5)
drives = []
for _ in range(60000):
    lv = rng.uniform(60, 300); loff = rng.uniform(-180, 180); gamma = rng.uniform(-180, 180)
    rj = rng.uniform(40, 300) * rng.choice([-1, 1]); link = rng.uniform(80, 900)
    if rj < 0 and link < -rj + 30:
        continue
    for sdir in (1, -1):
        r = toggle(lv, loff, gamma, rj, link, sdir)
        if r is None:
            continue
        delta, mu, Rp = r
        depth = cowl_v(Rp[0]) - Rp[1]
        if mu < 42 or abs(delta) > 150 or abs(delta) < 50 or depth < 30 or abs(Rp[0]) > 880:
            continue
        drives.append((mu - 0.02 * abs(abs(delta) - 100), lv, loff, gamma, rj, link, delta))
drives.sort(key=lambda t: -t[0])
print(len(drives), 'toggle stages pass; best transmission %.1f deg' % (drives[0][0] if drives else -1))
# spread: keep the best few with distinct lever lengths
pick = []
for dcand in drives:
    if all(abs(dcand[1] - p[1]) > 25 or abs(dcand[5] - p[5]) > 80 for p in pick):
        pick.append(dcand)
    if len(pick) >= 6:
        break

E = [p[0] for p in poses]
dep1 = cowl_v(C[0]) - C[1]
rows = []
for fx, fy in itertools.product(np.arange(-300, 301, 25.0), np.arange(-500, 501, 25.0)):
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
    ax_ang = math.atan2(fy, fx)
    c, s = math.cos(-ax_ang), math.sin(-ax_ang)
    lowx, lowy = 0.0, -f * L
    mount = (c * lowx - s * lowy, s * lowx + c * lowy)
    bang = 90.0 - math.degrees(ax_ang)
    fam = families.TwinToggle(sign=sign)
    for (q, lv, loff, gamma, rj, link, delta) in pick[:3]:
        for mx, mdepth in ((0.0, 500.0), (0.0, 1000.0)):
            x = np.array([C[0], dep1, P2[0], dep2, R, a2, h, th_park, mount[0], mount[1], bang, L,
                          lv, loff, gamma, rj, link, delta, 0.0, 90.0, mx, mdepth, lam])
            try:
                m = fam.build(x); r = ev.evaluate(m)
            except Exception as ex:
                continue
            sc = r['cov_dlo'] - ev.penalty(r) - m.spec['meta']['extra_penalty']
            rows.append({'score': float(sc), 'cov': float(r['cov_dlo']), 'feasible': bool(r['feasible']), 'sign': sign, 'x': x.tolist(),
                         'fx': float(fx), 'fy': float(fy), 'park': float(r['park_viol_mm']), 'out': float(r['blade_out_mm']), 'link': float(r['link_out_mm']),
                         'clear': float(r['min_clear_mm']), 'trans': float(r['min_trans_deg']), 'asm': bool(r['assembled'])})
rows.sort(key=lambda r: -r['score'])
json.dump(rows[:60], open(f'runs/{tag}.json', 'w'))
print(len(rows), 'candidates run')
for r in rows[:12]:
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items() if k != 'x'})
