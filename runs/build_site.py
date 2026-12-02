"""Compose the viewer page (viewer/index.html) from the verified designs in results/designs."""
import json, glob
from wipersim.build_viewer import build

D = {}
for f in glob.glob('results/designs/*.json'):
    d = json.load(open(f)); D[d['id']] = d
pct = lambda v: f"{100 * v:.1f}%"
stock, six, cam, cams, ten, tmax, ttol = D['stock'], D['sixbar'], D['cam'], D['cam_slow'], D['tenbar'], D['tenbar_max'], D['tenbar_tol']
order = [k for k in ('stock', 'plain', 'sixbar', 'tenbar_tol', 'tenbar', 'tenbar_max', 'cam_slow', 'cam', 'plain_free', 'twin', 'twin_toggle', 'twin_max', 'twin_still') if k in D]
tw, twx, twp, tws = D['twin_toggle'], D['twin_max'], D.get('twin'), D['twin_still']
REST = json.load(open('results/rest_motion.json'))
TOL = json.load(open('results/tolerance.json'))
tolmm = lambda i: TOL[i]['needs_mm']
blen = lambda d: dict(zip(d['names'], d['x']))['blade_len']
kpis = [
    {"value": pct(tws['res']['cov_dlo']), "label": f"see-through area wiped by two upright<br>{blen(tws):.0f} mm blades that hold still when parked"},
    {"value": pct(tw['res']['cov_dlo']), "label": f"same layout tuned to tolerate<br>\u00b1{tolmm('twin_toggle'):g} mm build errors"},
    {"value": pct(cam['res']['cov_dlo']), "label": "best with the stock blades<br>(short blade folded by a cam)"},
    {"value": pct(stock['res']['cov_dlo']), "label": "factory-style tandem<br>(estimated geometry)"},
]
lede = ("A test bench for wiper layouts on a modelled 2016 Civic sedan windshield. One motor turning one way drives every design, "
        "the wipers keep at least 10 mm of air between them through the whole cycle, and they park on the black band, off the see-through glass. "
        "The first eight designs keep the stock 650 mm and 450 mm blades and park in the lower band. "
        "The last ones are free to choose their blade sizes and may park upright along the side bands. Pick a design to watch it run.")
