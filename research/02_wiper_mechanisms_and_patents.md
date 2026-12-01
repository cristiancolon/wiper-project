# Wiper mechanisms and patents - survey for a maximum-coverage wiper design (2016 Honda Civic sedan)

Status: COMPLETE (first full pass, 2026-12-01). Companion files: 01 vehicle data, 03 academic literature, 04 regulations,
05 community explorations. This file covers mechanisms, patents, drive linkages and supplier design rules.

Project constraints assumed throughout: stock blade lengths 650 mm (26 in) + 450 mm (18 in); ONE motor rotating
continuously in one direction (reciprocation must come from a linkage); blades park out of the driver's view and never
collide; packaging/compactness is NOT a constraint.

Conventions
- **[FACT]** = read from the cited source (patent text, handbook, regulation, article). URL given.
- **[INFERENCE]** = my own reasoning/synthesis; not stated by a source.
- **[UNVERIFIED]** = widely repeated claim for which I found no primary source.
- "Violates constraint" flags architectures needing a reversing motor, two motors, or an extra actuator.
- Patent text was read on Google Patents (patents.google.com/patent/<ID>/en). Machine translations are used for DE/JP/FR/KR
  originals, so reference numerals are reliable but wording is approximate.

Contents
- A. Taxonomy of wiper architectures
- B. Patents (table + per-patent notes)
- C. Drive linkages from a unidirectional motor
- D. Design rules / handbook and regulation numbers
- E. Ideas worth simulating for maximum coverage (my synthesis)
- F. What I searched for and could not find / verify
- G. Source list

---

<!-- SECTION-A -->
## A. Taxonomy of wiper architectures

### A.0 Common vocabulary and the basic geometry (so every architecture can be modelled the same way)

Work in the developed ("unrolled") plane of the glass. Notation used below:
- P = wiper pivot (shaft axis), a = arm length from P to the blade attachment point, L = blade length (650 or 450 mm
  here), THETA = wipe angle (park/in-wipe reversal to out-wipe reversal), r_i / r_o = inner / outer radius of the blade ends.
- Simple radial wiper, blade collinear with the arm and attached at its middle: r_i = a - L/2, r_o = a + L/2 and the
  wiped field is an annular sector of area A = (THETA/2)(r_o^2 - r_i^2) = THETA[rad] * a * L. [INFERENCE - plain geometry]
  So for fixed blades the ONLY levers on raw area are the mid-blade radius a and the wipe angle THETA; everything
  else in this survey is about (i) making a and THETA effectively larger without hitting the glass edge, and
  (ii) changing the SHAPE of the field so less of the area is wasted in overlap and less glass is left in the corners.
- Why corners stay dirty [FACT, stated in nearly every patent below]: the glass is a wide, shallow isosceles trapezoid
  ("substantially in the shape of an isosceles trapezoid", Denso US 10,525,938), while a pivoting blade sweeps a ring
  sector; a blade long enough to reach an upper corner would overrun the top edge mid-stroke (Fiat EP 0 148 420;
  Bosch DE 23 64 427; Daimler US 3,831,220).
- The legal coverage test in the US counts the UNION of everything wiped over a complete out-and-back cycle
  (NHTSA interpretation 9194, see D.4) - so mechanisms whose forward and return paths differ get credit for both.

Wikipedia's "Windscreen wiper" article (Geometry section, Figs. 1-10) gives the standard catalogue of layouts with example
vehicles; I use its figure numbers as cross-references. https://en.wikipedia.org/wiki/Windscreen_wiper

---

### A.1 Tandem / parallel two-arm system (both arms swing the same way) - Wikipedia Fig. 1 / Fig. 10

- How it works [FACT]: two pivots along the cowl; both arms swing in the same direction through roughly the same angle.
  "Modern windscreen wipers usually move in parallel" (Wikipedia). The stock 2016 Civic (26 in + 18 in) is this type.
- Kinematics to model: two independent radial wipers (A.0) with pivots P_D (driver side, outboard) and P_P (near the
  centreline), each driven as the rocker of a crank-rocker four-bar from one motor crank (C.1). The two rockers can have
  different lengths so the two arms get different wipe angles and different reversal positions (Wikipedia image caption:
  "The lever arms have different lengths, so the stop position at the reverse point is different").
- Overlap / collision practice [FACT + INFERENCE]: both blades park pointing the same way, lying one above the other along
  the lower edge, and the passenger blade sweeps into the area the driver blade has just left. Because both rockers hang
  off the same crank the phase relationship is fixed, so non-collision is a pure geometry check: at every crank angle the
  two blade segments must not intersect. [INFERENCE] The driver blade must lead on the up-stroke and trail on the
  down-stroke; this is tuned with the rocker-length ratio and coupler lengths (series coupling, C.2, makes the phase
  lag adjustable).
- Coverage implication [FACT]: the upper corner on the passenger side is not reached ("the upper return position ... leaves"
  an unwiped corner - Denso US 10,525,938 background), plus a small wedge at the lower centre between the two sectors.
  The systems are deliberately asymmetric "to clear more windscreen area on the driver's side" (Wikipedia) and are
  mirrored for RHD.
- Variant: sequential / phase-shifted tandem and opposed layouts - Wikipedia lists the Dodge Viper SR I/II as opposed
  wipers "synchronized to go one after the other ... When one wiper is fully up, the other is fully down", and the Alpine
  A310 / Panhard layouts where "one wiper [is] slightly ahead of the other". [INFERENCE] With one crank this is just a
  phase offset between the two rockers (two crank pins at different angles, or series coupling).
- Fit: this is the baseline. Compatible with the constraints.

### A.2 Opposed ("butterfly") two-arm system - Wikipedia Fig. 2

- How it works [FACT]: pivots near the two lower corners, arms swing in opposite directions, parking overlapped along the
  lower edge and standing up along the two A-pillars at the outer reversal. Wikipedia: "mechanically more complex but
  can avoid leaving a large unwiped corner of the windscreen in front of the front-seat passenger"; the same hardware
  serves LHD and RHD. Examples named there: 1974 Mercedes-Benz 220D, VW Sharan; Simca Aronde (one parks up, one down).
- Kinematics: two radial wipers with mirror-image rotation. From one unidirectional motor: one rocker is driven
  directly, the second through a reversing link (crossed coupler or an intermediate bell-crank). The blades overlap in
  the middle when parked, so one must always lead: a fixed phase offset is designed in.
- Coverage implication [INFERENCE]: both upper corners are reached (each blade ends parallel to "its" pillar), at the cost
  of an unwiped notch at the top centre (behind the mirror) - a forum commenter on the Spannerhead Monoblade article makes
  the same point ("opposed wipe ... wipes more of the corners. It doesn't wipe the center top"). For maximum-coverage work
  this is the natural partner for long passenger-side blades, but with 650 + 450 mm blades the short blade's sector is
  small, so it is not obviously better than tandem here - needs simulation.
- Electronic version (VIOLATES constraint): Bosch US 6,946,810 - two opposed wipers "each driven by a separate motor",
  position-controlled along "a trigonometric function phi(t)" so they cannot collide; Bosch's current "Wiper Twin Kit"
  ("two separate drives ... communicate directly with each other to prevent the wipers from colliding").
  https://www.bosch-mobility.com/en/solutions/wipers/reversing-front-wiper-system/

### A.3 Opposed wipers that park in the A-pillars - Wikipedia Fig. 3 (SEAT Altea, Leon II, Toledo III; "Ferrari Luce")

- How it works [FACT]: the outer reversal position IS the park position: each arm rests upright against its A-pillar.
  SEAT's own patent ES 2 297 362 T3 (priority 2004-03-04) describes an arm that "rests in its standstill position
  abutting against the adjacent pillar of the windshield", built as a grooved profile housing the blade, with a
  projection that spaces it from the pillar. https://patents.google.com/patent/ES2297362T3/en
- Kinematics: as A.2 but with park at the opposite end of the stroke, so the blades never cross each other's parked
  position; overlap occurs only at the lower centre during the stroke.
- Coverage implication [INFERENCE]: parking fully out of the driver's view WITHOUT needing a depressed-park mechanism or a
  deep cowl; both blades are clear of the glass centre at rest. Directly relevant to our "park fully out of view"
  requirement. [UNVERIFIED]: that the production SEAT system uses two separate motors (widely stated; I did not find a
  primary source).

### A.4 Simple single arm (one radial blade) - Wikipedia Fig. 4

- Examples [FACT, Wikipedia]: VAZ-1111 Oka, Fiat Panda I / SEAT Marbella, Fiat Uno, Citroen AX/BX/ZX, SEAT Ibiza I,
  1986-2003 Jaguar XJ-S; large single wipers on Toyota Yaris/Vitz XP130, Citroen C1/Peugeot 107/108/Toyota Aygo etc.
- Kinematics: one radial wiper, usually centre pivot with THETA approaching 180 deg, or an offset pivot with ~90-110 deg.
- Coverage [FACT]: Fiat EP 0 148 420: wipes "a circular sector ... along an arc generally less than 180 deg", leaving both
  upper corner zones. A single blade that must clear BOTH strongly curved side regions also has the worst blade-normal
  error (Bosch US 4,995,135 background).
- Not usable directly for us (we have two blades), but it is the base for A.5-A.7.

### A.5 Single arm with link-controlled blade angle ("controlled blade", blade pivots on the arm)

- How it works [FACT]: the blade (or blade carrier) is pivoted on the end of the arm about an axis normal to the glass and a
  second, thinner link runs from a point on the blade carrier back to a body-fixed pin close to the arm pivot. Arm + link
  + carrier + body form a four-bar; the carrier is its coupler. Peugeot/Renault US 3,758,911 (priority 1970): "a link
  connects a point of the blade offset from the pivot axis of the blade to a journal which is radially offset with respect
  to the pivot axis of the arm. Consequently ... the wiper blade pivots slightly relative to the arm and wipes a larger area
  ... since the blade is practically parallel to the bottom edge of the windscreen at each extreme position."
  (Front-page figure: centre-pivot single wiper, blade shown parked along the lower edge on one side, and the same blade at
  the other extreme again lying along the lower edge.) https://patents.google.com/patent/US3758911A/en
- Kinematics to model: P = arm pivot, Q = body-fixed link pivot at offset e from P; arm length a; link length c; carrier
  lever length d from blade pivot B to link joint C. Four-bar P-B-C-Q. If c = a and d = e it is a true parallelogram
  (pantograph, A.6: blade never rotates); making it NON-parallel gives a programmed blade rotation psi(theta) relative to
  the arm - typically a few degrees to ~+/-30 deg - so the blade can be parallel to the lower edge at park AND parallel to
  the A-pillar at the outer reversal even when those two edges are not THETA apart.
- Other ways of getting the same blade-angle function:
  - sprung blade + stop: VW DE 25 13 273 (1975) - blade held at a set angle to the arm by a sprung joint so it parks
    parallel to the lower edge; near the outer reversal it strikes a stop near the top of the side edge and is rotated
    against the spring to lie parallel to the pillar. https://patents.google.com/patent/DE2513273A1/en
  - cam + follower: Durtnal US 4,791,696 (1987) - cam surface at the drive shaft, follower on a control lever acting on a
    link between arm and blade.
  - SWF DE 20 23 860 (1970) starts from the statement that in known systems "the longitudinal axis of the wiper blade
    always remains aligned with the longitudinal axis of the wiper arm" giving a circular-arc field that is narrower toward
    the pivot.
  - compliant park only: GM US 5,062,176 (leaf spring buckles so the blade aligns with the lower edge at park).
- Coverage implication [INFERENCE]: does not add much raw area (blade length and mid-radius are unchanged) but (i) removes
  the wedge losses at both reversals, letting THETA and a be pushed closer to the edges, and (ii) lets a LONGER blade be
  used for the same glass because the tips no longer overrun at the reversals. With fixed stock blades the benefit is the
  ability to move the pivot / lengthen the arm without edge strikes.
- Fit: compatible (pure linkage).

### A.6 Pantograph / parallelogram arm - Wikipedia Fig. 6

- How it works [FACT, Wikipedia]: "two arms for each blade, with the blade assembly itself supported on a horizontal bar
  connecting the two arms. One of the arms is attached to the motor, while the other is on an idle pivot." "allows the blade
  to cover more of the windscreen on each wipe. However, it also usually requires the wiper to be 'parked' in the middle
  of the windscreen". Examples: buses (Mercedes O305/O405), Kenworth T600, trams; "a pantograph arm on the driver's side
  and a normal arm for the passenger" on the Triumph Stag/TR7, Lexus and US cars of the late '70s/early '80s; single large
  pantograph wipers on Audi A2, Honda Today, Renault Twingo I, Citroen C1/Aygo/107, Lamborghini Murcielago, Lexus LFA,
  McLaren MP4-12C, Toyota Yaris XP130 (Wikipedia "Other wiper geometries").
- Kinematics: parallelogram P1-B1-B2-P2 with P1P2 body-fixed (length e) and B1B2 = e on the blade carrier, both arms of
  length a. The carrier translates on a circle of radius a without rotating; the blade keeps a constant orientation (usually
  upright). Field of a blade of length L held perpendicular to the chord: a band of constant height L whose centreline is
  the arc; area = L * 2a*sin(THETA/2) [INFERENCE - geometry]. Compare the radial wiper's THETA*a*L: for THETA = 90 deg the
  radial sector is 11% larger in raw area, but the pantograph band is nearly rectangular so far less of it falls outside a
  rectangular glass or is wasted in overlap. Valeo's catalogue limits the "parallel wiping pattern" to THETA <= 95 deg
  (D.1).
- Shallow-glass argument [FACT, Wikipedia]: used "where the windscreen is quite wide but also very shallow. The reduced
  height of the windscreen would need the use of short wiper arms which would not have the reach to the edge".
- Variants:
  - pantograph with variable blade attack angle / variable blade orientation: Valeo WO 2007/093547, EP 2 132 066,
    WO 2009/056428; Battlogg US 5,537,705 (blade guided parallel during the stroke but swivelled to lie along the arm at
    park by switching the control mechanism off).
  - Tesla US 2025/0042364 A1 / EP 4 444 584 (priority 2021-12-06) "Windshield wiper systems": "pantograph wiper system
    ... a first wiper arm ... a second wiper arm ... and a single wiper motor ... an arm-blade coupler connecting a wiper
    middle arm to the first and second wiper arms so as to allow the wiper middle arm to slide along the first and second
    wiper arms" - i.e. a pantograph whose blade-carrying member can also slide. https://patents.google.com/patent/US20250042364A1/en
  - Audi DE 36 41 551 A1 (inventor Ferdinand Piech, 1986): each blade holder guided by two arms as a parallel guide holding
    it "in an approximately vertical position"; "the length of each wiper arm is further adjusted ... depending on the
    swivelling angle, thus covering an approximately rectangular wiping field". https://patents.google.com/patent/DE3641551A1/en
- Fit: compatible. Park position is the weak point (upright blade); Battlogg's park-swivel or a non-parallel linkage (A.7)
  addresses it.

### A.7 Non-parallel four-bar arm ("four-joint / four-hinged wiper arm", "Viergelenk-Wischarm", "articulated" or "lift"
arm; the passenger-side arm on many minivans and wide-screen cars)

