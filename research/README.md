# Research index

Everything collected before and during the design work. Each file separates
sourced facts from inferences and lists what was searched for and not found.

| File | Contents |
|---|---|
| `01_vehicle_data.md` | 2016 Civic LX sedan: blade and arm part numbers, blade lengths, linkage layout, glass identity (NAGS), blueprint and photo sources, what is *not* published |
| `02_wiper_mechanisms_and_patents.md` | Taxonomy of 17 wiper architectures, 56 patent notes (about 95 documents), drive linkages from a one-way motor, supplier design rules, ten candidate ideas |
| `03_academic_literature.md` | About 30 papers and theses on wiper kinematics and wiped-area optimisation, the swept-area mathematics, engineering constraints |
| `04_regulations_and_standards.md` | FMVSS 104, SAE J903, UN/EU, Japan, China, India, Australia: what "coverage" legally means, with the angle tables |
| `05_community_and_prior_explorations.md` | Reddit, forums, Stack Exchange, press, GitHub, YouTube: has anyone tried this, and what they concluded |
| `06_windshield_geometry_reconstruction.md` | How the windshield model dimensions were derived and checked |
| `07_reddit_deep_dive.md` | Reddit only: archive-wide title search of 14 subreddits (2,156 thread titles), 134 threads read with full comment trees; verdict, thread notes by theme, what was and was not searchable |
| `08_second_pass_prior_art.md` | Gaps left by files 02 and 03: older and non-US patents on a second blade hinged on the arm, links-only non-retracing wipers, NHTSA compliance-test coverage figures for named cars, eyellipse numbers, linkage theory for multi-lobed motions |
| `09_forces_and_physical_parameters.md` | Measured friction of real blades on wet, dry and tacky glass versus speed and load; arm loads and blade speeds on five production cars; wiper motor ratings (Bosch CEP: 63:1, stall 23-30 N m); load torque at the motor; part masses; aerodynamic drag and lift; material allowables; a suggested parameter set for the force model |
| `assets/` | 68 patent PDFs, 15 open-access papers, six NHTSA FMVSS 104 compliance-test reports and one NHTSA petition notice, the Honda parts diagram and service-manual pages, glass and linkage photos, blueprint previews, a Valeo catalogue, the Mercedes mono-wiper service sheet and the OCR text of IS 7827 (which reproduces the old SAE J903 procedure) |

## Findings that shaped the design

**The car**

* Blades are 650 mm (driver) and 450 mm (passenger), Honda 76620-TBA-A02 and
  76630-TBA-A02, 9x3 mm hook attached at mid-blade. Verified from the Honda
  parts catalogue and several fit guides.
* The factory system is a tandem: both arms sweep the same way and park along
  the cowl pointing to the passenger side. The motor crank drives a rod to the
  centre pivot and a second rod carries the motion to the driver pivot.
* Pivot positions, arm lengths and wipe angles are not published. The stock
  baseline in this project therefore samples the photo-scaled ranges
  (driver pivot 400 to 520 mm left of centre, pivot spacing about 460 mm, arms
  about 530 and 480 mm).
* The glass is NAGS FW04260, block size 952.5 x 1466.9 mm. The 1544 x 1097 x
  130 mm envelope in the brief turned out to be a parts-catalogue shipping
  figure (file 06).

**What others have done**

* No public project optimises a two-blade, single-motor linkage for maximum
  wiped area on a specific car. The ingredients exist separately. The Reddit
  deep dive (file 07) found no design, simulation or optimisation thread at
  all; the closest are two unanswered questions and owners fitting a longer
  blade.
* Reported whole-glass coverage: 44 to 63 % for conventional layouts
  (Stoyanov 2023), 63 % for a blade on a four-bar coupler (Karakus and Tanik
  2018), "86 %" for the Mercedes eccentric mono-wiper (a press-launch
  recollection, no primary source). Every percentage quoted on Reddit is an
  eyeball estimate.
* Measured legal-area coverage of production cars (NHTSA compliance reports,
  file 08 section 3.1): 91 to 96 % of area A, 94.1 to 99.8 % of area B, 100 %
  of area C, with areas of 0.60 to 0.85, 0.46 to 0.55 and 0.14 to 0.19 m2.
  Area B is the binding one. Real wipers run at 68 to 84 cycles per minute on
  high, well above the legal 45.
