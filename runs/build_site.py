"""Compose the viewer page (viewer/index.html) from the verified designs in results/designs."""
import json, glob
from wipersim.build_viewer import build

D = {}
for f in glob.glob('results/designs/*.json'):
    d = json.load(open(f)); D[d['id']] = d
pct = lambda v: f"{100 * v:.1f}%"
stock, six, cam = D['stock'], D['sixbar'], D['cam']
order = [k for k in ('stock', 'plain', 'sixbar', 'cam_slow', 'cam') if k in D]
kpis = [
    {"value": pct(six['res']['cov_dlo']), "label": "see-through area wiped<br>by the all-link six-bar"},
    {"value": pct(cam['res']['cov_dlo']), "label": "same arm layout with<br>a cam-steered fold"},
    {"value": pct(stock['res']['cov_dlo']), "label": "factory-style tandem<br>(estimated geometry)"},
]
lede = ("A test bench for wiper layouts on a modelled 2016 Civic sedan windshield. Every design uses the stock "
        "650 mm and 450 mm blades and one motor turning one way. Blades must park inside the lower black band "
        "and keep at least 10 mm of air between them through the whole cycle. Pick a design to watch it run.")
tip = max(cam['res']['max_tip_speed_mm_per_rad']) / max(stock['res']['max_tip_speed_mm_per_rad'])
rng = stock.get('range', {}).get('dlo', [0.62, 0.66, 0.71])
x = dict(zip(six['names'], six['x']))
notes = [
    {"title": "How the articulated layout works", "html":
        f"<p>One post just below the glass, about {abs(x['px']):.0f} mm to the driver's side of centre, carries a primary arm. "
        f"The 650 mm blade is fixed on it and sweeps a fan through {abs(x['swing']):.0f}°. "
        "The 450 mm blade sits on a forearm hinged near the tip of that arm.</p>"
        "<p style='margin-top:8px'>In the six-bar, a drag link from a second pin on the motor crank steers the forearm. "
        "The fold follows the motor angle, not the arm angle, so the forearm takes one path on the way out and another on the way back, "
        "and the two strokes wipe different glass. At park the forearm folds back over the long blade and both lie in the lower black band.</p>"
        "<p style='margin-top:8px'>The cam-steered version keeps the same post and arm but lets the fold follow a five-harmonic function of the motor angle. "
        "The short blade then swings into each upper corner once per cycle and hangs along the driver's pillar at the far end of the stroke.</p>"},
    {"title": "What the numbers mean", "html":
        "<ul><li>See-through area is the glass inside the black frit band, 0.94 m² in the model. The whole glass is 1.25 m².</li>"
        "<li>Coverage counts every point a blade passes over during one motor revolution, out and return strokes together. "
        "FMVSS 104 counts the wiped area the same way.</li>"
        "<li>The mechanics are solved on a flat development of the glass. The windshield is close to a developable surface, so lengths and areas agree with the 3-D shape to under 1%.</li>"
        "<li>Clearance checks treat every blade and arm as a 20 mm wide bar and are run at 1440 motor positions per revolution.</li>"
        "<li>Areas A, B and C are the US legal vision areas (FMVSS 104), here built from a single assumed eye point. The rule asks for 80, 94 and 99% wiped; the factory-style estimate passes, which is a useful sanity check of the model.</li></ul>"},
    {"title": "What to check on a real car", "html":
        "<ul><li>The glass outline comes from the NAGS size (952.5 × 1466.9 mm) and a scaled blueprint. The lower black band is taken as 105 mm tall; "
        "parking both blades stacked uses about 102 mm of it, so a shorter band on the real car would leave the upper parked blade partly visible.</li>"
        f"<li>Honda does not publish the factory pivot positions or arm lengths. Over the plausible range the factory layout wipes {100*rng[0]:.0f} to {100*rng[2]:.0f}% of the see-through area.</li>"
        f"<li>In the cam-steered version the short blade's tip moves up to {tip:.1f} times faster than the factory blade at the same motor speed, and the fold drive is a cam, not a linkage.</li>"
        "<li>Blade pressure, wind lift and blade conformity to the 85 mm cross-car bow are not modelled.</li></ul>"},
]
n = build(order=order, lede=lede, notes=notes, kpis=kpis, start='sixbar')
print('viewer bytes', n)
