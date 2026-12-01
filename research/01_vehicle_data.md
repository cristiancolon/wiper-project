# 2016 Honda Civic LX sedan (10th gen, FC1/FC2, US, LHD) - windshield and stock wiper system research

Research date: 2026-12-01. Status: COMPLETE for this pass (gaps listed in section 7).

How to read this file
- **FACT** = read directly from the cited source (short quote / figure given).
- **INFERENCE / ESTIMATE** = my own reasoning or a measurement I took from an image. These are never mixed into the "fact" lines.
- Confidence labels: `verified-by-multiple`, `single-source`, `estimated-from-image`, `not-found`.
- Sign convention used for lateral positions: y = 0 on the vehicle centreline, "left" = driver side (LHD), "right" = passenger side.
- Section 8 (appendix, notes N1-N18) is the chronological research log with the verbatim quotes and URLs; sections 1-7 are the consolidated result and refer to it.
- Downloaded material is in `research/assets/` (my files only: top-level `ags_*`, `bparts_*`, `hpn_*`, and the sub-folders `blueprints/`, `civicx_pdf/`, `honda_press/`, `owners_manual_2016/`, `photos/`, `hocivic_9thgen_ref/`; the `papers/`, `patents/`, `supplier_docs/` folders were not created by this research task).

---

## 0. Summary table of every number

### 0.1 Vehicle (given in the brief - checked)
| Item | Value | Source | Confidence |
|---|---|---|---|
| Overall length | 182.3 in = 4630 mm | Honda press kit specs https://hondanews.com/en-US/releases/2016-honda-civic-sedan-specifications-features | verified-by-multiple (Honda + blueprint) |
| Overall width | 70.8 in = 1799 mm (blueprint prints 1798) | same | verified-by-multiple |
| Overall height | 55.7 in = 1416 mm | same | verified-by-multiple |
| Wheelbase | 106.3 in = 2700 mm | same | verified-by-multiple |
| Track front / rear | 60.9 / 61.5 in = 1547 / 1562 mm | same | single-source |
| Overhang front / rear | 35.2 / 40.7 in = 894 / 1034 mm | same | single-source |
| Forward visibility angle between A-pillar outer edges | 84.3 deg | Honda press kit (body) | single-source (Honda) |
| A-pillar section vs 9th gen | 18 mm (0.7 in) narrower | Honda press kit (body) | single-source (Honda) |

### 0.2 Wiper blades
| Item | Value | Source | Confidence |
|---|---|---|---|
| Driver blade length (OEM) | 650 mm (25.6 in; sold aftermarket as "26 in") | Honda catalogue "Blade, Windshield Wiper (650MM) (DRIVER SIDE)"; fit guides | verified-by-multiple |
| Passenger blade length (OEM) | 450 mm (17.7 in; aftermarket "18 in", Rain-X lists 17 in) | Honda catalogue "(450MM) (PASSENGER SIDE)"; fit guides | verified-by-multiple |
| Driver blade assembly P/N | 76620-TBA-A02 (supersedes 76620-TBA-A01) | hondapartsnow.com | verified-by-multiple (several Honda dealer catalogues) |
| Passenger blade assembly P/N | 76630-TBA-A02 (supersedes 76630-TBA-A01) | hondapartsnow.com | verified-by-multiple |
| Driver rubber insert P/N | 76622-TZ3-A01 "Rubber, Blade (650MM)" -> replaced by 76622-TDK-J02 | hondapartsnow.com | single-source (one catalogue, two pages) |
| Passenger rubber insert P/N | 76632-T6L-H03 "Rubber, Blade (450MM)" -> replaced by 76632-T6L-H04 | hondapartsnow.com | single-source |
| Blade end caps | 76623-TY2-A01 (Cap A) x2, 76624-TY2-A01 (Cap B) x2 | hondapartsnow.com | single-source |
| Attachment | Hook arm, 9x3 mm ("9mm Small Hook 9x3" / "9 X 3 Hook"), blade locked by a tab | Rain-X blade finder; wiperbladesusa.com; owner's manual p.514 ("Press and hold the tab, then slide the blade out") | verified-by-multiple |
| Blade type | Flat one-piece plastic blade holder with slide-in refillable rubber and end caps (beam / "flat" style, not a multi-yoke frame) | owner's manual p.513-515 illustrations + parts diagram | verified-by-multiple (inference from two Honda documents) |
| Rubber insert width / profile | - | - | not-found (catalogue "item dimensions" 26.5 x 0.5 x 0.2 in are logistics values) |
| Fitment of all of the above to "2016 Civic 4 Door LX (6MT), 4 Door LX (CVT)" | yes, explicitly listed | hondapartsnow fitment tables | verified-by-multiple |

