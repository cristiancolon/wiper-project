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
    if "mc" in opts:        # evaluator for the mis-built copies: its own (plain) margins, coarser grid
        mc = opts["mc"]
        _OPTS["_mc_ev"] = Evaluator(ws, h=mc.get("h", h), cfg=EvalConfig(n_steps=mc.get("n_steps", n_steps), **mc.get("cfg", opts.get("cfg", {}))))


def objective(x):
    try:
        m = _FAM.build(x)
        if _OPTS.get("mirror"):     # score the left-right mirror image (matters only for the legal areas)
            from .linkage import Mechanism, mirror_spec
            m = Mechanism.from_spec(mirror_spec(m.spec))
        r = _EV.evaluate(m)
    except Exception:
        return 10.0
    s = (_OPTS.get("w_cov", 1.0) * r["cov_dlo"] + _OPTS.get("w_glass", 0.15) * r["cov_glass"]
         - _OPTS.get("pen_scale", 1.0) * _EV.penalty(r))
    s -= m.spec.get("meta", {}).get("extra_penalty", 0.0)      # family-specific limits (e.g. cam pressure angle)
    if "zone_targets" in _OPTS:     # shortfall against given wiped fractions of legal areas A, B, C
        short = sum(max(0.0, t - r["zone_" + k]) for k, t in _OPTS["zone_targets"].items())
        s -= _OPTS.get("w_zone", 20.0) * short
    if "robust" in _OPTS:           # tolerance sensitivity: blade-end movement (mm, RSS) above the allowance
        from .robust import sensitivity
        rb = _OPTS["robust"]
        rss, _, _ = sensitivity(_FAM, x, tol=rb.get("tol"), n=rb.get("n", 120))
        s -= rb.get("w", 0.02) * max(0.0, rss - rb["allow"])
    if "mc" in _OPTS:               # the same mechanism built with fixed sets of dimension errors: worst rule shortfall
        from .robust import as_built
        mc = _OPTS["mc"]
        build, x0, names, kinds = as_built(_FAM, x)
        key = (len(x0), mc.get("n", 6), mc.get("seed", 0))
        if _OPTS.get("_mc_key") != key:
            _OPTS["_mc_key"] = key
            _OPTS["_mc_U"] = np.random.default_rng(mc.get("seed", 0)).uniform(-1, 1, (mc.get("n", 6), len(x0)))
        t = mc.get("t", 0.5)
        scale = np.array([{"len": t, "ang": 0.4 * t, "none": 0.0}[k] for k in kinds])
        worst = 0.0
        for u in _OPTS["_mc_U"]:
            try:
                evm = _OPTS["_mc_ev"]
                worst = max(worst, evm.penalty(evm.evaluate(build(x0 + u * scale))))
            except Exception:
                worst = max(worst, 3.0)
        s -= mc.get("w", 1.0) * worst
    if "anchor" in _OPTS:           # stay near a reference parameter vector (used for the factory-style baseline)
        ax, asc = _OPTS["anchor"]
        s -= _OPTS.get("w_anchor", 0.1) * float(np.mean(((np.asarray(x, float) - ax) / asc) ** 2))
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


def run_cma_elitist(fam, x0, sigmas=(0.008, 0.005, 0.003), maxfevals=6000, h=3.0, n_steps=720, workers=4,
                    seed=0, opts=None, verbose=True):
    """Local polish that never returns something worse than its starting point.

    The coverage landscape is finely rugged (raster and time-step effects), so a plain CMA
    run started on a sharp optimum can drift away.  Each stage restarts from the best point
    seen so far; the start point itself is always evaluated.
    """
    import cma
    from multiprocessing import get_context
    opts = opts or {}
    span = fam.hi - fam.lo
    ctx = get_context("fork")
    _init(fam, h, n_steps, opts)
    xbest = fam.clip(np.asarray(x0, float))
    fbest = objective(xbest)
    if verbose:
        print(f"  elitist start {-fbest:.4f}", flush=True)
    with ctx.Pool(workers, initializer=_init, initargs=(fam, h, n_steps, opts)) as pool:
        for k, sg in enumerate(sigmas):
            z0 = (xbest - fam.lo) / span
            es = cma.CMAEvolutionStrategy(z0.tolist(), sg, {"bounds": [0, 1], "seed": seed + 11 * k + 1, "verbose": -9,
                                                            "maxfevals": maxfevals, "popsize": 32})
            while not es.stop():
                Z = es.ask()
                X = [fam.lo + np.asarray(z) * span for z in Z]
                F = pool.map(objective, X)
                es.tell(Z, F)
                i = int(np.argmin(F))
                if F[i] < fbest:
                    fbest, xbest = F[i], X[i].copy()
            if verbose:
                print(f"  elitist sigma {sg}: best {-fbest:.4f}", flush=True)
    return xbest, -fbest
