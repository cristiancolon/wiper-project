# 03 - Academic and technical literature on wiper kinematics and wiped-area optimisation

Status: complete first pass (2026-12-01); gaps listed in Part F.

Project context: maximum wiped-area wiper configuration for a 2016 Honda Civic sedan (stock blades 650 mm + 450 mm; one unidirectional motor, linkage-driven reciprocation; blades must park out of view and never collide; packaging not a constraint).

Conventions
- **FACT** = stated in the cited source (read in full text unless marked "abstract only").
- **USE** = why it matters for this project (my assessment).
- **SYNTHESIS / INFERENCE** sections are mine and are labelled as such.
- "OA copy" = open-access PDF saved in `assets/papers/`.
- Numbers are quoted with the source's own symbols; "deg" = degrees.

Contents
- Part A - Annotated bibliography (by theme)
- Part B - Mathematics of swept area and what a 1-DOF linkage can do
- Part C - Reported coverage figures for production cars
- Part D - Engineering constraints reported in the literature
- Part E - Synthesis: what the literature implies for a maximum-coverage design
- Part F - Search log and gaps

---

# Part A - Annotated bibliography

## A1. Kinematic analysis / synthesis / optimisation of conventional (pure-rotation) wiper linkages

### A1.1 Kratz, Coelho, Pereira (2014) - MATLAB optimisation for maximum wiped area  [abstract only]
- Citation: Kratz, S., Coelho, T.A.H., Pereira, F.D., "Kinematic optimization of the windshield wiper system based on MATLAB," SAE Technical Paper 2014-36-0264 (SAE Brasil congress), 2014. https://doi.org/10.4271/2014-36-0264 ; https://saemobilus.sae.org/papers/kinematic-optimization-windshield-wiper-system-based-matlab-2014-36-0264
- Method (FACT, abstract): MATLAB optimisation routine applied to an existing domestic passenger-car wiper system. Objective: **maximum wiped area**, by optimising **blade lengths and blade orientations**; constraints on linkage mobility, the area available on the body to mount the linkage, and the maximum range of the blades' oscillation.
- Results: abstract gives no numbers (paywalled).
- USE: the only SAE paper found whose stated objective is exactly ours (maximise wiped area) for a tandem system. Its design variables (blade length + blade orientation relative to the arm, plus link dimensions) and its constraint list are a ready-made problem statement. Shows that even within the conventional architecture, blade length and the blade-to-arm offset angle are the first-order levers.

### A1.2 Alexandru (2009) - GRG optimisation of wipe angle in ADAMS  [OA copy]
- Citation: Alexandru, C., "Functional optimization of windshield wiper mechanisms in MBS (multi-body system) concept," Bulletin of the Transilvania University of Brasov, Series I, Vol. 2 (51), 2009, pp. 9-16. https://webbut.unitbv.ro/index.php/Series_I/article/download/7439/5617/14930
- Method (FACT): tandem double-lever system of a Dacia passenger car modelled as two planar four-bars sharing the motor crank; parameterised joint coordinates as design variables; parametric (sensitivity) studies to pick the "main" variables; then optimisation with the GRG algorithm (OPTDES code in ADAMS). Objective = maximise the wiping angle of each arm. **Constraint = the blade tip must never cross the windshield edge** (a signed distance measure between a marker on the blade tip and a marker on the glass edge must stay negative).
- Results (FACT): left wiping angle raised from **122.9 deg to 136.78 deg**; constraint margin at optimum -0.21 mm (i.e. the blade stops 0.21 mm from the edge). Crank speed in the model 60 rpm.
- USE: direct precedent for "maximise sweep subject to staying on the glass". The numbers show a simple four-bar rocker can be pushed to about 137 deg of sweep; note that large rocker swings mean poor transmission angles (see D4).

### A1.3 Buta (2015) - design-variable sensitivity for a spatial tandem linkage  [OA copy]
- Citation: Buta, A.C., "Optimal kinematic design of a windshield wiper mechanism," Bulletin of the Transilvania University of Brasov, Series I, Vol. 8 (57) No. 1, 2015. https://webbut.unitbv.ro/index.php/Series_I/article/view/4103
- Method (FACT): tandem system modelled as two **spatial four-bars** (revolute joints at the motor crank and the two arm shafts; spherical + cylindrical joints on the coupling rods); Gruebler count 6n - r = 30 - 29 = 1; crank 65 rpm; 30 design variables (joint coordinates); design studies identify which coordinates are "main" variables for the wiping angle.
- Results (FACT): only sensitivity plots (e.g. X and Y of crank pin B strongly affect the right wipe angle, Z does not). Lists the wiper families of the Bosch handbook: single-lever parallel pattern, single-lever sector pattern, opposed double-lever (parallel or overlapping sector patterns), tandem double-lever overlapping sector, tandem three-lever extra-wide.
- USE: confirms the standard modelling recipe (RSSR/RSCR spatial loops, one DOF) and that only a few coordinates matter for sweep angle.

### A1.4 Alexandru (2004, 2006) and Alexandru & Barbu (2004) - design algorithm papers  [TMT 2006 paper: OA copy; others not retrieved]
- Alexandru, C., "Design algorithm of the windshield wiper mechanisms of the passenger vehicles," Proc. 10th Int. Research/Expert Conf. TMT 2006, Barcelona-Lloret de Mar, pp. 757-760. https://www.tmt.unze.ba/zbornik/TMT2006/184-TMT06-065.pdf  FACT (read): three models in sequence - kinematic (crank motion imposed), inverse dynamic (find crank torque with blade friction and masses), dynamic (drive by that torque, with ADAMS/Controls + MATLAB). Inputs: windshield size, drive-unit installation point, clamping length. Outputs: **park position, wiping angle, wipe-pattern size, reaction forces**. Tandem system as two spatial four-bars (command loop crank -> left arm, connection loop left arm -> right arm). Blade friction = friction coefficient x arm spring normal force with direction switched by the sign of arm velocity; crank speed about 360 deg/s.
- Alexandru, C., "Kinematic and dynamic analysis of the windshield wiper mechanisms used for motor vehicles," Bull. Transilvania Univ. Brasov, Vol. 11 (46), Series A, 2004, pp. 7-12.
- Alexandru, C., Barbu, I., "Functional design of the windshield wiper mechanisms using virtual models" and "Modeling of the windshield wiper mechanisms as multibody systems," Proc. IX IFToMM Int. Conf. on the Theory of Machines and Mechanisms, Liberec, 2004, pp. 23-28 and 29-34.
- Alexandru, C., Buta, A.C., "Windshield wiper mechanisms - Modeling and virtual prototyping" (book, in Romanian), Transilvania University Press, Brasov, 2006.
- USE: same group's earlier statements of the design sequence (park position -> wipe angle -> wipe-pattern size -> linkage dimensions). Not read in full.

### A1.5 Chen, Hong, Lin, Wang (2023) - differential evolution on a centre-driven linkage  [OA copy]
- Citation: Chen, T.-J., Hong, Y.-J., Lin, C.-H., Wang, J.-Y., "Optimization on linkage system for vehicle wipers by the method of differential evolution," Applied Sciences 13(1), 332, 2023. https://doi.org/10.3390/app13010332
- Method (FACT): planar model of a commercial **centre-driven linkage system (CDLS)**: one crank drives two crank-rocker four-bars, one per pivot. Objective: minimise the peak angular acceleration of the two output rockers (for steadiness/noise) while keeping the function. Differential evolution (CR 0.6, F 0.6, population 150, 100 generations), validated against ADAMS.
- Numbers (FACT): fixed-link lengths 210.5 mm and 206.8 mm; crank 45 mm (kept fixed); couplers bounded 150-250 mm; rockers bounded 50-75 mm; **required wipe angles 85 deg (driver) and 80 deg (passenger), tolerance 0.1 deg**; **transmission angle constrained to 42-138 deg**; output angular speed bound 0.3 pi rad/s (in their time scaling). Result: peak angular acceleration reduced 10.69 % (driver) and 12.10 % (passenger); transmission angles moved closer to 90 deg.
- USE: gives realistic production link proportions (crank 45 mm, rocker 50-75 mm, coupler about 200 mm, pivot spacing about 210 mm), typical wipe angles (80-85 deg) and an explicit transmission-angle window (42-138 deg) used by a wiper manufacturer-linked study. Shows the motion-quality objective that should accompany an area objective.