tipS = max(stock['res']['max_tip_speed_mm_per_rad'])
tip10 = max(ten['res']['max_tip_speed_mm_per_rad']); tipc = max(cam['res']['max_tip_speed_mm_per_rad'])
rng = stock['range']['dlo']
x = dict(zip(ten['names'], ten['x']))
xc = dict(zip(cam['names'], cam['x'])); cm = cam['spec']['meta']['cam_metrics']
ms = lambda tip, cpm: tip / 1000 * cpm * 2 * 3.14159265 / 60
xt = dict(zip(tw['names'], tw['x']))
PV = json.load(open('results/pillar_park_view.json')).get('designs', {}).get('twin_toggle', {})
show = lambda k: PV.get(k, {}).get('worst_shows_mm', float('nan'))
notes = [
    {"title": "How the upright-blade layout works", "html":
        f"<p>With the blade sizes free, the best layout found is two blades of {xt['blade_len']:.0f} mm, one per side. "
        "Each blade is fixed by its lower end to a carrier that rides on two arms pivoted below the glass (a four-bar). "
        "It rests standing along its side edge, inside the black band. In a stroke the carrier takes it across and tips it over, "
        "so that it sweeps past the centreline, and brings it back.</p>"
        "<p style='margin-top:8px'>Two blades that arrive in the middle together have to stop short of each other and leave a strip between them (the plain-drive version). "
        "Here they take turns: the motor crank drives each side through a rod, a lever and a link that line up when the blade is at its pillar (a toggle). "
        "Near that point the blade hardly moves while the crank keeps turning, so one blade waits at its edge while the other is in the middle, "
        "and the two strokes overlap. Every joint is a plain pin.</p>"
        f"<p style='margin-top:8px'>The pivots sit up to {max(xt['depth1'], xt['depth2']):.0f} mm below the lower edge of the glass and the drive levers swing wider than the car, "
        "far more room than a production cowl offers. The maximum-coverage version is the same mechanism tuned for the last half point. "
        f"Its toggles are driven past dead centre, so the waiting blade backs off up to {REST['twin_max']['nominal'][0]['backoff_mm']:.0f} mm and comes back while the other one crosses.</p>"
        "<p style='margin-top:8px'><b>Still at rest:</b> the same arms and blades with a dwell drive instead of the toggle. On each side a small four-bar on the motor crank "
        "carries a point that runs along a circular arc for 140° of every turn. A link exactly as long as the arc's radius joins that point to a lever on the arm, "
        "and at park the lever's pin sits at the arc's centre, so while the point runs along the arc the arm cannot move. "
        f"Each blade stays within {REST['twin_still']['nominal'][0]['window_mm']:.2f} mm of its parked position for 140° of every turn, and spends the rest of the turn on one stroke out and back. "
        f"Built to ±0.1 mm it moves {REST['twin_still']['as_built']['0.1']['window_mm_median']:.1f} mm in a typical copy and at most {REST['twin_still']['as_built']['0.1']['window_mm_max']:.0f} mm. "
        "The cost is a faster stroke: each blade has the other 220° of the turn to wipe in.</p>"},
    {"title": "How the articulated layout works", "html":
        f"<p>One post {x['depth']:.0f} mm below the glass, about {abs(x['px']):.0f} mm to the driver's side of centre, carries a primary arm. "
        f"The 650 mm blade is fixed on it and sweeps a fan through {abs(x['swing']):.0f}°, driven by a crank and rod as in any wiper. "
        f"The 450 mm blade sits on a forearm hinged {x['hx']:.0f} mm out along that arm, just beyond the long blade's tip. "
        "The designs differ only in what folds the forearm.</p>"
        "<p style='margin-top:8px'><b>Six-bar:</b> a drag link from a second pin on the motor crank. "
        "The fold follows the motor angle, not the arm angle, so the forearm takes one path on the way out and another on the way back.</p>"
        "<p style='margin-top:8px'><b>Ten-bar:</b> two relay levers on the arm between the crank-pin rod and the forearm. "
        "Each is pushed through the point where it lines up with the next link, so the member after it reverses; "
        "the forearm opens and folds several times per motor revolution. Every joint is a plain pin.</p>"
        "<p style='margin-top:8px'><b>Cam-driven:</b> a groove cam on the motor shaft, shown as the disc below the glass. "
        f"A roller on a rocker follower runs in the groove; the follower pulls a {xc['c']:.0f} mm drag link to a bell crank beside the hinge, "
        "and a short link from the bell crank turns the forearm. The cam can ask for any smooth fold motion, which is why it reaches the most glass. "
        "The sweep still comes from the crank and rod; only the fold is cam-driven.</p>"},
    {"title": "The cam in numbers", "html":
        f"<ul><li>Disc {2 * (cm['pitch_radius_max_mm'] + cm['roller_radius_mm'] + 10):.0f} mm across, groove centre-line radius {cm['pitch_radius_min_mm']:.0f} to {cm['pitch_radius_max_mm']:.0f} mm, "
        f"roller {2 * cm['roller_radius_mm']:.0f} mm. The disc stays {cm['disc_below_glass_mm']:.0f} mm below the glass edge.</li>"
        f"<li>Pressure angle at most {cm['pressure_angle_max_deg']:.0f}°; tightest curve of the groove centre-line {cm['curvature_radius_min_mm']:.0f} mm radius, "
        f"against a {cm['roller_radius_mm']:.0f} mm roller radius, so the groove is not undercut.</li>"
        f"<li>The follower swings {cm['follower_swing_deg']:.0f}°. Transmission angles along the chain stay above "
        f"{min(cm['mu_follower_min_deg'], cm['mu_relay_input_min_deg'], cm['mu_relay_output_min_deg'], cm['mu_forearm_lever_min_deg']):.0f}°.</li>"
        "<li>A bell crank is needed because the forearm turns through about 120°. A single lever cannot be pushed that far by one link without the link "
        "nearly lining up with it at both ends.</li>"
        "<li>The slower-blade version uses the same chain with a cam about half the size.</li></ul>"},
    {"title": "Coverage against build accuracy", "html":
        "<p>Each design was rebuilt 120 times with random errors on every length, pivot position and angle (and, for the cam designs, on the cam profile, its keying and its bore), at four error levels.</p>"
        "<ul><li>Factory-style, plain arms and the six-bar keep the wipers apart and on the glass at ±0.5 mm.</li>"
        f"<li>The relaxed ten-bar needs ±0.25 mm; the ten-bar and both cam designs ±0.1 mm; the maximum-coverage ten-bar ±0.05 mm.</li>"
        f"<li>The upright-blade design was tuned with build errors in the loop and passes at ±{tolmm('twin_toggle'):g} mm; "
        f"a parked blade can then show by up to {-TOL['twin_toggle']['levels']['0.5']['park_margin_mm'][0]:.0f} mm at the edge of the see-through area, and stays fully hidden at ±{TOL['twin_toggle']['needs_mm_hidden']:g} mm. "
        f"Its maximum-coverage versions need ±{tolmm('twin_max'):g} mm (toggle drive) and ±{tolmm('twin_still'):g} mm (dwell drive).</li></ul>"},
    {"title": "What the numbers mean", "html":
        "<ul><li>See-through area is the glass inside the black frit band, 0.94 m² in the model. The whole glass is 1.25 m².</li>"
        "<li>Coverage counts every point a blade passes over during one motor revolution, out and return strokes together. "
        "FMVSS 104 counts the wiped area the same way.</li>"
        "<li>The mechanics are solved on a flat development of the glass. The windshield is close to a developable surface, so lengths and areas agree with the 3-D shape to under 1%.</li>"
        "<li>Clearance checks treat every blade and arm as a 20 mm wide bar and are run at 1440 motor positions per revolution.</li>"
        "<li>Areas A, B and C are the US legal vision areas (FMVSS 104), bounded by planes tangent to the standard driver eye-range ellipse. "
        "Honda does not publish the seat position, so the ellipse is placed by assumption; the areas come out at 0.64, 0.47 and 0.15 m², the size measured on production compact sedans. "
        "The rule asks for 80, 94 and 99% wiped.</li></ul>"},
    {"title": "What to check on a real car", "html":
        "<ul><li>The glass outline comes from the NAGS size (952.5 × 1466.9 mm) and a scaled blueprint. The lower black band is taken as 105 mm tall; "
        "parking both blades stacked uses about 102 mm of it, so a shorter band on the real car would leave the upper parked blade partly visible.</li>"
        f"<li>Honda does not publish the factory pivot positions or arm lengths. The factory-style entry is the layout inside the photo-scaled ranges that wipes the legal areas as production cars do; "
        f"other such layouts wipe {100*rng[0]:.0f} to {100*rng[2]:.0f}% of the see-through area.</li>"
        f"<li>The short blade's tip moves up to {tipc / tipS:.1f} times faster than a factory blade in the cam design ({tip10 / tipS:.1f} times in the ten-bar): "
        f"about {ms(tipc, 45):.0f} m/s at 45 cycles per minute and {ms(tipc, 70):.0f} m/s at the 70 that production wipers run on high.</li>"
        "<li>The wet, high-speed wipe pattern of a real system is usually about 5° larger at each end than the static pattern. No allowance for that is made here; "
        "blades stop 12 to 14 mm inside the glass edge.</li>"
        "<li>Blade pressure, wind lift, blade conformity to the 85 mm cross-car bow, and whether the drive links below the cowl clear each other are not modelled.</li>"
        "<li>The upright blades park on the side black band, taken as 35 mm wide. A parked blade uses 20 mm of it, so a narrower band on the real car would leave it partly visible.</li>"
        f"<li>Parked blades stand off the glass, so from the driver's eye they hide glass beyond their footprint. A 25 mm tall blade parked on the driver's side shows about {show('blade 1, 25 mm tall'):.0f} mm over clear glass, "
        f"on the passenger side about {show('blade 2, 25 mm tall'):.0f} mm. The same measure gives about 62 mm for the upper blade parked in the lower band in the stock-blade designs.</li>"
        "<li>Across half the windshield the glass turns by about 12°. An upright blade set square to the glass at mid-travel is then up to about 6° off at each end of its stroke.</li></ul>"},
]
# ---- force model results (runs/physics.py) for the forces panel ----
import os
from wipersim.strength import hertz_line
physics = {}
if os.path.exists('results/physics.json'):
    PJ = json.load(open('results/physics.json'))
    stall_hi = PJ['parameters']['motors']['stock-class, high']['stall_Nm']
    for did, r in PJ.get('designs', {}).items():
        tubes = sorted({(v['D_mm'], v['t_mm']) for v in r['links'].values()})
        ttxt = ', '.join(f"{D:g}\u00d7{t:g}" for D, t in tubes) + ' mm' if tubes else 'none'
        e = {'curves': r['curves'], 'stall': stall_hi, 'mass': r['moving_mass_kg'], 'pivot': r['pivot_torque_peak_Nm'],
             'joint_run': max(r['joints_peak_N'].values()), 'joint_stall': max(r['blocked']['joints_peak_N'].values()), 'tubes': ttxt,
             'motor': {k: ({'stalled': True} if v.get('stalled') else {f: round(v[f], 2) for f in ('cpm', 'tau_peak', 'current_peak', 'speed_swing_pct')})
                       for k, v in r['motor'].items()}}
        if r.get('cam'):
            e['cam'] = r['cam']['peak_MPa']
            rr = D_cam = 0.013
            wall = r['cam']['pitch_curvature_min_mm'] / 1000 - rr
            e['cam_stall'] = hertz_line(r['blocked'].get('cam_force_N', 0.0), rr, wall, r['cam']['roller_width_mm'] / 1000) / 1e6
        physics[did] = e
    m = PJ['designs']
    hw, hd = 'stock-class, high/wet', 'stock-class, high/dry'
    f = lambda d, k: ('stalls' if m[d]['motor'][k].get('stalled') else f"{m[d]['motor'][k]['cpm']:.0f}")
    notes.insert(2, {"title": "Forces, motor and strength", "html":
        "<p>Every design was run through a force model: the inertia of every part, blade friction measured on real blades (wet, dry and tacky glass), "
        "gravity along the glass, airflow at highway speed and joint friction, driven by a typical passenger-car wiper motor through its worm gear. "
        "The model is checked against closed-form cases and against an independent energy balance, and the factory-style layout against published torques and speeds.</p>"
        "<ul>"
        f"<li>With the same stock-size motor on high, wet glass: factory-style {f('stock', hw)}, six-bar {f('sixbar', hw)}, ten-bar {f('tenbar', hw)}, cam {f('cam', hw)} wipes per minute "
        f"(legal minimum 45). On dry glass: {f('stock', hd)}, {f('sixbar', hd)}, {f('tenbar', hd)} and {f('cam', hd)}.</li>"
        "<li>The motor slows down while the short blade is being swung and catches up afterwards, so the speed swings by up to \u00b128% within each wipe. "
        "Holding the speed exactly constant would need two to five times the torque in the articulated designs, which no real wiper motor delivers.</li>"
        "<li>The ten-bar and cam designs push torque peaks through the gearbox of half to all of the motor's stall rating, and their arm pivot shafts carry "
        f"{m['cam']['pivot_torque_peak_Nm']:.0f} to {m['tenbar']['pivot_torque_peak_Nm']:.0f} N\u00b7m against {m['stock']['pivot_torque_peak_Nm']:.0f} N\u00b7m in the factory layout. "
        "Their gearbox, joints and arm would need to be rated higher than a factory system's.</li>"
        "<li>The maximum-coverage ten-bar fails the legal rule that low and high speeds be 15 wipes per minute apart, and sees joint forces over 11 kN.</li>"
        f"<li>The upright-blade design runs at {f('twin_toggle', hw)} wipes per minute on wet glass and {f('twin_toggle', hd)} on dry with the same motor. "
        f"Its blades are longer and its moving parts weigh {m['twin_toggle']['moving_mass_kg']:.1f} kg against {m['stock']['moving_mass_kg']:.1f} kg; "
        f"joint forces reach {max(m['twin_toggle']['joints_peak_N'].values()) / 1000:.1f} kN.</li>"
        f"<li>The still-at-rest version wipes {f('twin_still', hw)} times a minute on wet glass and {f('twin_still', hd)} on dry. "
        f"Its strokes are squeezed into 220° of the turn, so the gearbox peaks reach {m['twin_still']['motor'][hw]['tau_peak'] / stall_hi:.2f} of the stall rating, "
        f"and low and high come out {m['twin_still']['motor'][hw]['cpm'] - m['twin_still']['motor']['stock-class, low/wet']['cpm']:.1f} apart, just short of the legal 15.</li>"
        "</ul>"})
n = build(order=order, lede=lede, notes=notes, kpis=kpis, start='twin_still', extra={'physics': physics})
print('viewer bytes', n)
