# 2016 Honda Civic LX sedan (10th gen, FC1/FC2, US, LHD) - windshield and wiper research

Status: IN PROGRESS (file is written incrementally; later sections are appended as research proceeds).

Conventions used in this file
- "FACT" = read directly from a cited source (short quote or figure given).
- "INFERENCE" / "ESTIMATE" = my own reasoning or measurement from an image; never mix these with facts.
- Confidence labels: verified-by-multiple / single-source / estimated-from-image / not-found.

(Summary table is at the top once research is complete; see sections below for detail.)


---

## WORKING NOTES (raw, appended as found; consolidated summary table is added at the end of research)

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
- FACT hondapartsnow spec table for 76530-TBA-A01 (https://www.hondapartsnow.com/genuine/honda~link~comp~fr~wipe~76530-tba-a01.html): "Part Description: Wiper Transmission", "Other Names: Linkage Assembly", "Item Dimensions 26.8 x 6.9 x 5.6 inches" (= 681 x 175 x 142 mm; this is a packaged/carton envelope, so the assembly is <= ~680 mm long), "Item Weight 3.20 Pounds". Fits 2016-2021 Civic (all bodies incl. 4 Door LX) and 2019-2022 Insight.
- FACT b-parts used unit (from a 2016 Civic, VIN 2HGFC4B57GH305911 = coupe 2.0L; same part number 76530TBAA01): https://us.b-parts.com/auto-parts/front-body/wiper-transmission-2016-honda-civic-7807797 ; Hollander interchange 621-54645; applications "[2016-2021] HONDA Civic", "[2019-2022] HONDA Insight". Photos saved as assets/bparts_linkage_1..5.jpg (500x375).
- Small catalogue photos saved: assets/hpn_link_76530-TBA-A01.jpg, hpn_arm_driver_76600_*.jpg, hpn_arm_pass_76610_*.jpg, hpn_blade_*.jpg (400x300 thumbnails).

### N5. Honda service-manual excerpt (genuine techinfo.honda.com printout posted on CivicX forum)
Source: https://www.civicx.com/forum/attachments/wiper-motor-replacement-pdf.198968/ (5-page PDF, saved as assets/civicx_pdf/wiper-motor-replacement.pdf; header shows "http://techinfo.honda.com/rjanisis/pubs/sm/1/2/Contents/enu/61...", printed 2/12/2020).
FACTS read from the pages:
- "Wiper Arm Removal and Installation": NOTE "Before removal and installation, turn the wiper/washer switch ON to (LO) or (HI) position, then OFF to return the motor shaft to the park position." Arm nut torque: "29 N·m (3.0 kgf·m, 21 lbf·ft)" on each of the two arms. Steps reference a separate procedure "Windshield Wiper Arm/Nozzle - Adjust" (that page - which normally contains the park-position / blade-stop dimensions - is NOT in the PDF).
- Illustration of the car (viewed from front-left, above): both arms park with blades lying along the bottom of the glass, both arm heads to the vehicle-left side of their blades, i.e. a TANDEM (parallel, same-direction) system parked toward the passenger (right) side... (see inference note below).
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
INFERENCE: the four entries disagree with each other by up to 9 in in one direction and 5 in in another although they are one glass shape, and other parts on the same site show obviously carton-type numbers (passenger wiper arm 76610-TBA-A01 "36.1 x 11.1 x 9.4 inches, 4.40 Pounds"; driver arm "24.4 x 3.0 x 3.0 inches, 1.10 Pounds"). So 60.8 x 43.2 x 5.1 in must be treated as an unreliable logistics value. The NAGS **block size 37.50 x 57.75 in (952.5 x 1466.9 mm)** (N3) is the trustworthy catalogue size; my blueprint-based estimates in section 3 agree with it and not with 1544 x 1097.
INFERENCE: base LX without Honda Sensing uses 73111-TBA-A01 (= NAGS FW04260, no camera bracket); LX CVT with Honda Sensing uses 73111-TBA-A11 (= NAGS FW04316, LDWS bracket). (6MT could not be ordered with Honda Sensing in 2016, and only -A01 lists 6MT.)

### N10. Other hondapartsnow "Item Dimensions" (catalogue/logistics values - indicative only)
- 76620-TBA-A02 driver blade: 37.8 x 7.1 x 7.1 in (carton). 76630-TBA-A02 passenger blade: 18.9 x 1.0 x 1.0 in, 0.30 lb.
- 76622-TZ3-A01 "Rubber, Blade (650MM)": 26.5 x 0.5 x 0.2 in, 0.20 lb, Material Rubber (-> replaced by 76622-TDK-J02). 76632-T6L-H03 "Rubber, Blade (450MM)": 19.9 x 0.5 x 0.3 in (-> 76632-T6L-H04).
- 76600-TBA-A01 driver arm: 24.4 x 3.0 x 3.0 in (620 mm long envelope), 1.10 lb. 76610-TBA-A01 passenger arm: 36.1 x 11.1 x 9.4 in, 4.40 lb (carton - ignore).
- 76505-TBA-A02 motor ("Motor Complete, Front", replaces 76505-TBA-A01): 12.7 x 6.1 x 4.0 in, 3.10 lb.
- 76520-TBA-A01 "Link Assy A" / "Wiper Motor Link" (the motor crank): **3.4 x 1.0 x 0.2 in (86 x 25 x 5 mm)**, => crank centre-to-centre radius must be well under 86 mm (ESTIMATE 45-60 mm).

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
