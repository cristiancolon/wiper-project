# 09 - Forces and physical parameters for the wiper force model

Status: first pass complete (2026-12-01); about 60 tool calls. Gaps are listed in Part H.

Purpose: measured or manufacturer-published numbers to calibrate and validate the inverse-dynamics
force model of the 2016 Civic wiper system (blade friction, arm load, inertia, aerodynamics, motor and
worm gear, linkage sizing).

Conventions (same as `03_academic_literature.md`)
- **FACT** = stated in the cited source. Quotes are short and verbatim. "(fig.)" means I read the number
  off a plotted figure by eye, so it carries about +/-10 % reading error.
- **INFERENCE** = my own arithmetic or judgement, labelled as such.
- "Saved" = open-access copy saved in `assets/papers/` or `assets/supplier_docs/`.
- mu = friction force / normal force. Load per unit length in N/m of blade. Speeds in mm/s or m/s.

Already established in earlier files and NOT re-researched here: arm force 10-18 N/m (Wexco); GM arm tip
force 8.1-9.5 N driver, 5.8-7.0 N passenger; dry mu 0.8-2.5, wet 0.1-0.6 (Stoyanov via Lulea thesis);
aero lift 4-10 N per blade at 144-160 km/h (Jallet / Billot, SAE 2001-01-1043); Dooner 2016 thesis
(friction model, worm ratio 63, motor constants, drag 12 N). Where this pass confirms or corrects them,
it says so.

Contents
- Part A - Blade-on-glass friction (priority 1)
- Part B - Arm load and blade sliding speed on real cars
- Part C - Wiper motors and worm gears (priority 2)
- Part D - Measured or quoted load torque at the motor output (priority 3)
- Part E - Masses and inertias (priority 4)
- Part F - Aerodynamic coefficients and forces (priority 5); lip flip at reversal (priority 6)
- Part G - Material allowables (priority 7)
- Part H - Search log, what was not found, and gaps
- Part I - Suggested model parameter set (INFERENCE)

---

# Part A - Blade-on-glass friction

## A1. Bódai (2012), PhD dissertation, BME Budapest - specimen and whole-blade measurements  [Saved]

- Citation: Bódai, G., "Material and frictional behavior of rubber sliding on glass surface," PhD
  dissertation, Budapest University of Technology and Economics, 2012 (supervisor T. Goda). Basis of
  Bódai & Goda, Tribology Letters 45 (2012) 515-523 and Tribology International 70 (2014) 63-74.
  - Dissertation: https://repozitorium.omikk.bme.hu/server/api/core/bitstreams/86acca50-39da-477e-9b50-3b9a4ab072dd/content
    saved as `assets/papers/Bodai2012_PhD_BME_rubber_glass_wiper_friction.pdf`
  - Thesis booklet: https://repozitorium.omikk.bme.hu/server/api/core/bitstreams/fe11c94f-2cf4-4be6-9ee7-a26a94fee6fb/content
    saved as `assets/papers/Bodai2012_PhD_thesis_booklet_BME.pdf`

### A1.1 Specimen rig (40 mm piece of an SWF Duotec+ blade on flat glass)
- FACT: "The specimen with a length of lo = 40 mm was cut out from a commercial wiper blade (SWF
  Duotec+)." Speeds 0.1, 1, 5, 10, 20, 50, 75, 100, 125, 150 mm/s; interference s = 0.3-2.4 mm;
  15 deg C; wet tests with 0.25-0.3 l/m2 of water.
- FACT (dry, booklet Fig. 5, fig.): friction force vs normal force is nearly speed-independent over
  10-150 mm/s: F_N = 0.5 N -> F_f about 0.9-1.0 N; F_N = 1.0 N -> 1.55-1.75 N; F_N = 2.0 N -> 2.05-2.2 N;
  F_N = 2.7 N -> 2.35-2.45 N. Text: "above FN = 1 N the slope of the friction force vs. normal force
  curves changes significantly."
  - INFERENCE: on a 40 mm specimen 1 N = 25 N/m and 2 N = 50 N/m, so **dry mu is about 1.6-1.7 at
    25 N/m and about 1.05 at 50 N/m**; i.e. at the Civic's 13-16 N/m dry mu is about 1.7-2.
- FACT (dry, booklet Fig. 6, fig.): mu vs speed at constant interference: s = 0.6 mm: 1.8-2.2;
  s = 1.2 mm: about 1.7; s = 1.8 mm: 1.1-1.6; s = 2.4 mm: 0.75-1.0. "exhibits strong sliding velocity
  dependency at low sliding velocities (v < 50 mm/s) only."
- FACT (wet, dissertation Fig. 71, p. 77, fig.): mu is 0.2-0.67 at 0.1-10 mm/s depending on
  interference and falls to **0.15-0.20 at 75-150 mm/s for all loads**. At constant normal load
  1.5 N (37.5 N/m): about 0.37 at 0.1 mm/s, 0.43 at 5 mm/s, 0.35 at 20 mm/s, 0.22 at 50 mm/s,
  about 0.17 at 75-150 mm/s. At 2.5 N (62.5 N/m) and above: 0.57-0.62 below 5 mm/s, about 0.16 at
  100-150 mm/s.
- FACT (thesis 2a): "the transition from increasing tendency to decreasing one is realized at
  100 mm/s" and "the coefficient of friction is practically independent of the normal force at a
  sliding velocity of 100 mm/s."
