"""Guided pure-linkage polish of the two-relay ten-bar WITH a tolerance-sensitivity limit.

Same procedure as run_polish_fit_m.py (start from linkage fits of the ideal fold, optimise
coverage while a decaying penalty holds the fold near that ideal), plus a penalty on the
blade-end movement caused by manufacturing tolerances (wipersim/robust.py).  The allowance
is tightened in step with the guidance.

usage: run_polish_robust.py <fits json> <tag> <seed> <ntop> <evals per stage> [skip] [final allow mm]
"""
import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim import blend as B
from wipersim.robust import sensitivity, tolerance_vector

fits = sys.argv[1]; tag = sys.argv[2]; seed = int(sys.argv[3]); ntop = int(sys.argv[4]); fe = int(sys.argv[5])
skip = int(sys.argv[6]) if len(sys.argv) > 6 else 0
ALLOW = float(sys.argv[7]) if len(sys.argv) > 7 else 8.0
F = json.load(open(f'runs/{fits}.json')); H = 5
_EV = None
def init():
    global _EV
    ws = Windshield(); families.set_windshield(ws)
    _EV = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240, clearance=12.0, park_margin=12.0, edge_margin=13.5, min_trans_deg=34.0))
def mk(sg): return B.BlendDoubleRelay(H=H, sign=sg[0], sign2=sg[1], sign3=sg[2])
def rss_of(sg, fam, x):
    f8 = families.TenBarDoubleRelay(sign=sg[0], sign2=sg[1], sign3=sg[2])
    try:
        return sensitivity(f8, f8.clip(fam.to_family(x)), n=90)[0]
    except Exception:
        return 1e3
def score(sg, x, wfit, allow):
    fam = mk(sg)
    r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, 1.0)
    s = r['cov_dlo'] + 0.15 * r['cov_glass'] - _EV.penalty(r) - pen
    s -= wfit * math.radians(r['fold_rms_deg']) ** 2
    rss = rss_of(sg, fam, x)
    s -= 0.02 * max(0.0, min(rss, 300.0) - allow)
    r['rss'] = rss
    return s, r
def obj(args):
    sg, x, wfit, allow = args
    return -score(sg, x, wfit, allow)[0]
if __name__ == '__main__':
    rng = np.random.default_rng(seed); init()
    fam0 = mk((1, 1, 1)); lo, hi = fam0.lo, fam0.hi; span = hi - lo
    results = []
    with get_context('fork').Pool(4, initializer=init) as pool:
        for k, rec in enumerate(F[skip:skip + ntop]):
            sg = tuple(rec['sign']) if 'sign' in rec else tuple(rec[1]); x = np.array(rec['x'] if 'x' in rec else rec[2]); t0 = time.time()
            s0, r0 = score(sg, x, 0.0, ALLOW)
            print(f'fit {k} sign {sg} start: score {s0:.3f} cov {r0["cov_dlo"]:.3f} rss {r0["rss"]:.0f} clear {r0["min_clear_mm"]:.0f} park {r0["park_viol_mm"]:.0f}', flush=True)
            idx = np.array(list(range(13)) + list(range(13 + fam0.ncam, len(lo))))
            best = (-1e9, x.copy())
            for wfit, sig, allow in ((6.0, 0.02, 60), (3.0, 0.02, 40), (1.5, 0.015, 25), (0.7, 0.012, 16), (0.7, 0.008, 12),
                                     (0.3, 0.008, ALLOW), (0.1, 0.006, ALLOW), (0.0, 0.006, ALLOW), (0.0, 0.004, ALLOW), (0.0, 0.003, ALLOW)):
                xs = best[1] if best[0] > -1e8 else x
                allow = max(allow, ALLOW)
                zf = (fam0.clip(xs) - lo) / span
                def full(z, zf=zf):
                    zz = zf.copy(); zz[idx] = np.clip(np.asarray(z), 0, 1); return lo + zz * span
                es = cma.CMAEvolutionStrategy(zf[idx].tolist(), sig, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 40})
                while not es.stop():
                    Z = es.ask(); es.tell(Z, pool.map(obj, [(sg, full(z), wfit, allow) for z in Z], chunksize=5))
                for cand in (full(es.result.xbest), full(es.result.xfavorite)):
                    s1, r1 = score(sg, cand, 0.0, ALLOW)
                    if s1 > best[0]:
                        best = (s1, cand.copy())
                x = best[1]
                s1, r1 = score(sg, x, 0.0, ALLOW)
                print(f'   wfit {wfit} allow {allow} -> score {s1:.4f} cov {r1["cov_dlo"]:.4f} rss {r1["rss"]:.1f} trans {r1["min_trans_deg"]:.1f} out {r1["blade_out_mm"]:.1f} clear {r1["min_clear_mm"]:.1f} park {r1["park_viol_mm"]:.1f} t={time.time()-t0:.0f}s', flush=True)
            fam = mk(sg)
            results.append((s1, list(sg), fam.to_family(x).tolist(), r1['cov_dlo'], r1['rss']))
            json.dump(sorted(results, key=lambda t: -t[0]), open(f'runs/{tag}_all.json', 'w'))
    results.sort(key=lambda t: -t[0])
    print('ranking', [(round(t[0], 4), t[1], round(t[3], 4), round(t[4], 1)) for t in results], flush=True)
    sc, sg, x8, cov, rss = results[0]
    json.dump({'family': 'TenBarDoubleRelay', 'kw': {'sign': sg[0], 'sign2': sg[1], 'sign3': sg[2]}, 'x': x8, 'score': sc, 'cov_dlo': cov, 'rss': rss},
              open(f'runs/{tag}.json', 'w'))
