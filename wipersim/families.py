"""Parametrised mechanism families used by the optimiser.

Each family maps a real vector x (within box bounds) to a Mechanism.  During
*exploration* the driven rocker of every wiper follows an idealised harmonic
law (the ``rock`` op); the winning geometry is afterwards fitted with a real
crank-rocker / six-bar drive and re-verified (see ``realise.py``).
"""
from __future__ import annotations

import math

import numpy as np

from .linkage import Mechanism
from .designs import DRIVER_BLADE, PASSENGER_BLADE

COL = {"D": "#1f77b4", "P": "#d95f02"}
NAME = {"D": "driver", "P": "passenger"}
BLEN = {"D": DRIVER_BLADE, "P": PASSENGER_BLADE}

# geometry of the cowl line (bottom glass edge) -- filled in by set_windshield()
_COWL = {"cy": 1538.0446566027804, "R": 1538.0446566027804, "half": 747.75, "corner_v": 0.0}


def set_windshield(ws):
    _COWL["cy"] = ws._cyb
    _COWL["R"] = ws._Rb
    _COWL["half"] = ws.p.bottom_corner_u * ws._scale
    _COWL["corner_v"] = float(ws.bottom_edge_v(_COWL["half"]))


def cowl_v(u):
    au = min(abs(u), _COWL["half"])
    return _COWL["cy"] - math.sqrt(_COWL["R"] ** 2 - au ** 2)


def pivot_xy(px, depth):
    """A ground pivot ``depth`` mm below the glass bottom edge at lateral position px."""
    return (px, cowl_v(px) - depth)


class Family:
    names: list
    lo: np.ndarray
    hi: np.ndarray

    def build(self, x, name=None) -> Mechanism:  # pragma: no cover - interface
        raise NotImplementedError

    @property
    def bounds(self):
        return list(zip(self.lo.tolist(), self.hi.tolist()))

    def clip(self, x):
        return np.minimum(np.maximum(np.asarray(x, float), self.lo), self.hi)

    def describe(self, x):
        return {n: float(v) for n, v in zip(self.names, x)}


def _simple_arm_ideal(m, tag, G, arm, th_park, th_end, tilt, lead, attach=0.5):
    blen = BLEN[tag]
    T = m.rock(f"T{tag}", G, arm, th_park, th_end, lead)
    b = math.radians(tilt)
    bx, by = math.cos(b), math.sin(b)
    # frame: origin G, x axis towards T (the arm); blade passes through the arm tip
    A = m.rigid(f"A{tag}", G, T, arm - attach * blen * bx, -attach * blen * by)
    B = m.rigid(f"B{tag}", G, T, arm + (1 - attach) * blen * bx, (1 - attach) * blen * by)
    m.wiper(NAME[tag], (A, B), [(G, T)], color=COL[tag], blade_len=blen)


class SimpleArms(Family):
    """Two conventional pivot arms (covers tandem, opposed and coaxial 'fan' layouts)."""

    per = ["px", "depth", "arm", "th_park", "swing", "tilt"]

    def __init__(self, max_swing=170.0, max_depth=450.0, max_arm=1100.0):
        self.names = [f"D_{k}" for k in self.per] + [f"P_{k}" for k in self.per] + ["P_lead"]
        lo1 = [-850, 15, 150, -90, -max_swing, -70]
        hi1 = [850, max_depth, max_arm, 270, max_swing, 70]
        self.lo = np.array(lo1 + lo1 + [-70.0])
        self.hi = np.array(hi1 + hi1 + [70.0])

    def build(self, x, name="simple-arms"):
        m = Mechanism(name)
        for i, tag in enumerate("DP"):
            px, depth, arm, th_park, swing, tilt = x[6 * i:6 * i + 6]
            G = m.ground(f"G{tag}", *pivot_xy(px, depth))
            lead = x[12] if tag == "P" else 0.0
            _simple_arm_ideal(m, tag, G, arm, th_park, th_park + swing, tilt, lead)
        m.set_park(0.0)
        m.spec["meta"]["family"] = "SimpleArms"
        m.spec["meta"]["x"] = [float(v) for v in x]
        return m