- How it works [FACT]: the arm is not fixed to the wiper shaft. A DRIVE lever is fixed to the oscillating shaft; a CONTROL
  lever (guide link) is pivoted on a second body-fixed pin a few centimetres away; the two are joined by a short COUPLER
  (the "arm head"/"connecting rod"), and the wiper arm proper is rigid with the coupler. Asmo US 6,564,419: first lever on
  a body-supported shaft "reciprocally swung ... by a driving force transmitted from a motor", second lever on a second body
  shaft, a "third lever ... rotatably connected to both", which "has an arm support shaft arranged at an offset position
  offset from a line connecting" the two joints; "A wiper arm is secured to the arm support shaft". Its background (Fig. 8)
  explains the benefit of the generic four-bar arm: the effective arm radius at the far reversal becomes the sum of lever
  and coupler dimensions, so "the wiping range ... is increased in comparison to the conventional wiper apparatus that has
  the wiper arm that swings about the single stationary axis". (Figs. 1-2: two short levers 2 and 3 on body pivots 7 and 9
  spaced Z4 apart, coupler 4 between joints 2a and 3a with the arm shaft 10 offset by D from line L; link lengths are
  labelled Z1..Z4.) https://patents.google.com/patent/US6564419B2/en
- Other primary sources for the same architecture: Valeo US 6,976,285 "Four-hinged wiper arm" (priority 1998; "a connecting
  rod is pivotally connected to a driving arm ... and to a control arm"); Bosch JP 2003-534972 / RU 2 259 289 "4-link wiper
  lever" (priority 2000; drive lever on the drive shaft, coupling element, guide link pivoted on the body; drive lever at
  about 90 deg to the coupling element in park); Bosch US 6,782,580 (two pivot levers on two stationary shafts joined by a
  two-part jointed coupling element) and US 7,257,856 (arm carried on two cranks at coupling points A and B, with "means
  ... to modify the distance between the two coupling points", both cranks positively driven); Bosch US 4,683,605 /
  US 4,720,885 (Leroy & Flamme 1984: spatial five-link version); Denso US 5,920,948 (two drive links that fold and pass
  through alignment so "the distance between the stationary joint and the second movable joint becomes a maximum" -
  "a compact wiper device which can wipe out a wider portion [of] the corner area"; design numbers: max cross angle between
  first drive link and wiper arm "less than 65 deg", "less than about 8 deg" at the lower turning position); Toyota Auto Body
  US 8,528,154; Federal-Mogul EP 2 177 405; Asmo JP H11-227572 ("four-joint link type" arm with main lever and sub lever on
  the arm head); Teves DE 37 34 201, DE 195 01 211, DE 198 07 062 (named in Valeo EP 1 708 910).
- What it buys [FACT]: Valeo EP 1 708 910 summarises the family: the four-joint arrangement gives "in addition to the pivotal
  movement ... a lifting movement ... radially or substantially radially to the pivoting movement"; this "not only optimizes
  the wiping field, but ... with certain ratios of [screen] height to width [makes it possible] to achieve the legally
  prescribed wiping field with only a single wiper arm". Denso US 10,556,569 background: the four-joint link "allows
  portions close to an upper corner of the windshield to be wiped. Such a portion would not be reached when the wiping range
  has a simple sectoral shape" - but "the levers directly set the wiping range. Thus, the wiping range is not variable".
- Kinematics to model: body pivots O1 (drive shaft) and O2 (control pivot), ground length g = |O1O2|; drive lever length
  l1 (O1-J1), control lever l2 (O2-J2), coupler l3 (J1-J2). Input = drive lever angle from the crank-rocker; solve the
  four-bar for the coupler pose; the arm and blade are rigid with the coupler (arm root at an offset point on it), so the
  blade's two end points are coupler points. Their loci are coupler curves: both the effective radius about O1 and the
  blade's orientation relative to the O1-blade line change with angle. The designer picks g, l1, l2, l3 and the arm
  offset so that (a) at park the blade lies along the lower edge, (b) mid-stroke it is pulled IN (to clear the roof edge or
  the other blade), (c) at the upper reversal it is pushed OUT and rotated parallel to the A-pillar.
  [INFERENCE] Compared with A.5 the whole arm, not only the blade, is the coupler, so one mechanism gives both lift
  (tens of mm, limited by lever lengths of roughly 40-80 mm) and blade re-orientation.
- Real-world examples: Wikipedia Fig. 5 caption says an "eccentric design [is] used for passenger wiper on most late-model
  Mercedes-Benzes". The task brief lists Renault Espace/Scenic, Citroen Picasso, VW Sharan/Touran, Peugeot 307/807, Honda
  Odyssey - [UNVERIFIED per model: I found the supplier patents but no primary document tying each named car to a
  four-bar passenger arm]. Wikipedia separately notes cars whose wipers "always sweep towards the left" for both LHD and
  RHD (Renault Clio II/Twingo II/Scenic II, BMW E38/E39/E60/E63/E65, Peugeot 206, Nissan Almera Tino), where "on
  right-hand-drive models, a linkage allows the right-hand wiper to move outwards towards the corner of the windscreen and
  clear more area" - the same idea used as an RHD fix.
- Coverage implication: this is the production answer to the tandem system's unwiped passenger-side upper corner. Fully
  compatible with one unidirectional motor (the arm head is passive; only the drive lever is driven).

### A.8 Single arm with controlled extension (variable-length / "lifting" / "eccentric sweep" / Mercedes "Monoblade") -
Wikipedia Fig. 5

- How it works [FACT]: one centre-pivot arm that telescopes as it swings, driven by a crank inside the arm hub that is geared
  to the swing so that the arm is shortest at both reversals and at mid-stroke and longest on the two diagonals toward the
  upper corners (see P1, P2, P7 in section B for the gear trains). Wikipedia: "a single arm extends outward to reach the top
  corners of the windscreen, and pulls in at the ends and middle of the stroke, sweeping out a somewhat M-shaped path."
  Examples (Wikipedia Fig. 5): Subaru XT, Mercedes-Benz W124, R129, W201, W202, C208, W210.
  [UNVERIFIED]: Wikipedia lists the Subaru XT under this figure; I found no primary description of the XT mechanism.
- Diagram description (US 4,447,928 Fig. 1, viewed in the saved PDF): the arm is drawn in three positions - low to the
  left, upright, low to the right (as drawn roughly 150-180 deg apart; the text states no angle) - with the lower portion
  as a round gear housing; a dash-dot curve 13
  around the hub shows the path of the rod/slide joint as a two-lobed loop, and arrow 15 the swing direction. Spannerhead's
  article reproduces a handbook-style figure comparing wipe patterns in which this type is labelled "single arm
  (controlled)". https://www.spannerhead.com/2012/11/28/technical-curiosities-mercedes-monoblade-wiper/
- Kinematics to model (works for all the gear/crank variants):
  - arm direction angle theta(t) from the swing drive, theta in [-THETA/2, +THETA/2] about the upright position;
  - lift crank angle psi = psi0 + k*theta, with k set by the gear ratio so that psi advances 720 deg over the stroke
    (GM US 4,991,252: "about 720 deg for each angular stroke"; Daimler/SWF US 4,625,359: "about two revolutions");
  - slide position from a slider-crank: s(psi) = c*cos(psi) + sqrt(l^2 - c^2 sin^2(psi)) with crank c and rod l
    (or exactly sinusoidal for the Cardan/hypocycloid and Scotch-yoke variants, P7 and P19);
  - blade mid-radius a(theta) = a0 + s(psi(theta)); stroke = 2c.
  The blade tip then traces a flattened, "M"-shaped curve instead of a circular arc; the field approaches a rectangle with
  rounded upper corners (Bosch DE 23 64 427: "near rectangular").
- Numbers: Mercedes' claim that the W124 wiper cleared 86 % of the windscreen is repeated by many secondary sources and by
  an eyewitness of the 300E press introduction (Frank Barrett, comment on the Spannerhead article: "the only factoid that I
  recall from that press intro is that the wiper covered 86 percent of the windshield area"). I could not retrieve a
  Mercedes-Benz press document, so: [FACT that the claim was made, per eyewitness + secondary sources; the 86 % itself is
  UNVERIFIED against a primary document, and it is not stated what the denominator is]. Stroke: a forum answer gives
  110 mm for the W140 driver-side lifting wiper (PeachParts thread, secondary). The patents give no dimensions.
  CAUTION: a 2026 German web article (hh-autos.com) attributes the design to "Peter Pressler, patent DE3023423A1", gives a
  "6 cm" stroke and "about 70 %" for conventional systems; I checked DE 30 23 423 A1 on Google Patents and it is a French
  bag-filling machine, so that article's specifics are unreliable and are NOT used here. The real patents are DE 31 25 628
  / US 4,447,928 (Schuech, Naegele, Jambor, Sacco) and US 4,625,359 (Daimler + SWF).
- Timeline note [secondary, conflicting]: a commenter on Spannerhead states the W201 launched in 1982 with a simple-arc
  wiper and got the lifting wiper only after the W124 introduced it in late 1984; Wikipedia lists both.
- Why it was dropped [secondary/opinion]: cost, hub gear wear from hardened grease, single-point failure, a "rocking motion"
  of the car at high wiper speed (Spannerhead); none of this is from a primary source.
- Two-arm use of the same idea [FACT]: lift-controlled arms were also applied to one arm of a two-arm system
  (Leroy/Flamme US 4,584,734; SWF US 5,181,293; Daimler DE 36 34 404 mentions "at least one lift-controlled wiper arm";
  the W140 driver-side arm per forum reports). Daimler DE 25 47 661 (1975) is an earlier two-arm concept in which the
  DRIVER's wiper pivot itself is shifted toward the driver-side upper corner on a swinging frame each cycle.
- Coverage implication: the largest documented single-blade coverage. Directly transferable to our case as a lifting
  DRIVER arm (650 mm) and/or a lifting PASSENGER arm (450 mm); fully compatible with one unidirectional motor because the
  lift is slaved to the swing angle (gear, belt, cam, band or toggle - see B.2.1 for the variants).

### A.9 Moving-pivot and compound-rotation wipers (the arm pivot itself travels: trochoid / "elliptical" / near-linear
sweeps from pure rotation)

- Planetary "drive housing" type [FACT]: Valeo EP 0 704 358 (priority 1994, citing DE 38 40 823 and DE 645 789): a drive
  shaft turns a drive housing; the wiper arm is pivoted on the housing on an axis parallel to and offset from the drive
  shaft; inside the housing a transmission with an input member "linked in rotation to the structural element" (i.e. held
  to the body) and an output member turning with the arm (toothed belt in one prior document, three pinions in the other)
  counter-rotates the arm relative to the housing. Valeo FR 2 887 832 calls the result an "elliptical scanning wiping
  device" (fixed gear, intermediate gear, output gear in two stages on a rotating carrier).
  Model [INFERENCE]: moving pivot B = O + h*(cos alpha, sin alpha) with alpha the housing angle; arm direction
  phi = phi0 + alpha*(1 - n), n = (fixed gear teeth)/(output gear teeth) through an idler (or belt ratio). n = 1 gives
  pure translation of the arm (pantograph-like), n = 2 makes the arm counter-rotate at the housing rate (Cardan-type
  straightening), intermediate values flatten the tip path. The blade tip traces a trochoid: flatter and wider than a
  circular arc.
- Nissan US 3,590,415 (priority 1969) - the cleanest statement [FACT]: "a crank arm oscillating about a fixed point and a
  wiper arm mounted pivotally on the periphery of the crank arm, oscillating in a direction opposite"; arm tip
  x = sin(m*theta) + R*sin(theta), y = -cos(m*theta) + R*cos(theta) (Fig. 1: crank OD of unit length turned through
  m*theta one way, arm DC of length R turned through theta the other way). Worked example: m = 2, crank = 1, R = 3.286,
  theta up to 50 deg gives an almost straight horizontal tip path; equal pulleys and a belt hold a connecting link
  horizontal, and a "quadric chain" (parallelogram) keeps the blade perpendicular to the path, so "the total area swept by
  the wiper blade is thus a near square" and one such wiper "sweeps practically the total area of one-half of the
  windshield". (That embodiment reverses its motor with limit switches; the linkage itself does not require it.)
- Three-gear virtual pivot: Brown US 6,966,095 (2004) "Linear-tracking windshield wiper system for wiping a rectangular
  field": "a three-gear train for moving a pivot point on the wiper arm along a circular path centered on a virtual pivot
  point ... especially suited for wiping low aspect ratio windshields".
- All-link near-linear wipe: Mitsuba US 6,065,179 (priority 1997): drive link + connecting link + guide link form a
  straight-line four-bar so that "the extreme end portion of the operating link reciprocatively moves in an approximately
  straight line"; a supporting link carrying the blade and a holding link keep the blade angle "at a nearly constant
  value" so "the blade reciprocatively moves parallel to itself. Thus, the wiper device ... can wipe substantially the
  entire rectangular windshield surface. Moreover, the wiper device comprises only the links and does not require ... a gear
  mechanism." (Fig. 1: a single upright blade 3 at one side of a rectangular glass W, carried by a fan of five links
  folded near one lower corner on two body pivots 10 and 12.) https://patents.google.com/patent/US6065179A/en
- Pivot carried on a four-bar coupler / slot: Asmo US 2002/0100137 and US 8,046,866 (wiper support shaft moved along an
  elongated hole in the cowl louver by a four-bar so a longer blade can be used without its tip hitting the A-pillar at the
  lower reversal); Asmo US 8,533,898 ("wiping range enlarging mechanism ... moving a basal portion of the wiper arm so that
  a wiping angle of [the] basal portion ... becomes greater than a wiping angle of a distal portion"); Aisin US 5,090,081
  (cams shift the effective pivot); Ilmenau DE 100 10 390 (five-bar guide driven by a four-bar, one rotary motor, one-arm
  wiper for utility vehicles); Valeo US 10,336,301 (the whole motor assembly translates, driven by the shaft rotation).
- Coverage implication [INFERENCE]: these are the linkage-only routes to a near-RECTANGULAR field from a continuously
  rotating or oscillating input. A blade that stays upright and translates across most of the glass width is the
  theoretical optimum for a rectangular pane (coverage limited only by blade length vs glass height).

### A.10 Two blades on one arm; supplementary blades

- GM US 5,119,524 (priority 1991) "Single wiper with supplemental wipe pattern" [FACT]: one wiper post in the normal
  place near the driver-side lower corner. A primary arm + blade "long enough to ... reach into the upper driver side corner"
  swings from "nearly parallel to the windshield lower edge" to "nearly parallel to the side edge". "A secondary arm is
  pivoted near the end of the primary arm" carrying a secondary blade; "a drag link connected between the vehicle body and
  secondary arm simultaneously pulls the secondary blade down from an extended position nearly collinear to the primary
  blade to a retracted position nearly perpendicular", so it wipes "a supplemental wipe pattern outboard of the main wipe
  pattern, which has the shape of an annular segment of gradually decreasing width" and "retracts sufficiently to miss the
  upper windshield edge". (Fig. 3: primary blade 28 on arm 24 pivoted at post 20; short secondary arm 30 / blade 32 hinged
  at 34 on the tip; drag link 36 running back along the primary arm to a body anchor 38 near the post; Fig. 2 shows FMVSS
  areas A, B, C.) https://patents.google.com/patent/US5119524A/en
  [INFERENCE] This is a planar four-bar (post, primary arm, secondary arm, drag link) and it is the closest prior art to
  "use the 650 mm blade as primary and the 450 mm blade as a hinged outboard extension on ONE arm".