- FACT (literature summary, dissertation p. 55): Deleau et al. 2009 found three wet regimes:
  "boundary lubrication regime at speeds lower than 10 mm/s, mixed lubrication between 10 and
  1000 mm/s"; dry friction "is independent on the normal load". The tacky state is where "the maximal
  friction coefficient values is expected" (Koenen, Deleau).

### A1.2 Whole blade on a rotating glass cylinder (structural level)
- FACT: glass cylinder 220 mm diameter, 700 mm long, 5 mm wall; up to 1355 mm/s surface speed. Most
  results are in partial contact (not the whole lip touches the curved cylinder).
- FACT (booklet Fig. 12, wet, fig.): horizontal (friction) force of the whole blade vs speed, at
  vertical force 16 N: about 13 N near 0 mm/s, 11.5 N at 200 mm/s, 10.5 N at 400 mm/s, 9.5-10 N at
  800 mm/s. At 11 N: about 10-11 N near 0, 8 N at 200 mm/s, about 7 N at 600-800 mm/s. At 5.2 N:
  about 3.8 N near 0 falling to about 1.8 N at 800 mm/s.
  - INFERENCE: wet whole-blade mu about **0.8 at creep speed falling to 0.6 at 0.8 m/s** at 11-16 N
    total load; about 0.35 at 0.8 m/s for 5 N. Higher than the specimen wet values because the cylinder
    gives partial contact (shorter contact, higher local load) - use with care.
- FACT (booklet Fig. 13, wet, fig.): mu curves for vertical forces 0.2 to 16 N span about 2.5 (0.2 N,
  low speed) down to about 0.3-0.4 (16 N, 800 mm/s); "the coefficient of friction decreases as the
  sliding speed or the vertical force increases."

### A1.3 Real-car blade loads and speeds (Table 13 of the dissertation) - see Part B.

## A2. Fang & Chen (2012), National Ilan University - pin-on-disc with real blade strips, 0.47 and 2.8 m/s  [Saved]
- Citation: Fang, C.-K., Chen, H.-W., "Manufacture of car wiper tribological tester and corresponding
  experimental analysis" (in Chinese), Bulletin of College of Engineering, National Ilan University,
  No. 8, pp. 1-14, Dec. 2012. https://lic.niu.edu.tw/var/file/10/1010/img/6/Eng2012n8p1-14.pdf ;
  saved as `assets/papers/FangChen2012_NIU_wiper_tribological_tester.pdf`.
- FACT (method): rotating glass disc at 75 rpm (tangential speed 0.471 m/s) and 450 rpm (2.826 m/s);
  blade strips of natural rubber (NR, "blade 1") and NR + chloroprene (NR+CR, "blade 2"); loads
  17.6, 26.5, 35.3, 52.9, 70.6 N/m.
- FACT (values as printed on the figure data labels; extracted by a page-reading tool and spot-checked
  against the text, which says dry mu "falls in the range 0.4-1.2" at 0.471 m/s and NR reaches 1.6 at
  high speed):

| Condition | 17 N/m | 26 N/m | 34 N/m | 52 N/m | 70 N/m |
|---|---|---|---|---|---|
| Dry, 0.471 m/s, NR | 1.17-1.19 | 0.82 | 0.90-0.97 | 0.65 | 0.46-0.57 |
| Dry, 0.471 m/s, NR+CR | 0.94-1.00 | 0.65 | 0.71 | 0.50 | 0.37-0.39 |
| Dry, 2.826 m/s, NR | 1.55-1.63 | 1.13-1.28 | 1.05-1.09 | 0.67-0.68 | 0.73-0.76 |
| Dry, 2.826 m/s, NR+CR | 1.26-1.30 | 0.84-0.86 | 0.65 | 0.47 | 0.58-0.62 |
| Wet, 0.471 m/s, NR | 0.57-0.61 | 0.40-0.45 | 0.41-0.43 | 0.33-0.35 | 0.33-0.35 |
| Wet, 0.471 m/s, NR+CR | 0.55-0.60 | 0.33-0.38 | 0.37 | 0.27-0.29 | 0.29-0.33 |
| Wet, 2.826 m/s, NR | 1.22-1.26 | 0.83-0.85 | 0.66-0.69 | 0.47 | 0.44 |
| Wet, 2.826 m/s, NR+CR | 0.95-1.01 | 0.64-0.65 | 0.52-0.55 | 0.39 | 0.32 |

- FACT (text): wet mu is lower than dry "by up to about 0.6" at low load for NR; adding CR lowers dry mu
  by about 0.2; above 50 N/m the load dependence becomes weak; at high speed the wet mu "is indeed higher
  than at low speed".
- INFERENCE: the rise of wet mu at 2.8 m/s is most likely water being flung off the disc (the contact
  is no longer flooded), so it is closer to a "damp/tacky" case than to rain. It is still a useful
  upper bound for a drying screen at the blade tip.

## A3. Liu et al. (2025), Lubricants 13(7) 296 - translation rig, 200 mm boneless blade  [Saved]
- Citation: Liu, N., Wang, Y., Guo, H., Mao, Z., Huang, S., Zhang, S., Yuan, T., "A study on an
  experimental system of wiper-windshield friction vibration and noise," Lubricants 13(7), 296, 2025.
  https://www.mdpi.com/2075-4442/13/7/296 ; saved as `assets/papers/Liu2025_Lubricants13_296_wiper_friction_rig.pdf`.