def _fourbar_arm_ideal(m, tag, G1, G2, a1, a2, h, th_park, th_end, lead, mx, my, bang, sign, attach=0.5):
    blen = BLEN[tag]
    E = m.rock(f"E{tag}", G1, a1, th_park, th_end, lead)
    F = m.dyad(f"F{tag}", E, G2, h, a2, sign)
    b = math.radians(bang)
    bx, by = math.cos(b), math.sin(b)
    T = m.rigid(f"T{tag}", E, F, mx, my)
    A = m.rigid(f"A{tag}", E, F, mx - attach * blen * bx, my - attach * blen * by)
    B = m.rigid(f"B{tag}", E, F, mx + (1 - attach) * blen * bx, my + (1 - attach) * blen * by)
    m.wiper(NAME[tag], (A, B), [(G1, E), (G2, F), (E, F), (E, T), (F, T)], color=COL[tag], blade_len=blen)


class FourBarArms(Family):
    """Each blade rides on the coupler ("head") of a four-bar arm.

    kinds: string of two letters, 'S' = simple arm, 'F' = four-bar arm, for D and P.
    signs: branch sign of the four-bar dyad for D and P.
    """

    per_s = ["px", "depth", "arm", "th_park", "swing", "tilt"]
    per_f = ["p1x", "depth1", "a1", "th_park", "swing", "p2x", "depth2", "a2", "h", "mx", "my", "bang"]

    def __init__(self, kinds="FF", signs=(1, 1), max_swing=170.0, max_depth=600.0, max_len=1400.0):
        self.kinds = kinds
        self.signs = signs
        names, lo, hi = [], [], []
        for tag, k in zip("DP", kinds):
            if k == "S":
                names += [f"{tag}_{n}" for n in self.per_s]
                lo += [-850, 15, 150, -90, -max_swing, -70]
                hi += [850, 450, 1100, 270, max_swing, 70]
            else:
                names += [f"{tag}_{n}" for n in self.per_f]
                lo += [-900, 15, 80, -180, -max_swing, -900, 15, 80, 40, -900, -900, -180]
                hi += [900, max_depth, max_len, 360, max_swing, 900, max_depth, max_len, max_len, 900, 900, 180]
        names += ["P_lead"]
        lo += [-70.0]
        hi += [70.0]
        self.names = names
        self.lo = np.array(lo, float)
        self.hi = np.array(hi, float)

    def build(self, x, name="fourbar-arms"):
        m = Mechanism(name)
        j = 0
        lead_p = x[-1]
        for tag, k, sg in zip("DP", self.kinds, self.signs):
            lead = lead_p if tag == "P" else 0.0
            if k == "S":
                px, depth, arm, th_park, swing, tilt = x[j:j + 6]
                j += 6
                G = m.ground(f"G{tag}", *pivot_xy(px, depth))
                _simple_arm_ideal(m, tag, G, arm, th_park, th_park + swing, tilt, lead)
            else:
                p1x, d1, a1, th_park, swing, p2x, d2, a2, h, mx, my, bang = x[j:j + 12]
                j += 12
                G1 = m.ground(f"G{tag}1", *pivot_xy(p1x, d1))
                G2 = m.ground(f"G{tag}2", *pivot_xy(p2x, d2))
                _fourbar_arm_ideal(m, tag, G1, G2, a1, a2, h, th_park, th_park + swing, lead, mx, my, bang, sg)
        m.set_park(0.0)
        m.spec["meta"]["family"] = f"FourBarArms[{self.kinds}]"
        m.spec["meta"]["x"] = [float(v) for v in x]
        return m


