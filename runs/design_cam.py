"""Step 1 of the cam design: choose the follower, drag link and bell crank for a given blade motion.

The blade motion (arm sweep and fold) is taken from an existing cam-steered design and not
changed here.  Differential evolution over the chain dimensions looks for a chain that exists
over the whole revolution, with transmission angles of 40 deg or more at every joint of the
chain, cam pressure angle of 30 deg or less, no undercut, a cam disc that stays below the
glass, and the smallest blade-tip error for a given build error.

usage: design_cam.py <ideal design json (e.g. runs/cam_ideal.json)> <out tag> <sigma> <sigma2> [seeds]
writes runs/<out tag>.json  (family CamRelayArticulated: kw, x)
"""
import sys, json, math, numpy as np
from scipy.optimize import differential_evolution
from wipersim import families
from wipersim.windshield import Windshield

src, tag, sigma, sigma2 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
nseed = int(sys.argv[5]) if len(sys.argv) > 5 else 3
ws = Windshield(); families.set_windshield(ws)
d = json.load(open(src if src.endswith('.json') else f'results/designs/{src}.json'))
base = np.array(d['x'], float)
fam = families.CamRelayArticulated(H=d['kw'].get('H', 5), sigma=sigma, sigma2=sigma2, n=360, mu_lim=40.0)
lo, hi = fam.lo[fam.nb:].copy(), fam.hi[fam.nb:].copy()
best = None
def cost(z):
    x = np.r_[base, z]
    des = fam.design(x)
    p = fam._penalty(des, float(base[3]))
    if not des['ok']:
        return 100.0 + p + 0.05 * des['deficit']
    k = des['metrics']
    p += 0.01 * max(0.0, 40.0 - k['mu_forearm_lever_min_deg']) + 0.01 * max(0.0, 40.0 - k['mu_relay_input_min_deg'])
    # limits first (weight 20), then the smallest tip error, then compact parts
    return 20.0 * p + 0.002 * k['tip_error_proxy_mm'] + 0.0002 * k['pitch_radius_max_mm']
for seed in range(nseed):
    res = differential_evolution(cost, list(zip(lo, hi)), seed=seed, popsize=16, maxiter=500, tol=1e-9, polish=False)
    x = np.r_[base, res.x]; des = fam.design(x)
    k = des.get('metrics', {})
    print('sigma', sigma, sigma2, 'seed', seed, 'cost %.4f' % res.fun, dict(zip(fam.CHAIN, [round(float(v), 1) for v in res.x])),
          {a: round(b, 1) for a, b in k.items() if isinstance(b, float)}, flush=True)
    if best is None or res.fun < best[0]:
        best = (res.fun, x.tolist())
        json.dump({'family': 'CamRelayArticulated', 'kw': {'H': d['kw'].get('H', 5), 'sigma': sigma, 'sigma2': sigma2}, 'x': best[1], 'cost': best[0],
                   'source': src, 'mirrored': bool(d['spec']['meta'].get('mirrored'))}, open(f'runs/{tag}.json', 'w'))