- FACT: friction coefficient "under wet conditions is approximately 0.25"; semiwet ("sticky") state
  reaches "a peak value of approximately 1.25"; dry "approximately 0.95". Test: 200 mm boneless blade,
  400 mm/s, 2 N pressure (= 10 N/m), 0.1 s acceleration time. The three values are given as the
  rig's design states; the measured steady-state values "showed little deviation" from Koenen & Sanon
  2007 [ref. 11] but are only plotted (Fig. 23).
- FACT: average pressure per unit length on glass "ranges from 15 N/m to 25 N/m" (citing Bódai).
- FACT: friction and normal force "undergo significant changes during the reversal process"; the
  middle-stop (reversal) time "is typically approximately 0.2 s".
- FACT (vehicle speeds, Table 1, radii 250 mm inside to 850 mm outside, about 90 deg swing):

| | Inside | Middle | Outside |
|---|---|---|---|
| Low speed (mm/s) | 410 | 1015 | 1600 |
| High speed (mm/s) | 700 | 1510 | 2100 |

- FACT (cited simulation, not measured, ref. [28] Yu et al.): "when the contact pressure is 7-8 N, the
  impact force at the reverse moment reaches 29.66 N."
- No per-speed or per-load mu values are printed (only in Fig. 23).

## A4. Tadokoro et al. (2024), Front. Mech. Eng. 10:1471045 - wet, low speed, Denso blade
- https://www.frontiersin.org/articles/10.3389/fmech.2024.1471045/full
- FACT: DENSO AS70GN blade piece (10 mm wide) on borosilicate glass, water-based solution, total load
  W = 0.17 N, speeds 5-20 mm/s; linear fits mu = alpha V + beta with beta = 0.88 (alpha = -0.001 per
  mm/s) at 0 deg yaw and beta = 0.92 (alpha = -0.003) at 45 deg; "velocity-weakening".
- INFERENCE: wet mu about 0.86-0.9 at 5-20 mm/s, i.e. the start of each stroke on a wet screen is far
  above the 0.2-0.3 "wet" figure, consistent with Bódai's 0.4-0.65 at very low speed.

## A5. Valeo patent US 9,403,509 B2 (wet/dry ratio as used by a supplier)
- https://patents.google.com/patent/US9403509B2/en (Valeo Systemes d'Essuyage)
- FACT: "a factor of four to five is measured between friction on dry surface and friction on wet
  surface"; "usual friction coefficient values on wet surface are around 0.2 or 0.3"; dry "above 0.8".

## A6. Papers identified but not readable here (paywalled) - numbers come only via the summaries above
- Deleau, F., Mazuyer, D., Koenen, A., "Sliding friction at elastomer/glass contact: influence of the
  wetting conditions and instability analysis," Tribol. Int. 42 (2009) 149-159. Speeds 25 um/s to 2 m/s
  (via Bódai).
- Koenen, A., Sanon, A., "Tribological and vibroacoustic behavior of a contact between rubber and glass
  (application to wiper blade)," Tribol. Int. 40 (2007) 1484-1491. Wet loads up to 36 N/m (via Fang &
  Chen); temperature 0-60 deg C, humidity 20-90 % (via Liu 2025).
- Bódai, G., Goda, T.J., Tribol. Lett. 45 (2012) 515-523 and Tribol. Int. 70 (2014) 63-74 (content in
  A1).
- Le Rouzic, J. et al., "Friction-induced vibration by Stribeck's law: application to wiper blade squeal
  noise," Tribol. Lett. 49 (2013) 563-572 (no numbers obtained).
- Fujii, Y., "Method for measuring transient friction coefficients for rubber wiper blades on glass
  surface," Tribol. Int. 41(1) (2008) 17-23 (method only via abstract mirror).
- Dobre, O., "A tribological investigation of windscreen wiper performance," PhD thesis, Imperial College
  London (Bosch-sponsored), 2018, https://doi.org/10.25560/75549 - open access (CC BY-NC-ND) but the
  repository returned HTTP 429 during this session; worth retrying (covers tacky drying, start-up static
  friction).

## A7. Friction synthesis (INFERENCE)

| State | Low speed (<= 10 mm/s, start of stroke) | 50-100 mm/s | 0.5-1 m/s (blade middle) | 2-3 m/s (blade tip, high) |
|---|---|---|---|---|
| Wet (flooded) | 0.4-0.9 | 0.15-0.25 | 0.15-0.35 | 0.3-0.45 at >= 50 N/m; up to 1.2 at 17 N/m if film breaks |
| Tacky / semi-wet | up to 1.25-2 | 1.25 (Liu) | 1.0-1.6 | 1.0-1.6 |
| Dry | 0.8-2.2 | 0.9-2.0 | 0.95-1.2 | 1.3-1.6 at 17 N/m |

- Load dependence: mu falls roughly as (load per length)^-0.5 to ^-0.6 between 17 and 50 N/m (Fang &
  Chen: dry 1.18 -> 0.65; wet 0.59 -> 0.34), then flattens. At the Civic's 13-16 N/m use the high end.
- Rubber compound matters: NR+CR is about 0.2 lower than NR dry (Fang & Chen).
- The "already known" Stoyanov ranges (dry 0.8-2.5, wet 0.1-0.6) are confirmed; the new information is
  the speed and load dependence and that wet mu is 0.4-0.9 near reversal (< 10 mm/s).
