"""Planar single-degree-of-freedom linkage solver.

A mechanism is a *construction sequence* of points driven by one input: the
motor crank angle ``phi`` which increases monotonically (the motor only ever
turns one way).  Every point is one of

  ground   fixed pivot on the car body
  crank    point on the motor crank:  C + r (cos(dir*phi + phase), sin(...))
  dyad     RRR dyad: the joint P connected by rigid bars of length la to A and
           lb to B (circle-circle intersection, branch chosen by ``sign``)
  rigid    a point rigidly attached to the link through A and B:
           P = A + x * e + y * n,  e = unit(B - A), n = left normal of e
  rock     idealised harmonic rocker used only for exploration (replaced by a
           real crank-rocker drive in the final designs):
           P = C + r (cos th, sin th), th = th_park + (th_end - th_park)(1 - cos(phi + lead))/2
  fold     a joint whose angle is a prescribed periodic function of the motor angle
           (a cam on the motor shaft):  P = C + r u(angle(A->B) + off + beta(phi)),
           beta(phi) = b0 + sum_k a_k (cos k phi - 1) + c_k sin k phi.  Used only for
           the clearly labelled cam-steered variant.
  gear     P = C + r (cos(k * angle(A->B) + off), sin(...)) : a point on a gear
           centred at C that turns k times the rotation of link AB (optional;
           the headline designs use only ground/crank/dyad/rigid)

which is enough to describe four-bar, six-bar and multi-loop wiper linkages.
Blades are segments between two points; each wiper also lists the segments
that make up its body (arm links + blade) for collision checks.

The spec is plain JSON so the same file drives the Python test rig and the
browser viewer.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field

import numpy as np
from numba import njit

GROUND, CRANK, DYAD, RIGID, GEAR, ROCK, FOLD = 0, 1, 2, 3, 4, 5, 6
_TYPES = {"ground": GROUND, "crank": CRANK, "dyad": DYAD, "rigid": RIGID, "gear": GEAR, "rock": ROCK,
          "fold": FOLD}
NAUX = 2 + 2 * 40      # room for a 40-harmonic series (fold op)


@njit(cache=True)
def solve_points(ops, par, phis, aux):
    """Evaluate all points for every crank angle.

    Returns pts (N, n_ops, 2), ok (N,), deficit (N,) (how badly dyads failed to
    close, mm, 0 when assembled) and trans (n_ops,) minimum transmission angle
    quality sin(mu) per dyad (1 for non-dyads).
    """
    N = phis.shape[0]
    n = ops.shape[0]
    pts = np.zeros((N, n, 2))
    ok = np.ones(N, dtype=np.bool_)
    deficit = np.zeros(N)
    trans = np.ones(n)
    for i in range(N):
        phi = phis[i]
        for k in range(n):
            t = ops[k, 0]
            if t == 0:
                pts[i, k, 0] = par[k, 0]
                pts[i, k, 1] = par[k, 1]
            elif t == 1:
                c = ops[k, 1]
                ang = par[k, 2] * phi + par[k, 1]
                pts[i, k, 0] = pts[i, c, 0] + par[k, 0] * math.cos(ang)
                pts[i, k, 1] = pts[i, c, 1] + par[k, 0] * math.sin(ang)
            elif t == 2:
                a = ops[k, 1]
                b = ops[k, 2]
                la = par[k, 0]
                lb = par[k, 1]
                sg = par[k, 2]
                ax = pts[i, a, 0]
                ay = pts[i, a, 1]
                dx = pts[i, b, 0] - ax
                dy = pts[i, b, 1] - ay
                d = math.sqrt(dx * dx + dy * dy)
                if d < 1e-9:
                    ok[i] = False
                    deficit[i] += la + lb
                    pts[i, k, 0] = ax
                    pts[i, k, 1] = ay
                    continue
                ex = dx / d
                ey = dy / d
                x = (la * la - lb * lb + d * d) / (2 * d)
                h2 = la * la - x * x
                if h2 < 0:
                    ok[i] = False
                    # distance by which the two bars fail to reach each other
                    if d > la + lb:
                        deficit[i] += d - (la + lb)
                    else:
                        deficit[i] += abs(la - lb) - d
                    h = 0.0
                    x = min(max(x, -la), la)
                else:
                    h = math.sqrt(h2)
                    cm = (la * la + lb * lb - d * d) / (2 * la * lb)
                    s = math.sqrt(max(0.0, 1 - cm * cm))
                    if s < trans[k]:
                        trans[k] = s
                pts[i, k, 0] = ax + x * ex - sg * h * ey
                pts[i, k, 1] = ay + x * ey + sg * h * ex
            elif t == 3:
                a = ops[k, 1]
                b = ops[k, 2]
                ax = pts[i, a, 0]
                ay = pts[i, a, 1]
                dx = pts[i, b, 0] - ax
                dy = pts[i, b, 1] - ay
                d = math.sqrt(dx * dx + dy * dy)
                if d < 1e-9:
                    ok[i] = False
                    pts[i, k, 0] = ax
                    pts[i, k, 1] = ay
                    continue
                ex = dx / d
                ey = dy / d
                pts[i, k, 0] = ax + par[k, 0] * ex - par[k, 1] * ey
                pts[i, k, 1] = ay + par[k, 0] * ey + par[k, 1] * ex
            elif t == 6:  # FOLD: joint angle prescribed as a Fourier series of the motor angle (cam)
                a = ops[k, 1]
                b = ops[k, 2]
                c = ops[k, 3]
                nh = int(aux[k, 0])
                be = aux[k, 1]
                for q in range(1, nh + 1):
                    be += aux[k, 2 * q] * (math.cos(q * phi) - 1.0) + aux[k, 2 * q + 1] * math.sin(q * phi)
                ang = math.atan2(pts[i, b, 1] - pts[i, a, 1], pts[i, b, 0] - pts[i, a, 0]) + par[k, 1] + be
                pts[i, k, 0] = pts[i, c, 0] + par[k, 0] * math.cos(ang)
                pts[i, k, 1] = pts[i, c, 1] + par[k, 0] * math.sin(ang)
            elif t == 5:  # ROCK: idealised harmonic rocker (exploration only)
                c = ops[k, 1]
                ang = par[k, 1] + (par[k, 2] - par[k, 1]) * 0.5 * (1 - math.cos(phi + par[k, 3]))
                pts[i, k, 0] = pts[i, c, 0] + par[k, 0] * math.cos(ang)
                pts[i, k, 1] = pts[i, c, 1] + par[k, 0] * math.sin(ang)
            else:  # GEAR
                a = ops[k, 1]
                b = ops[k, 2]
                c = ops[k, 3]
                ang = par[k, 1] * math.atan2(pts[i, b, 1] - pts[i, a, 1], pts[i, b, 0] - pts[i, a, 0]) + par[k, 2]
                pts[i, k, 0] = pts[i, c, 0] + par[k, 0] * math.cos(ang)
                pts[i, k, 1] = pts[i, c, 1] + par[k, 0] * math.sin(ang)
    return pts, ok, deficit, trans


@dataclass
class Compiled:
    names: list
    ops: np.ndarray
    par: np.ndarray
    aux: np.ndarray             # (n, NAUX) extra coefficients (fold op)
    blades: np.ndarray          # (nb, 2) point indices
    blade_wiper: np.ndarray     # (nb,) wiper index of each blade
    body: np.ndarray            # (ns, 2) point indices of body segments
    body_wiper: np.ndarray      # (ns,) wiper index
    body_rad: np.ndarray        # (ns,) half width used for clearance
    body_isblade: np.ndarray    # (ns,) bool
    body_owner: np.ndarray      # (ns,) wiper index owning the segment
    body_stack: np.ndarray      # (ns,) bool: arm-level stack link (exempt inside its assembly)
    park_phi: float
    dyads: list = field(default_factory=list)


class Mechanism:
    """Thin builder around the JSON spec."""

    BLADE_HALF_WIDTH = 10.0   # mm, blade structure half width
    ARM_HALF_WIDTH = 10.0     # mm

    def __init__(self, name="mechanism", description=""):
        self.spec = {"name": name, "description": description, "points": {},
                     "wipers": [], "drive_links": [], "park_deg": 0.0, "meta": {}}

    # ---- point constructors ---------------------------------------------------
    def ground(self, name, x, y):
        self.spec["points"][name] = {"type": "ground", "xy": [float(x), float(y)]}
        return name

    def crank(self, name, center, r, phase_deg=0.0, direction=1.0):
        self.spec["points"][name] = {"type": "crank", "center": center, "r": float(r),
                                     "phase_deg": float(phase_deg), "dir": float(direction)}
        return name

    def dyad(self, name, a, b, la, lb, sign=1):
        self.spec["points"][name] = {"type": "dyad", "a": a, "b": b, "la": float(la),
                                     "lb": float(lb), "sign": int(sign)}
        return name

    def rigid(self, name, a, b, x, y):
        self.spec["points"][name] = {"type": "rigid", "a": a, "b": b, "xy": [float(x), float(y)]}
        return name

    def rock(self, name, center, r, th_park_deg, th_end_deg, lead_deg=0.0):
        self.spec["points"][name] = {"type": "rock", "center": center, "r": float(r),
                                     "th_park_deg": float(th_park_deg), "th_end_deg": float(th_end_deg),
                                     "lead_deg": float(lead_deg)}
        return name

    def fold(self, name, center, a, b, r, coeffs_deg, offset_deg=0.0):
        """coeffs_deg = [b0, a1, c1, a2, c2, ...] in degrees."""
        self.spec["points"][name] = {"type": "fold", "center": center, "a": a, "b": b, "r": float(r),
                                     "offset_deg": float(offset_deg), "coeffs_deg": [float(v) for v in coeffs_deg]}
        return name

    def gear(self, name, center, a, b, r, ratio, offset_deg=0.0):
        self.spec["points"][name] = {"type": "gear", "center": center, "a": a, "b": b,
                                     "r": float(r), "ratio": float(ratio), "offset_deg": float(offset_deg)}
        return name

    def wiper(self, name, blade, body, color=None, blade_len=None, assembly=None, stack=()):
        """blade = (pointA, pointB); body = list of (pointA, pointB) arm segments."""
        w = {"name": name, "blade": list(blade), "body": [list(s) for s in body],
             "color": color, "blade_len": blade_len}
        if stack:
            w["stack"] = [list(s) for s in stack]
        if assembly is not None:
            w["assembly"] = int(assembly)
        self.spec["wipers"].append(w)

    def drive(self, *segments):
        for s in segments:
            self.spec["drive_links"].append(list(s))

    def set_park(self, deg):
        self.spec["park_deg"] = float(deg)

    # ---- io ---------------------------------------------------------------------
    def to_json(self, path=None):
        s = json.dumps(self.spec, indent=1)
        if path:
            with open(path, "w") as f:
                f.write(s)
        return s

    @classmethod
    def from_spec(cls, spec):
        m = cls()
        m.spec = spec
        return m

    @classmethod
    def from_json(cls, path):
        with open(path) as f:
            return cls.from_spec(json.load(f))

    # ---- compilation --------------------------------------------------------------
    def compile(self) -> Compiled:
        return compile_spec(self.spec)


def compile_spec(spec) -> Compiled:
    names = list(spec["points"].keys())
    idx = {n: i for i, n in enumerate(names)}
    n = len(names)
    ops = np.zeros((n, 4), dtype=np.int64)
    par = np.zeros((n, 4))
    aux = np.zeros((n, NAUX))
    dyads = []
    for k, nm in enumerate(names):
        d = spec["points"][nm]
        t = _TYPES[d["type"]]
        ops[k, 0] = t
        if t == GROUND:
            par[k, 0], par[k, 1] = d["xy"]
        elif t == CRANK:
            ops[k, 1] = idx[d["center"]]
            par[k, 0] = d["r"]
            par[k, 1] = math.radians(d.get("phase_deg", 0.0))
            par[k, 2] = d.get("dir", 1.0)
        elif t == DYAD:
            ops[k, 1] = idx[d["a"]]
            ops[k, 2] = idx[d["b"]]
            par[k, 0] = d["la"]
            par[k, 1] = d["lb"]
            par[k, 2] = d.get("sign", 1)
            dyads.append(k)
        elif t == RIGID:
            ops[k, 1] = idx[d["a"]]
            ops[k, 2] = idx[d["b"]]
            par[k, 0], par[k, 1] = d["xy"]
        elif t == FOLD:
            ops[k, 1] = idx[d["a"]]
            ops[k, 2] = idx[d["b"]]
            ops[k, 3] = idx[d["center"]]
            par[k, 0] = d["r"]
            par[k, 1] = math.radians(d.get("offset_deg", 0.0))
            cf = d["coeffs_deg"]
            nh = (len(cf) - 1) // 2
            aux[k, 0] = nh
            aux[k, 1] = math.radians(cf[0])
            for q in range(2 * nh):
                aux[k, 2 + q] = math.radians(cf[1 + q])
        elif t == ROCK:
            ops[k, 1] = idx[d["center"]]
            par[k, 0] = d["r"]
            par[k, 1] = math.radians(d["th_park_deg"])
            par[k, 2] = math.radians(d["th_end_deg"])
            par[k, 3] = math.radians(d.get("lead_deg", 0.0))
        elif t == GEAR:
            ops[k, 1] = idx[d["a"]]
            ops[k, 2] = idx[d["b"]]
            ops[k, 3] = idx[d["center"]]
            par[k, 0] = d["r"]
            par[k, 1] = d["ratio"]
            par[k, 2] = math.radians(d.get("offset_deg", 0.0))
        for j in (1, 2, 3):
            used = {GROUND: (), CRANK: (1,), ROCK: (1,), DYAD: (1, 2), RIGID: (1, 2), GEAR: (1, 2, 3), FOLD: (1, 2, 3)}[t]
            if j in used and ops[k, j] >= k:
                raise ValueError(f"point {nm} references a point defined later")
    blades, bw, body, bodyw, brad, bisb, bown, bstack = [], [], [], [], [], [], [], []
    for wi, w in enumerate(spec["wipers"]):
        a, b = w["blade"]
        # Links of the same *assembly* (one articulated arm carrying several blades) nest
        # at arm level: inside an assembly only blade-vs-(other wiper's blade or links)
        # pairs are checked, and "stack" links (drag links riding above the arm) are exempt.
        asm = w.get("assembly", wi)
        blades.append((idx[a], idx[b]))
        bw.append(wi)
        body.append((idx[a], idx[b])); bodyw.append(asm); brad.append(Mechanism.BLADE_HALF_WIDTH)
        bisb.append(True); bown.append(wi); bstack.append(False)
        for s in w["body"]:
            body.append((idx[s[0]], idx[s[1]])); bodyw.append(asm); brad.append(Mechanism.ARM_HALF_WIDTH)
            bisb.append(False); bown.append(wi); bstack.append(False)
        for s in w.get("stack", []):
            body.append((idx[s[0]], idx[s[1]])); bodyw.append(asm); brad.append(Mechanism.ARM_HALF_WIDTH)
            bisb.append(False); bown.append(wi); bstack.append(True)
    return Compiled(names=names, ops=ops, par=par, aux=aux,
                    blades=np.array(blades, dtype=np.int64).reshape(-1, 2),
                    blade_wiper=np.array(bw, dtype=np.int64),
                    body=np.array(body, dtype=np.int64).reshape(-1, 2),
                    body_wiper=np.array(bodyw, dtype=np.int64),
                    body_rad=np.array(brad, dtype=float),
                    body_isblade=np.array(bisb, dtype=np.bool_),
                    body_owner=np.array(bown, dtype=np.int64),
                    body_stack=np.array(bstack, dtype=np.bool_),
                    park_phi=math.radians(spec.get("park_deg", 0.0)),
                    dyads=dyads)


def crank_rocker_from_swing(swing_deg, rocker_len, ground_len, time_ratio=1.0):
    """Design a crank-rocker four-bar with a prescribed rocker swing angle.

    Centric (time ratio 1) synthesis: returns (crank r, coupler c) such that a
    rocker of length ``rocker_len`` pivoted ``ground_len`` from the crank
    centre oscillates through ``swing_deg``.  For a centric crank-rocker the
    two rocker-tip dead-centre positions are collinear with the crank centre:
        c + r = |O B2|,  c - r = |O B1|
    and r = rocker_len * sin(swing/2) when the chord B1B2 passes through O...
    Here we use the general construction: choose the rocker mid position
    perpendicular to the ground line, compute the two extreme tip positions and
    read r and c off the distances to the crank centre.
    """
    psi = math.radians(swing_deg)
    g = ground_len
    q = rocker_len
    # rocker pivot at origin, crank centre at (-g, 0); rocker mid direction chosen so
    # that the extreme positions are symmetric about the perpendicular to the ground.
    a1 = math.pi / 2 + psi / 2
    a2 = math.pi / 2 - psi / 2
    b1 = (q * math.cos(a1), q * math.sin(a1))
    b2 = (q * math.cos(a2), q * math.sin(a2))
    d1 = math.hypot(b1[0] + g, b1[1])
    d2 = math.hypot(b2[0] + g, b2[1])
    r = abs(d2 - d1) / 2
    c = (d1 + d2) / 2
    return r, c


def mirror_spec(spec):
    """Mirror a mechanism left-right (u -> -u).  The motor then turns the other way round,
    which is still one fixed direction."""
    import copy
    s = copy.deepcopy(spec)
    for d in s["points"].values():
        t = d["type"]
        if t == "ground":
            d["xy"] = [-d["xy"][0], d["xy"][1]]
        elif t == "crank":
            d["dir"] = -d.get("dir", 1.0)
            d["phase_deg"] = 180.0 - d.get("phase_deg", 0.0)
        elif t == "rock":
            d["th_park_deg"] = 180.0 - d["th_park_deg"]
            d["th_end_deg"] = 180.0 - d["th_end_deg"]
        elif t == "dyad":
            d["sign"] = -d.get("sign", 1)
        elif t == "rigid":
            d["xy"] = [d["xy"][0], -d["xy"][1]]
        elif t == "gear":
            d["offset_deg"] = 180.0 - d.get("offset_deg", 0.0) - 180.0 * d["ratio"]
        elif t == "fold":
            d["offset_deg"] = -d.get("offset_deg", 0.0)
            d["coeffs_deg"] = [-v for v in d["coeffs_deg"]]
    cam = s.get("meta", {}).get("cam")
    if cam:                      # the cam turns the other way and its outline is mirrored
        cam["dir"] = -cam.get("dir", 1.0)
        cam["pitch"] = [[-p[0], p[1]] for p in cam["pitch"]]
    s.setdefault("meta", {})["mirrored"] = not s.get("meta", {}).get("mirrored", False)
    return s
