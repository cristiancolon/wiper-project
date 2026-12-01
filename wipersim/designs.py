"""Parametric builders for wiper mechanisms.

Chart convention: u to the right as seen from the driver's seat (LHD driver at
u < 0), v up the glass, origin at the glass bottom centre, millimetres.
Angles are measured counter-clockwise from +u.
"""
from __future__ import annotations

import math

import numpy as np

from .linkage import Mechanism

DRIVER_BLADE = 650.0     # 26 in, Honda 76620-TBA-A02
PASSENGER_BLADE = 450.0  # 18 in, Honda 76630-TBA-A02


def _pol(c, r, ang_deg):
    a = math.radians(ang_deg)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


def add_rocker_drive(m: Mechanism, tag, motor, pivot, th_park, th_end, lever, lever_off_deg,
                     lead_deg=0.0, crank_tag=None, direction=1.0):
    """Drive a rocker (pivot ``pivot``) from the motor crank through one coupler rod.

    The rocker's reference direction (the wiper arm direction) oscillates exactly
    between ``th_park`` and ``th_end`` (degrees).  A lever of length ``lever`` is
    fixed to the rocker at ``lever_off_deg`` from the arm direction.  The crank
    radius and rod length follow from the two dead-centre conditions

        |M K_far| = rod + crank,   |M K_near| = rod - crank .

    Each rocker gets its own crank pin; the pin phase is chosen so that the
    rocker is at ``th_park`` when the motor angle is 0 (+ ``lead_deg``).

    Returns the names (lever_point, crank_pin) and the synthesis numbers.
    """
    M = m.spec["points"][motor]["xy"]
    G = m.spec["points"][pivot]["xy"]
    if lever_off_deg is None:
        # put the lever's mid-swing direction perpendicular to the motor->pivot line:
        # this is the classic near-centric layout with the best transmission angles
        base = math.degrees(math.atan2(G[1] - M[1], G[0] - M[0]))
        lever_off_deg = base + 90.0 - 0.5 * (th_park + th_end)
    Kp = _pol(G, lever, th_park + lever_off_deg)
    Ke = _pol(G, lever, th_end + lever_off_deg)
    dp = math.hypot(Kp[0] - M[0], Kp[1] - M[1])
    de = math.hypot(Ke[0] - M[0], Ke[1] - M[1])
    r = abs(de - dp) / 2.0
    rod = (de + dp) / 2.0
    # crank angle at park: pointing at K_park if park is the extended dead centre,
    # away from it if folded
    ang_p = math.degrees(math.atan2(Kp[1] - M[1], Kp[0] - M[0]))
    phase = ang_p if dp > de else ang_p + 180.0
    # crank angle = direction * phi + phase.  With a lead, the pin is advanced so this
    # rocker reaches its park dead centre `lead_deg` of motor rotation before phi = 0.
    pin = m.crank(crank_tag or f"C{tag}", motor, r, phase_deg=phase + direction * lead_deg,
                  direction=direction)
    # branch: which side of the line pin->pivot the lever joint lies on at park
    Cp = _pol(M, r, phase)
    cross = (G[0] - Cp[0]) * (Kp[1] - Cp[1]) - (G[1] - Cp[1]) * (Kp[0] - Cp[0])
    sign = 1 if cross > 0 else -1
    K = m.dyad(f"K{tag}", pin, pivot, rod, lever, sign)
    m.drive((motor, pin), (pin, K), (K, pivot))
    return K, pin, {"crank": r, "rod": rod, "lever": lever, "lever_off": lever_off_deg}