class Articulated(Family):
    """Central "fan" arm for the long blade with the short blade on a hinged forearm.

    One post carries the primary arm with the 650 mm blade fixed on it (a plain
    radial wiper).  The 450 mm blade sits on a forearm hinged at H near the
    primary blade's tip; the forearm's fold angle is steered by a drag link from
    an *anchor* point Q.  Q is carried by a second rocker (ideal harmonic during
    exploration) so the fold can be phase-shifted against the sweep -- with zero
    anchor swing this reduces to the body-anchored drag link of GM US 5,119,524.

    x = [px, depth, R_D, th_park, swing, tilt_D,
         hx, hy, s, c, mx, my, bang,
         qx, qdepth, rq, thq_park, swing_q, lead_q]
    """

    names = ["px", "depth", "R_D", "th_park", "swing", "tilt_D",
             "hx", "hy", "s", "c", "mx", "my", "bang",
             "qx", "qdepth", "rq", "thq_park", "swing_q", "lead_q"]

    def __init__(self, sign=1, max_swing=165.0, fixed_anchor=False):
        self.sign = sign
        self.fixed_anchor = fixed_anchor
        self.lo = np.array([-250, 15, 330, -30, -max_swing, -25,
                            300, -150, 30, 200, -700, -400, -180,
                            -500, 15, 0, -180, -150 if not fixed_anchor else 0.0, -180], float)
        self.hi = np.array([250, 300, 520, 210, max_swing, 25,
                            950, 150, 400, 1300, 700, 400, 180,
                            500, 400, 400, 180, 150 if not fixed_anchor else 0.0, 180], float)

    def build(self, x, name="articulated"):
        (px, depth, R_D, th_park, swing, tilt_D, hx, hy, s, c, mx, my, bang,
         qx, qdepth, rq, thq_park, swing_q, lead_q) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        T = m.rock("TD", G, R_D, th_park, th_park + swing, 0.0)
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        A = m.rigid("AD", G, T, R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b))
        B = m.rigid("BD", G, T, R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b))
        H = m.rigid("H", G, T, hx, hy)
        Gq = m.ground("Gq", *pivot_xy(qx, qdepth))
        Q = m.rock("Q", Gq, max(rq, 1e-3), thq_park, thq_park + swing_q, lead_q)
        S = m.dyad("S", H, Q, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, mx, my)
        AP = m.rigid("AP", H, S, mx - 0.5 * blenp * math.cos(bb), my - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, mx + 0.5 * blenp * math.cos(bb), my + 0.5 * blenp * math.sin(bb))
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(H, TP), (S, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (Q, S), (Gq, Q)])
        m.set_park(0.0)
        m.spec["meta"]["family"] = "Articulated"
        m.spec["meta"]["x"] = [float(v) for v in x]
        return m


def _rot(x, y, a_deg):
    a = math.radians(a_deg)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


class SixBarArticulated(Family):
    """The articulated layout as a real one-motor linkage (Stephenson-type six-bar).

    Links: motor crank (two pins), drive rod, primary arm (rocker), drag link,
    forearm.  Seven revolute joints, one degree of freedom:

      * crank pin 1 -> rod -> lever on the primary arm: the classic crank-rocker,
        sized so that the arm swings exactly between th_park and th_park + swing;
      * the 650 mm blade is fixed on the primary arm;
      * the forearm is hinged on the primary arm at H and carries the 450 mm blade;
      * crank pin 2 (radius rq, angle psi ahead of pin 1) pulls the forearm lever S
        through the drag link, so the fold follows the motor angle, not the arm
        angle: out and return strokes differ.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, rq, psi]
    """

    names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
             "hx", "hy", "s", "c", "fx", "fy", "bang", "rq", "psi"]

    def __init__(self, sign=1, max_swing=150.0):
        self.sign = sign
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110,
                            40, 200, -650, -650, -180, 5, -180], float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110,
                            600, 1700, 650, 650, 180, 400, 180], float)

    def build(self, x, name="six-bar articulated"):
        from .designs import add_rocker_drive
        (px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, rq, psi) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        # arm frame (x along the arm) -> lever frame (x along G->K): rotate by -off
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        ph1 = m.spec["points"][pin]["phase_deg"]
        Q = m.crank("Q", M, rq, phase_deg=ph1 + psi)
        S = m.dyad("S", H, Q, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, fx, fy)
        AP = m.rigid("AP", H, S, fx - 0.5 * blenp * math.cos(bb), fy - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, fx + 0.5 * blenp * math.cos(bb), fy + 0.5 * blenp * math.sin(bb))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (S, TP), (Q, S)])
        m.drive((M, Q))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "SixBarArticulated", "x": [float(v) for v in x],
                               "drive": info, "links": 5, "joints": 7})
        return m


