# Civic Wiper Lab

A search for the wiper mechanism that wipes the most windshield on a 2016 Honda
Civic LX sedan, using the stock blades (650 mm and 450 mm), one motor that turns
one way only, blades that park out of sight and never touch.

**Interactive simulation:** https://claude.ai/artifact/SEMymfjf9ZTD77PMad2xXB
(the same page is in the repo as `viewer/index.html`; open it in any browser).

## Result

Both blades go on one arm from one post, and the short blade folds on a hinge
near the arm's tip. What folds it decides the coverage:

* **A cam on the motor shaft: 97.8% of the see-through area.** The sweep still
  comes from a crank and rod; a groove cam, a follower and a bell crank fold
  the short blade. This is the highest coverage, but the fold is cam-driven,
  so it is not a pure linkage.
* **Pin joints only (ten-bar): 91.5%**, or 92.0% in a variant tuned for the
  last half point. This is the best design that keeps to "links and pin joints
  only".

The factory layout wipes about 73%.

| Design | See-through area wiped | Whole glass | Legal areas A / B / C | Smallest gap between wipers | Fastest blade tip vs factory | Torque to accelerate the blades, 45 / 70 cycles/min | Moving links | Build accuracy needed |
|---|---|---|---|---|---|---|---|---|
| Factory-style tandem (estimated) | 72.9% | 58.7% | 91 / 95.2 / 99.5 | 12 mm | 1.0x | 3 / 7 N·m | 5 | ±0.5 mm |
| Optimised plain arms | 79.8% | 67.8% | 91.7 / 97.3 / 99.9 | 13 mm | 1.0x | 5 / 11 N·m | 5 | ±0.5 mm |
| Articulated six-bar | 83.4% | 72.5% | 90.4 / 92.5 / 99.6 | 13 mm | 1.1x | 10 / 24 N·m | 5 | ±0.5 mm |
| Ten-bar, relaxed build | 88.1% | 75.4% | 95.6 / 98.6 / 100 | 12 mm | 2.5x | 19 / 47 N·m | 9 | ±0.25 mm |
| **Articulated ten-bar** (best with pin joints only) | **91.5%** | 77.5% | 97.6 / 99.1 / 100 | 13 mm | 2.6x | 30 / 73 N·m | 9 | ±0.1 mm |
| Ten-bar, maximum coverage | 92.0% | 77.0% | 98.6 / 99.8 / 100 | 11 mm | 2.6x | 40 / 97 N·m | 9 | ±0.05 mm |
| Cam-driven fold, slower blade | 90.8% | 78.6% | 93.7 / 96.2 / 100 | 13 mm | 1.9x | 13 / 32 N·m | 8 + cam | ±0.1 mm |
| **Cam-driven fold** (highest coverage) | **97.8%** | 83.6% | 98.5 / 99.5 / 100 | 14 mm | 3.0x | 26 / 62 N·m | 8 + cam | ±0.1 mm |

How to read it:

* "See-through area" is the glass inside the black frit band (0.94 m2 of the
  1.25 m2 pane). It is the main score.
* Every design parks both blades inside the lower black band with the blade
  edges clear of the see-through area, keeps the blades on the glass, and has
  transmission angles of at least 30 degrees.
* Legal areas are the US FMVSS 104 vision areas; the rule asks for 80 / 94 /
  99% wiped. The six-bar falls short on area B (92.5%); every other row
  passes.