- DaimlerChrysler DE 101 04 859 A1 (2001): main wiper arm roughly central plus an auxiliary arm whose field "runs along
  the overall region covered by the main arm and extends it upwards". DE 199 49 446 C2 (1999, citing Trico US 2,691,186):
  two wiper arms per half of the windshield.
- Sato US 4,813,095: secondary "traveler" blade sliding along the main blade, cable-extended during the sweep.
- Daimler DE 34 02 808 C1 (1984): blade length itself varied "by elastic longitudinal stretching of the wiper rubber".
- Honda US 11,364,878 / US 2021/0402959 (2020) "Dual action wiper system": a supplementary wiper that swings out and
  then stays static along an A-pillar "to prevent water from passing over ... to a side window" - a water-management
  blade, not a wiping one.

### A.11 Triple wipers - Wikipedia Fig. 7

- [FACT, Wikipedia] MAN, DAF XF, Hino 700, Isuzu Giga trucks; Toyota FJ Cruiser, Jaguar E-Type, MGB, MG Midget, Austin-Healey
  Sprite, GMC Hummer EV; "a 1968 US-only ruling required a certain percentage of the windscreen to be wiped" (i.e. short,
  upright or very wide/shallow screens cannot reach the FMVSS 104 percentages with two short blades).
- Kinematics: three radial wipers in tandem off one linkage (three rockers on one or two couplers).
- For us: excluded by the two-blade constraint, but the lesson is that blade length is capped by glass height, so on a
  shallow screen area is bought with MORE pivots or with lift/translation.

### A.12 Top-mounted / overhead and split-screen layouts - Wikipedia Figs. 8-9

- [FACT, Wikipedia] Fig. 8: "Obsolete design" on older fire trucks, military vehicles (ZIL-131), some school buses, Jeep
  Wrangler YJ; Fig. 9: US military wheeled vehicles, Hummer H1/HMMWV, jeepneys; upside-down tandem on Alexander Dennis
  Enviro400/500 and the "Borismaster"; upside-down pantographs on the Renault PR100 bus and British Rail Class 92.
- Coverage implication [INFERENCE]: a top pivot wipes the UPPER corners best and leaves the lower corners - the mirror image
  of the usual problem. Mixing one bottom-pivot and one top-pivot wiper gives complementary fields, but parking a top wiper
  out of the driver's view on a raked car windshield is the difficulty.

### A.13 Linear / translating wipers (rail- or track-guided)

- Automotive patents [FACT]:
  - Tesla US 11,541,846 B2 (appl. US 2019/0270431 A1, priority 2018-03-05) "Electromagnetic windshield wiper system":
    "linear actuator includes at least one guide rail having permanent magnets and an electromagnetic moving block", one
    wiper arm coupled to the block is steered "back and forth across a length of the windshield". Motivation text:
    conventional multi-blade systems "do not sufficiently clear the windshield". (The task brief's "US 2019/0308588-ish"
    is actually US 2019/0270431 A1.) VIOLATES constraint (linear motor).
  - Ferrari US 2026/0285259 A1 (priority 2025-03-21): "one single arm ... an alternating movement entailing at least one
    section, in which the arm makes a pure translation linear movement"; guide integral to the body, slide carrying the
    arm, electric actuators. (Wikipedia lists the "Ferrari Luce" with the A-pillar-parking layout.)
  - GM US 11,628,807 (2019) "Track-guided wiper system": wiper carrier translating along a track plus a rotor that swings
    the arm - translation and rotation combined.
  - DY Auto US 11,465,588 (2020) "Linear reciprocating wiper system provided with wiper parking structure": carrier on a
    guide rail; a cam member turns the arm perpendicular to the rail for wiping and parallel to it for parking.
  - Ford DE 20 2015 103 480 U1 (2014): telescoping wiper head on a rotary shaft whose outer part follows a fixed curved
    guide rail (a rail used as the "cam" for arm length).
  - Wong US 4,782,548 (1987): multistage hydraulic-cylinder arm for linear reciprocation. Teves DE 40 06 733 (cable-pull
    linear wiper), DaimlerChrysler DE 100 10 754 (direct drive for a linear wiper), Renault FR 2 809 788, PSA FR 2 873 077,
    Kuester DE 10 2004 016 785 (titles only; not read).
- Marine/rail practice [FACT, supplier leaflets via search]: straight-line wipers carry the blade "across the window on a
  horizontal track"; pendulum and pantograph types coexist (Hepworth leaflets list pendulum arcs 35-120 deg, pantograph
  arcs 25-90 deg, blades 12-39 in and longer).
  https://observator.com/wp-content/uploads/2019/07/Leaflet-50Nm-heavy-duty-window-wiper.pdf
- Kinematics: blade upright, x(t) reciprocating; field = rectangle L x stroke (minus nothing). From ONE unidirectional
  motor [INFERENCE]: an endless belt/chain with a pin-in-slot (Scotch-yoke-on-a-loop) carriage reverses automatically at
  each end while the belt runs one way (GM US 4,418,440 uses exactly an "endless belt drive" carrying the arm root).
