"""Turn a pose-level (ideal) articulated solution into a real six-bar linkage.

The fold function beta(phi) is produced by a drag link from a second pin on the
motor crank to a lever on the forearm.  Synthesis = find motor position M, lever
length s and angle zeta, pin radius rq and phase chi such that the lever tip

    S*(phi) = H(phi) + s * u(theta + beta + zeta)

stays at a constant distance from the pin Q(phi) = M + rq * u(phi + chi).  The
mean distance becomes the drag-link length; the residual is polished away by
re-optimising the real mechanism for coverage (run_sixbar.py).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import minimize

from . import families
from .ideal import IdealArticulatedFourier


def _u(a):
    return np.stack([np.cos(a), np.sin(a)], -1)


def fit_drag_link(fam_ideal, x_ideal, n=180, restarts=60, seed=0, m_bounds=((-700, 700), (20, 500)), s_max=400.0):
    phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pts, beta, th = fam_ideal.poses(np.asarray(x_ideal, float), phis)
    H = pts[:, 4]
    fa = np.radians(th + beta)
    rng = np.random.default_rng(seed)

    def unpack(z):
        mx, md, s, zeta, rq, chi = z
        M = np.array(families.pivot_xy(mx, md))
        S = H + s * _u(fa + zeta)
        Q = M + rq * _u(phis + chi)
        d = np.hypot(*(S - Q).T)
        return M, S, Q, d

    def cost(z):
        mx, md, s, zeta, rq, chi = z
        pen = 0.0
        pen += max(0, 40 - s) ** 2 + max(0, s - s_max) ** 2 + max(0, 5 - rq) ** 2 + max(0, rq - 400) ** 2
        pen += max(0, m_bounds[0][0] - mx) ** 2 + max(0, mx - m_bounds[0][1]) ** 2
        pen += max(0, m_bounds[1][0] - md) ** 2 + max(0, md - m_bounds[1][1]) ** 2
        M, S, Q, d = unpack(z)
        # error measured as an equivalent fold-angle error: distance spread / lever length
        return (d.std() / max(s, 1.0)) ** 2 + 1e-4 * pen

    best = None
    for _ in range(restarts):
        z0 = np.array([rng.uniform(*m_bounds[0]), rng.uniform(*m_bounds[1]), rng.uniform(60, 0.8 * s_max),
                       rng.uniform(-np.pi, np.pi), rng.uniform(30, 300), rng.uniform(-np.pi, np.pi)])
        r = minimize(cost, z0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-3, "fatol": 1e-10})
        if best is None or r.fun < best.fun:
            best = r
    M, S, Q, d = unpack(best.x)
    mx, md, s, zeta, rq, chi = best.x
    return {"mx": mx, "mdepth": md, "s": s, "zeta": zeta, "rq": rq, "chi": chi, "c": float(d.mean()),
            "fold_err_deg": float(np.degrees(d.std() / s)), "cost": float(best.fun)}


def sixbar_seed(fam_ideal, x_ideal, fit, lever=70.0):
    """Assemble the SixBarArticulated parameter vector from an ideal solution + drag-link fit."""
    from .linkage import Mechanism
    from .designs import add_rocker_drive
    px, depth, R_D, th_a, swing, tilt_D, hx, hy, cP, eps = [float(v) for v in x_ideal[:10]]
    # pin-1 phase from the drive synthesis (needed to express the pin-2 angle as psi)
    m = Mechanism("tmp")
    G = m.ground("G", *families.pivot_xy(px, depth))
    m.ground("M", *families.pivot_xy(fit["mx"], fit["mdepth"]))
    K, pin, info = add_rocker_drive(m, "1", "M", G, th_a, th_a + swing, lever, None)
    ph1 = m.spec["points"][pin]["phase_deg"]
    psi = (math.degrees(fit["chi"]) - ph1 + 180) % 360 - 180
    zeta = fit["zeta"]
    fx, fy = cP * math.cos(-zeta), cP * math.sin(-zeta)
    bang = math.degrees(-zeta) + eps
    bang = (bang + 180) % 360 - 180
    x = [px, depth, fit["mx"], fit["mdepth"], R_D, th_a, swing, tilt_D, lever, hx, hy,
         fit["s"], fit["c"], fx, fy, bang, fit["rq"], psi]
    return np.array(x, float)


def fit_coupler_anchor(fam_ideal, x_ideal, n=180, restarts=6, seed=0, maxfevals=40000, s_max=420.0, q_max=450.0):
    """Fit a coupler-point anchor (secondary crank-rocker) to an ideal fold motion.

    Unknowns z = [mx, mdepth, s, zeta, r2, chi2, g2x, g2depth, l2, k2, qx, qy]; both
    branches of the secondary dyad are tried.  Returns the best fit (dict).
    """
    import cma
    phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pts, beta, th = fam_ideal.poses(np.asarray(x_ideal, float), phis)
    H = pts[:, 4]
    fa = np.radians(th + beta)
    lo = np.array([-700, 15, 80, -np.pi, 15, -np.pi, -800, 15, 100, 80, -q_max, -q_max], float)
    hi = np.array([700, 500, s_max, np.pi, 300, np.pi, 800, 600, 900, 700, q_max, q_max], float)
    span = hi - lo

    def qpath(z, sg):
        mx, md, s, zeta, r2, chi, g2x, g2d, l2, k2, qx, qy = z
        M = np.array(families.pivot_xy(mx, md))
        G2 = np.array(families.pivot_xy(g2x, g2d))
        C2 = M + r2 * _u(phis + chi)
        dv = G2 - C2
        d = np.hypot(dv[:, 0], dv[:, 1])
        ex = dv / d[:, None]
        nx = np.stack([-ex[:, 1], ex[:, 0]], -1)
        a = (l2 * l2 - k2 * k2 + d * d) / (2 * d)
        h2 = l2 * l2 - a * a
        bad = float(np.clip(-h2, 0, None).sum())
        h = np.sqrt(np.clip(h2, 0, None))
        B2 = C2 + a[:, None] * ex + sg * h[:, None] * nx
        e = (B2 - C2) / l2
        nn = np.stack([-e[:, 1], e[:, 0]], -1)
        Q = C2 + qx * e + qy * nn
        # transmission angle of the secondary four-bar
        cm = (l2 * l2 + k2 * k2 - d * d) / (2 * l2 * k2)
        return Q, bad, cm

    def cost(zn, sg):
        z = lo + np.clip(zn, 0, 1) * span
        Q, bad, cm = qpath(z, sg)
        S = H + z[2] * _u(fa + z[3])
        dd = np.hypot(*(S - Q).T)
        c = (dd.std() / z[2]) ** 2
        c += 1e-4 * bad + 0.05 * float(np.clip(np.abs(cm) - 0.80, 0, None).max())
        # transmission angle between forearm lever (S->H) and drag link (S->Q)
        v1 = H - S
        v2 = Q - S
        cg = (v1 * v2).sum(1) / (z[2] * np.maximum(dd, 1e-6))
        c += 0.05 * float(np.clip(np.abs(cg) - 0.80, 0, None).max())
        return c

    best = None
    rng = np.random.default_rng(seed)
    for sg in (1, -1):
        for rs in range(restarts):
            z0 = rng.uniform(0.15, 0.85, len(lo))
            es = cma.CMAEvolutionStrategy(z0.tolist(), 0.25, {"bounds": [0, 1], "seed": int(rng.integers(1, 1 << 30)),
                                                                "verbose": -9, "maxfevals": maxfevals // restarts, "popsize": 24})
            while not es.stop():
                Z = es.ask()
                es.tell(Z, [cost(np.asarray(zz), sg) for zz in Z])
            if best is None or es.result.fbest < best[0]:
                best = (es.result.fbest, lo + np.clip(np.asarray(es.result.xbest), 0, 1) * span, sg)
    f, z, sg = best
    Q, bad, cm = qpath(z, sg)
    S = H + z[2] * _u(fa + z[3])
    dd = np.hypot(*(S - Q).T)
    keys = ["mx", "mdepth", "s", "zeta", "r2", "chi2", "g2x", "g2depth", "l2", "k2", "qx", "qy"]
    out = {k: float(v) for k, v in zip(keys, z)}
    out.update({"c": float(dd.mean()), "sign2": int(sg), "fold_err_deg": float(np.degrees(dd.std() / z[2])),
                "fold_err_max_deg": float(np.degrees(np.abs(dd - dd.mean()).max() / z[2])), "bad": bad})
    return out


def eightbar_seed(fam_ideal, x_ideal, fit, lever=70.0):
    from .linkage import Mechanism
    from .designs import add_rocker_drive
    px, depth, R_D, th_a, swing, tilt_D, hx, hy, cP, eps = [float(v) for v in x_ideal[:10]]
    m = Mechanism("tmp")
    G = m.ground("G", *families.pivot_xy(px, depth))
    m.ground("M", *families.pivot_xy(fit["mx"], fit["mdepth"]))
    K, pin, info = add_rocker_drive(m, "1", "M", G, th_a, th_a + swing, lever, None)
    ph1 = m.spec["points"][pin]["phase_deg"]
    psi2 = (math.degrees(fit["chi2"]) - ph1 + 180) % 360 - 180
    zeta = fit["zeta"]
    fx, fy = cP * math.cos(-zeta), cP * math.sin(-zeta)
    bang = (math.degrees(-zeta) + eps + 180) % 360 - 180
    x = [px, depth, fit["mx"], fit["mdepth"], R_D, th_a, swing, tilt_D, lever, hx, hy,
         fit["s"], fit["c"], fx, fy, bang,
         fit["r2"], psi2, fit["g2x"], fit["g2depth"], fit["l2"], fit["k2"], fit["qx"], fit["qy"]]
    return np.array(x, float), fit["sign2"]
