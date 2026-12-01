"""Pure-linkage polish (guided): start from fits of the cam fold and optimise coverage at lam = 1.

usage: run_polish_fit_m.py <model: relay2|relay|coupler|sixbar> <fits json> <tag> <seed> <ntop> <evals per stage>
"""
import sys, json, time, math, numpy as np
from multiprocessing import get_context
import cma
from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig
from wipersim import families
from wipersim import blend as B
from wipersim.render import render_design

model = sys.argv[1]; fits = sys.argv[2]; tag = sys.argv[3]; seed = int(sys.argv[4]); ntop = int(sys.argv[5]); fe = int(sys.argv[6])
skip = int(sys.argv[7]) if len(sys.argv) > 7 else 0
F = json.load(open(f'runs/{fits}.json')); H = 5
_EV = None
def init():
    global _EV
    ws = Windshield(); families.set_windshield(ws)
    _EV = Evaluator(ws, h=6.0, cfg=EvalConfig(n_steps=240))
def mk(sg):
    if model == 'relay2': return B.BlendDoubleRelay(H=H, sign=sg[0], sign2=sg[1], sign3=sg[2])
    cls = {'relay': B.BlendRelay, 'coupler': B.BlendEightBar, 'sixbar': B.BlendSixBar}[model]
    return cls(H=H, sign=sg[0], sign2=sg[1])
def sign_of(rec):
    if model == 'relay2': return tuple(rec['sign'])
    return (rec['sign'], rec.get('sign2', 1), 1)
def score(sg, x, wfit):
    fam = mk(sg)
    r, pen = B.evaluate_blend(_EV, fam, fam.compiled(), x, 1.0)
    s = r['cov_dlo'] + 0.15 * r['cov_glass'] - _EV.penalty(r) - pen
    # guidance: stay near the cam fold while constraints are being repaired (weight decays to 0)
    s -= wfit * math.radians(r['fold_rms_deg']) ** 2
    return s, r
def obj(args):
    sg, x, wfit = args
    return -score(sg, x, wfit)[0]
if __name__ == '__main__':
    rng = np.random.default_rng(seed); init()
    fam0 = mk((1, 1, 1)); lo, hi = fam0.lo, fam0.hi; span = hi - lo
    results = []
    with get_context('fork').Pool(4, initializer=init) as pool:
        for k, rec in enumerate(F[skip:skip + ntop]):
            sg = sign_of(rec); x = np.array(rec['x']); t0 = time.time()
            s0, r0 = score(sg, x, 0.0)
            print(f'fit {k} sign {sg} start: score {s0:.3f} cov {r0["cov_dlo"]:.3f} out {r0["blade_out_mm"]:.0f} clear {r0["min_clear_mm"]:.0f} park {r0["park_viol_mm"]:.0f} link {r0["link_out_mm"]:.0f} rms {r0["fold_rms_deg"]:.1f}', flush=True)
            # the cam coefficients are the fixed target; only geometry and linkage dimensions move
            idx = np.array(list(range(13)) + list(range(13 + fam0.ncam, len(lo))))
            best = (-1e9, x.copy())
            for wfit, sig in ((6.0, 0.015), (3.0, 0.015), (1.5, 0.012), (0.7, 0.01), (0.7, 0.006), (0.3, 0.006), (0.1, 0.005), (0.0, 0.005), (0.0, 0.004)):
                # each stage restarts from the best pure-linkage solution found so far (elitist)
                xs = best[1] if best[0] > -1e8 else x
                zf = (fam0.clip(xs) - lo) / span
                def full(z, zf=zf):
                    zz = zf.copy(); zz[idx] = np.clip(np.asarray(z), 0, 1); return lo + zz * span
                es = cma.CMAEvolutionStrategy(zf[idx].tolist(), sig, {'bounds': [0, 1], 'seed': int(rng.integers(1, 1 << 30)), 'verbose': -9, 'maxfevals': fe, 'popsize': 40})
                while not es.stop():
                    Z = es.ask(); es.tell(Z, pool.map(obj, [(sg, full(z), wfit) for z in Z], chunksize=5))
                for cand in (full(es.result.xbest), full(es.result.xfavorite)):
                    s1, r1 = score(sg, cand, 0.0)
                    if s1 > best[0]:
                        best = (s1, cand.copy())
                x = best[1]
                s1, r1 = score(sg, x, 0.0)
                print(f'   wfit {wfit} sig {sig} -> best score {s1:.4f} cov {r1["cov_dlo"]:.4f} trans {r1["min_trans_deg"]:.1f} out {r1["blade_out_mm"]:.1f} clear {r1["min_clear_mm"]:.1f} park {r1["park_viol_mm"]:.1f} rms {r1["fold_rms_deg"]:.1f} t={time.time()-t0:.0f}s', flush=True)
            results.append((s1, sg, x))
            json.dump([(s_, sg_, xx.tolist()) for s_, sg_, xx in results], open(f'runs/{tag}_partial.json', 'w'))
    results.sort(key=lambda t: -t[0])
    json.dump([(s_, sg, xx.tolist()) for s_, sg, xx in results], open(f'runs/{tag}_all.json', 'w'))
    print('ranking', [(round(s_, 4), sg) for s_, sg, xx in results], flush=True)
    sc, sg, x = results[0]
    fam = mk(sg)
    if model == 'relay2':
        f8 = families.TenBarDoubleRelay(sign=sg[0], sign2=sg[1], sign3=sg[2]); x8 = fam.to_family(x); kw = {'sign': sg[0], 'sign2': sg[1], 'sign3': sg[2]}
    elif model == 'relay':
        f8 = families.EightBarRelay(sign=sg[0], sign2=sg[1]); x8 = fam.to_family(x); kw = {'sign': sg[0], 'sign2': sg[1]}
    elif model == 'coupler':
        f8 = families.EightBarArticulated(sign=sg[0], sign2=sg[1]); x8 = fam.to_eightbar(x); kw = {'sign': sg[0], 'sign2': sg[1]}
    else:
        f8 = families.SixBarArticulated(sign=sg[0]); x8 = fam.to_family(x); kw = {'sign': sg[0]}
    ws = Windshield(); families.set_windshield(ws); ev = Evaluator(ws, h=3.0, cfg=EvalConfig(n_steps=720))
    m = f8.build(f8.clip(x8), name=tag); r = render_design(ev, m, f'runs/{tag}.png')
    res = {k: v for k, v in r.items() if not k.startswith('_')}
    print('exact rig:', json.dumps(res))
    json.dump({'family': type(f8).__name__, 'kw': kw, 'x': f8.clip(x8).tolist(), 'names': f8.names, 'res': res, 'spec': m.spec},
              open(f'runs/{tag}.json', 'w'), indent=1)