- Friction force on a whole Civic blade (normal load from Part B: driver about 8.5-10.4 N, passenger
  5.9-7.2 N): wet 0.2-0.35 -> driver 1.7-3.6 N, passenger 1.2-2.5 N; dry 1.0-1.6 -> driver 8.5-17 N,
  passenger 6-12 N; tacky 1.25-2 -> driver up to about 21 N. Bódai's measured 10-13 N horizontal force at
  16 N vertical (wet, whole blade, partial contact) is in the same band as the dry estimate.

---

# Part B - Arm load and sliding speed on real cars

## B1. Bódai (2012) Table 13 - measured loads of five production blades  [FACT, Saved]
"Comparison of the average sliding speed and load of different wiper blades":

| Car | Blade length (mm) | Load (N) | Load per length (N/m) | Avg. speed at blade centre, slow (mm/s) | Fast (mm/s) |
|---|---|---|---|---|---|
| Peugeot 206 | 650 | 15.8 | 24.3 | 620 | 1150 |
| Toyota Corolla | 650 | 11.2 | 17.2 | 480 | 930 |
| Volkswagen Golf V | 600 | 7.6 | 12.7 | 640 | 980 |
| Nissan Micra | 450 | 8 | 17.8 | 680 | 1240 |
| Opel Astra | 550 | 10.7 | 19.5 | 590 | 1050 |

- FACT: "the mean normal force per unit length is 18 N/m"; mean centre speed "600 as well as
  1050 mm/s" (slow/fast).
- INFERENCE: two 650 mm blades span 11.2-15.8 N, so the Civic driver arm is plausibly 8.5-16 N; the
  earlier 13-16 N/m (8.5-10.4 N) estimate sits at the low end of measured production values.

## B2. Other arm-force data points
- Cadirci et al. 2017 (already in `assets/papers/Cadirci2017_IJAET_wiper_aero_lift.pdf`), FACT: wind
  tunnel test blade "spring preload is initially measured by a force-meter (10.7N)".
- Liu 2025, FACT: 15-25 N/m (A3).
- INFERENCE: the GM 8.1-9.5 N driver figure, Cadirci's 10.7 N and the Corolla's 11.2 N all agree; use
  10 +/- 2 N for the Civic driver and 6.5 +/- 1.5 N for the passenger until measured on the car
  (a luggage scale under the arm tip at the glass position is enough).

---

# Part C - Wiper motors and worm gears

## C1. Bosch "Electric motors 2017 | 2018" catalogue, family CEP (passenger-car front wiper motor)  [Saved]
- Source: Bosch Automotive Aftermarket, "Innovative drives for your projects - D.C. motors with and
  without transmissions, blowers, pumps and valves - Electric motors 2017 | 2018", p. 28 (CEP).
  https://www.boschaftermarket.com/xrm/media/images/country_specific/it/xx_pdfs_28/parts_5/motori_elettrici.pdf ;
  saved as `assets/supplier_docs/Bosch_Electric_Motors_catalogue_2017-2018.pdf`.
- FACT (table, two values = low ; high speed, "* Motors with two speeds"):

| Part number | U | P_n (W) | I_n (A) | n_n (rpm) | M_n nominal torque (N m) | M_a stall torque (N m) | Gear ratio |
|---|---|---|---|---|---|---|---|
| F 006 B20 145* | 12 V | 6.7 ; 10.5 | 3.5 ; 5.5 | 32 ; 50 | 2 | 23 ; 20 | 63:1 |
| F 006 B20 048*, 064*, 146* | 12 V | 6.9 ; 10.7 | 2 ; 3 | 33 ; 51 | 2 | 30 ; 23 | 63:1 |
| F 006 B20 106 | 24 V | 9.8 | 3.5 | 47 | 2 | 32.5 | 79:1 |
| F 006 B20 360, F 006 WM0 310 | 24 V | 16 | 2.4 | 51 | 3 | 35 | 63:1 |

- FACT (definitions, p. 4-5): rated torque M_N = (60/2 pi) P_2N / n_N; at short circuit (armature
  braked) "the maximum torque MA (breakaway torque) is effective".
- FACT: other Bosch worm-gear motors in the same catalogue use ratios 55:1, 69:1, 73:1, 88:1 (e.g.
  F 006 B20 410: 20.8 W, 55 rpm, 5 N m nominal, 32 N m stall, 88:1).
- INFERENCE:
  - 63:1 confirms Dooner's ratio 63 as the Bosch passenger-car standard.
  - Check: 2 N m x 33 rpm x 2 pi/60 = 6.9 W, so "nominal" is a continuous rated point, not a peak.
  - Linear speed-torque line through (2 N m, 33 rpm) with stall 30 N m gives no-load speed about
    35 rpm (low); through (2 N m, 51 rpm) with 23 N m stall gives about 56 rpm (high).
  - Overall efficiency at the rated point = 6.9 W / (12 V x 2 A) = about 0.29 (low), 10.7 / 36 = 0.30
    (high), motor plus worm gear together.
  - Stall/nominal ratio 11-15: the motor is sized by breakaway (snow, ice, dry-tacky) torque, not by
    the running torque - consistent with the Valeo catalogue rule (file 02 D.1).
  - Armature-side stall torque = 30/63 = 0.48 N m before gear losses.

## C2. Wexco motors (US heavy-duty / utility supplier) - datasheets
- Wexco 4A1.12.R110CEB drawing (12 V, 110 deg direct-drive pendulum motor),
  https://wexcoind.com/_files/ugd/0ecde1_a4b12b66b9874556b166f54301a08653.pdf . FACT: "Motor supply
  voltage: 13.5 volts"; "Speed, no load: 41/59 10%"; "Current, no load warm: 2/3 amps"; "Min. stall
  torque: 13 Nm at Pivot shaft"; "Max stall current: 11.2 amps".
