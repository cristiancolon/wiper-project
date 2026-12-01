"""Pose-level study of the articulated layout.

Before committing to a linkage, the forearm fold angle beta is treated as a free
periodic function of the motor angle (a periodic cubic spline through K knots).
This gives the coverage the *architecture* can reach; the linkage synthesis in
``realise.py`` then has a concrete target function to reproduce.

Geometry (all in the flattened chart, mm / degrees):
  post G                      primary arm pivot
  theta(phi)                  primary arm angle, harmonic between th_a and th_a + swing
  D blade                     centre on the arm at radius R_D, tilt tilt_D
  hinge H                     at (hx, hy) in the arm frame (x along the arm)
  forearm direction           theta + beta(phi)
  P blade                     centre at distance cP from H along the forearm,
                              rotated eps relative to the forearm
"""
from __future__ import annotations

import math

import numpy as np
from scipy.interpolate import CubicSpline

from .linkage import Compiled
from .designs import DRIVER_BLADE, PASSENGER_BLADE
from . import families


def periodic_spline(knots, phis):
    K = len(knots)
    x = np.linspace(0, 2 * np.pi, K + 1)
    y = np.append(knots, knots[0])
    return CubicSpline(x, y, bc_type="periodic")(np.mod(phis, 2 * np.pi))


NAMES_GEO = ["px", "depth", "R_D", "th_a", "swing", "tilt_D", "hx", "hy", "cP", "eps"]


class IdealArticulated:
    def __init__(self, K=12, beta_lo=-200.0, beta_hi=200.0):
        self.K = K
        self.names = NAMES_GEO + [f"beta{k}" for k in range(K)]
        self.lo = np.array([-120, 15, 330, 5, 100, -12, 560, -90, 235, -60] + [beta_lo] * K, float)
        self.hi = np.array([120, 120, 440, 40, 165, 12, 860, 90, 520, 60] + [beta_hi] * K, float)

    @property
    def bounds(self):
        return list(zip(self.lo.tolist(), self.hi.tolist()))

    def clip(self, x):
        return np.minimum(np.maximum(np.asarray(x, float), self.lo), self.hi)

    def describe(self, x):
        return {n: float(v) for n, v in zip(self.names, x)}

    def poses(self, x, phis):
        px, depth, R_D, th_a, swing, tilt_D, hx, hy, cP, eps = [float(v) for v in x[:10]]
        beta = np.radians(periodic_spline(np.asarray(x[10:10 + self.K], float), phis))
        G = np.array(families.pivot_xy(px, depth))
        th = np.radians(th_a + swing * 0.5 * (1 - np.cos(phis)))
        e = np.stack([np.cos(th), np.sin(th)], -1)
        n = np.stack([-np.sin(th), np.cos(th)], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        H = G + hx * e + hy * n
        fa = th + beta
        f = np.stack([np.cos(fa), np.sin(fa)], -1)
        TP = H + cP * f
        pa = fa + math.radians(eps)
        pb = np.stack([np.cos(pa), np.sin(pa)], -1)
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        N = len(phis)
        # point order: 0 G, 1 T, 2 A, 3 B, 4 H, 5 TP, 6 AP, 7 BP, 8 Hs (forearm start, 40 mm off the hinge)
        Hs = H + 40.0 * f
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, H, TP, AP, BP, Hs], 1)
        return np.ascontiguousarray(pts), np.degrees(beta), np.degrees(th)

    def compiled(self):
        blades = np.array([[2, 3], [6, 7]], dtype=np.int64)
        body = np.array([[2, 3], [0, 1], [1, 4], [6, 7], [8, 5]], dtype=np.int64)
        return Compiled(names=["G", "TD", "AD", "BD", "H", "TP", "AP", "BP", "Hs"],
                        ops=np.zeros((9, 4), dtype=np.int64), par=np.zeros((9, 4)), aux=np.zeros((9, 24)),
                        blades=blades, blade_wiper=np.array([0, 1]),
                        body=body, body_wiper=np.zeros(5, dtype=np.int64),
                        body_rad=np.full(5, 10.0), body_isblade=np.array([True, False, False, True, False]),
                        body_owner=np.array([0, 0, 0, 1, 1]), body_stack=np.zeros(5, dtype=np.bool_),
                        park_phi=0.0, dyads=[])


