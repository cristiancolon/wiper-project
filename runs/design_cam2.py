"""Step 2 of the cam design: fit the chain inside the car.

Same search as design_cam.py, but every candidate is also run through the rig (coarse), so that
the bell crank, short link and drag link stay over the glass or the cowl (never across a pillar
or the roof), and everything that lies over the glass at park sits in the lower black band.
The blade motion is still not changed.

usage: design_cam2.py <start json from design_cam.py> <out tag> <seed>
"""
import sys, json, math, numpy as np
from scipy.optimize import differential_evolution
from wipersim import families
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig

src, tag, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
ws = Windshield(); families.set_windshield(ws)
ev = Evaluator(ws, h=8.0, cfg=EvalConfig(n_steps=180, clearance=12.5, park_margin=12.5, edge_margin=14.0, min_trans_deg=40.0))
d = json.load(open(f'runs/{src}.json'))
kw = dict(d['kw'], n=180, mu_lim=40.0)
fam = families.CamRelayArticulated(**kw)
x0 = np.array(d['x'], float); base = x0[:fam.nb]
lo, hi = fam.lo[fam.nb:].copy(), fam.hi[fam.nb:].copy()
def cost(z):
    x = np.r_[base, z]
    des = fam.design(x)
    p = fam._penalty(des, float(base[3]))
    if not des['ok']:
        return 100.0 + p + 0.05 * des['deficit']
    k = des['metrics']
    m, pin = fam._assemble(x, des['psi_coeffs'], (des['sign'], des['sign2']), 'c')
    r = ev.evaluate(m)
    rig = 0.03 * max(0.0, r['link_out_mm'] - 0.25) + 0.006 * max(0.0, r['park_viol_mm']) + (0.0 if r['assembled'] else 5.0)
    rig += 0.01 * max(0.0, 40.0 - k['mu_forearm_lever_min_deg']) + 0.01 * max(0.0, 40.0 - k['mu_relay_input_min_deg'])
    return 20.0 * (p + rig) + 0.002 * k['tip_error_proxy_mm'] + 0.0002 * k['pitch_radius_max_mm']
rng = np.random.default_rng(seed)
npop = 12 * len(lo)
init = rng.uniform(lo, hi, size=(npop, len(lo)))
z0 = x0[fam.nb:]
for i in range(npop // 2):
    init[i] = np.clip(z0 + rng.normal(0, 0.08 if i else 0.0, len(lo)) * (hi - lo), lo, hi)
it = [0]
def cb(xk, convergence=None):
    it[0] += 1
    if it[0] % 25 == 0:
        print('gen', it[0], 'cost %.4f' % cost(xk), flush=True)
res = differential_evolution(cost, list(zip(lo, hi)), init=init, seed=seed, maxiter=260, tol=1e-9, polish=False, callback=cb)
x = np.r_[base, res.x]; des = fam.design(x); k = des['metrics']
m, pin = fam._assemble(x, des['psi_coeffs'], (des['sign'], des['sign2']), 'c'); r = ev.evaluate(m)
print('final cost %.4f' % res.fun, dict(zip(fam.CHAIN, [round(float(v), 1) for v in res.x])))
print({a: round(b, 1) for a, b in k.items() if isinstance(b, float)})
print('rig: link_out %.1f park %.1f clear %.1f trans %.1f' % (r['link_out_mm'], r['park_viol_mm'], r['min_clear_mm'], r['min_trans_deg']))
json.dump({'family': 'CamRelayArticulated', 'kw': {a: b for a, b in d['kw'].items()}, 'x': x.tolist(), 'cost': float(res.fun), 'source': d.get('source'),
           'mirrored': d.get('mirrored', False)}, open(f'runs/{tag}.json', 'w'))
