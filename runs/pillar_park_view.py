"""Is a blade parked upright along a side edge of the glass out of the driver's view?

usage: pillar_park_view.py [design ids]      (with ids: also the parked blades of those designs, as built)

A parked blade stands off the glass by its own height h.  Seen from the driver's eye, its top
edge hides glass further in than its base.  For points along each side edge this finds where
the sight line to the top of the blade's inner face crosses the glass, and how far that is
inside the edge of the see-through area (positive = the blade shows over clear glass).
The blade's rubber is assumed 12 mm inside the glass edge (the rig's rule) and its inner face
10 mm further in.  Eye point as for the legal areas (wipersim/evaluate.py).
Also compared: a blade parked in the lower black band, as in every design here.
"""
import json, math, numpy as np
from scipy.optimize import minimize
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, _bilinear

ws = Windshield()
ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=8))
g = ev.grid
E = np.array(ev.EYE)
P3 = lambda u, v: np.array(ws.to_3d(np.array(u), np.array(v)), float).reshape(3)
sdf_g = lambda u, v: _bilinear(g.sdf_glass, g.u0, g.v0, g.h, u, v, -1e6)
sdf_d = lambda u, v: _bilinear(g.sdf_dlo, g.u0, g.v0, g.h, u, v, -1e6)


def normal(u, v):
    e = 0.5
    du = P3(u + e, v) - P3(u - e, v); dv = P3(u, v + e) - P3(u, v - e)
    n = np.cross(du, dv); n /= np.linalg.norm(n)
    return n if n @ (E - P3(u, v)) < 0 else -n          # pointing away from the driver


def crossing(T, u0, v0):
    """Chart point where the straight line from the eye to T passes through the glass."""
    d = (T - E) / np.linalg.norm(T - E)
    def f(x):
        p = P3(x[0], x[1]) - E
        return float(np.sum((p - (p @ d) * d) ** 2))
    r = minimize(f, [u0, v0], method='Nelder-Mead', options={'xatol': 0.01, 'fatol': 1e-8, 'maxiter': 4000})
    return r.x, math.sqrt(r.fun)


def inner_face_point(v, side, depth):
    """Chart point at height v that is ``depth`` mm inside the glass edge on the given side."""
    us = np.arange(0, 760, 0.5) * side
    best = min(us, key=lambda u: abs(sdf_g(u, v) - depth) if sdf_g(u, v) > -1e5 else 1e9)
    return best


out = {}
for h in (25.0, 40.0):
    for side, name in ((-1, 'driver-side pillar'), (1, 'passenger-side pillar')):
        rows = []
        for v in np.arange(200.0, 860.0, 40.0):
            ub = inner_face_point(v, side, 22.0)
            base = P3(ub, v)
            T = base + h * normal(ub, v)
            (uc, vc), miss = crossing(T, ub, v)
            rows.append({'v_mm': float(v), 'shows_mm': float(sdf_d(uc, vc)), 'miss_mm': miss})
        worst = max(rows, key=lambda r: r['shows_mm'])
        out[f'{name}, blade {h:.0f} mm tall'] = {'worst_shows_mm': worst['shows_mm'], 'at_height_mm': worst['v_mm'],
                                                  'shows_over_clear_glass_at_heights': [r['v_mm'] for r in rows if r['shows_mm'] > 0],
                                                  'rows': rows}
    # lower band, as parked in the designs: inner (upper) face about 3 mm below the see-through edge
    rows = []
    for u in np.arange(-600.0, 601.0, 100.0):
        vb = ws.bottom_edge_v(u)
        vs = np.arange(vb, vb + 120, 0.5)
        vf = min(vs, key=lambda vv: abs(sdf_d(u, vv) + 3.0))
        T = P3(u, vf) + h * normal(u, vf)
        (uc, vc), miss = crossing(T, u, vf)
        rows.append({'u_mm': float(u), 'shows_mm': float(sdf_d(uc, vc))})
    worst = max(rows, key=lambda r: r['shows_mm'])
    out[f'lower band, blade {h:.0f} mm tall'] = {'worst_shows_mm': worst['shows_mm'], 'at_u_mm': worst['u_mm'], 'rows': rows}
# where the visible strips sit: inside the legal areas A / B / C (grid cells hit), and their direction from the eye;
# and how much the glass normal turns across the width (a blade kept parallel to itself tilts by that much)
# 1. where do the shown strips sit relative to the legal areas and the eye?
def angles(u, v):
    p = P3(u, v) - E
    az = math.degrees(math.atan2(p[1], -p[0])); el = math.degrees(math.atan2(p[2], math.hypot(p[0], p[1])))
    return az, el