class EightBarArticulated(Family):
    """Articulated layout with a coupler-point fold drive (eight-bar, 10 revolute joints).

    As SixBarArticulated, but the drag link is anchored on a point Q of the coupler
    of a small secondary crank-rocker (crank pin 2 -> coupler -> rocker on ground
    pivot G2).  A coupler point traces a sextic curve, so the fold angle can follow a
    much richer function of the motor angle than a plain crank pin allows.

    Moving links: crank, drive rod, primary arm, secondary coupler, secondary rocker,
    drag link, forearm (7).  DOF = 3*7 - 2*10 = 1.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang,  r2, psi2, g2x, g2depth, l2, k2, qx, qy]
    """

    names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
             "hx", "hy", "s", "c", "fx", "fy", "bang",
             "r2", "psi2", "g2x", "g2depth", "l2", "k2", "qx", "qy"]

    def __init__(self, sign=1, sign2=1, max_swing=150.0):
        self.sign = sign
        self.sign2 = sign2
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110,
                            40, 200, -650, -650, -180,
                            10, -180, -800, 15, 60, 40, -700, -700], float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110,
                            600, 1700, 650, 650, 180,
                            300, 180, 800, 600, 900, 700, 700, 700], float)

    def build(self, x, name="eight-bar articulated"):
        from .designs import add_rocker_drive
        (px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, r2, psi2, g2x, g2depth, l2, k2, qx, qy) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        ph1 = m.spec["points"][pin]["phase_deg"]
        G2 = m.ground("G2", *pivot_xy(g2x, g2depth))
        C2 = m.crank("C2", M, r2, phase_deg=ph1 + psi2)
        B2 = m.dyad("B2", C2, G2, l2, k2, self.sign2)
        Q = m.rigid("Q", C2, B2, qx, qy)
        S = m.dyad("S", H, Q, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, fx, fy)
        AP = m.rigid("AP", H, S, fx - 0.5 * blenp * math.cos(bb), fy - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, fx + 0.5 * blenp * math.cos(bb), fy + 0.5 * blenp * math.sin(bb))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (S, TP), (Q, S)])
        m.drive((M, C2), (C2, B2), (B2, G2), (C2, Q), (B2, Q))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "EightBarArticulated", "x": [float(v) for v in x],
                               "drive": info, "links": 7, "joints": 10})
        return m


class CamArticulated(Family):
    """Articulated layout with the fold joint steered by a cam on the motor shaft.

    The sweep is produced by the same crank-rocker as in the six-bar.  The fold
    angle of the forearm is a prescribed periodic function of the motor angle
    (H harmonics), which is what a cam and follower deliver.  This is *not* a pure
    linkage; it is kept as a separate, clearly labelled variant.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps,
         b0, a1, c1, ..., aH, cH]
    """

    def __init__(self, H=5, max_swing=150.0):
        self.H = H
        self.names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
                      "hx", "hy", "cP", "eps", "b0"] + [f"{c}{k}" for k in range(1, H + 1) for c in ("a", "c")]
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110, 200, -75, 150] + [-150.0] * (2 * H), float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110, 560, 75, 210] + [150.0] * (2 * H), float)

    def build(self, x, name="cam-steered articulated"):
        from .designs import add_rocker_drive
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = [float(v) for v in x[:13]]
        coeffs = [float(v) for v in x[13:14 + 2 * self.H]]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        # forearm direction = arm direction + beta(phi); the arm direction is (G->K) rotated by -off
        TP = m.fold("TP", H, G, K, cP, coeffs, offset_deg=-off)
        blenp = BLEN["P"]
        e = math.radians(eps)
        AP = m.rigid("AP", H, TP, cP - 0.5 * blenp * math.cos(e), -0.5 * blenp * math.sin(e))
        BP = m.rigid("BP", H, TP, cP + 0.5 * blenp * math.cos(e), 0.5 * blenp * math.sin(e))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0, stack=[(H, Hs)])
        m.set_park(0.0)
        m.spec["meta"].update({"family": "CamArticulated", "x": [float(v) for v in x], "drive": info,
                               "links": "4 + cam follower", "joints": "5 + cam"})
        return m


class SimpleArmsReal(Family):
    """Two plain pivot arms with a real drive: one motor crank, one rod per arm (two crank pins)."""

    per = ["px", "depth", "arm", "th_park", "swing", "tilt"]

    def __init__(self, max_swing=118.0):
        self.names = [f"D_{k}" for k in self.per] + [f"P_{k}" for k in self.per] + ["P_lead", "mx", "mdepth"]
        lo1 = [-850, 15, 150, -90, -max_swing, -70]
        hi1 = [850, 450, 1100, 270, max_swing, 70]
        self.lo = np.array(lo1 + lo1 + [-70.0, -800, 20], float)
        self.hi = np.array(hi1 + hi1 + [70.0, 800, 600], float)

    def build(self, x, name="plain arms"):
        from .designs import tandem_simple
        p = {"motor": pivot_xy(float(x[13]), float(x[14]))}
        for i, tag in enumerate("DP"):
            px, depth, arm, th_park, swing, tilt = [float(v) for v in x[6 * i:6 * i + 6]]
            p[tag] = dict(pivot=pivot_xy(px, depth), arm=arm, th_park=th_park, th_end=th_park + swing,
                          tilt=tilt, lever=70.0, lead=float(x[12]) if tag == "P" else 0.0)
        m = tandem_simple(p, name)
        m.spec["meta"].update({"family": "SimpleArmsReal", "x": [float(v) for v in x], "links": 5, "joints": 7})
        return m


