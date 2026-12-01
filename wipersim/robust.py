"""Sensitivity of a mechanism to manufacturing tolerances.

A linkage that only clears its constraints with exact dimensions is not a usable answer:
link lengths and pivot positions are made to a fraction of a millimetre and every pin has
play.  This module measures how far the blade ends move when each dimension of a design is
off by its tolerance, by finite differences on the kinematics alone (no raster, so it is
cheap enough to sit inside the optimiser).
"""
from __future__ import annotations

import numpy as np

from .linkage import compile_spec, solve_points

ANGLE_KEYS = ("th_park", "swing", "tilt", "bang", "psi", "lead")


def tolerance_vector(names, tol_mm=0.5, tol_deg=0.2, skip=()):
    """Per-parameter tolerance: degrees for angle parameters, millimetres for the rest.
    Parameters whose name starts with one of ``skip`` get zero (e.g. cam coefficients)."""
    t = np.empty(len(names))
    for i, nm in enumerate(names):
        if any(nm.startswith(s) for s in skip):
            t[i] = 0.0
        elif any(a in nm for a in ANGLE_KEYS):
            t[i] = tol_deg
        else:
            t[i] = tol_mm
    return t


def blade_points(fam, x, phis, build=None):
    comp = compile_spec((build or fam.build)(x).spec)
    pts, ok, deficit, trans = solve_points(comp.ops, comp.par, phis + comp.park_phi, comp.aux)
    idx = [i for b in comp.blades for i in b]
    return pts[:, idx, :], bool(ok.all())


def as_built(fam, x0):
    """(build function, start vector, names, kinds) for tolerance work on any family.

    Families whose motion comes from a cut cam provide ``tol_spec`` and ``build_asbuilt``: the
    cam keeps its nominal shape while the dimensions around it move.  For pure linkages every
    entry of x is a dimension and the mechanism is simply rebuilt."""
    x0 = np.asarray(x0, float)
    if hasattr(fam, "build_asbuilt"):
        names, kinds = fam.tol_spec()
        xe0 = np.r_[x0, np.zeros(len(names) - len(x0))]
        return (lambda xe: fam.build_asbuilt(x0, xe)), xe0, names, kinds
    kinds = ["ang" if any(a in nm for a in ANGLE_KEYS) else "len" for nm in fam.names]
    return fam.build, x0, list(fam.names), kinds


def sensitivity(fam, x, tol=None, n=180, step=0.05):
    """Worst blade-end displacement caused by the tolerances.

    Returns (rss_mm, worst_mm, per_param): ``rss_mm`` is the root-sum-square over all
    parameters of |dP/dx_i| * tol_i, maximised over the motor angle and the blade ends;
    ``worst_mm`` adds the contributions linearly (every error at its limit in the worst
    direction); ``per_param`` is each parameter's own worst contribution in mm.
    """
    build, x, names, kinds = as_built(fam, x)
    if tol is None:
        tol = np.array([{"len": 0.5, "ang": 0.2, "none": 0.0}[k] for k in kinds])
    elif len(tol) < len(x):
        tol = np.r_[tol, np.zeros(len(x) - len(tol))]
    phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p0, ok0 = blade_points(fam, x, phis, build)
    if not ok0:
        return 1e3, 1e3, np.full(len(x), 1e3)
    sq = np.zeros(p0.shape[:2]); lin = np.zeros(p0.shape[:2]); per = np.zeros(len(x))
    for i in range(len(x)):
        if tol[i] == 0.0:
            continue
        xp = x.copy(); xp[i] += step
        xm = x.copy(); xm[i] -= step
        pp, okp = blade_points(fam, xp, phis, build)
        pm, okm = blade_points(fam, xm, phis, build)
        if not (okp and okm):
            return 1e3, 1e3, np.full(len(x), 1e3)
        d = np.linalg.norm(pp - pm, axis=2) / (2 * step) * tol[i]
        sq += d * d; lin += d; per[i] = d.max()
    return float(np.sqrt(sq).max()), float(lin.max()), per
