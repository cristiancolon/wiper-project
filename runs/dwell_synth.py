"""Synthesis of the dwell drive for the maximum-coverage upright-blade design (TwinDwell).

The carrier (arms, carrier bar, blade) of results/designs/twin_max.json is kept.  Only the drive is
searched: on each side a four-bar on the motor crank whose coupler point runs along a circular arc for
`dwell_deg` degrees of every revolution, and the link from that point to the main arm.  Objective
(smaller is better):

    largest blade-end movement over the rest window (mm)
  + 10 x  error in the arm's far angle (deg; the far angle sets the wiped area)
  + penalties: arm going past its pillar position, more than one out-and-back per revolution,
    transmission angles under 35 deg, drive parts above the glass, blades closer than 40 mm,
    arm speed more than 1.3 times that of twin_max.

usage: dwell_synth.py <dwell_deg> <sign4 +1|-1> <out tag> [generations] [seed]
"""
import sys, json, math
import numpy as np
from wipersim import families
from wipersim.windshield import Windshield
from wipersim.linkage import compile_spec, solve_points

ws = Windshield(); families.set_windshield(ws)
D = json.load(open('results/designs/twin_max.json'))
X0 = np.array(D['x'][:12])                      # carrier of twin_max
W = float(sys.argv[1]) if len(sys.argv) > 1 else 160.0
S4 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
FAM = families.TwinDwell(sign=D['kw'].get('sign', 1), sign4=S4, dwell_deg=W, dwell_tol=0.0, w_dwell=0.0)
TH_P = float(X0[7])
PHI = np.radians(np.arange(0, 360, 0.5))


def ref():
    c = compile_spec(D['spec']); idx = {n: i for i, n in enumerate(c.names)}
    p = solve_points(c.ops, c.par, PHI, c.aux)[0]
    th = np.degrees(np.unwrap(np.arctan2(p[:, idx['EL'], 1] - p[0, idx['P1L'], 1], p[:, idx['EL'], 0] - p[0, idx['P1L'], 0])))
    return th.min(), np.abs(np.diff(th)).max() / 0.5


TH_FAR, SPEED0 = ref()


def seg_dist(a0, a1, b0, b1):
    """Smallest distance between segments a0-a1 and b0-b1 (arrays over time), by sampling."""
    t = np.linspace(0, 1, 9)
    pa = a0[:, None, :] + t[None, :, None] * (a1 - a0)[:, None, :]
    pb = b0[:, None, :] + t[None, :, None] * (b1 - b0)[:, None, :]
    d = np.linalg.norm(pa[:, :, None, :] - pb[:, None, :, :], axis=-1)
    return d.min(axis=(1, 2))


def metrics(z):
    x = np.concatenate([X0, z])
    m = FAM.build(x)
    c = compile_spec(m.spec); idx = {n: i for i, n in enumerate(c.names)}
    p, ok, _, tr = solve_points(c.ops, c.par, PHI, c.aux)
    if not ok.all():
        return None
    th = np.degrees(np.unwrap(np.arctan2(p[:, idx['EL'], 1] - p[0, idx['P1L'], 1], p[:, idx['EL'], 0] - p[0, idx['P1L'], 0])))
    th += 360.0 * round((TH_P - th[0]) / 360.0)
    dy = [i for i, nm in enumerate(c.names) if m.spec['points'][nm]['type'] == 'dyad']
    trans = float(np.degrees(np.arcsin(np.clip(tr[dy].min(), 0, 1))))
    swing = TH_P - th.min()
    tv = np.abs(np.diff(np.concatenate([th, th[:1]]))).sum()
    gap = seg_dist(p[:, idx['AL']], p[:, idx['BL']], p[:, idx['AR']], p[:, idx['BR']]).min() - 20.0
    meta = m.spec['meta']
    return {'dwell_mm': meta['dwell_mm'], 'far_err': th.min() - TH_FAR, 'over': th.max() - TH_P, 'extra_tv': tv - 2 * swing,
            'trans': trans, 'above': meta['drive_above_glass_mm'], 'pen': meta['extra_penalty'], 'gap': gap,
            'speed': np.abs(np.diff(th)).max() / 0.5 / SPEED0}


