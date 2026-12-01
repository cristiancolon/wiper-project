# Windshield geometry reconstruction (2016 Civic sedan, FC)

How the dimensions in `wipersim/windshield.py` were obtained. Honda does not
publish the glass surface, so the model combines one catalogue dimension pair
with measurements taken from an orthographic drawing. Facts and estimates are
kept apart.

## 1. The supplied envelope is a shipping figure

The brief gave a "part bounding envelope" of 1544 x 1097 x 130 mm
(60.8 x 43.2 x 5.1 in). That triple is the "Item Dimensions" field of
hondapartsnow.com for part 73111-TBA-A11. The other three part numbers for
the *same glass outline* list 52.0 x 43.3 x 1.3 in, 60.2 x 38.5 x 2.1 in and
61.4 x 38.1 x 2.1 in (see `01_vehicle_data.md`, note N9). They disagree by up
to 9 in, so the field is a logistics value, not glass geometry, and it is not
used for the model. It is still a valid upper bound: the modelled glass
(1454 mm chord, 931 mm plan length, about 95 mm crown) fits inside it.

## 2. Catalogue dimension used (fact)

NAGS FW04260 (base 2016-2021 Civic sedan/coupe glass, no camera bracket):
**block size 37.50 x 57.75 in = 952.5 mm x 1466.9 mm** (autoglassship.com
listing for FW04260GTN). The model takes 952.5 mm as the centreline height
measured along the glass and 1466.9 mm as the developed width at the widest
point.

## 3. Blueprint measurements (estimates)

Source: the-blueprints.com "Honda Civic sedan (2016)" four-view preview,
1280 x 906 px. Scale from the printed 4630 mm length (796 px) and 1798 mm
width (308 px): **5.82 mm/px**. Edges were located by thresholding the dark
band around the glass, so each edge is good to about +-1.5 px (+-9 mm); the
drawing itself is a third-party tracing of unknown accuracy.

Top view (plan), lateral offsets from the centreline:

| Quantity | Pixels | Millimetres |
|---|---|---|
| Width across lower corners (outer edge of band) | 246.5 | 1434 |
| Width across upper corners | 204 | 1187 |
| Cowl edge set-back at 337 / 524 / 617 / 663 / 710 mm off centre | 6 / 15 / 23 / 30 / 42 | 35 / 87 / 134 / 175 / 244 |
| Header set-back at 337 / 524 / 570 mm off centre | 5 / 12 / 15 | 29 / 70 / 87 |
| Hood edge to header at the centreline | 155.5 | 905 |
| Dark band depth at the cowl (hood edge to clear glass) | 26 | 151 |
| Dark band at header, away from the mirror patch | 6 | 35 |
| Mirror patch: width x depth | 48 x 28 | 280 x 163 |

Circle fits: cowl edge R = 1620 mm in plan (it steepens into a large corner
radius beyond about 620 mm off centre); header R = 1960 mm in plan.

Front view: top edge flat to within 3 px (17 mm, corners lower); width at
upper corners 200 px (1164 mm); width at the hood line 249 px (1449 mm);
visible height 57.5 px (335 mm).

Side view: glass centreline slope read at three stations, 24.7 to 26.6 degrees
from horizontal, mean **25.4 degrees**; slightly steeper at the base than at the
roof, i.e. a small longitudinal crown.

## 4. From measurements to the flattened outline

A point on the glass is described by arc length across the car (u) and arc
length up the centreline (v). With rake rho, a point at plan position x and
height z has

    v = x cos(rho) + z sin(rho),   depth below the centreline plane d = x sin(rho) - z cos(rho).

* Centreline: NAGS height 952.5 mm corresponds to 860 mm in plan at 25.4
  degrees, 45 mm less than the 905 mm from hood edge to header. The glass
  therefore starts about 45 mm behind the hood edge (under the cowl cover),
  and of the 151 mm dark band about 110 mm is the black frit on the glass.
  The model uses a 105 mm lower frit band.
* Upper corners relative to the top centre: 87 mm further back, 17 mm lower
  -> 71 mm higher along the glass and 53 mm deeper. Modelled upper corners:
  (+-591, 1023) before filleting.
* Lower edge: the plan set-backs convert to about 85 mm at 524 mm and 130 mm
  at 617 mm off centre, i.e. a circular arc of radius about 1530 mm in the
  flattened view, running into a 120 mm corner fillet. Un-filleted lower
  corners: (+-745, 194), scaled by 1.004 so that the filleted outline is
  exactly 1466.9 mm wide.
* Cross-car curvature: the upper corners are 53 mm deep at 590 mm half width;
  the lower corners come out at 40 to 80 mm depending on the rake reading. The
  model uses a radius of 3.8 m on the centreline tightening towards the
  pillars, giving an 85 mm bow at the lower corners (typical for a compact
  sedan). Longitudinal crown radius 15 m.

Resulting model (`python -m wipersim.windshield`):

| Quantity | Model | Check |
|---|---|---|
| Developed width | 1466.9 mm | NAGS 1466.9 |
| Centreline height | 952.5 mm | NAGS 952.5 |
| Chord across lower corners | 1454 mm | blueprint 1434 to 1449 |
| Plan length, cowl centre to upper corners | 931 mm | blueprint 946 |
| Vertical rise | 417 mm | blueprint about 408 |
| Glass area | 1.248 m2 | no published figure |
| See-through area (inside the frit) | 0.941 m2 | no published figure |

## 5. Why a flat chart is good enough

The surface is modelled as a translational surface (cross-car profile swept
along the centreline profile). In (u, v) both parameters are arc lengths and
the two profile directions are perpendicular to within sin(alpha) sin(beta),
where alpha is the cross-car slope (up to about 14 degrees) and beta the
centreline slope deviation (under 2 degrees). The worst shear on the glass is
0.0064, so distances, angles and areas measured in the flat chart differ from
the 3-D surface by well under 1 %. Blades are treated as straight segments in
the chart (a spring-loaded blade follows the glass), and all area figures are
weighted by the exact area element.

## 6. Frit band and see-through area

| Band | Model | Evidence |
|---|---|---|
| Lower | 105 mm | blueprint about 110 mm; glass photo shows a tall lower band |
| Sides | 35 mm | blueprint 35 to 45 mm including pillar trim |
| Top | 45 mm | blueprint 35 to 40 mm; research estimate about 50 mm |
| Mirror / third-visor patch | 360 to 260 mm wide, 125 mm deep, plus 80 x 85 mm stem | glass photo and blueprint |

The lower band matters most: parked blades must sit entirely inside it. If the
real band is shorter than 105 mm the parking margin shrinks by the same
amount (the final design keeps a margin; see the main README).

## 7. What would improve this

A tape measure on the car (ten minutes): glass width at the lower corners and
at the top, centreline height, lower frit height at the centre and at the
corners, and the crown depth with a straight edge across the lower corners.
The model is parametric (`WindshieldParams`), so new numbers drop straight in.
