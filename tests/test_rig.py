"""Sanity checks of the test rig against closed-form results.

Run:  python -m pytest -q tests      (or simply: python tests/test_rig.py)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from wipersim.windshield import Windshield
from wipersim.evaluate import Evaluator, EvalConfig, sweep_raster, _seg_seg
from wipersim.linkage import Mechanism, compile_spec, solve_points
from wipersim import families
from wipersim.designs import tandem_simple, add_rocker_drive

WS = Windshield()
families.set_windshield(WS)


def test_windshield_matches_catalogue_size():
    s = WS.summary()
    assert abs(s["developed_width_mm"] - 1466.9) < 0.5          # NAGS block width
    assert abs(s["centreline_height_mm"] - 952.5) < 1e-6        # NAGS block height
    assert 1.15 < s["glass_area_m2"] < 1.35
    assert s["max_chart_shear"] < 0.01                           # chart is isometric to < 1 %


def test_chart_lengths_match_3d():
    # a 650 mm chart segment anywhere on the glass must be 650 mm long in 3-D to within 1 %
    rng = np.random.default_rng(1)
    for _ in range(50):
        c = np.array([rng.uniform(-450, 450), rng.uniform(350, 700)])
        a = rng.uniform(0, math.pi)
        t = np.linspace(-325, 325, 400)
        P = WS.to_3d(c[0] + t * math.cos(a), c[1] + t * math.sin(a))
        L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
        assert abs(L - 650) / 650 < 0.01


def test_swept_area_of_a_rotating_blade():
    # blade from r = 200 to r = 650 rotating 90 deg about the origin: area = pi/4 (650^2 - 200^2)
    N = 721
    th = np.linspace(0, math.pi / 2, N)
    pts = np.zeros((2 * N - 2, 2, 2))
    path = np.concatenate([th, th[-2:0:-1]])            # out and back (closed cycle)
    pts[:, 0, 0] = 200 * np.cos(path); pts[:, 0, 1] = 200 * np.sin(path)
    pts[:, 1, 0] = 650 * np.cos(path); pts[:, 1, 1] = 650 * np.sin(path)
    h = 1.0
    cov = sweep_raster(pts, np.array([[0, 1]]), 700, 700, -10.0, -10.0, h, 0.0)
    area = cov[0].sum() * h * h
    exact = math.pi / 4 * (650 ** 2 - 200 ** 2)
    assert abs(area - exact) / exact < 0.003


def test_segment_distance():
    assert _seg_seg(0, 0, 10, 0, 5, -5, 5, 5) == 0.0                      # crossing
    assert abs(_seg_seg(0, 0, 10, 0, 0, 3, 10, 3) - 3.0) < 1e-12          # parallel
    assert abs(_seg_seg(0, 0, 10, 0, 13, 4, 20, 4) - 5.0) < 1e-12         # endpoint to endpoint


def test_crank_rocker_reaches_requested_angles():
    m = Mechanism("t")
    m.ground("M", -300, -200)
    G = m.ground("G", 0, 0)
    K, pin, info = add_rocker_drive(m, "x", "M", G, 12.0, 104.0, 70.0, None)
    off = info["lever_off"]
    comp = compile_spec(m.spec)
    phis = np.linspace(0, 2 * math.pi, 7200, endpoint=False)
    pts, ok, deficit, trans = solve_points(comp.ops, comp.par, phis, comp.aux)
    assert ok.all()
    k = comp.names.index(K)
    ang = np.degrees(np.unwrap(np.arctan2(pts[:, k, 1], pts[:, k, 0]))) - off
    ang = (ang + 180) % 360 - 180
    assert abs(ang.min() - 12.0) < 0.05 and abs(ang.max() - 104.0) < 0.05
    assert abs(ang[0] - 12.0) < 0.05                                      # park at motor angle 0
    # the crank turns one way only: the lever must come back to the same place after 360 deg
    assert np.allclose(pts[0], solve_points(comp.ops, comp.par, np.array([2 * math.pi]), comp.aux)[0][0])


def test_collision_is_detected():
    # two arms on pivots 300 mm apart sweeping towards each other in anti-phase must collide
    ev = Evaluator(WS, h=8.0, cfg=EvalConfig(n_steps=180))
    fam = families.SimpleArms()
    x = np.array([-150, 30, 400, 10, 150, 0, 150, 30, 400, 170, -150, 0, 0.0])
    r = ev.evaluate(fam.build(x))
    assert r["min_clear_mm"] < 0 and not r["feasible"]


def test_blades_are_rigid_and_stock_length():
    ev = Evaluator(WS, h=8.0, cfg=EvalConfig(n_steps=180))
    p = dict(motor=(-560, -80),
             D=dict(pivot=families.pivot_xy(-450, 35), arm=490, th_park=6, th_end=100, lever=60),
             P=dict(pivot=families.pivot_xy(-35, 35), arm=480, th_park=16, th_end=104, lever=60))
    r = ev.evaluate(tandem_simple(p))
    assert abs(r["blade_len"][0] - 650.0) < 1e-6 and abs(r["blade_len"][1] - 450.0) < 1e-6


def test_coverage_converges_with_resolution():
    p = dict(motor=(-560, -80),
             D=dict(pivot=families.pivot_xy(-450, 35), arm=490, th_park=6, th_end=100, lever=60),
             P=dict(pivot=families.pivot_xy(-35, 35), arm=480, th_park=16, th_end=104, lever=60))
    m = tandem_simple(p)
    c = [Evaluator(WS, h=h, cfg=EvalConfig(n_steps=n)).evaluate(m)["cov_dlo"] for h, n in ((8, 180), (4, 360), (2, 1440))]
    assert abs(c[1] - c[2]) < 0.004 and abs(c[0] - c[2]) < 0.012


def test_legal_areas_have_production_size_and_nest():
    # areas A, B, C built from eyellipse tangents should be the size NHTSA compliance reports list
    # for compact sedans (A 0.60-0.68, B 0.47-0.48, C 0.14-0.16 m2; research/08 section 3.1) and nest
    ev = Evaluator(WS, h=4.0, cfg=EvalConfig(n_steps=8))
    a = ev.zone_areas_m2()
    assert 0.58 < a["A"] < 0.70 and 0.44 < a["B"] < 0.50 and 0.13 < a["C"] < 0.17
    z = ev._zones
    assert not (z["C"] & ~z["B"]).any() and not (z["B"] & ~z["A"]).any()
    assert not (z["A"] & ~ev.grid.dlo).any()


def test_tolerance_sensitivity_of_a_plain_arm():
    # a plain arm of radius R moved by 0.2 deg at its pivot shifts the far blade end by about R * 0.2 deg
    from wipersim.robust import sensitivity, tolerance_vector
    fam = families.SimpleArmsFactory()
    x = fam.nominal
    tol = np.zeros(len(x)); tol[fam.names.index("D_th_park")] = 0.2
    rss, lin, per = sensitivity(fam, x, tol=tol, n=90)
    far = x[fam.names.index("D_arm")] + 325.0
    assert abs(rss - far * math.radians(0.2)) < 0.25 * far * math.radians(0.2)
    full, _, _ = sensitivity(fam, x, n=90)
    assert rss < full < 12.0


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