class SimpleArmsFactory(SimpleArmsReal):
    """Plain tandem arms confined to the photo-scaled ranges of the production Civic layout.

    Used only to build the factory-style baseline: driver pivot 380-560 mm left of centre,
    centre pivot within about 120 mm of the centreline, arm lengths 440-620 / 400-560 mm
    (research/01_vehicle_data.md), both arms sweeping the same way from a park along the cowl.
    """

    def __init__(self):
        super().__init__()
        self.lo = np.array([-560, 15, 440, -10, 70, -15,   -120, 15, 400, -10, 70, -15,   -20, -700, 60], float)
        self.hi = np.array([-380, 90, 620, 30, 112, 15,      40, 90, 560, 40, 112, 15,    20, 100, 300], float)
        self.nominal = np.array([-460, 35, 530, 8, 95, 0,   -40, 35, 480, 20, 92, 0,   0, -540, 160], float)

    def build(self, x, name="factory-style tandem"):
        m = super().build(x, name)
        m.spec["meta"]["family"] = "SimpleArmsFactory"
        return m


class SixBarRodAnchor(Family):
    """Six-bar variant: the drag link is anchored on a point Q of the *drive rod*.

    Same five moving links and seven pin joints as SixBarArticulated, but Q rides on
    the coupler of the primary crank-rocker (a triangular drive rod) instead of on the
    crank.  A coupler point traces a richer curve than a crank pin, so the fold angle
    gains higher harmonics at no cost in parts.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, qx, qy]      (qx, qy in the rod frame: origin crank pin, x to lever joint)
    """

    names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
             "hx", "hy", "s", "c", "fx", "fy", "bang", "qx", "qy"]

    def __init__(self, sign=1, max_swing=150.0):
        self.sign = sign
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110,
                            40, 150, -650, -650, -180, -900, -900], float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110,
                            600, 1700, 650, 650, 180, 900, 900], float)

    def build(self, x, name="six-bar, rod-anchored fold"):
        from .designs import add_rocker_drive
        (px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, qx, qy) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        Q = m.rigid("Q", pin, K, qx, qy)
        S = m.dyad("S", H, Q, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, fx, fy)
        AP = m.rigid("AP", H, S, fx - 0.5 * blenp * math.cos(bb), fy - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, fx + 0.5 * blenp * math.cos(bb), fy + 0.5 * blenp * math.sin(bb))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (S, TP), (Q, S)])
        m.drive((pin, Q), (K, Q))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "SixBarRodAnchor", "x": [float(v) for v in x],
                               "drive": info, "links": 5, "joints": 7})
        return m


class EightBarRelay(Family):
    """Articulated layout with a relay-lever fold drive (eight-bar, 10 revolute joints).

    crank pin 2 -> rod A -> relay lever pivoted on the primary arm at R -> drag link ->
    forearm lever.  See blend.BlendRelay for why the relay stage matters.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, rq, psi, rx, ry, r1, a, bx, by]
    """

    names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
             "hx", "hy", "s", "c", "fx", "fy", "bang", "rq", "psi", "rx", "ry", "r1", "a", "bx", "by"]

    def __init__(self, sign=1, sign2=1, max_swing=150.0):
        self.sign = sign
        self.sign2 = sign2
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110,
                            50, 60, -650, -650, -180, 15, -180, 0, -150, 40, 100, -450, -450], float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110,
                            450, 1300, 650, 650, 180, 320, 180, 900, 150, 400, 1700, 450, 450], float)

    def build(self, x, name="eight-bar, relay fold drive"):
        from .designs import add_rocker_drive
        (px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy,
         s, c, fx, fy, bang, rq, psi, rx, ry, r1, a, bx, by) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        R = m.rigid("R", G, K, *_rot(rx, ry, -off))
        ph1 = m.spec["points"][pin]["phase_deg"]
        Q = m.crank("Q", M, rq, phase_deg=ph1 + psi)
        A1 = m.dyad("A1", R, Q, r1, a, self.sign2)
        B1 = m.rigid("B1", R, A1, bx, by)
        S = m.dyad("S", H, B1, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, fx, fy)
        AP = m.rigid("AP", H, S, fx - 0.5 * blenp * math.cos(bb), fy - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, fx + 0.5 * blenp * math.cos(bb), fy + 0.5 * blenp * math.sin(bb))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (S, TP), (B1, S), (R, B1), (R, A1), (A1, B1), (Q, A1)])
        m.drive((M, Q))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "EightBarRelay", "x": [float(v) for v in x],
                               "drive": info, "links": 7, "joints": 10})
        return m