### 0.3 Wiper arms, linkage, motor
| Item | Value | Source | Confidence |
|---|---|---|---|
| Driver arm P/N | 76600-TBA-A01 | Honda catalogue (hondapartsnow + 6 other dealer sites in search results) | verified-by-multiple |
| Passenger arm P/N | 76610-TBA-A01 | same | verified-by-multiple |
| Linkage ("Link, FR. Wiper") P/N | 76530-TBA-A01 (Hollander interchange 621-54645) | hondapartsnow; b-parts | verified-by-multiple |
| Motor P/N | 76505-TBA-A02 "Motor, FR. Wiper (windshield wiper control unit/motor)" (supersedes -A01) | hondapartsnow | single-source |
| Motor crank P/N | 76520-TBA-A01 "Link Assy. A" / "Wiper Motor Link" | hondapartsnow | single-source |
| Pivot caps / arm nut caps / arm nuts | 76561-SLJ-003 x2 / 91611-SDA-A00 "(12MM)" x2 / 94001-12080-0S "Nut, Hex (12MM)" x2 | hondapartsnow | single-source |
| Arm nut torque | 29 N.m (3.0 kgf.m, 21 lbf.ft) | Honda service manual printout | single-source (Honda SM) |
| Crank nut torque / motor bolts / linkage-to-body bolts | 31 N.m / 9.3 N.m x3 / 9.4 N.m x3 | Honda service manual printout | single-source (Honda SM) |
| Wipe pattern | Tandem (parallel, both blades sweep the same direction, park pointing to the passenger side). The 9th gen was opposed (forum + 9th-gen SM figure); 8th gen opposed per the brief (not re-checked). | Honda SM illustration, owner's manual p.513, linkage photos, Commons photos, CivicX forum | verified-by-multiple |
| Linkage topology | Tubular frame with two pivot housings + motor bracket at the driver-side end; motor crank -> rod -> centre (passenger-arm) pivot lever; second rod from the same ball stud on that lever -> driver pivot lever (series linkage); 3 rubber-isolated body mounts | Honda SM figures + parts diagram + photos of a used unit | verified-by-multiple (image interpretation) |
| Park | Both blades low at the cowl, partly below the hood trailing edge; arms cannot be lifted from park -> "maintenance position" procedure | owner's manual p.513; photos | verified-by-multiple |
| Linkage overall length | catalogue "item dimensions" 26.8 x 6.9 x 5.6 in (681 x 175 x 142 mm) - indicative only, this catalogue field is unreliable (see N9); ESTIMATE ~620-650 mm | hondapartsnow item dims; my photo scaling | estimated (low) |
| Pivot-to-pivot spacing | ESTIMATE 460 +/- 45 mm | my scaling of photos (two independent rough methods: 420-440 mm from a mid-sweep photo, 460-505 mm from the linkage photo) | estimated-from-image (low) |
| Driver-arm pivot lateral position | ESTIMATE 400-520 mm left of centreline (about 200-300 mm inboard of the driver-side lower visible glass corner), under the hood edge | my photo scaling | estimated-from-image (low) |
| Passenger-arm pivot lateral position | ESTIMATE 0-80 mm left of centreline (i.e. essentially at the centre of the car, slightly to the driver side) | my photo scaling | estimated-from-image (low) |
| Driver arm length (pivot to blade hook) | ESTIMATE 530 +/- 70 mm (catalogue "item dimensions" of the whole arm: 24.4 x 3.0 x 3.0 in = 620 mm long - indicative only) | my photo scaling + hondapartsnow item dims | estimated-from-image (low) |
| Passenger arm length | ESTIMATE 480 +/- 70 mm (drawn shorter than the driver arm in Honda's sketches) | my photo scaling | estimated-from-image (very low) |
| Sweep (wipe) angles of each arm | - | - | not-found |
| Motor crank radius | ESTIMATE 45-60 mm (catalogue "item dimensions" of the crank part: 3.4 x 1.0 x 0.2 in = 86 x 25 x 5 mm overall - indicative only) | hondapartsnow item dims | estimated (low) |
| Link (rod) lengths, pivot lever lengths | - | - | not-found |
| Service-manual park-position dimensions ("Windshield Wiper Arm/Nozzle - Adjust") | page exists in Honda SM but not found online for 10th gen | - | not-found |

### 0.4 Windshield glass
| Item | Value | Source | Confidence |
|---|---|---|---|
| Laminate | 2.0 mm outer + 0.7 mm acoustic PVB + 1.8 mm inner = 4.5 mm; acoustic glass standard on LX; UV-absorbing | Honda press kit (body) | verified (brief + Honda) |
| NAGS number, base glass (no camera) | FW04260 (GTN/GTY/GBN), aftermarket interchange FW04507; = Honda 73111-TBA-A01; "Green Tint (Acoustic Interlayer)(3rd Visor Frit)", solar; fits 2016-2021 4-door sedan AND 2-door coupe | autoglassship.com (FYG) | single-source vendor, consistent across 4 listings |
| NAGS number, with LDWS camera bracket (Honda Sensing) | FW04316 (interchange FW04642) = Honda 73111-TBA-A11, 2016-2018 | autoglassship.com; eBay 115928929200 | verified-by-multiple |
| NAGS number, electrochromic-mirror variant (Touring) | FW04586 (FW05677) = Honda 73111-TBC-A11 | autoglassship.com | single-source |
| Hatchback glass (different part, do not use) | FW04542 | eBay listing title | single-source |
| **NAGS block size** (height x width) | **37.50 x 57.75 in = 952.5 x 1466.9 mm** (identical for FW04260 / FW04507 / FW04586 / FW04642) | autoglassship.com | single-source (NAGS data via one vendor) + corroborated by blueprint measurement below |
| Brief's "1544 x 1097 x 130 mm (60.8 x 43.2 x 5.1 in)" envelope | **NOT glass geometry**: it is the hondapartsnow "Item Dimensions" of 73111-TBA-A11; the three sibling part numbers of the same glass show 52.0x43.3x1.3, 60.2x38.5x2.1, 61.4x38.1x2.1 in | hondapartsnow.com | contradicting evidence - discard |
| Glass outline maximum width (near lower corners) | ESTIMATE 1470 +/- 20 mm (top view 1473, front view 1469) | measured on the-blueprints.com preview | estimated-from-image; agrees with NAGS 1467 mm |
| Glass outline width at top edge | ESTIMATE 1200 +/- 30 mm | same | estimated-from-image |
| Glass length on centreline (developed) | <= 952.5 mm (NAGS block height); exposed part (hood/cowl line to roof moulding) ESTIMATE chord 865 +/- 30 mm | NAGS + blueprint | single-source / estimated-from-image |
| Exposed glass: horizontal run / vertical rise on centreline | ESTIMATE 755-810 mm / 355-380 mm | blueprint side, top and front views | estimated-from-image |
| **Rake angle** of windshield centreline | ESTIMATE 25 +/- 2 deg from horizontal (= 65 deg from vertical) | blueprint (atan of rise/run above) | estimated-from-image |
| Side (A-pillar) edge length | ESTIMATE 740-780 mm | blueprint (3D chord of corner points) | estimated-from-image (low) |
| Plan-view sweep of lower visible glass edge | ESTIMATE corners ~150-180 mm aft of the centre point at y = +/-650 mm | blueprint top view | estimated-from-image (low) |
| Plan-view bow of top edge | ESTIMATE 30-45 mm | blueprint top view | estimated-from-image (low) |
| Cross-car radius / sag depth / "cylindrical vs compound" | - (qualitatively compound: strong wrap near the A-pillars, flatter centre) | - | not-found |
| Corner radii | - (visually a few tens of mm, lower corners larger) | - | not-found |
| Frit band, top | ESTIMATE 45-55 mm | blueprint + bare-glass photo | estimated-from-image (low) |
| Frit band, sides | ESTIMATE 35-45 mm | blueprint | estimated-from-image (low) |
| Frit band, bottom | ESTIMATE >= 100 mm (110-150 mm at centre on the bare-glass photo, most of it below the cowl line) | bare-glass photo (perspective, uncalibrated) | estimated-from-image (very low) |
| "3rd visor" dot-matrix patch behind mirror | ESTIMATE ~360-600 mm wide, reaching ~150 mm below the top edge, with a central mirror-button tab to ~195 mm | blueprint top view + bare-glass photo | estimated-from-image (low) |
| Honda Sensing camera | optional on LX CVT (not on 6MT); "located behind the rearview mirror"; needs glass with camera bracket (FW04316) | owner's manual p.414; Honda specs; NAGS | verified-by-multiple |
| Rain sensor | not on LX ("2-Speed/Intermittent Windshield Wipers" on LX; "Rain-Sensing" on Touring only) | Honda specs page; owner's manual p.161 | verified-by-multiple |
| AS1 line position | - | - | not-found |
| Glass area / daylight-opening (DLO) area | - (my rough trapezoid estimate of the full glass: ~1.25-1.30 m2 developed) | - | not-found / rough estimate |
| Body-repair-manual windshield opening dimensions | - | - | not-found |

### 0.5 Coverage / regulation
| Item | Value | Source | Confidence |
|---|---|---|---|
| Stock wiped area or coverage % | - | - | not-found |
| FMVSS 104 minimum wiped % | Area A 80 %, Area B 94 %, Area C 99 % (passenger cars); counted only within the glazing 25 mm inboard of the daylight opening | 49 CFR 571.104 | verified (regulation text) |
| FMVSS 104 area angles for a car >= 68 in wide (Civic = 70.8 in) | A: 18 L / 56 R / 10 up / 5 down; B: 14 / 53 / 5 / 3; C: 10 / 15 / 5 / 1 (deg) | 49 CFR 571.104 table (check the width bracket against the CFR before use) | single-source (eCFR extract) |
| Civic-specific FMVSS 104 test report | - | - | not-found |

---

## 1. Wiper blades (priority 1)

FACTS
- Honda parts catalogue, illustration "Front Windshield Wiper" (TBA4B1400A), ref 9: "76620-TBA-A02 Blade, Windshield Wiper (650MM) (DRIVER SIDE) (WINDSHIELD WIPER BLADES)"; ref 13: "76630-TBA-A02 Blade, Windshield Wiper (450MM) (PASSENGER SIDE)"; ref 10: "76622-TZ3-A01 Rubber, Blade (650MM) - Replaced By: 76622-TDK-J02"; ref 14: "76632-T6L-H03 Rubber, Blade (450MM) - Replaced By: 76632-T6L-H04". https://www.hondapartsnow.com/parts-list/2016-honda-civic--2dr_lx_sunroof_mss_cvt-kl_cvt/electrical_exhaust_heater_fuel/front_windshield_wiper.html
- The 76620-TBA-A02 page states "Replaces 76620-TBA-A01", Position "Driver Side", and its fitment table lists "2016 Honda Civic | 2 Door EX (Turbo), 2 Door LX (6MT), 2 Door LX (CVT), 2 Door Touring (Turbo), 4 Door EX, 4 Door EX (Turbo), 4 Door LX (6MT), 4 Door LX (CVT), 4 Door Touring", plus all 2017-2021 Civic bodies (incl. hatchback and Type R) and 2019-2022 Insight. https://www.hondapartsnow.com/genuine/honda~blade~windshield~wi~76620-tba-a02.html
- Same page, dealer Q&A: "76620-TBA-A02 is drivers side, 76630-TBA-A02 is passenger side. Both include the wiper insert"; "THE INSERTS ARE SEPARATE PART NUMBERS LEFT 76622-TDK-J02 RIGHT 76632-T6L-H04".
- Rain-X blade finder: "Position: Driver | Length (in.): 26\" | Arm Type: 9 X 3 Hook"; "Position: Passenger | Length (in.): 17\" | Arm Type: 9 X 3 Hook". https://www.rainx.com/blade-finder/2016/Honda/Civic/
- wiperbladesusa.com: "2016 Honda Civic | 26 in. | 18 in. | 9mm Small Hook 9x3". https://www.wiperbladesusa.com/wiper-size/honda/civic/2016
- Other fit data seen in search results (not opened): AutoZone "Bosch Envision 26 in ... EN26", "Bosch Envision 18 in ... EN18"; Walmart "Michelin Stealth Hybrid 26\"/18\" Wiper Blade Set"; Newegg/MAXTEL "Driver Side 26 in (650 mm) ... Passenger Side 18 in (450 mm)".
- Owner's manual (2016 Civic Sedan, p.513-515): no blade length is printed; rubber is replaced by sliding it out of a "Blade Holder" after releasing the "End Cap At The Bottom"; the blade leaves the arm by "Press and hold the tab, then slide the blade out from the wiper arm."

INFERENCES
- Stock = 650 mm driver + 450 mm passenger: CONFIRMED for the 2016 sedan LX (6MT and CVT). The inch sizes are nominal (26 in = 660 mm, 18 in = 457 mm); the wiped strip width of the OEM blade equals the rubber length, 650 / 450 mm. Model with 650 / 450.
- The one dissenting source (Rain-X: 17 in passenger) is a rounding-down of 450 mm = 17.7 in, not a different car.
- The blade is a refillable flat (beam-type) blade; the diagram shows it as a single curved holder (ref 9/13) + rubber (10/14) + two end caps (11, 12), no yokes.

## 2. Wiper arms, linkage, motor (priority 2)

### 2.1 Part numbers (FACT; full table in appendix N1)
Driver arm 76600-TBA-A01; passenger arm 76610-TBA-A01; link assembly 76530-TBA-A01; motor 76505-TBA-A02; motor crank "Link Assy. A" 76520-TBA-A01; dust seal 76524-SE0-013; pivot caps 76561-SLJ-003 (x2); arm caps 91611-SDA-A00 (x2); arm nuts 94001-12080-0S (x2); crank nut 94031-10080 + spring washer 94111-10800; motor bolts 76506-SZW-J01 (6x16, x3); body bolts 90126-SR3-000 (6x32, x3). All fit 2016-2021 Civic sedan/coupe/hatch and 2019-2022 Insight - i.e. ONE wiper system for all 10th-gen bodies.

### 2.2 Exploded diagram described in words (Honda illustration TBA4B1400A, saved as assets/hpn_front_wiper_diagram_large.png)
- The view is isometric from above/front; the "FR." arrow points to the lower-left, so the vehicle's left (driver) side is toward the lower-right of the drawing.
- Centre of the drawing: the link assembly (5), drawn inside a dash-dot box. It is a long, slim welded frame: a tube running cross-car with a pivot-shaft housing at each end. Each pivot shaft points up through the cowl and receives a rubber pivot cap (6). The assembly bolts to the body at three rubber-grommet ears with bolt-washers (15): one ear at the far (passenger/centre) pivot end, two at the motor-bracket end.
- At the driver-side end the frame carries a flat stamped bracket with a large centre hole and three small holes. The motor (1) is drawn above/behind it; in the car it hangs from this bracket with its output shaft passing through the big hole, fixed by three 6x16 bolts (2) screwed in from the linkage side.
- On the motor output shaft, on the linkage side of the bracket, sits the small crank "Link Assy. A" (3) with dust seal (4), spring washer (19) and 10 mm nut (18). A ball stud on the crank's free end takes the first rod.
- Two long rods run side by side along the frame tube: rod 1 from the crank ball to the lever under the far pivot; rod 2 from that same lever (shared/stacked ball stud - see assets/bparts_linkage_4.jpg) back to the lever under the driver-side pivot. So the motor drives the centre pivot directly and the driver pivot through the centre pivot's lever (series arrangement). Both levers swing the same way = tandem wipe.
- Upper right of the drawing: driver arm (7), a long arm with a double bend near the head and a hook end; its blade (9) with rubber (10) and end caps (11/12) is drawn above it in a dash-dot box. Upper left: passenger arm (8), visibly shorter and straighter with a kink before the hook, and its short blade (13) with rubber (14) and caps. Each arm head clamps on the tapered/knurled pivot shaft with a 12 mm nut (17) under a snap cap (16).

### 2.3 Honda service manual (FACT - assets/civicx_pdf/wiper-motor-replacement.pdf, figures cropped to sm_fig_*.png)
- "Wiper Arm Removal and Installation": return the motor to park with LO/HI then OFF ("Do not use the wiper/washer switch (AUTO) or (INT) position"); remove caps, remove arms; arm nuts "29 N.m (3.0 kgf.m, 21 lbf.ft)"; afterwards "Windshield Wiper Arm/Nozzle - Adjust" (not included in the PDF).
- "Cowl Cover Removal and Installation": wiper arms off first; cowl cover held by 2 + 2 clips and a row of hooks along the lower glass edge.
- "Windshield Wiper Control Unit/Motor Removal and Installation": remove cowl cover; "Disconnect the connector (A). Remove the wiper linkage assembly (B)" (3 bolts, 9.4 N.m); "Remove the connection rod (A). Note the alignment marks (B) on the wiper linkage assembly (C), and remove the link (D). Remove the wiper motor (E)". Reassembly: run the bare motor to park electrically, bolt it on (9.3 N.m, self-tapping bolts on a new motor), "Align the marks (C) on the link (D) and the wiper linkage assembly", nut 31 N.m, snap the connection rod back on.
- In the park-alignment detail the crank lies in line with the frame/rod direction (crank and rod near a dead-centre position at park), which is the normal geometry for a crank-rocker wiper drive.

### 2.4 Photos of a real linkage (assets/bparts_linkage_1..5.jpg; used unit 76530TBAA01 from a 2016 Civic)
- bparts_linkage_5.jpg (top view, pivot shafts toward the camera): left = motor bracket (big hole, 3 small holes) welded to the driver pivot housing and two mount ears; a single tube runs to the far pivot housing with one mount ear; below the tube the two rods; the crank (with its oblong/flatted shaft hole) is still snapped on the end of rod 1.
- bparts_linkage_3.jpg: close-up of the motor bracket: the driver pivot lever (short, plain strap) with rod 2 on a ball joint.
- bparts_linkage_4.jpg: close-up of the far pivot: one lever with a ball stud carrying BOTH rod ends.
- ESTIMATE from bparts_linkage_5.jpg: pivot spacing / overall length = 348 px / 469 px = 0.74; motor shaft axis sits ~0.22 of the pivot spacing inboard of the driver pivot (~100 mm if the spacing is 460 mm). If the overall length is between ~620 mm and the 681 mm catalogue figure, pivot spacing = 460-505 mm. Oblique photo, no scale bar: treat as +/-10 %.

### 2.5 Where the pivots sit on the car (ESTIMATES from photos - low confidence)
- assets/photos/thumb320_commons_FC_sedan_DC_04_topfront_wipers_midsweep.jpg (330 px thumbnail of https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA_(4).jpg ; white 2019+ Sport sedan, same glass and wiper parts, photographed from high in front, wipers mid-sweep in rain). Along the lower glass edge, measured from the passenger-side corner as a fraction of the visible lower width: passenger-arm emerges from under the hood at ~0.55, driver arm at ~0.85-0.86. With a visible lower width of ~1400-1450 mm: passenger pivot ~75 mm to the driver side of centre, driver pivot ~200-210 mm inboard of the driver-side corner, spacing ~420-440 mm. (The arms cross the hood edge at an angle and the image is tiny - error easily +/-60 mm.)
- assets/photos/commons_FC_sedan_DC_14_topfront_parked.jpg (full-resolution, 2016-18 EX-T/EX-L sedan, wipers parked; https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA_(14).jpg): the 650 mm driver blade lies along the bottom of the glass across the CENTRE of the car (its midpoint is ~100 mm to the passenger side of the centreline); its arm runs from the blade's middle toward the driver side and disappears under the hood trailing edge about 300-350 mm inboard of the driver-side lower glass corner (the pivot itself is further outboard, under the hood). The 450 mm passenger blade lies at the passenger end of the cowl, tilted, with its outer end at the passenger-side lower corner and roughly half of it hidden by the hood edge. Neither pivot is visible (both are under the hood line).
- From these: driver arm (pivot to hook; the hook sits at mid-blade): the blade joint is ~75-100 mm to the passenger side of the centreline at park and the pivot 400-520 mm to the driver side -> 475-620 mm; the catalogue lists the whole arm as 620 mm long (indicative only) -> best guess 530 +/- 70 mm. Passenger arm: pivot near the centre, parked blade centre roughly 400-480 mm to the right -> ~480 +/- 70 mm. In the Honda SM sketch the passenger arm is drawn at ~0.8 of the driver arm's length. These two numbers are the weakest in this file - measure them on the car.
- Reach / unwiped zones (qualitative INFERENCE from tandem geometry plus the mid-sweep photos; nothing here is measured): the driver blade is the one that travels to the driver-side A-pillar; the passenger blade stands almost upright near the centre at mid-stroke and finishes near the centre-top, so the unwiped areas of a tandem system are (a) the upper passenger-side corner, (b) a triangle at the lower driver-side corner outboard of the driver pivot, (c) a small wedge at the top centre between the two arcs, and (d) the strip below the park line. I could not measure how close the driver blade stops to the A-pillar (no photo at the reversal point).

### 2.6 Not established
Sweep angles, lever radii, rod lengths, crank radius (only the 86 mm overall catalogue length of the crank part), exact pivot coordinates and pivot axis inclination, motor type (continuous-rotation crank is implied by the crank + connection-rod design; whether the "control unit/motor" reverses electronically for the low park/maintenance position is unknown).

## 3. Windshield glass geometry (priority 3)

### 3.1 Catalogue identity (FACT)
- autoglassship.com FW04260GTN (brand FYG = Fuyao): "Windshield Solar Acoustic Interlayer 3rd Visor Frit"; "2016 - 2021 HONDA CIVIC 4 DOOR SEDAN" and "2 DOOR COUPE"; "Description: Green Tint(Acoustic Interlayer)(3rd Visor Frit)"; "Attachment: Molding"; "Block Size: 37.50 x 57.75"; "Options: Solar"; page keywords "FW04260GTN, FW04507GTN ... 73111-TBA-A01". https://autoglassship.com/fw04260gtn-2016-2021-honda-civic-2-door-coupe-windshield/
- Sibling listings on the same site give the same block size 37.50 x 57.75: FW04507GTN "Green Tint(3rd Visor Frit)(Aftermarket)" (73111-TBA-A01); FW04642GTY "Green Tint(LDWS)(Aftermarket)", "Attachment Desc: CAMERA BRACKET", keywords "FW04642GTY, FW04316GTY ... 73111-TBA-A11", 2016-2017 sedan / 2016-2018 coupe; FW04586GTY "Green Tint(Acoustic Interlayer)(Electrochromic Mirror)", keywords "FW04586GTY, FW05677GTY ... 73111TBCA11".
- eBay 115928929200 "2016-2018 HONDA CIVIC 4 DOOR SEDAN WINDSHIELD FW04316GTY": "Foreign Windshield WINDSHIELD GREEN TINT SOLAR ACOUSTIC INTERLAYER LDWS".
- YouTube title (not opened): "FW04260 2016-2019 Honda Civic ACI 3rd Visor Frit Solar Windshield GTY has Bottom Cowl Mldg attached (INTERCHANGE: FW04507)" https://www.youtube.com/watch?v=K7FzT7vWGqs
- Honda OEM numbers for 2016 (hondapartsnow): 73111-TBA-A01 fits "... 4 Door LX (6MT), 4 Door LX (CVT)" (base glass); 73111-TBA-A11 fits "4 Door EX, 4 Door EX (Turbo), 4 Door LX (CVT)" (Honda Sensing glass); 73111-TBC-A02 Touring; 73111-TBC-A11 "(Green) (Fuyao)". OEM suppliers named in Honda descriptions: Fuyao; (rear glass: Nippon Itaglass).
- A standard 2016 LX without Honda Sensing therefore carries 73111-TBA-A01 = NAGS FW04260: green tint, solar, acoustic PVB, no camera bracket, no rain-sensor mount, third-visor frit, lower cowl moulding attached.

### 3.2 Size - what is and is not reliable
- RELIABLE (catalogue): NAGS block size 37.50 in (height) x 57.75 in (width) = 952.5 x 1466.9 mm. A NAGS block size is the smallest rectangle that contains the glass blank, so: maximum width ~1467 mm (at the lower corners) and maximum height ~952 mm (on or near the centreline).
- UNRELIABLE (discard): "60.8 x 43.2 x 5.1 in" - see appendix N9 for the evidence that this is a per-part-number logistics field.
- Owner measurements seen in search snippets (not opened, low value): a 2019 Civic HATCHBACK owner measured the inside daylight opening "at the largest points" as "57 x 30.5\"" (1448 x 775 mm) - different glass (FW04542) but the same cowl width; https://www.civicx.com/forum/threads/sun-shade-options.51665/

### 3.3 Shape measured from the blueprint preview (ESTIMATES; assets/blueprints/tb_wm_honda_civic_sedan_2016.jpg, scale 5.85 mm/px from the 4630 mm length = 792 px; pixel error +/-1 px = +/-6 mm per edge; the drawing itself is a third-party vector trace of unknown accuracy)
- Top view, windshield outline (black band outer edge): widest across the lower corners = 252 px = 1473 mm; width across the upper corners = 205-208 px = 1200-1215 mm.
- Front view: outline width 1469 mm just above the cowl, tapering to 1434 / 1392 / 1345 / 1286 / 1227 mm at successive 10 px (59 mm) height steps and ~1175 mm at the top band. The taper is almost linear, i.e. the A-pillar edges are nearly straight in front view; each side leans inboard ~135 mm over the height.
- Side view (centreline profile): lower visible point (hood trailing edge) to roof junction: 139 px x 65 px = 812 mm run x 380 mm rise -> 25.1 deg from horizontal, chord 897 mm. Top view gives a run of 755 mm for the visible part and the front view a rise of 354 mm -> 25.1 deg, chord 834 mm. Adopted: rake 25 +/- 2 deg from horizontal, exposed chord 865 +/- 30 mm, the remaining ~60-90 mm of the 952 mm blank being hidden under the cowl cover and the roof moulding.
- Plan curvature: on the centreline the lower visible glass boundary is ~27-31 px (160-180 mm) further forward than at y = +/-650 mm; the top edge is nearly straight in plan (30-45 mm bow). So the glass is far more curved (and swept) along its bottom edge than along its top edge: a compound, roughly conical surface that wraps toward the A-pillars. No radius figure was found; do not treat the glass as a single cylinder.
- Black-band widths on the drawing: top ~8 px (47 mm in plan, ~52 mm along the glass), sides 7-8 px (41-47 mm, includes the side moulding), mirror/third-visor patch 63-95 px wide (370-555 mm) and reaching 23-30 px (135-175 mm in plan = 150-195 mm along the glass) down from the top edge on the centreline.
- Suggested first-order model in the developed (unrolled) plane: an isosceles trapezoid with lower width ~1470-1490 mm (arc), upper width ~1200-1215 mm, centre height 950 mm, side edges ~740-780 mm, bottom edge convex (bowed downward at centre), corners rounded; inclined 25 deg to horizontal.

### 3.4 Frit, sensors, markings
- FACT (photos of bare FW04260 glass, assets/ags_FW04260_inside3.jpg and ags_FW04260_front2.jpg): continuous black ceramic band all round; narrow at the sides and top, deep at the bottom (the cowl/wiper park zone); at top centre a trapezoidal dot-matrix "third visor" patch with a narrow tab running down to a clear window for the mirror button; a barcode label and a small green sticker near one lower corner.
- FACT: owner's manual p.414 "Front Sensor Camera*": "This camera is located behind the rearview mirror" (* = not on all models). Honda specs: Honda Sensing is an option on LX (CVT only in 2016); wipers: LX "2-Speed/Intermittent Windshield Wipers", EX/EX-T/EX-L "Variable Intermittent Windshield Wipers", Touring "Rain-Sensing". So a base LX has neither camera nor rain sensor; the top-centre obstruction is just the mirror mount and third-visor frit.
- CivicX owner theory for the change to tandem wipers: the opposed layout "left a large area at the top center of the windshield unswept. This is where the Honda Sensing camera is located, so it needs to be kept clear." (forum opinion, not a Honda statement).
- NOT FOUND: frit dimensions from any drawing, AS1 line location, DLO/glass area.

## 4. Reference geometry sources (priority 4)

### 4.1 Blueprints
| What | URL | Local copy |
|---|---|---|
| the-blueprints.com vector drawing "Honda Civic sedan" 2016-2021, front/top/rear/side, 1:25, AI/EPS/PDF/SVG/DWG/DXF, $25 | https://the-blueprints.com/vectordrawings/show/13639/honda_civic_sedan | watermarked previews: assets/blueprints/tb_wm_honda_civic_sedan_2016.jpg (1280x905), tb_13639_mid.jpg |
| the-blueprints.com older drawing 2015-2021, front/rear/side only, "front and rear view have some perspective issues", $20 | https://the-blueprints.com/vectordrawings/show/12598/honda_civic_sedan | assets/blueprints/tb_wm_2016_honda_civic_sedan.jpg, tb_12598_mid.jpg |
| getoutlines.com "2015 Honda Civic 10 Gen FC Sedan blueprint, 2015 - 2022", $24 | https://getoutlines.com/sets/honda-civic-blueprints | not downloaded |
drawingdatabase.com / outlines.pictures: nothing for the FC sedan turned up in search.

### 4.2 3D models - see appendix N14 (Sketchfab vecarz "Honda Civic Sedan EX 2016" is the most detailed candidate: https://sketchfab.com/3d-models/honda-civic-sedan-ex-2016-3d-model-c7ee1c618e1a44edbcf4be71d49df255).

### 4.3 Photos
| Shows | URL | Local copy | What to see |
|---|---|---|---|
| Straight-on front, Honda press photo (2016 Touring sedan, white) | Honda newsroom press kit https://hondanews.com/en-US/honda-automobiles/releases/release-ee5aa8e28ba44ca186ef015977dc9db2-2016-honda-civic-sedan-press-kit-overview (photo "2016-honda-civic-sedan-202"; 5000x3333 original behind the site's download dialog) | assets/honda_press/hondanews_2016civicsedan_043.jpg (928x522 preview) | Low camera: glass strongly foreshortened; top/bottom apparent width ratio 0.79; parked wipers are almost completely hidden behind the hood trailing edge - only a short piece of the driver arm/blade shows right of centre. Body width 560 px = 1799 mm. |
| Straight-on front, grey Touring | same press kit (photo "...-194") | assets/honda_press/hondanews_2016civicsedan_067.jpg | same view, darker car |
| Front, driving | same | assets/honda_press/hondanews_2016civicsedan_040.jpg | - |
| Body-in-white renders (windshield aperture, cowl) | same press kit | assets/honda_press/hondanews_2016civicsedan_116/137/145/162.jpg | qualitative shape of the opening and A-pillars |
| High front view, WIPERS MID-SWEEP, rain (2019+ Sport sedan) | https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA_(4).jpg (original 2102x1682: https://upload.wikimedia.org/wikipedia/commons/3/33/Honda_Civic_Sedan_%28FC%29_Washington_DC_Metro_Area%2C_USA_%284%29.jpg) | only the 330 px thumbnail: assets/photos/thumb320_commons_FC_sedan_DC_04_topfront_wipers_midsweep.jpg | Best single image of the stock kinematics: both blades leaning the same way; passenger blade nearly upright just to the passenger side of centre; driver blade parallel to it one pivot-spacing to the driver side; arms emerge from under the hood at ~0.55 and ~0.86 of the lower glass width (from the passenger corner). |
| Front-right 3/4, WIPERS MID-SWEEP, rain (2016-18 EX-T) | https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA.jpg and ..._USA_(3).jpg (originals 2174x1449 / 2005x1337 under upload.wikimedia.org/wikipedia/commons/e/e4/ and /b/bd/) | 330 px thumbnails: assets/photos/thumb320_commons_FC_sedan_DC_01_wipers_midsweep.jpg, ..._03_... | two parallel blades high on the glass, tandem pattern obvious |
| High front-left view, wipers PARKED (2016-18 EX-T, black) | https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA_(14).jpg | FULL RES assets/photos/commons_FC_sedan_DC_14_topfront_parked.jpg (1626x1301) | park position as described in 2.5; frit band and third-visor patch visible; steering wheel on the image-right = LHD |
| More high front views, parked | same Commons series, files (5), (6), (8), (9), (10), (12) | thumbnails thumb320_..._05/06/09/12_topfront_parked.jpg | same |
| Bare glass FW04260 (inside face) | https://autoglassship.com/fw04260gtn-2016-2021-honda-civic-2-door-coupe-windshield/ | assets/ags_FW04260_*.jpg | outline, frit, third-visor patch (watermarked, perspective) |
| Linkage, 5 views | https://us.b-parts.com/auto-parts/front-body/wiper-transmission-2016-honda-civic-7807797 | assets/bparts_linkage_1..5.jpg | see 2.4 |
| Owner sketches of opposed (9th gen) vs tandem (10th gen) layouts | https://www.civicx.com/forum/threads/anyone-else-misses-the-previous-windshield-wipers-configuration.7131/ | assets/photos/civicx_7131_a.jpg / _b.jpg | schematic only |
No dirty-windshield / dried-wipe-pattern photo of a 10th-gen Civic was found.

## 5. Stock wiped area / FMVSS 104 (priority 5)
Nothing Civic-specific is published. See table 0.5 and appendix N15 for the regulatory minimums (A 80 %, B 94 %, C 99 %) and the test procedure TP-104-08. A coverage figure for the stock system will have to come from the geometric model.

## 6. Corrections / cautions relative to the brief
1. The 1544 x 1097 x 130 mm glass envelope is not real geometry (section 3.2, appendix N9). Use block size 952.5 x 1466.9 mm and the shape in 3.3.
2. Blades are 650 / 450 mm, not 660 / 457 mm.
3. Both the 8th AND 9th generation Civics had opposed wipers; the 10th gen is tandem.
4. The same wiper parts serve sedan, coupe and hatchback, although the hatchback has a different windshield (FW04542) - so the stock system is not optimised for the sedan glass alone.
5. A base LX has no camera and no rain sensor; with the Honda Sensing option the glass changes to the camera-bracket version (FW04316 / 73111-TBA-A11) but the outline is the same.

## 7. Looked for and NOT found
- Honda service-manual page "Windshield Wiper Arm/Nozzle - Adjust" for the 10th gen (park-position dimensions, washer aim). Only the 9th-gen equivalent is online (appendix N7 - do not use its numbers).
- Any published arm length, pivot spacing, pivot coordinates, sweep angle, lever/rod/crank dimension. No aftermarket (Dorman/TYC) linkage listing for this car was found; OEM listings carry no dimensions.
- Windshield rake angle, cross-car radius, sag/crown depth, corner radii, frit band widths, AS1 position, glass or DLO area from Honda, NAGS or a glass maker (Pilkington/PGW/XYG catalogues were not reachable or do not publish them).
- Honda body repair manual / body dimension drawings for the windshield opening.
- Stock wiped area or FMVSS 104 test data for the car.
- Rubber insert cross-section/width.
- A dirty-windshield wipe-pattern photo; a photo with the blades at the upper reversal point.
- Orthographic drawings on drawingdatabase.com / outlines.pictures; GrabCAD or Hum3D models.
- Access problems: Wikimedia returned HTTP 429 (rate limit) for all but one full-size photo, so only thumbnails of the mid-sweep photos are saved (URLs above); hondanews.com full-size photo downloads sit behind an interactive dialog (previews saved); autozone.com, windscreenwipers.co.uk and oreillyauto.com product pages could not be opened from this session.

Cheapest ways to close the main gaps: (a) 10 minutes with a tape measure on the car: pivot-to-pivot distance, each pivot to the vehicle centreline and to the lower glass edge, arm lengths pivot-to-hook, blade angle at both reversal points; (b) buy the $25 the-blueprints.com DXF for the glass outline; (c) a Honda service-information subscription (techinfo.honda.com) for the "Wiper Arm/Nozzle - Adjust" page and the body dimension drawings.

---

## 8. Appendix - research log with verbatim quotes and URLs (notes N1-N18)

### N1. Honda OEM parts list - "Front Windshield Wiper" diagram (illustration no. TBA4B1400A)
Source (FACT): https://www.hondapartsnow.com/parts-list/2016-honda-civic--2dr_lx_sunroof_mss_cvt-kl_cvt/electrical_exhaust_heater_fuel/front_windshield_wiper.html
(the catalogue page scraped is for the 2016 2-door LX; the fitment tables on each part page list "2016 Honda Civic ... 4 Door LX (6MT), 4 Door LX (CVT)" so the same parts apply to the sedan LX - see https://www.hondapartsnow.com/genuine/honda~blade~windshield~wi~76620-tba-a02.html)

| Ref | Part no. | Honda description | Qty |
|---|---|---|---|
| 1 | 76505-TBA-A02 | Motor, FR. Wiper (windshield wiper control unit/motor) | 1 |
| 2 | 76506-SZW-J01 | Bolt (6x16) (motor to link frame) | 3 |
| 3 | 76520-TBA-A01 | Link Assy. A (small crank arm on motor output shaft) | 1 |
| 4 | 76524-SE0-013 | Dust seal | 1 |
| 5 | 76530-TBA-A01 | Link, FR. Wiper (complete linkage/"transmission" with both pivots) | 1 |
| 6 | 76561-SLJ-003 | Cap, pivot | 2 |
| 7 | 76600-TBA-A01 | Arm, windshield wiper (DRIVER SIDE) | 1 |
| 8 | 76610-TBA-A01 | Arm, windshield wiper (PASSENGER SIDE) | 1 |
| 9 | 76620-TBA-A02 (replaces -A01) | Blade, windshield wiper (650MM) (DRIVER SIDE) | 1 |
| 10 | 76622-TZ3-A01 -> replaced by 76622-TDK-J02 | Rubber, blade (650MM) | 1 |
| 11 | 76623-TY2-A01 | Cap A, end | 2 |
| 12 | 76624-TY2-A01 | Cap B, end | 2 |
| 13 | 76630-TBA-A02 (replaces -A01) | Blade, windshield wiper (450MM) (PASSENGER SIDE) | 1 |
| 14 | 76632-T6L-H03 -> replaced by 76632-T6L-H04 | Rubber, blade (450MM) | 1 |
| 15 | 90126-SR3-000 | Bolt-washer (6x32) (link frame to body) | 3 |
| 16 | 91611-SDA-A00 | Cap, FR. wiper arm (12MM) | 2 |
| 17 | 94001-12080-0S | Nut, hex (12MM) (arm to pivot shaft) | 2 |
| 18 | 94031-10080 | Nut, hex (10MM) (crank to motor shaft) | 1 |
| 19 | 94111-10800 | Washer, spring (10MM) | 1 |

Diagram image saved: `assets/hpn_front_wiper_diagram_large.png` (1108x554) from
https://www.hondapartsnow.com/resources/encry/diagram/hpn/2021/large/a4d811f0acf9044ca579261345b88e14.png


### N2. Blade length confirmations collected so far
- FACT Honda catalogue (above): "Blade, Windshield Wiper (650MM) (DRIVER SIDE)" 76620-TBA-A02; "Blade, Windshield Wiper (450MM) (PASSENGER SIDE)" 76630-TBA-A02; inserts "Rubber, Blade (650MM)" and "Rubber, Blade (450MM)". Fitment table on the 76620 page explicitly includes "2016 Honda Civic ... 4 Door LX (6MT), 4 Door LX (CVT)".
- FACT hondapartsnow Q&A on 76620-TBA-A02 page: "76620-TBA-A02 is drivers side, 76630-TBA-A02 is passenger side. Both include the wiper insert"; inserts "LEFT 76622-TDK-J02 RIGHT 76632-T6L-H04".
- FACT wiperbladesusa.com size chart, https://www.wiperbladesusa.com/wiper-size/honda/civic/2016 : "2016 Honda Civic | 26 in. | 18 in. | 9mm Small Hook 9x3".
- FACT hondapartsnow spec for 76620-TBA-A02: "Item Dimensions 37.8 x 7.1 x 7.1 inches" (that is a shipping-carton figure, NOT blade length).

### N3. Windshield NAGS numbers (aftermarket catalogue)
- FACT https://autoglassship.com/fw04260gtn-2016-2021-honda-civic-2-door-coupe-windshield/ (FYG = Fuyao):
  "Windshield Solar Acoustic Interlayer 3rd Visor Frit"; fits "2016 - 2021 HONDA CIVIC 4 DOOR SEDAN" and "2 DOOR COUPE";
  "Description: Green Tint(Acoustic Interlayer)(3rd Visor Frit)"; "Attachment: Molding"; "**Block Size: 37.50 x 57.75**"; "Options: Solar";
  page meta keywords tie it to Honda OEM "73111-TBA-A01" and list sibling NAGS "FW04507GTN".
  => NAGS FW04260 (GTN/GTY/GBN variants) = base glass WITHOUT camera (non-Honda-Sensing, i.e. standard 2016 LX).
  => NAGS block size 37.50 in x 57.75 in = 952.5 mm (height) x 1466.9 mm (width). NOTE: this is smaller than the 1544 x 1097 mm "bounding envelope" figure in the brief; see discussion in section 3.
- FACT eBay item 115928929200 "2016-2018 HONDA CIVIC 4 DOOR SEDAN WINDSHIELD FW04316GTY": "Foreign Windshield WINDSHIELD GREEN TINT SOLAR ACOUSTIC INTERLAYER LDWS" => FW04316 = glass WITH lane-departure camera bracket (Honda Sensing), 2016-2018 sedan.
- Other related NAGS seen in listings: FW04507 (2016-2021 sedan/coupe, SCM brand), FW04586 (2016-2021), FW04642 (2016-2018), FW04495, FW04357, FW04403; hatchback is FW04542 (different glass).
- Photos of the bare FW04260 glass saved: assets/ags_FW04260_front2.jpg (close-up of top frit/third-visor dot pattern and mirror-button patch), assets/ags_FW04260_inside3.jpg (whole glass, inside face), assets/ags_FW04260_inside.jpg, assets/ags_FW04260_inside4.jpg, assets/ags_FW04260_bracket.jpg.

### N4. Wiper linkage - photos of a real used unit and catalogue "dimensions"
- FACT hondapartsnow spec table for 76530-TBA-A01 (https://www.hondapartsnow.com/genuine/honda~link~comp~fr~wipe~76530-tba-a01.html): "Part Description: Wiper Transmission", "Other Names: Linkage Assembly", "Item Dimensions 26.8 x 6.9 x 5.6 inches" (= 681 x 175 x 142 mm; a logistics field - indicative only, see N9 for how unreliable this field is), "Item Weight 3.20 Pounds". Fits 2016-2021 Civic (all bodies incl. 4 Door LX) and 2019-2022 Insight.
- FACT b-parts used unit (from a 2016 Civic, VIN 2HGFC4B57GH305911 = coupe 2.0L; same part number 76530TBAA01): https://us.b-parts.com/auto-parts/front-body/wiper-transmission-2016-honda-civic-7807797 ; Hollander interchange 621-54645; applications "[2016-2021] HONDA Civic", "[2019-2022] HONDA Insight". Photos saved as assets/bparts_linkage_1..5.jpg (500x375).
- Small catalogue photos saved: assets/hpn_link_76530-TBA-A01.jpg, hpn_arm_driver_76600_*.jpg, hpn_arm_pass_76610_*.jpg, hpn_blade_*.jpg (400x300 thumbnails).

### N5. Honda service-manual excerpt (genuine techinfo.honda.com printout posted on CivicX forum)
Source: https://www.civicx.com/forum/attachments/wiper-motor-replacement-pdf.198968/ (5-page PDF, saved as assets/civicx_pdf/wiper-motor-replacement.pdf; header shows "http://techinfo.honda.com/rjanisis/pubs/sm/1/2/Contents/enu/61...", printed 2/12/2020).
FACTS read from the pages:
- "Wiper Arm Removal and Installation": NOTE "Before removal and installation, turn the wiper/washer switch ON to (LO) or (HI) position, then OFF to return the motor shaft to the park position." Arm nut torque: "29 N·m (3.0 kgf·m, 21 lbf·ft)" on each of the two arms. Steps reference a separate procedure "Windshield Wiper Arm/Nozzle - Adjust" (that page - which normally contains the park-position / blade-stop dimensions - is NOT in the PDF).
- Illustration of the car (viewed from front-left, above): both arms park with blades lying along the bottom of the glass, both arm heads to the vehicle-left side of their blades, i.e. a TANDEM (parallel, same-direction) system parked toward the passenger (right) side. (INFERENCE from the drawing; viewer is in front of the car, so the pivot on the viewer's right is the driver-side pivot.)
- "Cowl Cover Removal and Installation": 2 clips type A + 2 clips type B plus hook row along the glass lower edge.
- "Windshield Wiper Control Unit/Motor Removal and Installation": "Disconnect the connector (A). Remove the wiper linkage assembly (B)." (3 body bolts, "9.4 N·m (0.96 kgf·m, 6.9 lbf·ft)"). "Remove the connection rod (A). Note the alignment marks (B) on the wiper linkage assembly (C), and remove the link (D). Remove the wiper motor (E)." Install: link (crank) nut "31 N·m (3.2 kgf·m, 23 lbf·ft)"; motor bolts "9.3 N·m (0.95 kgf·m, 6.9 lbf·ft)" x3; "Bolt threads are not provided on the new wiper motor ... Install the provided self-tapping bolts"; "Align the marks (C) on the link (D) and the wiper linkage assembly, and install the link. Install the connection rod (E)."
  => the motor bolts to a bracket that is part of the linkage frame; the motor crank ("link" D = Honda part "Link Assy. A" 76520-TBA-A01) is indexed to park by alignment marks on the bracket; a "connection rod" snaps onto the ball stud on the crank.

### N6. Honda press kit (2016 Civic Sedan - Body) - windshield and visibility statements
Source: https://hondanews.com/en-US/releases/2016-honda-civic-sedan-press-kit-body (fetched with curl; WebFetch could not resolve the host)
- FACT "the windshield glass uses an outer layer of 2.0mm safety glass, a 0.7mm thick middle layer of acoustic polyvinyl butyral (PVB), and a 1.8mm safety-glass inner layer for a total thickness of 4.5mm." (confirms the brief) "The windshield also incorporates UV light-absorbing technology."
- FACT Feature table: "Acoustic windshield" is standard on LX, EX, EX-T, EX-L, Touring.
- FACT "Acoustic-glass, flush mounted windshield".
- FACT "The A-pillar section on the 2016 Civic is 18mm (0.7 in) narrower than on the previous-generation Civic, reducing the obstructed area by 11.6-percent, and resulting in a 7.9-degree improvement in forward visibility. As a result, the new Civic offers a class-leading 84.3 degrees of forward visibility (the angle made by drawing lines from the driver's eye point to the outboard edges of the A pillars)."
- No windshield rake angle, no wiper data, no glass area in this press kit page.

### N7. 9th-generation reference ONLY (NOT the 10th gen) - what the missing "Wiper Arm/Nozzle Adjust" page looks like
Source: https://www.hocivic.com/wiper_arm_nozzle_adjustment-823.html (this site reproduces the 2012-2015 Civic service manual: "Turn the ignition switch to ON (II)", 2-Door/4-Door variants, opposed/crossing wipe arcs in the figure). Figure saved: assets/hocivic_9thgen_ref/ec3add827e1c3a4ae5d2f956d5512f54.png
- It gives auto-stop blade positions measured from the top of the cowl cover (4-Door: a = 72.4 mm, b = 25.6 mm) and washer spray targets (c = 133 mm above the top of the lower black ceramic area, d = 250 mm from windshield centre line). DO NOT use these numbers for the 2016 car; they are recorded only to show that the equivalent 10th-gen page ("Windshield Wiper Arm/Nozzle - Adjust", referenced by the PDF in N5) would contain the park-position dimensions. That 10th-gen page was not found online.

### N8. Blueprint (orthographic 4-view) found and downloaded
- https://the-blueprints.com/vectordrawings/show/13639/honda_civic_sedan - "Honda Civic sedan", "Model years 2016 - 2021", "Projections front, top, rear, side", "Scale 1:25", formats AI/EPS/PDF/SVG/DWG/DXF, price "$ 25.00 or 13 Credits" (paid vector). Watermarked preview images downloaded:
  - assets/blueprints/tb_wm_honda_civic_sedan_2016.jpg (1280x905, 4 views with dimensions 2700 / 4630 / 1798 / 141x printed) from https://www.the-blueprints.com/modules/vectordrawings/preview-wm/honda_civic_sedan_2016.jpg
  - assets/blueprints/tb_13639_mid.jpg (550x389) from https://www.the-blueprints.com/modules/vectordrawings/preview/13639-mid.jpg
- https://the-blueprints.com/vectordrawings/show/12598/honda_civic_sedan - older drawing "Model years 2015 - 2021", "Projections front, rear, side" only, note "The front and rear view have some perspective issues." $20. Previews: assets/blueprints/tb_wm_2016_honda_civic_sedan.jpg (1280x906), tb_12598_mid.jpg.
- getoutlines.com also lists a "2015 Honda Civic 10 Gen FC Sedan blueprint, 2015 - 2022" ($24, paid) - see https://getoutlines.com/sets/honda-civic-blueprints

### N9. IMPORTANT correction: the "1544 x 1097 x 130 mm (60.8 x 43.2 x 5.1 in)" glass envelope in the brief is a parts-catalogue shipping figure, not glass geometry
FACT (https://www.hondapartsnow.com/oem-2016-honda-civic-windshield.html, read 2026-12-01) - "Item Dimensions" given for the four 2016 Civic front-windshield part numbers, all of which are the same glass outline for sedan/coupe:
| Honda part no. | Description | "Item Dimensions" | "Item Weight" | 2016 fitment listed |
|---|---|---|---|---|
| 73111-TBA-A01 (replaces 73111-TEG-A01) | Front Windshield Glass Set | 52.0 x 43.3 x 1.3 in | 33.70 lb | 2 Door EX (Turbo), 2 Door LX (6MT/CVT), 4 Door EX, 4 Door EX (Turbo), 4 Door LX (6MT), 4 Door LX (CVT) |
| 73111-TBA-A11 (replaces 73111-TEG-A21) | Front Windshield Glass Set | **60.8 x 43.2 x 5.1 in** | 33.60 lb | 4 Door EX, 4 Door EX (Turbo), 4 Door LX (CVT) |
| 73111-TBC-A02 (replaces -TBC-A01, 73111-TEG-A31) | Front Windshield Glass Set | 60.2 x 38.5 x 2.1 in | 36.00 lb | 2 Door Touring (Turbo), 4 Door Touring |
| 73111-TBC-A11 | Glass Set, Front Windshield (Green) (Fuyao) | 61.4 x 38.1 x 2.1 in | 36.00 lb | 2 Door EX (Turbo), 4 Door EX |
INFERENCE: the four entries disagree with each other by up to 9 in in one direction and 5 in in another although they are one glass shape, and other parts on the same site show obviously carton-type numbers (passenger wiper arm 76610-TBA-A01 "36.1 x 11.1 x 9.4 inches, 4.40 Pounds"; driver arm "24.4 x 3.0 x 3.0 inches, 1.10 Pounds"). So 60.8 x 43.2 x 5.1 in must be treated as an unreliable logistics value. Note that the -A01 entry (52.0 in) is even SHORTER than the 57.75 in NAGS block width, so these fields cannot be used as upper or lower bounds either. The NAGS **block size 37.50 x 57.75 in (952.5 x 1466.9 mm)** (N3) is the trustworthy catalogue size; my blueprint-based estimates in section 3 agree with it and not with 1544 x 1097.
INFERENCE: base LX without Honda Sensing uses 73111-TBA-A01 (= NAGS FW04260, no camera bracket); LX CVT with Honda Sensing uses 73111-TBA-A11 (= NAGS FW04316, LDWS bracket). (6MT could not be ordered with Honda Sensing in 2016, and only -A01 lists 6MT.)

### N10. Other hondapartsnow "Item Dimensions" (catalogue/logistics values - indicative only)
- 76620-TBA-A02 driver blade: 37.8 x 7.1 x 7.1 in (carton). 76630-TBA-A02 passenger blade: 18.9 x 1.0 x 1.0 in, 0.30 lb.
- 76622-TZ3-A01 "Rubber, Blade (650MM)": 26.5 x 0.5 x 0.2 in, 0.20 lb, Material Rubber (-> replaced by 76622-TDK-J02). 76632-T6L-H03 "Rubber, Blade (450MM)": 19.9 x 0.5 x 0.3 in (-> 76632-T6L-H04).
- 76600-TBA-A01 driver arm: 24.4 x 3.0 x 3.0 in (620 mm long envelope), 1.10 lb. 76610-TBA-A01 passenger arm: 36.1 x 11.1 x 9.4 in, 4.40 lb (carton - ignore).
- 76505-TBA-A02 motor ("Motor Complete, Front", replaces 76505-TBA-A01): 12.7 x 6.1 x 4.0 in, 3.10 lb.
- 76520-TBA-A01 "Link Assy A" / "Wiper Motor Link" (the motor crank): **3.4 x 1.0 x 0.2 in (86 x 25 x 5 mm)**; if that is the real part envelope the crank centre-to-centre radius is well under 86 mm (ESTIMATE 45-60 mm) - but treat this catalogue field as indicative only.

### N11. 2016 Civic Sedan Owner's Manual (Honda, publication 00X31-TBA-6003 / "16 CIVIC 4D-31TBA6000")
Source PDF (593 pages): https://www.honda.ca/Content/ownermanuals/eBizPublication/A/OwnersManual/2015/09/30/21185c4fb3c10510VgnVCM1000009ba782cf____EN.pdf (Canadian-market edition of the same FC sedan; pages rendered to assets/owners_manual_2016/om_p-514.png (= printed p.513), om_p-515.png, om_p-516.png, om_p-161.png, om_p-162.png)
- FACT: the manual gives NO blade length anywhere (searched full text for "wiper blade"); blade lengths must come from the parts catalogue / fit guides.
- FACT p.513 "Changing the Wiper Blade Rubber": "While holding the wiper switch in the MIST position, turn the ignition switch to ON, then to LOCK. Both wiper arms are set to the maintenance position as shown in the image. Lift both wiper arms." => the car has a service ("maintenance") position because the parked arms/blades sit low at the cowl under the hood's trailing edge and cannot simply be lifted from park.
- FACT p.514-515: "Press and hold the tab, then slide the blade out from the wiper arm." "Pull the end of the wiper blade ... until it unfastens from the holder's end cap." "Insert the flat side of the new wiper blade onto the bottom part of the holder." Labels: Tab, Blade, End Cap At The Bottom, Blade Holder, Cap. => OEM blade = flat one-piece plastic blade holder (beam/"flat" type, not a multi-yoke conventional frame) with a slide-in refillable rubber and end caps, on a hook-type arm with a lock tab.
- FACT p.513 illustration: both blades swing the same way from park (tandem / parallel system).
- FACT p.160-161: wiper modes MIST / OFF / INT (or AUTO*) / LO / HI; "Automatic Intermittent Wipers*" with a "rainfall sensor" are "* Not available on all models" (rain sensor is a Touring feature; LX has plain intermittent). Washer: "the wipers sweep two or three more times".

### N12. Aftermarket fit guides (blade length + attachment)
- FACT Rain-X blade finder https://www.rainx.com/blade-finder/2016/Honda/Civic/ : "Position: Driver | Length (in.): 26\" | Arm Type: 9 X 3 Hook | US Part #: 5079281-2"; "Position: Passenger | Length (in.): 17\" | Arm Type: 9 X 3 Hook | US Part #: 5079283-2". NOTE the Rain-X guide lists a 17 in passenger blade (not 18): OEM passenger blade is 450 mm = 17.7 in, so some catalogues round down to 17 in and most round up to 18 in.
- FACT wiperbladesusa.com (N2): 26 in / 18 in, "9mm Small Hook 9x3"; all listed replacement products are beam blades.
- FACT search-result snippets (not opened): AutoZone lists "Bosch Envision 26 in Wiper Blade EN26", "Bosch Envision 18 in Wiper Blade EN18", "Duralast Flex 26 in Wiper Blade DLF26N" for 2016 Civic (https://www.autozone.com/ignition-tune-up-and-routine-maintenance/wiper-blade-windshield/honda/civic/2016); Walmart lists "Michelin Stealth Hybrid 26\"/18\" Wiper Blade Set" for 2016 Civic; Newegg MAXTEL listing: "Driver Side 26 in (650 mm) ... Passenger Side 18 in (450 mm)" for Civic 2016-2021. (autozone.com / windscreenwipers.co.uk could not be opened from this session.)
- INFERENCE: nominal aftermarket "26 in / 18 in" = 660 / 457 mm; the OEM Honda blades and rubbers are metric 650 / 450 mm (25.6 / 17.7 in). Use 650 and 450 mm for the stock geometry.

### N13. Previous-generation comparison (CivicX forum thread)
Source: https://www.civicx.com/forum/threads/anyone-else-misses-the-previous-windshield-wipers-configuration.7131/
- FACT (owner statements): the 9th-gen Civic used the opposed "butterfly" layout and the 10th gen reverted to what posters call the "standard configuration"; "_dc_: They changed it most likely because the previous gen Civic configuration left a large area at the top center of the windshield unswept. This is where the Honda Sensing camera is located, so it needs to be kept clear. That is my theory, anyways."; "syncro87: I was sad to see the 9th style wipers go away."
- Attached user-drawn schematics saved: assets/photos/civicx_7131_a.jpg (opposed layout sketch, pivots at both lower corners) and civicx_7131_b.jpg. These are owner sketches, not measured data.
- So: 8th gen (2006-11) AND 9th gen (2012-15) Civic = opposed; 10th gen (2016-21) = tandem (parallel, both blades sweep the same way). Consistent with the Honda service-manual illustration (N5), the owner's manual illustration (N11) and the linkage photos (N4).

### N14. 3D models located (URLs only; none downloaded - most need login/purchase)
- Sketchfab "Honda Civic Sedan EX 2016 3D Model" by vecarz (@heynic): https://sketchfab.com/3d-models/honda-civic-sedan-ex-2016-3d-model-c7ee1c618e1a44edbcf4be71d49df255 (high-detail commercial model, viewable in browser; same author sells it on RenderHub: https://www.renderhub.com/sky3ds/honda-civic-sedan-ex-2016)
- Sketchfab "2016 Honda Civic Sedan" by VeesGuy: https://sketchfab.com/models/1c8146e84c7a43068eed475db016ef5e/embed
- Sketchfab "2016 Honda Civic Sedan" by ninjamods (very low poly, 1.2k tris, Cities Skylines asset - not useful for glass geometry): https://sketchfab.com/3d-models/2016-honda-civic-sedan-12cfbdec29b5444eada9e73f6c21d925
- Sketchfab "Honda Civic Sedan" by blender aboba (free download; generation not verified): https://sketchfab.com/3d-models/honda-civic-sedan-eff1039487e349dfbae8ef3e1f050f65
- Sketchfab "Honda Civic" by fdlyt (free, CC-BY, 237k tris, with interior; generation not verified): https://sketchfab.com/3d-models/honda-civic-557740c36367423cb39c2d2b8f052319
- 3DExport "honda civic 2016 - 3d car model": https://3dexport.com/3d-model-honda-civic-2016-3d-car-model-316093
- Free3D (TAURUS3D) low-poly 2016 Civic sedan, $35 (1778 triangles - too coarse): https://free3d.com/3d-model/honda-civic-2016-4499.html
- CGTrader "2017 Honda Civic 3D Model Detailed Game Ready Sedan" ($40): https://www.cgtrader.com/3d-models/car/car/2017-honda-civic-3d-model-detailed-game-ready-sedan ; "Honda Civic Sedan Si 2017": https://www.cgtrader.com/3d-models/car/sport-car/honda-civic-sedan-si-2017
- TurboSquid "Sedan Honda Civic" ($49, year not stated): https://www.turbosquid.com/pl/3d-models/honda-civic-sedan-3d-model-2466576
- 3D CAD Browser "Honda Civic Coupe (2016)": https://www.3dcadbrowser.com/3d-model/honda-civic-coupe-2016 (coupe shares the sedan windshield per NAGS FW04260)
- Nothing found on GrabCAD or Hum3D for the FC sedan in these searches.

### N15. FMVSS 104 (regulatory baseline; no Civic-specific test report found)
- FACT 49 CFR 571.104 S4.1.2: "each passenger car windshield wiping system shall wipe the percentage of Areas A, B, and C of the windshield" - minimum percent wiped: Area A 80 %, Area B 94 %, Area C 99 % (https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.104). The angle table depends on overall vehicle width; for a car 68 in and wider (the Civic is 70.8 in) the table is: A = 18 deg left, 56 deg right, 10 deg up, 5 deg down; B = 14 / 53 / 5 / 3; C = 10 / 15 / 5 / 1 (verify the width bracket against the CFR text before use). Areas are counted only within the glazing 25 mm (1 in) inboard of the daylight opening (NHTSA interpretation, https://www.nhtsa.gov/es/interpretations/9194 and CFR text).
- NHTSA lab procedure TP-104-08 (wiped-area test using a vellum pattern of Areas A, B, C): https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/tp-104-08_tag.pdf
- NOT FOUND: any published FMVSS 104 compliance test report, wiped-area percentage or coverage figure for the 2016-2021 Civic. Honda self-certifies; the stock system therefore meets >= 80/94/99 % of A/B/C by certification, but no number is public.

### N16. Raw pixel measurements behind the blueprint estimates (my measurements; file assets/blueprints/tb_wm_honda_civic_sedan_2016.jpg, 1280x905)
- Scale: top view body from x = 39 to 831 px = 792 px for 4630 mm -> 5.846 mm/px; front view dimension line "1798" spans ~304 px -> ~5.9 mm/px. Side-view wheel centres are 462 px apart for 2700 mm -> 5.844 mm/px (consistent).
- Top view (x = fore-aft, y = lateral, centreline y = 631): windshield black outline on the centreline starts at x = 216 (front), light glass 243-338, mirror patch + top band 342-372. Off centre: y = 600: band 217-244, glass 248-349, patch 350-373; y = 580: band 220-246, glass 247-364, top band 368-375; y = 560: glass 252-370, band 371-378; y = 540: band 230-257, glass 258-371, band 375-380; y = 520: band 241-268, glass 274-326, side band 327-358.
- Top view lateral extents of the outline at fore-aft stations: x = 245: 516-742 (226 px); x = 255: 508-749 (241 px); x = 265: 505-~757 (252 px, widest = 1473 mm); x = 280: 504-751; x = 300: 506-751; x = 320: 511-747; x = 340: 515-742; x = 360: half-width 106 px; x = 368-372: half-width 103-104 px (-> 1204-1216 mm full).
- Front view: outline rows y = 103 (top) to 163 (bottom) = 60 px; widths: row 105: 199 px; 110: 208; 120: 218; 130: 228; 140: 236; 150: 243; 155: 249 px.
- Side view (4x enlarged crop): cowl point (240, 166), roof junction (379, 101) in original pixels -> 139 x 65 px.
- Linkage photo assets/bparts_linkage_5.jpg (500x375): driver pivot shaft at x = 92, motor-bracket centre hole at x = 170, far pivot shaft at x = 440, overall extremes x = 18 and 487.
- Park photo assets/photos/commons_FC_sedan_DC_14_topfront_parked.jpg (crop origin 300,330, 2x): lower glass corners at crop x = 130 (passenger) and 1300 (driver); driver blade from 350 to 910 (560 px for 650 mm -> 1.16 mm per crop px), arm joint at ~650, arm disappears under the hood edge at ~1000; visible part of passenger blade 120-290.
- Mid-sweep thumbnail (3x enlarged): lower glass corners at x = 240 and 620; passenger arm emerges at ~450, driver arm at ~565.

### N17. Honda specifications page (2016 Civic Sedan)
Source: https://hondanews.com/en-US/releases/2016-honda-civic-sedan-specifications-features (fetched with curl)
- FACT (all trims LX/EX/EX-T/EX-L/Touring identical): "Wheelbase 106.3 in", "Length 182.3 in", "Height 55.7 in", "Width 70.8 in", "Track (front/rear) 60.9 in / 61.5 in", "Overhang (front/rear) 35.2 in / 40.7 in".
- FACT exterior features: "2-Speed/Intermittent Windshield Wipers" - LX only; "Variable Intermittent Windshield Wipers" - EX, EX-T, EX-L; Touring: "Rain-Sensing".
- FACT "Curb Weight (6MT/CVT/*with Honda Sensing)": LX "2742 / 2751 / 2761*" -> Honda Sensing was offered on the LX (CVT).

### N18. Wikimedia Commons photo series (US-market FC sedans, Washington DC area) - file pages and original-file URLs
(only "(14)" could be downloaded at full size before the server began answering HTTP 429; 330 px thumbnails of the others are in assets/photos/)
- wipers mid-sweep: https://commons.wikimedia.org/wiki/File:Honda_Civic_Sedan_(FC)_Washington_DC_Metro_Area,_USA.jpg (2174x1449) -> https://upload.wikimedia.org/wikipedia/commons/e/e4/Honda_Civic_Sedan_%28FC%29_Washington_DC_Metro_Area%2C_USA.jpg
- wipers mid-sweep: ..._USA_(3).jpg (2005x1337) -> https://upload.wikimedia.org/wikipedia/commons/b/bd/Honda_Civic_Sedan_%28FC%29_Washington_DC_Metro_Area%2C_USA_%283%29.jpg
- high front view, wipers mid-sweep: ..._USA_(4).jpg (2102x1682) -> https://upload.wikimedia.org/wikipedia/commons/3/33/Honda_Civic_Sedan_%28FC%29_Washington_DC_Metro_Area%2C_USA_%284%29.jpg
- high front views, wipers parked: (5) https://upload.wikimedia.org/wikipedia/commons/d/da/Honda_Civic_Sedan_%28FC%29_Washington_DC_Metro_Area%2C_USA_%285%29.jpg ; (6) .../9/92/..._%286%29.jpg ; (8) .../6/6c/..._%288%29.jpg ; (9) .../1/1b/..._%289%29.jpg ; (10) .../1/11/..._%2810%29.jpg (2700x2160) ; (12) .../d/d7/..._%2812%29.jpg (2700x2160) ; (14) .../b/b1/..._%2814%29.jpg (saved)
- straight-on front, Japanese-market prototype (RHD - do not use for wiper layout): https://upload.wikimedia.org/wikipedia/commons/4/4f/Honda_CIVIC_SEDAN_%28FC%29_PROTOTYPE_%281%29.jpg (thumbnail saved as assets/photos/thumb320_commons_FC_sedan_prototype_front.jpg)
- Licence/author of these Commons files was not retrieved (API rate-limited) - check the file pages before reuse.
