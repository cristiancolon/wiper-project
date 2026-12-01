"""Compose the viewer page (viewer/index.html) from the verified designs in results/designs."""
import json, glob
from wipersim.build_viewer import build

D = {}
for f in glob.glob('results/designs/*.json'):
    d = json.load(open(f)); D[d['id']] = d
pct = lambda v: f"{100 * v:.1f}%"
stock, six, cam, cams, ten, tmax, ttol = D['stock'], D['sixbar'], D['cam'], D['cam_slow'], D['tenbar'], D['tenbar_max'], D['tenbar_tol']
order = [k for k in ('stock', 'plain', 'sixbar', 'tenbar_tol', 'tenbar', 'tenbar_max', 'cam_slow', 'cam') if k in D]
kpis = [
    {"value": pct(cam['res']['cov_dlo']), "label": "see-through area wiped with<br>the short blade folded by a cam"},
    {"value": pct(ten['res']['cov_dlo']), "label": "best with pin joints only<br>(recommended ten-bar)"},
    {"value": pct(six['res']['cov_dlo']), "label": "six-bar, ordinary ±0.5 mm<br>tolerances, 5 moving links"},
    {"value": pct(stock['res']['cov_dlo']), "label": "factory-style tandem<br>(estimated geometry)"},
]
lede = ("A test bench for wiper layouts on a modelled 2016 Civic sedan windshield. Every design uses the stock "
        "650 mm and 450 mm blades and one motor turning one way. Blades must park inside the lower black band "
        "and keep at least 10 mm of air between them through the whole cycle. Pick a design to watch it run.")
tipS = max(stock['res']['max_tip_speed_mm_per_rad'])
tip10 = max(ten['res']['max_tip_speed_mm_per_rad']); tipc = max(cam['res']['max_tip_speed_mm_per_rad'])
rng = stock['range']['dlo']
x = dict(zip(ten['names'], ten['x']))
xc = dict(zip(cam['names'], cam['x'])); cm = cam['spec']['meta']['cam_metrics']
ms = lambda tip, cpm: tip / 1000 * cpm * 2 * 3.14159265 / 60
tq = lambda d, c: d['dyn'][c]['torque']
notes = [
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
    {"title": "Coverage against build accuracy and drive torque", "html":
        "<p>Each design was rebuilt 120 times with random errors on every length, pivot position and angle (and, for the cam designs, on the cam profile, its keying and its bore), at four error levels.</p>"
        "<ul><li>Factory-style, plain arms and the six-bar keep the wipers apart and on the glass at ±0.5 mm.</li>"
        f"<li>The relaxed ten-bar needs ±0.25 mm; the recommended ten-bar and both cam designs ±0.1 mm; the maximum-coverage ten-bar ±0.05 mm.</li>"
        "<li>Folding the short blade several times per sweep also costs torque. Just to speed up and slow down the blades at 70 cycles per minute "
        f"the motor shaft sees peaks of about {tq(stock, '70'):.0f} N·m in the factory layout, {tq(six, '70'):.0f} in the six-bar, {tq(ten, '70'):.0f} in the recommended ten-bar, "
        f"{tq(cam, '70'):.0f} in the cam design and {tq(cams, '70'):.0f} in its slower-blade version (assumed part masses). "
        "A stock wiper motor will not deliver the higher figures; those designs suit low wiping speeds unless the drive is upsized.</li></ul>"},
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
        "<li>Blade pressure, wind lift, blade conformity to the 85 mm cross-car bow, and whether the drive links below the cowl clear each other are not modelled.</li></ul>"},
]
n = build(order=order, lede=lede, notes=notes, kpis=kpis, start='cam')
print('viewer bytes', n)
