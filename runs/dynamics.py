"""Rough drive-torque estimate: what the motor must supply just to speed up and slow down the
moving parts, at constant motor speed.

Assumed masses (uniform bars): blades 0.385 kg per metre (0.25 kg for 650 mm, 0.17 kg for
450 mm), arm segments 0.6 kg/m, other links carried on the arm 0.4 kg/m.  Friction of the
rubber on the glass, wind load and the drive links below the cowl are left out.  The torque is
reactive (it averages to zero over a revolution), but a wiper motor drives through a worm gear
that does not give energy back, so the positive peaks are what the motor has to deliver.

usage: dynamics.py <design id> ...     writes results/dynamics.json
"""
import sys, json, math, numpy as np
from wipersim.linkage import compile_spec, solve_points
from wipersim import cam as C

N = 1440
phis = np.linspace(0, 2 * np.pi, N, endpoint=False)
try:
    out = json.load(open('results/dynamics.json'))
except Exception:
    out = {}
for did in sys.argv[1:]:
    d = json.load(open(f'results/designs/{did}.json'))
    comp = compile_spec(d['spec'])
    pts, ok, de, tr = solve_points(comp.ops, comp.par, phis + comp.park_phi, comp.aux)
    nm = {n: i for i, n in enumerate(comp.names)}
    J = np.zeros(N)
    def bar(a, b, per_m):
        A = pts[:, nm[a]] / 1000.0; B = pts[:, nm[b]] / 1000.0
        L = float(np.hypot(*(B - A).T).mean()); mass = per_m * L
        v = C.ddphi(0.5 * (A + B)); th = np.unwrap(np.arctan2(B[:, 1] - A[:, 1], B[:, 0] - A[:, 0]))
        return mass * (v ** 2).sum(1) + mass * L * L / 12.0 * C.ddphi(th) ** 2
    for w in d['spec']['wipers']:
        J += bar(w['blade'][0], w['blade'][1], 0.385)
        for s in w.get('body', []):
            J += bar(s[0], s[1], 0.6)
        for s in w.get('stack', []):
            J += bar(s[0], s[1], 0.4)
    dJ = C.ddphi(J)
    row = {'reflected_inertia_kgm2_min_max': [float(J.min()), float(J.max())]}
    for cpm in (20, 45, 70):
        w_ = cpm * 2 * math.pi / 60
        tq = 0.5 * w_ * w_ * dJ
        row[str(cpm)] = {'peak_torque_Nm': float(np.abs(tq).max()), 'peak_power_W': float((tq * w_).max()),
                         'mean_positive_power_W': float(np.maximum(tq * w_, 0).mean()),
                         'kinetic_energy_peak_J': float(0.5 * w_ * w_ * J.max())}
    out[did] = row
    print(did, 'J max %.3f kg m2' % J.max(), {k: {a: round(b, 1) for a, b in v.items()} for k, v in row.items() if k != 'reflected_inertia_kgm2_min_max'})
json.dump(out, open('results/dynamics.json', 'w'), indent=1)
