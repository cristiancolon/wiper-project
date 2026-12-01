"""Continuation from the cam-steered fold to a pure pin-jointed fold drive.

The cam solution (fold angle = prescribed function of the motor angle) wipes
98 % of the see-through area but is not a linkage.  Direct optimisation of
linkages from scratch lands in an 84 % basin.  This module bridges the two:

    fold(phi) = beta_cam(phi) + lam * wrap(beta_link(phi) - beta_cam(phi))

``beta_link`` is the fold a real eight-bar drive would produce (drag link
anchored on a coupler point of a small secondary crank-rocker).  Starting at
lam = 0 (pure cam) the mixing factor is raised step by step to 1 (pure
linkage) while *all* parameters - arm geometry, cam coefficients and linkage
dimensions - are re-optimised for coverage at every step.  The coverage
objective decides which deviations from the cam motion matter, and the arm
geometry is free to adapt to what the linkage can do.

Everything here is vectorised numpy at the pose level; the final result is
rebuilt with ``families.EightBarArticulated`` and re-verified by the exact rig.
"""
from __future__ import annotations

import math

import numpy as np

from . import families
from .designs import DRIVER_BLADE, PASSENGER_BLADE
from .linkage import Compiled

GEO = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever", "hx", "hy", "cP", "eps"]
LINK = ["s", "c", "zeta", "r2", "psi2", "g2x", "g2depth", "l2", "k2", "qx", "qy"]


def _u(a):
    return np.stack([np.cos(a), np.sin(a)], -1)


def _dyad(A, B, la, lb, sg):
    dv = B - A
    d = np.hypot(dv[..., 0], dv[..., 1])
    d = np.maximum(d, 1e-9)
    ex = dv / d[..., None]
    nx = np.stack([-ex[..., 1], ex[..., 0]], -1)
    a = (la * la - lb * lb + d * d) / (2 * d)
    h2 = la * la - a * a
    fail = h2 < 0
    # how far the two bars are from reaching each other (mm)
    deficit = np.where(fail, np.maximum(d - (la + lb), abs(la - lb) - d), 0.0)
    h = np.sqrt(np.clip(h2, 0, None))
    P = A + np.clip(a, -la, la)[..., None] * ex + sg * h[..., None] * nx
    cosang = (la * la + lb * lb - d * d) / (2 * la * lb)
    return P, fail, deficit, cosang