def evaluate_poses(ev, comp, pts):
    """Same metrics as Evaluator.evaluate but for externally supplied point paths."""
    from .evaluate import sweep_raster, constraint_scan
    g = ev.grid
    cfg = ev.cfg
    cov = sweep_raster(pts, comp.blades, g.nv, g.nu, g.u0, g.v0, g.h, 0.0)
    union = cov.any(axis=0)
    res = {"assembled": True, "fail_frac": 0.0, "deficit": 0.0, "min_trans_deg": 90.0}
    res["cov_glass"] = float((ev._wg * union).sum() / g.glass_area)
    res["cov_dlo"] = float((ev._wd * union).sum() / g.dlo_area)
    res["per_blade_dlo"] = [float((ev._wd * cov[b]).sum() / g.dlo_area) for b in range(cov.shape[0])]
    c = constraint_scan(pts, comp.blades, comp.body, comp.body_wiper, comp.body_rad,
                        comp.body_isblade, comp.body_owner, comp.body_stack, g.sdf_glass, g.sdf_dlo,
                        g.u0, g.v0, g.h, cfg.edge_margin, ev.ws._cyb, ev.ws._Rb,
                        ev._cowl_half_u, ev._cowl_corner_v, cfg.half_car_width, 0, cfg.park_margin, cfg.nsamp,
                        ev.ws.p.frit_bottom)
    res["blade_out_mm"], res["link_out_mm"], res["min_clear_mm"] = float(c[0]), float(c[1]), float(c[2])
    res["park_viol_mm"], res["collide_frac"], res["blade_out_frac"] = float(c[3]), float(c[4]), float(c[5])
    res["_cov"] = cov
    return res


class IdealArticulatedFourier(IdealArticulated):
    """Same layout, but the fold angle is a truncated Fourier series in the motor angle

        beta(phi) = beta_park + sum_k a_k (cos(k phi) - 1) + c_k sin(k phi),   k = 1..H

    (so the first coefficient is the fold angle at park, phi = 0)

    -- the class of functions a drag link from a second crank pin / rocker produces
    to first order, so the result is a realistic target for linkage synthesis.
    """

    def __init__(self, H=2):
        self.H = H
        self.K = 1 + 2 * H
        names = ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")]
        self.names = NAMES_GEO + names
        self.lo = np.array([-150, 15, 330, 5, 80, -12, 500, -90, 200, -75] + [150.0] + [-150.0] * (2 * H), float)
        self.hi = np.array([150, 150, 460, 45, 165, 12, 900, 90, 560, 75] + [210.0] + [150.0] * (2 * H), float)

    def beta_deg(self, x, phis):
        c = np.asarray(x[10:10 + self.K], float)
        b = np.full_like(phis, c[0])
        for k in range(1, self.H + 1):
            b = b + c[2 * k - 1] * (np.cos(k * phis) - 1.0) + c[2 * k] * np.sin(k * phis)
        return b

    def poses(self, x, phis):
        px, depth, R_D, th_a, swing, tilt_D, hx, hy, cP, eps = [float(v) for v in x[:10]]
        beta = np.radians(self.beta_deg(x, phis))
        G = np.array(families.pivot_xy(px, depth))
        th = np.radians(th_a + swing * 0.5 * (1 - np.cos(phis)))
        e = np.stack([np.cos(th), np.sin(th)], -1)
        n = np.stack([-np.sin(th), np.cos(th)], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        H = G + hx * e + hy * n
        fa = th + beta
        f = np.stack([np.cos(fa), np.sin(fa)], -1)
        TP = H + cP * f
        pa = fa + math.radians(eps)
        pb = np.stack([np.cos(pa), np.sin(pa)], -1)
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        N = len(phis)
        Hs = H + 40.0 * f
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, H, TP, AP, BP, Hs], 1)
        return np.ascontiguousarray(pts), np.degrees(beta), np.degrees(th)
