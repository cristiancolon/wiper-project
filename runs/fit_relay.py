"""Fit a relay (bell-crank on the arm) fold drive to the cam-steered fold motion.

Chain: crank pin 2 -> rod A -> relay lever (pivoted on the primary arm at R) -> drag link -> forearm lever.
The relay may swing through the dead centre of the drag link, which reverses the forearm and
so produces several fold "kicks" per motor revolution with pin joints only.
"""
import sys, json, math, numpy as np, cma
from wipersim.windshield import Windshield
from wipersim import families
from wipersim.linkage import Mechanism, compile_spec, solve_points
from wipersim.designs import add_rocker_drive

src = sys.argv[1] if len(sys.argv) > 1 else 'cam'
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
nrest = int(sys.argv[3]) if len(sys.argv) > 3 else 12
ws = Windshield(); families.set_windshield(ws)
d = json.load(open(f'results/designs/{src}.json')); x = dict(zip(d['names'], d['x'])); H5 = d['kw']['H']
N = 240
phis = np.linspace(0, 2*np.pi, N, endpoint=False)
co = np.radians(np.array(d['x'][13:]))
beta = np.full_like(phis, co[0])
for k in range(1, H5+1): beta += co[2*k-1]*(np.cos(k*phis)-1) + co[2*k]*np.sin(k*phis)
u = lambda a: np.stack([np.cos(a), np.sin(a)], -1)
m = Mechanism('t'); G_ = m.ground('G', *families.pivot_xy(x['px'], x['depth'])); m.ground('M', *families.pivot_xy(x['mx'], x['mdepth']))
K, pin, info = add_rocker_drive(m, '1', 'M', G_, x['th_park'], x['th_park']+x['swing'], x['lever'], None)
c0 = compile_spec(m.spec); P, ok, de, tr = solve_points(c0.ops, c0.par, phis, c0.aux)
G = P[:, c0.names.index('G')]; Mxy = P[:, c0.names.index('M')]
Kp = P[:, c0.names.index(K)]
th = np.arctan2(Kp[:, 1]-G[:, 1], Kp[:, 0]-G[:, 0]) - math.radians(info['lever_off'])
ph1 = math.radians(m.spec['points'][pin]['phase_deg'])
e = u(th); n = np.stack([-e[:, 1], e[:, 0]], -1)
Hh = G + x['hx']*e + x['hy']*n
target = th + beta                       # forearm absolute direction

def dyad(A, B, la, lb, sg):
    dv = B - A; dd = np.hypot(dv[:, 0], dv[:, 1]); ex = dv/dd[:, None]; nx = np.stack([-ex[:, 1], ex[:, 0]], -1)
    a = (la*la - lb*lb + dd*dd)/(2*dd); h2 = la*la - a*a
    bad = float(np.clip(-h2, 0, None).sum()); h = np.sqrt(np.clip(h2, 0, None))
    Pp = A + a[:, None]*ex + sg*h[:, None]*nx
    cosang = (la*la + lb*lb - dd*dd)/(2*la*lb)       # angle at the new joint between the two bars
    return Pp, bad, cosang

lo = np.array([20, -np.pi, 0, -150, 40, 100, -400, -400, 40, 60], float)
hi = np.array([300, np.pi, 900, 150, 400, 1700, 400, 400, 400, 1300], float)
def mech(z, s1, s2):
    rq, psi, rx, ry, r1, a, bx, by, s, c = z
    Q = Mxy + rq*u(phis + ph1 + psi)
    R = G + rx*e + ry*n
    A1, bad1, cos1 = dyad(R, Q, r1, a, s1)
    er = (A1 - R)/r1; nr = np.stack([-er[:, 1], er[:, 0]], -1)
    B1 = R + bx*er + by*nr
    S, bad2, cos2 = dyad(Hh, B1, s, c, s2)
    ang = np.arctan2(S[:, 1]-Hh[:, 1], S[:, 0]-Hh[:, 0])
    return ang, bad1 + bad2, cos1, cos2
def cost(zn, s1, s2, full=False):
    z = lo + np.clip(zn, 0, 1)*(hi - lo)
    ang, bad, cos1, cos2 = mech(z, s1, s2)
    dlt = ang - target
    cm = math.atan2(np.sin(dlt).mean(), np.cos(dlt).mean())
    er = np.angle(np.exp(1j*(dlt - cm)))
    c = float((er**2).mean()) + 2e-5*bad + 0.05*float(np.clip(np.abs(cos1) - 0.80, 0, None).max()) + 0.05*float(np.clip(np.abs(cos2) - 0.82, 0, None).max())
    if full:
        return dict(rms_deg=float(np.degrees(np.sqrt((er**2).mean()))), max_deg=float(np.degrees(np.abs(er).max())), zeta=cm,
                    bad=bad, trans1=float(np.degrees(np.arccos(np.abs(cos1).max()))), trans2=float(np.degrees(np.arccos(np.abs(cos2).max()))))
    return c
rng = np.random.default_rng(seed); res = []
for s1 in (1, -1):
    for s2 in (1, -1):
        for rs in range(nrest):
            es = cma.CMAEvolutionStrategy(rng.uniform(0.1, 0.9, len(lo)).tolist(), 0.28, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': 14000, 'popsize': 22})
            while not es.stop():
                Z = es.ask(); es.tell(Z, [cost(np.asarray(zz), s1, s2) for zz in Z])
            zb = np.clip(np.asarray(es.result.xbest), 0, 1)
            res.append((es.result.fbest, (lo + zb*(hi-lo)).tolist(), s1, s2, cost(zb, s1, s2, True)))
res.sort(key=lambda t: t[0])
for f, z, s1, s2, inf in res[:6]:
    print(round(f, 5), s1, s2, {k: round(v, 2) for k, v in inf.items()}, [round(v, 1) for v in z], flush=True)
json.dump([{'cost': f, 'z': z, 's1': s1, 's2': s2, 'info': inf} for f, z, s1, s2, inf in res[:12]], open(f'runs/fit_relay_{src}.json', 'w'), indent=1)