- Coverage implication: best possible for a flat rectangular pane; on a trapezoidal, doubly-curved car windshield the upright
  blade must change attack angle and effective length across the width (Tesla's background cites curvature), and the rail has
  to live in the cowl or header. Packaging is not a constraint for us, so this stays on the candidate list.

### A.14 Rotary and non-reversing wipers

- Marine "clear view screen": a glass disc spun fast by a motor so water is thrown off centrifugally; no blade. (General
  knowledge; I did not retrieve a primary source. Not applicable to a car windshield except as a small insert.)
- Mitsuba US 5,333,350 "Unidirectional wiper apparatus": housing rotated continuously one way with a slide bar shifted
  through the pivot each half turn (needs a second motor as disclosed).
- Fischer DE 101 46 638 A1 (2001): wiper "movement is not oscillating, but rotary", sweeping beyond the glass, lifted or
  running on low-friction coating outside the glass, "double-winged" for balance.
- Saito Motors GB 2 201 884 / KR 90-0004903 "Rotary window cleaner" (titles only).
- [INFERENCE] A continuously rotating arm needs NO reversing linkage at all (the motor shaft is the wiper shaft via a
  reduction), has no reversal chatter and no wipe-angle limit; its problem is where the blade goes for the other 180-270 deg.

### A.15 Wiper-less concepts (for completeness; all outside the constraints)

- Ultrasonic: McLaren chief designer Frank Stephenson told The Sunday Times (Dec 2013) the company was investigating
  ultrasonic vibration of the glass adapted from military aircraft; no production plan was given (press reports, e.g.
  https://www.driving.co.uk/?p=10664 , https://newatlas.com/mclaren-ultrasonic-windshield-wiper-washer/30205/ ). Reports
  cite earlier ultrasonic wiper patents (Motoda Electronics 1986; a 1960s US patent by A. Ludwig). Bosch CN 1386099
  (2000) vibrates the wiper strip instead.
- Electromagnetic linear blade: Tesla, A.13. Air-jet / hydrophobic-only concepts: not researched to primary sources.

### A.16 Bus, train and aircraft wipers

- Large pantographs with long upright blades (A.6). Rail: Knorr-Bremse US 6,374,451 "System for wiping windshields with a
  spheroidal curvature" (two individual wiper arms arranged parallel in a plane perpendicular to the glass). Bus: Doga
  WO 2016/174293 (large curved windscreens: gear pair rocks the blade about its own axis opposite to the arm motion).
  Aircraft/helicopter: Airbus Helicopters US 2015/0121641, Rosemount Aerospace direct-drive and sweep-angle patents
  (titles only). Commercial-vehicle supplier rules of thumb are in D.1 (Valeo catalogue).

### A.17 Electronically reversing and dual-motor systems (VIOLATE the single unidirectional motor constraint)

- [FACT] Bosch: "The mechatronic reversing system replaces the traditional rotary system"; variants Wiper Compact Module /
  Compact Kit (one arm driven directly, the second through "simple kinematics") and Wiper Twin Kit (two drives, no link).
  Listed benefit for drivers: "Constant wiper field (A-pillar distance) for all wiping frequencies". A handbook-derived text
  states the coverage mechanism: "Through exact adherence to the wiping angle, it is possible to reduce the tolerance
  distance to the edge of the windscreen to a minimum and thus to enlarge the swept area"; plus an "extended parking
  position ... under the trailing edge of the bonnet". https://harshparmar.wordpress.com/2011/08/31/tandem-wipers/
- Denso/Asmo two-motor range-extension (P22), Chrysler reversible telescoping (P20), Mitsuba US 5,333,351 (actuating motor
  moves an eccentric cam in the linkage to change the wipe angle).
- Lesson for a mechanical design [INFERENCE]: a fixed linkage loses a few degrees of usable sweep to speed-dependent
  overshoot and tolerance; a stiff, low-backlash linkage with a small crank is the mechanical way to keep the blade close to
  the A-pillar at all speeds.


<!-- SECTION-B -->
## B. Patents

How to read: every entry was opened on Google Patents and the abstract plus the relevant part of the description/claims
was read (machine translation for DE/JP/FR). "Mechanism" paragraphs are my paraphrase; quoted fragments are short
verbatim quotes. "Coverage claim" is what the document itself says. "Fit" is MY judgement against the project
constraints (one unidirectional motor, linkage-only). URL pattern: https://patents.google.com/patent/<ID>/en

### B.1 Patent table

Columns: # = note number in B.2; Year = priority year; Fit: OK = works with one unidirectional motor and linkage/gears/cam
only; OK* = needs a latch/solenoid but not a second drive; X = needs reversing motor, second motor or other power source.
PDF = saved in `research/assets/patents/<ID>.pdf` (39 files, 30 MB). German and Japanese originals have no PDF link on
Google Patents; use the URL.

| # | Patent | Assignee | Year | Mechanism in one line | Coverage benefit claimed | Fit | PDF |
|---|---|---|---|---|---|---|---|
| P1 | US 4,447,928 (DE 31 25 628) | Daimler-Benz | 1981 | telescopic single arm; ring gear in arm housing + body-fixed idler + coaxial pinion + crank | "optimum wiping field"; 3 minima / 2 maxima of length per sweep | OK | yes |
| P2 | US 4,625,359 | Daimler-Benz + SWF | 1983 | same, planet gear on arm housing rolling on body-fixed gear ring; crank + rod to slide | crank makes "about two revolutions" per half cycle | OK | yes |
| P3 | US 3,831,220 (DE 22 15 307) | Daimler-Benz | 1972 | sliding arm in swinging guide; fixed toothed segment + pinion lever toggle | reach upper corners | OK | yes |
| P4 | DE 34 05 131 | Daimler-Benz | 1984 | sweep by crank through hollow shaft; lift crank on coaxial inner shaft driven by toothed belt from motor pulley | quiet, sealed lift drive | OK | url |
| P5 | DE 37 42 635 | Daimler-Benz | 1987 | separate shafts for housing (non-uniform) and lift (uniform) | different paths on forward and return stroke | OK | url |
| P6 | DE 23 64 427 (+ DE 24 17 128, DE 24 30 831) | Bosch | 1973-74 | slider in pendulum guide moved by eccentric roller / internal rack at 2x frequency / cable + cam | "near rectangular" swept area | OK | url |
| P7 | US 4,991,252 | General Motors | 1985 | hypocycloidal (Cardan) straight-line gear in arm base, planetary set turns it ~720 deg per stroke | wiper projected toward far corners | OK | yes |
| P8 | US 4,570,283 | General Motors | 1985 | scissors linkage + follower in body-fixed cam channel sets reach vs angle | arbitrary reach profile | OK | yes |
| P9 | US 4,418,440 | General Motors | 1982 | arm root carried by endless belt on a non-centric loop; arm telescopes on guide arm | extend/retract with sweep | OK | yes |
| P10 | US 4,787,115 | Jaguar | 1986 | fluid cylinder on arm valved by pivot cam | extend/retract vs angle | X | url |
| P11 | EP 0 148 420, EP 0 218 192 | Fiat Auto | 1983/85 | sliding arm in casing; coaxial inner shaft + gears + crank | wipe the two upper corner zones a <180 deg sector misses | OK | url |
| P12 | US 4,949,420, US 5,093,953 | Valeo | 1989 | radially sliding arm; flexible band over pulleys / eccentric pivots | "non-circular" wiping | OK | yes |
| P13 | US 4,868,947 | Asmo | 1987 | crank + pinion between fixed and moving rack (stroke doubler) | "wiping area is advantageously enlarged" | OK | yes |
| P14 | US 5,369,837 | SMH (Swatch) | 1992 | two coaxial oscillating shafts of different amplitude; crank on one slides arm in support on the other | variable active length, gearless | OK | yes |
| P15 | US 5,181,293 | Baumgarten/SWF | 1988 | coaxial stroking shaft via coupler that passes a dead centre (one lift per sweep) | "wipe a big part of the windshield" | OK | yes |
| P16 | US 4,584,734 | Leroy & Flamme | 1984 | 3 coaxial shafts; third counter-oscillates to extend one of two wipers | controlled extension on a two-wiper system | OK | yes |
| P17 | US 4,649,590; 4,847,941; 4,813,099; 4,815,159; 4,639,966 | Bosch | 1984-86 | lift via four-joint straight-line guides; gear+segment+crank with stroke multiplier; mass-balanced split blade | larger field, lower forces | OK | 2 yes |
| P18 | US 4,995,135 | Bosch | 1986 | outer arm slides and twists about its axis for blade-normal control | blade stays normal on spherical glass | OK | yes |
| P19 | DE 34 47 438 | Zikeli | 1984 | Scotch yoke + spur planetary lift | sinusoidal lift, retrofit kit | OK | url |
| P20 | US 5,408,719 | Chrysler | 1994 | reversible motor, telescoping blade | - | X | url |
| P21 | US 5,333,350 | Mitsuba | 1992 | non-reversing rotating housing + slide bar shifted by 2nd motor | - | X | yes |
| P22 | US 10,556,569; US 10,525,938; US 9,802,575; US 4,813,095; DE 10 2010 021 573 | Denso/Asmo; Nissan; Sato; GM | 1987-2016 | second actuator / sensors / cable extend arm or secondary blade | passenger-side upper corner | X | url |
| P23 | US 3,758,911 | Peugeot + Renault | 1970 | blade pivots on arm, link to offset body journal | blade "practically parallel to the bottom edge ... at each extreme" | OK | yes |
| P24 | DE 25 13 273 | Volkswagen | 1975 | sprung blade joint + pillar stop | blade parallel to lower edge and to pillar | OK | url |
| P25 | US 4,790,046 | Marchal | 1985 | rocker at arm tip steered by phase-shifted auxiliary arm | figure-8 tip path; out and return paths differ | OK | yes |
| P26 | US 4,791,696 | Durtnal | 1987 | cam at shaft + follower lever steers blade link | blade articulation vs angle | OK | yes |
| P27 | US 6,564,419 (US 2002/0100137) | Asmo | 2001 | four-bar arm head: driven lever, idle lever, coupler with offset arm shaft | "wide wiping range" | OK | yes |
| P28 | US 6,976,285; EP 2 177 405 | Valeo; Federal-Mogul | 1998; 2008 | four-hinged arm with rolling bearings at hinges | wiping quality over life | OK | yes |
| P29 | JP 2003-534972; US 6,782,580; US 7,257,856; US 4,683,605 | Bosch | 1984-2001 | four-link / spatial five-link arm drives | lift + reorientation | OK | 3 yes |
| P30 | US 5,920,948 | Denso | 1996 | two folding drive links passing through alignment | "wider portion [of] the corner area" | OK | yes |
| P31 | EP 1 708 910 | Valeo | 2004 | four-joint lift + rod-steered blade support | blade parallel to edges; single arm can meet legal field | OK | url |
| P32 | DE 33 32 931 | SWF | 1983 | arm on two geared cranks in oscillating housing | variable effective length | OK | url |
| P33 | US 5,384,932; US 2002/0056168 | Battlogg; Honda | 1990; 2000 | cam-rolled blade / twisted rubber | constant attack angle on curved glass | OK | 1 yes |
| P34 | US 3,590,415 | Nissan | 1969 | counter-rotating crank + arm (trochoid) + parallelogram | "near square"; "practically the total area of one-half of the windshield" | OK | yes |
| P35 | US 6,065,179 | Mitsuba | 1997 | straight-line six-link, blade parallel to itself | "substantially the entire rectangular windshield surface" | OK | yes |
| P36 | US 6,966,095 | Brown | 2004 | three-gear virtual pivot, linear tracking | "rectangular field" | OK | yes |
| P37 | EP 0 704 358; EP 0 406 096; FR 2 887 832 | Valeo | 1989-2005 | rotating housing + geared/belted offset arm pivot | non-circular / elliptical field | OK | url |
| P38 | DE 25 47 661 | Daimler-Benz | 1975 | driver wiper pivot on swinging frame shifted toward upper corner | "elliptical sweep to clear a larger area" | OK | url |
| P39 | US 8,046,866; US 8,533,898 | Asmo | 2007/08 | wiper shaft moved by four-bar; basal angle > distal angle | longer blade without hitting A-pillar | OK | 1 yes |
| P40 | US 5,119,524; US 5,119,523 | General Motors | 1991 | secondary blade hinged on primary arm tip, body drag link; retracting passenger blade | supplemental pattern covers passenger side | OK | yes |
| P41 | DE 101 04 859; DE 199 49 446 | DaimlerChrysler | 1999-2001 | auxiliary arm above main arm; two arms per half | field extended upward | ? | url |
| P42 | US 3,253,206 (US 2,985,024) | General Motors | 1963 (1958) | eccentric crank shaft in worm gear + latch; unidirectional motor | depressed park | OK* | yes |
| P43 | US 3,694,723 | Schneider et al. | 1970 | solenoid + cam change crank radius | park outside wiping area | OK* | yes |
| P44 | CA 1 055 660; US 3,705,520 | General Motors | 1976; 1971 | solenoid-pinned park linkage; fluid-shifted eccentric | depressed park | OK* | 1 yes |
| P45 | US 3,665,772; 4,924,726; 5,392,486; 5,388,482; 5,570,488 | Ford; GM; Trico; ITT | 1970-95 | reverse-to-park eccentric cranks | depressed park | X | url |
| P46 | CN 101180196 | Valeo | 2004 | cross-linked (crossed-rod) drive in the linkage | large angles / offset planes | OK | url |
| P47 | DE 10 2010 008 211 | Daimler | 2010 | eccentric disc + control wheel in arm drive | non-uniform drive from rotating motor | OK | url |
| P48 | US 5,333,351; US 5,090,081 | Mitsuba; Aisin | 1992; 1989 | eccentric cam in linkage changes wipe angle | variable arcuate pattern | X / ? | 1 yes |
| P49 | US 11,541,846 (US 2019/0270431) | Tesla | 2018 | linear electromagnetic carriage on magnet rail | wipes full width with one blade | X | yes |
| P50 | US 2025/0042364 (EP 4 444 584) | Tesla | 2021 | single-motor pantograph with sliding middle arm | - | OK | yes |
| P51 | US 2026/0285259 | Ferrari | 2025 | single arm with pure-translation section on a guide | - | X | url |
| P52 | US 11,628,807 | GM | 2019 | track-guided carrier + rotating arm | - | X | url |
| P53 | US 11,465,588 | DY Auto | 2020 | linear carriage, cam turns arm for park | park parallel to rail | ? | yes |
| P54 | DE 20 2015 103 480 U1 | Ford | 2014 | telescoping head following fixed curved guide rail | reach set by rail shape | OK | url |
| P55 | (see P21) | | | | | | |
| P56 | DE 101 46 638 | Fischer | 2001 | continuously rotating double-winged wiper | no reversal | OK | url |
| - | ES 2 297 362 | SEAT | 2004 | arm parks against A-pillar | park out of view | n/a | url |
| - | US 6,946,810 | Bosch | 2001 | two opposed wipers, two motors, phi(t) control | - | X | url |

Count: 56 note entries covering about 95 individual patent documents; 39 PDFs saved.

### B.2 Per-patent notes

#### B.2.1 Variable-length ("lifting", "Hubwischer", "eccentric sweep") single arms

**P1. US 4,447,928 A (= DE 31 25 628 C1) - "Windshield wiper arrangement" - Daimler-Benz AG - priority 1981-06-30,
granted 1984** (inventors Schuch, Naegele, Jambor, Bruno Sacco). https://patents.google.com/patent/US4447928A/en
- Mechanism [FACT]: telescopic single arm. The lower arm portion 3 is a housing 7 fixed to the oscillating wiper shaft 6.
  An internally toothed ring gear 10 is fixed in the housing concentric with shaft 6. A first pinion 11 sits on a shaft
  fixed to the vehicle and meshes with the ring gear; it drives a second pinion 12 that is free to rotate on shaft 6.
  A crank ("connecting rod 8") is fixed to pinion 12 and is hinged to a second rod 9 that is hinged to the sliding upper
  arm portion 4 carrying the blade. As the housing oscillates, the fixed-axis idler turns the coaxial pinion the other way,
  so the crank rotates relative to the housing and pumps the slide in and out: "the crank drive rotates in one direction,
  and the wiper arm 1 pivots in the other direction".
- Coverage claim [FACT]: "during one pivot phase of the wiper arm 1, the wiper arm 1 reaches a minimum length three times
  and a maximum length twice, thereby ensuring an optimum wiping field". No percentage is given in the patent.
- Fit [INFERENCE]: fully compatible - the lift is slaved kinematically to the arm angle, so any crank-rocker drive from a
  unidirectional motor works. Model: r(theta) = slider-crank(psi), psi = psi0 + k*theta with k chosen so psi advances 720 deg
  over the wipe angle (3 minima at both reversals and mid-stroke, 2 maxima toward the upper corners).
- Prior art it cites: DE-OS 23 64 427 (Bosch, P6) - "very bulky drive".

**P2. US 4,625,359 A - "Windshield wiper unit" - Daimler-Benz AG + SWF (Gustav Rau) - priority 1983-07-08, granted 1986.**
https://patents.google.com/patent/US4625359A/en
- Mechanism [FACT]: the production-style layout. Housing 13 is fixed to wiper shaft 10 and oscillates. A slide 16 runs in
  two bearings 17/18 radially to the shaft axis. A crankshaft 27 is carried IN the housing, parallel to and behind the
  wiper shaft; it carries a gear wheel 32 meshing with a gear ring 33 "immovably supported by the frame 11" (vehicle-fixed,
  concentric with the wiper shaft; externally toothed in Fig. 1). So gear 32 is a planet rolling on a fixed sun as the
  housing swings; crank 28 + connecting rod 30 push the slide. "How many strokes are made during half a wiping cycle depends
  on the gear ratio between the gear ring 33 and the gear wheel 32 ... this ratio will be chosen so that the crank 28
  performs about two revolutions during this time, the slide 16 being withdrawn a large distance in the parking position".
  The patent's own contribution is packaging: the rod attaches to the slide between the bearings, and bearing spacing is
  at least the stroke.
- Coverage claim [FACT]: none numeric; purpose is compactness and low bearing load.
- Modelling note [INFERENCE]: planet rotation relative to housing = theta * (Z_ring / Z_planet) for an external fixed
  sun; two crank revolutions over wipe angle THETA means Z_ring/Z_planet = 720 deg / THETA (e.g. 4.0 for a 180 deg sweep,
  4.5 for 160 deg).
- Related packaging/assembly patents by the same team (not separately described): US 4,594,746 (arm fastening to slide,
  Daimler+SWF 1983), US 4,641,389 (gear timing tooth so the crank phase cannot be mis-assembled, SWF 1984),
  US 4,648,148 (slide guidance, SWF 1984), US 4,979,259 (housing volume / longer blade, SWF 1986),
  US 4,817,236 (Daimler 1986: hollow drive shaft + through bolt so the gear casing can be fitted after the windshield).

**P3. US 3,831,220 A (= DE 22 15 307) - "Windshield wiper system for vehicles" - Daimler-Benz - priority 1972-03-29.**
https://patents.google.com/patent/US3831220A/en
- Mechanism [FACT]: wiper arm slides lengthwise in a guide member that the motor swings to and fro; a toothed segment
  coaxial with the guide pivot is fixed to the vehicle; two levers hinged together form a toggle between the arm and the
  guide, and the guide-side lever carries a pinion meshing with the fixed segment, so swinging the guide rotates the lever
  and shifts the arm. The German text states the motivation: "the upper corners of the windshields are generally not
  reached by the wiper blades".
- Fit [INFERENCE]: compatible; the earliest gear-slaved lift I found from Daimler.

**P4. DE 34 05 131 C1 - "Drive for single-arm window wiper" - Daimler-Benz - priority 1984-02-14.**
https://patents.google.com/patent/DE3405131C1/en
- Mechanism [FACT]: moves the lift gearing out of the exposed arm hub. First crank drive 13 from the wiper motor swings
  the housing through a hollow shaft 14; the motor-side toothed-belt pulley 9 (or chain wheel) drives, via a toothed belt 15
  or roller chain, a pinion 16 coaxial with the housing whose axle 17 passes through the hollow shaft and drives a second
  crank drive 20 that extends/retracts the blade. Stated problem with P1: the planetary gear must sit unprotected in
  front of the windshield and so needs an absolutely sealed housing.
- Fit [INFERENCE]: compatible and interesting for us: the lift crank is driven by a CONTINUOUSLY rotating shaft
  (belt from the motor), i.e. two concentric outputs - an oscillating one for sweep and a rotating one for lift - from
  one unidirectional motor. Lift frequency is then set by the belt ratio, not by the wipe angle.

**P5. DE 37 42 635 C2 / A1 - "Stroke-controlled windshield wiper system" - Daimler-Benz - priority 1987-12-16**
(inventor Lebershausen). https://patents.google.com/patent/DE3742635C2/en
- Mechanism [FACT]: crankcase (arm housing) and lift mechanism get SEPARATE drive shafts 6, 7 from a gearbox 3 that
  drives the first shaft non-uniformly and the second uniformly, "to generate different movement paths (26, 27) on the
  forward and return stroke of the wiper". Background section describes DE-PS 22 25 339 (SWF, two semicircular gear
  rims + cable pulley) and DE-PS 31 25 628.
- Coverage relevance [INFERENCE]: forward and return paths differ, so the union of both strokes is larger than either;
  NHTSA interpretation 9194 (see D.4) confirms that the union over a full cycle is what counts under FMVSS 104.

**P6. DE 23 64 427 A1/C3 - "Wischanlage" - Robert Bosch GmbH - priority 1973-12-22.**
https://patents.google.com/patent/DE2364427A1/en
- Mechanism [FACT]: wiper arm on a slider that moves in a pendulum-driven guide; the slider can move beyond the pivot
  axis of the guide; push rod + tension cable drive an eccentric roller with an articulated link to the slider (rack and
  pinion variant). Abstract: "the swept area of the blade becomes near rectangular". Stated purpose: windshields much
  wider than tall where one blade gives "a sufficiently large wiped field only if the pendulum blade is extended
  radially as soon as it points toward the corner regions".
- Siblings by the same Bosch inventor (Hoyler), all 1974: DE 24 17 128 (slotted sliding shaft with an internal rack; a
  pinion on the drive shaft driven by an eccentrically mounted gear reciprocates the rack "with a frequency twice that of
  the main wiper drive"), DE 24 30 831 (cable inside a hollow arm, pushed by a cam wheel: "a nearly rectangular area is
  wiped"), DE 24 30 163 (endless belt; page not retrievable).

**P7. US 4,991,252 A - "Variable length windshield wiper arm assembly" - General Motors - priority 1985-09-09.**
https://patents.google.com/patent/US4991252A/en
- Mechanism [FACT]: base oscillates on the body below the centre of the windshield; blade support arm slides on the base
  on one outboard slide bearing; a HYPOCYCLOIDAL gear set on the base (rotary input coaxial with the pivot, straight-line
  output - a Cardan-circle drive) both guides and reciprocates the inboard end of the arm; a planetary set on the body
  driven by the base turns a transmission shaft "at a rate of about 720 deg for each angular stroke of the base through
  the wiping arc". Background text describes the generic pattern: minimum length at the outer limits and mid-arc,
  maximum "generally midway between the mid-arc position and each of the outer angular limits".
- Fit [INFERENCE]: compatible. The Cardan (2:1 hypocycloid) straight-line output gives exactly sinusoidal lift
  r = r0 + s*cos(4*theta*180/THETA) without a connecting-rod harmonic - easy to model.

**P8. US 4,570,283 A - "Variable reach windshield wiper system" - General Motors - priority 1985-02-28.**
https://patents.google.com/patent/US4570283A/en
- Mechanism [FACT]: drive plate on an oscillating transmission shaft; wiper support arm rotates with the plate and can
  shift radially; a scissors (lazy-tong) linkage pivoted on the shaft and attached to the arm; a follower at the scissors'
  control pivot runs in a CAM CHANNEL FIXED TO THE BODY, so the body-fixed cam profile directly dictates reach versus
  angle (scissors multiply the cam rise).
- Fit [INFERENCE]: compatible and the most general: r(theta) is an arbitrary cam function, so the outer blade tip can be
  made to trace the glass outline (rectangle/trapezoid) instead of a fixed 2-lobe sinusoid.

**P9. US 4,418,440 A - "Windshield wiper apparatus" - General Motors - priority 1982-07-06.**
https://patents.google.com/patent/US4418440A/en
- Mechanism [FACT]: guide arm oscillates about a pivot; wiper arm telescopes on it; the inner end of the wiper arm is
  carried by "an endless belt drive means ... in a noncentric path with relation to the rotary axis of oscillation of the
  guide arm". [INFERENCE from the abstract: a belt/chain running round a loop that is not concentric with the pivot
  carries the arm root; the arm swings because its root travels round the loop and extends because of the eccentricity.]
- Fit [INFERENCE]: compatible and naturally UNIDIRECTIONAL (belt runs continuously one way) - no crank-rocker needed.

**P10. US 4,787,115 A (EP 0 210 762) - "Windscreen wipers" - Jaguar Cars - priority 1985/86.**
https://patents.google.com/patent/US4787115A/en
- Mechanism [FACT]: two-part arm, second member slides axially on the first; a fluid (hydraulic/pneumatic) actuator on
  the arm, valved by a cam fixed relative to the pivot, extends/retracts the arm versus angle.
- Fit: needs a fluid power source - outside our pure-linkage constraint; listed as evidence Jaguar studied a lifting
  single wiper for the XJ-S/XJ40 era single-arm cars.

**P11. EP 0 148 420 B1 and EP 0 218 192 A1 - Fiat Auto - priorities 1983-12-07 and 1985-10-08.**
https://patents.google.com/patent/EP0148420B1/en , https://patents.google.com/patent/EP0218192A1/en
- Mechanism [FACT]: single-blade wiper whose blade-support arm slides on an arm-support casing that is swung by an
  articulated transmission through a hollow shaft; a coaxial inner shaft takes motion from the same motor through gears
  31-33 and drives a connecting-rod/crank (23, 24) in the casing that slides the arm (EP 0 218 192). EP 0 148 420
  states the problem: a single-blade wiper wipes "a circular sector ... along an arc generally less than 180 deg" so
  "the two upper" corner zones stay unwiped.
- Fit [INFERENCE]: compatible (one motor, gears + crank).

**P12. US 4,949,420 A and US 5,093,953 A - "Windshield wiper for (sweeping a) non-circular (area/wiping)" - Valeo Systemes
d'Essuyage - priorities 1989-03-09 / 1989-04-17.** https://patents.google.com/patent/US4949420A/en ,
https://patents.google.com/patent/US5093953A/en
- Mechanism [FACT]: arm slides radially in a crank member that oscillates with the motor spindle. '420: a flexible band
  runs a sinuous path over pulleys inside the crank member, one end anchored to the crank member and the other to the
  arm, with a return spring - band take-up versus angle sets the extension. '953: a control component with eccentrically
  spaced pivots and a coupling member moves the arm from "an entirely semicircular path ... to a non-circular path ...
  in at least two portions of the wiping pattern".
- Fit [INFERENCE]: compatible; band-and-pulley gives large stroke in a slim arm.

**P13. US 4,868,947 A - "Motor vehicle wiper" - Asmo - priority 1987-09-30.**
https://patents.google.com/patent/US4868947A/en
- Mechanism [FACT]: telescopic arm; upper arm driven by "a compact double mechanism which comprises a crank, a pinion and
  a pair of racks". [INFERENCE from the abstract: the pinion rolls between a fixed rack and a moving rack so the slide
  travels twice the pinion-centre stroke.] "the wiping area is advantageously enlarged".
