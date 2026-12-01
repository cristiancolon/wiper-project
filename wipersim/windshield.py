"""Parametric model of the 2016 Honda Civic sedan (FC) windshield.

The glass is modelled as a *translational surface*

    P(u, v) = O + y(u) * s_hat + T(v) * t_hat - (d(u) + dl(v)) * n_hat

where ``u`` is arc length across the car (cross-car profile, driver side u < 0
for a left-hand-drive car seen from the driver's seat) and ``v`` is arc length
up the glass along the centreline.  Because both parameters are arc lengths
and the two profile curves are almost orthogonal everywhere, the (u, v) chart
is a quasi-isometric flattening of the glass: lengths, angles and areas in the
chart agree with the 3-D surface to well under 1 % (see ``chart_distortion``).
All wiper kinematics are therefore done in the flat (u, v) chart, and results
are mapped back to 3-D for area weighting and visualisation.

Dimension sources (see research/06_windshield_geometry_reconstruction.md):
  * NAGS FW04260 block size 37.50 x 57.75 in  -> centreline height 952.5 mm,
    developed width 1466.9 mm.
  * the-blueprints.com 2016 Civic sedan 4-view (5.82 mm/px) -> outline shape:
    plan-view cowl and header arcs, pillar taper, rake, frit band widths.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field, asdict

import numpy as np
from shapely.geometry import Polygon, Point, box
from shapely import contains_xy
from shapely.ops import unary_union


@dataclass
class WindshieldParams:
    # ---- flattened outline (chart mm); origin = glass bottom centre -------
    height_center: float = 952.5       # NAGS block height (centreline arc length)
    width_max: float = 1466.9          # NAGS block width (developed, widest point)
    bottom_corner_u: float = 745.0     # sharp (un-filleted) bottom corner, half width
    bottom_corner_v: float = 194.0     # ... and its height above the bottom centre
    top_corner_u: float = 591.0        # sharp top corner half width
    top_corner_v: float = 1023.0       # top corners sit higher than the top centre
    bottom_fillet: float = 120.0       # lower corner radius
    top_fillet: float = 45.0           # upper corner radius
    # ---- black ceramic frit band / daylight opening (DLO) -----------------
    frit_bottom: float = 115.0
    frit_side: float = 30.0
    frit_top: float = 40.0
    dlo_fillet: float = 40.0
    patch_top_w: float = 360.0         # mirror / "third visor" dot-matrix patch
    patch_bot_w: float = 260.0
    patch_h: float = 125.0
    stem_w: float = 80.0
    stem_h: float = 85.0
    # ---- 3-D shape ----------------------------------------------------------
    rake_deg: float = 26.0             # centreline angle from horizontal
    cross_R0: float = 3800.0           # cross-car radius at the centreline
    cross_sag_at_edge: float = 85.0    # depth of bow at the bottom corner half width
    long_R: float = 15000.0            # longitudinal crown radius
    # ---- wiper clearances -----------------------------------------------------
    blade_edge_margin: float = 12.0    # blade centreline to glass edge


def _arc_through(xc_half: float, y_mid: float, y_end: float):
    """Circle through (0, y_mid) and (+-xc_half, y_end). Returns (cy, R, sign)."""
    s = y_end - y_mid                   # signed sagitta
    R = (xc_half ** 2 + s ** 2) / (2 * abs(s))
    cy = y_mid + math.copysign(R, s)
    return cy, R


class Windshield:
    def __init__(self, params: WindshieldParams | None = None):
        self.p = params or WindshieldParams()
        self._build_outline()
        self._build_profiles()

    # ------------------------------------------------------------------ outline
    def bottom_edge_v(self, u):
        """v of the (un-filleted) bottom arc at lateral position u."""
        u = np.asarray(u, dtype=float)
        uu = np.clip(np.abs(u), 0, self._Rb * 0.999)
        return self._cyb - np.sqrt(self._Rb ** 2 - uu ** 2)

    def top_edge_v(self, u):
        u = np.asarray(u, dtype=float)
        uu = np.clip(np.abs(u), 0, self._Rt * 0.999)
        return self._cyt - np.sqrt(self._Rt ** 2 - uu ** 2)

    def _sharp_polygon(self, bcu, bcv, tcu, tcv, v0, v1, n=200):
        """Outline with circular bottom/top arcs and straight sides."""
        cyb, Rb = _arc_through(bcu, v0, bcv)
        cyt, Rt = _arc_through(tcu, v1, tcv)
        ub = np.linspace(-bcu, bcu, n)
        vb = cyb - np.sqrt(Rb ** 2 - ub ** 2)
        ut = np.linspace(tcu, -tcu, n)
        vt = cyt - np.sqrt(Rt ** 2 - ut ** 2)
        pts = np.concatenate([np.c_[ub, vb], np.c_[ut, vt]])
        return Polygon(pts), (cyb, Rb, cyt, Rt)

    def _build_outline(self):
        p = self.p
        # scale lateral dims so that the filleted outline hits the NAGS width
        scale = 1.0
        for _ in range(6):
            sharp, arcs = self._sharp_polygon(p.bottom_corner_u * scale, p.bottom_corner_v,
                                              p.top_corner_u * scale, p.top_corner_v,
                                              0.0, p.height_center)
            lo = sharp.buffer(-p.bottom_fillet, resolution=32).buffer(p.bottom_fillet, resolution=32)
            hi = sharp.buffer(-p.top_fillet, resolution=32).buffer(p.top_fillet, resolution=32)
            vmid = 0.5 * (p.bottom_corner_v + p.top_corner_v)
            glass = unary_union([lo, hi.intersection(box(-2000, vmid, 2000, 3000))])
            w = glass.bounds[2] - glass.bounds[0]
            scale *= p.width_max / w
        self._scale = scale
        self._cyb, self._Rb, self._cyt, self._Rt = arcs
        self.sharp = sharp
        self.glass = glass.simplify(0.05)
        # ---- daylight opening ------------------------------------------------
        bcu, tcu = p.bottom_corner_u * scale, p.top_corner_u * scale
        inner = self.glass.buffer(-p.frit_side, resolution=32)
        # everything more than frit_bottom above the bottom arc / frit_top below top arc
        n = 400
        uu = np.linspace(-1000, 1000, n)
        Rb2 = self._Rb - p.frit_bottom           # concentric offset of bottom arc (inward)
        vb = self._cyb - np.sqrt(np.clip(Rb2 ** 2 - uu ** 2, 0, None))
        vb = np.where(np.abs(uu) < Rb2, vb, self._cyb)
        Rt2 = self._Rt + p.frit_top              # top arc centre is above -> inward offset grows R
        vt = self._cyt - np.sqrt(np.clip(Rt2 ** 2 - uu ** 2, 0, None))
        band = Polygon(np.concatenate([np.c_[uu, vb], np.c_[uu[::-1], vt[::-1]]]))
        dlo = inner.intersection(band.buffer(0))
        # mirror patch (dot matrix) hanging from the top frit
        vt0 = float(self.top_edge_v(0.0)) - p.frit_top
        patch = Polygon([(-p.patch_top_w / 2, vt0 + 60), (p.patch_top_w / 2, vt0 + 60),
                         (p.patch_bot_w / 2, vt0 - p.patch_h), (-p.patch_bot_w / 2, vt0 - p.patch_h)])
        stem = box(-p.stem_w / 2, vt0 - p.patch_h - p.stem_h, p.stem_w / 2, vt0 - p.patch_h + 1)
        dlo = dlo.difference(unary_union([patch, stem]).buffer(10, resolution=8).buffer(-10, resolution=8))
        dlo = dlo.buffer(-p.dlo_fillet, resolution=24).buffer(p.dlo_fillet, resolution=24)
        if dlo.geom_type != "Polygon":
            dlo = max(dlo.geoms, key=lambda g: g.area)
        self.dlo = dlo.simplify(0.05)
        self.glass_xy = np.asarray(self.glass.exterior.coords)
        self.dlo_xy = np.asarray(self.dlo.exterior.coords)
        self.bounds = self.glass.bounds

    # ----------------------------------------------------------------- profiles
    def _build_profiles(self):
        p = self.p
        S = p.bottom_corner_u * self._scale      # reference half width for curvature law
        self._S = S
        k0 = 1.0 / p.cross_R0

        def sag_for(a):
            s = np.linspace(0, S, 2001)
            alpha = k0 * (s + a * s ** 3 / (3 * S ** 2))
            d = np.trapezoid(np.sin(alpha), s)
            return d

        lo, hi = -0.9, 40.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if sag_for(mid) < p.cross_sag_at_edge:
                lo = mid
            else:
                hi = mid
        self._ka = 0.5 * (lo + hi)
        self._k0 = k0
        # tabulate cross profile on a generous range for extrapolation
        umax = 1100.0
        self._tab_s = np.linspace(0, umax, 2201)
        alpha = self.cross_slope(self._tab_s)
        ds = self._tab_s[1] - self._tab_s[0]
        self._tab_y = np.concatenate([[0], np.cumsum(0.5 * (np.cos(alpha[1:]) + np.cos(alpha[:-1])) * ds)])
        self._tab_d = np.concatenate([[0], np.cumsum(0.5 * (np.sin(alpha[1:]) + np.sin(alpha[:-1])) * ds)])
        self.v_mid = 0.5 * p.height_center

    def cross_slope(self, s):
        s = np.asarray(s, dtype=float)
        a = np.abs(s)
        return self._k0 * (a + self._ka * a ** 3 / (3 * self._S ** 2))

    def to_3d(self, u, v):
        """Map chart (u, v) -> vehicle coordinates (X rearward, Y right, Z up), mm.

        Origin: glass bottom centre.  Works for points slightly outside the glass.
        """
        p = self.p
        u = np.asarray(u, dtype=float)
        v = np.asarray(v, dtype=float)
        a = np.abs(u)
        y = np.sign(u) * np.interp(a, self._tab_s, self._tab_y)
        d = np.interp(a, self._tab_s, self._tab_d)
        beta = (v - self.v_mid) / p.long_R
        T = self.v_mid + p.long_R * np.sin(beta)
        dl = p.long_R * (1 - np.cos(beta))
        rho = math.radians(p.rake_deg)
        depth = d + dl
        X = T * math.cos(rho) + depth * math.sin(rho)
        Z = T * math.sin(rho) - depth * math.cos(rho)
        return np.stack([X, y, Z], axis=-1)

    def area_element(self, u, v):
        """sqrt(det g) of the chart metric (1 = isometric)."""
        alpha = self.cross_slope(u)
        beta = (np.asarray(v, dtype=float) - self.v_mid) / self.p.long_R
        F = np.sin(alpha) * np.sin(beta)
        return np.sqrt(1 - F ** 2)

    def chart_distortion(self):
        """Worst-case |F| (cos of the angle between chart axes minus 0) on the glass."""
        g = self.make_grid(8.0)
        alpha = self.cross_slope(g.U[g.glass])
        beta = (g.V[g.glass] - self.v_mid) / self.p.long_R
        F = np.abs(np.sin(alpha) * np.sin(beta))
        return float(F.max())

    # --------------------------------------------------------------------- grid
    def make_grid(self, h: float = 4.0, pad: float = 40.0):
        return Grid(self, h, pad)

    def summary(self):
        g = self.make_grid(2.0)
        P = self.to_3d(self.glass_xy[:, 0], self.glass_xy[:, 1])
        # depth of crown: distance of surface points from the plane through the outline
        return {
            "glass_area_m2": float((g.w * g.glass).sum() / 1e6),
            "dlo_area_m2": float((g.w * g.dlo).sum() / 1e6),
            "developed_width_mm": float(self.bounds[2] - self.bounds[0]),
            "developed_bbox_height_mm": float(self.bounds[3] - self.bounds[1]),
            "centreline_height_mm": float(self.p.height_center),
            "vehicle_bbox_mm": [float(P[:, i].max() - P[:, i].min()) for i in range(3)],
            "max_chart_shear": self.chart_distortion(),
        }

    def export(self):
        """JSON-serialisable description used by the browser viewer."""
        return {
            "params": asdict(self.p),
            "glass": np.round(self.glass_xy, 2).tolist(),
            "dlo": np.round(self.dlo_xy, 2).tolist(),
            "cross_tab": {"s": self._tab_s[::20].round(2).tolist(),
                          "y": self._tab_y[::20].round(3).tolist(),
                          "d": self._tab_d[::20].round(3).tolist()},
            "v_mid": self.v_mid,
            "bottom_arc": {"cy": self._cyb, "R": self._Rb},
            "top_arc": {"cy": self._cyt, "R": self._Rt},
        }


def _polyline_sdf(px, py, poly):
    """Unsigned distance from points to a closed polyline (vectorised, chunked)."""
    a = poly[:-1]
    b = poly[1:]
    ab = b - a
    L2 = (ab ** 2).sum(1)
    out = np.empty(px.shape, dtype=float)
    flat_x = px.ravel()
    flat_y = py.ravel()
    res = np.empty(flat_x.shape)
    ch = 4000
    for i in range(0, len(flat_x), ch):
        x = flat_x[i:i + ch, None]
        y = flat_y[i:i + ch, None]
        t = ((x - a[None, :, 0]) * ab[None, :, 0] + (y - a[None, :, 1]) * ab[None, :, 1]) / L2[None, :]
        t = np.clip(t, 0, 1)
        dx = x - (a[None, :, 0] + t * ab[None, :, 0])
        dy = y - (a[None, :, 1] + t * ab[None, :, 1])
        res[i:i + ch] = np.sqrt((dx ** 2 + dy ** 2).min(1))
    out[...] = res.reshape(px.shape)
    return out


class Grid:
    """Raster of the chart with masks, area weights and signed-distance fields."""

    def __init__(self, ws: Windshield, h: float, pad: float):
        self.ws = ws
        self.h = h
        x0, y0, x1, y1 = ws.bounds
        self.u0 = math.floor((x0 - pad) / h) * h
        self.v0 = math.floor((y0 - pad) / h) * h
        self.nu = int(math.ceil((x1 + pad - self.u0) / h))
        self.nv = int(math.ceil((y1 + pad - self.v0) / h))
        uc = self.u0 + (np.arange(self.nu) + 0.5) * h
        vc = self.v0 + (np.arange(self.nv) + 0.5) * h
        self.U, self.V = np.meshgrid(uc, vc)           # shape (nv, nu)
        self.glass = contains_xy(ws.glass, self.U, self.V)
        self.dlo = contains_xy(ws.dlo, self.U, self.V)
        self.w = ws.area_element(self.U, self.V) * h * h
        # signed distance (positive inside) to glass and DLO outlines
        dg = _polyline_sdf(self.U, self.V, ws.glass_xy)
        self.sdf_glass = np.where(self.glass, dg, -dg)
        dd = _polyline_sdf(self.U, self.V, ws.dlo_xy)
        self.sdf_dlo = np.where(self.dlo, dd, -dd)
        self.glass_area = float((self.w * self.glass).sum())
        self.dlo_area = float((self.w * self.dlo).sum())


if __name__ == "__main__":
    ws = Windshield()
    print(json.dumps(ws.summary(), indent=2))
