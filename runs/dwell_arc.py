"""Stage A of the dwell-drive synthesis: four-bars whose coupler point runs along a circular arc.

Normalised four-bar: crank of radius 1 about the origin, rocker pivot at (g, 0), coupler l, rocker r,
coupler point (cx, cy) in the coupler frame (origin at the crank pin, x towards the coupler-rocker
joint).  Over a window of W degrees of crank rotation the coupler point should stay on a circle; over
the rest of the turn it should leave it to one side only, as far as possible.  Scored by

    e / d      e = largest distance from the fitted circle inside the window,
               d = largest distance from it outside the window (the throw that moves the arm),

with the four-bar's transmission angle at least 35 deg, the arc seen from its centre spanning at most
100 deg (so the link from the arc to the arm keeps a usable transmission angle while the arm rests) and
the excursion on one side of the circle only.  A blade end 1.6 m from the arm pivot that travels about
1250 mm in its stroke moves roughly 1250 x e / d mm while it rests.

usage: dwell_arc.py <W deg> <sign> <out tag> [generations] [seed]
"""
import sys, json, math
import numpy as np

W = float(sys.argv[1]); SG = int(sys.argv[2])
A_ALL = np.radians(np.arange(0, 360, 0.5))


def curve(z, a):
    g, l, r, cx, cy = z[:5]
    Q = np.stack([np.cos(a), np.sin(a)], -1)
    B = np.array([g, 0.0])
    d = B - Q; dist = np.hypot(d[:, 0], d[:, 1]); e = d / dist[:, None]; n = np.stack([-e[:, 1], e[:, 0]], -1)
    xx = (l * l - r * r + dist * dist) / (2 * dist); h2 = l * l - xx * xx
    if (h2 <= 0).any():
        return None, None
    T = Q + xx[:, None] * e + SG * np.sqrt(h2)[:, None] * n
    u = T - Q; u /= np.hypot(u[:, 0], u[:, 1])[:, None]; v = np.stack([-u[:, 1], u[:, 0]], -1)
    C = Q + cx * u + cy * v
    cmu = (l * l + r * r - dist * dist) / (2 * l * r)
    trans = np.degrees(np.arcsin(np.sqrt(np.clip(1 - cmu ** 2, 0, 1)))).min()
    return C, trans


def fit(C):
    A = np.column_stack([2 * C[:, 0], 2 * C[:, 1], np.ones(len(C))]); b = (C ** 2).sum(1)
    (x0, y0, c), *_ = np.linalg.lstsq(A, b, rcond=None)
    return np.array([x0, y0]), math.sqrt(max(c + x0 * x0 + y0 * y0, 1e-12))


def score(z, full=False):
    a0 = math.radians(z[5])
    C, trans = curve(z, A_ALL + a0)
    if C is None:
        return 1e3 if not full else None
    k = int(round(W / 0.5))
    O, R = fit(C[:k + 1])
    rad = np.hypot(*(C - O).T) - R
    e = np.abs(rad[:k + 1]).max()
    out = rad[k + 1:]
    dpos, dneg = out.max(), -out.min()
    d = max(dpos, dneg); wrong = min(dpos, dneg)
    ang = np.unwrap(np.arctan2(C[:k + 1, 1] - O[1], C[:k + 1, 0] - O[0]))
    span = math.degrees(abs(ang[-1] - ang[0]))
    s = e / max(d, 1e-9) + 0.01 * max(0.0, 35.0 - trans) + 0.01 * max(0.0, span - 100.0) + 0.5 * max(0.0, wrong - 2 * e) / max(d, 1e-9)
    s += 0.01 * max(0.0, 0.3 - d / R)        # a throw of at least 30% of the arc radius
    if full:
        return {'ratio': e / d, 'e': e, 'd': d, 'R': R, 'O': O.tolist(), 'trans': trans, 'span': span, 'outward': bool(dpos > dneg),
                'wrong_side': wrong, 'score': s}
    return s


if __name__ == '__main__':
    from scipy.optimize import differential_evolution
    tag = sys.argv[3]; gens = int(sys.argv[4]) if len(sys.argv) > 4 else 800; sd = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    bounds = [(1.5, 8.0), (1.5, 10.0), (1.0, 10.0), (-10, 10), (-10, 10), (0, 360)]
    best = None
    for rep in range(3):
        res = differential_evolution(score, bounds, maxiter=gens, popsize=30, tol=1e-12, mutation=(0.4, 0.95), recombination=0.9,
                                     seed=sd * 10 + rep, workers=4, updating='deferred', polish=False)
        import cma
        es = cma.CMAEvolutionStrategy(res.x, 0.05, {'bounds': [[b[0] for b in bounds], [b[1] for b in bounds]], 'verbose': -9,
                                                    'maxfevals': 30000, 'seed': sd + rep + 1})
        es.optimize(score)
        z = es.result.xbest if es.result.fbest < res.fun else res.x
        r = score(z, True)
        print('rep', rep, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items() if k != 'O'}, flush=True)
        if best is None or r['score'] < best[1]['score']:
            best = (z, r)
    z, r = best
    print(tag, 'W', W, 'sign', SG, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    print(dict(zip(['g', 'l', 'r', 'cx', 'cy', 'a0'], [round(float(v), 4) for v in z])))
    json.dump({'W': W, 'sign': SG, 'z': [float(v) for v in z], 'r': r}, open(f'runs/{tag}.json', 'w'))