def f(z):
    try:
        r = metrics(z)
    except Exception:
        return 1e4
    if r is None:
        return 1e4
    return (r['dwell_mm'] + 10 * abs(r['far_err']) + 100 * max(0.0, r['over'] - 0.01) + 5 * max(0.0, r['extra_tv'] - 0.3)
            + 2 * max(0.0, 35.0 - r['trans']) + 500 * r['pen'] + 1.0 * max(0.0, 40.0 - r['gap'])
            + 20 * max(0.0, r['speed'] - 1.3))


def seeds(n, rng):
    """Random Grashof crank-rockers (the crank turns fully) placed around the left arm pivot."""
    lo, hi = FAM.lo[12:], FAM.hi[12:]
    out = []
    while len(out) < n:
        mdepth = rng.uniform(100, 880); M = np.array(families.pivot_xy(0.0, mdepth))
        rc = rng.uniform(30, 250); g = rng.uniform(150, 1100); beta = rng.uniform(0, 2 * np.pi)
        B = M + g * np.array([math.cos(beta), math.sin(beta)])
        bdepth = families.cowl_v(B[0]) - B[1]
        if not (15 < bdepth < 880 and abs(B[0]) < 890):
            continue
        cl = rng.uniform(100, 1200); rr = rng.uniform(100, 1200)
        L = sorted([rc, g, cl, rr])
        if L[0] != rc or L[0] + L[3] > L[1] + L[2] - 10:
            continue
        cx = rng.uniform(-1.2, 1.8) * cl; cy = rng.uniform(-1.2, 1.2) * cl
        z = np.array([mdepth, rc, rng.uniform(-180, 180), B[0], bdepth, cl, rr, cx, cy, rng.uniform(-W / 2 + 5, -W / 2 + 45)])
        out.append(np.clip(z, lo, hi))
    return np.array(out)


if __name__ == '__main__':
    from scipy.optimize import differential_evolution
    tag = sys.argv[3]; gens = int(sys.argv[4]) if len(sys.argv) > 4 else 300; sd = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    rng = np.random.default_rng(sd)
    lo, hi = FAM.lo[12:].copy(), FAM.hi[12:].copy()
    lo[9], hi[9] = -W / 2 + 5, W / 2 - 5
    init = seeds(200, rng)
    sc = np.array([f(z) for z in init]); print('seed scores best', np.sort(sc)[:5].round(1), flush=True)
    res = differential_evolution(f, list(zip(lo, hi)), init=init, maxiter=gens, popsize=20, tol=1e-9, mutation=(0.4, 0.9),
                                 recombination=0.8, seed=sd, workers=4, updating='deferred', polish=False,
                                 callback=lambda xk, convergence=None: print('  f', round(f(xk), 3), flush=True) or False)
    z = res.x
    import cma
    es = cma.CMAEvolutionStrategy(z, 0.02, {'bounds': [lo.tolist(), hi.tolist()], 'CMA_stds': (hi - lo).tolist(),
                                              'maxfevals': 20000, 'verbose': -9, 'seed': sd + 1})
    while not es.stop():
        Z = es.ask(); es.tell(Z, [f(v) for v in Z])
    if es.result.fbest < f(z):
        z = es.result.xbest
    r = metrics(z)
    print(tag, 'W', W, 'sign4', S4, 'f %.3f' % f(z), {k: round(float(v), 3) for k, v in r.items()}, flush=True)
    print(dict(zip(FAM.names[12:], [round(float(v), 2) for v in z])))
    json.dump({'family': 'TwinDwell', 'kw': {'sign': FAM.sign, 'sign4': S4, 'dwell_deg': W}, 'x': [float(v) for v in np.concatenate([X0, z])],
               'f': float(f(z)), 'metrics': {k: float(v) for k, v in r.items()}}, open(f'runs/{tag}.json', 'w'))