def add_simple_arm(m: Mechanism, tag, pivot, lever_pt, lever_off_deg, arm_len, blade_len,
                   blade_tilt_deg=0.0, attach_frac=0.5, color=None, name=None):
    """Conventional wiper: rigid arm on a pivot, blade fixed to the arm tip.

    The arm direction is ``lever_off_deg`` clockwise from the lever (i.e. lever =
    arm direction + lever_off).  ``blade_tilt_deg`` rotates the blade relative to
    the arm (0 = radial); ``attach_frac`` is where along the blade the arm
    attaches (0.5 = centre, as on the stock hook-type blade).
    """
    a = math.radians(-lever_off_deg)        # arm direction in the lever frame
    ex, ey = math.cos(a), math.sin(a)
    tx, ty = arm_len * ex, arm_len * ey
    b = a + math.radians(blade_tilt_deg)
    bx, by = math.cos(b), math.sin(b)
    inner = (tx - attach_frac * blade_len * bx, ty - attach_frac * blade_len * by)
    outer = (tx + (1 - attach_frac) * blade_len * bx, ty + (1 - attach_frac) * blade_len * by)
    T = m.rigid(f"T{tag}", pivot, lever_pt, tx, ty)
    A = m.rigid(f"A{tag}", pivot, lever_pt, *inner)
    B = m.rigid(f"B{tag}", pivot, lever_pt, *outer)
    m.wiper(name or f"wiper{tag}", (A, B), [(pivot, T)], color=color, blade_len=blade_len)
    return A, B, T


def add_fourbar_arm(m: Mechanism, tag, pivot1, lever_pt, lever_off_deg, pivot2, a1, a2, h,
                    blade_len, mount_x, mount_y, blade_ang_deg, attach_frac=0.5, sign=1,
                    color=None, name=None):
    """Four-bar ("articulated"/pantograph-type) wiper arm.

    pivot1-E is the driven main arm (length a1, direction = lever - lever_off),
    pivot2-F the control link (length a2), E-F the head (coupler, length h).
    The blade is rigidly attached to the head: its attachment point is at
    (mount_x, mount_y) in the head frame (origin E, x towards F) and it makes an
    angle ``blade_ang_deg`` with the head x axis.
    """
    a = math.radians(-lever_off_deg)
    E = m.rigid(f"E{tag}", pivot1, lever_pt, a1 * math.cos(a), a1 * math.sin(a))
    F = m.dyad(f"F{tag}", E, pivot2, h, a2, sign)
    b = math.radians(blade_ang_deg)
    bx, by = math.cos(b), math.sin(b)
    inner = (mount_x - attach_frac * blade_len * bx, mount_y - attach_frac * blade_len * by)
    outer = (mount_x + (1 - attach_frac) * blade_len * bx, mount_y + (1 - attach_frac) * blade_len * by)
    T = m.rigid(f"T{tag}", E, F, mount_x, mount_y)
    A = m.rigid(f"A{tag}", E, F, *inner)
    B = m.rigid(f"B{tag}", E, F, *outer)
    m.wiper(name or f"wiper{tag}", (A, B), [(pivot1, E), (pivot2, F), (E, F), (E, T), (F, T)],
            color=color, blade_len=blade_len)
    return A, B, T


# ----------------------------------------------------------------------- families
def tandem_simple(p: dict, name="tandem", description="") -> Mechanism:
    """Two conventional pivot arms driven from one motor crank.

    p keys: motor (x,y); for each of 'D' and 'P':
      pivot (x,y), arm, th_park, th_end, tilt, attach, lever, lever_off, lead
    """
    m = Mechanism(name, description)
    m.ground("M", *p["motor"])
    for tag, blen, col, nm in (("D", DRIVER_BLADE, "#1f77b4", "driver"),
                               ("P", PASSENGER_BLADE, "#d95f02", "passenger")):
        w = p[tag]
        G = m.ground(f"G{tag}", *w["pivot"])
        K, pin, info = add_rocker_drive(m, tag, "M", G, w["th_park"], w["th_end"],
                                        w.get("lever", 60.0), w.get("lever_off"),
                                        lead_deg=w.get("lead", 0.0))
        add_simple_arm(m, tag, G, K, info["lever_off"], w["arm"], blen,
                       blade_tilt_deg=w.get("tilt", 0.0), attach_frac=w.get("attach", 0.5),
                       color=col, name=nm)
        m.spec["meta"][f"drive_{tag}"] = info
    m.set_park(0.0)
    return m
