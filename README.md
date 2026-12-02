# Civic Wiper Lab

A search for the wiper mechanism that wipes the most windshield on a 2016 Honda
Civic LX sedan, with one motor that turns one way only and wipers that park
out of sight and never touch. It was run twice: first with the stock blades
(650 mm and 450 mm) parked in the lower black band, then with the blade sizes
left free and parking along the side edges allowed.

**Interactive simulation:** https://claude.ai/artifact/SEMymfjf9ZTD77PMad2xXB
(the same page is in the repo as `viewer/index.html`; open it in any browser).

## Result

**With free blade sizes: two upright blades wipe 99.4% of the see-through
area, and 100.0% in a version that needs tighter tolerances.**

* One blade of about 755 mm stands at each side edge, inside the black band.
  Each is carried across on a four-bar below the glass: it starts upright,
  leans over as it goes, and sweeps past the centreline and back.
* The two blades take turns in the middle: one is past the centreline only
  while the other is back on its own side, so the two strokes overlap and no
  strip is left between them.
* In the 100.0% version the parked blades now stand still. A dwell drive
  (a small four-bar whose coupler point runs along a circular arc) holds
  each blade within 0.65 mm of its parked position for 140 degrees of every
  motor turn; the rest of the turn is one stroke out and back. The first
  100.0% version used a toggle, and its waiting blade backed off up to 70 mm
  and came back while the other blade crossed. See
  [Holding the parked blades still](#holding-the-parked-blades-still).
* Pin joints only, one motor crank, 13 moving links. The 99.4% version keeps
  the wipers apart and on the glass when every dimension is off by up to
  ±0.5 mm. The 100.0% versions need ±0.1 mm.
* The price is size: the pivots sit up to 0.9 m below the lower edge of the
  glass and the drive levers swing wider than the car. Packaging was
  excluded from the brief.

Details are in
[Free blade sizes: two upright blades](#free-blade-sizes-two-upright-blades).

**With the stock blades**, both blades go on one arm from one post, and the
short blade folds on a hinge near the arm's tip. What folds it decides the
coverage:

* **A cam on the motor shaft: 97.8%.** The sweep still comes from a crank and
  rod; a groove cam, a follower and a bell crank fold the short blade. The
  fold is cam-driven, so it is not a pure linkage.
* **Pin joints only (ten-bar): 91.5%**, or 92.0% in a variant tuned for the
  last half point.

The factory layout wipes about 73%.

| Design | Blades | See-through area wiped | Whole glass | Legal areas A / B / C | Smallest gap between wipers | Fastest blade tip vs factory | Wipes per minute, stock-size motor on high, wet / dry | Moving links | Build accuracy needed |
|---|---|---|---|---|---|---|---|---|---|
| Factory-style tandem (estimated) | 650 + 450 mm | 72.9% | 58.7% | 91 / 95.2 / 99.5 | 12 mm | 1.0x | 59 / 50 | 5 | ±0.5 mm |
| Optimised plain arms | 650 + 450 mm | 79.8% | 67.8% | 91.7 / 97.3 / 99.9 | 13 mm | 1.0x | 56 / 44 | 5 | ±0.5 mm |
| Articulated six-bar | 650 + 450 mm | 83.4% | 72.5% | 90.4 / 92.5 / 99.6 | 13 mm | 1.1x | 54 / 45 | 5 | ±0.5 mm |
| Ten-bar, relaxed build | 650 + 450 mm | 88.1% | 75.4% | 95.6 / 98.6 / 100 | 12 mm | 2.5x | 52 / 42 | 9 | ±0.25 mm |
| Articulated ten-bar (best with stock blades and pin joints only) | 650 + 450 mm | 91.5% | 77.5% | 97.6 / 99.1 / 100 | 13 mm | 2.6x | 51 / 40 | 9 | ±0.1 mm |
| Ten-bar, maximum coverage | 650 + 450 mm | 92.0% | 77.0% | 98.6 / 99.8 / 100 | 11 mm | 2.6x | 48 / 37 | 9 | ±0.05 mm |
| Cam-driven fold, slower blade | 650 + 450 mm | 90.8% | 78.6% | 93.7 / 96.2 / 100 | 13 mm | 1.9x | 51 / 41 | 8 + cam | ±0.1 mm |
| Cam-driven fold (best with stock blades) | 650 + 450 mm | 97.8% | 83.6% | 98.5 / 99.5 / 100 | 14 mm | 3.0x | 51 / 39 | 8 + cam | ±0.1 mm |
| Upright blades, plain drive | 736 + 736 mm, side park | 94.0% | 75.6% | 94.5 / 95.0 / 100 | 12 mm | 0.6x | 58 / 50 | 9 | ±0.25 mm |
| **Upright blades, staggered strokes** (recommended) | 755 + 755 mm, side park | **99.4%** | 81.6% | 100 / 100 / 100 | 143 mm | 1.8x | 51 / 39 | 13 | ±0.5 mm |
| Upright blades, maximum coverage (toggle drive; the waiting blade backs off 70 mm) | 780 + 780 mm, side park | 100.0% | 84.3% | 100 / 100 / 100 | 35 mm | 1.6x | 52 / 39 | 13 | ±0.1 mm |
| **Upright blades, still at rest** (dwell drive) | 778 + 778 mm, side park | **100.0%** | 84.1% | 100 / 100 / 100 | 125 mm | 2.0x | 49 / 35 | 13 | ±0.1 mm |

How to read it:

* "See-through area" is the glass inside the black frit band (0.94 m2 of the
  1.25 m2 pane). It is the main score.
* The stock-blade designs park both blades inside the lower black band. The
  upright designs park one blade along each side band ("side park"). In every
  row the parked blades' edges are clear of the see-through area, the blades
  stay on the glass, and transmission angles are at least 30 degrees.
* The whole glass can never be wiped completely: blades have to stay 12 mm
  inside its edge, and the black band is where they park.
* The 100.0% rows are 99.98% (toggle drive) and 99.96% (dwell drive) at the
  finest resolution checked (2 mm grid, 1440 motor positions).
* Legal areas are the US FMVSS 104 vision areas; the rule asks for 80 / 94 /
  99% wiped. The six-bar falls short on area B (92.5%); every other row
  passes.
* Wipes per minute come from a force model of every design driven by a
  typical passenger-car wiper motor. The legal minimum on high is 45, tested
  on wet glass. All designs reach it. The maximum-coverage ten-bar and the
  still-at-rest upright design fail the rule that low and high be 15 apart
  (13.9 and 14.6).
* Build accuracy is the loosest error level at which every randomly mis-built
  copy keeps the wipers apart and on the glass.
* More coverage costs slower wiping with the same motor and much larger
  forces in the arms and joints, and in most designs tighter dimensions. See
  [Coverage against build accuracy](#coverage-against-build-accuracy) and
  [Forces and physics](#forces-and-physics).

![Upright blades, staggered strokes](results/twin_toggle.png)

![Cam-driven fold](results/cam.png)

Blue is the area wiped by one blade (the driver-side blade in the upright
designs, the 650 mm blade in the stock-blade ones), orange by the other,
purple by both, red is see-through glass that is never wiped. Thick lines show
the parked position. `results/` holds the same picture for every design.

## Free blade sizes: two upright blades

The second round dropped two restrictions: blades may be any size, and a
blade may park standing along a side edge, inside the side black band. The
other rules stayed: the wipers never touch, nothing parked lies over the
see-through area, blades stay on the glass, and one motor turning one way
drives everything through links and pin joints.

**What the freedom is worth, before any mechanism** (ideal motions,
`runs/single_blade_bound.py`, `runs/twin_bound.py`,
`runs/twin_stagger_bound.py`):

| Layout | Most it can wipe |
|---|---|
| One upright blade on an arm pivoted below the glass | 87.0% |
| Two mirror-image upright blades that meet in the middle, 30 mm apart | 97.1% |
| The same two blades taking turns in the middle | 100.0% |

* One blade cannot do it alone from below. The two side edges lean inward
  and would meet about 4 m above the bottom of the glass, so a blade that
  lies along one pillar and later along the other has to turn about a point
  far above the roof. With pivots below the glass, no four-bar that passes
  through those positions was found (`runs/mast_seed.py`).
* Two blades, one per side, each need only half of that turn. If they meet in
  the middle they must stop short of each other, which leaves a strip down
  the centreline.
* If they take turns, each can sweep past the centreline while the other is
  out of the way, and nothing is left over.

**The mechanism** (`TwinToggle` in `wipersim/families.py`; numbers for the
recommended version)

* **Carrier.** Each blade is fixed by its lower end to a carrier bar. The
  carrier rides on two arms: a 647 mm main arm and a 181 mm control arm, on
  body pivots 0.9 m and 0.7 m below the lower edge of the glass. Arms, carrier
  and body form a four-bar. It stands the blade along its pillar at rest (80
  degrees from horizontal), then carries it across and tips it over to 43
  degrees, so that its upper end reaches 480 mm past the centreline.
* **Drive.** One motor crank works both sides. On each side a rod rocks an
  intermediate lever, and a 445 mm link joins that lever to a lever on the
  main arm.
* **Toggle.** The intermediate lever and the link line up when the blade is
  at its pillar. Near that position the blade hardly moves while the crank
  keeps turning: for 183 degrees of every crank revolution a blade is within
  20 mm of its rest position. The toggle also makes the rest position
  insensitive to build errors.
* **Taking turns.** The driver-side drive is set 50 degrees of crank rotation
  ahead of the park angle and the passenger-side drive 50 degrees behind it.
  The driver-side blade is furthest across 128 degrees after park and the
  passenger-side blade 231 degrees after park. The wipers never come closer
  than 143 mm.
* **Parking.** At the park angle both blades stand along their side edges with
  their edges 5 mm outside the see-through area.
* **Count.** 13 moving links (the crank, and per side a rod, an intermediate
  lever, a link, the main arm, the control arm and the carrier with its
  blade) and 19 pin joints.

**Versions**

| Version | See-through area | Blades | Moving links | Build accuracy needed | Wipes per minute, stock-size motor on high, wet / dry | Largest joint force, running |
|---|---|---|---|---|---|---|
| Plain drive (no toggle; blades meet in the middle) | 94.0% | 2 x 736 mm | 9 | ±0.25 mm | 58 / 50 | 0.3 kN |
| **Staggered strokes** (recommended) | **99.4%** | 2 x 755 mm | 13 | ±0.5 mm | 51 / 39 | 4.1 kN |
| Staggered strokes, maximum coverage | 100.0% | 2 x 780 mm | 13 | ±0.1 mm | 52 / 39 | 2.4 kN |
| **Maximum coverage, still at rest** (dwell drive) | **100.0%** | 2 x 778 mm | 13 | ±0.1 mm | 49 / 35 | 1.9 kN |

* **Plain drive.** Each carrier is rocked straight from the crank by a rod,
  as in an ordinary wiper. The blades stay within 13 degrees of upright,
  arrive in the middle together and stop 12 mm apart. A wedge down the
  centreline, 25 to 95 mm wide, stays dry, and so do two crescents along the
  bottom edge, where the blades lift mid-stroke. Blades move at 0.6 times the factory
  tip speed and the forces are those of a factory system. Without the
  toggle the rest position follows every build error: at ±0.25 mm a parked
  blade can show by up to 13 mm.
* **Staggered strokes.** Tuned with random build errors inside the
  objective, so it gives up 0.6 points for margins: small patches beside the
  mirror patch at the top and slivers along the bottom edge stay dry.
* **Maximum coverage.** The same mechanism with the margins used up. It wipes
  everything, but the parked blades sit exactly at the edge of the black
  band, and at ±0.1 mm a parked blade can show by up to 9 mm. Its toggles
  are driven past their dead centre, so while one blade crosses the middle
  the other backs off up to 70 mm from its pillar and comes back.
* **Still at rest.** The maximum-coverage carrier with a dwell drive in
  place of the toggle: the waiting blade stays within 0.65 mm of its parked
  position. See [Holding the parked blades still](#holding-the-parked-blades-still).

All four have every body pivot within 0.9 m of the lower glass edge. Without
that limit the same searches gave the same coverage with larger mechanisms
(`runs/toggle_a*.json`, `runs/toggle_c6.json`, `runs/twin_p4.json`).

**What it costs, and what to check on a real car**

* **Space.** Pivots up to 0.9 m below the lower edge of the glass, and drive
  levers that swing out to 1.16 m either side of the centreline. The car is
  0.90 m wide each side. The brief excluded packaging; a production cowl has
  nothing like this room.
* **Forces.** The moving parts weigh 5.7 kg against 1.6 kg for the factory
  system. Joints see up to 4.1 kN and the main arm's hub carries 198 N·m
  (factory: 0.4 kN and 15 N·m). With the stock-size motor it wipes 51 times a
  minute on wet glass, which meets the legal 45; with the faster motor the
  gearbox peaks exceed the motor's stall rating. See
  [Forces and physics](#forces-and-physics).
* **Side band width.** The side black band is taken as 35 mm wide from the
  drawing. A parked blade, treated as a 20 mm bar with its centre-line at
  least 12 mm inside the glass edge, needs 22 mm of it. On a narrower band
  the parked blades would show.
* **Seen from the driver's seat.** A parked blade stands off the glass, so
  from the driver's eye it hides glass beyond its footprint
  (`runs/pillar_park_view.py`). A 25 mm tall blade parked on the driver's
  side shows about 4 mm over clear glass. On the passenger side it shows
  about 41 mm, reaching the edge of legal areas A and B. The same measure
  gives 62 mm for the upper blade parked in the lower band in the stock-blade
  designs.
* **Curved glass.** The mechanics are solved on the flattened glass. Across
  a stroke the glass under a blade turns by about 15 degrees (12 in the
  plain-drive version). A carrier that holds the blade square to the glass
  at mid-stroke leaves it 6 to 8 degrees off at the ends, close to the
  roughly 10 degrees at which blades are reported to chatter.
* **Left and right are not exact mirror images in time.** Both rods come
  from one crank, so the passenger-side stroke is timed slightly differently
  from the driver-side one. The rig checks the real motion of both.

**Other free-size layouts tried**

* Two ordinary pivot arms with free blade lengths, parked in the lower band
  (`SimpleArmsFree`, `runs/plainfree_*.json`): 84.6% with a 788 mm and a
  250 mm blade, against 79.8% with the stock blades. It wipes only 92% of
  legal area C (99% required) and was not taken further.
* The staggered mechanism tuned for ±0.25 mm instead of ±0.5 mm
  (`runs/toggle_m.json`): 99.6%.

![Upright blades, maximum coverage](results/twin_max.png)

## Holding the parked blades still

The toggle drive of the maximum-coverage upright design is driven past its
dead centre, which buys the last half point of coverage. In the simulation
that shows as a wiggle: while one blade crosses the middle, the other backs
off up to 70 mm from its pillar and comes back. It is within 1 mm of its
parked position for only 3 degrees of each motor turn. The dwell drive
replaces the toggle and keeps everything else: the same arms, carrier bars
and blades, the same pin joints only, the same 13 moving links.

![How still the parked blades are](results/rest_motion.png)

**How it works** (`TwinDwell` in `wipersim/families.py`)

* On each side a small four-bar hangs off the motor crank: a 69 mm crank, a
  291 mm coupler and a 276 mm rocker. The rocker pivots 525 mm below the
  glass and 32 mm from the centreline; the motor sits on the centreline,
  309 mm below.
* A point on the coupler, 556 mm from the crank pin, traces a closed curve.
  For 140 degrees of every crank turn that curve follows a circular arc very
  closely.
* A 284 mm link joins that point to a 153 mm lever on the main arm. The link
  is exactly as long as the arc's radius, and at park the lever's pin sits at
  the arc's centre. While the coupler point runs along the arc, the link only
  swings about that pin, so the arm cannot move. Outside the window the
  point leaves the circle, pulls the lever and sends the blade across.
* The passenger-side four-bar does at motor angle -φ what the driver-side
  one does at +φ. The driver-side blade rests from 25 degrees before the park
  angle to 115 degrees after it, the passenger-side blade from 115 degrees
  before to 25 degrees after. Both rest at the park angle.
* Outside its rest window each blade makes one stroke out and back: its arm
  reverses twice per motor turn, against four times with the toggle drive
  (stroke plus back-off). The strokes overlap in time but the blades take
  turns in the middle: the passenger-side blade is past the centreline from
  102 to 175 degrees after park, the driver-side blade from 185 to 258. The
  other blade is then near its pillar, leaving or coming back, and the two
  never come closer than 125 mm.
* 13 moving links (the crank, and per side a coupler, a rocker, a link, the
  main arm, the control arm and the carrier with its blade) and 19 pin
  joints, as in the toggle version.

**How it was found.** A direct search over the drive's ten dimensions got
stuck at 19 mm of rest movement, so the synthesis was split in three stages:

1. `runs/dwell_arc.py`: four-bars at unit crank length whose coupler point
   stays on a circle over the rest window and moves off it to one side only
   during the rest of the turn. The best found strays from its circle by
   0.05% of how far it moves off it.
2. `runs/dwell_place.py`: that four-bar scaled, turned about the motor shaft
   and timed against the arm. The link length and the lever are not free:
   they follow from the circle, so every candidate has the dwell built in.
3. `runs/free_polish.py TwinDwell`: all 22 dimensions polished in the full
   rig, with the rest movement held under 0.7 mm and a cap on blade-tip
   speed.

**Results** (`runs/rest_motion.py`, `results/rest_motion.json`)

| | Toggle drive (maximum coverage) | Dwell drive (still at rest) |
|---|---|---|
| See-through area wiped | 100.0% (99.98%) | 100.0% (99.96%) |
| Largest movement of a parked blade while the other wipes | 70 mm | 0.65 mm |
| Part of each motor turn a parked blade stays within 1 mm | 3 degrees | 143 degrees |
| Same movement, 100 copies built to ±0.1 mm: median / worst | 70 / 73 mm | 2.6 / 8.4 mm |
| Same, built to ±0.25 mm | 70 / 77 mm | 5.5 / 20 mm |
| Closest approach of the two wipers | 35 mm | 125 mm |
| Build accuracy needed to keep the wipers apart and on the glass | ±0.1 mm | ±0.1 mm |
| Drive parts reach out to (car: 0.90 m each side) | 1.12 m each side | 0.75 m each side |
| Fastest blade tip, against the factory layout | 1.6x | 2.0x |
| Wipes per minute, stock-size motor: high wet / high dry / low wet | 52 / 39 / 36 | 49 / 35 / 35 |
| Peak torque through the gearbox, high, wet | 10.6 N·m (0.41 of stall) | 23.0 N·m (0.89 of stall) |
| Moving mass; largest joint force, running | 5.65 kg; 2.4 kN | 4.74 kg; 1.9 kN |

**What it costs, and what was tried**

* **A faster stroke.** Each stroke has to fit into the 220 degrees of the
  turn that are left, so the blades move faster and the motor works harder
  as each blade stops and reverses. With the stock-size motor it still wipes
  49 times a minute on wet glass (45 required), but high and low come out
  14.6 apart, just short of the legal 15. On tacky glass it stalls on high.
  A stronger motor would fix both. A version with a tighter tip-speed cap
  (`runs/dwell_s2.json`) passes the spacing (50.3 and 35.0 a minute), but
  wipes 99.9% and lets the wipers pass only 10.5 mm apart. Shorter rest
  windows (100 and 120 degrees) would leave more time for the stroke, but no
  four-bar was found that holds its circle well enough over them.
* **Stillness depends on build accuracy.** A build error in the small
  four-bar bends the arc, and the arm then moves a little while it rests.
  The largest effects come from where the coupler point sits on the coupler,
  the rocker's length, and the positions of the rocker pivot and the motor.
  The link and lever matter much less. Built to ±0.1 mm, the accuracy this
  layout needs anyway, the median copy moves 2.6 mm while parked and the
  worst 8.4 mm, against 70 mm for every copy of the toggle version. Putting
  this sensitivity into the objective halves it (median 1.1 mm, worst
  2.3 mm, `runs/dwell_q1.json`), but makes the drive larger and faster and
  lets the wipers pass 13 mm apart; it was not adopted.
* **The first dwell version** (`runs/dwell_r140m.json`), polished without
  the speed cap, rests just as still (0.67 mm), with torque peaks at the
  motor's stall rating and high and low only 14.3 apart.
* Everything else is as for the toggle version: the same carrier, pivots
  0.8 m below the glass, the same sight lines past the parked blades (the
  passenger-side one shows 47 mm over clear glass from the driver's eye for
  a 25 mm tall blade), and the same ±0.1 mm build accuracy.

![Upright blades, still at rest](results/twin_still.png)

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
| Contact stress, roller on groove wall (12 mm wide roller, steel on steel) | 553 MPa running, 1.15 kN contact force | about 1.3-1.6 GPa for hardened steel; too high for plain aluminium |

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
gets a profile error, a keying error and an off-centre bore. For the upright
designs the errors go on every drawing dimension separately (each pivot
coordinate, bar length, lever radius and lever angle, the crank radius and
its phase: 38 dimensions in the plain-drive version, 50 in the staggered
ones and in the dwell-drive version), because their design parameters each
place several parts at once.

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
| Upright blades, plain drive | 94.0% | 20 mm | ±0.25 mm |
| Upright blades, staggered strokes | 99.4% | 67 mm | ±0.5 mm |
| Upright blades, maximum coverage | 100.0% | 78 mm | ±0.1 mm |
| Upright blades, still at rest | 100.0% | 56 mm | ±0.1 mm |

(Blade-end movement is the root-sum-square over all dimensions at the worst
motor angle. Levels looser than ±0.5 mm were not tested.)

* The staggered upright design passes at ±0.5 mm even though its blade ends
  move a lot. Most of that movement is a shift in timing along a path that is
  safe anyway: the wipers are 143 mm apart at their closest. It was polished
  with twelve fixed sets of random build errors inside the objective
  (`MC_T`, `MC_N` in `runs/free_polish.py`), so it was pushed away from the
  failures that matter and not from movement as such.
* For the designs that park on the 35 mm side bands, a second question is
  whether a parked blade still hides. In the staggered design the worst copy
  at ±0.5 mm shows a blade edge 3 mm into the see-through area, and none
  shows at ±0.25 mm. The plain-drive version shows up to 13 mm at ±0.25 mm
  and the maximum-coverage versions up to 9 mm (toggle drive) and 7 mm
  (dwell drive) at ±0.1 mm. A real installation
  sets the rest position when the arms are clamped to their shafts; the model
  gives no credit for that.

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

## Forces and physics

Every design was run through a force model (`wipersim/dynamics.py`,
`wipersim/strength.py`, `runs/physics.py`). The parameters come from
measurements on real wiper parts, collected with their sources in
`research/09_forces_and_physical_parameters.md`.

**What is modelled**

* **Parts.** Every part is a rigid body with its own mass and inertia: blades
  0.29 kg per metre (a 650 mm blade weighs about 0.19 kg), arms 0.55 kg/m plus
  a 0.15 kg head, 15 g per joint, an 8 mm aluminium cam disc, and steel-tube
  rods sized from the loads (below).
* **Blade friction.** It is spread along each blade and acts against the
  local sliding direction. The arm presses the long blade with 10 N and the
  short one with 6.5 N. The friction coefficient depends on sliding speed:
  * wet: 0.6 near standstill, falling to 0.25;
  * dry: 1.43 near standstill, falling to 1.1;
  * tacky (the worst case): 1.5.

  The higher value near standstill also stands in for the rubber lip
  flipping over at each reversal.
* **Gravity and wind.** Gravity acts along the glass (26° from horizontal).
  Airflow runs up the glass at highway speed: on the long blade, up to 15 N
  of drag and 7 N of lift at 160 km/h.
* **Joint friction** in every pin (friction coefficient 0.15, 5 mm radius).
* **Motor.** A typical passenger-car front wiper motor: Bosch CEP class, 63:1
  worm gear, stall 30 / 23 N·m and no-load about 35 / 56 rpm at 12 V (low /
  high), run at 13.5 V. The armature's inertia is included. The worm gear
  passes 50% of the power when the motor drives and 10% when the load drives
  the motor.
* **Faster motor.** The same motor geared 1.22 times faster, which gives the
  factory-style layout production wiping speeds.

For each design the motor is started from park and run until its speed
settles, on low and high, on wet, dry and tacky glass, and at 110 km/h. Every
joint and link force over the revolution then follows from the
Newton-Euler equations of every part. Next the rods are sized as steel tubes,
and the whole run is repeated with the sized rod masses.

**How the model was checked** (`tests/test_dynamics.py`, 11 checks)

* Motor torque is computed two independent ways: from the forces on every
  part, and from the energy balance. They agree to within one part in 10^8
  for every design, at constant and at varying speed.
* Closed-form cases: a crank turning in gravity, a blade spinning about its
  middle, and a motor running against a constant load (its straight
  torque-speed line).
* The drive-rod force of a four-bar matches, within 0.1%, the force found from
  the power balance of the arm alone.
* Ground reactions plus loads equal the rate of change of total momentum.
* The time integration with the motor agrees, within 1%, with the force model
  fed the same speed profile.
* Results change by under 0.5% between 1440 and 2880 steps per revolution.
* Joint friction adds exactly the power lost in the joints.
* A frozen blade takes exactly the stall torque.

**Factory-style layout against published measurements**

| Quantity | Model | Published |
|---|---|---|
| Friction torque at the motor output, wet glass, low speed | 1.3 N·m average, 2.2 N·m peak | "below about 1 N·m" wet (ASMO/Denso patent CN101070062B) |
| Same, half-dried glass | between the wet and dry rows | 2 to 3 N·m (same patent) |
| Same, dry glass | 4.7 N·m average, 8.0 N·m peak | no published figure found |
| Same, tacky glass, peak | 10.9 N·m | 9 to 13 N·m, estimated from measured friction (research/09) |
| Low speed when the motor is geared to give 70 on high | 46 wipes per minute | production cars: 68 to 84 on high, 45 to 54 on low (NHTSA compliance reports) |
| Average speed of the blade centre | 1.0 m/s at 38 /min, 1.5 m/s at 59 /min | 0.5 to 0.7 m/s slow, 0.9 to 1.2 m/s fast on five production cars (Bódai 2012) |

The last row does not agree: the measured blade speeds are lower than the
model's. Bódai does not give the wiping frequencies, so the two cannot be
compared like for like.

**Speeds and legal frequencies.** The legal frequency test is run on wet
glass: at least 45 wipes per minute on high, and a lower speed at least 20
and at least 15 below the high one.

| Design | See-through area | Stock-size motor, high, wet | High, dry | Low, wet | Legal | Faster motor, high / low, wet |
|---|---|---|---|---|---|---|
| Factory-style tandem | 72.9% | 59 | 50 | 38 | yes | 70 / 46 |
| Optimised plain arms | 79.8% | 56 | 44 | 37 | yes | 65 / 44 |
| Articulated six-bar | 83.4% | 54 | 45 | 36 | yes | 62 / 43 |
| Ten-bar, relaxed build | 88.1% | 52 | 42 | 36 | yes | 58 / 42 |
| Articulated ten-bar | 91.5% | 51 | 40 | 35 | yes | 56 / 41 |
| Ten-bar, maximum coverage | 92.0% | 48 | 37 | 34 | no: low and high only 13.9 apart | 53 / 40 (12.9 apart, fails) |
| Cam-driven fold, slower blade | 90.8% | 51 | 41 | 35 | yes | 57 / 41 |
| Cam-driven fold | 97.8% | 51 | 39 | 35 | yes | 57 / 41 |
| Upright blades, plain drive | 94.0% | 58 | 50 | 38 | yes | 68 / 45 |
| Upright blades, staggered strokes | 99.4% | 51 | 39 | 35 | yes | 57 / 41 |
| Upright blades, maximum coverage | 100.0% | 52 | 39 | 36 | yes | 59 / 42 |
| Upright blades, still at rest | 100.0% | 49 | 35 | 35 | no: low and high only 14.6 apart | 55 / 40 (14.9 apart, fails) |

**Torque and current**

| Design | Speed change within a wipe (high, wet) | Peak torque through the gearbox, stock motor, high, wet / dry | Same, faster motor, wet | If the speed were held at exactly 70 /min, wet | Peak current, high, dry |
|---|---|---|---|---|---|
| Factory-style tandem | ±7% | 3.5 / 7.8 N·m (0.14 / 0.30 of stall) | 4.5 N·m (0.21 of stall) | 5 N·m | 7.6 A |
| Optimised plain arms | ±12% | 5.6 / 11.8 N·m (0.22 / 0.46) | 6.5 N·m (0.31) | 8 N·m | 11.5 A |
| Articulated six-bar | ±18% | 13.3 / 11.4 N·m (0.51 / 0.44) | 17.4 N·m (0.83) | 17 N·m | 11.1 A |
| Ten-bar, relaxed build | ±25% | 12.9 / 14.6 N·m (0.50 / 0.57) | 16.5 N·m (0.78) | 47 N·m | 13.0 A |
| Articulated ten-bar | ±28% | 12.8 / 16.2 N·m (0.50 / 0.63) | 13.6 N·m (0.65) | 74 N·m | 15.3 A |
| Ten-bar, maximum coverage | ±29% | 19.5 / 16.9 N·m (0.75 / 0.65) | 19.3 N·m (0.92) | 102 N·m | 15.5 A |
| Cam-driven fold, slower blade | ±21% | 16.1 / 12.7 N·m (0.62 / 0.49) | 21.8 N·m (1.03) | 27 N·m | 12.3 A |
| Cam-driven fold | ±28% | 18.5 / 15.7 N·m (0.71 / 0.61) | 23.6 N·m (1.12) | 61 N·m | 15.0 A |
| Upright blades, plain drive | ±10% | 5.1 / 8.9 N·m (0.20 / 0.35) | 6.7 N·m (0.32) | 7 N·m | 8.7 A |
| Upright blades, staggered strokes | ±29% | 20.9 / 17.2 N·m (0.81 / 0.66) | 24.5 N·m (1.16) | 48 N·m | 16.7 A |
| Upright blades, maximum coverage | ±24% | 10.6 / 17.0 N·m (0.41 / 0.66) | 12.8 N·m (0.60) | 31 N·m | 16.6 A |
| Upright blades, still at rest | ±31% | 23.0 / 20.4 N·m (0.89 / 0.79) | 26.2 N·m (1.24) | 58 N·m | 20.0 A |

**Loads on the parts**

| Design | Moving mass | Largest joint force, running | Largest joint force, blade frozen at stall | Arm pivot shaft torque | Rod tubes (steel) | Share of drive torque lost in the joints |
|---|---|---|---|---|---|---|
| Factory-style tandem | 1.61 kg | 424 N | 2109 N | 15 N·m | 8×1, 10×1 mm | 8% |
| Optimised plain arms | 2.02 kg | 805 N | 2160 N | 31 N·m | 8×1, 12×1 mm | 10% |
| Articulated six-bar | 1.78 kg | 1492 N | 2121 N | 67 N·m | 8×1, 10×1 mm | 10% |
| Ten-bar, relaxed build | 2.31 kg | 1880 N | 2013 N | 72 N·m | 6×1, 8×1, 12×1 mm | 15% |
| Articulated ten-bar | 2.46 kg | 3138 N | 2439 N | 101 N·m | 6×1, 10×1, 12×1 mm | 31% |
| Ten-bar, maximum coverage | 3.51 kg | 11558 N | 3260 N | 333 N·m | 10×1, 16×1.5 mm | 37% |
| Cam-driven fold, slower blade | 3.61 kg | 4229 N | 3368 N | 98 N·m | 6×1, 10×1, 14×1.5 mm | 23% |
| Cam-driven fold | 6.25 kg | 2470 N | 2458 N | 55 N·m | 6×1, 10×1, 12×1 mm | 21% |
| Upright blades, plain drive | 4.27 kg | 328 N | 1600 N | 40 N·m | 8×1, 14×1.5 mm | 6% |
| Upright blades, staggered strokes | 5.69 kg | 4077 N | 2875 N | 198 N·m | 6×1, 10×1, 14×1.5, 18×1.5 mm | 12% |
| Upright blades, maximum coverage | 5.65 kg | 2395 N | 2973 N | 96 N·m | 10×1, 12×1, 14×1.5, 20×2 mm | 13% |
| Upright blades, still at rest | 4.74 kg | 1895 N | 1908 N | 146 N·m | 6×1, 8×1, 14×1.5 mm | 11% |

Moving mass includes the cam disc (4 kg in the cam design). Rods are sized
for a safety factor of 3 against buckling under running loads and 1.5 with a
blade frozen at stall. The frozen-blade case holds one blade at mid-stroke
while the motor delivers its stall torque. The EU rules test this: arms held
at mid-cycle for 15 seconds.

**What the physics changes**

* **Every design can be driven by a stock-size motor** and meets the legal
  frequencies on wet glass, except the maximum-coverage ten-bar. Its low and
  high speeds come out under 15 apart.
* **The articulated designs wipe more slowly with the same motor:** 51 to 54
  per minute on high against 59 for the factory layout (wet), and 39 to 45
  against 50 on dry glass. The speed also swings by up to ±28% within each
  wipe.
* **Holding the speed exactly constant would take far more torque.** The
  earlier version of this report assumed it: 61 N·m for the cam design and
  74 N·m for the ten-bar at 70 per minute. A real motor slows while the short
  blade is being swung, and its spinning armature carries the load through.
  So the gearbox actually sees 13 to 24 N·m peaks, half to all of the
  motor's stall rating (the factory layout uses a third or less). With the
  faster motor the cam design's peaks exceed the stall rating (1.12 times),
  so its gearbox would need a higher rating than a factory one.
* **The arm and its pivot shaft carry much more than a factory arm:** 55 N·m
  in the cam design and 101 N·m in the ten-bar, against 15 N·m. Most of it is
  the forearm's reaction at the hinge 0.87 m out. A 10 mm steel shaft carries
  about 30 N·m, so the pivot shaft, the arm root and the post need to be
  several times stronger than the factory parts.
* **Joint forces are larger too:** up to 3.1 kN running in the ten-bar and
  2.5 kN in the cam design, against 0.4 kN in the factory layout. With a
  frozen blade every layout sees 2 to 3.4 kN.
* **The maximum-coverage ten-bar is impractical.** It reaches 11.6 kN near a
  relay's dead centre, on top of its ±0.05 mm build accuracy.
* **Joint friction** takes 8% of the drive torque in the factory layout and
  21 to 31% in the cam design and the ten-bar, because their joints carry
  larger forces.
* **The cam must be steel, or have a steel track.** Its groove sees up to
  553 MPa contact stress. Hardened steel takes 1.3 to 1.6 GPa; plain
  aluminium does not.
* **Wind is not a problem.** No blade lifts off at 160 km/h with the nominal
  arm forces: peak lift is 7 N against 10 N on the long blade, and 4.8 N
  against 6.5 N on the short one.
* **Between the two high-coverage designs, the cam design is gentler on its
  arm:** about half the ten-bar's pivot torque and a smaller running joint
  force. It pays for that with 4 kg of cam disc at the motor and a gearbox
  loaded closer to its rating.

* **The upright designs.** Their blades are longer (press force 10.3 to
  10.9 N each, against 10 N and 6.5 N for the stock pair) and their carriers
  are heavy. The plain-drive version is as gentle as a factory system: 58
  wipes a minute on wet glass and joint forces of 0.3 kN. The staggered
  version squeezes each stroke into part of the revolution, so its forces
  are of the same order as the ten-bar's: 4.1 kN in the joints, 198 N·m
  through the hub that joins the main arm to its drive lever, and gearbox
  peaks of 0.8 of the stall rating. With the faster motor the peaks exceed
  the rating (1.16 times). Its low and high speeds are 15.4 wipes a minute
  apart, just inside the legal 15. On tacky glass it slows to 27 wipes a
  minute on high but does not stall with the stock-size motor.
* **The still-at-rest upright design** fits each stroke into the 220 degrees
  of the turn its dwell leaves, so its blades stop and reverse harder: speed
  swings of ±31% within a wipe, gearbox peaks of 0.89 of the stall rating
  (1.24 with the faster motor), and high and low 14.6 apart, just short of
  the legal 15. On tacky glass the stock-size motor stalls on high. Its
  joints see less than the toggle versions' (1.9 kN running) and its moving
  parts are lighter (4.7 kg), because its drive levers are short.

![Torque and speed over one wipe, cam design](results/physics_cam.png)

![Torque and speed over one wipe, upright blades](results/physics_twin_toggle.png)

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
5. **Force model** (`wipersim/dynamics.py`, `strength.py`, `runs/physics.py`):
   inverse and forward dynamics of every design with a motor and worm gear,
   joint and link forces, strength sizing; see
   [Forces and physics](#forces-and-physics).
4. **Search** (`wipersim/families.py`, `optimize.py`, `ideal.py`, `blend.py`,
   scripts in `runs/`): differential evolution and CMA-ES over several
   mechanism families.
6. **Second round, free blade sizes** (`TwinMast`, `TwinToggle` and
   `SimpleArmsFree` in `wipersim/families.py`; `runs/twin_*.py`,
   `runs/toggle_seed.py`, `runs/free_polish.py`): upper bounds for upright
   blades first, then seeds by three-position synthesis, then polishing in
   the rig with random build errors inside the objective. See
   [Free blade sizes: two upright blades](#free-blade-sizes-two-upright-blades).

What the stock-blade search showed:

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

## Upright blades with the stock blade sizes

This is the earlier look at the same idea with the 650 mm and 450 mm blades
kept: two blades standing upright, parked one at each side edge and sliding
sideways toward the middle (`runs/sliding_blades.py`). The motion is taken as
ideal, so these are upper bounds. With the blade sizes free the idea works
much better, and a real linkage for it is in
[Free blade sizes: two upright blades](#free-blade-sizes-two-upright-blades).

* **Both blades slide to the middle at the same time: at most 71.2%**, below
  the factory layout. The blades are shorter than the windshield is tall (650
  and 450 mm against about 800 mm of see-through glass), so strips stay dry
  above and below them. They also cannot both reach the centreline without
  touching.
* **The blades cross one at a time** (one travels right across while the
  other waits at its edge): **up to 97.5%**. The 650 mm blade wipes the upper
  band and the 450 mm blade the lower one. But each blade has to travel about
  1.3 m in a straight line and then wait half a cycle, which needs rails or a
  very large straight-line linkage plus a dwell mechanism. And the whole blade
  moves at 4 to 6 m/s at legal wiping speeds, several times the factory
  blade's speed at its centre.
* **The glass curves across the car.** A blade kept parallel to itself while
  it slides sits up to 12 degrees off the glass normal at the edges. That is
  beyond the roughly 10 degrees at which blades are reported to start
  chattering and jumping, so the carrier would also have to twist the blade
  as it moves.
* **Parking at the side edges** (`runs/pillar_park_view.py`): from the
  driver's eye, a 25 mm tall blade parked along the driver-side pillar stays
  hidden behind the black band. On the passenger side it shows 35 mm over
  clear glass (63 mm for a 40 mm blade), partly inside legal areas A and B.

![Sliding blades](results/sliding_blades.png)

## How the constraints were read

| Constraint | Rule used |
|---|---|
| Blades | Stock-blade round: 650 mm and 450 mm rigid segments, attached at mid-blade. Free-size round: any length (up to 1000 mm in the searches), attached anywhere along the blade |
| One motor, one direction | every point is a function of a single motor angle that only increases |
| Linkage produces the motion | links and pin joints only, except in the two cam rows, where the sweep is a linkage and the fold of the short blade is driven by a cam on the same motor shaft. The free-size designs use pin joints only |
| Never touch | blades and arms are 20 mm wide bars; at least 10 mm of air between the two wipers at 1440 positions per revolution |
| Parked out of view | Stock-blade round: every part of the blades, arms and the links on the arm that lies over the glass must sit in the lower black band, with its edge clear of the see-through area. Free-size round: the same, on any black band, so a blade may stand along a side edge (the side band is 35 mm wide in the model and a parked blade is treated as a 20 mm bar) |
| Blades stay on the glass | blade centreline at least 12 mm inside the glass edge at all times |
| Arms and links on the arm | may cross the cowl below the glass, never the pillars or roof |
| Mechanical sanity | transmission angle at least 30 degrees in every linkage loop; cam pressure angle at most 30 degrees |

## Checks

* `python tests/test_rig.py` (16 checks): swept area against a closed-form
  annulus (within 0.3%), chart lengths against 3-D lengths (within 1%),
  crank-rocker limits, collision detection, blade length, convergence with
  resolution, legal-area sizes, tolerance measure, cam pressure angle against
  the closed form for an eccentric disc, the cut cam returning the design
  motion, side-band parking accepted only when asked for, each drawing-level
  build error moving exactly the part it belongs to, the toggle drive
  coming to rest at the pillar, and the dwell drive holding the arm still
  over its rest window (the coupler point on its circle, the lever's pin at
  the circle's centre, the arm turning less than 0.06 degree).
* `results/rest_motion.json`: how far each parked upright blade moves while
  the other wipes, nominal and in copies built to ±0.1 and ±0.25 mm.
* The viewer recomputes coverage independently in JavaScript. It agrees with
  the Python rig to 0.1 percentage point for every design.
* Legal areas A, B and C are bounded by planes tangent to the standard
  driver eye-range ellipse. They measure 0.64, 0.47 and 0.15 m2 in the model;
  NHTSA compliance reports list 0.60 to 0.68, 0.47 to 0.48 and 0.14 to 0.16 m2
  for compact sedans. Tick "legal areas" in the viewer to see them.
* `results/tolerance.json`: the build-accuracy runs above.
* `python tests/test_dynamics.py` (11 checks): the force model, see
  [Forces and physics](#forces-and-physics).
* `results/physics.json`: every number in the force tables, with the
  parameters used; `results/physics_<design>.png`: torque and speed over a
  wipe.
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
* **"Parked out of view" is checked on the flat development of the glass.**
  A blade stands 25 to 40 mm off the glass. Seen from the driver's eye across
  the steeply raked bottom of the windshield, a blade parked in the lower
  black band rises 62 to 97 mm above the band, about 4 to 6 degrees below eye
  level and inside legal area A (`runs/pillar_park_view.py`). This applies to
  every design that parks in the lower band, the factory-style one included.
  On the real car the back edge of the hood hides much of this (the Civic's
  blades park partly below it), and the model has no hood. A 3-D check
  against the hood line would settle it. The upright designs park on the
  side bands instead: there a 25 mm tall blade shows 4 to 10 mm on the
  driver's side and 41 to 48 mm on the passenger side, and nothing on the car
  hides it.
* **Side black band.** Taken as 35 mm wide from the drawing. The upright
  designs park their blades on it and need at least 22 mm.
* **Lower black band.** Taken as 105 mm tall from the drawing. Stacked
  parking uses about 102 mm of it. If the real band were 90 mm, the upper
  edge of the higher parked blade would show about 12 mm into the see-through
  area and the layout would need re-tuning.
* **Blade speed.** The short blade's tip reaches 3.0 times the factory
  blade's speed in the cam design (2.6 times in the ten-bar): about 11 m/s at
  45 cycles per minute and 17 m/s at 70 (factory: 4 and 6 m/s). The long
  blade moves at factory speed. In the staggered upright designs the fastest
  blade end moves at 1.6 to 1.8 times the factory tip speed, and the whole
  blade moves, not just its tip.
* **Pattern growth.** A real system's wet, high-speed pattern is usually
  about 5 degrees larger at each end than the static one. No allowance is
  made here; blades stop 12 to 14 mm inside the glass edge.
* **Cam details.** The groove drives the roller both ways, so no return
  spring is assumed. The load switches from one groove wall to the other 10
  times per revolution, so groove clearance, lubrication and wear matter;
  they are not assessed. The follower pivot stands over the face of the disc,
  so it has to be carried by a bracket that bridges the cam.
* **Layering of the drive.** The crank, rod, follower and drag link are
  treated as lying in separate planes. Whether they clear each other below
  the cowl was not checked, for any design.
* **Physics.** The force model is planar. Not modelled: forces across the
  glass (the arm spring, how the blade pressure spreads along the blade, its
  angle to the glass), blade conformity to the 85 mm cross-car bow, play and
  flexibility in joints and links (which would cap the very large forces near
  a relay's dead centre), motor heating, gear tooth stresses, the drive links'
  real 3-D layout below the cowl, and the blade's own speed through the air.
  The rubber lip flipping over at each reversal is represented only by the
  higher friction near standstill. Part masses, the Civic's arm forces and the
  Civic's own motor are not measured; published values for similar parts are
  used (research/09).
* **Packaging.** Ignored as instructed. The upright designs use it most:
  pivots up to 0.9 m below the glass and drive levers wider than the car.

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
results/*.json      tolerance, force-model and glass-dimension checks; cam dimensions
results/*.csv       cam groove coordinates
viewer/             interactive page (template + built index.html)
tests/              rig and force-model self-checks
```

To reproduce:

```
pip install numpy scipy numba shapely matplotlib cma
python tests/test_rig.py
PYTHONPATH=. python runs/stock_legal.py nominal    # factory-style layout that passes the legal areas
PYTHONPATH=. python runs/mirror_final.py cam       # re-verify a design at fine resolution
PYTHONPATH=. python runs/cam_report.py cam         # cam dimensions, groove coordinates, drawing
PYTHONPATH=. python runs/tolerance.py cam          # build-accuracy check
PYTHONPATH=. python runs/mirror_final.py twin_toggle   # re-verify the upright-blade design
PYTHONPATH=. python runs/pillar_park_view.py twin_toggle   # how far its parked blades show from the driver's eye
PYTHONPATH=. python runs/rest_motion.py           # how still the parked upright blades are (about 4 min)
PYTHONPATH=. python runs/physics.py               # forces, motor, strength for every design (about 15 min)
PYTHONPATH=. python tests/test_dynamics.py         # force-model checks
PYTHONPATH=. python runs/sensitivity.py            # glass-dimension sensitivity
PYTHONPATH=. python runs/build_site.py             # rebuild viewer/index.html
```
