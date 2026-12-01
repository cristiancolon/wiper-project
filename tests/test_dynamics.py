"""Checks of the force model (wipersim/dynamics.py) against closed-form results and against
independent calculations.

Run:  python -m pytest -q tests      (or simply: python tests/test_dynamics.py)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from wipersim.dynamics import Model, Physics, ddphi, mu_constant
from wipersim.linkage import Mechanism
from wipersim.designs import add_rocker_drive


def _design(name):
    return json.load(open(os.path.join(HERE, "results", "designs", f"{name}.json")))["spec"]


def _crank_only(r=80.0):
    m = Mechanism("crank")
    m.ground("M", 0.0, 0.0)
    m.crank("C", "M", r, phase_deg=0.0)
    m.drive(("M", "C"))
    m.set_park(0.0)
    return m.spec


def _four_bar():
    m = Mechanism("four-bar")
    m.ground("M", -300.0, -150.0)
    G = m.ground("G", 0.0, 0.0)
    K, pin, info = add_rocker_drive(m, "1", "M", G, 20.0, 110.0, 70.0, None)
    off = info["lever_off"]
    a = math.radians(-off)
    T = m.rigid("T", G, K, 500 * math.cos(a), 500 * math.sin(a))
    m.drive(("M", pin), (pin, K), (K, G))
    m.wiper("arm", (G, T), [], blade_len=500.0)
    m.set_park(0.0)
    return m.spec


def test_crank_in_gravity():
    # a uniform crank turning at constant speed in a vertical plane: torque = m g (r/2) cos(angle),
    # bearing force = m (a_cm - g)
    ph = Physics(friction="none", rake_deg=90.0, crank_kg=0.4, joint_kg=0.0, arm_head_kg=0.0, pin_mu=0.0)
    mod = Model(_crank_only(), ph).kinematics(720)
    w = 3.0
    res = mod.inverse_dynamics(w)
    a = mod.phis + mod.comp.park_phi
    expect = 0.4 * 9.81 * 0.04 * np.cos(a)
    assert np.abs(res["tau"] - expect).max() < 1e-9
    jM = [j for j, (p, bs) in enumerate(mod.joints) if p == "M"][0]
    F = res["joint_force"][(jM, mod.motor)]
    cm = 0.04 * np.stack([np.cos(a), np.sin(a)], 1)
    expectF = 0.4 * (-w * w * cm) - 0.4 * np.array([0.0, -9.81])
    assert np.abs(F - expectF).max() < 1e-9


def test_blade_spinning_about_its_middle():
    # a blade of length L turning about its own middle with constant friction mu and load q per metre:
    # friction torque = mu q L^2 / 4, net friction force zero
    m = Mechanism("spin")
    m.ground("M", 0.0, 0.0)
    m.crank("C", "M", 100.0, phase_deg=0.0)
    m.rigid("A", "M", "C", -300.0, 0.0)
    m.rigid("B", "M", "C", 300.0, 0.0)
    m.drive(("M", "C"))
    m.wiper("blade", ("A", "B"), [], blade_len=600.0)
    m.set_park(0.0)
    ph = Physics(friction=mu_constant(0.8), gravity=False, arm_force_per_m=15.0, blade_force_N={}, blade_samples=400, crank_kg=0.0, joint_kg=0.0,
                 blade_kg_per_m=0.0, arm_head_kg=0.0, pin_mu=0.0)
    mod = Model(m.spec, ph).kinematics(360)
    res = mod.inverse_dynamics(2.0)
    expect = 0.8 * 15.0 * 0.6 ** 2 / 4
    assert abs(res["tau"].mean() - expect) < 1e-4 * expect
    jM = [j for j, (p, bs) in enumerate(mod.joints) if p == "M"][0]
    assert np.abs(res["joint_force"][(jM, mod.motor)]).max() < 1e-9


def test_torque_two_ways_on_every_design():
    # Newton-Euler of every body and the energy balance give the same motor torque
    for name in ("stock", "sixbar", "tenbar", "cam"):
        mod = Model(_design(name), Physics(friction="dry", vehicle_speed=30.0)).kinematics(720)
        for w, alpha in ((4.7, 0.0), (7.3, 0.0), (5.0, 12.0)):
            res = mod.inverse_dynamics(w, alpha=alpha)
            assert res["resid"].max() < 1e-8, name
            scale = np.abs(res["tau"]).max()
            assert np.abs(res["tau"] - res["tau_energy"]).max() < 1e-8 * max(scale, 1.0), name


def test_simulated_motor_torque_matches_the_force_model():
    # the time integration with a motor and the Newton-Euler model, fed the simulated speed profile,
    # give the same output torque; and both obey the energy balance at varying speed
    from wipersim.dynamics import Motor, simulate, speed_profile
    mod = Model(_design("tenbar"), Physics(friction="dry", pin_mu=0.0)).kinematics(1440)
    sim = simulate(mod, Motor(no_load_cpm=70, stall_Nm=25.0), cycles=3)
    w, a = speed_profile(mod, sim)
    res = mod.inverse_dynamics(w, alpha=a)
    o = np.argsort(sim["phi_last"])
    ts = np.interp(mod.phis, sim["phi_last"][o], sim["tau_last"][o], period=2 * np.pi)
    assert np.abs(ts - res["tau"]).max() < 0.01 * np.abs(res["tau"]).max()
    assert np.abs(res["tau"] - res["tau_energy"]).max() < 1e-8 * np.abs(res["tau"]).max()


def test_motor_speed_under_a_constant_load():
    # a constant friction torque T on a motor with no-load speed w0 and stall torque Ts runs at
    # w0 (1 - T / Ts) once it settles (straight torque-speed line)
    from wipersim.dynamics import Motor, simulate
    m = Mechanism("spin")
    m.ground("M", 0.0, 0.0)
    m.crank("C", "M", 100.0, phase_deg=0.0)
    m.rigid("A", "M", "C", -300.0, 0.0)
    m.rigid("B", "M", "C", 300.0, 0.0)
    m.drive(("M", "C"))
    m.wiper("blade", ("A", "B"), [], blade_len=600.0)
    m.set_park(0.0)
    ph = Physics(friction=mu_constant(0.8), gravity=False, arm_force_per_m=15.0, blade_force_N={}, blade_samples=200, pin_mu=0.0)
    mod = Model(m.spec, ph).kinematics(360)
    T = 0.8 * 15.0 * 0.6 ** 2 / 4
    mot = Motor(no_load_cpm=60.0, stall_Nm=10.0)
    sim = simulate(mod, mot, cycles=6)
    w0 = 2 * math.pi
    assert abs(sim["cpm"] / 60.0 * 2 * math.pi - w0 * (1 - T / 10.0)) < 0.005 * w0


def test_rod_force_from_the_energy_of_the_arm():
    # the force in the drive rod of a four-bar, from Newton-Euler, equals the one found from the
    # power balance of the rocker alone: F_rod . v_K = d(KE_rocker)/dt - power of loads on the rocker
    mod = Model(_four_bar(), Physics(friction="wet")).kinematics(1440)
    w = 6.0
    res = mod.inverse_dynamics(w)
    arm = [b for b in range(1, len(mod.bodies)) if "T" in mod.bodies[b]][0]
    jK = [j for j, (p, bs) in enumerate(mod.joints) if p == "K1"][0]
    FK = res["joint_force"][(jK, arm)]
    vK = mod.X1[:, mod.idx["K1"]] * w
    c1, t1 = mod.cm[arm, 1], mod.th[arm, 1]
    KE = 0.5 * w * w * (mod.mass[arm] * (c1 ** 2).sum(1) + mod.I[arm] * t1 ** 2)
    Fe, Me, Q, lo = mod.loads(w)
    P = (Fe[arm] * c1 * w).sum(1) + Me[arm] * t1 * w
    lhs = (FK * vK).sum(1)
    rhs = ddphi(KE, 1) * w - P
    assert np.abs(lhs - rhs).max() < 1e-3 * np.abs(rhs).max()


def test_ground_reactions_balance_the_mechanism():
    # sum of ground reactions + external loads = rate of change of the total momentum
    mod = Model(_design("tenbar"), Physics(friction="wet")).kinematics(720)
    w = 5.0
    res = mod.inverse_dynamics(w)
    Fe, Me, Q, lo = mod.loads(w)
    tot = np.zeros((mod.n, 2))
    for j, (p, bs) in enumerate(mod.joints):
        if 0 in bs:
            for b in bs:
                if b != 0:
                    tot += res["joint_force"][(j, b)]
    ma = sum(mod.mass[b] * mod.cm[b, 2] * w * w for b in range(1, len(mod.bodies)))
    ext = Fe[1:].sum(0)
    assert np.abs(tot + ext - ma).max() < 1e-8 * max(1.0, np.abs(ma).max())


def test_converges_with_time_steps():
    peaks = []
    for n in (720, 1440, 2880):
        mod = Model(_design("cam"), Physics(friction="dry")).kinematics(n)
        res = mod.inverse_dynamics(2 * math.pi * 70 / 60)
        peaks.append(np.abs(res["tau"]).max())
    assert abs(peaks[1] - peaks[2]) < 0.005 * peaks[2] and abs(peaks[0] - peaks[2]) < 0.02 * peaks[2]


def test_pin_friction_is_the_power_lost_in_the_joints():
    # the extra motor torque from joint friction equals the sum over joints of mu r |F| |relative rotation rate|,
    # and switching it off returns the frictionless torque
    mod = Model(_design("sixbar"), Physics(friction="wet", pin_mu=0.2, pin_radius=0.004)).kinematics(720)
    w = 5.0
    r1 = mod.inverse_dynamics(w)
    r0 = mod.inverse_dynamics(w, Physics(friction="wet", pin_mu=0.0))
    assert np.abs((r1["tau"] - r0["tau"]) - r1["tau_pin"]).max() < 1e-9
    assert (r1["tau_pin"] >= 0).all() and r1["tau_pin"].mean() > 0


def test_frozen_blade_takes_the_stall_torque():
    from wipersim.dynamics import blocked_blade
    mod = Model(_design("cam")).kinematics(720)
    for b in (0, 1):
        r = blocked_blade(mod, 30.0, b)
        u = r["used"]
        assert u.sum() > 100 and np.abs(r["tau"][u] - 30.0).max() < 1e-6


def test_bodies_are_rigid():
    for name in ("stock", "plain", "sixbar", "tenbar_tol", "tenbar", "tenbar_max", "cam_slow", "cam"):
        mod = Model(_design(name)).kinematics(360)
        assert mod.rigidity_error < 1e-9, name


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