class TenBarDoubleRelay(Family):
    """Articulated layout with a two-relay fold drive (ten-bar, 13 revolute joints, DOF 1).

    crank pin 2 -> rod a -> relay 1 -> link e -> relay 2 -> drag link -> forearm lever, both
    relays pivoted on the primary arm.  See blend.BlendDoubleRelay.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, s, c, fx, fy, bang,
         rq, psi, r1x, r1y, r1, a, b1x, b1y, r2x, r2y, r2, e, b2x, b2y]
    """

    names = ["px", "depth", "mx", "mdepth", "R_D", "th_park", "swing", "tilt_D", "lever",
             "hx", "hy", "s", "c", "fx", "fy", "bang",
             "rq", "psi", "r1x", "r1y", "r1", "a", "b1x", "b1y", "r2x", "r2y", "r2", "e", "b2x", "b2y"]

    def __init__(self, sign=1, sign2=1, sign3=1, max_swing=150.0):
        self.sign, self.sign2, self.sign3 = sign, sign2, sign3
        self.lo = np.array([-200, 15, -700, 15, 330, 0, 60, -12, 40, 450, -110, 50, 60, -650, -650, -180,
                            15, -180, 0, -150, 40, 100, -400, -400, 0, -150, 40, 40, -400, -400], float)
        self.hi = np.array([200, 200, 700, 500, 470, 50, max_swing, 12, 160, 900, 110, 450, 1300, 650, 650, 180,
                            320, 180, 900, 150, 400, 1700, 400, 400, 900, 150, 400, 1000, 400, 400], float)

    def build(self, x, name="ten-bar, double-relay fold drive"):
        from .designs import add_rocker_drive
        (px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, s, c, fx, fy, bang,
         rq, psi, r1x, r1y, r1, a, b1x, b1y, r2x, r2y, r2, e_, b2x, b2y) = [float(v) for v in x]
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        b = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(b), -0.5 * blen * math.sin(b), -off))
        B = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(b), 0.5 * blen * math.sin(b), -off))
        H = m.rigid("H", G, K, *_rot(hx, hy, -off))
        R1 = m.rigid("R1", G, K, *_rot(r1x, r1y, -off))
        R2 = m.rigid("R2", G, K, *_rot(r2x, r2y, -off))
        ph1 = m.spec["points"][pin]["phase_deg"]
        Q = m.crank("Q", M, rq, phase_deg=ph1 + psi)
        A1 = m.dyad("A1", R1, Q, r1, a, self.sign2)
        B1 = m.rigid("B1", R1, A1, b1x, b1y)
        A2 = m.dyad("A2", R2, B1, r2, e_, self.sign3)
        B2 = m.rigid("B2", R2, A2, b2x, b2y)
        S = m.dyad("S", H, B2, s, c, self.sign)
        blenp = BLEN["P"]
        bb = math.radians(bang)
        TP = m.rigid("TP", H, S, fx, fy)
        AP = m.rigid("AP", H, S, fx - 0.5 * blenp * math.cos(bb), fy - 0.5 * blenp * math.sin(bb))
        BP = m.rigid("BP", H, S, fx + 0.5 * blenp * math.cos(bb), fy + 0.5 * blenp * math.sin(bb))
        Hs = m.rigid("Hs", H, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, H)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(H, S), (S, TP), (B2, S), (R2, B2), (R2, A2), (A2, B2), (B1, A2),
                       (R1, B1), (R1, A1), (A1, B1), (Q, A1)])
        m.drive((M, Q))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "TenBarDoubleRelay", "x": [float(v) for v in x],
                               "drive": info, "links": 9, "joints": 13})
        return m
