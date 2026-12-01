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


def test_cam_pressure_angle_of_an_eccentric_disc():
    # a round disc mounted off-centre with a roller rocker is a four-bar in disguise (crank = the
    # eccentricity, coupler = disc radius + roller radius), so the pressure angle must equal
    # 90 deg minus that four-bar's transmission angle
    from wipersim import cam as C
    n = 720
    phis = np.linspace(0, 2 * np.pi, n, endpoint=False)
    M = np.array([0.0, 0.0]); P = np.array([150.0, 20.0]); ecc, L, rho = 25.0, 120.0, 90.0
    Cc = ecc * C._u(phis)
    d = P - Cc; D = np.hypot(d[:, 0], d[:, 1])
    ca = (L * L + D * D - rho * rho) / (2 * L * D); sa = np.sqrt(1 - ca ** 2)
    e = d / D[:, None]
    R = Cc + L * (ca[:, None] * e + sa[:, None] * C._perp(e))
    psi = np.unwrap(np.arctan2(R[:, 1] - P[1], R[:, 0] - P[0]))
    q, R2 = C.pitch_curve(M, P, rho, 0.0, psi, phis, 1.0)
    cm = C.cam_metrics(q, R2, P, phis, 1.0)
    u, v = Cc - R, P - R
    mu = np.arccos((u * v).sum(1) / (np.hypot(*u.T) * np.hypot(*v.T)))
    assert np.abs(cm["alpha"] - np.abs(np.pi / 2 - mu)).max() < 1e-6
    assert abs(cm["rho"].mean() - L) < 1e-6 and cm["star"]          # the pitch curve is a circle of radius L


def test_cut_cam_returns_the_design_motion_and_reacts_to_errors():
    # the as-built follower solve must give back the design motion when nothing is off, and must move
    # by about (profile error) / (roller arm x cos pressure angle) when the groove is cut oversize
    import json
    from wipersim import cam as C
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d = json.load(open(os.path.join(here, "results", "designs", "cam.json")))
    fam = getattr(families, d["family"])(**d["kw"])
    x = np.array(d["x"], float)
    des = fam.design(x, n=720)
    prof = C.CamProfile(des["q"], des["dir"])
    rho_i, delta = x[-2], math.radians(x[-1])
    psi, err = prof.follower(des["phis"], des["psi"], des["M"], des["Pf"], rho_i, delta)
    assert err < 1e-6 and np.abs(psi - des["psi"]).max() < 1e-6
    psi2, err2 = prof.follower(des["phis"], des["psi"], des["M"], des["Pf"], rho_i, delta, offset=0.1)
    cm = C.cam_metrics(des["q"], des["R"], des["Pf"], des["phis"], des["dir"])
    expect = 0.1 / (rho_i * np.cos(cm["alpha"]))
    assert err2 < 1e-6 and np.abs(np.abs(psi2 - des["psi"]) - expect).max() < 0.05 * expect.max()
    # and the mechanism built from the uncut design equals the as-built mechanism with zero errors
    ev = Evaluator(WS, h=6.0, cfg=EvalConfig(n_steps=240))
    names, kinds = fam.tol_spec()
    r0 = ev.evaluate(fam.build(x)); r1 = ev.evaluate(fam.build_asbuilt(x, np.r_[x, np.zeros(len(names) - len(x))]))
    assert abs(r0["cov_dlo"] - r1["cov_dlo"]) < 2e-3 and abs(r0["min_clear_mm"] - r1["min_clear_mm"]) < 0.3


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