- Related Japanese abstracts: JP S63-87344 (Nissan, 1986: planet gear on the swinging frame meshing with a body-fixed
  internal gear, links, stepped gears and racks), JP S62-199557 (Nippondenso, 1986: fixed guide groove/cam + roller +
  stroke-multiplying bellows piston).

**P14. US 5,369,837 A - "Windshield wiper arrangement with an arm of variable active length" - SMH Management Services
(Swatch) - priority 1992-04-21.** https://patents.google.com/patent/US5369837A/en
- Mechanism [FACT]: two coaxial oscillating shafts with DIFFERENT amplitudes. The arm support element 6 turns with the
  first shaft; the arm can translate in it; a crank 24 on the second shaft (larger amplitude) is articulated to the arm.
  [INFERENCE] Because the crank swings further than the support, the crank pin moves relative to the support and slides
  the arm.
- Fit [INFERENCE]: compatible - two rockers of different length on one crank-rocker give the two amplitudes. A neat way
  to get lift with NO gears: r(theta) follows from the triangle (pivot, crank pin, arm).

**P15. US 5,181,293 A - "Wiper system with extendible wiper arm" - Baumgarten / Egner-Walter / Schmid (SWF) - priority
1988-07-26.** https://patents.google.com/patent/US5181293A/en
- Mechanism [FACT]: lift is driven through a "stroking shaft coaxially running to the wiper shaft", connected by a
  stroking swivel lever and a coupler to an intermediate lever that the motor swings about a fixed axis. "the coupler
  passes a dead center when the intermediate lever is swivelling from the one reversing position to the other, in which
  dead center the coupler reverses the direction of its motion" - i.e. a frequency-doubling toggle: one sweep produces an
  out-and-back lift.
- Fit [INFERENCE]: compatible, gearless; gives ONE lift maximum per sweep (good for a passenger-side arm reaching one
  upper corner - the W140/W210-era tandem "Hubsteuerung" use case) rather than two.

**P16. US 4,584,734 A - "Windscreen wiper system" - Leroy & Flamme - priority 1984-02-28.**
https://patents.google.com/patent/US4584734A/en
- Mechanism [FACT]: two wipers; one has controlled sweep AND extension-retraction. Three coaxial shafts; two carry the
  wiper arms (same direction), the third oscillates at the same frequency in the OPPOSITE direction and controls the
  extension; three rocking levers on the shafts are driven by one bar mechanism from one geared motor.
- Fit [INFERENCE]: compatible; counter-rotating coaxial rocker = cheap way to get relative rotation for a lift crank.

**P17. US 4,649,590 A, US 4,847,941 A, US 4,813,099 A, US 4,815,159 A, US 4,639,966 A - Robert Bosch GmbH, 1984-86**
(inventors Kuehbauch, Merkel, Kolb). https://patents.google.com/patent/US4649590A/en (others same pattern)
- '590 [FACT]: adds "a straight-line shifting movement in the direction of elongation of the wiper arm" with a lever
  mechanism of two four-joint (Roberts/Watt-type) straight-line guides instead of a sliding bearing.
- '941 [FACT]: gear + stationary toothed segment + crank and rod, plus an intermediate drive "to enlarge a path of the
  translatory movement" (stroke multiplier).
- '099 [FACT]: radially displaceable lifting element on a guide piece; the wiper arm is hinged to the SIDE of the lifting
  element.
- '159 [FACT]: mass balancing - "the wiper element is formed of two parallel portions which execute radial motions in
  opposite directions".
- '966 [FACT]: a rope drive synchronised with the sweep adjusts the blade relative to the arm as a function of angle.

**P18. US 4,995,135 A - "Oscillating wiper device" - Bosch - priority 1986-11-08.**
https://patents.google.com/patent/US4995135A/en
- Mechanism [FACT]: inner arm guides a rod-like outer arm that can both slide and ROTATE about its own long axis; a
  control element twists the outer arm as it sweeps so the blade stays near-normal to a spherically curved windshield.
  Background text is a good statement of why single-arm systems are hard: the "deviation from the normal line" grows
  toward the strongly curved side regions and "the conditions which occur in so-called single-lever wiper systems are
  particularly difficult to master, since the wiper blade must treat both sharply curved side areas".

**P19. DE 34 47 438 C2 - Zikeli - priority 1984-12-27** - lift mechanism with a Scotch yoke ("Kreuzschleife") and a
spur planetary gear; stated advantage: the lift is "a sine function of time ... a harmonic oscillating movement" and it
can be built as a retrofit kit. https://patents.google.com/patent/DE3447438C2/en

**P20. US 5,408,719 A - "Single arm windshield wiper assembly with a telescoping wiper blade" - Chrysler - priority
1994-06-06.** https://patents.google.com/patent/US5408719A/en - REVERSIBLE motor with two actuator sub-assemblies
(one swings, one telescopes). Violates constraint (reversing motor); listed for completeness.

**P21. US 5,333,350 A - "Unidirectional wiper apparatus" - Mitsuba - priority 1992-03-10.**
https://patents.google.com/patent/US5333350A/en
- Mechanism [FACT]: "non-reversing wiper blade": a slide bar carrying the blade is held in a housing that a wiper motor
  rotates UNIDIRECTIONALLY (full turns); a second actuating motor slides the bar to its two end positions so the blade is
  presented to the glass each half-turn. Violates constraint as written (two motors), but the idea - a blade that never
  reverses and is shifted through the pivot each half turn - could be cam-driven from one motor [INFERENCE].

**P22. US 4,813,095 A (Sato 1987), DE 10 2010 021 573 A1 (GM 2010), US 9,802,575 B2 (Nissan N.A. 2016),
US 10,556,569 B2 / US 10,525,938 B2 (Asmo->Denso 2015/16).**
- Sato [FACT]: a secondary "traveler" blade slides along the main blade, extended by a cable during the sweep.
- GM DE'573 [FACT]: blade oscillates along the arm at 5x the wipe frequency (scrubbing), magnets + return spring.
- Nissan [FACT]: sensors round the glass periphery + adjustable-length wiper keep the tip at a set distance from the
  boundary (actively controlled).
- Denso '569 [FACT]: first drive source rocks the arm, a SECOND drive source "extends and retracts the first wiper arm
  in the longitudinal direction", coordinated by a control unit. '938 [FACT]: second motor "changes a wiping range";
  background states the tandem problem: glass is "substantially in the shape of an isosceles trapezoid", so the
  passenger-side upper return position leaves an unwiped upper corner. These are the patents behind the Lexus LS (2017-)
  passenger-side extending wiper [UNVERIFIED link to the production car]. Two actuators - violates constraint, but the
  target swept shape is the same one a cam/linkage would have to produce.

#### B.2.2 Blade-angle control and four-bar ("four-joint") arms

**P23. US 3,758,911 A - "Window wiper in particular for a vehicle windscreen" - Automobiles Peugeot + Regie Renault -
priority 1970-06-16.** https://patents.google.com/patent/US3758911A/en
- Mechanism [FACT]: single wiper; "the wiper blade is pivotable about the wiper arm and a link connects a point of the
  blade offset from the pivot axis of the blade to a journal which is radially offset with respect to the pivot axis of
  the arm". Extra arrangements let the link follow when the arm is lifted off the glass for cleaning.
- Coverage claim [FACT]: "wipes a larger area of the windscreen since the blade is practically parallel to the bottom
  edge of the windscreen at each extreme position".
- Fit: compatible. The archetype of A.5.

**P24. DE 25 13 273 A1 - Volkswagen - priority 1975-03-26** - sprung blade-to-arm joint + stop near the top of the side
edge; blade parks parallel to the lower edge and is knocked parallel to the pillar at the outer reversal. "A large area
of wiping is thus covered using simple techniques and without special wiper arms." Compatible (passive).
https://patents.google.com/patent/DE2513273A1/en

**P25. US 4,790,046 A - "Windshield wiper device with a non-circular sweeping motion" - Equipements Automobiles Marchal
- priority 1985-01-04** (inventor Eustache). https://patents.google.com/patent/US4790046A/en
- Mechanism [FACT]: single blade. The main arm carries at its tip a rocker arm hinged about a transverse axis parallel to
  the glass; the blade hangs from the rocker; an auxiliary arm controls the rocker so the blade is displaced "in a
  direction which is substantially parallel to its longitudinal direction". The main and auxiliary arms are driven with an
  angular phase offset so that the blade ends "describe paths having the shape of a curved and flattened figure 8 whose
  concave area faces the axis of rotation", crossing on the vehicle axis; the blade follows "a first path during an outward
  stage ... and a second path, which differs from the first path, during a return stage".
- Coverage claim [FACT]: such devices "enable the cleaning of a wider surface area"; "the increase in the surface area
  cleaned is substantially disposed between the axis of the vehicle and the two angular end positions".
- Fit [INFERENCE]: compatible - two rockers with a phase offset from one crank. This is the linkage-only way to get
  different out and return paths (compare P5), and the union counts (D.4).

**P26. US 4,791,696 A - Durtnal - priority 1987-01-28** - blade articulated to the arm through a link standing normal to
the glass; a control lever on that link carries a follower running on a cam surface associated with the drive shaft.
Compatible. https://patents.google.com/patent/US4791696A/en

**P27. US 6,564,419 B2 (= US 2002/0100137 A1) - "Wiper apparatus having four-bar linkage mechanism" - Asmo - priority
2001-01-29.** https://patents.google.com/patent/US6564419B2/en
- Mechanism [FACT]: see A.7 (first lever driven, second lever idle, third lever = coupler with an OFFSET arm support
  shaft). A second claim set adds a second, ordinary wiper arm on a stationary pivot, i.e. a tandem system whose one arm is
  the four-bar arm. Objectives listed: "a wide wiping range, an improved vehicle appearance, easy component layout" and no
  dedicated cover (the linkage sits below the cowl; only the arm shaft comes through).
- Fit: compatible. Geometry labels Z1-Z4, D, L in Figs. 1-2 give a ready-made parametrisation.

**P28. US 6,976,285 B1 (DE 198 07 062) - "Four-hinged wiper arm" - Valeo Auto-Electric - priority 1998-02-20.**
https://patents.google.com/patent/US6976285B1/en - connecting rod pivoted to a driving arm and a control arm; a hinged
part with the blade is sprung against the glass; the invention is rolling bearings at the hinge points "to ensure good
wiping quality and low-noise operation over a long service period" (i.e. hinge play/wear is the known weakness of this
architecture). Federal-Mogul EP 2 177 405 B1 (2008) is the same topic.

