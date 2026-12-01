"""Stock tandem baseline: sample the researched uncertainty ranges of the OEM geometry.

Pivot positions, arm lengths and reversal angles of the production linkage are not
published (research/01_vehicle_data.md gives photo-scaled ranges).  For every sampled
geometry the reversal angles are set the way an OEM would: blades park along the cowl
inside the lower frit band and the upper reversal stops ~25 mm short of the glass edge.
"""
import json, math, numpy as np
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, _bilinear
from wipersim import families
from wipersim.designs import tandem_simple
from wipersim.render import render_design

ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=4.0, cfg=EvalConfig(n_steps=360))
g = ev.grid

def blade_min_sdf(pivot, arm, ang, L):
    a = math.radians(ang)
    best = 1e9
    for t in np.linspace(arm - L / 2, arm + L / 2, 15):
        d = _bilinear(g.sdf_glass, g.u0, g.v0, g.h, pivot[0] + t * math.cos(a), pivot[1] + t * math.sin(a), -1e6)
        best = min(best, d)
    return best

def limits(pivot, arm, L, park_margin=22.0, end_margin=25.0):
    park = None
    for ang in np.arange(-20, 60, 0.25):
        if blade_min_sdf(pivot, arm, ang, L) >= park_margin:
            park = ang; break
    end = None
    for ang in np.arange(70, 140, 0.25):
        if blade_min_sdf(pivot, arm, ang, L) >= end_margin:
            end = ang
        elif end is not None:
            break
    return park, end

def build(dpx, ppx, darm, parm, depth=35.0, p_end_extra=4.0):
    Gd = families.pivot_xy(dpx, depth); Gp = families.pivot_xy(ppx, depth)
    dpark, dend = limits(Gd, darm, 650.0)
    ppark, pend = limits(Gp, parm, 450.0)
    if None in (dpark, dend, ppark, pend):
        return None
    pend = min(pend, dend + p_end_extra)      # tandem: passenger blade stays roughly parallel
    p = dict(motor=(dpx - 80, Gd[1] - 120),
             D=dict(pivot=Gd, arm=darm, th_park=dpark, th_end=dend, lever=60),
             P=dict(pivot=Gp, arm=parm, th_park=ppark, th_end=pend, lever=60))
    m = tandem_simple(p, 'stock-estimate')
    m.spec['meta']['params'] = dict(dpx=dpx, ppx=ppx, darm=darm, parm=parm, dpark=dpark, dend=dend, ppark=ppark, pend=pend)
    return m

rng = np.random.default_rng(0)
rows = []
for k in range(400):
    dpx = rng.uniform(-520, -400); ppx = rng.uniform(-80, 0)
    darm = rng.uniform(460, 600); parm = rng.uniform(410, 550)
    m = build(dpx, ppx, darm, parm)
    if m is None: continue
    r = ev.evaluate(m)
    if not r['assembled'] or r['blade_out_mm'] > 0.5 or r['min_clear_mm'] < 0 or r['park_viol_mm'] > 0:
        continue
    rows.append((r['cov_dlo'], r['cov_glass'], m.spec['meta']['params'], r['min_clear_mm']))
rows.sort(key=lambda t: t[0])
cd = np.array([t[0] for t in rows]); cg = np.array([t[1] for t in rows])
print('feasible samples', len(rows))
print('DLO coverage  min/median/max', cd.min(), np.median(cd), cd.max())
print('glass coverage min/median/max', cg.min(), np.median(cg), cg.max())
# nominal = the sample closest to the centre of the researched ranges
def dist(p):
    return ((p['dpx'] + 460) / 60) ** 2 + ((p['ppx'] + 40) / 40) ** 2 + ((p['darm'] - 530) / 70) ** 2 + ((p['parm'] - 480) / 70) ** 2
nom = min(rows, key=lambda t: dist(t[2]))
print('nominal', nom)
m = build(nom[2]['dpx'], nom[2]['ppx'], nom[2]['darm'], nom[2]['parm'])
m.spec['name'] = 'Stock tandem (estimated OEM geometry)'
r = render_design(ev, m, 'results/baseline_stock.png')
json.dump({'spec': m.spec, 'res': {k: v for k, v in r.items() if not k.startswith('_')},
           'range': {'n': len(rows), 'dlo': [float(cd.min()), float(np.median(cd)), float(cd.max())],
                     'glass': [float(cg.min()), float(np.median(cg)), float(cg.max())]}}, open('results/baseline_stock.json', 'w'), indent=1)
