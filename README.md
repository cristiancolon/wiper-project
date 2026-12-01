# Civic Wiper Lab

A search for the wiper mechanism that wipes the most windshield on a 2016 Honda
Civic LX sedan, using the stock blades (650 mm and 450 mm), one motor that turns
one way only, blades that park out of sight and never touch.

**Interactive simulation:** https://claude.ai/artifact/SEMymfjf9ZTD77PMad2xXB
(the same page is in the repo as `viewer/index.html`; open it in any browser).

## Result

| Design | See-through area wiped | Whole glass | Legal areas A / B / C | Smallest gap between wipers | Fastest blade tip vs factory | Moving links |
|---|---|---|---|---|---|---|
| Factory-style tandem (estimated) | 64.3% | 52.6% | 89 / 99 / 100 | 19 mm | 1.0x | 5 |
| Optimised plain arms | 79.8% | 67.8% | 100 / 100 / 100 | 13 mm | 1.0x | 5 |
| **Articulated six-bar** | **83.4%** | **72.5%** | 96 / 98 / 100 | 13 mm | 1.0x | 5 |
| Cam-steered fold, slower blade | 91.0% | 78.8% | 98 / 100 / 100 | 13 mm | 1.9x | 4 + cam follower |
| Articulated, cam-steered fold | 98.1% | 83.7% | 100 / 100 / 100 | 13 mm | 3.0x | 4 + cam follower |

* **Articulated six-bar** is the answer that meets every stated constraint
  with links and pin joints only. It has the same number of moving links as
  the factory system and wipes 83.4% of the see-through area against about
  64% for the factory layout.
* **Cam-steered fold** is the same arm layout with the fold joint driven by a
  cam on the motor shaft. It reaches 98.1%, but the fold drive is a cam, not a
  linkage, and the short blade moves up to three times faster than a factory
  blade. Capping that speed at 1.9 times factory still gives 91.0%.
* Whether a cam is acceptable is the one decision left open: the brief says
  the linkage must produce the back-and-forth motion. In the cam versions the
  sweep still comes from a crank and rod; only the folding of the short blade
  is cam-driven.

"See-through area" is the glass inside the black frit band (0.94 m2 of the
1.25 m2 pane). All five designs park both blades inside the lower black band
with the blade edges 3 to 4 mm clear of the see-through area, keep the blades
on the glass at all times, and have transmission angles of at least 29
degrees.

![Articulated six-bar](results/sixbar.png)

Blue is the area wiped by the 650 mm blade, orange by the 450 mm blade,
purple by both, red is see-through glass that is never wiped. Thick lines show
the parked position. `results/` holds the same picture for every design.

## How the articulated layout works

One post sits 84 mm below the glass edge and 189 mm to the driver's side of
the centreline. It carries a primary arm with the 650 mm blade fixed on it
(blade centre 470 mm from the post). A crank of radius 64 mm and a 400 mm rod
swing this arm through 98 degrees, exactly as in a conventional wiper.

The 450 mm blade sits on a forearm hinged 885 mm out along the primary arm,
just beyond the long blade's tip. In the six-bar, a 1205 mm drag link runs
from a second pin on the motor crank (radius 120 mm, 105 degrees ahead of the
first) to a 200 mm lever on the forearm.

Because the drag link is tied to the motor crank and not to the car body, the
fold angle depends on the motor angle, not on the arm angle. The forearm
therefore follows one path while the arm goes out and a different one while it
comes back, and the two strokes wipe different glass. At park the forearm
folds back over the long blade and both blades lie stacked in the lower black
band on the passenger side.

Closest prior art: GM US 5,119,524 (second blade hinged on the primary arm,
drag link to the body) and Daimler DE 37 42 635 / Marchal US 4,790,046
(different out and return paths). NHTSA interpretation 9194 confirms that the
wiped area is counted over the whole out-and-back cycle.

Full dimensions of every design are in `results/designs/*.json`.

## How it was done

1. **Research** (`research/`, indexed in `research/README.md`): vehicle data,
   17 wiper architectures and 56 patent notes, about 30 papers, the
   regulations, and community discussions. No earlier public project
   optimises a two-blade single-motor linkage for wiped area on a specific
   car.
2. **Windshield model** (`wipersim/windshield.py`): outline, frit band and
   3-D shape reconstructed from the NAGS glass size (952.5 x 1466.9 mm) and a
   scaled four-view drawing. The mechanics run on a flat development of the
   glass, which matches the 3-D surface to under 1%.
   See `research/06_windshield_geometry_reconstruction.md`.
3. **Test rig** (`wipersim/linkage.py`, `evaluate.py`): a linkage is a list of
   ground pivots, crank pins, two-bar joints and rigid points driven by one
   motor angle. For each design the rig solves a full motor revolution,
   rasterises the area each blade sweeps, and checks blade-to-blade and
   blade-to-arm clearance, blades staying on the glass, parking, and
   transmission angles.