**P29. Bosch four-link arm family - JP 2003-534972 A / RU 2 259 289 (priority 2000-05-30), US 6,782,580 B1 (1999),
US 7,257,856 B2 (2001), US 8,584,303 B2 (2008), US 4,683,605 A and US 4,720,885 (Leroy & Flamme, 1984).**
https://patents.google.com/patent/US6782580B1/en , https://patents.google.com/patent/US7257856B2/en ,
https://patents.google.com/patent/US4683605A/en
- [FACT] '972: drive lever fixed to the drive shaft, hinged through a coupling element to a guide link pivoted on the body;
  drive lever at about 90 deg to the coupling element in park and adjustable about an axis crossing the drive-shaft axis;
  ball joint to the guide rod (attack-angle adjustment). '580: coupling element made in two parts joined by a joint.
  '856: arm on two cranks at coupling points A and B with means "to modify the distance between the two coupling points";
  "both cranks driving the wiper arm are causally driven". '605: spatial five-link linkage (frame, swinging member, two
  rods, swinging lever driven by a "pushing crank transmission") with one spherical joint and one oblique revolute.
  ('720,885 is cited by Denso P30 as the same four-joint-link family; I did not open it.)
- Fit: compatible.

**P30. US 5,920,948 A - "Wiper device" - Denso - priority 1996-04-02.** https://patents.google.com/patent/US5920948A/en
- [FACT] two drive links in series between a stationary joint and the arm; the first movable joint crosses the line from
  the stationary joint to the second movable joint so the links are aligned (maximum reach) part-way through, and "are
  folded when the wiper arm ... turn[s] and reverse[s] its course". Numbers: max cross angle between first drive link and
  arm "less than 65 deg"; "less than about 8 deg" at the lower turning position. Goal: "wipe out a wider portion [of] the
  corner area" with a compact mechanism.

**P31. EP 1 708 910 B1 - Valeo Wischersysteme - priority 2004-01-26.** https://patents.google.com/patent/EP1708910B1/en
- [FACT] wiper arm with the four-joint lift kinematics PLUS a blade support hinged to the arm and steered by a connecting
  rod to a body-fixed pin near the wiper shaft, so the blade axis is "parallel or substantially parallel to a respective
  adjacent edge of a vehicle window" in park (lower edge) and at the reversal (A-pillar). I.e. A.7 + A.5 combined.
- Coverage claim [FACT]: lift "not only optimizes the wiping field"; for small cars with a relatively tall windscreen a
  single such arm can reach the legally prescribed field.

**P32. DE 33 32 931 A1 - SWF - priority 1983-09-13.** https://patents.google.com/patent/DE3332931A1/en - oscillating
bearing housing; the arm is hinged to TWO cranks whose axes are fixed in the housing and which are gear-driven relative to
the housing during the swing - a geared parallel-crank lift without a sliding guide.

**P33. US 4,995,135 / US 5,384,932 (Battlogg) / US 2002/0056168 A1 (Honda) - blade attack-angle (roll) control.**
- Bosch '135: see P18. Battlogg '932: blade assembly pivoted about an axis parallel to its length, rolled by a cam
  follower "for maintaining a substantially constant attack angle of the wiper blade on a curved windshield".
  Honda US 2002/0056168 (priority 2000): blade holders with cam-driven pivoting members twist the rubber so "the opposite
  ends of the blade rubber [maintain] a perpendicular relation to the windshield"; its background quantifies the problem
  as an "error angle" that at one position is alpha along the whole blade but at the turning position becomes 2 to 3 times
  alpha and differs between blade ends. https://patents.google.com/patent/US20020056168A1/en
- Relevance: any design that pushes a long blade into the curved corners needs this check (D.3).

#### B.2.3 Moving pivots, trochoid and near-linear linkages, two-blade arms

**P34. US 3,590,415 A - "Automotive windshield wiper" - Nissan - priority 1969-01-09.**
https://patents.google.com/patent/US3590415A/en - see A.9. [FACT] trochoid by counter-rotating crank and arm at angle
ratio m; example m = 2, R = 3.286 crank lengths, arm rotation up to 50 deg (so 100 deg of crank rotation); belt and
equal pulleys; parallelogram keeps the blade perpendicular to the straight path; "near square" swept area per wiper.

**P35. US 6,065,179 A - "Wiper device with linear wipe pattern" - Mitsuba - priority 1997-09-26.**
https://patents.google.com/patent/US6065179A/en - see A.9. [FACT] six links, no gears; blade "reciprocatively moves
parallel to itself"; "can wipe substantially the entire rectangular windshield surface"; includes a computer simulation
figure (Fig. 4) and three embodiments (holding link anchored on the guide link or on the drive link).

**P36. US 6,966,095 B2 - Brown - priority 2004-03-24** - three-gear train moves a pivot point on the arm on a circle about
a virtual pivot so the blade assembly "track[s] in a linear path across the windshield"; "rectangular field"; aimed at
"low aspect ratio windshields". https://patents.google.com/patent/US6966095B2/en

**P37. EP 0 704 358 B1, EP 0 406 096 B1, FR 2 887 832 A1 - Valeo - 1989-2005** - rotating drive housing + arm pivot on
it + belt or three-pinion train from a body-fixed input member ("non-circular wiping", "elliptical scanning"). EP 0 406 096
states the purpose: rotation combined with translation gives "a non-circular trajectory increasing the wiping field in a
given direction" (citing FR 2 563 788). https://patents.google.com/patent/EP0704358B1/en

**P38. DE 25 47 661 A1 - Daimler-Benz - priority 1975-10-24.** https://patents.google.com/patent/DE2547661A1/en
- [FACT] two (or more) wipers of about equal length and angle whose pivot spacing exceeds the blade length; the DRIVER's
  wiper lever parks in front of the driver, and "the driver's wiper arm is mounted on a reciprocating frame swung by the
  linkage, to periodically displace the pivot point of the wiper into the upper corner of the windscreen. This imparts an
  elliptical sweep". "Any dirt, snow etc. left in the centre of the windscreen by the driver's wiper is removed by the
  downwards sweep of the offside wiper." The description lists the design goals for a car wiper system: wipe as much of
  the screen as possible; keep the arms as parallel as possible to the air flow; park below the lower tangent of the eye
  ellipse; pivots close to the lower glass edge so arms are short; bulky drive parts off the vehicle centre plane.

**P39. US 8,046,866 B2, US 8,533,898 B2 - Asmo - 2007 / 2008.** https://patents.google.com/patent/US8046866B2/en ,
https://patents.google.com/patent/US8533898B2/en - [FACT] '866 (citing JP 2002-225679 = P27): the wiper support shaft
moves across the vehicle in an opening of the cowl louver via the four-bar so that "even in a case where a length of a
wiper blade ... is increased to increase a wiping area ..., interference of a distal end portion of the wiper blade with an
A-pillar ... can be limited by moving the wiper support shaft at a lower return position". '898: "wiping range enlarging
mechanism" that moves the basal portion of the arm so the basal wiping angle exceeds the distal wiping angle at the
upper reversal (the blade ends parallel to the pillar instead of toeing into it).

**P40. US 5,119,524 A - "Single wiper with supplemental wipe pattern" - General Motors - priority 1991-05-20.**
https://patents.google.com/patent/US5119524A/en - see A.10. [FACT] primary blade covers "most of the driver side";
secondary blade length is "substantially equal to the differential between the primary blade and the windshield lower
edge"; it "reaches almost to the passenger side lower corner, comes closer to the passenger side upper corner, but
retracts sufficiently to miss the upper windshield edge"; retrofittable because the post is in the conventional place.
Companion: GM US 5,119,523 "Retract to park" - passenger blade "extends and retracts in a parallel swinging motion",
retracted automatically by the depressed-park action, because the passenger wiper "must have an effective wiping length
that is longer [than] the space available in which to depress park".

**P41. DE 101 04 859 A1 and DE 199 49 446 C2 - DaimlerChrysler - 2001 / 1999** - main central arm + auxiliary arm
extending the field upward; two arms per windshield half. (Abstracts only.)

#### B.2.4 Drives, wipe-angle and park mechanisms

**P42. US 3,253,206 A - "Windshield wiper actuating mechanism" - General Motors (Delco) - priority 1963-12-23**
(improving Contant et al. US 2,985,024, 1958). https://patents.google.com/patent/US3253206A/en
- [FACT] "designed for use with a unidirectional electric motor"; the crank arm sits on a shaft carried in an ECCENTRIC
  bore of the worm gear; in running the crank assembly is locked to the gear and turns with a fixed throw; for parking "a
  latch engageable with the crank assembly" interrupts the drive and "substantially arrest[s] rotation thereof such that
  continued rotation of the [gear] increases the throw of the crank assembly to move the wiper assemblies to a depressed
  parked position"; at maximum throw the park switch opens.
- Fit: this is the depressed-park solution that does NOT reverse the motor (needs only a latch/solenoid).

**P43. US 3,694,723 A - Schneider et al. - priority 1970-12-30 (Germany)** - crank member slidable along a guide fixed to
the motor shaft, spring-biased; on switch-off a solenoid-controlled follower engages a cam turning with the crank ("a steep
ascent surface and an extended descent surface") and changes the crank radius so the arm parks "outside the wiping area".
Non-reversing. https://patents.google.com/patent/US3694723A/en

**P44. CA 1 055 660 A - General Motors - priority 1976-01-28** - park control linkage placed between the transmission
drive link and the wiper drive shaft, held in its running geometry by a solenoid pin; releasing the pin lets the linkage
fold to a second angular relation that parks the wipers "out of the operator's vision". Non-reversing, and independent of
the motor/gearbox. https://patents.google.com/patent/CA1055660A/en
Also GM US 3,705,520 (1971; crank shaft eccentric in the drive member, unlocked and counter-rotated by fluid pressure to
increase the throw).

**P45. Reverse-to-park family (VIOLATE constraint; listed so they are not confused with P42-P44):** Ford US 3,665,772
(1970, "rotation sensitive, spring-loaded, double latch" on an eccentric); GM US 4,924,726 (1989); Trico US 5,392,486
(1993); ITT US 5,388,482 (1993: eccentric driver + spring pin + cam plate; "when the direction of rotation of a drive
motor is reversed" the crank arm lengthens); Ford US 5,570,488 / US 5,548,863 / US 5,826,294 (1995; clutch + gears vary
both park and wiping range with a reversible motor).

**P46. CN 101180196 A (Valeo Wischersysteme, priority 2004-12-18) - "cross-linked drive" (Kreuzlenker)** - two joint
supports connected by at least two crossing rods placed in the drive train. This is the "cross-over linkage" that Valeo's
catalogue says is required for wipe angles above about 95-103 deg (D.1). https://patents.google.com/patent/CN101180196A/en

**P47. DE 10 2010 008 211 A1 - Daimler - priority 2010-02-17** - wiper arm holder driven from the drive axle through an
eccentric disc whose motion is steered by a control wheel on a separate support axle held to a stationary counter bearing;
a continuously rotating wiper motor drives the eccentric through a thrust link. (Abstract only; an eccentric/cam-in-the-
drive solution for a non-uniform or lift-superposed motion from a unidirectional motor.)
https://patents.google.com/patent/DE102010008211A1/en

**P48. US 5,333,351 A (Mitsuba 1992) and US 5,090,081 A (Aisin 1989)** - wipe-angle variation by moving an eccentric cam
in the linkage (Mitsuba: with an actuating motor - violates; Aisin: two cam members and a secondary lever shift the
effective centre).

#### B.2.5 Linear, rotary and wiper-less

**P49. US 11,541,846 B2 / US 2019/0270431 A1 - Tesla - priority 2018-03-05** - electromagnetic linear wiper (A.13).
**P50. US 2025/0042364 A1 / EP 4 444 584 A1 - Tesla - priority 2021-12-06** - single-motor pantograph with a sliding
middle arm, and a second variant where "an actuator is coupled eccentrically to the second wiper arm so as to convert
rotary motion of the actuator to reciprocating motion" (A.6).
**P51. US 2026/0285259 A1 - Ferrari - priority 2025-03-21** - single arm with a pure-translation section on a body guide.
**P52. US 11,628,807 B2 - GM - 2019** - track-guided carrier + rotor. **P53. US 11,465,588 B2 - DY Auto - 2020** - linear
carriage with cam-turned arm and rail-parallel park. **P54. DE 20 2015 103 480 U1 - Ford - 2014** - telescoping head guided
by a fixed curved rail. **P55. US 5,333,350 A - Mitsuba** (P21). **P56. DE 101 46 638 A1 - Fischer - 2001** - continuously
rotating double-winged wiper.


<!-- SECTION-C -->
## C. Drive linkages from a unidirectional motor

### C.1 The standard crank-rocker

- [FACT] "Conventional wiper drives have only one direction of rotation, and the direction of wiping is changed
  mechanically" (Bosch-derived text, https://harshparmar.wordpress.com/2011/08/31/tandem-wipers/ ). A worm-geared DC motor
  turns a short crank ("motor lever"); a connecting rod drives a rocker ("wiper bearing lever") fixed to the wiper shaft.
- Sizing rule of thumb [FACT, Valeo "Components and design data for commercial vehicles" 08/2004, section 1.2, p. 13-14;
  saved as `assets/papers/valeo_wiper_catalog_xsimulator.pdf`]: with R_M = motor lever radius, R_L = wiper bearing lever
  radius and alpha = wipe angle, **R_M = R_L * sin(alpha/2)**. Worked example in the catalogue: alpha = 80 deg, R_L = 60 mm
  gives R_M = 38.6 mm. Limits printed next to the formula: **R_L / W_L >= 1/7**; **alpha <= 103 deg for a segmental
  (pendulum) wiping pattern; alpha <= 95 deg for a parallel (pantograph) wiping pattern**; "Larger wipe angles can only be
  obtained with a cross-over linkage" (German: "Kreuzlenker"). [INFERENCE: "W_L" is not defined on the page; from context
  it is the wiper arm length, i.e. the rocker should be at least one seventh of the arm it drives.]
  [INFERENCE] The formula is the centric crank-rocker limit: rocker tip travel = 2*R_M = chord 2*R_L*sin(alpha/2), valid
  when the rod is long compared with the crank and roughly perpendicular to the rocker at mid-stroke.
- Typical dimensions from a real system [FACT, Chen et al. 2023, Appl. Sci., in `assets/papers/`]: a "commercially available
  center-driven linkage system": ground distances 210.5 mm and 206.8 mm from motor to the two pivots, crank 45 mm; the
  optimisation ranges used were couplers 150-250 mm and rockers 50-75 mm; transmission angle should stay within 40-140 deg
  (they cite Balli & Chand 2002). With R_M = 45 and R_L = 50-75 the Valeo formula gives alpha = 128-74 deg - i.e. production
  rockers of ~55-65 mm give the usual 85-110 deg.
- Wipe angles seen in the sources: "a typical passenger-car wipe angle is ... about 67 degrees" in one general article
  (madehow.com - weak source); Lucas 14W rack drive gears were sold in 5 deg steps from 90 to 130 deg (retailer listing);
  marine pendulum units 35-120 deg, pantograph 25-90 deg (Hepworth leaflets). The task brief's 80-110 deg band is
  consistent with Valeo's 103 deg ceiling.
- Motion law [INFERENCE]: the rocker angle is nearly sinusoidal in crank angle, slightly asymmetric (quick-return) if the
  crank axis is off the line of the rocker's chord; blade speed is zero at both reversals and maximal mid-stroke. Bosch
  EP 1 940 659 (electronic) deliberately skews the speed curve "whose peaks are closer to the lower reversing position" so
  the blade dwells less in the driver's upper field - a mechanical linkage can do the same with crank offset.

### C.2 Coupling two pivots: parallel vs series

- Parallel ("centre-driven") [FACT, Antonescu et al. 2015, Fig. 1; Chen 2023]: one crank, two connecting rods from the same
  crank pin (or a double crank), one to each rocker. Structurally a Watt chain with two dyads on one crank. Each side's
  wipe angle is set independently by its rocker length; the phase between the arms is set by the pivot/crank geometry.
- Series [FACT, Antonescu 2015, Fig. 2; Wikipedia linkage photo]: crank -> rod -> rocker 1, then a long tie rod from
  rocker 1 to rocker 2. Antonescu's Fig. 2 shows a version with two crossed bars forming a quadrilateral between the
  first rocker stage and the arms, and a parallelogram linking the two wiper rockers. Antonescu et al. 2024 (IOP, saved by
  the literature review) is a "serial" tandem with an amplifying tetrad - see `03_academic_literature.md`.
- Opposed systems: one side driven directly, the other through a crossed tie rod or bell-crank so it turns the other way;
  Valeo's catalogue uses a "double clamping lever" on the motor shaft for large opposed systems (section 4.2.3).
- Spatial reality [FACT]: the three shaft axes are not parallel on a raked, curved cowl, so the rod ends are ball joints
  (Antonescu: "the kinematic couplings in points A, B, C are spherical articulations"). Valeo: the planes of the motor
  lever and the bearing lever may deviate by at most 6 deg.

### C.3 Getting more than ~100-120 deg of wipe from one rotating crank

1. Cross-over ("Kreuzlenker") linkage - Valeo's stated answer (C.1); Valeo CN 101180196 A (P46) shows a crossed-rod stage
   between two joint supports inside the drive train. [INFERENCE] A crossed (anti-parallelogram-like) four-bar stage has an
   angular velocity ratio greater than 1 around its mid position, so it amplifies a 90-100 deg rocker swing to 130-180 deg.
2. Antiparallelogram with the blade on the coupler [FACT, Antonescu 2015 Fig. 4]: crank -> rack bar guided in an oscillating
   box -> gear sector -> antiparallelogram B0-C-D-D0; "the wiping blade M'N' [is] rotated at 180 deg as to the initial
   position MN" - a 180 deg blade rotation with roto-translation.
3. Gear amplification: rack-and-sector or sector-and-pinion on the wiper shaft (the usual rear-wiper solution); the Lucas
   flexible-rack system, where "a connecting rod from the gear wheel slides the flexible rack backwards and forwards" and
   each wheelbox gear converts rack travel to arm swing (howacarworks.com), so angle = rack stroke / wheelbox pitch radius
   and can be set anywhere up to well over 130 deg; forum data: 28- vs 32- vs 40-tooth wheelboxes give progressively
   smaller arcs for the same stroke. Also Albany Magneto CA 2 589 309 "dual sector gear drive" (title only).
4. Six-bar chains (Watt / Stephenson): a second dyad after the rocker. Evidence: Ilmenau DE 100 10 390 (five-bar guide
   driven by a four-bar from one rotary motor); Antonescu 2024 tetrad. I found no supplier document giving "six-bar for
   > 120 deg" as a rule - see F.
5. Four-bar arm head (A.7): the arm itself gains effective angle and reach relative to its drive lever; Asmo US 8,533,898
   makes "a wiping angle of the basal portion ... greater than a wiping angle of a distal portion".
6. Continuous rotation instead of oscillation: belt/chain-carried arm root (GM US 4,418,440), rotary wipers (A.14) - no
   angle limit at all.

### C.4 Driving a second, synchronised motion (lift, blade angle, pivot shift) from the same motor

All of these are slaved kinematically, so no second actuator is needed:
- Gear rolling on a body-fixed gear as the arm swings (P1, P2, P3, P7, P13, P17, P19, P32, P37): lift frequency is tied
  to the WIPE ANGLE via the gear ratio; about two crank turns per stroke for the double-lobed "M" pattern.
- Belt/chain from the continuously rotating motor shaft to a coaxial inner shaft (P4): lift frequency tied to the MOTOR
  turn. [INFERENCE] One motor-crank turn = one out-and-back wipe cycle, so the double-lobed pattern (two extensions per
  stroke = four per cycle) needs the lift crank to turn 4x per motor-crank turn. The lift is then uniform in CRANK angle
  rather than in arm angle, and any phase offset makes the out and return paths differ - one way to realise the
  P5/P25-type "different forward and return paths" on purpose.
- Two coaxial rockers of different amplitude or opposite sense from the same crank (P14, P16): relative rotation between
  the two shafts drives the slide. Gearless.
- Toggle passing a dead centre (P15): one lift per sweep; right for a one-corner (passenger-side) reach.
- Body-fixed cam track or guide rail + follower on the arm (P8, P10's cam, P26, P54, Nippondenso JP S62-199557):
  arbitrary reach-versus-angle function.
- Fixed link to the body (P23, P31, P40): blade or secondary-arm angle as a four-bar function of arm angle.
- Cable/band drives inside the arm (P6 cable, P12 band, Battlogg US 5,428,859 with two cable lines for blade rotation and
  arm length, Bosch US 4,639,966 rope drive).

### C.5 Park positions and "depressed park" without reversing the motor

- Standard park [FACT]: a park switch (cam or contact plate on the gear) keeps the motor energised until the crank reaches
  the in-wipe reversal, then brakes it (Valeo catalogue safety note: "Most wiper motors have a park setting, which permits
  them to operate ... even if the wiper is switched off"). The blades stop at the lower reversal, which on a modern car is
  at or below the lower edge of the vision areas.
- Depressed park = an extra few degrees below the in-wipe reversal so the blades drop below the hood line. Non-reversing
  mechanisms (compatible): GM/Delco variable-throw crank with latch, P42 ("unidirectional electric motor"); cam-and-solenoid
  crank-radius change, P43; solenoid-pinned park link between drive link and wiper shaft, P44; fluid-shifted eccentric,
  US 3,705,520. Reversing mechanisms (not compatible): P45 family, where "the extra angular movement ... is produced by a
  mechanism ... which automatically increases the length of the crank arm in response to the onset of reverse rotation"
  (ITT US 5,388,482).
- Park by geometry rather than by an extra mechanism [FACT]: SEAT's A-pillar park (A.3); GM US 5,119,523 retracts the
  passenger blade as part of parking; Toyota US 4,780,926 folds a two-part arm when not in use; Battlogg US 5,537,705
  swivels a pantograph blade down along its arm; DY Auto US 11,465,588 turns a linear wiper parallel to its rail.
- Wikipedia "Hidden wipers" paragraph: with depressed park "the windscreen extends below the rear edge of the bonnet. The
  wipers park themselves below the wiping range at the bottom of the windscreen, but out of sight."

### C.6 Systems that violate the constraint (for reference only)

Reversing "mechatronic" drives and twin direct drives (Bosch, Valeo "Dual Direct Drive"; A.17), second-motor range
extension (P22), linear motors (P49). What they buy is tolerance control and arbitrary motion laws, not anything a cam or
linkage cannot do at one design speed.

<!-- SECTION-D -->
## D. Design rules, handbook and regulation numbers

Regulations are covered in depth in `04_regulations_and_standards.md` and the academic papers in
`03_academic_literature.md`; only the numbers that directly constrain mechanism choice are repeated here.

### D.1 Supplier rules of thumb (Valeo commercial-vehicle catalogue, 08/2004 - primary supplier document)

Source: "Bauteile und Konstruktionsunterlagen fuer Nutzfahrzeuge / Components and design data for commercial vehicles",
Valeo wiper systems division, edition 08/2004, 111 pages, five languages. Retrieved from
https://www.xsimulator.net/community/attachments/valeo-pdf.16056/ ; saved as
`research/assets/papers/valeo_wiper_catalog_xsimulator.pdf`. (This is NOT the "Valeo Wiper Systems - from the wiper motor
to the blade" Valeoscope handbook, which I could not find - see F.)

| Rule | Value | Where |
|---|---|---|
| Design sequence | choose configuration (single, dual, tandem ">>", opposed "><") -> provisional arm and blade length -> required wipe angle alpha -> motor from torque diagram -> lever radii from formula -> bearings -> rods | 1.1 B, p. 9 |
| Crank vs rocker | R_M = R_L * sin(alpha/2); example alpha = 80 deg, R_L = 60 mm -> R_M = 38.6 mm | 1.2, p. 13-14 |
| Rocker length | R_L / W_L >= 1/7 (W_L undefined on the page; arm length by context) | p. 13 |
| Max wipe angle, pendulum ("segmental") pattern | alpha <= 103 deg | p. 13 |
| Max wipe angle, pantograph ("parallel") pattern | alpha <= 95 deg | p. 13 |
| Beyond those | "Larger wipe angles can only be obtained with a cross-over linkage." | p. 13 |
| Blade-to-edge clearance | "the distance of the wiper blade to the edge of the windshield amounts to around 8% of the wiper blade length on each side" (52 mm for a 650 mm blade, 36 mm for 450 mm) | 1.3 item 7, p. 17 |
| Lever planes | motor lever plane and bearing lever plane within 6 deg (not for double clamp levers) | 1.3 item 3 |
| Motor choice | by breakaway torque versus "overall length of all wiper blades"; "in border-line cases, always choose the higher-powered motor" | 1.2, p. 15 |
| Field types offered | "segmental wiping pattern" and "parallel wiping pattern" systems, single/tandem/opposed, with wiper-field sketches p. 85-110 | contents |

The catalogue's tables of complete systems (p. 21-52) and field sketches (p. 85-110) list arm lengths, blade lengths and
wipe angles for dozens of truck/bus/cab installations; I did not transcribe them. They are the place to extract
empirical arm-to-blade-length ratios.

### D.2 Numbers from patents and papers

| Topic | Number | Source |
|---|---|---|
| Lift pattern for a centre single arm | 3 length minima (both reversals + centre), 2 maxima per stroke | US 4,447,928 |
| Lift crank motion | "about two revolutions" per half cycle; "about 720 deg for each angular stroke" | US 4,625,359; US 4,991,252 |
| Lift frequency (rack variant) | "twice that of the main wiper drive" | DE 24 17 128 |
| Trochoid straight-line wiper | angle ratio m = 2, arm R = 3.286 x crank, arm swing +/-50 deg | US 3,590,415 |
| Four-bar arm fold limits | cross angle between drive link and arm < 65 deg; < about 8 deg at the lower turning position | US 5,920,948 |
| Commercial tandem linkage | crank 45 mm; rockers 50-75 mm; couplers 150-250 mm; motor-to-pivot 210.5 / 206.8 mm; transmission angle 40-140 deg | Chen et al. 2023 |
| Blade attack angle | experiments: 0 and 10 deg attack angle - no blade "jump"; 18 deg - jump occurs | Zhao, Yabuno, Kamiya 2022 (Appl. Sci.) |
| Blade "error angle" growth | error alpha at design position becomes 2x-3x alpha at the turning position and differs along the blade | Honda US 2002/0056168 (background) |
| Arm incidence setting | "approximately three to four degrees for most Mercedes-Benz vehicles" | automotivetechinfo.com service article (secondary) |
| W140 lifting-arm stroke | 110 mm | forum (PeachParts), secondary |
| W124 coverage | 86 % of the windscreen | Mercedes claim via eyewitness/secondary; no primary document found |

### D.3 Curvature and why it limits blade length and corner reach [FACT from patent backgrounds]

- Bosch US 4,995,135: on a spherically curved glass "the slope of [the blade's] central plane relative to the windshield
  surface changes constantly"; the pivot axis is therefore set so that the best alignment occurs "approximately in the
  center position of the wiper blade", and "the greater the curvature ... the greater the error of deviation"; deviations
  "in the more sharply curved side areas ... are greater than in the more planar windshield central areas"; "the
  flexibility of the wiper rubber can only partially compensate".
- Honda US 2002/0056168: error angle 2-3x larger at the turning position, unequal between the blade's two ends.
- BMW DE 196 24 297 / EP 0 806 330: tilts the arm at each reversal so the blade is "always dragged rather than pushed".
- Tesla US 11,541,846 background: conventional systems "have difficulty adapting to varying surface profiles", e.g. a
  windshield "that curves around a driver".
- Design consequences [INFERENCE]: (i) check blade-normal error along the whole blade at the out-wipe reversal for any
  design that reaches further into the A-pillar corner than stock; (ii) keep the long blade's extra reach in the flatter
  central/upper region and use the short blade or a reoriented blade (A.5/A.7) for the wrapped corner; (iii) a lifting arm
  changes arm-to-glass angle as it extends, so the lift axis should lie in the local tangent plane at mid-stroke.

### D.4 Regulation numbers that define "coverage" (summary; details in file 04)

- FMVSS 104 (49 CFR 571.104, read on ecfr.gov) [FACT]: areas A, B, C from SAE J903a angles; minimum wiped 80 % / 94 % /
  99 %; only glass inside "a perimeter line on the glazing surface 25 millimeters from the edge of the daylight opening"
  counts. Table IV (overall width >= 1730 mm - the 2016 Civic sedan is about 1.80 m wide): A 80 % (left 18, right 56,
  up 10, down 5 deg), B 94 % (14 / 53 / 5 / 3), C 99 % (10 / 15 / 5 / 1). Frequencies: at least two speeds; one >= 45
  cycles/min; the highest and one lower speed differ by >= 15 cycles/min; the lower one >= 20 cycles/min.
- NHTSA interpretation 9194 (to Robert Bosch GmbH, 7 April 1994) [FACT]: for a single-arm system that "takes different paths
  on the forward and the return strokes", NHTSA holds that "so long as the required windshield area is cleared by your wiper
  in a complete cycle, the requirements ... have been met"; "the number of wipers is immaterial"; the frequency minima still
  apply. https://www.nhtsa.gov/interpretations/9194
- EU Regulation 1008/2010 (now 2021/535): wiper field >= 98 % of vision area A and >= 80 % of vision area B (quoted in
  file 04).

### D.5 Published coverage figures for real cars

| Vehicle / system | Figure | Status |
|---|---|---|
| Mercedes-Benz W124 lifting single wiper | 86 % of windscreen | Manufacturer claim reported by an attendee of the press launch and repeated widely; no Mercedes document retrieved; denominator unknown |
| "Conventional two-arm systems" | about 70 % | Appears only in an unreliable 2026 web article (hh-autos.com) - do not use |
| Nissan trochoid wiper | "practically the total area of one-half of the windshield" per wiper | Patent statement (US 3,590,415), not a measurement |
| Mitsuba linear-wipe linkage | "substantially the entire rectangular windshield surface" | Patent statement |
| Legal minima | A 80 / B 94 / C 99 % (US); A 98 / B 80 % (EU) | Regulations - these are percentages of VISION AREAS, not of the glass |

I found no manufacturer-published percentage for any current production car, and none for the 2016 Civic (see F).

<!-- SECTION-E -->
## E. Ideas worth simulating for maximum coverage (MY SYNTHESIS - not sourced)

Everything in this section is my own inference from the sources above. Nothing here has been computed; the area
statements are qualitative until simulated on the real Civic glass outline (file 01).

**Framing.** With blades fixed at 650 + 450 mm, a blade can cover at most a strip L wide along any line it crosses in one
pass. On a ray from a pivot the glass is typically deeper than L, so a plain radial wiper cannot clear the whole ray.
There are only four ways to beat that: (1) move the blade along the ray during the stroke (lift), (2) use different
paths on the out and return strokes so the union is up to 2L deep, (3) put the two blades end to end on one carrier so
they act as one 1100 mm blade, (4) reorient the blade so its length lies along the glass's long unwiped direction.
The ideas below are combinations of these, ordered roughly from most conservative to most radical.

1. **Tandem with a four-bar passenger arm (A.7) - the production-proven upgrade.** Keep the 650 mm driver arm radial;
   put the 450 mm blade on a non-parallel four-bar arm head sized so it parks flat on the cowl, pulls in mid-stroke and
   ends pushed out and parallel to the passenger A-pillar. Parameters: g, l1, l2, l3, arm offset on the coupler (use the
   Z1-Z4/D labels of US 6,564,419). Collision check against the driver blade over the full crank turn. Expect the
   passenger upper corner to close; expect little change elsewhere.

2. **Tandem with a four-bar arm on BOTH sides plus rod-steered blades (A.7 + A.5, i.e. Valeo EP 1 708 910 twice).**
   The driver arm also gets lift toward the driver-side upper corner and its blade is steered parallel to the A-pillar
   at the reversal and parallel to the lower edge at park. This lets both pivots move outboard/lower and both wipe
   angles grow toward the Valeo 103 deg ceiling without edge strikes.

3. **Cam-profiled lift on each arm (GM US 4,570,283 idea) with the blade tip following the glass outline.** Replace
   the fixed two-lobe sinusoid of the Mercedes gear with a body-fixed cam track giving r(theta) per arm. Optimise r(theta)
   so the outer blade end runs at the edge margin (8 % of blade length per Valeo, or the 25 mm FMVSS perimeter) along the
   roof edge and pillar, subject to the inner end not leaving an unwiped gap that the other blade does not cover. This is
   the optimum for "one radial pass" and is cheap to simulate: for each theta choose r to maximise newly covered area.

4. **Different out and return paths (Daimler DE 37 42 635, Marchal US 4,790,046, legality per NHTSA 9194).** Drive the
   lift from the continuously rotating motor crank (belt/second crank pin, as in DE 34 05 131) at 1:1 with the wipe cycle
   and about 90 deg out of phase with the swing: the blade rides high on the up-stroke and low on the down-stroke, so
   each ray is covered to a depth approaching 2L (1300 mm for the long blade - more than the glass height). The blade ends
   trace closed loops instead of arcs. Things to check in simulation: the park position (lift must be at its minimum at
   the in-wipe reversal, which fixes the phase to something other than exactly 90 deg), the smear left where the return
   path re-wets wiped glass, and whether 2 lift cycles per wipe cycle (figure-8, Marchal) beats 1 (ellipse, Daimler
   DE 25 47 661).

5. **One arm carrying both blades in series (GM US 5,119,524).** Mount the 650 mm blade on a long primary arm from a
   post near the driver-side lower corner and hinge the 450 mm blade at its tip, steered by a drag link to the body:
   collinear (reach about 1.1 m plus arm) when sweeping low across the passenger side, folded when the primary blade stands
   along the driver's A-pillar. One pivot means no inter-arm collision problem and a clean park along the lower edge. The
   secondary blade's fold angle function is a four-bar; add a second design freedom by anchoring the drag link on a
   rocker instead of the body.

6. **Opposed arms parked on the A-pillars (SEAT layout) with lift.** Each blade parks upright against its pillar (out of
   the swept field and, if recessed behind the pillar line, out of the driver's view) and sweeps inward/down to the
   lower edge. Add single-lobe lift (toggle, US 5,181,293) so each blade reaches up along the header mid-stroke. The 650 mm
   blade should be on the driver side. The centre-top notch typical of opposed systems is what the lift has to close.

7. **Pantograph driver blade + radial or four-bar passenger blade.** Hold the 650 mm blade upright on a parallelogram arm
   (band area about L * 2a*sin(THETA/2), Valeo limit THETA <= 95 deg) so it wipes a near-rectangular band in front of the
   driver right up to the A-pillar; use the 450 mm blade for the remainder. Add Audi/Piech-style arm-length variation
   (DE 36 41 551) to square the band's arced top and bottom. Park by swivelling the blade down along the arm (Battlogg
   US 5,537,705) or by making the linkage slightly non-parallel so the blade lies along the cowl at the in-wipe reversal.

8. **Linkage-generated straight-line translation of an upright blade (Mitsuba US 6,065,179; Nissan US 3,590,415).**
   An all-revolute six-link or a counter-rotating crank-and-arm trochoid (m = 2, R about 3.3 crank lengths) carries an
   upright blade across the glass. Use it for the 650 mm blade over the driver's 55-60 % of the width; let the 450 mm
   blade do the same on the passenger side or stack it (next item).

9. **Both blades end to end on one translating carrier ("virtual 1100 mm blade").** 650 + 450 mm stacked upright
   (slightly overlapped and staggered fore-aft) exceeds the glass height, so a carrier that translates across the full
   width would leave only the edge margins and whatever the trapezoid's slanted pillars cut off. Drive: an endless
   belt or chain running one way with a pin-in-slot carriage (reverses automatically at each end; compare GM
   US 4,418,440), or the linkage of item 8 scaled up. Park: upright at the passenger-side pillar, or laid down by a cam
   at the end of travel (DY Auto US 11,465,588). Issues to model: the windshield wraps mostly in the horizontal
   direction, so an upright blade sees little curvature along its length (good) but the surface normal rotates as it
   travels, so the carrier must roll with the glass (curved rail or a roll joint steered by a guide); and the two blades'
   junction must overlap everywhere. If packaging truly is no constraint, this is the upper bound to compare everything
   else against.

10. **Complementary pivots: 650 mm from the cowl, 450 mm from the header (A.12).** A top-pivot short blade wipes exactly
    the upper passenger-side region a cowl-pivot system misses. One motor can drive it through a long tie rod up the
    A-pillar. The difficulty is parking it out of view (along the header) - evaluate only if items 1-6 leave a
    stubborn upper-corner residue.

Simulation checklist (applies to all):
- Compute the union of both blades' swept segments over one full crank revolution (out + return), clipped to the glass
  outline inset by the margin; report % of total glass and % of FMVSS areas A/B/C (C and B must stay >= 99/94 %).
- Non-collision: blade and arm segments of the two wipers must never intersect at any crank angle (include a clearance
  of several blade widths); for tandem systems also check the parked stack.
- Drive feasibility: crank-rocker with transmission angle within 40-140 deg; wipe angle <= about 103 deg per plain
  rocker, otherwise add a cross-link or gear stage; lift mechanisms need their own force/transmission-angle check.
- Glass conformity: blade-normal (attack) error along the blade at the extremes; treat about 10 deg as comfortable and
  about 18 deg as failing (Zhao 2022), until the Civic glass curvature is known.
- Park: both blades below the lower edge of FMVSS area B / the driver's eye-ellipse lower tangent (Daimler DE 25 47 661
  goal list), reached at a natural reversal or with a non-reversing variable-throw crank (GM US 3,253,206).

<!-- SECTION-F -->
## F. What I searched for and could not find or verify

Method notes: web search (WebSearch + Firecrawl search/scrape), Google Patents page fetches and its query endpoint
(keyword + assignee + CPC classes B60S1/365, /3409, /3402, /3404, /3406, /36, /44, /245, /163, /185, /0452), PDF downloads
from patentimages.storage.googleapis.com (worked). Espacenet returned HTTP 403 from this environment. Google Patents
rate-limits the query endpoint, so searches were paced; German and Japanese documents have no PDF link there.

Not found / not verified:
1. **Valeo "Wiper Systems - from the wiper motor to the blade" (Valeoscope technical handbook).** Several searches returned
   only Valeo product pages. What I did find and use is a different primary Valeo document, the 2004 commercial-vehicle
   design catalogue (D.1).
2. **Bosch Automotive Handbook wiper chapter (original text and figures).** Not retrieved. I only have (a) a blog that
   reproduces Bosch-style text on reversing drives and (b) the wipe-pattern figure reproduced on Spannerhead with the label
   "single arm (controlled)". So I have NO Bosch numbers for arm-to-blade-length ratios, maximum wipe angle, blade tip
   speed or attack-angle limits.
3. **SAE J903 itself** (paywalled). Used only as quoted by FMVSS 104 and NHTSA; see file 04.
4. **Numeric design rules for arm length vs blade length, blade tip-speed limits, and maximum blade length vs glass
   curvature.** No primary source found. The only hard numbers are Valeo's R_L/W_L >= 1/7, the 8 % edge clearance, and the
   attack-angle experiments (10 deg fine / 18 deg jumps).
5. **Mercedes-Benz primary document for the 86 % figure**, and any primary data on the production W124/W201 mechanism's
   wipe angle, stroke, tooth counts or which patent variant went to production. Also not found: how the near-180 deg swing
   of the single arm is generated from the motor (the patents show a crank drive but give no angle). The "110 mm stroke"
   is a forum figure for the W140. The hh-autos.com article (Pressler / DE 30 23 423 / 6 cm / 70 %) was checked and found
   unreliable.
6. **Subaru XT, Honda (Japan-market) single wipers, VW Scirocco, Porsche 928, Jaguar XJ-S**: no primary mechanism
   descriptions. Found instead: a VW patent for a sprung, stop-steered single blade (DE 25 13 273, 1975) that I cannot tie
   to the production Scirocco; a Jaguar patent for a fluid-extended arm (US 4,787,115) that I cannot tie to a production
   car; Wikipedia lists the XJ-S as a simple-arc single wiper, the Honda Today as a single pantograph, the Porsche 928 rear
   wiper as a pantograph and the Subaru XT under the eccentric-arc figure.
7. **Car-by-car confirmation of four-bar passenger arms** (Renault Espace/Scenic, Citroen Picasso, VW Sharan/Touran,
   Peugeot 307/807, Honda Odyssey, specific Mercedes models). The supplier patents (Asmo, Bosch, Valeo, Denso, Teves) are
   documented; the model list is from the task brief and Wikipedia's general remarks, not from service literature.
8. **SEAT Altea drive details** (two motors? sweep angles?). Only the SEAT arm patent (ES 2 297 362) and Wikipedia.
9. **Link between the Denso/Asmo two-motor "wiping range expansion" patents and the Lexus LS** - plausible, not verified.
10. **Coverage percentages for production cars**, including the 2016 Civic: none found other than the Mercedes claim.
11. **A supplier statement that six-bar (Watt/Stephenson) drives are used for wipe angles above 120 deg.** Valeo names the
    cross-over linkage; academic sources show amplifying tetrads and an antiparallelogram; I found no document using the
    words six-bar/Watt/Stephenson for a production wide-angle drive.
12. **Honda patents on coverage-increasing mechanisms.** Honda results were about blade pressure (GB 2 097 661), blade
    twist (US 2002/0056168), a linkage-free wiper (EP 1 584 527), snow-mode reversal positions (US 2016/0039391) and an
    A-pillar water-deflector blade (US 11,364,878). JP S62-71744 (Honda 1985, "Wiper device for vehicle", in the
    variable-length class) could not be fetched.
13. **Trico**: no relevant coverage patent found beyond a depressed-park mechanism (US 5,392,486) and old US 2,691,186
    (cited by DaimlerChrysler, not opened).
14. Pages that failed to load on Google Patents and are therefore cited by title only or omitted: DE 24 30 163,
    DE 43 33 137, DE 100 10 754, US 2020/0398790, JP S62-71744, US 4,675,933, KR 10-1866454, GB 2 213 709.
15. **Rotary clear-view screens, air-jet concepts, Tesla "laser cleaning"**: not researched to primary sources.
16. Correction to the brief: the Tesla electromagnetic wiper application is **US 2019/0270431 A1** (granted family member
    US 11,541,846 B2), not US 2019/0308588. The Daimler patent guessed in the brief (US 4,447,928 / DE 31 25 628) is
    correct.

<!-- SECTION-G -->
## G. Source list

Primary / technical
- Google Patents pages for every patent ID listed in B (pattern https://patents.google.com/patent/<ID>/en).
  PDFs saved: `research/assets/patents/` (39 files).
- Valeo, "Components and design data for commercial vehicles" (wiper systems catalogue), 08/2004 -
  https://www.xsimulator.net/community/attachments/valeo-pdf.16056/ (saved in `assets/papers/`).
- 49 CFR 571.104 (FMVSS 104) - https://www.ecfr.gov/current/title-49/section-571.104
- NHTSA interpretation 9194 (Bosch single-arm wiper, 1994) - https://www.nhtsa.gov/interpretations/9194
- Bosch Mobility, "Mechatronic reversing systems for front wipers" -
  https://www.bosch-mobility.com/en/solutions/wipers/reversing-front-wiper-system/
- Hepworth marine wiper leaflets (arc and blade ranges) -
  https://observator.com/wp-content/uploads/2019/07/Leaflet-50Nm-heavy-duty-window-wiper.pdf ,
  https://observator.com/wp-content/uploads/2019/07/Leaflet-80Nm-extra-heavy-duty-window-wiper.pdf
- Antonescu, Veliscu, Brezeanu (2015), "Main types of mechanisms used as windshield wiper", Fiabilitate si Durabilitate
  1/2015 (in `assets/papers/`, downloaded by the literature review).
- Chen, Hong, Chung et al. (2023), Appl. Sci. - centre-driven wiper linkage optimisation (in `assets/papers/`).
- Zhao, Yabuno, Kamiya (2022), Appl. Sci. - blade attack angle and jumping (in `assets/papers/`).

Secondary / descriptive
- Wikipedia, "Windscreen wiper" (Geometry, Other wiper geometries, Hidden wipers) - https://en.wikipedia.org/wiki/Windscreen_wiper
- Spannerhead, "Technical Curiosities: Mercedes' Monoblade Wiper" (2012; includes the Frank Barrett comment on the 86 %
  press figure) - https://www.spannerhead.com/2012/11/28/technical-curiosities-mercedes-monoblade-wiper/
- 500Eboard, "Update on Repair Procedure for Mono-Wiper Assembly, Mercedes-Benz W124" (A. Tugwell; photos of the gear head) -
  https://500eboard.co/forums/misc/Manuals/Servicev3.2/W124/Index/MiscFiles/MonoWiperv2a.pdf
  (saved as `assets/supplier_docs/MB_W124_MonoWiper_service_500eboard.pdf`)
- Junkyard Mob, "The Mercedes 'Wunder Wiper' That Sucked" - https://www.junkyardmob.com/misc/mercedes-mono-wiper
  (opinion piece; source of "eccentric sweep" terminology note)
- hh-autos.com Hubwischer article - https://hh-autos.com/mercedes-hubwischer-technik-w124/ (checked; contains a wrong
  patent attribution; NOT relied on)
- PeachParts / MBWorld forum threads on the W140 extending wiper (110 mm stroke) -
  https://www.peachparts.com/shopforum/tech-help/75620-w140-95s420-wiper-question.html
- Blog reproducing Bosch text on reversing wiper drives - https://harshparmar.wordpress.com/2011/08/31/tandem-wipers/
- How a Car Works, "Servicing the windscreen-wiper mechanism" (rack and wheelbox) -
  https://api.howacarworks.com/accessories/servicing-the-windscreen-wiper-mechanism
- McLaren ultrasonic wiper press coverage - https://www.driving.co.uk/?p=10664 ,
  https://newatlas.com/mclaren-ultrasonic-windshield-wiper-washer/30205/
- automotivetechinfo.com, "Stopping Mercedes-Benz Wiper Streaking and Skipping" (arm incidence 3-4 deg) -
  https://automotivetechinfo.com/wp-content/uploads/2020/09/Stopping-Mercedes-Benz-Wiper-Streaking-and-Skipping.pdf
- madehow.com "Windshield Wiper" (general; 67 deg wipe-angle remark) - https://madehow.com/Volume-7/Windshield-Wiper.html
