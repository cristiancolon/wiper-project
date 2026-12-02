"""Sensitivity of a mechanism to manufacturing tolerances.

A linkage that only clears its constraints with exact dimensions is not a usable answer:
link lengths and pivot positions are made to a fraction of a millimetre and every pin has
play.  This module measures how far the blade ends move when each dimension of a design is
off by its tolerance, by finite differences on the kinematics alone (no raster, so it is
cheap enough to sit inside the optimiser).
"""
from __future__ import annotations

import math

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


def spec_dims(spec):
    """Every drawing dimension of a pin-jointed mechanism, as (point, field, kind):
    both coordinates of each ground pivot, crank radius and pin angle, the two bar lengths of each
    joint, and the distance and angle of each point fixed on a link."""
    dims = []
    for nm, p in spec["points"].items():
        t = p["type"]
        if t == "ground":
            dims += [(nm, "x", "len"), (nm, "y", "len")]
        elif t == "crank":
            dims += [(nm, "r", "len"), (nm, "phase", "ang")]
        elif t == "dyad":
            dims += [(nm, "la", "len"), (nm, "lb", "len")]
        elif t == "rigid":
            if math.hypot(*p["xy"]) > 1e-9:
                dims += [(nm, "rad", "len"), (nm, "ang", "ang")]
        else:
            raise ValueError(f"no drawing-level tolerance model for a '{t}' point")
    return dims


class _Built:
    def __init__(self, spec):
        self.spec = spec


def spec_perturbed(spec, dims, e):
    """The mechanism with error e[i] (mm or degrees) on dimension dims[i]."""
    pts = {k: dict(v) for k, v in spec["points"].items()}
    out = dict(spec); out["points"] = pts
    for (nm, fld, kind), v in zip(dims, e):
        if v == 0.0:
            continue
        p = pts[nm]
        if fld == "x":
            p["xy"] = [p["xy"][0] + v, p["xy"][1]]
        elif fld == "y":
            p["xy"] = [p["xy"][0], p["xy"][1] + v]
        elif fld == "r":
            p["r"] = p["r"] + v
        elif fld == "phase":
            p["phase_deg"] = p["phase_deg"] + v
        elif fld in ("la", "lb"):
            p[fld] = p[fld] + v
        elif fld == "rad":
            x, y = p["xy"]; r = math.hypot(x, y); p["xy"] = [x * (r + v) / r, y * (r + v) / r]
        elif fld == "ang":
            x, y = p["xy"]; c, s_ = math.cos(math.radians(v)), math.sin(math.radians(v)); p["xy"] = [c * x - s_ * y, s_ * x + c * y]
    return _Built(out)


def as_built(fam, x0):
    """(build function, start vector, names, kinds) for tolerance work on any family.

    Families whose motion comes from a cut cam provide ``tol_spec`` and ``build_asbuilt``: the
    cam keeps its nominal shape while the dimensions around it move.  Families marked
    ``spec_tolerance`` are perturbed at drawing level (spec_dims): their parameters place several
    parts at once, so moving one parameter would not be one part's error.  For the other pure
    linkages every entry of x is a dimension and the mechanism is simply rebuilt."""
    x0 = np.asarray(x0, float)
    if getattr(fam, "spec_tolerance", False):
        spec = fam.build(x0).spec
        dims = spec_dims(spec)
        return (lambda e: spec_perturbed(spec, dims, e)), np.zeros(len(dims)), [f"{a}.{b}" for a, b, _ in dims], [k for _, _, k in dims]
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
