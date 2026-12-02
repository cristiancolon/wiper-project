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


def _upright_blade_on_side_band():
    # one plain arm whose blade stands in the left side band at the park angle and swings inwards
    m = Mechanism("side park")
    m.ground("M", 0.0, -600.0)
    P = WS.p
    cb = np.array([-P.bottom_corner_u * WS._scale, P.bottom_corner_v]); ct = np.array([-P.top_corner_u, P.top_corner_v])
    d = (ct - cb) / np.linalg.norm(ct - cb); nrm = np.array([d[1], -d[0]])
    lo = cb + 18.0 * nrm + 80.0 * d                    # blade centre line 18 mm inside the glass edge
    G = m.ground("G", float(lo[0] + 40.0), float(lo[1] - 500.0))
    th = math.degrees(math.atan2(lo[1] - (lo[1] - 500.0), lo[0] - (lo[0] + 40.0)))
    K, pin, info = add_rocker_drive(m, "D", "M", G, th, th - 30.0, 70.0, None)
    a = math.radians(-info["lever_off"]); r = math.hypot(40.0, 500.0)
    A = m.rigid("A", G, K, r * math.cos(a), r * math.sin(a))
    bl = math.atan2(d[1], d[0]) - math.radians(th) + a
    B = m.rigid("B", G, K, r * math.cos(a) + 600.0 * math.cos(bl), r * math.sin(a) + 600.0 * math.sin(bl))
    m.wiper("w", (A, B), [(G, A)], blade_len=600.0)
    m.set_park(0.0)
    return m


def test_side_band_parking_is_accepted_only_when_asked_for():
    m = _upright_blade_on_side_band()
    r0 = Evaluator(WS, h=6.0, cfg=EvalConfig(n_steps=120)).evaluate(m)
    r1 = Evaluator(WS, h=6.0, cfg=EvalConfig(n_steps=120, park_any=1)).evaluate(m)
    assert r0["park_viol_mm"] > 100.0            # stands far above the lower band: refused by the default rule
    assert -10.0 < r1["park_viol_mm"] <= 0.5     # 18 mm inside a 35 mm band: 7 mm of spare band with the 10 mm margin
    assert abs(r0["cov_dlo"] - r1["cov_dlo"]) < 1e-12


