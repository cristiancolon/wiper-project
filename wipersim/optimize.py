"""Global optimisation harness (differential evolution + CMA-ES polish)."""
from __future__ import annotations

import json
import math
import os
import time

import numpy as np

from .windshield import Windshield
from .evaluate import Evaluator, EvalConfig
from . import families

_EV = None
_FAM = None
_OPTS = {}


def _init(fam, h, n_steps, opts):
    global _EV, _FAM, _OPTS
    ws = Windshield()
    families.set_windshield(ws)
    _EV = Evaluator(ws, h=h, cfg=EvalConfig(n_steps=n_steps, **opts.get("cfg", {})))
    _FAM = fam
    _OPTS = opts


def objective(x):
    try:
        m = _FAM.build(x)
        r = _EV.evaluate(m)
    except Exception:
        return 10.0
    s = r["cov_dlo"] + _OPTS.get("w_glass", 0.15) * r["cov_glass"] - _OPTS.get("pen_scale", 1.0) * _EV.penalty(r)
    # mild regularisers: prefer smaller mechanisms and slower blades when coverage ties
    s -= _OPTS.get("w_travel", 0.0) * sum(r["mid_travel_mm"]) / 1e4
    if "speed_limit" in _OPTS:      # blade-tip speed cap, mm per radian of motor rotation
        s -= _OPTS.get("w_speed", 0.3) * max(0.0, max(r["max_tip_speed_mm_per_rad"]) - _OPTS["speed_limit"]) / 1000.0
    return -s


def run_de(fam, seeds=None, popsize=24, maxiter=300, h=6.0, n_steps=240, workers=4, seed=0,
           opts=None, tol=1e-7, verbose=True, init_sigma=None):
    from scipy.optimize import differential_evolution
    from multiprocessing import get_context
    opts = opts or {}
    dim = len(fam.lo)
    rng = np.random.default_rng(seed)
    npop = popsize * dim
    init = rng.uniform(fam.lo, fam.hi, size=(npop, dim))
    if seeds is not None and len(seeds):
        seeds = np.atleast_2d(seeds)
        k = 0
        for srow in seeds:
            init[k] = fam.clip(srow)
            k += 1
        if init_sigma:
            # fill a share of the population with perturbed copies of the seeds
            nfill = int(0.5 * npop)
            for q in range(nfill):
                srow = seeds[q % len(seeds)]
                init[k % npop] = fam.clip(srow + rng.normal(0, init_sigma, dim) * (fam.hi - fam.lo))
                k += 1
    t0 = time.time()
    ctx = get_context("fork")
    _init(fam, h, n_steps, opts)
    with ctx.Pool(workers, initializer=_init, initargs=(fam, h, n_steps, opts)) as pool:
        hist = []

        def cb(xk, convergence=None):
            if verbose and (len(hist) % 20 == 0):
                print(f"  gen {len(hist):4d}  best {-objective(xk):.4f}  t={time.time()-t0:.0f}s", flush=True)
            hist.append(1)

        res = differential_evolution(objective, fam.bounds, init=init, maxiter=maxiter, tol=tol,
                                     mutation=(0.4, 0.95), recombination=0.85, seed=seed,
                                     updating="deferred", workers=pool.map, polish=False, callback=cb)
    return res.x, -res.fun


def run_cma(fam, x0, sigma0=0.05, maxfevals=20000, h=6.0, n_steps=240, workers=4, seed=0, opts=None,
            verbose=True):
    import cma
    from multiprocessing import get_context
    opts = opts or {}
    span = fam.hi - fam.lo
    z0 = (np.asarray(x0) - fam.lo) / span

    ctx = get_context("fork")
    _init(fam, h, n_steps, opts)
    es = cma.CMAEvolutionStrategy(z0.tolist(), sigma0, {"bounds": [0, 1], "seed": seed + 1, "verbose": -9,
                                                        "maxfevals": maxfevals, "popsize": 4 * (4 + int(3 * math.log(len(z0))))})
    t0 = time.time()
    with ctx.Pool(workers, initializer=_init, initargs=(fam, h, n_steps, opts)) as pool:
        it = 0
        while not es.stop():
            Z = es.ask()
            X = [fam.lo + np.asarray(z) * span for z in Z]
            F = pool.map(objective, X)
            es.tell(Z, F)
            it += 1
            if verbose and it % 25 == 0:
                print(f"  cma it {it:4d} best {-es.result.fbest:.4f} sigma {es.sigma:.4f} t={time.time()-t0:.0f}s", flush=True)
    xb = fam.lo + np.asarray(es.result.xbest) * span
    return xb, -es.result.fbest


def report(fam, x, h=3.0, n_steps=720, opts=None):
    ws = Windshield()
    families.set_windshield(ws)
    ev = Evaluator(ws, h=h, cfg=EvalConfig(n_steps=n_steps, **(opts or {}).get("cfg", {})))
    m = fam.build(x)
    r = ev.evaluate(m)
    return ev, m, r