class BlendEightBar:
    def __init__(self, H=5, sign=1, sign2=1):
        self.H = H
        self.sign = sign
        self.sign2 = sign2
        self.ncam = 1 + 2 * H
        self.names = GEO + ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")] + LINK
        lo_geo = [-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110, 200, -75]
        hi_geo = [200, 200, 700, 500, 470, 50, 150, 12, 160, 900, 110, 560, 75]
        lo_cam = [150.0] + [-150.0] * (2 * H)
        hi_cam = [210.0] + [150.0] * (2 * H)
        lo_link = [60, 100, -180, 15, -180, -800, 15, 60, 60, -800, -800]
        hi_link = [500, 1700, 180, 300, 180, 800, 600, 900, 800, 800, 800]
        self.lo = np.array(lo_geo + lo_cam + lo_link, float)
        self.hi = np.array(hi_geo + hi_cam + hi_link, float)

    def clip(self, x):
        return np.minimum(np.maximum(np.asarray(x, float), self.lo), self.hi)

    def describe(self, x):
        return {n: float(v) for n, v in zip(self.names, x)}

    @staticmethod
    def primary_phase_deg(px, depth, mx, mdepth, th_park, swing, lever):
        """Crank angle (deg) of pin 1 at park, as synthesised for the primary crank-rocker."""
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        th_end = th_park + swing
        base = math.degrees(math.atan2(G[1] - M[1], G[0] - M[0]))
        off = base + 90.0 - 0.5 * (th_park + th_end)
        Kp = G + lever * _u(math.radians(th_park + off))
        Ke = G + lever * _u(math.radians(th_end + off))
        dp = math.hypot(*(Kp - M))
        de = math.hypot(*(Ke - M))
        ang_p = math.degrees(math.atan2(Kp[1] - M[1], Kp[0] - M[0]))
        return ang_p if dp > de else ang_p + 180.0

    # ------------------------------------------------------------------ kinematics
    def poses(self, x, phis, lam):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        cam = np.radians(x[13:13 + self.ncam])
        s, c, zeta, r2, psi2, g2x, g2depth, l2, k2, qx, qy = x[13 + self.ncam:]
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        th_end = th_park + swing
        # --- primary crank-rocker (same synthesis as designs.add_rocker_drive)
        base = math.degrees(math.atan2(G[1] - M[1], G[0] - M[0]))
        off = base + 90.0 - 0.5 * (th_park + th_end)
        Kp = G + lever * _u(math.radians(th_park + off))
        Ke = G + lever * _u(math.radians(th_end + off))
        dp = math.hypot(*(Kp - M))
        de = math.hypot(*(Ke - M))
        r = abs(de - dp) / 2.0
        rod = (de + dp) / 2.0
        ang_p = math.atan2(Kp[1] - M[1], Kp[0] - M[0])
        ph1 = ang_p if dp > de else ang_p + math.pi
        Cp = M + r * _u(ph1)
        cross = (G[0] - Cp[0]) * (Kp[1] - Cp[1]) - (G[1] - Cp[1]) * (Kp[0] - Cp[0])
        sg1 = 1.0 if cross > 0 else -1.0
        C1 = M + r * _u(phis + ph1)
        K, f1, d1, cos1 = _dyad(C1, G[None, :], rod, lever, sg1)
        th = np.arctan2(K[:, 1] - G[1], K[:, 0] - G[0]) - math.radians(off)
        e = _u(th)
        n = np.stack([-e[:, 1], e[:, 0]], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        Hh = G + hx * e + hy * n
        # --- cam fold
        bc = np.full_like(phis, cam[0])
        for k in range(1, self.H + 1):
            bc = bc + cam[2 * k - 1] * (np.cos(k * phis) - 1.0) + cam[2 * k] * np.sin(k * phis)
        # --- linkage fold: secondary crank-rocker, coupler point Q, drag link to forearm lever S
        G2 = np.array(families.pivot_xy(g2x, g2depth))
        C2 = M + r2 * _u(phis + ph1 + math.radians(psi2))
        B2, f2, d2, cos2 = _dyad(C2, G2[None, :], l2, k2, float(self.sign2))
        e2 = (B2 - C2) / l2
        n2 = np.stack([-e2[:, 1], e2[:, 0]], -1)
        Q = C2 + qx * e2 + qy * n2
        S, f3, d3, cos3 = _dyad(Hh, Q, s, c, float(self.sign))
        bl = np.arctan2(S[:, 1] - Hh[:, 1], S[:, 0] - Hh[:, 0]) - th - math.radians(zeta)
        diff = np.angle(np.exp(1j * (bl - bc)))
        beta = bc + lam * diff
        fa = th + beta
        f = _u(fa)
        TP = Hh + cP * f
        pa = fa + math.radians(eps)
        pb = _u(pa)
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        Hs = Hh + 40.0 * f
        N = len(phis)
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, Hh, TP, AP, BP, Hs, S, Q], 1)
        fail = f1 | f2 | f3
        cosmax = max(float(np.abs(cos1).max()), float(np.abs(cos2).max()), float(np.abs(cos3).max()))
        mech = {"fail_frac": float(fail.mean()), "deficit": float((d1 + d2 + d3).max()),
                "min_trans_deg": float(np.degrees(np.arccos(min(1.0, cosmax)))),
                "fold_gap_deg": float(np.degrees(np.abs(diff).max())),
                "fold_rms_deg": float(np.degrees(np.sqrt((diff ** 2).mean())))}
        return np.ascontiguousarray(pts), mech

    def compiled(self):
        blades = np.array([[2, 3], [6, 7]], dtype=np.int64)
        body = np.array([[2, 3], [0, 1], [1, 4], [6, 7], [8, 5], [4, 9], [9, 5], [10, 9]], dtype=np.int64)
        nb = len(body)
        return Compiled(names=["G", "TD", "AD", "BD", "H", "TP", "AP", "BP", "Hs", "S", "Q"],
                        ops=np.zeros((11, 4), dtype=np.int64), par=np.zeros((11, 4)), aux=np.zeros((11, 24)),
                        blades=blades, blade_wiper=np.array([0, 1]),
                        body=body, body_wiper=np.zeros(nb, dtype=np.int64), body_rad=np.full(nb, 10.0),
                        body_isblade=np.array([True, False, False, True, False, False, False, False]),
                        body_owner=np.array([0, 0, 0, 1, 1, 1, 1, 1]),
                        body_stack=np.array([False, False, False, False, False, True, True, True]),
                        park_phi=0.0, dyads=[])

    # --------------------------------------------------------------- conversion
    def to_eightbar(self, x):
        """Parameter vector of families.EightBarArticulated equivalent to x at lam = 1."""
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        s, c, zeta, r2, psi2, g2x, g2depth, l2, k2, qx, qy = x[13 + self.ncam:]
        z = math.radians(zeta)
        fx, fy = cP * math.cos(-z), cP * math.sin(-z)
        bang = (-zeta + eps + 180.0) % 360.0 - 180.0
        return np.array([px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
                         s, c, fx, fy, bang, r2, psi2, g2x, g2depth, l2, k2, qx, qy], float)


