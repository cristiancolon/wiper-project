"""Stage B of the dwell-drive synthesis: place a normalised arc four-bar (dwell_arc.py) against the arm.

The four-bar is scaled by s, turned by beta about the motor shaft (on the centreline, mdepth below the
glass) and timed by the rest-window centre wc; the arm lever and the link length follow from the arc
(TwinDwell).  The placement is searched with the objective of dwell_synth.py, then all ten drive
dimensions are polished with it.

usage: dwell_place.py <arc json> <out tag> [seed]
"""
import sys, json, math
import numpy as np
A = json.load(open(sys.argv[1]))
sys.argv = [sys.argv[0], str(A['W']), str(A['sign'])] + sys.argv[2:]
exec(open('runs/dwell_synth.py').read().split("if __name__ == '__main__':")[0])
g, l, r, cxn, cyn, a0 = A['z']


def place(p):
    s, beta, mdepth, wc = p
    M = np.array(families.pivot_xy(0.0, mdepth))
    S = M + s * g * np.array([math.cos(math.radians(beta)), math.sin(math.radians(beta))])
    bdepth = families.cowl_v(S[0]) - S[1]
    psi = a0 + beta - (wc - W / 2)
    psi = (psi + 180) % 360 - 180
    return np.array([mdepth, s, psi, S[0], bdepth, s * l, s * r, s * cxn, s * cyn, wc])


def fp(p):
    z = place(p)
    if not (np.all(z >= FAM.lo[12:]) and np.all(z <= FAM.hi[12:])):
        return 1e4
    return f(z)


if __name__ == '__main__':
    from scipy.optimize import differential_evolution
    tag = sys.argv[3]; sd = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    bounds = [(10, 250), (-180, 180), (15, 880), (-W / 2 + 5, W / 2 - 5)]
    res = differential_evolution(fp, bounds, maxiter=150, popsize=30, tol=1e-10, seed=sd, polish=False)
    z = place(res.x)
    print('placed', round(res.fun, 3), {k: round(float(v), 3) for k, v in metrics(z).items()}, flush=True)
    import cma
    lo, hi = FAM.lo[12:].copy(), FAM.hi[12:].copy(); lo[9], hi[9] = -W / 2 + 5, W / 2 - 5
    for sig in (0.01, 0.003):
        es = cma.CMAEvolutionStrategy(z, sig, {'bounds': [lo.tolist(), hi.tolist()], 'CMA_stds': (hi - lo).tolist(), 'maxfevals': 15000,
                                               'verbose': -9, 'seed': sd + 1})
        while not es.stop():
            Z = es.ask(); es.tell(Z, [f(v) for v in Z])
        if es.result.fbest < f(z):
            z = es.result.xbest
        print('polished', round(f(z), 3), {k: round(float(v), 3) for k, v in metrics(z).items()}, flush=True)
    print(dict(zip(FAM.names[12:], [round(float(v), 2) for v in z])))
    json.dump({'family': 'TwinDwell', 'kw': {'sign': FAM.sign, 'sign4': S4, 'dwell_deg': W}, 'x': [float(v) for v in np.concatenate([X0, z])],
               'f': float(f(z)), 'metrics': {k: float(v) for k, v in metrics(z).items()}, 'arc': sys.argv[1]}, open(f'runs/{tag}.json', 'w'))