* Prior art for the final design (file 08 section 2):
  * A second blade hinged at the tip of the primary arm and steered by a link
    to the body: Smith US 2,787,018 (1954), Valeo US 4,912,802 and
    FR 2 640 212, Volvo US 5,079,794, GM US 5,119,524, PSA FR 2 723 054. In
    all of them the fold depends only on the arm angle, so the second blade
    retraces its path on the way back.
  * Different out and return paths from links alone: Kato US 3,422,480,
    Marchal US 4,790,046 (already uses two offset crank pins on one motor),
    Daimler DE 37 42 635.
  * One motor with two cranks, one of them working through a dead centre to
    double the frequency: Denso US 11,117,551.
  * Not found: a tip-hinged second blade whose fold is driven from a second
    pin on the rotating motor crank, which is what the designs here do.
* Production cars with a variable-reach arm inside a two-blade system (seen
  by Reddit users, file 07): right-hand-drive Renault Clio II and Twingo II,
  Peugeot 206, Opel Zafira A and Astra J, BMW E39 and E60, Mercedes W211 and
  W205.
* NHTSA interpretation 9194: the wiped area is counted over the complete
  out-and-back cycle, so a mechanism whose return path differs from its
  forward path gets credit for the union.
* Owner field evidence (file 07): stock tandem systems have roughly an inch
  of blade length and one spline tooth of arm angle in hand before blades
  touch or leave the glass; the clearance shrinks further with worn joints,
  blade friction and road speed.

**Forces (file 09)**

* Rubber on glass: wet 0.4-0.9 near standstill falling to 0.15-0.35 when sliding; dry 0.9-2.0; tacky (nearly dry)
  1.25-2. Friction falls as the load per metre rises (Bódai 2012; Fang & Chen 2012; Liu 2025).
* Arm forces measured on five production cars: 7.6-15.8 N per blade (12.7-24.3 N/m); blade-centre speeds
  0.5-0.7 m/s slow and 0.9-1.2 m/s fast (Bódai 2012).
* A typical passenger-car front wiper motor (Bosch CEP): 63:1 worm gear, 2 N m continuous, 23-30 N m stall,
  about 35 / 56 rpm no-load at 12 V. Load torque on wet glass is below about 1 N m, 2-3 N m half-dried (ASMO
  patent). The armature (0.275 kg) dominates the inertia seen at the crank.
* Aerodynamic drag of a blade 12-20 N and lift 4-10 N at 144-160 km/h.

**Rules used as constraints**

* Transmission angle in every four-bar loop at least 30 degrees (literature
  practice 40 to 140 degrees; Valeo quotes about 103 degrees maximum wipe
  angle for one plain crank-rocker stage).
* FMVSS 104 requires 45 cycles per minute on high and at least 20 on low;
  measured production cars run 68 to 84 on high and 45 to 54 on low.
* The legal areas A, B and C are bounded by planes tangent to the 95th
  percentile eyellipse (199 x 105 x 86 mm, one per eye, 65 mm apart); only
  glass more than 25 mm inside the black band counts (NHTSA, 2003).
* The wet, high-speed wipe pattern is normally about 5 degrees larger at each
  end than the static design pattern (IS 7827, reproducing SAE J903).
* Blade attack angle should stay within about 10 degrees of the glass normal
  (Zhao 2022); the Civic glass is close to cylindrical, so a blade lying
  across the car sees the full cross-car bow while an upright blade sees
  almost none.

**Mathematics**

* The area swept by a segment equals its length times the normal travel of
  its midpoint (Foote's moving-segment theorem). Rotating a blade about its
  own middle sweeps nothing net.
* Kempe-type universality results mean a one-degree-of-freedom linkage can in
  principle realise any bounded rational planar motion, so there is no
  kinematic ceiling below 100 %; the limits are link count, transmission
  angles, clearances and parking. The best published exact construction
  needs about 32 links for a five-harmonic motion (Gallet et al. 2017).
* A two-link pair pushed through its dead centre makes the next link reverse,
  which doubles the frequency of the motion with pin joints only. Two such
  stages in series give four reversals per motor revolution.
* A continuously rotating crank does not have to retrace its path: the blade
  pose over one revolution is a closed loop, and the return half can sweep
  different glass from the outward half.