def evaluate_blend(ev, fam, comp, x, lam, min_trans=32.0):
    """Returns (metrics, mechanism penalty).  The mechanism penalty is smooth (no cliff) so
    that a linkage which does not yet close everywhere can still be improved."""
    from .ideal import evaluate_poses
    pts, mech = fam.poses(x, ev.phis, lam)
    r = evaluate_poses(ev, comp, pts)
    w = max(lam, 0.3)
    pen = w * (3.0 * mech["fail_frac"] + 0.003 * mech["deficit"] + 0.01 * max(0.0, min_trans - mech["min_trans_deg"]))
    r.update(mech)
    r["assembled"] = True            # handled by the smooth penalty above
    return r, pen


def fold_fit_cost(fam, x, phis):
    """Stage 0: how well the linkage fold matches the cam fold (no coverage evaluation)."""
    pts, mech = fam.poses(x, phis, 0.0)
    return (math.radians(mech["fold_rms_deg"]) ** 2 + 3.0 * mech["fail_frac"] + 0.003 * mech["deficit"]
            + 0.002 * max(0.0, 32.0 - mech["min_trans_deg"]))


def rocker_motion(M, G, th_park, th_end, lever, lead_deg, phis):
    """Vectorised crank-rocker (same synthesis as designs.add_rocker_drive).

    Returns dict with theta(phi) [rad, arm direction], lever joint K(phi), crank pin C(phi),
    cos of the transmission angle, assembly failure mask/deficit and the synthesis numbers.
    """
    base = math.degrees(math.atan2(G[1] - M[1], G[0] - M[0]))
    off = base + 90.0 - 0.5 * (th_park + th_end)
    Kp = G + lever * _u(math.radians(th_park + off))
    Ke = G + lever * _u(math.radians(th_end + off))
    dp = math.hypot(*(Kp - M))
    de = math.hypot(*(Ke - M))
    r = abs(de - dp) / 2.0
    rod = (de + dp) / 2.0
    ang_p = math.atan2(Kp[1] - M[1], Kp[0] - M[0])
    ph = ang_p if dp > de else ang_p + math.pi
    Cp = M + r * _u(ph)
    cross = (G[0] - Cp[0]) * (Kp[1] - Cp[1]) - (G[1] - Cp[1]) * (Kp[0] - Cp[0])
    sg = 1.0 if cross > 0 else -1.0
    C = M + r * _u(phis + ph + math.radians(lead_deg))
    K, fail, deficit, cosang = _dyad(C, np.asarray(G)[None, :], rod, lever, sg)
    th = np.arctan2(K[:, 1] - G[1], K[:, 0] - G[0]) - math.radians(off)
    return {"th": th, "K": K, "C": C, "cos": cosang, "fail": fail, "deficit": deficit,
            "crank": r, "rod": rod, "phase_deg": math.degrees(ph) + lead_deg, "sign": sg, "off": off}


