"""Numbers and drawings for a cam-and-follower design.

usage: cam_report.py <design id>
writes results/cam_profile_<id>.json   (dimensions, limits, pitch curve and groove walls)
       results/cam_profile_<id>.csv    (pitch curve and both groove walls, mm, cam frame at park)
       results/cam_profile_<id>.png    (drawing: cam, follower at park, checks over the revolution)
"""
import sys, json, math, csv, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from wipersim import families, cam as C
from wipersim.windshield import Windshield

did = sys.argv[1]
ws = Windshield(); families.set_windshield(ws)
d = json.load(open(f'results/designs/{did}.json'))
fam = getattr(families, d['family'])(**d.get('kw', {}))
x = np.array(d['x'], float)
des = fam.design(x, n=1440)
fam._penalty(des, float(x[3]))          # also fills in the disc-to-glass clearance
k = des['metrics']; q = des['q']; phis = des['phis']; rr = fam.roller_r
inner, outer = C.groove_walls(q, rr)
mirrored = bool(d['spec']['meta'].get('mirrored'))
if mirrored:                            # the design is used as the left-right mirror image of x
    flip = np.array([-1.0, 1.0])
    q, inner, outer = q * flip, inner * flip, outer * flip
    for key in ('M', 'Pf'):
        des[key] = des[key] * flip
    des['R'] = des['R'] * flip; des['inv']['F'] = des['inv']['F'] * flip
    des['dir'] = -des['dir']
X = dict(zip(fam.names, x))
cm = C.cam_metrics(q, des['R'], des['Pf'], phis, des['dir'])

rep = {'design': did, 'coverage_dlo': d['res']['cov_dlo'],
       'motor_shaft_xy_mm': [float(v) for v in des['M']], 'follower_pivot_xy_mm': [float(v) for v in des['Pf']],
       'cam_turns': 'counter-clockwise' if des['dir'] > 0 else 'clockwise',
       'roller_diameter_mm': 2 * rr, 'groove_width_mm': 2 * rr,
       'pitch_radius_min_mm': k['pitch_radius_min_mm'], 'pitch_radius_max_mm': k['pitch_radius_max_mm'],
       'disc_diameter_mm': 2 * (k['pitch_radius_max_mm'] + rr + 10.0),
       'pressure_angle_max_deg': k['pressure_angle_max_deg'], 'pitch_curvature_radius_min_mm': k['curvature_radius_min_mm'],
       'follower': {'roller_arm_mm': X['rho_i'], 'output_arm_mm': X['rho_o'], 'angle_between_arms_deg': X['delta'],
                    'swing_deg': k['follower_swing_deg'], 'transmission_min_deg': k['mu_follower_min_deg']},
       'drag_link_mm': X['c'],
       'bell_crank': {'pivot_from_hinge_mm': X.get('d'), 'pivot_direction_from_arm_deg': X.get('nu'), 'input_arm_mm': X.get('s_in'),
                      'output_arm_mm': X.get('a'), 'angle_between_arms_deg': X.get('kappa'),
                      'transmission_min_deg_input': k.get('mu_relay_input_min_deg'), 'transmission_min_deg_output': k.get('mu_relay_output_min_deg')},
       'short_link_mm': X.get('b'), 'forearm_lever_mm': X['s'], 'forearm_lever_angle_deg': X['zeta'],
       'forearm_lever_transmission_min_deg': k['mu_forearm_lever_min_deg'],
       'fold_per_follower_angle_max': k['fold_per_follower_max'], 'disc_below_glass_edge_mm': k.get('disc_below_glass_mm'),
       'follower_series_harmonics': fam.nf, 'follower_series_deg': des['psi_coeffs'],
       'pitch_curve_xy_mm': [[round(float(a), 3), round(float(b), 3)] for a, b in q[::4]]}
json.dump(rep, open(f'results/cam_profile_{did}.json', 'w'), indent=1)
with open(f'results/cam_profile_{did}.csv', 'w', newline='') as f:
    wri = csv.writer(f); wri.writerow(['motor_angle_deg', 'pitch_x', 'pitch_y', 'inner_wall_x', 'inner_wall_y', 'outer_wall_x', 'outer_wall_y', 'pressure_angle_deg'])
    for i in range(0, len(phis), 2):
        wri.writerow([round(math.degrees(phis[i]), 2)] + [round(float(v), 3) for v in (*q[i], *inner[i], *outer[i])] + [round(float(np.degrees(cm['alpha'][i])), 2)])

fig, ax = plt.subplots(1, 2, figsize=(15, 7))
a = ax[0]
a.fill(*np.vstack([outer, outer[:1]]).T, color='#c9d3dc'); a.fill(*np.vstack([inner, inner[:1]]).T, color='#8a97a3')
t = np.linspace(0, 2 * np.pi, 200); R0 = k['pitch_radius_max_mm'] + rr + 10
a.plot(R0 * np.cos(t), R0 * np.sin(t), color='#39434d', lw=1.5); a.plot(*np.vstack([q, q[:1]]).T, 'k--', lw=0.8)
a.add_patch(plt.Circle((0, 0), 12, color='#39434d'))
P = des['Pf'] - des['M']; R = des['R'][0] - des['M']; F = des['inv']['F'][0] - des['M']
a.plot([P[0], R[0]], [P[1], R[1]], color='#0b6e8e', lw=4); a.plot([P[0], F[0]], [P[1], F[1]], color='#0b6e8e', lw=4)
a.add_patch(plt.Circle(R, rr, fc='white', ec='#0b6e8e', lw=2)); a.plot(*P, 'k^', ms=10); a.plot(*F, 'o', color='#0b6e8e')
a.set_aspect('equal'); a.set_title(f'Groove cam at park (mm, motor shaft at origin); disc dia. {2 * R0:.0f}, roller dia. {2 * rr:.0f}')
a.grid(alpha=0.3)
b = ax[1]; deg = np.degrees(phis)
b.plot(deg, np.degrees(cm['alpha']), label='cam pressure angle'); b.axhline(fam.alpha_lim, color='C0', ls=':')
f2 = lambda v: np.degrees(np.minimum(v, np.pi - v))
b.plot(deg, f2(des['inv']['mu_F']), label='transmission angle, follower to drag link')
b.plot(deg, f2(des['inv']['mu_S']), label='transmission angle, drag link to bell crank')
if 'mu_A' in des['inv']:
    b.plot(deg, f2(des['inv']['mu_A']), label='transmission angle, bell crank to short link')
    b.plot(deg, f2(des['inv']['mu_B']), label='transmission angle, short link to forearm lever')
b.plot(deg, np.degrees(des['psi'] - des['psi'].min()), label='follower angle (from its lowest)')
b.set_xlabel('motor angle from park (deg)'); b.set_ylabel('deg'); b.legend(); b.grid(alpha=0.3); b.set_xlim(0, 360)
fig.tight_layout(); fig.savefig(f'results/cam_profile_{did}.png', dpi=80)
print(json.dumps({kk: vv for kk, vv in rep.items() if kk not in ('pitch_curve_xy_mm', 'follower_series_deg')}, indent=1))