def test_drawing_level_errors_move_exactly_what_they_should():
    from wipersim.robust import spec_dims, spec_perturbed, as_built, sensitivity
    fam = families.TwinMast(sign=-1)
    x = np.array([-640.0, 700.0, -690.0, 650.0, 920.0, 900.0, 70.0, 93.0, -40.0, 90.0, -80.0, 80.0, -45.0, 700.0, 0.0, 900.0, 90.0, 0.0])
    spec = fam.build(x).spec
    dims = spec_dims(spec)
    n_ground = sum(1 for p in spec["points"].values() if p["type"] == "ground")
    n_crank = sum(1 for p in spec["points"].values() if p["type"] == "crank")
    n_dyad = sum(1 for p in spec["points"].values() if p["type"] == "dyad")
    n_rigid = sum(1 for p in spec["points"].values() if p["type"] == "rigid" and math.hypot(*p["xy"]) > 1e-9)
    assert len(dims) == 2 * (n_ground + n_crank + n_dyad + n_rigid)
    phis = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    def pts(sp):
        c = compile_spec(sp); return solve_points(c.ops, c.par, phis, c.aux)[0], c
    p0, c0 = pts(spec)
    p1, _ = pts(spec_perturbed(spec, dims, np.zeros(len(dims))).spec)
    assert np.abs(p0 - p1).max() == 0.0
    names = list(spec["points"])
    # a ground pivot moved 1 mm in x moves exactly 1 mm; nothing upstream of it moves
    i = next(k for k, dm in enumerate(dims) if dm[0] == "P2L" and dm[1] == "x")
    e = np.zeros(len(dims)); e[i] = 1.0
    p2, _ = pts(spec_perturbed(spec, dims, e).spec)
    j = names.index("P2L")
    assert np.allclose(p2[:, j] - p0[:, j], [1.0, 0.0])
    assert np.abs(p2[:, names.index("EL")] - p0[:, names.index("EL")]).max() == 0.0
    assert np.abs(p2[:, names.index("BL")] - p0[:, names.index("BL")]).max() > 0.5       # the blade does move
    assert np.abs(p2[:, names.index("BR")] - p0[:, names.index("BR")]).max() == 0.0      # the other half does not
    # a rigid point's radius and angle errors: 1 mm further out, then turned by 1 degree
    i = next(k for k, dm in enumerate(dims) if dm[0] == "EL" and dm[1] == "rad")
    e = np.zeros(len(dims)); e[i] = 1.0
    p3, _ = pts(spec_perturbed(spec, dims, e).spec)
    g = names.index("P1L"); k_ = names.index("EL")
    assert np.allclose(np.linalg.norm(p3[:, k_] - p3[:, g], axis=1), np.linalg.norm(p0[:, k_] - p0[:, g], axis=1) + 1.0)
    e = np.zeros(len(dims)); e[i + 1] = 1.0
    p4, _ = pts(spec_perturbed(spec, dims, e).spec)
    assert np.allclose(np.linalg.norm(p4[:, k_] - p0[:, k_], axis=1), 2 * 920.0 * math.sin(math.radians(0.5)), rtol=1e-6)
    # the sensitivity routine uses these dimensions for families marked spec_tolerance
    b, x0, nm, kinds = as_built(fam, x)
    assert len(x0) == len(dims) and set(kinds) == {"len", "ang"}
    rss, lin, per = sensitivity(fam, x, n=60)
    assert 0 < rss < lin


def test_toggle_drive_rests_at_the_pillar():
    # at the toggle the intermediate lever, the link and the arm lever joint are in line, so the
    # arm stands still to third order: 10 degrees of motor rotation either side move the blade far
    # less than the same 10 degrees move a blade on a plain crank-and-rod drive
    xt = np.array([-650.0, 800.0, -600.0, 700.0, 850.0, 800.0, 150.0, 86.0, -60.0, 60.0, -45.0, 700.0,
                   150.0, 40.0, -100.0, 150.0, 300.0, -80.0, 0.0, 120.0, 0.0, 900.0, 0.0])
    fam = families.TwinToggle(sign=-1)
    m = fam.build(xt)
    c = compile_spec(m.spec)
    names = list(m.spec["points"])
    ph = np.radians(np.array([-10.0, 0.0, 10.0, 90.0, 180.0, 270.0]))
    pts, ok, _, _ = solve_points(c.ops, c.par, ph, c.aux)
    assert ok.all()
    P = m.spec["points"]
    R, J, N = (pts[1, names.index(k)] for k in ("RL", "JL", "NL"))
    cr = (J - R)[0] * (N - J)[1] - (J - R)[1] * (N - J)[0]
    assert abs(cr) / (np.linalg.norm(J - R) * np.linalg.norm(N - J)) < 1e-9       # in line at the park angle
    e = names.index("EL")
    near = max(np.linalg.norm(pts[0, e] - pts[1, e]), np.linalg.norm(pts[2, e] - pts[1, e]))
    travel = max(np.linalg.norm(pts[k, e] - pts[1, e]) for k in (3, 4, 5))
    assert travel > 200.0 and near < 0.002 * travel            # a plain harmonic drive gives 0.0076 of the travel
    # with no timing offset both blades stand at mirrored park positions at the park angle and travel
    # between mirrored end positions (the two strokes are timed slightly differently in between, because
    # the same crank direction drives a left-handed and a right-handed rod lever)
    ph2 = np.radians(np.array([0.0, 40.0, 130.0, 200.0, 300.0]))
    a, _, _, _ = solve_points(c.ops, c.par, ph2, c.aux)
    full, _, _, _ = solve_points(c.ops, c.par, np.linspace(0, 2 * math.pi, 1440, endpoint=False), c.aux)
    for nm in ("A", "B"):
        l = full[:, names.index(nm + "L")] * np.array([-1.0, 1.0]); r = full[:, names.index(nm + "R")]
        assert np.allclose(l[0], r[0], atol=1e-6)
        far_l = l[np.argmax(np.linalg.norm(l - l[0], axis=1))]; far_r = r[np.argmax(np.linalg.norm(r - r[0], axis=1))]
        assert np.linalg.norm(far_l - far_r) < 0.5
    # with a timing offset the left blade is early and the right blade late by the same motor angle
    xl = xt.copy(); xl[22] = 30.0
    cl = compile_spec(fam.build(xl).spec)
    early, _, _, _ = solve_points(cl.ops, cl.par, ph2 - math.radians(30.0), cl.aux)
    late, _, _, _ = solve_points(cl.ops, cl.par, ph2 + math.radians(30.0), cl.aux)
    for nm in ("A", "B"):
        assert np.allclose(early[:, names.index(nm + "L")], a[:, names.index(nm + "L")], atol=1e-6)
        assert np.allclose(late[:, names.index(nm + "R")], a[:, names.index(nm + "R")], atol=1e-6)