LINK_CTRL = ["s", "c", "zeta", "g2x", "g2depth", "rho2", "th2_park", "swing2", "lead2", "lever2"]


class BlendControlArm(BlendEightBar):
    """Fold drive = a second rocker arm ("control arm") with its own crank pin and rod.

    The control arm (ground pivot G2, length rho2) swings between th2_park and
    th2_park + swing2, `lead2` degrees of motor rotation ahead of the primary arm.  Its
    tip Q pulls the forearm lever S through the drag link.  Because Q and the hinge H
    pass close to each other, the drag link swings quickly there - a fold "kick" produced
    by pin joints only.

    Moving links: crank (two pins), rod 1, primary arm, rod 2, control arm, drag link,
    forearm = 7; revolute joints 10; DOF 1.
    """

    def __init__(self, H=5, sign=1, sign2=1):
        super().__init__(H=H, sign=sign, sign2=sign2)
        self.names = GEO + ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")] + LINK_CTRL
        lo_link = [60, 60, -180, -700, 15, 100, -60, -160, -180, 40]
        hi_link = [500, 1500, 180, 700, 500, 950, 240, 160, 180, 160]
        self.lo = np.concatenate([self.lo[:13 + self.ncam], lo_link]).astype(float)
        self.hi = np.concatenate([self.hi[:13 + self.ncam], hi_link]).astype(float)

    def poses(self, x, phis, lam):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        cam = np.radians(x[13:13 + self.ncam])
        s, c, zeta, g2x, g2depth, rho2, th2_park, swing2, lead2, lever2 = x[13 + self.ncam:]
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        rm = rocker_motion(M, G, th_park, th_park + swing, lever, 0.0, phis)
        th = rm["th"]
        e = _u(th)
        n = np.stack([-e[:, 1], e[:, 0]], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        Hh = G + hx * e + hy * n
        bc = np.full_like(phis, cam[0])
        for k in range(1, self.H + 1):
            bc = bc + cam[2 * k - 1] * (np.cos(k * phis) - 1.0) + cam[2 * k] * np.sin(k * phis)
        G2 = np.array(families.pivot_xy(g2x, g2depth))
        sw2 = swing2 if abs(swing2) > 5 else (5.0 if swing2 >= 0 else -5.0)
        r2 = rocker_motion(M, G2, th2_park, th2_park + sw2, lever2, lead2, phis)
        Q = G2 + rho2 * _u(r2["th"])
        S, f3, d3, cos3 = _dyad(Hh, Q, s, c, float(self.sign))
        bl = np.arctan2(S[:, 1] - Hh[:, 1], S[:, 0] - Hh[:, 0]) - th - math.radians(zeta)
        diff = np.angle(np.exp(1j * (bl - bc)))
        beta = bc + lam * diff
        fa = th + beta
        f = _u(fa)
        TP = Hh + cP * f
        pb = _u(fa + math.radians(eps))
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        Hs = Hh + 40.0 * f
        N = len(phis)
        G2b = np.broadcast_to(G2, (N, 2))
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, Hh, TP, AP, BP, Hs, S, Q, G2b], 1)
        fail = rm["fail"] | r2["fail"] | f3
        cosmax = max(float(np.abs(rm["cos"]).max()), float(np.abs(r2["cos"]).max()), float(np.abs(cos3).max()))
        mech = {"fail_frac": float(fail.mean()), "deficit": float((rm["deficit"] + r2["deficit"] + d3).max()),
                "min_trans_deg": float(np.degrees(np.arccos(min(1.0, cosmax)))),
                "fold_gap_deg": float(np.degrees(np.abs(diff).max())),
                "fold_rms_deg": float(np.degrees(np.sqrt((diff ** 2).mean())))}
        return np.ascontiguousarray(pts), mech

    def compiled(self):
        blades = np.array([[2, 3], [6, 7]], dtype=np.int64)
        # control arm (G2-Q) and drag link (Q-S) ride at arm level above the long blade: stack links
        body = np.array([[2, 3], [0, 1], [1, 4], [6, 7], [8, 5], [4, 9], [9, 5], [10, 9], [11, 10]], dtype=np.int64)
        nb = len(body)
        return Compiled(names=["G", "TD", "AD", "BD", "H", "TP", "AP", "BP", "Hs", "S", "Q", "G2"],
                        ops=np.zeros((12, 4), dtype=np.int64), par=np.zeros((12, 4)), aux=np.zeros((12, 24)),
                        blades=blades, blade_wiper=np.array([0, 1]),
                        body=body, body_wiper=np.zeros(nb, dtype=np.int64), body_rad=np.full(nb, 10.0),
                        body_isblade=np.array([True, False, False, True, False, False, False, False, False]),
                        body_owner=np.array([0, 0, 0, 1, 1, 1, 1, 1, 1]),
                        body_stack=np.array([False, False, False, False, False, True, True, True, True]),
                        park_phi=0.0, dyads=[])


