"""Cam, follower and drag link for the fold joint of the articulated arm.

The chain is

    motor shaft M --(groove cam, rotates with the crank)--> roller R on a rocker follower
    follower: lever pivoted on the body at P, input arm P-R (the roller), output arm P-F
    drag link F-S (length c)
    forearm lever H-S (length s) fixed to the forearm, which is hinged to the primary arm at H

Design goes backwards.  The blade motion wanted is known: the hinge path H(phi) and the forearm
direction thf(phi) over one motor revolution.  That fixes the lever point S(phi); the drag
link then fixes the follower angle psi(phi); the roller centre traced in the frame of the
rotating cam is the pitch curve of the cam; the groove walls are that curve offset by the
roller radius either way.

Everything here is plain numpy on a uniform grid of motor angles.
"""
from __future__ import annotations

import math

import numpy as np


def _u(a):
    return np.stack([np.cos(a), np.sin(a)], axis=-1)


def _perp(v):
    return np.stack([-v[..., 1], v[..., 0]], axis=-1)


def series_deg(coeffs_deg, phis):
    """b0 + sum a_k (cos k phi - 1) + c_k sin k phi, coefficients in degrees, result in radians."""
    cf = np.asarray(coeffs_deg, float)
    b = np.full(len(phis), cf[0])
    for k in range(1, (len(cf) - 1) // 2 + 1):
        b = b + cf[2 * k - 1] * (np.cos(k * phis) - 1.0) + cf[2 * k] * np.sin(k * phis)
    return np.radians(b)


def fit_series_deg(vals_rad, nh):
    """Least-squares (FFT) fit of a periodic function sampled on a uniform grid; returns the
    coefficient list [b0, a1, c1, ...] in degrees for the fold op, and the rms residual in rad."""
    n = len(vals_rad)
    F = np.fft.rfft(vals_rad) / n
    A0 = F[0].real
    a = 2 * F[1:nh + 1].real
    c = -2 * F[1:nh + 1].imag
    cf = [math.degrees(A0 + a.sum())]
    for k in range(nh):
        cf += [math.degrees(a[k]), math.degrees(c[k])]
    phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
    res = series_deg(cf, phis) - vals_rad
    return cf, float(np.sqrt(np.mean(res ** 2)))


def ddphi(f, order=1):
    """Spectral derivative of a periodic sample (uniform grid over one revolution)."""
    n = f.shape[0]
    k = np.fft.fftfreq(n, d=1.0 / n)
    k = k.reshape((-1,) + (1,) * (f.ndim - 1))
    return np.fft.ifft((1j * k) ** order * np.fft.fft(f, axis=0), axis=0).real


def chain_inverse(H, thf, P, rho_o, c, s, zeta, sigma):
    """Follower angle needed for the wanted forearm motion.

    H (N,2) hinge path, thf (N,) forearm direction, P follower pivot, rho_o output arm,
    c drag link, s forearm lever, zeta lever direction relative to the forearm (rad),
    sigma = +/-1 which side of the line P-S the joint F lies on.
    Returns dict with psi (unwrapped), F, S, mu_S, mu_F (transmission angles, rad), ok, deficit.
    """
    P = np.asarray(P, float)
    S = H + s * _u(thf + zeta)
    d = S - P
    D = np.hypot(d[:, 0], d[:, 1])
    ca = (rho_o ** 2 + D ** 2 - c ** 2) / (2 * rho_o * np.maximum(D, 1e-9))
    deficit = np.maximum(np.abs(ca) - 1.0, 0.0) * rho_o
    ok = np.abs(ca) <= 1.0
    ca = np.clip(ca, -1.0, 1.0)
    sa = np.sqrt(1.0 - ca ** 2)
    e = d / np.maximum(D, 1e-9)[:, None]
    F = P + rho_o * (ca[:, None] * e + sigma * sa[:, None] * _perp(e))
    psi = np.unwrap(np.arctan2(F[:, 1] - P[1], F[:, 0] - P[0]))

    def ang(a, b):
        cs = (a * b).sum(1) / np.maximum(np.hypot(a[:, 0], a[:, 1]) * np.hypot(b[:, 0], b[:, 1]), 1e-12)
        return np.arccos(np.clip(cs, -1, 1))
    mu_S = ang(H - S, F - S)
    mu_F = ang(P - F, S - F)
    return {"psi": psi, "F": F, "S": S, "mu_S": mu_S, "mu_F": mu_F, "ok": ok, "deficit": deficit}


def pitch_curve(M, P, rho_i, delta, psi, phis, direction=1.0):
    """Roller-centre path in the frame of the cam (cam frame = world frame at phi = 0)."""
    R = np.asarray(P, float) + rho_i * _u(psi + delta)
    v = R - np.asarray(M, float)
    g = -direction * phis
    q = np.stack([v[:, 0] * np.cos(g) - v[:, 1] * np.sin(g), v[:, 0] * np.sin(g) + v[:, 1] * np.cos(g)], axis=1)
    return q, R


def cam_metrics(q, R, P, phis, direction=1.0):
    """Pressure angle, radius of curvature and size of a pitch curve q (N,2)."""
    q1 = ddphi(q, 1)
    q2 = ddphi(q, 2)
    sp = np.hypot(q1[:, 0], q1[:, 1])
    nq = _perp(q1) / np.maximum(sp, 1e-12)[:, None]
    g = direction * phis
    nw = np.stack([nq[:, 0] * np.cos(g) - nq[:, 1] * np.sin(g), nq[:, 0] * np.sin(g) + nq[:, 1] * np.cos(g)], axis=1)
    arm = R - np.asarray(P, float)
    tf = _perp(arm) / np.hypot(arm[:, 0], arm[:, 1])[:, None]
    alpha = np.arccos(np.clip(np.abs((nw * tf).sum(1)), 0, 1))
    cross = q1[:, 0] * q2[:, 1] - q1[:, 1] * q2[:, 0]
    rho = sp ** 3 / np.maximum(np.abs(cross), 1e-12)
    r = np.hypot(q[:, 0], q[:, 1])
    a = np.arctan2(q[:, 1], q[:, 0])
    dl = np.diff(np.r_[a, a[0]])
    dl = (dl + np.pi) % (2 * np.pi) - np.pi                 # step of the polar angle, closed curve
    mono = bool(np.all(dl > 0) or np.all(dl < 0))
    turns = dl.sum() / (2 * np.pi)
    return {"alpha": alpha, "rho": rho, "rho_signed": sp ** 3 / np.where(np.abs(cross) < 1e-12, 1e-12, cross),
            "r": r, "lam": np.unwrap(a), "star": mono and abs(abs(turns) - 1.0) < 1e-6, "nq": nq, "speed": sp}


class CamProfile:
    """A cam pitch curve as cut, for working out what the follower really does when the
    parts around it are not exactly to drawing."""

    def __init__(self, q, direction=1.0):
        self.direction = direction
        self.q = np.asarray(q, float)
        q1 = ddphi(self.q, 1)
        self.nq = _perp(q1) / np.hypot(q1[:, 0], q1[:, 1])[:, None]
        # outward normal: pointing away from the cam centre
        if np.mean((self.nq * self.q).sum(1)) < 0:
            self.nq = -self.nq

    def polar(self, offset=0.0, ecc=(0.0, 0.0)):
        """Radius as a function of polar angle for the curve moved out by ``offset`` along its
        normal and shifted by ``ecc`` (cam bore off-centre), as a periodic table."""
        q = self.q + offset * self.nq + np.asarray(ecc, float)
        lam = np.unwrap(np.arctan2(q[:, 1], q[:, 0]))
        r = np.hypot(q[:, 0], q[:, 1])
        if lam[-1] < lam[0]:
            lam, r = lam[::-1], r[::-1]
        lam0 = lam[0]
        return lam - lam0, r, lam0

    def follower(self, phis, psi0, M, P, rho_i, delta, offset=0.0, phase=0.0, ecc=(0.0, 0.0), iters=12):
        """Follower angle psi(phi) with this cam at M and a follower (pivot P, roller arm rho_i at
        angle delta from the output arm).  psi0 is the starting guess (the design motion)."""
        lam, r, lam0 = self.polar(offset, ecc)
        M = np.asarray(M, float); P = np.asarray(P, float)
        g = self.direction * phis + phase

        def h(psi):
            R = P + rho_i * _u(psi + delta)
            v = R - M
            a = np.arctan2(v[:, 1], v[:, 0]) - g - lam0
            return np.hypot(v[:, 0], v[:, 1]) - np.interp(a, lam, r, period=2 * np.pi)
        psi = np.array(psi0, float)
        eps = 1e-5
        for _ in range(iters):
            f0 = h(psi)
            d = (h(psi + eps) - f0) / eps
            step = f0 / np.where(np.abs(d) < 1e-6, np.sign(d) * 1e-6 + (d == 0) * 1e-6, d)
            psi = psi - np.clip(step, -0.2, 0.2)
        return psi, float(np.abs(h(psi)).max())


def groove_walls(q, roller_r):
    """Inner and outer wall of the groove: the pitch curve offset by the roller radius."""
    q1 = ddphi(np.asarray(q, float), 1)
    n = _perp(q1) / np.hypot(q1[:, 0], q1[:, 1])[:, None]
    if np.mean((n * q).sum(1)) < 0:
        n = -n
    return q - roller_r * n, q + roller_r * n