### A1.6 Chen & Chung (2024) - spatial (RSSR) wiper linkage with differential evolution  [preprint, abstract only]
- Citation: "Optimization of spatial windshield wiper linkages by using the differential evolution method," Preprints.org 202407.1845 (2024, not peer reviewed). https://www.preprints.org/manuscript/202407.1845
- Method (FACT, abstract): 3-D kinematic and dynamic model of a centre-driven linkage built from **RSSR** spatial four-bars (revolute axes of arbitrary orientation joined by a rod with two ball joints); differential evolution to reduce peak output angular acceleration subject to 10 constraints; reports output-link length reductions of more than 10 %.
- USE: the correct model class for a real car, where the two pivot axes are roughly normal to the glass and not parallel to the motor axis.

### A1.7 Antonescu, Antonescu, Ionita (2024) - "serial" tandem with amplifying tetrad  [OA copy]
- Citation: Antonescu, O., Antonescu, D., Ionita, A., "Kinematic analysis of the windshield wiper mechanism with two parallel rocker blades," IOP Conf. Ser.: Mater. Sci. Eng. 1303, 012041, 2024. https://doi.org/10.1088/1757-899X/1303/1/012041
- Method (FACT): seven-moving-link planar mechanism: crank-rocker dyad drives the first arm; a four-link "tetrad" containing a crossed quadrilateral and a parallelogram transmits/amplifies to the second arm. Closed-loop vector equations solved in Mathcad, verified in Inventor.
- Numbers (FACT): pivot spacing B0G0 = 500 mm; crank A0A = 50 mm; coupler AB = 235 mm; rocker B0B = 60 mm; B0C = 35 mm; CD = 450 mm; DE = 65; EF = 67; DG = 67; FG0 = 23; GG0 = 23; FG = 43 mm. States that the two "parallel" pivot axes in real cars are within about **5 deg** of each other, which justifies the planar approximation. Remarks that wide/low windscreens suit the parallel (tandem) type and near-square ones the opposed type.
- INFERENCE: with crank 50 mm and rocker 60 mm the first arm swings roughly 2 asin(50/60) = about 113 deg; the short 23 mm output levers in the tetrad show how the second arm's sweep is geared up from a small lever.
- USE: an example of angle amplification by a second loop, which is how large sweep angles (well over 120 deg) are obtained without a bad transmission angle in the first loop.

### A1.8 Dooner (2016) - PhD thesis, wiper system modelling for HIL  [OA copy]
- Citation: Dooner, M., "Modelling, real-time simulation and control of automotive windscreen wiper systems for electronic control unit development," PhD thesis, School of Engineering, University of Warwick, January 2016. https://wrap.warwick.ac.uk/77722/
- Method (FACT): planar kinematic models of three production linkage topologies - **slave-driven (serial), master-driven and centre-driven** - with Grashof/double-rocker inequality derivations (Ch. 4 and Appendices C-D), motor model, friction and aerodynamic load models, genetic-algorithm parameter identification against Jaguar Land Rover test data. States the production linkage is "generally a 6 bar linkage system which can be approximated as acting in a 2-dimensional plane".
- USE: closed-form kinematics for all three common tandem topologies and their mobility conditions; realistic load models for sizing. Not about wiped area.

### A1.9 Cunningham (1971) - classic GM design-process paper  [abstract only]
- Citation: Cunningham, D.M., "Windshield wiper system design," SAE Technical Paper 710255, 1971. https://doi.org/10.4271/710255
- Content (FACT, abstract): design process from feasibility to release; system configurations; wipe-pattern design; linkage design; recessed/concealed parking considerations; "classical approach with little computer usage".
- USE: the standard industry reference for manual wipe-pattern layout and depressed-park linkages; 10 pages; paywalled.

### A1.10 Chang (2011) - wiper system design integration  [abstract + excerpts]
- Citation: Chang, H.Y., "Windshield wiper system design integration," SAE Technical Paper 2011-01-0239, 2011. https://doi.org/10.4271/2011-01-0239
- Content (FACT): three design categories - geometrical design (pattern and module), kinetics/dynamics, structural response to blockage. Each system uses "two or three sets of 3D four bar linkages". A computer program compares blade and glass positions to output **blade rise/fall, attack angle, ball-joint pop-off angle and windshield curvature along the blade** through the wipe. Requirements listed: pattern large enough for driver vision; pattern/speed to prevent water dripping from the "widow's peak"; pivot axes oriented for best arm rise/fall so blade pressure is distributed; linkage "should form a harmonic wiping motion"; attack angle "within an optimum range"; no ball-joint pop-off.
- USE: checklist of what a real wiper layout program must evaluate beyond area: attack angle, arm rise/fall (spring load variation), curvature under the blade, joint articulation limits.

### A1.11 Review: "Analysis and synthesis of windshield wiper mechanism" (2025)  [abstract only]
- Citation: "Analysis and Synthesis of Windshield Wiper Mechanism," Bulletin of Scientific Research Results (St Petersburg), 2025. https://atjournal.ru/en/nauka/publications/article/6a9c15db32807fdbab86e74c/analysis-and-synthesis-of-windshield-wiper-mechanism/view
- Content (FACT, abstract): review of publications on synthesis, kinematics and dynamics of wiper mechanisms, then structural and kinematic analysis of a six-link wiper mechanism synthesised for specified output conditions.
- USE: recent survey pointer; not read in full.

