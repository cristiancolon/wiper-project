"""Reduce the tolerance sensitivity of the two-relay ten-bar by enlarging its relay stages,
without changing the motion of either blade.

Stage 2 (relay-1 output arm b1 -> link e -> relay-2 lever r2) is a four-bar carried on the
primary arm with fixed pivots R1 and R2.  Scaling it by k about R1 moves R2 and multiplies
b1, e and r2 by k; relay 2 then turns exactly as before, but a given length error produces
1/k of the angular error.
Stage 3 (relay-2 output arm b2 -> drag link c -> forearm lever s, fixed pivots R2 and the
forearm hinge H) must follow the moved R2: it is replaced by the similar four-bar on the new
base R2'H (scale rho = |R2'H| / |R2H|, turned by the angle between the two bases), and the
blade is re-mounted on the forearm turned back by the same angle.  The fold angle of the
forearm, and therefore every blade position, is unchanged.

usage: scale_stage.py <src json> <out tag> <k1> <k2> ...     writes runs/<out tag>_k<k>.json
"""
import sys, json, math, numpy as np
from wipersim import families
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim.robust import sensitivity


def rot(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def scale_relays(names, x0, k):
    I = {n: i for i, n in enumerate(names)}
    x = np.array(x0, float)
    R1 = np.array([x[I['r1x']], x[I['r1y']]]); R2 = np.array([x[I['r2x']], x[I['r2y']]]); H = np.array([x[I['hx']], x[I['hy']]])
    R2n = R1 + k * (R2 - R1)
    for n in ('r2', 'e', 'b1x', 'b1y'):
        x[I[n]] *= k
    x[I['r2x']], x[I['r2y']] = R2n
    rho = np.linalg.norm(H - R2n) / np.linalg.norm(H - R2)
    dlt = math.atan2(*(H - R2n)[::-1]) - math.atan2(*(H - R2)[::-1])
    x[I['b2x']], x[I['b2y']] = rho * rot([x[I['b2x']], x[I['b2y']]], dlt)
    x[I['s']] *= rho; x[I['c']] *= rho
    x[I['fx']], x[I['fy']] = rot([x[I['fx']], x[I['fy']]], -dlt)
    x[I['bang']] = (x[I['bang']] - math.degrees(dlt) + 180.0) % 360.0 - 180.0
    return x, rho, math.degrees(dlt)


if __name__ == '__main__':
    src, tag = sys.argv[1], sys.argv[2]
    ks = [float(v) for v in sys.argv[3:]]
    d = json.load(open(src))
    fam = getattr(families, d['family'])(**d.get('kw', {}))
    fam.lo = fam.lo.copy(); fam.hi = fam.hi.copy()
    x0 = np.array(d['x'], float)
    ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    r0 = ev.evaluate(fam.build(x0)); print('source: cov %.2f rss %.1f feasible %s' % (100 * r0['cov_dlo'], sensitivity(fam, x0)[0], r0['feasible']))
    for k in ks:
        y, rho, dlt = scale_relays(fam.names, x0, k)
        r = ev.evaluate(fam.build(y)); rss, lin, per = sensitivity(fam, y)
        top = sorted(zip(per, fam.names), reverse=True)[:6]
        inb = bool(np.all(y >= fam.lo - 1e-9) and np.all(y <= fam.hi + 1e-9))
        print('k %.2f (rho %.2f, turn %.1f deg): cov %.2f rss %.1f clear %.1f park %.1f out %.1f link %.1f trans %.1f feasible %s in-bounds %s' % (
            k, rho, dlt, 100 * r['cov_dlo'], rss, r['min_clear_mm'], r['park_viol_mm'], r['blade_out_mm'], r['link_out_mm'], r['min_trans_deg'], r['feasible'], inb),
            [(n, round(p, 1)) for p, n in top], flush=True)
        json.dump({'family': d['family'], 'kw': d.get('kw', {}), 'x': y.tolist(), 'k': k, 'cov_dlo': r['cov_dlo'], 'rss': rss},
                  open(f'runs/{tag}_k{k:g}.json', 'w'))