- Wexco 4712 single-speed thru-glass motor,
  https://wexcoind.com/_files/ugd/0ecde1_adf0fa7ce6d44176b480d336c3426b87.pdf . FACT: "MOTOR TORQUE:
  9Nm"; "1A (no load), 10A (Stall)"; "43 +/- 5 sweeps per minute"; 1.1 kg; drives up to 400 mm arms and
  blades; durability "SAE J198C, 1.5 million cycles".
- Wexco sizing rule (from the Wexco catalogue, already in file 03 D1, not re-fetched): motor torque
  (N m) = 5 x arm length (m) x arm tip force (N) x sin(wipe angle/2), plus 10-15 % at low speed.
  - INFERENCE for the Civic driver arm (about 0.53 m, 10 N, 85 deg): 5 x 0.53 x 10 x sin 42.5 deg =
    17.9 N m at the pivot. The factor 5 is therefore a stall/breakaway margin; it lands in the same range
    as the Bosch CEP stall torques (23-30 N m at the crank).

## C3. Other published motor ratings (search-result level, not opened in full)
- Bosch Motorsport WDD2 direct-drive wiper actuator: "Max. torque 34 Nm", weight 1,000 g (datasheet
  listing https://www.bosch-motorsport.com/content/downloads/Raceparts/Resources/pdf/Data%20Sheet_359619595_Wiper_Direct_Drive_WDD2.pdf);
  WDA: "Max. torque 35 Nm", 160 deg max wipe angle. Reversing actuators, not crank motors.
- Johnson Electric heavy-duty 12 V front wiper motor (trucks/buses): "Stall Torque: 33.00 Nm", no-load
  40/60 rpm (https://pdf.directindustry.com/pdf/johnson-electric/mo25wj-101/665-157425.html, snippet).
- Bosch F 006 B20 092 (12 V, 69:1): 20.7 W, 4.5 A, 44 rpm, 4.5 N m nominal, 27 N m stall (Bosch
  catalogue, same table family as C1).

## C4. Motor armature inertia and constants
- Dooner 2016 (already saved), FACT, Sec. 5.4.4: armature, shaft and windings "had a combined weight of
  0.275kg. The radius of the armature is 2cm"; J = m r^2/2 = 5.5e-5 kg m2. Damping b = 0.002 N m/(rad/s)
  assumed; load torque "assumed to be 3Nm at a velocity of 2 radians" at the gear output (citing Chang,
  SAE 2011-01-0239). Confirms the "known" motor constants.
- INFERENCE: reflected to the crank, J x 63^2 = 0.22 kg m2 (before gear efficiency), i.e. the armature
  dominates the system inertia seen at the crank: a 0.5 kg arm+blade at 0.35 m centroid radius gives
  about 0.06 kg m2 at its pivot, and the linkage ratio (pivot/crank speed about 0.5-0.75) reduces that
  further to 0.015-0.035 kg m2 at the crank.

## C5. Worm-gear efficiency and self-locking
- Not found for any automotive wiper motor (see Part H).
- FACT (general worm theory, as summarised in worm-gear patents found by search, not wiper data):
  self-locking when the friction coefficient exceeds tan(lead angle); a self-locking worm cannot exceed
  about 50 % efficiency at starting.
- INFERENCE: the Bosch CEP rated-point overall efficiency of about 0.3 (C1) is consistent with a
  low-lead worm of 35-55 % mechanical efficiency times a small-DC-motor efficiency of 55-70 %. Whether
  the gear back-drives is uncertain; in practice the linkage toggles (crank and rod in line) at park,
  so park holding does not rely on worm self-locking. For the model, use forward worm efficiency
  0.4-0.6 and treat back-driving efficiency as about 0-0.2 (near self-locking) until measured.

## C6. Honda 10th-generation Civic motor 76505-TBA-A01/-A02
- FACT: Honda part pages list it only as "Motor Complete, Front" (Genuine Honda). The supplier is not
  named on any page found. An older Honda motor (76505-SR3-A01, 1992-97) is listed by a Honda parts
  site as "(Mitsuba)".
- INFERENCE: Mitsuba is the likely supplier but unconfirmed. Catalogue shipping weight 3.10 lb (file 01).
  No torque rating is published.

---

# Part D - Load torque at the motor output shaft

## D1. ASMO (now Denso) patent CN101070062B "Wiper motor and wiper apparatus" (priority 2006-05-09)
- https://patents.google.com/patent/CN101070062B/en (machine translation; Original assignee Asmo Co.,
  Ltd., current Denso).
- FACT (translated): wiping load torque with a wet windshield "all little of 1NM" (below about
  1 N m); "increased to 2-3NM under the half-dried situation"; highest when fully dry (no number). The
  clutch "release" torque is set above 3.5 N m, above 10 N m relative to maximum output, and below about
  20 N m.
- INFERENCE: these are motor-output (crank) torques for a production passenger-car system. They match
  the Bosch CEP nominal 2 N m.

## D2. Dooner (2016)
- FACT: load torque "assumed to be 3Nm" at the motor gear at 2 rad/s (C4); drag 12 N (known).

## D3. Torque variation over the cycle
- FACT (US 4,765,018, via search summary): reaction torque on the arm over a cycle is roughly
  sinusoidal, positive on the outward stroke and negative on the return.
- FACT (Liu 2025): friction and normal force change strongly during reversal; vibration after each
  reversal decays before the next one.
- No measured trace of crank torque vs crank angle for a production car was found.
- INFERENCE (for validation targets): with Coulomb friction the pivot friction torque is constant in
  magnitude and flips sign at reversal, so the crank torque is T_c = sum_i T_pivot,i x (omega_i /
  omega_crank). The kinematic ratio is zero at the reversals and peaks near mid-stroke (about
  pi/2 x mean ratio for a near-harmonic rocker). For the Civic (driver 10 N x 0.53 m, passenger
  6.5 N x 0.48 m, mean ratio about 0.48, peak about 0.75):
  - dry, mu = 1.0: pivot torques 5.3 and 3.1 N m -> crank peak about 6.3 N m, mean about 4.0 N m;
  - wet, mu = 0.25: crank peak about 1.6 N m, mean about 1.0 N m (matches ASMO "below 1 N m" for the
    mean);
  - tacky, mu = 1.5-2: crank peak 9-13 N m.
  The friction torque at the crank is therefore smallest at the reversals; the reversal peak comes from
  inertia (rocker angular acceleration is maximum there) and from the lip flip (Part F2), not from
  friction.

---

# Part E - Masses and inertias

## E1. Honda parts-catalogue weights (hondapartsnow "Item Weight"; shipping/catalogue values, may include packaging)

| Part | Number | Weight | Listed dimensions | Note |
|---|---|---|---|---|
| Driver blade 650 mm | 76620-TBA-A02 | 0.90 lb (0.41 kg) | 37.8 x 7.1 x 7.1 in | carton dims; weight likely includes box |
| Passenger blade 450 mm | 76630-TBA-A02 | 0.30 lb (0.14 kg) | 18.9 x 1.0 x 1.0 in | dims look like the bare part (file 01) |
| Driver arm | 76600-TBA-A01 | 1.10 lb (0.50 kg) | 24.4 x 3.0 x 3.0 in | file 01 |
| Wiper link assembly ("Wiper Transmission") | 76530-TBA-A01 | 3.20 lb (1.45 kg) | 26.8 x 6.9 x 5.6 in | https://www.hondapartsnow.com/genuine/honda~link~assy~fr~wiper~76530-tba-a01.html |
| Motor | 76505-TBA-A02 | 3.10 lb (1.41 kg) | 12.7 x 6.1 x 4.0 in | file 01 |

- FACT: 76530-TBA-A01 fits "2016-2021 Honda Civic, 2019-2022 Honda Insight".

## E2. Retail product weights for 650 mm / 26 in blades (FACT, retailer listings; packaging status unclear)
- Bosch Aerotwin AR650U (650 mm, flat): 214 g (Galaxus CH,
  https://www.galaxus.ch/en/s4/product/bosch-automotive-aerotwin-ar650u-windscreen-wiper-blades-6816337).
- Bosch Aerotwin Plus AP650U: 240 g "product weight" (Galaxus DE,
  https://www.galaxus.de/en/s4/product/bosch-automotive-aerotwin-ap650u-windscreen-wiper-blades-6150425).
- Bosch A650U: 146 g (desertcart listing).
- Bosch Aerotwin set A350S (650 + 400 mm): 0.22 kg net (Supercheap Auto,
  https://www.supercheapauto.com.au/p/bosch-aerotwin-wiper-blade-set/SPO6492006.html).
- Bosch Evolution 26 in beam: 0.42 lb (190 g); TRICO Flex 26 in beam: 0.55 lb (250 g) (search-result
  listings).
- INFERENCE: a 650 mm flat/beam blade weighs about 0.15-0.25 kg (use 0.19 kg); a 450 mm about
  0.10-0.15 kg (use 0.12 kg; Honda's 0.14 kg passenger figure agrees). A conventional bracket blade
  of the same length is similar or slightly lighter; no clean like-for-like source was found.

## E3. Motor armature: 0.275 kg, J = 5.5e-5 kg m2 (Dooner, C4).

## E4. Linkage rod sections and ball joints
- Not found as published numbers for passenger-car wiper rods (Part H).
- INFERENCE: 1.45 kg for the 76530 assembly (two pivot housings, the tubular frame and two drive rods)
  leaves of order 0.1-0.2 kg per drive rod; a 12 x 1 mm steel tube weighs 0.27 kg/m and a 15 x 3 mm
  flat 0.35 kg/m, so rods 0.3-0.45 m long are 0.08-0.16 kg each - consistent.

---

# Part F - Aerodynamics and lip flip

## F1. Lee, Lee, Hur, Choi, Sul (2011) - the Korean paper Dooner cites as [86]  [Saved]
- Citation: "Numerical study on aerodynamic lift on windshield wiper of high-speed passenger vehicles,"
  Trans. KSME B 35(4), 345-352, 2011, https://doi.org/10.3795/KSME-B.2011.35.4.345 ;
  https://koreascience.kr/article/JAKO201111034722538.page ; saved as
  `assets/papers/Lee2011_KSME-B_35-4_wiper_aero_lift_CFD.pdf` (in Korean). Sogang University with
  Hyundai Motor.
- FACT: full-vehicle 3-D CFD (STAR-CD) with detailed blades, 170 and 200 km/h; passenger maximum wiping
  angle 90.4 deg, driver 82.5 deg; coefficients referenced to the frontal (front-view) area.
- FACT (Fig. 7, fig.), coefficients vs normalised wiping angle (0 = park, 1 = full sweep):

| Blade | Coefficient | 170 km/h | 200 km/h |
|---|---|---|---|
| Driver | C_D | 0.19 at 0.17, 0.31-0.36 over 0.25-1.0 (max at 0.5) | 0.34 at 0.17, 0.41-0.49 over 0.25-1.0 (max at 0.42-0.58) |
| Driver | C_L | 0.03 at 0.17, 0.06-0.11 (max at 0.5) | 0.03 at 0.17, 0.09-0.15 (max at 0.5-0.58) |
| Passenger | C_D | 0.16 at 0.17-0.25 falling to about -0.03 at 1.0 | 0.23-0.25 at 0.17-0.25 falling to about -0.04 at 1.0 |
| Passenger | C_L | about 0.06 falling to 0 | about 0.06-0.08 falling to 0 |

- FACT (Fig. 4 caption): blade contact angle +18 deg (upward stroke) vs -18 deg (downward stroke) was
  also studied; the downward stroke gave a larger lift coefficient with little change in drag.
- INFERENCE: the driver blade loads peak near mid-sweep (blade crosswise to the flow) and the passenger
  blade is unloaded near its outer (upright) position. Dooner's constant C_D 0.175-0.219 and C_L
  0.05-0.07 are at the low end of these curves. The coefficients changing with speed suggests the
  reference area or reference speed is not purely the blade's; treat the shapes as reliable and scale the
  magnitudes to the measured lift figures (4-10 N at 144-160 km/h).

## F2. Cadirci et al. 2016 and 2017 (already saved in `assets/papers/`)
- FACT (Cadirci 2016, Table 2/3; Cadirci 2017, Table 2), simplified windshield, blade at 0 deg,
  240 km/h, original blade: F_x 35.0 N, F_y 28.9 N, **F_Drag 45.3 N, F_Lift 3.34 N**, C_D 2.23,
  C_L 0.16. Modified spoilers: lift 0.52 N, -5.54 N, -7.56 N (drag 46-60 N).
- FACT (literature reviewed in Cadirci 2016): Yang et al. 2011 found forces "reach a peak at 30 deg on
  the driver side and 15 deg on the passenger side" (30-70 km/h).
- INFERENCE: scaling by V^2, 45 N of drag at 240 km/h is about 20 N at 160 km/h and 8 N at 100 km/h;
  with the force acting near mid-blade (about 0.35-0.45 m from the pivot) that is 3-9 N m at the driver
  pivot at 100-160 km/h - comparable with the dry friction torque (5 N m) and much larger than the wet
  friction torque (about 1.3 N m). Aerodynamic drag must therefore be in the model for any highway
  speed case; it aids one stroke and opposes the other.

## F3. Lip flip-over at reversal
- FACT (Liu 2025, citing a simulation by Yu et al.): reversal impact force 29.66 N at 7-8 N contact
  pressure; reversal (middle-stop) time about 0.2 s.
- FACT (Okura, Sekiguchi, Oya, SAE 2000-01-0127, abstract via search): simulation; impact force at the
  reversal points reduced by changing the rubber neck rotation angle and neck spring rate; arm-head twist
  changes the reaction force at reversal. No measured numbers obtained.
- Mercedes data (file 03 D2): wrong attack angle prevents the lip from flipping and causes judder.
- No measured force or torque spike magnitude or duration at the motor was found.
- INFERENCE: the lip-flip energy is small compared with the drive: if the blade lip (about 1-2 mm
  travel) is pushed over by the friction force (10-15 N dry for the whole blade), the work is about
  10-30 mJ per reversal. For the model, add a short (about 20-50 ms) torque pulse at the pivot equal to
  mu_static x F_n x R_m on the new sign, i.e. use a static-friction peak of 1.2-1.5 x the kinetic value
  at reversal, rather than a separate impact term.

---

# Part G - Material allowables

| Material / item | Value | Source | Status |
|---|---|---|---|
| DC01 cold-rolled strip (EN 10130) | Re up to 280 MPa (140-280), Rm 270-410 MPa, A80 >= 28 % | SSAB DC01 Zero datasheet https://www.ssab.com/en/brands-and-products/ssab-zero/dc01-zero ; Matmatch https://matmatch.com/materials/minfm33714-en-10130-grade-dc01 | FACT |
| S355 structural steel (EN 10025-2) | ReH 355 MPa (t <= 16 mm), Rm 470-630 MPa | standard values, not fetched this session | INFERENCE (standard) |
| Hardened-steel cam with hardened roller, allowable contact stress | case-hardened 50-58 HRC: 226,000 psi (about 1,560 MPa); SAE 1340 induction-hardened 45-55 HRC: 198,000 psi (about 1,365 MPa); SAE 4340 induction 50-55 HRC: 226,000 psi | Machinery's Handbook, cam design Table 2 (United Shoe Machinery data), https://online.flippingbook.com/view/954046886/1048 (search excerpt) | FACT (excerpt) |
| POM homopolymer (Delrin 100 NC010) | yield 71 MPa (ISO 527), 69 MPa (ASTM D638); tensile creep modulus 2900 MPa (1 h), 1600 MPa (1000 h) | Material Data Center, https://www.materialdatacenter.com/ms/en/Delrin/DuPont/Delrin%C2%AE+100+NC010/6fc48544/791 | FACT |
| Plastic ball sockets / DIN 71805 pull-off force | not obtained (Ganter DIN 71802 sheet parsed with misaligned columns; values could not be assigned reliably) | https://live-katalog.ganternorm.com/pdf/ganter/EN/71802.pdf | gap |

- INFERENCE (sizing use): linkage loads are small. Crank torque at Bosch CEP stall, 30 N m, on a
  45-60 mm crank gives 500-670 N in the first rod; a 12 x 1 mm steel tube (area 34.6 mm2) sees about
  15-20 MPa axial, far below DC01/S355 yield, so the real criteria are rod buckling (Euler), ball-joint
  pull-out and joint wear, not rod strength. For POM sockets use a working stress well below 71 MPa
  (for example 10-20 MPa projected bearing pressure for long-term load, from the creep modulus falling
  45 % over 1000 h). For a hardened cam/roller, keep the computed Hertz stress at stall below about
  1.3-1.5 GPa.

---

# Part H - Search log, not found, gaps

Searched (web, Firecrawl search/scrape, paper index):
- Lubricants 13(7) 296 full text (found, saved); Deleau 2009, Koenen & Sanon 2007, Bódai & Goda
  2012/2014, Le Rouzic 2013, Fujii 2008 (paywalled; Bódai dissertation found and saved instead; Fujii
  method only); "wiper blade friction coefficient speed load" (found Fang & Chen 2012, Tadokoro 2024);
  Imperial/Bosch thesis Dobre 2018 (found, download blocked by HTTP 429).
- Bosch / Valeo / Denso / Mitsuba / ASMO wiper motor datasheets (Bosch CEP table found; nothing from
  Valeo, Denso, Mitsuba with torque numbers); Denso Technical Review wiper motor (not found);
  SAE 2019-01-0610 brushless front-wiper motor (abstract only, no numbers).
- Honda 76505-TBA motor supplier (not found).
- Worm gear efficiency / self-locking of wiper motors (only generic worm-gear patent statements).
- Measured motor load torque over the cycle (ASMO patent numbers found; no trace).
- Blade, arm, linkage masses (Honda catalogue weights; retailer weights).
- Linkage rod cross-sections and ball-joint ratings (not found as numbers; patents US 4,266,883,
  US 3,861,812, FR 2508579 describe plastic, acetal sockets without loads).
- Korean aero paper [86] (found, saved); Cadirci papers (numbers extracted).
- Lip flip reversal force (only simulation numbers).
- DC01, Hertz cam allowables, POM (found); S355 and E355 tube (not fetched).

Not found / gaps:
1. Torque-vs-angle trace measured at the motor output of any production car (wet/dry), and the size of
   the reversal peak. Dooner's JLR current data are the closest; a bench measurement on the Civic motor
   (current at 13.5 V, wet/dry, at known speed) would close this.
2. Worm-gear forward and back-driving efficiency of a car wiper motor; lead angle; whether it is
   self-locking.
3. Any Honda / Mitsuba rating for 76505-TBA (torque, speeds, current) and the Civic's crank radius.
4. Measured arm force of the Civic arms (expected 8-12 N driver, 5-8 N passenger).
5. Bare masses (not shipping) of the Honda blades, arms and rods; rod cross-sections. Weighing the
   parts is the reliable route.
6. Ball-joint pull-out and radial load ratings for wiper linkage sockets (OEM spec or DIN 71805 table).
7. Deleau 2009 and Koenen & Sanon 2007 original curves (paywalled); Dobre 2018 thesis (retry download).
8. Valeo "From the wiper motor to the blade" handbook: still not found.

---

# Part I - Suggested parameter set for the first model run (INFERENCE)

| Parameter | Nominal | Range for sensitivity | Basis |
|---|---|---|---|
| Arm normal force, driver / passenger | 10 N / 6.5 N | 8-16 N / 5-8 N | B1, B2, GM |
| mu wet, v > 0.1 m/s | 0.25 | 0.15-0.45 | A1, A2, A3, A5 |
| mu wet, v < 10 mm/s | 0.6 | 0.4-0.9 | A1, A4 |
| mu dry | 1.1 | 0.9-1.6 | A1-A3 |
| mu tacky (sizing case) | 1.5 | 1.25-2.0 | A3, A1 |
| Static/kinetic ratio at reversal | 1.3 | 1.2-1.5 | F3 (assumed) |
| Motor gear ratio | 63 | 55-88 | C1 |
| Motor nominal torque / stall torque at crank | 2 N m / 23-30 N m | stall 20-35 N m | C1, C2, D1 |
| Motor no-load speed low / high | 35 / 56 rpm | production cars measured at 45-54 / 68-84 cycles/min (file 08); Civic not measured | C1 (inference) |
| Armature inertia | 5.5e-5 kg m2 | 3e-5 to 8e-5 | C4 |
| Worm efficiency forward / backward | 0.5 / 0.1 | 0.35-0.65 / 0-0.3 | C5 (assumed) |
| Crank load torque, wet / half-dry | < 1 N m / 2-3 N m | - | D1 (validation target) |
| Blade mass 650 / 450 mm | 0.19 / 0.12 kg | 0.15-0.25 / 0.10-0.15 kg | E1, E2 |
| Driver arm mass | 0.45 kg | 0.3-0.5 kg | E1 (shipping 0.50 kg) |
| Aero C_D, C_L driver (frontal-area based) | 0.35, 0.10 | 0.19-0.49, 0.03-0.15 | F1 |
| Aero drag per blade at 160 km/h | 12-20 N | 8-20 N | Dooner, F2 scaled |
| Aero lift per blade at 160 km/h | 4-10 N | 0-10 N | known, F2 |