4. **Search** (`wipersim/families.py`, `optimize.py`, `ideal.py`,
   `realise.py`, scripts in `runs/`): differential evolution and CMA-ES over
   several mechanism families.

What the search showed:

* Two ordinary pivot arms top out near 80% once the pivots are free to move.
* Putting both blades on one articulated arm does better. Treating the fold
  as a free smooth function of motor angle, the layout reaches 80%, 85%, 87%,
  92% and 98% of the see-through area when the fold is limited to 1, 2, 3, 4
  and 5 harmonics.
* A drag link from a second crank pin reproduces the 1- to 3-harmonic fold
  motions to within 0.1 to 2.4 degrees, which gives the 83.4% six-bar.
* Three all-link fold drives were tried to follow the 5-harmonic motion:
  an eight-bar with the drag link anchored on a coupler point, a six-bar with
  the anchor on the drive rod, and an eight-bar with a relay lever on the arm.
  The coupler-point version tracks the motion to 1.4 degrees only with
  impractical proportions (a 60 mm coupler carrying a 940 mm boom); with
  sensible proportions and the 30 degree transmission-angle rule none of them
  beat the six-bar.
* In principle the 98% motion can be produced with pin joints alone (Kempe's
  universality theorem), but a five-harmonic function generator built that
  way needs frequency-multiplying sub-linkages and dozens of links. A cam is
  the practical device, which is why the cam versions are listed separately.
* Two independent four-bar-arm wipers gave nothing valid above the plain arms
  in the runs made.

## How the constraints were read

| Constraint | Rule used |
|---|---|
| Stock blades | 650 mm and 450 mm rigid segments, attached at mid-blade |
| One motor, one direction | every point is a function of a single motor angle that only increases |
| Never touch | blades and arms are 20 mm wide bars; at least 10 mm of air between the two wipers at 1440 positions per revolution (final designs have 13 mm or more) |
| Parked out of view | every part of the blades and arms that lies over the glass must sit in the lower black band, with its edge clear of the see-through area. Parking on the side or top band is not accepted |
| Blades stay on the glass | blade centreline at least 12 mm inside the glass edge at all times |
| Arms | may cross the cowl below the glass, never the pillars or roof |
| Mechanical sanity | transmission angle at least 30 degrees in every linkage loop |

## Checks

* `python tests/test_rig.py`: swept area against a closed-form annulus (within
  0.3%), chart lengths against 3-D lengths (within 1%), crank-rocker limits,
  collision detection, blade length, convergence with resolution.
* The viewer recomputes coverage independently in JavaScript. It agrees with
  the Python rig to 0.1 percentage point for every design.
* The factory-style estimate passes the approximate legal areas (89 / 99 /
  100 against the required 80 / 94 / 99), as the real car must.
* `results/sensitivity.json`: changing the frit widths within their
  uncertainty moves each coverage figure by at most about 2 points and does
  not change the ranking, except that removing the mirror patch from the
  model lowers the factory figure by 3 points.

## What is assumed or not modelled

* **Factory geometry.** Honda does not publish pivot positions, arm lengths
  or wipe angles. The factory row uses photo-scaled estimates; across their
  plausible range the factory layout wipes 62 to 71% of the see-through area.
* **Glass size.** The 1544 x 1097 x 130 mm envelope supplied with the brief
  is a parts-catalogue shipping figure, so the NAGS size was used instead.
  The model fits inside that envelope.
* **Lower black band.** Taken as 105 mm tall from the drawing. Stacked
  parking uses about 102 mm of it (the factory-style estimate uses about
  101 mm). If the real band were 90 mm, the upper edge of the higher parked
  blade would show about 12 mm into the see-through area and the layout would
  need re-tuning.
* **Legal areas A / B / C** are built from one assumed eye point, not the SAE
  eyellipse, so they are indicative.
* **Physics.** Blade pressure, wind lift, blade conformity to the 85 mm
  cross-car bow, link inertia and joint play are not modelled. In the
  articulated layout one post carries both blades on an 885 mm arm, so loads
  on that post are higher than on a factory pivot.
* **Packaging.** Ignored as instructed. The six-bar's motor sits 480 mm below
  the glass edge and its drag link is 1.2 m long.
* **Cam versions.** The cam itself is not drawn or sized; the fold joint
  simply follows the prescribed function of motor angle.

## Repository layout

```
research/           sources, notes and downloaded reference material
wipersim/           windshield model, linkage solver, evaluator, optimiser, mechanism families
runs/               scripts that produced the results (and their logs)
results/designs/    final verified designs (mechanism spec + metrics)
results/*.png       coverage picture for each design
viewer/             interactive page (template + built index.html)
tests/              rig self-checks
```

To reproduce:

```
pip install numpy scipy numba shapely matplotlib cma
python tests/test_rig.py
PYTHONPATH=. python runs/baseline_stock.py     # factory-style estimate and its range
PYTHONPATH=. python runs/sensitivity.py        # glass-dimension sensitivity
PYTHONPATH=. python runs/build_site.py         # rebuild viewer/index.html
```
