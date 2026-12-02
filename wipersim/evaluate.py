"""Coverage, collision, parking and validity evaluation of a wiper mechanism.

Everything heavy is numba-compiled so that a full evaluation (kinematics over a
whole motor revolution, swept-area rasterisation, clearance checks) takes a few
milliseconds and can sit inside a global optimiser.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from numba import njit

from .linkage import Compiled, solve_points, compile_spec
from .windshield import Windshield, Grid


# --------------------------------------------------------------------------- raster
@njit(cache=True)
def _fill_tri(cov, u0, v0, h, x1, y1, x2, y2, x3, y3):
    nv, nu = cov.shape
    minx = min(x1, min(x2, x3))
    maxx = max(x1, max(x2, x3))
    miny = min(y1, min(y2, y3))
    maxy = max(y1, max(y2, y3))
    i0 = max(0, int(math.floor((minx - u0) / h - 0.5)))
    i1 = min(nu - 1, int(math.ceil((maxx - u0) / h - 0.5)))
    j0 = max(0, int(math.floor((miny - v0) / h - 0.5)))
    j1 = min(nv - 1, int(math.ceil((maxy - v0) / h - 0.5)))
    if i0 > i1 or j0 > j1:
        return
    area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if abs(area) < 1e-12:
        return
    sgn = 1.0 if area > 0 else -1.0
    eps = -1e-9
    for j in range(j0, j1 + 1):
        py = v0 + (j + 0.5) * h
        for i in range(i0, i1 + 1):
            if cov[j, i]:
                continue
            px = u0 + (i + 0.5) * h
            w1 = ((x2 - x1) * (py - y1) - (y2 - y1) * (px - x1)) * sgn
            if w1 < eps:
                continue
            w2 = ((x3 - x2) * (py - y2) - (y3 - y2) * (px - x2)) * sgn
            if w2 < eps:
                continue
            w3 = ((x1 - x3) * (py - y3) - (y1 - y3) * (px - x3)) * sgn
            if w3 < eps:
                continue
            cov[j, i] = True


@njit(cache=True)
def sweep_raster(pts, blades, nv, nu, u0, v0, h, min_attack_sin):
    """Rasterise the area swept by every blade over the closed cycle.

    Returns cov (nb, nv, nu) boolean, one layer per blade.
    ``min_attack_sin``: a step only counts as wiping if the blade midpoint moves
    with |v_perp| / |v| >= min_attack_sin (0 = pure geometry).
    """
    N = pts.shape[0]
    nb = blades.shape[0]
    cov = np.zeros((nb, nv, nu), dtype=np.bool_)
    for b in range(nb):
        ia = blades[b, 0]
        ib = blades[b, 1]
        for i in range(N):
            k = (i + 1) % N
            ax = pts[i, ia, 0]; ay = pts[i, ia, 1]
            bx = pts[i, ib, 0]; by = pts[i, ib, 1]
            cx = pts[k, ib, 0]; cy = pts[k, ib, 1]
            dx = pts[k, ia, 0]; dy = pts[k, ia, 1]
            if min_attack_sin > 0:
                mx = 0.5 * (cx + dx) - 0.5 * (ax + bx)
                my = 0.5 * (cy + dy) - 0.5 * (ay + by)
                tx = bx - ax; ty = by - ay
                tl = math.sqrt(tx * tx + ty * ty)
                ml = math.sqrt(mx * mx + my * my)
                if ml > 1e-9 and tl > 1e-9:
                    perp = abs(mx * ty - my * tx) / (tl * ml)
                    if perp < min_attack_sin:
                        continue
            _fill_tri(cov[b], u0, v0, h, ax, ay, bx, by, cx, cy)
            _fill_tri(cov[b], u0, v0, h, ax, ay, cx, cy, dx, dy)
    return cov


# ----------------------------------------------------------------------- geometry
@njit(cache=True)
def _bilinear(field, u0, v0, h, x, y, outside):
    nv, nu = field.shape
    fx = (x - u0) / h - 0.5
    fy = (y - v0) / h - 0.5
    if fx < 0 or fy < 0 or fx > nu - 1 or fy > nv - 1:
        return outside
    i = int(fx)
    j = int(fy)
    if i >= nu - 1:
        i = nu - 2
    if j >= nv - 1:
        j = nv - 2
    tx = fx - i
    ty = fy - j
    return ((1 - tx) * (1 - ty) * field[j, i] + tx * (1 - ty) * field[j, i + 1]
            + (1 - tx) * ty * field[j + 1, i] + tx * ty * field[j + 1, i + 1])


@njit(cache=True)
def _pt_seg(px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay
    L2 = dx * dx + dy * dy
    if L2 < 1e-12:
        return math.sqrt((px - ax) ** 2 + (py - ay) ** 2)
    t = ((px - ax) * dx + (py - ay) * dy) / L2
    if t < 0:
        t = 0.0
    elif t > 1:
        t = 1.0
    qx = ax + t * dx
    qy = ay + t * dy
    return math.sqrt((px - qx) ** 2 + (py - qy) ** 2)


@njit(cache=True)
def _seg_seg(ax, ay, bx, by, cx, cy, dx, dy):
    """Distance between segments AB and CD (0 if they intersect)."""
    d1 = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
    d2 = (bx - ax) * (dy - ay) - (by - ay) * (dx - ax)
    d3 = (dx - cx) * (ay - cy) - (dy - cy) * (ax - cx)
    d4 = (dx - cx) * (by - cy) - (dy - cy) * (bx - cx)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)):
        return 0.0
    m = _pt_seg(ax, ay, cx, cy, dx, dy)
    m = min(m, _pt_seg(bx, by, cx, cy, dx, dy))
    m = min(m, _pt_seg(cx, cy, ax, ay, bx, by))
    m = min(m, _pt_seg(dx, dy, ax, ay, bx, by))
    return m


@njit(cache=True)
def constraint_scan(pts, blades, body, body_wiper, body_rad, body_isblade, body_owner, body_stack,
                    sdf_glass, sdf_dlo, u0, v0, h, edge_margin,
                    cyb, Rb, cowl_half_u, cowl_corner_v, half_car_width,
                    park_index, park_margin, nsamp, park_band, park_any=0):
    """One pass over the cycle collecting all geometric constraint measures.

    Returns array:
      [0] blade_out   max mm by which a blade sample violates the edge margin
      [1] link_out    max mm by which an arm link intrudes on body metal
                      (outside the glass and above the cowl line)
      [2] min_clear   min over the cycle of (centre-line distance - radii) between
                      bodies of different wipers (negative = interference)
      [3] park_viol   max mm by which any body sample at park is inside the
                      daylight opening (+ margin)
      [4] collide_frac fraction of steps with clearance < 0
      [5] blade_out_frac fraction of steps where a blade leaves the allowed glass area
    """
    N = pts.shape[0]
    nb = blades.shape[0]
    ns = body.shape[0]
    blade_out = 0.0
    link_out = 0.0
    min_clear = 1e9
    park_viol = -1e9
    ncoll = 0
    nout = 0
    big_out = -1e6
    for i in range(N):
        # ---- blades stay on the glass
        step_out = False
        for b in range(nb):
            ax = pts[i, blades[b, 0], 0]; ay = pts[i, blades[b, 0], 1]
            bx = pts[i, blades[b, 1], 0]; by = pts[i, blades[b, 1], 1]
            for s in range(nsamp):
                t = s / (nsamp - 1)
                x = ax + t * (bx - ax)
                y = ay + t * (by - ay)
                d = _bilinear(sdf_glass, u0, v0, h, x, y, big_out)
                if d == big_out:
                    # far outside the raster: use distance to raster box as violation
                    viol = 200.0
                else:
                    viol = edge_margin - d
                if viol > blade_out:
                    blade_out = viol
                if viol > 0.5:
                    step_out = True
        if step_out:
            nout += 1
        # ---- arm links: not over pillars / roof / beyond body sides
        for s in range(ns):
            if body_isblade[s]:
                continue
            ax = pts[i, body[s, 0], 0]; ay = pts[i, body[s, 0], 1]
            bx = pts[i, body[s, 1], 0]; by = pts[i, body[s, 1], 1]
            for q in range(nsamp):
                t = q / (nsamp - 1)
                x = ax + t * (bx - ax)
                y = ay + t * (by - ay)
                d = _bilinear(sdf_glass, u0, v0, h, x, y, big_out)
                if d != big_out and d >= 0:
                    continue  # over the glass: fine
                # cowl zone: below the bottom arc (extended flat beyond the corners)
                au = abs(x)
                if au < cowl_half_u:
                    cv = cyb - math.sqrt(Rb * Rb - au * au)
                else:
                    cv = cowl_corner_v
                above = y - cv
                side = au - half_car_width
                if above <= 0 and side <= 0:
                    continue
                pen = max(above, side)
                if d != big_out:
                    pen = min(pen, -d) if above > 0 and side <= 0 else pen
                if pen > link_out:
                    link_out = pen
        # ---- clearance between different wipers
        step_clear = 1e9
        for s1 in range(ns):
            for s2 in range(s1 + 1, ns):
                if body_wiper[s1] == body_wiper[s2]:
                    # same assembly: only a blade against the *other* wiper's blade/links
                    if body_owner[s1] == body_owner[s2]:
                        continue
                    if body_stack[s1] or body_stack[s2]:
                        continue
                    if not (body_isblade[s1] or body_isblade[s2]):
                        continue
                dd = _seg_seg(pts[i, body[s1, 0], 0], pts[i, body[s1, 0], 1],
                              pts[i, body[s1, 1], 0], pts[i, body[s1, 1], 1],
                              pts[i, body[s2, 0], 0], pts[i, body[s2, 0], 1],
                              pts[i, body[s2, 1], 0], pts[i, body[s2, 1], 1])
                dd -= body_rad[s1] + body_rad[s2]
                if dd < step_clear:
                    step_clear = dd
        if step_clear < min_clear:
            min_clear = step_clear
        if step_clear < 0:
            ncoll += 1
    # ---- park: every blade/arm sample that lies on the glass must sit inside the LOWER
    # frit band (the strip of height park_band along the bottom edge), like the factory
    # wipers.  Parking on the side or top frit is deliberately not accepted.
    i = park_index
    for s in range(ns):
        ax = pts[i, body[s, 0], 0]; ay = pts[i, body[s, 0], 1]
        bx = pts[i, body[s, 1], 0]; by = pts[i, body[s, 1], 1]
        for q in range(2 * nsamp):
            t = q / (2 * nsamp - 1)
            x = ax + t * (bx - ax)
            y = ay + t * (by - ay)
            dg = _bilinear(sdf_glass, u0, v0, h, x, y, big_out)
            if dg == big_out or dg < 0:
                continue                      # not over the glass (cowl side)
            d = _bilinear(sdf_dlo, u0, v0, h, x, y, big_out)
            viol = d + park_margin            # inside the see-through area
            w = Rb - math.sqrt(x * x + (y - cyb) * (y - cyb))   # height above the bottom edge
            viol2 = w - (park_band - park_margin)
            if park_any == 0 and viol2 > viol:        # park_any: any black band will do, sides and top included
                viol = viol2
            if viol > park_viol:
                park_viol = viol
    if park_viol < -1e8:
        park_viol = -park_band
    out = np.zeros(6)
    out[0] = blade_out
    out[1] = link_out
    out[2] = min_clear
    out[3] = park_viol
    out[4] = ncoll / N
    out[5] = nout / N
    return out


# ------------------------------------------------------------------------ evaluator
@dataclass
class EvalConfig:
    n_steps: int = 360
    clearance: float = 10.0        # required air gap between bodies of different wipers (mm)
    park_margin: float = 10.0      # body centre-line must be this far outside the DLO at park
    edge_margin: float = 12.0      # blade centre-line to glass edge
    min_trans_deg: float = 30.0    # minimum transmission angle in every dyad
    min_attack_deg: float = 0.0    # 0 = geometric sweep; >0 ignores near-lengthwise sliding
    half_car_width: float = 899.5
    nsamp: int = 9
    park_any: int = 0              # 0: parked parts must sit in the LOWER black band; 1: any black band (sides, top)


class Evaluator:
    def __init__(self, ws: Windshield | None = None, h: float = 4.0, cfg: EvalConfig | None = None):
        self.ws = ws or Windshield()
        self.cfg = cfg or EvalConfig()
        self.grid: Grid = self.ws.make_grid(h, pad=120.0)
        g = self.grid
        self._wg = (g.w * g.glass)
        self._wd = (g.w * g.dlo)
        self.phis = np.linspace(0, 2 * math.pi, self.cfg.n_steps, endpoint=False)
        self._zones = self._vision_zones()
        self._cowl_half_u = self.ws.p.bottom_corner_u * self.ws._scale
        self._cowl_corner_v = float(self.ws.bottom_edge_v(self._cowl_half_u))

    # FMVSS 104 vision areas A, B, C (Table IV, cars 1730 mm wide or more), built the way the
    # standard says: each area is bounded on the glass by four planes tangent to the 95th-percentile
    # driver eyellipse (SAE J941, 1965 type: 199 x 105 x 86 mm, tilted 6.4 deg nose-down, one
    # ellipse per eye 65 mm apart) at the tabulated left / right / up / down angles, and only glass
    # more than 25 mm inside the edge of the see-through area counts.
    # Honda does not publish the seating reference point, so the eyellipse centre is an assumption:
    # 370 mm left of the car centreline, 1050 mm behind and 170 mm above the bottom centre of the
    # glass.  With it the three areas measure 0.64 / 0.47 / 0.15 m2, inside the 0.60-0.68 /
    # 0.47-0.48 / 0.14-0.16 m2 that NHTSA compliance reports list for compact sedans
    # (research/08, section 3.1).
    EYE = (1050.0, -370.0, 170.0)
    EYELLIPSE = (199.0, 105.0, 86.0)       # axis lengths X, Y, Z in mm
    EYELLIPSE_TILT = 6.4                   # degrees, front end down (side view)
    EYE_SPACING = 65.0
    ZONES = {"A": (18.0, 56.0, 10.0, 5.0), "B": (14.0, 53.0, 5.0, 3.0), "C": (10.0, 15.0, 5.0, 1.0)}
    ZONE_MIN = {"A": 0.80, "B": 0.94, "C": 0.99}

    def _vision_zones(self):
        g = self.grid
        P = self.ws.to_3d(g.U, g.V)                          # X rearward, Y to the right, Z up
        xe, ye, ze = self.EYE
        dx, dy, dz = P[..., 0] - xe, P[..., 1] - ye, P[..., 2] - ze
        a, b, c = (0.5 * v for v in self.EYELLIPSE)
        t = math.radians(self.EYELLIPSE_TILT)
        half = 0.5 * self.EYE_SPACING

        def side(nx, nz):       # support distance of the tilted side-view ellipse along (nx, nz)
            return math.hypot(a * (nx * math.cos(t) + nz * math.sin(t)), c * (-nx * math.sin(t) + nz * math.cos(t)))

        def plan(nx, ny):       # support distance of one eye's plan-view ellipse along (nx, ny)
            return math.hypot(a * nx, b * ny)

        inner = (g.sdf_dlo >= 25.0) & (dx < 0)
        out = {}
        for k, (l, r, u, d) in self.ZONES.items():
            l, r, u, d = (math.radians(v) for v in (l, r, u, d))
            below_upper = math.sin(u) * dx + math.cos(u) * dz <= side(math.sin(u), math.cos(u))
            above_lower = math.sin(d) * dx - math.cos(d) * dz <= side(math.sin(d), -math.cos(d))
            right_of_left = math.sin(l) * dx - math.cos(l) * (dy + half) <= plan(math.sin(l), -math.cos(l))
            left_of_right = math.sin(r) * dx + math.cos(r) * (dy - half) <= plan(math.sin(r), math.cos(r))
            out[k] = inner & below_upper & above_lower & right_of_left & left_of_right
        return out

    def zone_areas_m2(self):
        g = self.grid
        return {k: float((g.w * zm).sum()) / 1e6 for k, zm in self._zones.items()}

    def solve(self, comp: Compiled, phis=None):
        return solve_points(comp.ops, comp.par, self.phis if phis is None else phis, comp.aux)

    def evaluate(self, mech, want_masks=False):
        comp = mech if isinstance(mech, Compiled) else compile_spec(mech.spec if hasattr(mech, "spec") else mech)
        cfg = self.cfg
        g = self.grid
        # put the park angle exactly on the sample grid
        phis = self.phis + comp.park_phi
        pts, ok, deficit, trans = solve_points(comp.ops, comp.par, phis, comp.aux)
        res = {"assembled": bool(ok.all()), "fail_frac": float(1 - ok.mean()),
               "deficit": float(deficit.max())}
        min_trans = float(np.degrees(np.arcsin(np.clip(trans.min(), 0, 1)))) if len(comp.dyads) else 90.0
        res["min_trans_deg"] = min_trans
        cov = sweep_raster(pts, comp.blades, g.nv, g.nu, g.u0, g.v0, g.h,
                           math.sin(math.radians(cfg.min_attack_deg)))
        union = cov.any(axis=0)
        res["cov_glass"] = float((self._wg * union).sum() / g.glass_area)
        res["cov_dlo"] = float((self._wd * union).sum() / g.dlo_area)
        res["per_blade_dlo"] = [float((self._wd * cov[b]).sum() / g.dlo_area) for b in range(cov.shape[0])]
        for zk, zm in self._zones.items():
            tot = float((g.w * zm).sum())
            res["zone_" + zk] = float((g.w * zm * union).sum() / tot) if tot > 0 else 1.0
        left = g.U < 0                      # driver's half of the glass (left-hand drive)
        res["cov_dlo_driver_half"] = float((self._wd * union * left).sum() / (self._wd * left).sum())
        res["cov_dlo_passenger_half"] = float((self._wd * union * ~left).sum() / (self._wd * ~left).sum())
        res["overlap_dlo"] = float(sum(res["per_blade_dlo"]) - res["cov_dlo"])
        c = constraint_scan(pts, comp.blades, comp.body, comp.body_wiper, comp.body_rad,
                            comp.body_isblade, comp.body_owner, comp.body_stack, g.sdf_glass, g.sdf_dlo, g.u0, g.v0, g.h,
                            cfg.edge_margin, self.ws._cyb, self.ws._Rb,
                            self._cowl_half_u, self._cowl_corner_v, cfg.half_car_width,
                            0, cfg.park_margin, cfg.nsamp, self.ws.p.frit_bottom, cfg.park_any)
        res["blade_out_mm"] = float(c[0])
        res["link_out_mm"] = float(c[1])
        res["min_clear_mm"] = float(c[2])
        res["park_viol_mm"] = float(c[3])
        res["collide_frac"] = float(c[4])
        res["blade_out_frac"] = float(c[5])
        # blade length sanity (should be constant = rigid)
        bl = []
        for b in range(comp.blades.shape[0]):
            d = pts[:, comp.blades[b, 1]] - pts[:, comp.blades[b, 0]]
            bl.append(float(np.hypot(d[:, 0], d[:, 1]).mean()))
        res["blade_len"] = bl
        # kinematic load indicators: path length of blade midpoints per cycle
        travel = []
        for b in range(comp.blades.shape[0]):
            mid = 0.5 * (pts[:, comp.blades[b, 0]] + pts[:, comp.blades[b, 1]])
            dm = np.diff(np.vstack([mid, mid[:1]]), axis=0)
            travel.append(float(np.hypot(dm[:, 0], dm[:, 1]).sum()))
        res["mid_travel_mm"] = travel
        tips = []
        for b in range(comp.blades.shape[0]):
            best = 0.0
            for e in (0, 1):
                p = pts[:, comp.blades[b, e]]
                dp = np.diff(np.vstack([p, p[:1]]), axis=0)
                best = max(best, float(np.hypot(dp[:, 0], dp[:, 1]).max()))
            tips.append(best / (2 * math.pi / cfg.n_steps))   # mm per radian of crank
        res["max_tip_speed_mm_per_rad"] = tips
        res["feasible"] = bool(
            res["assembled"] and res["blade_out_mm"] <= 0.5 and res["link_out_mm"] <= 0.5
            and res["min_clear_mm"] >= cfg.clearance and res["park_viol_mm"] <= 0.0
            and min_trans >= cfg.min_trans_deg)
        if want_masks:
            res["_cov"] = cov
            res["_pts"] = pts
            res["_phis"] = phis
        return res

    def penalty(self, res):
        """Smooth-ish scalar penalty (0 when feasible), in 'coverage fraction' units."""
        cfg = self.cfg
        p = 0.0
        if not res["assembled"]:
            p += 2.0 + res["fail_frac"] + 0.002 * res["deficit"]
        p += 0.004 * max(0.0, res["blade_out_mm"] - 0.5) + 0.5 * res["blade_out_frac"]
        p += 0.03 * max(0.0, res["link_out_mm"] - 0.25)
        p += 0.006 * max(0.0, cfg.clearance - res["min_clear_mm"]) + 1.0 * res["collide_frac"]
        p += 0.006 * max(0.0, res["park_viol_mm"])
        p += 0.01 * max(0.0, cfg.min_trans_deg - res["min_trans_deg"])
        return p

    def score(self, res, primary="cov_dlo", w_glass=0.25):
        """Higher is better."""
        return res[primary] + w_glass * res["cov_glass"] - self.penalty(res)
