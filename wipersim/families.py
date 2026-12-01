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


class CamFollowerArticulated(Family):
    """The articulated arm with the fold driven by a real cam, follower and drag link.

    motor shaft M: crank pin for the sweep (as before) + a groove cam turning with it
    follower: rocker pivoted on the body at Pf; roller arm rho_i into the cam groove,
              output arm rho_o to joint F
    drag link F-S (length c) to a lever H-S (length s) fixed to the forearm

    The cam is designed backwards (wipersim/cam.py): the fold wanted is the H-harmonic series
    in x, the drag link turns it into a follower angle, and the roller centre seen from the
    turning cam is the pitch curve.  The follower angle is stored as an NF-harmonic series,
    so the blade motion checked by the rig is the motion of this cam, not of the ideal fold.

    x = [px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps,
         b0, a1, c1, ..., aH, cH,  fpx, fdepth, rho_o, c, s, zeta, rho_i, delta]
    """

    CHAIN = ["fpx", "fdepth", "rho_o", "c", "s", "zeta", "rho_i", "delta"]

    def __init__(self, H=5, sigma=1, roller_r=13.0, nf=32, n=360, alpha_lim=30.0, mu_lim=32.0,
                 w_sens=0.0, sens_allow=12.0, max_swing=150.0):
        self.H, self.sigma, self.roller_r, self.nf, self.n = H, sigma, roller_r, nf, n
        self.alpha_lim, self.mu_lim, self.w_sens, self.sens_allow = alpha_lim, mu_lim, w_sens, sens_allow
        self._ideal = CamArticulated(H=H, max_swing=max_swing)
        self.nb = len(self._ideal.names)
        self.names = list(self._ideal.names) + self.CHAIN
        self.lo = np.concatenate([self._ideal.lo, [-650, 15, 40, 300, 35, -180, 25, -180]]).astype(float)
        self.hi = np.concatenate([self._ideal.hi, [450, 500, 320, 1300, 170, 180, 170, 180]]).astype(float)

    # ---- design of the cam from the wanted fold -------------------------------------------------
    def design(self, x, n=None):
        from . import cam as C
        from .linkage import compile_spec, solve_points
        n = n or self.n
        x = np.asarray(x, float)
        base = x[:self.nb]
        fpx, fdepth, rho_o, c, s, zeta, rho_i, delta = [float(v) for v in x[self.nb:]]
        key = (n, base.tobytes())
        if getattr(self, "_kin_key", None) != key:           # the arm motion depends on the base part only
            mi = self._ideal.build(base)
            comp = compile_spec(mi.spec)
            phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
            pts, ok, deficit, trans = solve_points(comp.ops, comp.par, phis, comp.aux)
            nm = {k: i for i, k in enumerate(comp.names)}
            G, M, Hh, TP = [pts[:, nm[k]] for k in ("G", "M", "H", "TP")]
            thf = np.unwrap(np.arctan2(TP[:, 1] - Hh[:, 1], TP[:, 0] - Hh[:, 0]))
            self._kin = (mi, phis, ok, G, M, Hh, thf)
            self._kin_key = key
        mi, phis, ok, G, M, Hh, thf = self._kin
        Pf = np.array(pivot_xy(fpx, fdepth))
        pin = [k for k, d in mi.spec["points"].items() if d["type"] == "crank"][0]
        direction = float(mi.spec["points"][pin].get("dir", 1.0))
        inv = C.chain_inverse(Hh, thf, Pf, rho_o, c, s, math.radians(zeta), float(self.sigma))
        out = {"phis": phis, "ideal": mi, "ok": bool(ok.all() and inv["ok"].all()), "Pf": Pf, "M": M[0], "G": G[0],
               "dir": direction, "phase_deg": float(mi.spec["points"][pin]["phase_deg"]), "pin": pin,
               "deficit": float(inv["deficit"].max())}
        if not out["ok"]:
            return out
        cf, rms = C.fit_series_deg(inv["psi"], self.nf)
        psi = C.series_deg(cf, phis)
        q, R = C.pitch_curve(M[0], Pf, rho_i, math.radians(delta), psi, phis, direction)
        cm = C.cam_metrics(q, R, Pf, phis, direction)
        musS = np.minimum(inv["mu_S"], np.pi - inv["mu_S"]); musF = np.minimum(inv["mu_F"], np.pi - inv["mu_F"])
        # how far the short blade's tip moves for +/-0.5 mm and +/-0.2 deg errors in this chain (proxy)
        gain = rho_o * np.sin(inv["mu_F"]) / np.maximum(s * np.sin(inv["mu_S"]), 1e-6)
        t, ta = 0.5, math.radians(0.2)
        rate = np.abs(C.ddphi(thf))
        e2 = (3 * (gain * t / (rho_i * np.cos(cm["alpha"]))) ** 2 + 3 * (t / (s * np.sin(inv["mu_S"]))) ** 2
              + (gain * t / (rho_o * np.tan(np.maximum(musF, 1e-3)))) ** 2 + (t / (s * np.tan(np.maximum(musS, 1e-3)))) ** 2
              + ta ** 2 * (1 + gain ** 2) + (rate * ta) ** 2)
        sens = float(((x[11] + 225.0) * np.sqrt(e2)).max())
        # the roller arm rides over the cam face; it must stay clear of the motor shaft
        a = R - Pf
        tt = np.clip(((M[0] - Pf) * a).sum(1) / (a * a).sum(1), 0, 1)
        shaft = float(np.hypot(*(Pf + tt[:, None] * a - M[0]).T).min())
        cross = (inv["F"][:, 0] - Hh[:, 0]) * (inv["S"][:, 1] - Hh[:, 1]) - (inv["F"][:, 1] - Hh[:, 1]) * (inv["S"][:, 0] - Hh[:, 0])
        out.update({"psi_coeffs": cf, "fit_rms_deg": math.degrees(rms), "psi": psi, "q": q, "R": R, "inv": inv,
                    "sign": 1 if cross.mean() > 0 else -1, "sign_ok": bool(np.all(cross > 0) or np.all(cross < 0)),
                    "metrics": {
                        "pressure_angle_max_deg": float(np.degrees(cm["alpha"].max())),
                        "curvature_radius_min_mm": float(cm["rho"].min()),
                        "pitch_radius_min_mm": float(cm["r"].min()), "pitch_radius_max_mm": float(cm["r"].max()),
                        "star_shaped": bool(cm["star"]),
                        "follower_swing_deg": float(np.degrees(psi.max() - psi.min())),
                        "mu_forearm_lever_min_deg": float(np.degrees(musS.min())),
                        "mu_follower_min_deg": float(np.degrees(musF.min())),
                        "fold_per_follower_max": float(gain.max()),
                        "roller_arm_to_shaft_min_mm": shaft, "tip_error_proxy_mm": sens,
                        "roller_radius_mm": self.roller_r, "follower_series_fit_rms_deg": math.degrees(rms)}})
        return out

    def _penalty(self, des, mdepth):
        if not des["ok"]:
            return 3.0 + 0.01 * des["deficit"]
        k = des["metrics"]; rr = self.roller_r
        p = 0.01 * max(0.0, k["pressure_angle_max_deg"] - self.alpha_lim)
        p += 0.01 * max(0.0, self.mu_lim - k["mu_follower_min_deg"])
        p += 0.004 * max(0.0, 2.0 * rr - k["curvature_radius_min_mm"])
        p += 0.0 if k["star_shaped"] and des["sign_ok"] else 0.5
        p += 0.004 * max(0.0, 25.0 + rr - k["pitch_radius_min_mm"])                       # room for the hub
        # the cam disc (pitch radius + roller + 10 mm rim) must stay 8 mm below the bottom edge of the glass
        gap = math.hypot(des["M"][0], des["M"][1] - _COWL["cy"]) - _COWL["R"] - (k["pitch_radius_max_mm"] + rr + 10.0)
        k["disc_below_glass_mm"] = float(gap)
        p += 0.004 * max(0.0, 8.0 - gap)
        p += 0.004 * max(0.0, 25.0 - k["roller_arm_to_shaft_min_mm"])
        p += self.w_sens * max(0.0, k["tip_error_proxy_mm"] - self.sens_allow)
        return p

    # ---- the mechanism --------------------------------------------------------------------------
    def _assemble(self, x, psi_coeffs, sign, name):
        from .designs import add_rocker_drive
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = [float(v) for v in x[:13]]
        fpx, fdepth, rho_o, c, s, zeta, rho_i, delta = [float(v) for v in x[self.nb:]]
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
        Hh = m.rigid("H", G, K, *_rot(hx, hy, -off))
        pf = pivot_xy(fpx, fdepth)
        Pf = m.ground("Pf", *pf)
        Pr = m.ground("Pr", pf[0] + 100.0, pf[1])
        F = m.fold("F", Pf, Pf, Pr, rho_o, psi_coeffs)
        R = m.rigid("R", Pf, F, rho_i * math.cos(math.radians(delta)), rho_i * math.sin(math.radians(delta)))
        S = m.dyad("S", Hh, F, s, c, sign)
        blenp = BLEN["P"]
        e = math.radians(eps)
        TP = m.rigid("TP", Hh, S, *_rot(cP, 0.0, -zeta))
        AP = m.rigid("AP", Hh, S, *_rot(cP - 0.5 * blenp * math.cos(e), -0.5 * blenp * math.sin(e), -zeta))
        BP = m.rigid("BP", Hh, S, *_rot(cP + 0.5 * blenp * math.cos(e), 0.5 * blenp * math.sin(e), -zeta))
        Hs = m.rigid("Hs", Hh, TP, 40.0, 0.0)
        m.wiper("driver", (A, B), [(G, T), (T, Hh)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(Hh, Hs), (Hh, S), (F, S)])
        m.drive((Pf, F), (Pf, R))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "CamFollowerArticulated", "x": [float(v) for v in x], "drive": info,
                               "links": "6 + cam", "joints": "8 + cam"})
        return m, pin

    def build(self, x, name="cam and follower"):
        x = np.asarray(x, float)
        des = self.design(x)
        pen = self._penalty(des, float(x[3]))
        if not des["ok"]:
            m = des["ideal"]
            m.spec["meta"]["extra_penalty"] = pen
            return m
        m, pin = self._assemble(x, des["psi_coeffs"], des["sign"], name)
        q = des["q"]
        m.spec["meta"].update({"extra_penalty": pen, "cam_metrics": des["metrics"],
                               "cam": {"center": "M", "dir": des["dir"], "roller_r": self.roller_r, "roller": "R",
                                       "pitch": [[round(float(a), 2), round(float(b), 2)] for a, b in q[::max(1, len(q) // 360)]]}})
        return m

    # ---- as built: the cam is cut to the nominal design, everything around it has errors ---------
    def tol_spec(self):
        """Names and kinds ('len', 'ang', 'none') of the quantities that carry a build error."""
        ang = ("th_park", "swing", "tilt_D", "eps", "zeta", "delta")
        kinds = []
        for i, nm in enumerate(self.names):
            fold_coeff = 13 <= i < self.nb
            kinds.append("none" if fold_coeff else ("ang" if nm in ang else "len"))
        return self.names + ["cam_offset", "cam_key", "cam_ex", "cam_ey"], kinds + ["len", "ang", "len", "len"]

    def build_asbuilt(self, x0, xe, name="as built"):
        """x0: the design the cam was cut for.  xe: actual dimensions (same layout as x) followed by
        the cam errors [profile offset mm, keying error deg, bore eccentricity x, y mm]."""
        from . import cam as C
        x0 = np.asarray(x0, float); xe = np.asarray(xe, float)
        key = (tuple(np.round(x0, 9)))
        if getattr(self, "_cut_key", None) != key:
            d0 = self.design(x0, n=1440)
            self._cut = (C.CamProfile(d0["q"], d0["dir"]), d0["psi_coeffs"], d0["phase_deg"], d0["sign"])
            self._cut_key = key
        prof, cf0, phase0, sign = self._cut
        x = xe[:len(self.names)]
        off, keyerr, ex, ey = xe[len(self.names):len(self.names) + 4]
        fpx, fdepth, rho_o, c, s, zeta, rho_i, delta = [float(v) for v in x[self.nb:]]
        n = 720
        phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
        m, pin = self._assemble(x, cf0, sign, name)
        phase = float(m.spec["points"][pin]["phase_deg"])
        Mxy = np.array(m.spec["points"]["M"]["xy"]); Pxy = np.array(m.spec["points"]["Pf"]["xy"])
        psi, err = prof.follower(phis, C.series_deg(cf0, phis), Mxy, Pxy, rho_i, math.radians(delta), offset=off,
                                 phase=prof.direction * math.radians(phase - phase0) + math.radians(keyerr), ecc=(ex, ey))
        cf, rms = C.fit_series_deg(psi, 40)
        m.spec["points"]["F"]["coeffs_deg"] = [float(v) for v in cf]
        m.spec["meta"]["asbuilt_residual_mm"] = err
        return m


class CamRelayArticulated(CamFollowerArticulated):
    """Cam, follower and drag link as in CamFollowerArticulated, with a bell crank at the hinge.

    A single lever on the forearm cannot be turned through the 120 deg the fold needs without
    its transmission angle falling to 30 deg at both ends.  Here the drag link turns a bell
    crank ("relay") pivoted on the primary arm next to the hinge through about 60 deg, and a
    short link from the bell crank doubles that onto the forearm lever:

        follower output F --drag link c--> relay input joint Sp (arm s_in about V)
        relay output joint A (arm a about V) --short link b--> forearm lever joint B (arm s about H)

    V is fixed to the primary arm at distance d from the hinge H, direction nu from the arm.

    x = [13 base, b0, a1, c1, ..., aH, cH,
         fpx, fdepth, rho_o, c, s_in, kappa, d, nu, a, b, s, zeta, rho_i, delta]
    """

    CHAIN = ["fpx", "fdepth", "rho_o", "c", "s_in", "kappa", "d", "nu", "a", "b", "s", "zeta", "rho_i", "delta"]

    def __init__(self, sigma2=1, **kw):
        super().__init__(**kw)
        self.sigma2 = sigma2
        self.lo = np.concatenate([self._ideal.lo, [-650, 15, 40, 300, 40, -180, 30, -180, 40, 25, 40, -180, 25, -180]]).astype(float)
        self.hi = np.concatenate([self._ideal.hi, [450, 500, 320, 1300, 200, 180, 200, 180, 300, 250, 150, 180, 170, 180]]).astype(float)

    def design(self, x, n=None):
        from . import cam as C
        from .linkage import compile_spec, solve_points
        n = n or self.n
        x = np.asarray(x, float)
        base = x[:self.nb]
        fpx, fdepth, rho_o, c, s_in, kappa, dd, nu, a, b, s, zeta, rho_i, delta = [float(v) for v in x[self.nb:]]
        key = (n, base.tobytes())
        if getattr(self, "_kin_key", None) != key:
            mi = self._ideal.build(base)
            comp = compile_spec(mi.spec)
            phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
            pts, ok, deficit, trans = solve_points(comp.ops, comp.par, phis, comp.aux)
            nm = {k: i for i, k in enumerate(comp.names)}
            G, M, Hh, TP = [pts[:, nm[k]] for k in ("G", "M", "H", "TP")]
            thf = np.unwrap(np.arctan2(TP[:, 1] - Hh[:, 1], TP[:, 0] - Hh[:, 0]))
            self._kin = (mi, phis, ok, G, M, Hh, thf)
            self._kin_key = key
        mi, phis, ok, G, M, Hh, thf = self._kin
        hx, hy = float(base[9]), float(base[10])
        # arm frame: x along the arm.  Its world direction is that of G->H turned back by atan2(hy, hx).
        tha = np.arctan2(Hh[:, 1] - G[:, 1], Hh[:, 0] - G[:, 0]) - math.atan2(hy, hx)
        V = Hh + dd * C._u(tha + math.radians(nu))
        Pf = np.array(pivot_xy(fpx, fdepth))
        pin = [k for k, d_ in mi.spec["points"].items() if d_["type"] == "crank"][0]
        direction = float(mi.spec["points"][pin].get("dir", 1.0))
        out = {"phis": phis, "ideal": mi, "Pf": Pf, "M": M[0], "G": G[0], "dir": direction,
               "phase_deg": float(mi.spec["points"][pin]["phase_deg"]), "pin": pin, "deficit": 0.0, "ok": False}
        # stage 2 backwards: forearm lever joint B -> relay output joint A (on the circle of radius a about V)
        B = Hh + s * C._u(thf + math.radians(zeta))
        dv = B - V
        D = np.hypot(dv[:, 0], dv[:, 1])
        ca = (a * a + D * D - b * b) / (2 * a * np.maximum(D, 1e-9))
        out["deficit"] = float(np.maximum(np.abs(ca) - 1.0, 0.0).max() * a)
        if not ok.all() or np.any(np.abs(ca) > 1.0):
            return out
        sa = np.sqrt(1.0 - ca ** 2)
        e = dv / D[:, None]
        A = V + a * (ca[:, None] * e + self.sigma2 * sa[:, None] * C._perp(e))
        thr = np.unwrap(np.arctan2(A[:, 1] - V[:, 1], A[:, 0] - V[:, 0]))

        def ang(p, q_):
            cs = (p * q_).sum(1) / np.maximum(np.hypot(p[:, 0], p[:, 1]) * np.hypot(q_[:, 0], q_[:, 1]), 1e-12)
            return np.arccos(np.clip(cs, -1, 1))
        mu_B = ang(Hh - B, A - B)
        mu_A = ang(V - A, B - A)
        # stage 1 backwards: relay input joint Sp -> follower output joint F
        Sp_dir = thr + math.radians(kappa)
        inv = C.chain_inverse(V, Sp_dir, Pf, rho_o, c, s_in, 0.0, float(self.sigma))
        out["deficit"] = float(inv["deficit"].max())
        if not inv["ok"].all():
            return out
        out["ok"] = True
        cf, rms = C.fit_series_deg(inv["psi"], self.nf)
        psi = C.series_deg(cf, phis)
        q, R = C.pitch_curve(M[0], Pf, rho_i, math.radians(delta), psi, phis, direction)
        cm = C.cam_metrics(q, R, Pf, phis, direction)
        fold4 = lambda m_: np.minimum(m_, np.pi - m_)
        mB, mA, mS, mF = fold4(mu_B), fold4(mu_A), fold4(inv["mu_S"]), fold4(inv["mu_F"])
        g2 = a * np.sin(mu_A) / np.maximum(s * np.sin(mu_B), 1e-6)
        g1 = rho_o * np.sin(inv["mu_F"]) / np.maximum(s_in * np.sin(inv["mu_S"]), 1e-6)
        g = g1 * g2
        t, ta = 0.5, math.radians(0.2)
        rate = np.abs(C.ddphi(thf))
        tn = lambda m_: np.tan(np.maximum(m_, 1e-3))
        e2 = (3 * (g * t / (rho_i * np.cos(cm["alpha"]))) ** 2
              + 3 * (g2 * t / (s_in * np.sin(inv["mu_S"]))) ** 2 + (g * t / (rho_o * tn(mF))) ** 2 + (g2 * t / (s_in * tn(mS))) ** 2
              + 3 * (t / (s * np.sin(mu_B))) ** 2 + (g2 * t / (a * tn(mA))) ** 2 + (t / (s * tn(mB))) ** 2
              + ta ** 2 * (1 + g2 ** 2 + g ** 2) + (rate * ta) ** 2)
        sens = float(((x[11] + 225.0) * np.sqrt(e2)).max())
        arm = R - Pf
        tt = np.clip(((M[0] - Pf) * arm).sum(1) / (arm * arm).sum(1), 0, 1)
        shaft = float(np.hypot(*(Pf + tt[:, None] * arm - M[0]).T).min())
        cr1 = (inv["F"][:, 0] - V[:, 0]) * (inv["S"][:, 1] - V[:, 1]) - (inv["F"][:, 1] - V[:, 1]) * (inv["S"][:, 0] - V[:, 0])
        cr2 = (A[:, 0] - Hh[:, 0]) * (B[:, 1] - Hh[:, 1]) - (A[:, 1] - Hh[:, 1]) * (B[:, 0] - Hh[:, 0])
        inv = dict(inv, mu_B=mu_B, mu_A=mu_A, A=A, B=B, V=V)
        out.update({"psi_coeffs": cf, "fit_rms_deg": math.degrees(rms), "psi": psi, "q": q, "R": R, "inv": inv,
                    "sign": 1 if cr1.mean() > 0 else -1, "sign2": 1 if cr2.mean() > 0 else -1,
                    "sign_ok": bool((np.all(cr1 > 0) or np.all(cr1 < 0)) and (np.all(cr2 > 0) or np.all(cr2 < 0))),
                    "metrics": {
                        "pressure_angle_max_deg": float(np.degrees(cm["alpha"].max())),
                        "curvature_radius_min_mm": float(cm["rho"].min()),
                        "pitch_radius_min_mm": float(cm["r"].min()), "pitch_radius_max_mm": float(cm["r"].max()),
                        "star_shaped": bool(cm["star"]),
                        "follower_swing_deg": float(np.degrees(psi.max() - psi.min())),
                        "relay_swing_deg": float(np.degrees(thr.max() - thr.min())),
                        "mu_forearm_lever_min_deg": float(np.degrees(mB.min())),
                        "mu_relay_output_min_deg": float(np.degrees(mA.min())),
                        "mu_relay_input_min_deg": float(np.degrees(mS.min())),
                        "mu_follower_min_deg": float(np.degrees(mF.min())),
                        "fold_per_follower_max": float(g.max()), "fold_per_relay_max": float(g2.max()),
                        "roller_arm_to_shaft_min_mm": shaft, "tip_error_proxy_mm": sens,
                        "roller_radius_mm": self.roller_r, "follower_series_fit_rms_deg": math.degrees(rms)}})
        return out

    def _penalty(self, des, mdepth):
        p = super()._penalty(des, mdepth)
        if des["ok"]:
            k = des["metrics"]
            p += 0.01 * max(0.0, self.mu_lim - k["mu_relay_output_min_deg"])
        return p

    def _assemble(self, x, psi_coeffs, sign, name):
        from .designs import add_rocker_drive
        px, depth, mx, mdepth, R_D, th_park, swing, tilt_D, lever, hx, hy, cP, eps = [float(v) for v in x[:13]]
        fpx, fdepth, rho_o, c, s_in, kappa, dd, nu, a, b, s, zeta, rho_i, delta = [float(v) for v in x[self.nb:]]
        sign1, sign2 = sign if isinstance(sign, (tuple, list)) else (sign, self._sign2)
        m = Mechanism(name)
        G = m.ground("G", *pivot_xy(px, depth))
        M = m.ground("M", *pivot_xy(mx, mdepth))
        K, pin, info = add_rocker_drive(m, "1", "M", G, th_park, th_park + swing, lever, None)
        off = info["lever_off"]
        blen = BLEN["D"]
        bt = math.radians(tilt_D)
        T = m.rigid("TD", G, K, *_rot(R_D, 0.0, -off))
        A_ = m.rigid("AD", G, K, *_rot(R_D - 0.5 * blen * math.cos(bt), -0.5 * blen * math.sin(bt), -off))
        B_ = m.rigid("BD", G, K, *_rot(R_D + 0.5 * blen * math.cos(bt), 0.5 * blen * math.sin(bt), -off))
        Hh = m.rigid("H", G, K, *_rot(hx, hy, -off))
        vx, vy = hx + dd * math.cos(math.radians(nu)), hy + dd * math.sin(math.radians(nu))
        V = m.rigid("V", G, K, *_rot(vx, vy, -off))
        pf = pivot_xy(fpx, fdepth)
        Pf = m.ground("Pf", *pf)
        Pr = m.ground("Pr", pf[0] + 100.0, pf[1])
        F = m.fold("F", Pf, Pf, Pr, rho_o, psi_coeffs)
        R = m.rigid("R", Pf, F, rho_i * math.cos(math.radians(delta)), rho_i * math.sin(math.radians(delta)))
        Sp = m.dyad("Sp", V, F, s_in, c, sign1)
        Aj = m.rigid("A", V, Sp, *_rot(a, 0.0, -kappa))
        Bj = m.dyad("B", Hh, Aj, s, b, sign2)
        blenp = BLEN["P"]
        e = math.radians(eps)
        TP = m.rigid("TP", Hh, Bj, *_rot(cP, 0.0, -zeta))
        AP = m.rigid("AP", Hh, Bj, *_rot(cP - 0.5 * blenp * math.cos(e), -0.5 * blenp * math.sin(e), -zeta))
        BP = m.rigid("BP", Hh, Bj, *_rot(cP + 0.5 * blenp * math.cos(e), 0.5 * blenp * math.sin(e), -zeta))
        Hs = m.rigid("Hs", Hh, TP, 40.0, 0.0)
        m.wiper("driver", (A_, B_), [(G, T), (T, Hh)], color=COL["D"], blade_len=blen, assembly=0)
        m.wiper("passenger", (AP, BP), [(Hs, TP)], color=COL["P"], blade_len=blenp, assembly=0,
                stack=[(Hh, Hs), (Hh, Bj), (Aj, Bj), (V, Aj), (V, Sp), (F, Sp), (Hh, V)])
        m.drive((Pf, F), (Pf, R))
        m.set_park(0.0)
        m.spec["meta"].update({"family": "CamRelayArticulated", "x": [float(v) for v in x], "drive": info,
                               "links": "8 + cam", "joints": "11 + cam"})
        return m, pin

    def build(self, x, name="cam, follower and bell crank"):
        x = np.asarray(x, float)
        des = self.design(x)
        pen = self._penalty(des, float(x[3]))
        if not des["ok"]:
            m = des["ideal"]
            m.spec["meta"]["extra_penalty"] = pen
            return m
        self._sign2 = des["sign2"]
        m, pin = self._assemble(x, des["psi_coeffs"], (des["sign"], des["sign2"]), name)
        q = des["q"]
        m.spec["meta"].update({"extra_penalty": pen, "cam_metrics": des["metrics"],
                               "cam": {"center": "M", "dir": des["dir"], "roller_r": self.roller_r, "roller": "R",
                                       "pitch": [[round(float(u), 2), round(float(v), 2)] for u, v in q[::max(1, len(q) // 360)]]}})
        return m

    def tol_spec(self):
        ang = ("th_park", "swing", "tilt_D", "eps", "zeta", "delta", "kappa", "nu")
        kinds = []
        for i, nm in enumerate(self.names):
            kinds.append("none" if 13 <= i < self.nb else ("ang" if nm in ang else "len"))
        # unit_dx/dy: the bracket carrying motor shaft and follower pivot, moved as one piece;
        # rel_x/y: follower pivot against motor shaft within that bracket.  Not used ("none") in the
        # uniform analysis, where the two pivots get independent errors instead.
        return (self.names + ["cam_offset", "cam_key", "cam_ex", "cam_ey", "unit_dx", "unit_dy", "rel_x", "rel_y"],
                kinds + ["len", "ang", "len", "len", "none", "none", "none", "none"])

    CAM_UNIT = {"len": ("cam_offset", "cam_ex", "cam_ey", "rho_i", "rel_x", "rel_y"), "ang": ("cam_key", "delta"),
                "replaced": ("mx", "mdepth", "fpx", "fdepth"), "placement": ("unit_dx", "unit_dy")}

    def build_asbuilt(self, x0, xe, name="as built"):
        from . import cam as C
        x0 = np.asarray(x0, float)[:len(self.names)]; xe = np.asarray(xe, float)
        key = tuple(np.round(x0, 9))
        if getattr(self, "_cut_key", None) != key:
            d0 = self.design(x0, n=1440)
            self._cut = (C.CamProfile(d0["q"], d0["dir"]), d0["psi_coeffs"], d0["phase_deg"], (d0["sign"], d0["sign2"]))
            self._cut_key = key
        prof, cf0, phase0, signs = self._cut
        x = xe[:len(self.names)]
        extra = np.r_[xe[len(self.names):], np.zeros(8)][:8]
        off, keyerr, ex, ey, udx, udy, rlx, rly = extra
        rho_i, delta = float(x[-2]), float(x[-1])
        phis = np.linspace(0, 2 * np.pi, 720, endpoint=False)
        m, pin = self._assemble(x, cf0, signs, name)
        phase = float(m.spec["points"][pin]["phase_deg"])
        P_ = m.spec["points"]
        P_["M"]["xy"] = [P_["M"]["xy"][0] + udx, P_["M"]["xy"][1] + udy]
        for nm_ in ("Pf", "Pr"):
            P_[nm_]["xy"] = [P_[nm_]["xy"][0] + udx + rlx, P_[nm_]["xy"][1] + udy + rly]
        Mxy = np.array(P_["M"]["xy"]); Pxy = np.array(P_["Pf"]["xy"])
        psi, err = prof.follower(phis, C.series_deg(cf0, phis), Mxy, Pxy, rho_i, math.radians(delta), offset=off,
                                 phase=prof.direction * math.radians(phase - phase0) + math.radians(keyerr), ecc=(ex, ey))
        cf, rms = C.fit_series_deg(psi, 40)
        m.spec["points"]["F"]["coeffs_deg"] = [float(v) for v in cf]
        m.spec["meta"]["asbuilt_residual_mm"] = err
        return m