LINK_RELAY = ["s", "c", "zeta", "rq", "psi", "rx", "ry", "r1", "a", "bx", "by"]


class BlendRelay(BlendEightBar):
    """Fold drive through a relay lever carried on the primary arm.

    crank pin 2 -> rod A -> relay lever (pivot R on the arm) -> drag link -> forearm lever.
    The relay is the driving member of the second stage, so it may swing through the
    position where it is in line with the drag link; there the forearm reverses.  One
    swing of the relay can therefore give several fold reversals per motor revolution
    ("fully folded" peaks of equal height), which a single drag link cannot do.

    Moving links: crank, rod 1, primary arm, rod A, relay, drag link, forearm = 7;
    revolute joints 10; DOF 1.
    """

    def __init__(self, H=5, sign=1, sign2=1):
        super().__init__(H=H, sign=sign, sign2=sign2)
        self.names = GEO + ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")] + LINK_RELAY
        lo_link = [50, 60, -180, 15, -180, 0, -150, 40, 100, -450, -450]
        hi_link = [450, 1300, 180, 320, 180, 900, 150, 400, 1700, 450, 450]
        self.lo = np.concatenate([self.lo[:13 + self.ncam], lo_link]).astype(float)
        self.hi = np.concatenate([self.hi[:13 + self.ncam], hi_link]).astype(float)

    def poses(self, x, phis, lam):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        cam = np.radians(x[13:13 + self.ncam])
        s, c, zeta, rq, psi, rx, ry, r1, a, bx, by = x[13 + self.ncam:]
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        rm = rocker_motion(M, G, th_park, th_park + swing, lever, 0.0, phis)
        th = rm["th"]
        e = _u(th)
        n = np.stack([-e[:, 1], e[:, 0]], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        Hh = G + hx * e + hy * n
        bc = np.full_like(phis, cam[0])
        for k in range(1, self.H + 1):
            bc = bc + cam[2 * k - 1] * (np.cos(k * phis) - 1.0) + cam[2 * k] * np.sin(k * phis)
        ph1 = math.radians(rm["phase_deg"])
        Q = M + rq * _u(phis + ph1 + math.radians(psi))
        R = G + rx * e + ry * n
        A1, f2, d2, cos2 = _dyad(R, Q, r1, a, float(self.sign2))
        er = (A1 - R) / r1
        nr = np.stack([-er[:, 1], er[:, 0]], -1)
        B1 = R + bx * er + by * nr
        S, f3, d3, cos3 = _dyad(Hh, B1, s, c, float(self.sign))
        bl = np.arctan2(S[:, 1] - Hh[:, 1], S[:, 0] - Hh[:, 0]) - th - math.radians(zeta)
        diff = np.angle(np.exp(1j * (bl - bc)))
        beta = bc + lam * diff
        fa = th + beta
        f = _u(fa)
        TP = Hh + cP * f
        pb = _u(fa + math.radians(eps))
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        Hs = Hh + 40.0 * f
        N = len(phis)
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, Hh, TP, AP, BP, Hs, S, B1, R, A1, Q], 1)
        fail = rm["fail"] | f2 | f3
        cosmax = max(float(np.abs(rm["cos"]).max()), float(np.abs(cos2).max()), float(np.abs(cos3).max()))
        mech = {"fail_frac": float(fail.mean()), "deficit": float((rm["deficit"] + d2 + d3).max()),
                "min_trans_deg": float(np.degrees(np.arccos(min(1.0, cosmax)))),
                "fold_gap_deg": float(np.degrees(np.abs(diff).max())),
                "fold_rms_deg": float(np.degrees(np.sqrt((diff ** 2).mean())))}
        return np.ascontiguousarray(pts), mech

    def compiled(self):
        blades = np.array([[2, 3], [6, 7]], dtype=np.int64)
        # relay, rods and drag link ride at arm level above the long blade: stack links
        body = np.array([[2, 3], [0, 1], [1, 4], [6, 7], [8, 5], [4, 9], [9, 5], [10, 9], [11, 10], [11, 12], [13, 12]], dtype=np.int64)
        nb = len(body)
        isb = np.zeros(nb, dtype=np.bool_); isb[0] = True; isb[3] = True
        own = np.ones(nb, dtype=np.int64); own[:3] = 0
        stk = np.zeros(nb, dtype=np.bool_); stk[5:] = True
        return Compiled(names=["G", "TD", "AD", "BD", "H", "TP", "AP", "BP", "Hs", "S", "B1", "R", "A1", "Q"],
                        ops=np.zeros((14, 4), dtype=np.int64), par=np.zeros((14, 4)), aux=np.zeros((14, 24)),
                        blades=blades, blade_wiper=np.array([0, 1]),
                        body=body, body_wiper=np.zeros(nb, dtype=np.int64), body_rad=np.full(nb, 10.0),
                        body_isblade=isb, body_owner=own, body_stack=stk, park_phi=0.0, dyads=[])

    def to_family(self, x):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        s, c, zeta, rq, psi, rx, ry, r1, a, bx, by = x[13 + self.ncam:]
        z = math.radians(zeta)
        fx, fy = cP * math.cos(-z), cP * math.sin(-z)
        bang = (-zeta + eps + 180.0) % 360.0 - 180.0
        return np.array([px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
                         s, c, fx, fy, bang, rq, psi, rx, ry, r1, a, bx, by], float)


