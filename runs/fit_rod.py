"""Fit a drive-rod (coupler-point) anchor to the cam-steered fold motion; report fold error."""
import sys, json, math, numpy as np
from scipy.optimize import minimize
from wipersim.windshield import Windshield
from wipersim import families
from wipersim.linkage import Mechanism, compile_spec, solve_points
from wipersim.designs import add_rocker_drive
ws = Windshield(); families.set_windshield(ws)
d = json.load(open('results/designs/cam.json')); x = dict(zip(d['names'], d['x'])); H5 = d['kw']['H']
phis = np.linspace(0, 2*np.pi, 180, endpoint=False)
co = np.radians(np.array(d['x'][13:]))
beta = np.full_like(phis, co[0])
for k in range(1, H5+1): beta += co[2*k-1]*(np.cos(k*phis)-1) + co[2*k]*np.sin(k*phis)
u = lambda a: np.stack([np.cos(a), np.sin(a)], -1)
def paths(mx, md, lever):
    m = Mechanism('t'); G = m.ground('G', *families.pivot_xy(x['px'], x['depth'])); m.ground('M', *families.pivot_xy(mx, md))
    K, pin, info = add_rocker_drive(m, '1', 'M', G, x['th_park'], x['th_park']+x['swing'], lever, None)
    c = compile_spec(m.spec); P, ok, de, tr = solve_points(c.ops, c.par, phis, c.aux)
    iG, iK, iP = c.names.index('G'), c.names.index(K), c.names.index(pin)
    th = np.arctan2(P[:, iK, 1]-P[:, iG, 1], P[:, iK, 0]-P[:, iG, 0]) - math.radians(info['lever_off'])
    return P[:, iG], P[:, iP], P[:, iK], th, ok.all(), tr.min()
def cost(z, full=False):
    mx, md, lever, s, zeta, qx, qy = z
    pen = sum(max(0, lo-v)**2 + max(0, v-hi)**2 for v, lo, hi in ((mx,-700,700),(md,15,500),(lever,40,160),(s,60,450),(qx,-900,900),(qy,-900,900)))
    G, C1, K, th, ok, tr = paths(min(max(mx,-700),700), min(max(md,15),500), min(max(lever,40),160))
    if not ok: return 10.0
    e = u(th); n = np.stack([-e[:,1], e[:,0]], -1)
    Hh = G + x['hx']*e + x['hy']*n
    fa = th + beta
    S = Hh + s*u(fa+zeta)
    er = (K-C1); L = np.hypot(er[:,0], er[:,1])[:,None]; er = er/L; nr = np.stack([-er[:,1], er[:,0]], -1)
    Q = C1 + qx*er + qy*nr
    dd = np.hypot(*(S-Q).T)
    cg = ((Hh-S)*(Q-S)).sum(1)/(s*np.maximum(dd,1e-6))
    c = (dd.std()/s)**2 + 1e-4*pen + 0.05*float(np.clip(np.abs(cg)-0.80, 0, None).max()) + 0.05*max(0, 0.5-tr)
    if full: return dict(err_deg=float(np.degrees(dd.std()/s)), max_deg=float(np.degrees(np.abs(dd-dd.mean()).max()/s)), c=float(dd.mean()), trans_s=float(np.degrees(np.arccos(np.abs(cg).max()))))
    return c
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); best = None
for rs in range(int(sys.argv[2]) if len(sys.argv) > 2 else 40):
    z0 = np.array([rng.uniform(-700,700), rng.uniform(15,500), rng.uniform(50,150), rng.uniform(80,420), rng.uniform(-np.pi,np.pi), rng.uniform(-700,700), rng.uniform(-700,700)])
    r = minimize(cost, z0, method='Nelder-Mead', options={'maxiter': 2500, 'xatol': 1e-2, 'fatol': 1e-9})
    if best is None or r.fun < best.fun: best = r; print(rs, round(r.fun,5), cost(r.x, True), flush=True)
z = best.x; info = cost(z, True)
print('best', dict(zip(['mx','mdepth','lever','s','zeta','qx','qy'], [round(float(v),2) for v in z])), info)
json.dump({'z': z.tolist(), 'info': info}, open('runs/fit_rod.json', 'w'))