def test_dwell_drive_holds_the_arm_still():
    # the coupler point C of the small four-bar runs along a near-circular arc over the rest window; the
    # C-N link is as long as the arc's radius and N sits at the arc's centre, so N, and with it the arm,
    # stays put while C runs along the arc
    import json
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "designs", "twin_still.json")))
    fam = families.TwinDwell(**d["kw"])
    x = np.array(d["x"])
    m = fam.build(x)
    c = compile_spec(m.spec)
    names = list(m.spec["points"])
    meta = m.spec["meta"]
    lo, hi = meta["rest_window_deg"]
    assert lo < 0.0 < hi and hi - lo == 140.0                  # the park angle lies inside the rest window
    ph = np.radians(np.linspace(lo, hi, 281))
    pts, ok, _, _ = solve_points(c.ops, c.par, ph, c.aux)
    assert ok.all()
    C, N, P1 = (pts[:, names.index(k)] for k in ("CL", "NL", "P1L"))
    R = meta["drive_L"]["link"]
    O, R_fit = fam.drive_geometry(x)[:2]
    assert abs(R - R_fit) < 1e-9
    assert np.abs(np.linalg.norm(C - O, axis=1) - R).max() < 0.002 * R           # C stays on the arc
    assert np.linalg.norm(N - O, axis=1).max() < 0.002 * R                       # N stays at its centre
    ang = np.degrees(np.arctan2(N[:, 1] - P1[:, 1], N[:, 0] - P1[:, 0]))
    assert np.ptp(ang) < 0.06                                                    # the arm turns about 0.05 degree in all
    full, ok, _, _ = solve_points(c.ops, c.par, np.linspace(0, 2 * math.pi, 720, endpoint=False), c.aux)
    assert ok.all()
    for nm in ("AL", "BL"):
        p = full[:, names.index(nm)]
        travel = np.linalg.norm(p - p[0], axis=1).max()
        rest = np.linalg.norm(pts[:, names.index(nm)] - p[0], axis=1).max()
        assert travel > 500.0 and rest < 1.0 and rest <= meta["dwell_mm"] + 0.05
    # the right half is the left half's mirror image, run backwards in time: right at -phi = mirror of left at phi
    k = np.arange(720)
    for nm in ("A", "B", "C", "N"):
        l = full[:, names.index(nm + "L")] * np.array([-1.0, 1.0])
        r = full[(-k) % 720, names.index(nm + "R")]
        assert np.allclose(l, r, atol=1e-6)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