LINK_SIX = ["s", "c", "zeta", "rq", "psi"]


class BlendSixBar(BlendEightBar):
    """Six-bar fold drive: drag link from a second pin on the motor crank (no extra links)."""

    def __init__(self, H=5, sign=1, sign2=1):
        super().__init__(H=H, sign=sign, sign2=sign2)
        self.names = GEO + ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")] + LINK_SIX
        self.lo = np.concatenate([self.lo[:13 + self.ncam], [40, 150, -180, 5, -180]]).astype(float)
        self.hi = np.concatenate([self.hi[:13 + self.ncam], [600, 1700, 180, 400, 180]]).astype(float)

    def poses(self, x, phis, lam):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        cam = np.radians(x[13:13 + self.ncam])
        s, c, zeta, rq, psi = x[13 + self.ncam:]
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        rm = rocker_motion(M, G, th_park, th_park + swing, lever, 0.0, phis)
        th = rm["th"]
        e = _u(th)
        n = np.stack([-e[:, 1], e[:, 0]], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        Hh = G + hx * e + hy * n
        bc = np.full_like(phis, cam[0])
        for k in range(1, self.H + 1):
            bc = bc + cam[2 * k - 1] * (np.cos(k * phis) - 1.0) + cam[2 * k] * np.sin(k * phis)
        Q = M + rq * _u(phis + math.radians(rm["phase_deg"] + psi))
        S, f3, d3, cos3 = _dyad(Hh, Q, s, c, float(self.sign))
        bl = np.arctan2(S[:, 1] - Hh[:, 1], S[:, 0] - Hh[:, 0]) - th - math.radians(zeta)
        diff = np.angle(np.exp(1j * (bl - bc)))
        beta = bc + lam * diff
        fa = th + beta
        f = _u(fa)
        TP = Hh + cP * f
        pb = _u(fa + math.radians(eps))
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        Hs = Hh + 40.0 * f
        N = len(phis)
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, Hh, TP, AP, BP, Hs, S, Q], 1)
        fail = rm["fail"] | f3
        cosmax = max(float(np.abs(rm["cos"]).max()), float(np.abs(cos3).max()))
        mech = {"fail_frac": float(fail.mean()), "deficit": float((rm["deficit"] + d3).max()),
                "min_trans_deg": float(np.degrees(np.arccos(min(1.0, cosmax)))),
                "fold_gap_deg": float(np.degrees(np.abs(diff).max())),
                "fold_rms_deg": float(np.degrees(np.sqrt((diff ** 2).mean())))}
        return np.ascontiguousarray(pts), mech

    def to_family(self, x):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        s, c, zeta, rq, psi = x[13 + self.ncam:]
        z = math.radians(zeta)
        return np.array([px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, s, c,
                         cP * math.cos(-z), cP * math.sin(-z), (-zeta + eps + 180.0) % 360.0 - 180.0, rq, psi], float)


