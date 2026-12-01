"""Compose the viewer page (viewer/index.html) from the verified designs in results/designs."""
import json, glob
from wipersim.build_viewer import build

D = {}
for f in glob.glob('results/designs/*.json'):
    d = json.load(open(f)); D[d['id']] = d
pct = lambda v: f"{100 * v:.1f}%"
stock, six, cam, ten, tmax, ttol = D['stock'], D['sixbar'], D['cam'], D['tenbar'], D['tenbar_max'], D['tenbar_tol']
order = [k for k in ('stock', 'plain', 'sixbar', 'tenbar_tol', 'tenbar', 'tenbar_max', 'cam_slow', 'cam') if k in D]
kpis = [
    {"value": pct(ten['res']['cov_dlo']), "label": "see-through area wiped by the<br>recommended ten-bar (pin joints only)"},
    {"value": pct(tmax['res']['cov_dlo']), "label": "highest found with pin joints,<br>needs ±0.05 mm build accuracy"},
    {"value": pct(six['res']['cov_dlo']), "label": "six-bar, ordinary ±0.5 mm<br>tolerances, 5 moving links"},
    {"value": pct(stock['res']['cov_dlo']), "label": "factory-style tandem<br>(estimated geometry)"},
]
lede = ("A test bench for wiper layouts on a modelled 2016 Civic sedan windshield. Every design uses the stock "
        "650 mm and 450 mm blades and one motor turning one way. Blades must park inside the lower black band "
        "and keep at least 10 mm of air between them through the whole cycle. Pick a design to watch it run.")
tipS = max(stock['res']['max_tip_speed_mm_per_rad'])
tip10 = max(ten['res']['max_tip_speed_mm_per_rad'])
rng = stock['range']['dlo']
x = dict(zip(ten['names'], ten['x']))
ms = lambda cpm: tip10 / 1000 * cpm * 2 * 3.14159265 / 60
notes = [
    {"title": "How the articulated layout works", "html":
        f"<p>One post {x['depth']:.0f} mm below the glass, about {abs(x['px']):.0f} mm to the driver's side of centre, carries a primary arm. "
        f"The 650 mm blade is fixed on it and sweeps a fan through {abs(x['swing']):.0f}°, driven by a crank and rod as in any wiper. "
        f"The 450 mm blade sits on a forearm hinged {x['hx']:.0f} mm out along that arm, just beyond the long blade's tip.</p>"
        "<p style='margin-top:8px'>In the six-bar, a drag link from a second pin on the motor crank steers the forearm. "
        "The fold follows the motor angle, not the arm angle, so the forearm takes one path on the way out and another on the way back, "
        "and the two strokes wipe different glass. At park the forearm folds back over the long blade and both lie in the lower black band.</p>"
        "<p style='margin-top:8px'>The ten-bar keeps the same post and arm and puts two relay levers on the arm between the crank-pin rod and the forearm. "
        "Each relay is pushed through the point where it lines up with the next link, so the member after it reverses. "
        "One swing of the first relay becomes four fold reversals per motor revolution: the short blade opens into each upper corner once per cycle, "
        "lies along the far pillar at the end of the stroke, and is folded back over the long blade in between. Every joint is a plain pin.</p>"
        "<p style='margin-top:8px'>The two cam-steered entries show what the same arm does when the fold follows an ideal five-harmonic function. "
        "They are a reference ceiling only: a cam is not a linkage.</p>"},
    {"title": "Coverage against build accuracy", "html":
        "<p>The relays that give the ten-bar its extra reversals also magnify dimension errors. Each design was rebuilt 120 times with random errors on every length, "
        "pivot position and angle, at four error levels.</p>"
        "<ul><li>Factory-style, plain arms and the six-bar keep the wipers apart and on the glass at ±0.5 mm.</li>"
        f"<li>The relaxed ten-bar ({pct(ttol['res']['cov_dlo'])}) needs ±0.25 mm, the recommended ten-bar ({pct(ten['res']['cov_dlo'])}) ±0.1 mm "
        f"and the maximum-coverage ten-bar ({pct(tmax['res']['cov_dlo'])}) ±0.05 mm.</li>"
        "<li>Built looser than that, a ten-bar's short blade can touch the long blade or run off the glass. "
        "It therefore needs machined links and bearings without play, not the stamped links and ball joints of a production wiper.</li></ul>"},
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
        f"<li>In the ten-bar the short blade's tip moves up to {tip10 / tipS:.1f} times faster than a factory blade at the same motor speed: "
        f"about {ms(45):.0f} m/s at 45 cycles per minute and {ms(70):.0f} m/s at the 70 that production wipers run on high.</li>"
        "<li>The wet, high-speed wipe pattern of a real system is usually about 5° larger at each end than the static pattern. No allowance for that is made here; "
        "blades stop 12 to 14 mm inside the glass edge.</li>"
        "<li>Blade pressure, wind lift and blade conformity to the 85 mm cross-car bow are not modelled.</li></ul>"},
]
n = build(order=order, lede=lede, notes=notes, kpis=kpis, start='tenbar')
print('viewer bytes', n)