res = {}
for h in (25.0, 40.0):
    for side, name in ((-1, 'driver-side pillar'), (1, 'passenger-side pillar')):
        hits = {'A': 0, 'B': 0, 'C': 0}; az = []
        for v in np.arange(200.0, 860.0, 20.0):
            ub = inner_face_point(v, side, 22.0)
            T = P3(ub, v) + h * normal(ub, v)
            (uc, vc), miss = crossing(T, ub, v)
            # strip from the see-through edge to the crossing point
            for t in np.linspace(0, 1, 15):
                uu, vv = ub + t * (uc - ub), v + t * (vc - v)
                if sdf_d(uu, vv) <= 0: continue
                i = int(round((vv - g.v0) / g.h - 0.5)); j = int(round((uu - g.u0) / g.h - 0.5))
                for k in 'ABC':
                    if 0 <= i < g.nv and 0 <= j < g.nu and ev._zones[k][i, j]: hits[k] += 1
            az.append(angles(uc, vc)[0])
        res[f'{name}, {h:.0f} mm'] = {'zone_hits': hits, 'azimuth_deg_range': [min(az), max(az)]}
    hits = {'A': 0, 'B': 0, 'C': 0}; el = []
    for u in np.arange(-650.0, 651.0, 25.0):
        vb = ws.bottom_edge_v(u); vs = np.arange(vb, vb + 120, 0.5)
        vf = min(vs, key=lambda vv: abs(sdf_d(u, vv) + 3.0))
        T = P3(u, vf) + h * normal(u, vf)
        (uc, vc), miss = crossing(T, u, vf)
        for t in np.linspace(0, 1, 15):
            uu, vv = u + t * (uc - u), vf + t * (vc - vf)
            if sdf_d(uu, vv) <= 0: continue
            i = int(round((vv - g.v0) / g.h - 0.5)); j = int(round((uu - g.u0) / g.h - 0.5))
            for k in 'ABC':
                if 0 <= i < g.nv and 0 <= j < g.nu and ev._zones[k][i, j]: hits[k] += 1
        el.append(angles(uc, vc)[1])
    res[f'lower band, {h:.0f} mm'] = {'zone_hits': hits, 'elevation_deg_range': [min(el), max(el)]}
# 2. how much the glass normal turns across the width at mid height (attack angle of a blade kept parallel to itself)
nc = normal(0.0, 500.0)
res['normal_turn_deg'] = {f'{u:+.0f} mm': math.degrees(math.acos(min(1.0, abs(normal(u, 500.0) @ nc)))) for u in (-650, -500, -300, 300, 500, 650)}
out['strips_and_curvature'] = res
# 3. the parked blades of given designs: every point of each blade's inner edge (the edge towards the
#    see-through area), raised by the blade height
import sys
from wipersim.linkage import compile_spec, solve_points
dres = {}
for did in sys.argv[1:]:
    d = json.load(open(f'results/designs/{did}.json'))
    c = compile_spec(d['spec'])
    pts = solve_points(c.ops, c.par, np.array([c.park_phi]), c.aux)[0][0]
    dres[did] = {}
    for bi, (ia, ib) in enumerate(c.blades):
        A, B = pts[ia], pts[ib]
        t = (B - A) / np.linalg.norm(B - A); nrm = np.array([-t[1], t[0]])
        mid = 0.5 * (A + B)
        if sdf_d(*(mid + 30 * nrm)) < sdf_d(*(mid - 30 * nrm)):
            nrm = -nrm                                   # towards the see-through area
        for h in (15.0, 25.0, 40.0):
            rows = []
            for f_ in np.linspace(0.02, 0.98, 25):
                q = A + f_ * (B - A) + 10.0 * nrm
                T = P3(q[0], q[1]) + h * normal(q[0], q[1])
                (uc, vc), miss = crossing(T, q[0], q[1])
                shows = float(sdf_d(uc, vc))
                i = int(round((vc - g.v0) / g.h - 0.5)); j = int(round((uc - g.u0) / g.h - 0.5))
                zones = [k for k in 'ABC' if shows > 0 and 0 <= i < g.nv and 0 <= j < g.nu and ev._zones[k][i, j]]
                rows.append((shows, zones))
            worst = max(r[0] for r in rows)
            dres[did][f'blade {bi + 1}, {h:.0f} mm tall'] = {
                'side': 'driver' if mid[0] < 0 else 'passenger', 'worst_shows_mm': worst,
                'share_of_blade_length_showing': float(np.mean([r[0] > 0 for r in rows])),
                'reaches_legal_areas': sorted({k for r in rows for k in r[1]})}
            print(did, 'blade', bi + 1, 'driver side' if mid[0] < 0 else 'passenger side', 'height %.0f mm: shows up to %.0f mm over clear glass' % (h, worst),
                  'along %.0f%% of its length' % (100 * np.mean([r[0] > 0 for r in rows])), 'legal areas reached:', sorted({k for r in rows for k in r[1]}))
if dres:
    out['designs'] = dres
elif 'designs' in (json.load(open('results/pillar_park_view.json')) if __import__('os').path.exists('results/pillar_park_view.json') else {}):
    out['designs'] = json.load(open('results/pillar_park_view.json'))['designs']
json.dump(out, open('results/pillar_park_view.json', 'w'), indent=1)
for k, r in out.items():
    if 'worst_shows_mm' in r:
        print(k, 'worst %.0f mm' % r['worst_shows_mm'], {kk: vv for kk, vv in r.items() if kk not in ('rows',)})
print(json.dumps(out['strips_and_curvature']))