LINK_RELAY2 = ["s", "c", "zeta", "rq", "psi", "r1x", "r1y", "r1", "a", "b1x", "b1y",
               "r2x", "r2y", "r2", "e", "b2x", "b2y"]


class BlendDoubleRelay(BlendEightBar):
    """Fold drive through two relay levers in series, both carried on the primary arm.

    crank pin 2 -> rod a -> relay 1 -> link e -> relay 2 -> drag link c -> forearm lever.

    Each relay is the driving member of the next stage and may swing through the position
    where its output lever lines up with the next link (a dead centre of the *input*, at
    which the next member merely reverses).  One reversal stage turns the single swing of
    relay 1 into two "kicks" of relay 2 per revolution; the second stage turns those into
    four fold reversals of equal height.  That is the shape of the high-coverage fold
    motion (folded at motor angles near 0, 90, 215 and 300 degrees, open in between), made
    here with pin joints only.

    Moving links: crank, rod 1, primary arm, rod a, relay 1, link e, relay 2, drag link,
    forearm = 9; revolute joints 13; DOF = 27 - 26 = 1.
    """

    def __init__(self, H=5, sign=1, sign2=1, sign3=1):
        super().__init__(H=H, sign=sign, sign2=sign2)
        self.sign3 = sign3
        self.names = GEO + ["b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")] + LINK_RELAY2
        lo_link = [50, 60, -180, 15, -180, 0, -150, 40, 100, -400, -400, 0, -150, 40, 40, -400, -400]
        hi_link = [450, 1300, 180, 320, 180, 900, 150, 400, 1700, 400, 400, 900, 150, 400, 1000, 400, 400]
        self.lo = np.concatenate([self.lo[:13 + self.ncam], lo_link]).astype(float)
        self.hi = np.concatenate([self.hi[:13 + self.ncam], hi_link]).astype(float)

    def poses(self, x, phis, lam):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        cam = np.radians(x[13:13 + self.ncam])
        (s, c, zeta, rq, psi, r1x, r1y, r1, a, b1x, b1y, r2x, r2y, r2, e_, b2x, b2y) = x[13 + self.ncam:]
        G = np.array(families.pivot_xy(px, depth))
        M = np.array(families.pivot_xy(mx, mdepth))
        rm = rocker_motion(M, G, th_park, th_park + swing, lever, 0.0, phis)
        th = rm["th"]
        e = _u(th)
        n = np.stack([-e[:, 1], e[:, 0]], -1)
        T = G + R_D * e
        td = math.radians(tilt_D)
        bd = math.cos(td) * e + math.sin(td) * n
        A = T - 0.5 * DRIVER_BLADE * bd
        B = T + 0.5 * DRIVER_BLADE * bd
        Hh = G + hx * e + hy * n
        bc = np.full_like(phis, cam[0])
        for k in range(1, self.H + 1):
            bc = bc + cam[2 * k - 1] * (np.cos(k * phis) - 1.0) + cam[2 * k] * np.sin(k * phis)
        Q = M + rq * _u(phis + math.radians(rm["phase_deg"] + psi))
        R1 = G + r1x * e + r1y * n
        A1, f1, d1, cos1 = _dyad(R1, Q, r1, a, float(self.sign2))
        er = (A1 - R1) / r1
        nr = np.stack([-er[:, 1], er[:, 0]], -1)
        B1 = R1 + b1x * er + b1y * nr
        R2 = G + r2x * e + r2y * n
        A2, f2, d2, cos2 = _dyad(R2, B1, r2, e_, float(self.sign3))
        er2 = (A2 - R2) / r2
        nr2 = np.stack([-er2[:, 1], er2[:, 0]], -1)
        B2 = R2 + b2x * er2 + b2y * nr2
        S, f3, d3, cos3 = _dyad(Hh, B2, s, c, float(self.sign))
        bl = np.arctan2(S[:, 1] - Hh[:, 1], S[:, 0] - Hh[:, 0]) - th - math.radians(zeta)
        diff = np.angle(np.exp(1j * (bl - bc)))
        beta = bc + lam * diff
        fa = th + beta
        f = _u(fa)
        TP = Hh + cP * f
        pb = _u(fa + math.radians(eps))
        AP = TP - 0.5 * PASSENGER_BLADE * pb
        BP = TP + 0.5 * PASSENGER_BLADE * pb
        Hs = Hh + 40.0 * f
        N = len(phis)
        pts = np.stack([np.broadcast_to(G, (N, 2)), T, A, B, Hh, TP, AP, BP, Hs, S, B2, R2, A2, B1, R1, A1, Q], 1)
        fail = rm["fail"] | f1 | f2 | f3
        cosmax = max(float(np.abs(rm["cos"]).max()), float(np.abs(cos1).max()), float(np.abs(cos2).max()),
                     float(np.abs(cos3).max()))
        mech = {"fail_frac": float(fail.mean()), "deficit": float((rm["deficit"] + d1 + d2 + d3).max()),
                "min_trans_deg": float(np.degrees(np.arccos(min(1.0, cosmax)))),
                "fold_gap_deg": float(np.degrees(np.abs(diff).max())),
                "fold_rms_deg": float(np.degrees(np.sqrt((diff ** 2).mean())))}
        return np.ascontiguousarray(pts), mech

    def compiled(self):
        blades = np.array([[2, 3], [6, 7]], dtype=np.int64)
        body = np.array([[2, 3], [0, 1], [1, 4], [6, 7], [8, 5], [4, 9], [9, 5], [10, 9], [11, 10], [11, 12],
                         [13, 12], [14, 13], [14, 15], [16, 15]], dtype=np.int64)
        nb = len(body)
        isb = np.zeros(nb, dtype=np.bool_); isb[0] = True; isb[3] = True
        own = np.ones(nb, dtype=np.int64); own[:3] = 0
        stk = np.zeros(nb, dtype=np.bool_); stk[5:] = True
        names = ["G", "TD", "AD", "BD", "H", "TP", "AP", "BP", "Hs", "S", "B2", "R2", "A2", "B1", "R1", "A1", "Q"]
        return Compiled(names=names, ops=np.zeros((17, 4), dtype=np.int64), par=np.zeros((17, 4)), aux=np.zeros((17, 24)),
                        blades=blades, blade_wiper=np.array([0, 1]),
                        body=body, body_wiper=np.zeros(nb, dtype=np.int64), body_rad=np.full(nb, 10.0),
                        body_isblade=isb, body_owner=own, body_stack=stk, park_phi=0.0, dyads=[])

    def to_family(self, x):
        x = np.asarray(x, float)
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = x[:13]
        L = x[13 + self.ncam:]
        s, c, zeta = L[:3]
        z = math.radians(zeta)
        return np.concatenate([[px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, s, c,
                                cP * math.cos(-z), cP * math.sin(-z), (-zeta + eps + 180.0) % 360.0 - 180.0], L[3:]]).astype(float)
