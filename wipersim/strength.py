"""Strength checks of the parts carrying the forces found by wipersim/dynamics.py.

* Two-force links (rods, drag links, short links): smallest steel tube from a short catalogue
  that keeps Euler buckling (pin-ended) at ``sf_buckle`` times the peak compression and the
  axial stress under yield / ``sf_yield``.
* Cam and roller: Hertz line-contact pressure at the peak contact force, on the tightest curve
  of the groove wall.
* Joints: peak force through each pin, for comparison with ball-joint and bushing ratings.
"""
from __future__ import annotations

import math

import numpy as np

STEEL = {"E": 205e9, "yield": 275e6, "rho": 7850.0}
TUBES = [(6, 1.0), (8, 1.0), (10, 1.0), (12, 1.0), (14, 1.5), (16, 1.5), (18, 1.5), (20, 2.0), (22, 2.0),
         (25, 2.0), (28, 2.5), (32, 2.5), (38, 3.0)]          # outer diameter, wall (mm)


def tube_props(D, t):
    d = D - 2 * t
    A = math.pi / 4 * (D ** 2 - d ** 2) * 1e-6
    I = math.pi / 64 * (D ** 4 - d ** 4) * 1e-12
    return A, I


def size_tube(L, compression, tension, sf_buckle=3.0, sf_yield=2.0):
    """Smallest catalogue tube for a pin-ended link of length L (m) with peak compression and tension (N, >= 0)."""
    for D, t in TUBES:
        A, I = tube_props(D, t)
        pcr = math.pi ** 2 * STEEL["E"] * I / L ** 2
        if pcr >= sf_buckle * compression and max(compression, tension) / A <= STEEL["yield"] / sf_yield:
            return {"tube": f"{D:g} x {t:g} mm", "D_mm": D, "t_mm": t, "kg_per_m": A * STEEL["rho"],
                    "buckling_load_N": pcr, "sf_buckling": pcr / max(compression, 1e-9), "stress_MPa": max(compression, tension) / A / 1e6}
    D, t = TUBES[-1]
    A, I = tube_props(D, t)
    pcr = math.pi ** 2 * STEEL["E"] * I / L ** 2
    return {"tube": f"over {D:g} x {t:g} mm", "D_mm": D, "t_mm": t, "kg_per_m": A * STEEL["rho"], "buckling_load_N": pcr,
            "sf_buckling": pcr / max(compression, 1e-9), "stress_MPa": max(compression, tension) / A / 1e6, "too_small": True}


def hertz_line(force, r1, r2, width, E1=205e9, E2=205e9, nu1=0.3, nu2=0.3):
    """Peak pressure (Pa) of two cylinders in line contact; a negative radius is a concave surface."""
    Es = 1.0 / ((1 - nu1 ** 2) / E1 + (1 - nu2 ** 2) / E2)
    inv = 1.0 / r1 + 1.0 / r2
    R = 1.0 / inv
    return math.sqrt(abs(force) * Es / (math.pi * width * R))


def cam_contact(model, res, roller_width=0.012, cam_E=205e9):
    """Peak Hertz pressure between the roller and the groove wall over the revolution.

    Each groove wall is the pitch curve offset by the roller radius r.  Wherever the pitch curve
    has radius of curvature rho, one of the two walls bulges towards the roller with radius
    |rho| - r (the other is hollow and gentler), so the worst case is two convex cylinders,
    r and |rho| - r.  That wall is assumed to carry the force at every instant (conservative).
    """
    from .dynamics import ddphi
    cam = model.spec["meta"]["cam"]
    q = np.asarray(cam["pitch"], float) / 1000.0
    rr = model.cam["roller_r"]
    q1 = ddphi(q, 1); q2 = ddphi(q, 2)
    cross = q1[:, 0] * q2[:, 1] - q1[:, 1] * q2[:, 0]
    rho = np.hypot(q1[:, 0], q1[:, 1]) ** 3 / np.maximum(np.abs(cross), 1e-15)
    k = (np.arange(model.n) * len(q) // model.n) % len(q)
    F = np.abs(res["cam_force"])
    wall = np.maximum(rho[k] - rr, 1e-4)
    p = np.array([hertz_line(F[i], rr, wall[i], roller_width, E2=cam_E) for i in range(model.n)])
    return {"pressure_MPa": p / 1e6, "peak_MPa": float(p.max() / 1e6), "force_peak_N": float(F.max()),
            "roller_width_mm": roller_width * 1000, "pitch_curvature_min_mm": float(rho.min() * 1000),
            "side_changes": int((np.diff(np.sign(res["cam_force"])) != 0).sum())}