### A1.12 Engineering-education and student project reports
- "On the use of a windshield wiper mechanism simulation project to enhance student understanding of design topics" (ASEE conference paper; copy at https://www.academia.edu/64156378/). FACT (excerpt): states the wiped areas are mandated by FMVSS 104 and uses the wiper linkage as a simulation project.
- Jain, R.A., see A3.3 (IJSRD).
- "Design and manufacturing of an improved car wiper mechanism" (capstone report, Prince Mohammad Bin Fahd University). https://www.pmu.edu.sa/attachments/academics/pdf/udp/coe/dept/me/car-wiper-mechanism.pdf FACT (search excerpt): goal is a new mechanism "to cover the complete area of the wind screen". Not retrievable (HTTP 403).

## A2. Mechanisms that give the blade a general planar (rotation + translation) motion

### A2.1 Antonescu, Veliscu, Brezeanu (2015) - taxonomy of wiper mechanisms  [OA copy]
- Citation: Antonescu, O., Veliscu, V., Brezeanu, C., "Main types of mechanisms used as windshield wiper," Fiabilitate si Durabilitate - Fiability & Durability No. 1/2015, pp. 91-98. https://www.utgjiu.ro/rev_mec/mecanica/pdf/2015-01/
- Content (FACT): six kinematic schemes with mobility counts (all M = 1):
  1. two parallel arms, each a crank-rocker off one crank (Watt-chain based);
  2. two serial arms (dyad + tetrad; see A1.7);
  3. single arm with a **translating rack** (pinion rolling between a fixed and a moving rack) - blade performs roto-translation;
  4. single arm on an **antiparallelogram** driven through a rack and gear sector - the blade, fixed to the coupler perpendicular to it, turns through **180 deg** between end positions;
  5. **variable-length arm**: the arm guide oscillates with an internally toothed gear; a small crank driven through gears pushes a sliding rod along the guide, so the blade translates radially while the arm swings;
  6. bus-type **parallelogram (pantograph)**: blade fixed to the coupler stays vertical ("circular translation").
- Statements (FACT): single constant-length arm wipes less than two arms; "Modern cars have telescopic arm windshield wipers, which ensures maximum coverage of the windshield surface"; the simple two-arm rotary scheme's wiped surface "is nevertheless limited".
- USE: the menu of 1-DOF architectures. Schemes 3-5 are the ones that add radial translation and are the academic counterpart of the Mercedes eccentric single arm.
- Related (not read): "Structural analysis of some windshield wiper mechanisms," Springer conference chapter (same group), which per its abstract analyses six mechanism types including variable-length arms. https://www.springerprofessional.de/en/structural-analysis-of-some-windshield-wiper-mechanisms/53472470

### A2.2 Alexandru (2018) - linkage + planetary gear, sliding blade carrier  [OA copy]
- Citation: Alexandru, C., "Modeling and simulation as multi-body system of a complex windshield wiper mechanism for motor vehicles," Proc. 21st Int. Research/Expert Conf. TMT 2018, Karlovy Vary, pp. 305-308 (paper 77). https://www.tmt.unze.ba/zbornik/TMT2018/77.pdf
- Mechanism (FACT): crank (1) drives rocker (3) through a double-loop linkage (rods 2, 4, 5). The rocker is the **planet carrier** of a planet gear (6) meshing with a **fixed internal ring gear**. The blade carrier (8) **slides on the rocker** (prismatic joint) and is pushed in and out by a short link (7) pinned to the planet gear. So the blade radius is a function of rocker angle via the gear ratio. Planar Gruebler count 3 x 8 - 23 = 1. Paper's stated purpose: planar motion of the blade "thus increasing the cleaned surface of the windscreen".
- Results: kinematic simulation only (ADAMS, model reduced to 5 bodies by replacing binary links with distance constraints); no coverage number.
- USE: this is precisely a 1-DOF "extending arm" with the extension phase-locked to the sweep by gearing; with a planet-to-ring ratio chosen so the planet turns 360 deg (or 720 deg) per sweep you get one (or two) extensions per stroke - the Mercedes W124 pattern uses two (one toward each upper corner).

### A2.3 Karakus & Tanik (2018) - blade on the coupler of a (compliant) four-bar  [OA copy]
- Citation: Karakus, R., Tanik, E., "Novel compliant wiper mechanism," Mechanical Sciences 9, 327-336, 2018. https://doi.org/10.5194/ms-9-327-2018
- Method (FACT): partially compliant crank-rocker in which coupler, rocker and blade-pressing arm are one piece of spring steel; the blade rides on the **coupler extension**, so it does not perform fixed-axis rotation. Link proportions from the **Brodell & Soni (1970)** crank-rocker synthesis with unit time ratio (equal forward/return time) and transmission angle deviating equally either side of 90 deg:
  - a3/a1 = sqrt[(1 - cos theta) / (2 cos^2 gamma_min)], a4/a1 = sqrt[(1 - (a3/a1)^2) / (1 - (a3/a1)^2 cos^2 gamma_min)], a2/a1 = sqrt[(a3/a1)^2 + (a4/a1)^2 - 1], with gamma_max = 180 deg - gamma_min (a1 ground, a2 crank, a3 coupler, a4 rocker, theta = rocker swing).
- Numbers (FACT): chosen gamma_min = **60 deg**, theta = **30 deg**, a1 = 400 mm -> a2 = 91.70, a3 = 207.06, a4 = 354.31 mm; blade 700 mm; swept area measured by image processing = **63 % of the windscreen** of an L7e microcar (authors call this "acceptable").
- Key statement (FACT): "a smaller minimum transmission angle results in an increase in the swept area", but motion-transmission quality falls as the deviation from 90 deg grows.
- USE: (i) closed-form crank-rocker sizing equations for a chosen swing and transmission-angle limit; (ii) explicit statement of the central trade-off between sweep (area) and transmission angle; (iii) a data point for a single coupler-mounted blade: 63 %.

### A2.4 SAE 2019-28-2407 - telescopic rear arm with cam and roller  [abstract only]
- Citation: "Telescopic rear wiper arm with cam and roller mechanism for increased wiping area," SAE Technical Paper 2019-28-2407, 2019. https://saemobilus.sae.org/papers/telescopic-rear-wiper-arm-cam-roller-mechanism-increased-wiping-area-2019-28-2407
- Content (FACT, abstract): rear-window arm length is limited by glass height, so conventional sweep gives low wiped area; proposes an arm that telescopes under control of a fixed cam and a roller follower so the blade reaches further where the glass allows.
- USE: cam-controlled radius is the most direct 1-DOF way to make the blade tip follow the glass outline (the cam profile *is* the radius-vs-angle function).

### A2.5 SAE 2026-99-1909 - horizontal linear wiper on a ball screw  [abstract only]
- Citation: "Optimization of vehicle windshield cleaning: a novel horizontal wiper system based on ball screw drive," SAE Technical Paper 2026-99-1909, Nov 2026. https://saemobilus.sae.org/papers/optimization-vehicle-windshield-cleaning-a-novel-horizontal-wiper-system-based-ball-screw-drive-2026-99-1909
- Content (FACT, abstract): states conventional wipers leave "huge uncleared blind spots (up to 40 percent of the target area)"; prototype on a Dongfeng heavy truck converts motor rotation to horizontal translation of a vertical blade via ball screw; 24 V motor + worm gear; CAN/rain-sensor/PID speed control.
- USE: confirms the obvious theoretical optimum (a blade as long as the glass is tall, translating across) and gives a quotable "up to 40 % unwiped" figure for conventional systems on a truck screen. A ball screw needs a reversing motor, so it is outside our single-direction-motor constraint unless driven by a crank/scotch yoke or a reversing-thread (diamond) screw.

### A2.6 Patent literature referenced by the papers (for the mechanism ideas; details belong in the patent review file)
- US 5,119,524 (GM) "Single wiper with supplemental wipe pattern": single non-central post; primary arm/blade wipes the driver side; a secondary arm/blade pivoted at the primary arm tip is swung by a drag link to cover the residual passenger-side area. https://patents.google.com/patent/US5119524A/en
- WO 2009/116058 "Improved pantograph wiper mechanism" (string/cable-type pantograph). https://patents.google.com/patent/WO2009116058A2/en
- EP 3 647 132 A1 "Windshield wiper with adaptable attack angle" (see D2).

## A3. Single-arm / monoblade systems and "residual area" studies

### A3.1 Mercedes-Benz eccentric-sweep single arm (W201 1982, W124 1984, later W202/W210/R129/C208)
- Sources: trade/enthusiast descriptions (not peer-reviewed): https://www.spannerhead.com/2012/11/28/technical-curiosities-mercedes-monoblade-wiper/ ; https://carbuzz.com/mercedes-benz-dropped-monoblade-windshield-wiper/ ; https://www.junkyardmob.com/misc/mercedes-mono-wiper/ ; repair description https://www.pelicanparts.com/techarticles/Mercedes-W124/53-BODY-Mono-post_Wiper_Repair_and_Replacement/53-BODY-Mono-post_Wiper_Repair_and_Replacement.htm
- Mechanism (FACT as described there): central pivot; a gear/crank device in the hub extends the arm twice per stroke (toward each upper corner) and retracts it at mid-stroke so it does not overrun the top edge - an "M"/near-rectangular pattern. Official name "eccentric sweep" rather than "monoblade".
- Claimed coverage: **86 % of the windshield** (widely repeated; attributed in a comment on the Spannerhead article to the original press introduction; I found no primary Daimler document). See Part C.
- Reported drawbacks (FACT, same sources): complex, high-maintenance hub mechanism; one blade crossing the whole screen at high tip speed; an opposed two-blade system wipes more of the lower corners.

### A3.2 SAE J903 definitions
- J903 explicitly recognises "single arm" and "**single extending arm**" patterns, "articulate" arms and "pantograph" arms (see file 04, section 2.2), i.e. these are established production categories, not exotic concepts.

### A3.3 Jain (2014) - monoblade with secondary blade  [OA copy]
- Citation: Jain, R.A., "Optimization of monoblade windshield wiper system to improve wiping actuals in the residual area," IJSRD - Int. J. for Scientific Research & Development, Vol. 1, Issue 12, 2014, ISSN 2321-0613. https://www.ijsrd.com/articles/IJSRDV1I12006.pdf
- Method (FACT): CATIA V5 area study of the GM-patent concept (A2.6): primary arm/blade from a non-central post plus a secondary blade pivoted at the primary tip and steered by a drag link.
- Numbers (FACT): windshield area 0.753 m^2; primary wipe length 0.46 m; existing swab area 0.268 m^2 (= 35.6 % of glass); secondary wipe length 0.33 m; updated swab area **0.471 m^2 (= 62.5 %)**; overlap ("superimposed") area 0.015 m^2; i.e. about +27 percentage points. Also quotes "typical wipe angle for a passenger car is about 67 degrees" and blade lengths 30-76 cm.
- USE: low-rigour but gives a concrete area bookkeeping (swab / residual / superimposed) and shows a blade-on-blade (serial) arrangement adding area with tiny overlap.

## A4. Blade-glass interaction: attack angle, contact pressure, reversal, chatter (constraints on kinematics)

### A4.1 Zhao, Yabuno, Kamiya (2022) - attack angle and blade jumping  [OA copy]
- Citation: Zhao, Z., Yabuno, H., Kamiya, K., "Dynamic analysis of a wiper blade in consideration of attack angle and clarification of the jumping phenomenon," Applied Sciences 12(9), 4112, 2022. https://doi.org/10.3390/app12094112 (Univ. of Tsukuba + MITSUBA)
- Method (FACT): two-link model of the rubber element with stick-slip friction (set-valued static friction, velocity-weakening kinetic friction); experiment with a blade segment on a moving glass plate at attack angles 0, 10, 18 deg (spring 1.43 N/mm).
- Results (FACT): curved windshields create an oblique attack angle; at **0 and 10 deg no jump**, at **18 deg the blade jumps off the glass** (chatter, incomplete wipe); simulations at 5 and 10 deg show the normal force starting to change sign as the angle grows; at reversal no jump occurs when both link angles pass through zero together.
- USE: an experimental bound: staying at or below about 10 deg of attack angle avoided jumping in their rig; 18 deg did not. Any large-sweep or translating design must check attack angle over the whole pattern on the real glass surface.

### A4.2 Lee & Kim (2020) - blade cross-section and wiping (lip) angle  [abstract only]
- Citation: Lee, C.-E., Kim, H.-K., "Analysis of the cross-sectional shape and wiping angle of a wiper blade," SAE Int. J. Passenger Cars - Mech. Syst. 13(2), 2020, paper 05-13-02-0014. https://saemobilus.sae.org/articles/analysis-cross-sectional-shape-wiping-angle-a-wiper-blade-05-13-02-0014
- Results (FACT, abstract): 3-D nonlinear FEM with measured rubber properties; aged rubber shows a wiping (lip lay-over) angle different by more than 30 deg and contact force distribution different by more than 1.5x compared with new rubber; DOE/response-surface on section geometry.
- USE: the rubber lip lay-over angle (not the same thing as arm attack angle) is very sensitive to rubber condition; margins on attack angle should be conservative.

### A4.3 IMechE Part D paper (2013) - contact force distribution of a blade system  [abstract only; authors not verified]
- Citation: "Investigation of the contact force distribution and dynamic behaviour of an automobile windshield wiper blade system," Proc. IMechE Part D: J. Automobile Engineering, 2013. https://doi.org/10.1177/0954407012474136
- Result (FACT, abstract): contact force distribution is sensitive to the primary beam curvature, yoke rotation angle and steel-beam thickness.

### A4.4 SAE papers on flat-blade pressure on curved glass and system dynamics  [abstracts only]
- "Applications of neural networks to metallic flexor geometry optimization of flat wipers," SAE Int. J. (15-17-01-0002), 2023: Winkler/Euler-Bernoulli beam model of a flat-blade flexor pressed on windshield surfaces "at various wiping angles", ANN surrogate for contact-pressure distribution. https://saemobilus.sae.org/articles/applications-neural-networks-metallic-flexor-geometry-optimization-flat-wipers-15-17-01-0002
- "Quantitative multi-physics tools for automotive wiper design," SAE 2023-01-0602: FE contact, mass-spring-damper blade dynamics, hydrodynamic film thickness after the wipe, bifurcation analysis of friction-induced vibration. https://saemobilus.sae.org/papers/quantitative-multi-physics-tools-automotive-wiper-design-2023-01-0602
- "Study on basic principles of operation noise of wiper system on vehicle," SAE 2019-01-1421 (Kong, Lee, Park; Hyundai): quantitative criteria for wiper noises. https://saemobilus.sae.org/articles/study-basic-principles-operation-noise-wiper-system-vehicle-2019-01-1421
- "A development of the prediction and optimization tool for wiper high speed performance," SAE 2019-01-1417 (DFSS sensitivity of high-speed wiping). 
- "Application of electromagnets in windshield wipers," SAE 2021-26-0510: notes the coil-spring arm cannot keep constant pressure "during the complete range of motion along varying curvature of windshield" nor adapt to vehicle speed.
- Okura, S., Sekiguchi, T., Oya, T., "Dynamic analysis of blade reversal behavior in a windshield wiper system," SAE Trans. 109 (2000), paper 2000-01-0127; Grenouillat, R., Leblanc, C., "Simulation of chatter vibrations for wiper systems," SAE 2002-01-1239; Lancioni, G., Lenci, S., Galvanetto, U., "Dynamics of windscreen wiper blades: squeal noise, reversal noise and chattering," Int. J. Non-Linear Mechanics 80 (2016) 132-143 (all cited in A4.1; not read in full).

## A5. Regulatory-zone evaluation methods

### A5.1 Joshi et al. (2024) - physical construction of vision zones  [abstract only]
- Citation: Joshi, A., Patil, A., Doshi, A., Nikam, S., Belavadi Venkataramaiah, S., "Physical testing methodology and evaluating windscreen wiping with respect to vision zones for vehicle category other than M1," SAE Technical Paper 2024-26-0366 (ARAI), 2024. https://saemobilus.sae.org/papers/physical-testing-methodology-evaluating-windscreen-wiping-respect-vision-zones-vehicle-category-m1-2024-26-0366
- Content (FACT, abstract): OEMs normally evaluate vision zones per IS 15802:2008 by virtual simulation; the paper builds the zones on a real vehicle with a 3-D H-point machine and a laser theodolite projecting the horizontal/vertical angles from a pivot point, then compares with the wiped trace.
- USE: confirms CAD/virtual evaluation is the norm and describes how the zones are physically projected - useful if the design is ever checked on the car.

### A5.2 Stoyanov (2023) - covered-area table for single / tandem / opposed layouts  [OA copy]
- Citation: Stoyanov, Y., "Study on the kinematics of windshield wiper mechanisms of a car by using an engineering software," Journal of the Technical University - Sofia, Plovdiv branch, "Fundamental Sciences and Applications," Vol. 29, 2023 (online ISSN 2603-459X). https://e-university.tu-sofia.bg/e-publ/files/14997_documentYStoyanov1.pdf
- Method (FACT): planar kinematic synthesis in SAM; wiped areas measured in AutoCAD on a flat trapezoidal "standard" windscreen 1.5 x 1.3 x 0.8 m (area 1.12 m^2, perimeter 4.412 m); blade lengths 0.40-0.70 m; ten mechanism layouts (tandem, opposed, single, "complex and eccentric arc"). Area bookkeeping: area wiped by blade 1, by blade 2, overlap (wiped by both), total wiped, unwiped. Closed-form expressions for the two rocker angles of the serial tandem linkage.
- Results (FACT): total wiped area ranges 0.495-0.703 m^2, i.e. **44 % to 63 % of the glass**; best = a tandem layout (0.7026 m^2 = 62.7 %); overlap areas 0.027-0.142 m^2; blade operating angle "up to 88 deg" in common layouts. Also quotes (from a Lulea thesis) blade lengths 260-1000 mm, dry rubber/glass friction coefficient 0.8-2.5 and wet 0.6 down to 0.1, and that the lip should trail at about 45 deg to the glass.
- USE: the only open paper found that tabulates % of whole glass for several conventional layouts on one common glass. Benchmark: conventional layouts with 0.4-0.7 m blades give 44-63 % of a 1.12 m^2 flat glass. Also a template for the bookkeeping (A1, A2, overlap, union).

## A6. Pantograph / parallel-motion arms

- SAE J903 definitions (file 04): "pantograph" = dual-link arm keeping the blade essentially parallel to its mid-stroke attitude; "articulate" = dual-link arm that swivels the blade near the outer end of the stroke to enlarge the pattern.
- Antonescu et al. 2015 (A2.1), scheme 6: bus wiper as articulated parallelogram; blade vertical throughout, wiping a band whose height equals the blade length and whose upper/lower edges are circular arcs.
- Manufacturer data (FACT, catalogue): Speich "Pantograph and pendulum wiper choice" lists wiping angles of **30 to 110 deg in 5 deg steps** for its pantograph/pendulum drives (https://speich.com/wp-content/uploads/2026/08/Pant-e-Pend-Wipers-Choice_EN.pdf; seen as search excerpt only, download failed).
- No peer-reviewed kinematic optimisation of an automotive pantograph wiper was found (see Part F). INFERENCE: a parallelogram arm of crank length r sweeping angle theta with a blade of length L held at fixed orientation wipes approximately L x (chord normal to the blade) = L x 2 r sin(theta/2) when the blade is perpendicular to the chord; unlike a radial arm the whole blade length moves at the same speed, so the wiped band has full width L from heel to tip and no "dead" inner radius.

## A7. Tandem overlap, sequencing and collision

- No academic paper dedicated to collision avoidance between tandem blades was found (Part F). What the sources say:
  - Wexco design guide (D1): after laying out the pattern "make sure in multiple arm systems that there cannot be any collisions between adjacent wiper blades", and add 5 % of the nominal sweep angle on each side for growth.
  - Alexandru 2009 (A1.2) implements an explicit non-interference constraint (blade tip vs glass edge) as a signed-distance inequality inside the optimiser - the same construct works for blade-blade clearance.
  - Stoyanov 2023 (A5.2) reports overlap areas of 0.027-0.142 m^2 on a 1.12 m^2 glass (2-13 % of the glass) for tandem layouts.
  - US 9,561,780 "Vehicle window wiper assembly with curvilinear guide rail" (search excerpt only): in tandem systems the distance from the passenger-side pivot to the side of the windscreen at park limits the passenger blade length; opposed or n-bar mechanisms are used to recover coverage at the cost of complexity and weight.
  - Supplier note (chinawipers.com blog; search excerpt only, page not reachable): tandem systems typically reach about 80-90 % of EU area B, opposed systems reach 90 % more easily but need arms about twice as long.
- INFERENCE: in a one-motor system both blades are rigidly phase-locked by the linkage, so "never collide" is a purely geometric condition on the two swept regions *as functions of the common crank angle*: the blades may share glass area (overlap) as long as they are never at the same place at the same crank angle. The check is the minimum distance between the two blade segments over one crank revolution (plus tolerance for sweep growth and linkage play).

## A8. Aerodynamic lift (windlift)

### A8.1 Cadirci, Ak, Selenbas, Gunes (2017)  [OA copy]
- Citation: "Improving aerodynamic performance for a reliable wiper system," Int. J. Automotive Engineering and Technologies 6(1), 30-40, 2017. https://dergipark.org.tr/download/article-file/296752
- FACT: CFD of a simplified windshield + blade at various blade angles; lift peaks at critical blade angles (around 30-40 deg from park); spoiler geometry changes can convert lift into pressing force at 40 deg. Literature summary in the paper: current blades work to about 160 km/h, lift becomes pronounced at 240 km/h; Jallet et al.: 4 N lift at 144 km/h for a conventional blade and 4.4 N pressing force with a spoiler; **Billot et al. (SAE 2001-01-1043): at 160 km/h 9.8 N lift for a conventional blade without spoiler, 7.4 N with spoiler, 4.9 N for a flat blade**; Yang et al.: worst lift at blade angles 30-45 deg (driver side) and 30 deg (passenger side).
### A8.2 Cadirci, Ak, Selenbas, Gunes (2016)  [OA copy]
- Citation: "Geometric modifications to minimize lift acting on a simplified front windshield wiper blade," J. of Thermal Science and Technology (Isi Bilimi ve Teknigi Dergisi) 36(2), 103-109, 2016. https://dergipark.org.tr/en/download/article-file/400687
- FACT: CFD at 240 km/h; geometric modifications to reduce lift.
### A8.3 Other (not read in full)
- Billot, P., Jallet, S., Marmonier, F., "Simulation of aerodynamic uplift consequences on pressure repartition - application on an innovative wiper blade design," SAE 2001-01-1043. https://saemobilus.sae.org/papers/simulation-aerodynamic-uplift-consequences-pressure-repartition-application-innovative-wiper-blade-design-2001-01-1043
- Clarke, J.S., Lumley, R.R., "Problems associated with windscreen wiping," 1960 (classic; recommends an aerofoil on the blade; wiping quality falls with speed up to 140 km/h).
- Gaylard et al.; Jilesen, Gaylard, Linden, "Numerical investigation of wiper drawback," SAE 2019-01-0640.
- USE: lift of order 5-10 N at 160 km/h is comparable with the whole arm tip force of a 650 mm blade (about 8-10 N, see D1). The worst blade orientation is 30-45 deg up from park, where the blade is most nearly broadside to the flow up the glass. A design in which a long blade stands perpendicular to the airflow for much of the stroke (vertical pantograph or translating blade) is the aerodynamically harshest case; regulations test this (file 04: 80 % of vmax, capped at 160 km/h).

## A9. Other items located but not read (for completeness)
- Chen, S., Chen, G., Guo, Y., Wang, D., "Recent patents on windshield wiper device," Recent Patents on Mechanical Engineering 7(3), 205-211, 2014. https://www.eurekaselect.com/article/62239 (review of patented wiper structures).
- Copilusi, C., Veliscu, V., "An approach regarding windshield wiper mechanism design," Applied Mechanics and Materials 822, 112-117, 2016. https://www.researchgate.net/publication/290510297
- Miklos, I.Z., Alic, C.I., Miklos, C.C., "Windshield wiper mechanism dynamic simulation in automotives," Annals of Faculty Engineering Hunedoara - Int. J. of Engineering XI(4), 2013.
- Sharveswaran, A., Nirmal, U., "Research development on wiper mechanism in automotive application: a critical review," Current Journal of Applied Science and Technology 39(35), 133-161, 2020.
- Fagervall, M., Nyman, M., "Optimal windshield cleaning performance," Master's thesis 2000:049, Lulea University of Technology (ISSN 1402-1617) - cited by A5.2 for blade/friction data; not found online.
- Zvozil, B.O., thesis on kinematic quantities and structural analysis of a wiper mechanism after blockage, Brno University of Technology, 2018.
- Pantano, A., Minore, G., Carollo, G., "Design of a wiper as compliant mechanisms with a monolithic layout," SAE Int. J. (06-13-03-0014), 2020 (blade frame, not the drive linkage).
- Williams, R.L. II, "Synthesis and design of the RSSR spatial mechanism for function generation," MS thesis, Virginia Tech, 1985, https://vtechworks.lib.vt.edu/bitstream/handle/10919/41573/LD5655.V855_1985.W544.pdf ; Chyi, D.P., "The analysis of R-S-S-R spatial four-bar mechanism," MS thesis, Univ. of Missouri-Rolla, 1969, https://scholarsmine.mst.edu/masters_theses/5380/ (general RSSR theory used by every wiper linkage; not wiper-specific).
- Lubricants 13(7), 296 (2025), "A study on an experimental system of wiper-windshield friction vibration and noise," https://www.mdpi.com/2075-4442/13/7/296 ; Bodai, G., Goda, T.J., "Sliding friction of wiper blade: measurement, FE modeling and mixed friction simulation," Tribology International 70, 63-74, 2014; Min, D. et al., "Experimental investigation of vehicle wiper blade's squeal noise generation due to windscreen waviness," Tribology International 80, 191-197, 2014.

Count: 30+ distinct items in Part A, of which 14 were read in full text (A1.2, A1.3, A1.5, A1.7, A1.8 (relevant chapters), A2.1, A2.2, A2.3, A3.3, A4.1, A5.2, A8.1, A8.2 (part), Alexandru 2006 TMT), the rest from abstracts or excerpts as marked.

---

# Part B - Mathematics: swept area of a moving segment, and what a 1-DOF linkage can do

## B1. Area swept by a moving line segment (sourced)

Source: Foote, R.L., "Geometry of the Prytz planimeter," Reports on Mathematical Physics 42 (1998) 249-271, arXiv:math/9808070, section 1 (https://arxiv.org/abs/math/9808070); the same statement is called the "Moving Segment Theorem" in Bogfjellmo, Curry, Vega-Molino, "The Prytz connections," arXiv:2309.02174 (2023), and in Foote & Sandifer, "Area without integration: make your own planimeter" (MAA, Hands on History).

FACT (Foote, sec. 1). Let the segment have endpoints p and q, length l (which may vary), midpoint m = (p+q)/2 and unit normal N. For an infinitesimal motion the signed area swept is

    dA = l N . dm = (1/2) l N . (dp + dq)          (1)
    dA = l dsigma + (1/2) l^2 dtheta,   dsigma = N . dp          (2)

where theta is the inclination of the segment and dsigma is the normal displacement of endpoint p. Foote notes: pure translation gives a parallelogram; motion along the segment sweeps nothing; **rotation about the midpoint sweeps zero net (signed) area** because the two halves cancel; (1) is the planar form of Guldin's (Pappus) formula. If both endpoints trace closed curves the total signed area is A_q - A_p (the difference of the areas enclosed by the two endpoint curves).

Consequences used in wiper work (INFERENCE, elementary):
- "Area = length x perpendicular travel" is exact for the *signed* area if "travel" means the normal displacement of the blade midpoint: A = integral of L v_n dt with v_n the midpoint velocity component normal to the blade.
- Pure rotation about a pivot on the blade line: midpoint radius R_m, sweep theta: A = L R_m theta = (theta/2)(R_o^2 - R_i^2) - the annular sector of every conventional wiper.
- General planar motion: A_signed = L x (net normal travel of the midpoint). The **wiped (union) area** is at most the integral of L |v_n| dt and is smaller wherever the blade re-covers glass it has already wiped in the same stroke or where the blade slides along its own length. So coverage per stroke is maximised by motions in which (a) the midpoint always moves normal to the blade (no lengthwise sliding, which wipes nothing and smears) and (b) no area is covered twice.
- Because the drive is a continuously rotating crank, the blade motion over one cycle is a *closed curve in the space of planar positions*. For an ordinary rocker arm the return stroke retraces the forward stroke (signed area of the cycle is zero, union = one stroke). A coupler-driven or geared blade need not retrace: the forward and return strokes may cover different bands, so the union per cycle can exceed the union per stroke. The regulations assess the area wiped in normal operation over the cycle (EU "wiper field"), not per stroke; NHTSA interpretation letters (seen only as search-result summaries; nhtsa.gov was not reachable to verify wording) are reported to say that FMVSS 104 does not specify the number of wipers and does not specify whether the area must be cleared on one or both strokes.

## B2. Related classical results (sourced) and what they do or do not tell us

- **Holditch's theorem (1858)**: a chord of fixed length slides with both ends on a closed convex curve; a point dividing it into p and q traces a curve, and the area between the two curves is pi p q, independent of the outer curve (https://en.wikipedia.org/wiki/Holditch%27s_theorem; https://mathworld.wolfram.com/HolditchsTheorem.html). Relevance: an exact, shape-independent area statement for a segment guided by its two end points, and a corollary of (1) (the ring between the outline and the midpoint path always has area pi L^2/4 for a chord of length L). It is not a coverage bound; it is listed because it is the classical "moving chord" area theorem.
- **Kakeya needle problem**: least area in which a unit segment can be turned through 180 deg. Convex case: the equilateral triangle of unit height, area 1/sqrt(3) = 0.577 (Pal, 1921); without convexity the area can be made arbitrarily small (Besicovitch, 1928) (https://mathworld.wolfram.com/KakeyaNeedleProblem.html; https://en.wikipedia.org/wiki/Kakeya_set). Relevance: it is the *opposite* extremal problem, but it makes the key point rigorous - **rotation angle does not determine swept area**. A needle can be reversed while sweeping almost nothing (by rotating about points near itself and sliding lengthwise), or, conversely, a wiper gains most area from normal translation of its midpoint, not from angle. Sweep angle is therefore a poor proxy objective; area must be computed.
- **Moving-sofa / reachability, covering by a moving segment, lawn-mowing problem**: I found no result that bounds the area a *fixed-length* segment can cover inside a given convex region in one stroke. The trivial bounds are what matter: union <= area of the region; union per stroke <= L x (midpoint normal travel). If the region's width measured along the blade direction exceeds L somewhere, a single non-retracing pass cannot cover it and a second band (second blade, or a different return stroke, or radial extension) is needed. This is INFERENCE; no citation.
- **Edge margin bound (INFERENCE)**: if the blade must stay a distance d inside the glass edge everywhere, the best possible coverage is about 1 - d P / A for a glass of area A and perimeter P. For Stoyanov's reference glass (A = 1.12 m^2, P = 4.412 m) and d = 25 mm this is about 90 % of the glass. The regulatory zones are themselves defined 25 mm inside the edge, so 100 % of the *zones* is geometrically possible.

## B3. What a single-DOF linkage can in principle do (sourced)

- **Coupler curves**: a point on the coupler of a four-bar traces an algebraic curve of degree six (the "tricircular sextic"), shown by Samuel Roberts in 1876; each coupler curve is generated by three different four-bars, the **Roberts-Chebyshev cognates** (METU OCW mechanism notes, sec. 7.5: https://ocw.metu.edu.tr/pluginfile.php/6467/mod_resource/content/6/ch7/7-5.htm; Hartenberg & Denavit, "Kinematic Synthesis of Linkages," McGraw-Hill 1964, free at Cornell KMODDL). Relevance: cognates give alternative packaging for the same blade-carrier path - e.g. a cognate may put the fixed pivots below the cowl.
- **Straight-line linkages**: exact - Peaucellier-Lipkin (1864, 8 bars) and Hart's inversor (1874, 6 bars); approximate four-bars - Watt, Roberts, Chebyshev, and the **Hoecken** linkage (1926; crank 1, ground 2, coupler and rocker 2.5, coupler point at twice the coupler length; near-straight, near-constant-velocity segment over about half a crank turn; cognate of the Chebyshev lambda mechanism) (https://en.wikipedia.org/wiki/Hoecken_linkage; METU notes above). The Scott Russell linkage is an exact straight line using one slider. Relevance: a Hoecken/Chebyshev-lambda four-bar turns continuous crank rotation directly into a long nearly straight, nearly uniform-speed stroke followed by a quick curved return - a candidate generator for a translating (pantograph-carried) blade without a reversing motor.
- **Kempe's universality theorem**: any bounded piece of a plane algebraic curve can be traced by a joint of some planar linkage. Kempe's 1876 argument was incomplete; rigorous versions are due to Kapovich & Millson (Topology 41 (2002) 1051-1107) and others; elementary proof: Power, "Elementary proofs of Kempe universality," arXiv:1511.09002; generalisations: Abbott, MS thesis, MIT 2008 (https://en.wikipedia.org/wiki/Kempe%27s_universality_theorem).
- **Kempe-type theorem for rigid-body motions**: Gallet, Koutschan, Li, Regensburger, Schicho, Villamizar, "Planar linkages following a prescribed motion," Mathematics of Computation 86 (2017) 473-506, arXiv:1502.05623 (https://arxiv.org/abs/1502.05623). FACT: any bounded rational planar *motion* (position and orientation of a body as rational functions of one parameter) can be realised by a planar linkage with revolute joints via factorisation of "motion polynomials"; for a rational curve with denominator degree d their algorithm gives 3d+2 links and (9/2)d+1 joints.
- What this means (INFERENCE): mathematically there is **no kinematic upper bound short of the geometric one**. A 1-DOF planar linkage driven by a rotating crank can, in principle, carry a blade through essentially any prescribed smooth planar motion, including ones that wipe arbitrarily close to 100 % of the admissible glass. The real limits are engineering ones: number of links/joints (each adds backlash, flex and cost), transmission angles, attack-angle and pressure distribution on curved glass, tip speed and inertia at 45+ cycles/min, aerodynamics, park position, and blade-blade timing. Practical "universal" 1-DOF function generators are cams and gears (non-circular or eccentric), which is why production extended-reach wipers use a cam or a planetary/eccentric gear rather than many bars.

---

# Part C - Reported coverage figures

| System | Figure | What it is a % of | Source / reliability |
|---|---|---|---|
| Mercedes-Benz W124/W201 eccentric-sweep single arm | **86 %** | "of the windshield" | Enthusiast/trade articles (junkyardmob.com, spannerhead.com comment citing the press launch, 500Eboard). No primary Daimler document found. Single-source-type claim repeated widely. |
| Conventional layouts (single, tandem, opposed), blades 0.4-0.7 m on a 1.12 m^2 flat trapezoid | **44-63 %** (best tandem 62.7 %) | whole glass | Stoyanov 2023 (A5.2), computed. |
| Coupler-mounted single 700 mm blade on an L7e microcar | **63 %** | whole windscreen (image processing) | Karakus & Tanik 2018 (A2.3), measured. |
| Single non-central blade 0.46 m, then with 0.33 m secondary blade | 35.6 % -> **62.5 %** | whole glass 0.753 m^2 | Jain 2014 (A3.3), CATIA. |
| "Conventional wipers" on a heavy truck | "up to 40 percent of the target area" **unwiped** | target area | SAE 2026-99-1909 abstract (A2.5). |
| Tandem vs opposed, EU area B | tandem about 80-90 %, opposed about 90 % | EU vision area B | Supplier blog (search excerpt only). |
| Legal minima | 99/94/80 % (US C/B/A); 98/80 % (EU/JP/CN A/B) | regulatory zones | File 04. |
| Typical wipe angle | 80-85 deg (Chen 2023 CDLS); "about 90 deg" (EP 1803618 B1, search excerpt); "about 67 deg" (Jain 2014, unsourced); up to 88 deg (Stoyanov 2023) | - | as cited |

Notes
- No source was found giving % of whole DLO for a named current production car, nor any claim of "largest wiped area" other than the Mercedes 86 % figure. Manufacturers report compliance against regulatory zones, not % of glass.
- The junkyardmob article's remark that 86 % is "6 % more than required by NHTSA" compares unlike quantities (80 % is a share of Area A, not of the windshield).
- INFERENCE: the literature suggests conventional two-blade tandem systems wipe roughly 55-65 % of the total glass, the best production single-arm with radial extension reached the mid-80s, and the geometric ceiling with a 25 mm edge margin is about 90 %. A realistic "highest possible coverage" target is therefore the high 80s % of DLO, i.e. matching or slightly beating the Mercedes figure, while keeping 100 % of the regulatory zones.

---

# Part D - Engineering constraints reported in the literature

## D1. Arm force and blade loading
- Wexco Industries wiper catalogue / design guide (heavy-duty OEM supplier; https://www.marine-j.com/pdf/wexco.pdf, pp. 3-5). FACT: recommended arm tip force per metre of blade: **flat glass 10-15 N/m; curved glass, on-road 13-16 N/m; "Never exceed 18 Newtons per meter"**. Too much force lays the rubber over (smear, permanent set); too little leaves missed areas and lift-off at speed.
- A double-drive wiper catalogue (search excerpt only): maximum arm/blade combinations "based upon 1.5 oz. of pressure per inch of blade length (0.17 N/cm)" = 17 N/m.
- Aftermarket rule of thumb: about 1 oz per inch of blade (= 10.9 N/m) (retailer guides, unsourced).
- GM service data (workshop-manuals.com excerpt): arm tip force 8.1-9.5 N driver side, 5.8-7.0 N passenger side (2004 GMC Sierra; similar driver value for 2010 Chevrolet HHR).
- INFERENCE for our blades at 13-16 N/m: 650 mm -> 8.5-10.4 N; 450 mm -> 5.9-7.2 N (consistent with the GM figures).
- Friction: dry rubber/glass coefficient 0.8-2.5, wet 0.6 down to 0.1 (Stoyanov 2023 quoting the Lulea thesis). Friction torque about the pivot is therefore of order mu x F x R_m per blade; the dry/"damp-dry" case sizes the motor (J903 defines "damp dry" as the highest-friction condition).
- Motor sizing rule (Wexco, FACT): motor torque (N m) = 5 x arm length (m) x arm tip force (N) x sin(wipe angle / 2), plus 10-15 % margin at low speed; valid for a linkage with symmetric force angles and planar within 10 deg.

## D2. Attack angle
- Definition: J903 (file 04, 2.2).
- EP 3 647 132 A1 (FACT): wiper blades only clean reliably within a narrow attack-angle range, "typically within a few degrees" of perpendicular to the glass; strongly curved windshields push the blade outside it, hence twisting/adaptive arms. https://data.epo.org/publication-server/rest/v1.0/publication-dates/20200506/patents/EP3647132NWA1/document.pdf
- Mercedes-Benz service information as reported in a trade article (FACT, https://automotivetechinfo.com/wp-content/uploads/2020/09/Stopping-Mercedes-Benz-Wiper-Streaking-and-Skipping.pdf): arm "angle of incidence" window about **3-4 deg for most models**, 2-6 deg or 3-7 deg on some; e.g. W212 driver arm **+3.0 to +7.0 deg at park and -1.2 to -5.2 deg at the reversing position**. A wrong angle stops the rubber lip from flipping at reversal, causing judder and skipping.
- Zhao et al. 2022 (A4.1): no blade jump at 0 and 10 deg, jump at 18 deg.
- Chang 2011 (A1.10): attack angle must stay "within an optimum range" through the wipe; computed alongside rise/fall and curvature.
- INFERENCE: design target: attack angle within about +/-5 to 7 deg over the pattern, with opposite small signs at the two reversal positions (blade leaning so the lip is pre-disposed to flip), and never beyond about 10 deg. On a doubly curved windshield this constrains how far a blade can be re-oriented or translated away from the surface region the pivot axis was set up for; a translating/pantograph blade needs its carrier axis to follow the changing glass normal.

## D3. Arm rise/fall and pivot axis orientation
- Wexco (FACT): on curved glass the arm rises and falls; arms work within **+/-10 deg** up/down (angle between arm head and spring retainer) and the **total change should be under 10 deg**; outside this, excessive forces and early arm failure. The orientation of the pivot shaft relative to the glass controls this.
- Chang 2011: pivot axes are located and oriented "for best wiper arm rise and fall so that optimum blade pressure can be distributed".
- Antonescu 2024: the two pivot axes in production cars are within about 5 deg of parallel.

## D4. Linkage: wipe angle, transmission angle, park
- Wipe angle of a simple crank-rocker drive (Wexco, FACT): wipe angle = 2 asin(crank radius / pivot-lever radius); park occurs when crank and connecting link are in line (two possible park positions); motor placed so force angles at the two reversals are balanced.
- Transmission angle: Chen et al. 2023 constrain it to **42-138 deg**; Karakus & Tanik use gamma_min = 60 deg and note that lowering gamma_min increases swept area but degrades force transmission; the usual textbook guideline is a minimum transmission angle of about 40 deg or more (the review both papers cite is Balli & Chand, "Transmission angle in mechanisms," Mech. Mach. Theory 37 (2002) 175-195; not read here).
- INFERENCE from the Brodell-Soni relations quoted in A2.3: a real solution requires (1 - cos theta) <= 2 cos^2(gamma_min), i.e. **theta <= 180 deg - 2 gamma_min** for a unit-time-ratio crank-rocker. With gamma_min = 40 deg the rocker swing must stay below 100 deg (practically 80-90 deg); 113 deg (Antonescu's 50/60 mm levers) implies gamma_min of about 33 deg; Alexandru's optimised 136.8 deg implies about 22 deg. This is why production wipe angles cluster at 80-90 deg per four-bar stage and why sweeps of 110-180 deg (single-arm systems) use a second amplifying loop, gears, or rack-and-pinion.
- Sweep growth: allow +5 % of the nominal sweep angle at each end for wear/tolerance (Wexco, FACT); J903 requires the pattern to be evaluated including wet/high-speed growth, and names "oversweeping" as a defect.
- Manufacturer wipe-angle ranges: 30-110 deg for pantograph/pendulum drives (Speich, excerpt); 80-85 deg (Chen 2023); about 90 deg typical (EP 1803618 B1, excerpt).

## D5. Frequency, speed and inertia
- Legal: at least 45 cycles/min on high; low at least 20 (US) or 10-55 (EU/JP), at least 15 below high (file 04). Models in the literature run the crank at 60-65 rpm (Alexandru 2009; Buta 2015).
- INFERENCE (my arithmetic, harmonic motion): at 45 cycles/min a stroke lasts 0.667 s; peak angular speed = (theta/2) x 2 pi x 0.75 = 3.5 rad/s for theta = 85 deg; with a 0.9 m tip radius the peak tip speed is about 3.1 m/s (4.5 m/s at 65 cycles/min). A blade translating 1.3 m across the screen needs a mean 1.95 m/s and a peak of about 3.1 m/s at 45 cycles/min - similar to today's tip speed, but applied to the *whole* blade, so friction power and reversal inertia are roughly doubled relative to a rotating blade whose heel moves slowly.
- No published explicit "maximum tip speed" limit was found.

## D6. Blade length and curvature
- Blade lengths in production: 260-1000 mm (Stoyanov quoting Lulea thesis); 225-700 mm for cars/light commercial (retail catalogues).
- Flat (beam) blade pressure distribution depends on flexor curvature vs glass curvature at each "wiping angle" (SAE 15-17-01-0002); contact distribution sensitive to beam curvature (IMechE 2013 paper); Chang 2011 computes the glass curvature along the blade throughout the wipe. No general formula "max blade length vs glass radius" was found; it is handled blade-by-blade with FE/Winkler models.
- INFERENCE: a blade pre-curved for the stock positions will see different glass curvature if its orientation on the glass is changed substantially (e.g. kept vertical by a pantograph); beam blades tolerate a range, but end lift-off or centre lift-off is the failure mode to check.

## D7. Reversal behaviour, chatter, noise
- Lip flip-over at reversal is required for clean wiping (J903 "flip over"); wrong attack angle prevents it (Mercedes article). Reversal noise and chatter studies: Okura et al. SAE 2000-01-0127; Grenouillat & Leblanc SAE 2002-01-1239; Lancioni et al. 2016; Zhao et al. 2022; Chen et al. 2023 minimise peak angular acceleration as a noise proxy.
- "Harmonic wiping motion" is a stated linkage design goal (Chang 2011): smooth sinusoid-like angle vs crank angle, equal forward/return times (unit time ratio; Brodell & Soni).

## D8. Aerodynamics
- See A8: lift of roughly 5-10 N per blade at 160 km/h for conventional blades; worst at 30-45 deg blade angle; regulations require full contact in the driver zone at 80 % vmax (max 160 km/h; Japan caps at 120 km/h).

---

# Part E - SYNTHESIS: what the literature implies for a maximum-coverage design

Everything in this part is my inference from the sources above.

1. **Define the objective as area, not angle.** Sources that optimise wipe angle (A1.2, A1.3) or acceleration (A1.5) are optimising proxies. The moving-segment formula (B1) and the Kakeya discussion (B2) show angle and area are only loosely related. The right objective is the union of the blade positions on the developed glass (as in J903's unwrapped view, and as Kratz et al. 2014 do), with penalties/constraints for the items below. Report three numbers: % of DLO, % of each US zone (A/B/C), % of each EU zone (A/B).

2. **Where conventional systems lose area.** A rotating blade wipes an annular sector: it misses (i) the upper corners beyond the tip arc, (ii) the region inside the heel arc near the pivots, (iii) the "M"/widow's-peak region between the two sectors, and (iv) edge margins. Benchmarks: about 55-65 % of the whole glass for conventional layouts (Stoyanov; Karakus), versus about 86 % claimed for the one production system that added a phase-locked radial extension (Mercedes), versus a ceiling near 90 % with a 25 mm margin.

3. **The levers, in order of leverage** (from B1: area = L x normal travel of the blade midpoint):
   - *Use the full blade length at full speed*: make the heel move as far as the tip (parallel/pantograph or translating carrier) instead of pivoting about a point near the heel. For fixed L this is the largest single gain and removes the dead inner radius.
   - *Make the tip follow the glass outline*: radius as a function of angle via cam, eccentric/planetary gear, or coupler-point guidance (A2.1 scheme 5, A2.2, A2.4, Mercedes). Gains the upper corners.
   - *Let the blade orientation change relative to the arm* near stroke ends (J903 "articulate"; antiparallelogram scheme A2.1-4): squares off the sector's ends against the A-pillars.
   - *Add a second band rather than more angle*: two blades covering complementary bands with small overlap (A3.3, A5.2), or a non-retracing cycle in which the return stroke covers a different band (B1).
   - *Blade length and blade-to-arm offset angle* (Kratz et al.): with stock 650 + 450 mm blades fixed, only the offset angles and arm lengths remain.

4. **One motor, one direction is not a real kinematic restriction** (B3): any rational planar motion is realisable; in practice prefer few links plus one cam or gear pair. The Hoecken/Chebyshev-lambda family gives long near-straight strokes from a rotating crank; crank-rockers give up to about 90 deg per stage at a 40-45 deg transmission-angle floor (D4); larger angles need a second stage, gears, or rack-and-pinion.

5. **Constraints that will actually bind**:
   - attack angle within a few degrees (design to about +/-5-7 deg, never beyond about 10 deg) and arm rise/fall within +/-10 deg (D2, D3) on the real curved glass - this is the main obstacle to parallel/translating blades on a strongly curved, raked sedan windshield and must be evaluated on the 3-D surface, not on a flat developed view;
   - transmission angle at least 40 deg in every loop (D4);
   - no blade-blade or blade-frame contact at any crank angle, with +5 % sweep growth and wet/high-speed growth (A7, D4);
   - park: both blades at or below the lower DLO edge/outside EU area B, reached at a crank dead-centre so the mechanism self-locates (D4); EU rules require return to rest and lifting-off access;
   - frequency at least 45 cycles/min with acceptable peak accelerations (D5) - any design that moves the whole blade fast (translation) roughly doubles friction power and inertia;
   - arm force 13-16 N/m (max 18 N/m) maintained across the pattern (D1), and windlift margin at 160 km/h, worst when the blade is broadside to the upward flow (A8).

6. **Regulatory compliance is easy; glass coverage is the hard part.** The US 99 % zone and the EU 98 % zone are small driver-ahead windows; any design that wipes the driver's half fully passes them. The wide zones (US A: 80 %, EU B: 80 %) are met by ordinary tandem systems. A maximum-coverage design should therefore be scored mainly on % of DLO while *verifying* the zones, and must not trade away the driver-side lower-left corner (inside US Area A/B) for passenger-side upper-corner gains.

7. **Suggested evaluation recipe from the literature**: (a) RSSR spatial model or planar model with axis tilt (A1.3, A1.6, A1.10); (b) union-of-swept-quads area on the glass surface or its development (J903 5.1; A5.2 bookkeeping A1/A2/overlap/union); (c) per-crank-angle checks: blade-blade distance, blade-to-edge distance, attack angle, arm rise/fall, transmission angles; (d) motion quality: unit time ratio, peak angular acceleration (A1.5); (e) loads: friction mu up to about 1 (wet) and 2.5 (dry), arm force 13-16 N/m, Wexco torque rule as a first check.

---

# Part F - Search log and gaps

Open-access copies saved in `assets/papers/` (about 34 MB): Alexandru2006_TMT_design_algorithm_wiper.pdf; Alexandru2009_functional_optimization_wiper_MBS_BulTransilvania.pdf; Alexandru2018_TMT_complex_wiper_planar_motion.pdf; Antonescu2015_main_types_wiper_mechanisms.pdf; Antonescu2024_two_parallel_rocker_blades_IOP.pdf (CC BY 3.0); Buta2015_optimal_kinematic_design_wiper_BulTransilvania.pdf; Cadirci2016_JThermalSci_wiper_lift_geometry.pdf; Cadirci2017_IJAET_wiper_aero_lift.pdf; ChenHongLinWang2023_DE_wiper_linkage_ApplSci.pdf (CC BY); Dooner2016_PhD_Warwick_wiper.pdf (repository copy, author copyright); Jain2014_IJSRD_monoblade_secondary_wiper.pdf; KarakusTanik2018_compliant_wiper_MechSci.pdf (CC BY 4.0); Stoyanov2023_TUSofia_wiper_kinematics_area_table.pdf; Zhao2022_wiper_blade_attack_angle_ApplSci.pdf (CC BY). Paywalled SAE papers and standards were not downloaded.

Searched (web search + Firecrawl; Nov-Dec 2026): wiper linkage kinematic analysis/synthesis/optimisation; genetic algorithm / differential evolution wiper; wiped/swept area maximisation; RSSR spatial wiper linkage; pantograph wiper kinematics; telescopic/variable-length/extending arm; monoblade/eccentric single arm (Mercedes W124); tandem collision/overlap; attack angle on curved glass; contact pressure; reversal/chatter; aerodynamic lift; SAE Mobilus "wipers and washers" topic listing; WPI MQP wiper reports; IJERT/IJSRD/IRJET wiper mechanism papers; production-car coverage percentages; moving-segment area theorem; Holditch; Kakeya; Kempe universality; straight-line linkages and cognates.

Not found / not accessible
- Full texts of SAE papers (paywalled): 2014-36-0264 (the key wiped-area optimisation paper), 710255, 2011-01-0239, 2019-28-2407, 2026-99-1909, 2001-01-1043. Only abstracts used.
- No Mechanism and Machine Theory, ASME JMD/JMR or IFToMM World Congress paper specifically on *wiped-area maximisation* of car wipers was found; the nearest are the Brasov/Bucharest group papers and Mechanical Sciences 2018. (Search engines returned nothing for several long quoted queries; this is absence of evidence, not proof.)
- No peer-reviewed kinematic analysis of the Mercedes eccentric-sweep hub, and no primary source for its 86 % figure.
- No academic paper on tandem blade collision avoidance/sequencing, on automotive pantograph wiper optimisation, on an explicit maximum tip speed, or on a closed-form blade-length-vs-curvature limit.
- No WPI MQP or MIT thesis specifically on wiper coverage was found (WPI search returned unrelated MQPs; one WPI record, digital.wpi.edu/show/wp988m42x, returned no readable content).
- IJERT/IRJET searches returned rain-sensing/automatic-wiper electronics papers rather than kinematics; the one relevant Indian-journal kinematics/area paper found is Jain 2014 (IJSRD).
- Lulea thesis 2000:049 (Fagervall & Nyman) and the PMU capstone report could not be retrieved (not found / HTTP 403).
- Hosts that could not be reached from this session: persweb.wabash.edu (Foote's planimeter pages; the arXiv paper was used instead), www.nhtsa.gov interpretation pages, chinawipers.com, web.archive.org, unece.org (Cloudflare), eur-lex.europa.eu direct download (HTTP 202). Statements that rest on search excerpts from these are marked "search excerpt only".
- One AI-assisted page summary (Firecrawl "query" on the long EUR-Lex R43 page) returned wrong V-point and angle values; it was discarded and replaced by the primary texts (Directive 78/318/EEC PDF and the R43 annex as reproduced in ADR 8/01). Lesson: values in file 04 come only from texts I parsed directly, except where marked.