* More coverage costs tighter dimensions and more drive torque. See
  [Coverage against build accuracy](#coverage-against-build-accuracy) and
  [Drive torque](#drive-torque).

![Cam-driven fold](results/cam.png)

Blue is the area wiped by the 650 mm blade, orange by the 450 mm blade,
purple by both, red is see-through glass that is never wiped. Thick lines show
the parked position. `results/` holds the same picture for every design.

## The cam-driven design

One post sits 67 mm below the glass edge and 114 mm to the driver's side of
the centreline. It carries a primary arm with the 650 mm blade fixed on it
(blade centre 462 mm from the post). A 47 mm crank and a 472 mm rod swing the
arm through 107 degrees, as in a conventional wiper. The 450 mm blade sits on
a forearm hinged 870 mm out along the arm.

The forearm is folded by this chain:

1. **Groove cam** on the motor shaft, turning with the crank. The disc is
   483 mm across; the centre-line of the groove runs between 169 and 219 mm
   from the shaft and has five lobes. The motor shaft is 575 mm to the
   driver's side of centre and 267 mm below the glass edge, which keeps the
   disc 9 mm below the glass.
2. **Follower:** a rocker pivoted on the body 92 mm below the glass edge,
   410 mm to the driver's side. A 26 mm roller on a 94 mm arm runs in the
   groove; a 317 mm output arm, 164 degrees round from the roller arm, swings
   through 31 degrees.
3. **Drag link**, 716 mm, from the follower to a bell crank on the primary
   arm.
4. **Bell crank**, pivoted on the arm 180 mm from the hinge: input arm
   126 mm, output arm 184 mm.
5. **Short link**, 234 mm, from the bell crank to an 85 mm lever on the
   forearm.

The bell crank is there because the forearm turns through about 120 degrees.
One link pushing a single lever that far lines up with it at both ends; with
the bell crank every transmission angle in the chain stays above 38 degrees.

Cam checks:

| Check | Value | Limit used |
|---|---|---|
| Pressure angle | 29.7 degrees at most | 30 degrees |
| Tightest curve of the groove centre-line | 69.5 mm radius | more than twice the 13 mm roller radius (no undercut) |
| Groove centre-line seen from the shaft | one loop, radius single-valued | required |
| Disc below the glass edge | 9 mm | 8 mm |
| Roller arm to motor shaft | 169 mm | 25 mm |

How it was designed: the blade motion fixes where the forearm lever must be
at every motor angle; working back through the short link, bell crank and
drag link gives the follower angle; the roller centre seen from the turning
cam is the groove centre-line. The chain dimensions were then chosen for the
limits above, for the rig's packaging rules, and for the smallest blade-tip
error per unit of build error. Last, the whole design was re-tuned in the rig
with the real chain in place.

That re-tune cost a quarter of a point. The original ideal fold (98.05%) can
be reproduced exactly by the same chain (`runs/camreal_exact.json`), but then
the cam disc comes within 2 mm of the glass edge and the build needs ±0.05 mm.

Files: `results/cam_profile_cam.csv` (groove centre-line and both walls every
0.5 degrees), `results/cam_profile_cam.json` (all dimensions),
`results/cam_profile_cam.png` (drawing and check curves). The same three
files exist for the slower-blade version, whose cam is 265 mm across.

![Cam and follower](results/cam_profile_cam.png)

## The ten-bar (pin joints only)

Same post, arm and forearm (post 74 mm below the glass and 118 mm to the
driver's side; crank 46 mm, rod 349 mm, sweep 105 degrees; hinge 879 mm out).
The forearm is steered by a chain of five links, all carried on the primary
arm except the first rod:

1. A second pin on the motor crank (radius 108 mm) pushes a 258 mm rod.
2. The rod rocks **relay 1**, a lever pivoted on the arm 80 mm from the post
   (input arm 160 mm, output arm 204 mm).
3. A 201 mm link joins relay 1 to **relay 2**, pivoted on the arm 295 mm from
   the post (input arm 83 mm, output arm 472 mm).
4. A 1048 mm drag link joins relay 2 to an 84 mm lever on the forearm.

Each relay is pushed through the position where its output arm lines up with
the next link. At that instant the next member stops and reverses, so each
relay doubles the number of reversals: one swing of relay 1 per motor
revolution becomes two of relay 2 and four of the forearm.

Over one motor revolution the short blade does this:

1. While the arm has barely left park, it swings up the passenger-side pillar
   into the upper passenger-side corner, then folds back.
2. As the arm crosses the glass it opens again and ends the stroke lying
   along the driver-side pillar.
3. On the way back it folds, opens a third time to reach the top edge on the
   driver's side, and folds back over the long blade.
4. A last small flick near park settles it into the lower black band, where
   both blades lie stacked on the passenger side.

Because the chain starts at the motor crank and not at the car body, the fold
depends on the motor angle, not on the arm angle. The forearm therefore
follows one path while the arm goes out and another while it comes back, and
the two strokes wipe different glass.

Nine moving links, thirteen pin joints, one degree of freedom. Full
dimensions of every design are in `results/designs/*.json`.

## Coverage against build accuracy

Whatever folds the short blade quickly also magnifies dimension errors. Each
design was rebuilt 120 times at each of four error levels, with a random
error on every length and pivot coordinate (and 0.4 degrees per millimetre on
every angle), and the rig was re-run on every copy. For the cam designs the
cam keeps its cut shape while everything around it moves, and the cam itself
gets a profile error, a keying error and an off-centre bore.

| Design | See-through area | Blade-end movement for ±0.5 mm errors | Loosest level at which every copy keeps the wipers apart and on the glass |
|---|---|---|---|
| Factory-style tandem | 72.9% | 4 mm | ±0.5 mm |
| Optimised plain arms | 79.8% | 7 mm | ±0.5 mm |
| Articulated six-bar | 83.4% | 6 mm | ±0.5 mm |
| Ten-bar, relaxed build | 88.1% | 26 mm | ±0.25 mm |
| Articulated ten-bar | 91.5% | 41 mm | ±0.1 mm |
| Ten-bar, maximum coverage | 92.0% | 81 mm | ±0.05 mm |
| Cam-driven fold, slower blade | 90.8% | 32 mm | ±0.1 mm |
| Cam-driven fold | 97.8% | 37 mm | ±0.1 mm |

(Blade-end movement is the root-sum-square over all dimensions at the worst
motor angle. Levels looser than ±0.5 mm were not tested.)

* The six-bar is no more sensitive than plain arms and suits ordinary stamped
  links and ball joints.
* The ten-bars and the cam designs need machined parts and bearings without
  play. Built at ±0.25 mm, about one copy in seven of the cam design lets the
  blades touch.
* In the cam designs the largest contributions come from the cam side: where
  the follower pivot sits relative to the motor shaft, the cam profile and
  its bore. Holding just that unit to ±0.05 mm does not relax the rest: the
  other dimensions still need ±0.1 mm.
* For the ten-bar layout a tighter all-round limit (blade-end movement under
  8 mm at ±0.5 mm) was also searched. The best found wiped 81%, less than the
  six-bar.

## Drive torque

Folding the short blade several times per sweep means speeding it up and
stopping it several times per sweep. The table gives the peak torque at the
motor shaft needed for that alone, at constant motor speed.

| Design | 20 cycles/min | 45 cycles/min | 70 cycles/min |
|---|---|---|---|
| Factory-style tandem | 0.6 N·m | 2.8 N·m | 6.8 N·m |
| Optimised plain arms | 0.9 | 4.6 | 11.2 |
| Articulated six-bar | 2.0 | 10.0 | 24.3 |
| Ten-bar, relaxed build | 3.8 | 19.3 | 46.8 |
| Articulated ten-bar | 6.0 | 30.2 | 73.2 |
| Ten-bar, maximum coverage | 8.0 | 40.2 | 97.4 |
| Cam-driven fold, slower blade | 2.6 | 13.2 | 31.9 |
| Cam-driven fold | 5.1 | 25.8 | 62.4 |

* These are estimates from assumed masses: blades 0.385 kg per metre, arm
  segments 0.6 kg/m, links carried on the arm 0.4 kg/m. Rubber friction, wind
  load and the drive links below the cowl are left out. The torque grows with
  the square of the wiping speed.
* 45 cycles per minute is the legal minimum for the high speed; production
  cars run about 70.
* At 70 cycles per minute the ten-bar and the cam design need about ten times
  the factory layout's peak. I did not find a torque rating for the Civic's
  wiper motor, but this is very likely beyond it. These designs suit low
  wiping speeds unless the drive is upsized or the parts are made lighter.
* For the same coverage the cam is easier to drive than the linkage: the
  slower-blade cam design matches the ten-bar's coverage at under half its
  torque.

## How it was done

1. **Research** (`research/`, indexed in `research/README.md`): vehicle data,
   17 wiper architectures and about 80 patent notes, about 30 papers, the
   regulations, a Reddit deep dive (134 threads read) and a second prior-art
   pass. No earlier public project optimises a two-blade single-motor linkage
   for wiped area on a specific car.
2. **Windshield model** (`wipersim/windshield.py`): outline, frit band and
   3-D shape reconstructed from the NAGS glass size (952.5 x 1466.9 mm) and a
   scaled four-view drawing. The mechanics run on a flat development of the
   glass, which matches the 3-D surface to under 1%.
   See `research/06_windshield_geometry_reconstruction.md`.
3. **Test rig** (`wipersim/linkage.py`, `evaluate.py`, `robust.py`, `cam.py`):
   a mechanism is a list of ground pivots, crank pins, two-bar joints, rigid
   points and, for the cam designs, a follower whose angle is a function of
   the motor angle. For each design the rig solves a full motor revolution,
   rasterises the area each blade sweeps, and checks blade-to-blade and
   blade-to-arm clearance, blades staying on the glass, parking, transmission
   angles, the legal areas and tolerance sensitivity.
4. **Search** (`wipersim/families.py`, `optimize.py`, `ideal.py`, `blend.py`,
   scripts in `runs/`): differential evolution and CMA-ES over several
   mechanism families.

What the search showed:

* Two ordinary pivot arms top out near 80% even with the pivots free to move.
* Putting both blades on one articulated arm does better. Treating the fold
  as a free smooth function of motor angle, the layout reaches 80%, 85%, 87%,
  92% and 98% of the see-through area when the fold is limited to 1, 2, 3, 4
  and 5 harmonics.
* A drag link from a second crank pin (six-bar) gives 83.4%.
* Three eight-bar fold drives (drag link anchored on a coupler point, anchored
  on the drive rod, and one relay lever on the arm) stayed at 83 to 84% with
  sensible proportions.
* Two relay levers in series, each driven through its dead centre, reach
  92.0%. The route was: fit the ten-bar to the ideal five-harmonic fold
  (about 12 degrees rms), then optimise coverage while a fading penalty holds
  the fold near that ideal, keeping the best result at every step.
* A cam reproduces the five-harmonic fold directly. With one lever on the
  forearm the real chain lost coverage (93.5%), because that lever cannot be
  turned 120 degrees with a usable transmission angle; adding the bell crank
  restored it.
* An exact pin-jointed copy of the 98% motion exists in principle (Kempe's
  theorem), but the best published construction needs about 32 links for a
  five-harmonic motion.
* Two independent four-bar-arm wipers gave nothing valid above the plain arms
  in the runs made.

## How the constraints were read

| Constraint | Rule used |
|---|---|
| Stock blades | 650 mm and 450 mm rigid segments, attached at mid-blade |
| One motor, one direction | every point is a function of a single motor angle that only increases |
| Linkage produces the motion | links and pin joints only, except in the two cam rows, where the sweep is a linkage and the fold of the short blade is driven by a cam on the same motor shaft |
| Never touch | blades and arms are 20 mm wide bars; at least 10 mm of air between the two wipers at 1440 positions per revolution |
| Parked out of view | every part of the blades, arms and the links on the arm that lies over the glass must sit in the lower black band, with its edge clear of the see-through area. Parking on the side or top band is not accepted |
| Blades stay on the glass | blade centreline at least 12 mm inside the glass edge at all times |
| Arms and links on the arm | may cross the cowl below the glass, never the pillars or roof |
| Mechanical sanity | transmission angle at least 30 degrees in every linkage loop; cam pressure angle at most 30 degrees |

## Checks

* `python tests/test_rig.py` (12 checks): swept area against a closed-form
  annulus (within 0.3%), chart lengths against 3-D lengths (within 1%),
  crank-rocker limits, collision detection, blade length, convergence with
  resolution, legal-area sizes, tolerance measure, cam pressure angle against
  the closed form for an eccentric disc, and the cut cam returning the design
  motion.
* The viewer recomputes coverage independently in JavaScript. It agrees with
  the Python rig to 0.1 percentage point for every design.
* Legal areas A, B and C are bounded by planes tangent to the standard
  driver eye-range ellipse. They measure 0.64, 0.47 and 0.15 m2 in the model;
  NHTSA compliance reports list 0.60 to 0.68, 0.47 to 0.48 and 0.14 to 0.16 m2
  for compact sedans. Tick "legal areas" in the viewer to see them.
* `results/tolerance.json`: the build-accuracy runs above.
* `results/dynamics.json`: the drive-torque estimates above.
* `results/sensitivity.json`: changing the frit widths within their
  uncertainty, or removing the mirror patch, moves each coverage figure by at
  most 1.6 points (3 points for the factory row) and does not change the
  ranking.

## What is assumed or not modelled

* **Factory geometry.** Honda does not publish pivot positions, arm lengths
  or wipe angles. The factory row is the layout inside the photo-scaled
  ranges that sits closest to the estimate and wipes the legal areas as
  production cars do (91 / 95 / 99.5%). Other such layouts wipe 68 to 77% of
  the see-through area. An earlier estimate without the legal-area condition
  gave 64% but failed areas B and C, which the real car cannot.
* **Driver eye position.** Honda does not publish the seating reference
  point, so the eye-range ellipse is placed by assumption (370 mm left of
  centre, 1050 mm behind and 170 mm above the bottom centre of the glass).
  The legal-area percentages are close estimates, not a compliance test.
* **Glass size.** The 1544 x 1097 x 130 mm envelope supplied with the brief
  is a parts-catalogue shipping figure, so the NAGS size was used instead.
  The model fits inside that envelope.
* **Lower black band.** Taken as 105 mm tall from the drawing. Stacked
  parking uses about 102 mm of it. If the real band were 90 mm, the upper
  edge of the higher parked blade would show about 12 mm into the see-through
  area and the layout would need re-tuning.
* **Blade speed.** The short blade's tip reaches 3.0 times the factory
  blade's speed in the cam design (2.6 times in the ten-bar): about 11 m/s at
  45 cycles per minute and 17 m/s at 70 (factory: 4 and 6 m/s). The long
  blade moves at factory speed.
* **Pattern growth.** A real system's wet, high-speed pattern is usually
  about 5 degrees larger at each end than the static one. No allowance is
  made here; blades stop 12 to 14 mm inside the glass edge.
* **Cam details.** The groove drives the roller both ways, so no return
  spring is assumed. Contact stress, groove backlash, lubrication and wear
  are not assessed. The follower pivot stands over the face of the disc, so
  it has to be carried by a bracket that bridges the cam.
* **Layering of the drive.** The crank, rod, follower and drag link are
  treated as lying in separate planes. Whether they clear each other below
  the cowl was not checked, for any design.
* **Physics.** Blade pressure, wind lift, blade conformity to the 85 mm
  cross-car bow, joint play and the blade lip flipping at each reversal are
  not modelled. One post carries both blades on an 870 mm arm, so loads on
  that post are higher than on a factory pivot.
* **Packaging.** Ignored as instructed.

## Prior art

* A second blade hinged on the primary arm and steered by a link to the body
  is old: Smith US 2,787,018 (1954), Valeo FR 2 640 212, Volvo US 5,079,794,
  GM US 5,119,524, PSA FR 2 723 054. In all of them the second blade retraces
  its path on the return stroke.
* Different out and return paths from links alone: Kato US 3,422,480,
  Marchal US 4,790,046 (two offset crank pins on one motor), Daimler
  DE 37 42 635.
* One motor, two cranks, one working through a dead centre: Denso
  US 11,117,551.
* Not found in the patents or papers searched: a tip-hinged second blade
  whose fold is driven from the rotating motor shaft, by a second crank pin
  or by a cam. Cam-driven folds were not searched for specifically.
* NHTSA interpretation 9194 confirms that the wiped area is counted over the
  whole out-and-back cycle.

Details and sources: `research/02_wiper_mechanisms_and_patents.md` and
`research/08_second_pass_prior_art.md`.

## Repository layout

```
research/           sources, notes and downloaded reference material
wipersim/           windshield model, linkage solver, cam design, evaluator, optimiser, mechanism families
runs/               scripts that produced the results (and their logs); see runs/README.md
results/designs/    final verified designs (mechanism spec + metrics)
results/*.png       coverage picture for each design; cam drawings
results/*.json      tolerance, drive-torque and glass-dimension checks; cam dimensions
results/*.csv       cam groove coordinates
viewer/             interactive page (template + built index.html)
tests/              rig self-checks
```

To reproduce:

```
pip install numpy scipy numba shapely matplotlib cma
python tests/test_rig.py
PYTHONPATH=. python runs/stock_legal.py nominal    # factory-style layout that passes the legal areas
PYTHONPATH=. python runs/mirror_final.py cam       # re-verify a design at fine resolution
PYTHONPATH=. python runs/cam_report.py cam         # cam dimensions, groove coordinates, drawing
PYTHONPATH=. python runs/tolerance.py cam          # build-accuracy check
PYTHONPATH=. python runs/dynamics.py cam           # drive-torque estimate
PYTHONPATH=. python runs/sensitivity.py            # glass-dimension sensitivity
PYTHONPATH=. python runs/build_site.py             # rebuild viewer/index.html
```
