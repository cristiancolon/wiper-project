# 04 - Regulations and standards that define wiper "coverage"

Status: complete for US / SAE / EU-UNECE / Japan; partial for China, Australia, India, Canada (see section 6 "Search log / not found").

Conventions
- **FACT** = taken from the cited primary text (short quotes in "..."; everything else paraphrased).
- **INFERENCE** = my own reasoning; never mixed into fact tables.
- Target vehicle: 2016 Honda Civic sedan (10th gen, US, LHD). Overall width is about 1 799 mm (70.8 in; see `01_vehicle_data.md` for the sourced figure) so the FMVSS 104 width class is "1730 mm or more" = **Table IV**.

---

## 1. United States - FMVSS No. 104 (49 CFR 571.104)

Source (primary, fetched 2026-12-01 through the eCFR versioner API, text as of 2026-11-01):
https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.104

### 1.1 What the rule requires (FACT)

| Clause | Requirement |
|---|---|
| S2 | Applies to passenger cars, MPVs, trucks, buses. |
| S4.1 | Each vehicle must have a power-driven windshield wiping system. |
| S4.1.1.1 | At least two frequencies or speeds. |
| S4.1.1.2 | One frequency of **at least 45 cycles/min** regardless of engine load and speed. |
| S4.1.1.3 | The highest and one lower frequency must differ by **at least 15 cycles/min**; that lower frequency must be **at least 20 cycles/min**. |
| S4.1.1.4 | Compliance may be shown under the conditions of sections 4.1.1 and 4.1.2 of SAE J903a (1966). |
| S4.1.2 | "When tested wet in accordance with SAE Recommended Practice J903a (1966)" each **passenger car** wiping system must wipe the percentage of Areas A, B and C given in the table, counted only inside "a perimeter line on the glazing surface 25 millimeters from the edge of the daylight opening". |
| S4.1.2.1 | Areas A, B, C are established "as shown in Figures 1 and 2 of SAE Recommended Practice J903a (1966)" using the angles of Tables I-IV. |

A "cycle" is a full out-and-back movement of the blade (J903 definition, section 2.2 below; Directive 78/318/EEC words it as "the forward and return movement of the wiper").

The wiped-area requirement applies to **passenger cars only**; MPVs/trucks/buses have only the frequency requirement in FMVSS 104.

### 1.2 Angle tables (FACT, verbatim numbers from 49 CFR 571.104)

Angles are in degrees, measured from the driver's eye range contour (see 1.3). "Left/Right" are plan-view angles, "Up/Down" are side-view angles.

**Table I - passenger cars of less than 1520 mm overall width**

| Area | Min % wiped | Left | Right | Up | Down |
|---|---|---|---|---|---|
| A | 80 | 16 | 49 | 7 | 5 |
| B | 94 | 13 | 46 | 4 | 3 |
| C | 99 | 7 | 15 | 3 | 1 |

**Table II - 1520 mm or more but less than 1630 mm**

| Area | Min % wiped | Left | Right | Up | Down |
|---|---|---|---|---|---|
| A | 80 | 17 | 51 | 8 | 5 |
| B | 94 | 13 | 49 | 4 | 3 |
| C | 99 | 7 | 15 | 3 | 1 |

**Table III - 1630 mm or more but less than 1730 mm**

| Area | Min % wiped | Left | Right | Up | Down |
|---|---|---|---|---|---|
| A | 80 | 17 | 53 | 9 | 5 |
| B | 94 | 14 | 51 | 5 | 3 |
| C | 99 | 8 | 15 | 4 | 1 |

**Table IV - 1730 mm or more (applies to the 2016 Civic)**

| Area | Min % wiped | Left | Right | Up | Down |
|---|---|---|---|---|---|
| A | 80 | 18 | 56 | 10 | 5 |
| B | 94 | 14 | 53 | 5 | 3 |
| C | 99 | 10 | 15 | 5 | 1 |

### 1.3 How Areas A, B, C are constructed (FACT from FMVSS 104 S3 + SAE J903 text)

FMVSS 104 S3 definitions used in the construction:
- **Daylight opening (DLO)**: "the maximum unobstructed opening through the glazing surface".
- **Glazing surface reference line**: the intersection of the glazing surface with "a horizontal plane 635 millimeters above the seating reference point" (J903a Fig. 1).
- **Plan view reference line**: (a) bench seats - a line parallel to the car centreline, outboard of the steering-wheel centreline by 0.15 x (half the shoulder room W3 minus the steering-wheel-centreline-to-car-centreline distance); (b) individual seats - a longitudinal line through the centre of the driver's seating position, or one placed so the geometric centre of the 95 % eye range contour lies on the driver's seat centreline.
- **95 percent eye range contour**: "the 95th percentile tangential cutoff specified in SAE Recommended Practice J941 (1965)" (the "eyellipse").
- "Seating reference point" replaces "H point" wherever the SAE documents say H point.

Construction (from the J903 text; wording of the May 1999 revision, section 4.1.1, which describes the same geometry as J903a Figs 1-2):
- Side view: the upper and lower boundaries of each area are the intersections with the glazing of two planes that are seen in side view as lines **tangent to the upper and lower edges of the eyellipse**, set at the "Up" and "Down" angles above and below a horizontal fore-aft reference line.
- Plan view: the left and right boundaries are the intersections with the glazing of two **vertical planes tangent to the left and right edges of the eyellipse**, set at the "Left" and "Right" angles from the fore-aft reference line.
- Only the part of each area that is not within 25 mm of the DLO edge (pillars, header, etc.) counts. The score is (wiped area inside the zone) / (zone area).

INFERENCE (geometry consequences for design):
- Area C (99 %) is a small window straight ahead of the driver: 10 deg left / 15 deg right / 5 deg up / 1 deg down for Table IV, measured from the tangents to the eyellipse (so the eyellipse's own width and height add to the footprint). Rough size, my estimate only: with an eye-to-glass distance of 0.6-0.8 m the angular part alone is about 0.3 m wide; in the up-down direction the footprint on the glass is stretched by the windshield rake (roughly 1/sin of the angle between the sight line and the glass), so a few degrees of elevation become one to several hundred millimetres along a steeply raked sedan windshield. It must lie essentially completely inside the driver-side blade's pattern. Exact size needs the J941 eyellipse and the Civic glass surface.
- Area B (94 %): 14 deg left / 53 deg right / 5 up / 3 down - a wide, shallow band reaching well onto the passenger side.
- Area A (80 %): 18 deg left / 56 deg right / 10 up / 5 down - the large zone; 20 % may stay unwiped (this is where upper corners and the "M" between the two arcs fall).
- The zones are asymmetric (far more to the right for an LHD car) because they are angular fields from the driver's eyes; glazing points on the passenger side at 50+ deg azimuth are far from the eye, so a degree there is a lot of glass.
- FMVSS 104 says nothing about the upper passenger-side corner or anything outside Area A. "Maximum coverage of the glass" is therefore a stricter self-imposed goal than the legal one; a design that maximises % of DLO will normally pass A/B/C as long as the lower-left (driver) A-pillar side and the zone around the driver's straight-ahead line are fully wiped.

### 1.4 Pending US rulemaking (FACT)

NHTSA NPRM, 91 FR (16 March 2026), Docket document 2026-05023, "Modernization of FMVSS No. 103 and FMVSS No. 104 To Accommodate ADS-Equipped Vehicles; Incorporation by Reference":
https://www.federalregister.gov/documents/2026/03/16/2026-05023/federal-motor-vehicle-safety-standards-modernization-of-fmvss-no-103-and-fmvss-no-104-to-accommodate
- Status: **proposed rule** (comments were due 15 April 2026). The eCFR text of 2026-11-01 still cites J903a (1966), i.e. not yet final as of that date.
- Would replace J903a (1966) by **SAE J903 (revised October 2024, "Ground Vehicle Windshield Wiper Systems")**, with Areas A/B/C "established as shown in Figure 6" of the new J903 and the eye range taken from J941 (2010); would update J942 (washer) to the 1999 edition; would delete the now-unused S3 definitions (glazing surface reference line, plan view reference line, shoulder room, 95 % eye range contour) and exempt vehicles without manual driving controls.
- NHTSA states it is **not** changing the frequency requirements or the wiped-area tables. So the 80/94/99 % numbers and the angle tables above stay.

### 1.5 NHTSA compliance test procedure TP-104

NHTSA Laboratory Test Procedure TP-104 (1996): https://www.nhtsa.gov/document/laboratory-test-procedure-fmvss-104-windshield-wiping-and-washing-systems
- FACT (from the data sheet excerpt returned by search): data sheet records percent wiped vs required A 80 %, B 94 %, C 99 %; wiper frequency "45 cpm minimum"; water flow "specified range of 50 to 100 in^3/min".

---

## 2. SAE J903 - Passenger Car Windshield Wiper Systems (recommended practice)

Official source (paywalled): SAE International; current edition J903_202410 "Ground Vehicle Windshield Wiper Systems" (28 Oct 2024): https://saemobilus.sae.org/standards/j903_202410-ground-vehicle-windshield-wiper-systems . The edition I could read is J903 MAY1999 "Passenger Car Windshield Wiper Systems" (which superseded J903c NOV1973).
I read the MAY1999 revision through a third-party upload (not downloaded, not redistributed); the points below are paraphrased from it. FMVSS 104 legally cites the 1966 "J903a" edition, which I could not access; the angle tables in FMVSS 104 itself are authoritative for the US.

### 2.1 Performance requirements in J903 MAY1999 (FACT, paraphrased)

| Item (J903 clause) | Requirement |
|---|---|
| Scope (1) | Passenger cars, light trucks and MPVs up to 4 500 kg GVW. |
| Vision areas (4.1.1, Table 1) | Single table (no width classes): **A 80 %** (L18/R56/U10/D5), **B 94 %** (L14/R53/U5/D3), **C 99 %** (L10/R15/U5/D1) - identical to FMVSS 104 Table IV. Areas exclude glass within 25 mm of the DLO edge. Vehicle at manufacturer's base design load. |
| Frequency (4.1.2) | (a) one of at least 45 cycles/min; (b) one of at least 10 and at most 55 cycles/min; (c) highest minus at least one lower frequency at least 15 cycles/min; obtainable regardless of engine speed/load. |
| Durability (4.1.3, 5.2.4) | Functional after **1 500 000 cycles** (300 000 at high, 1 200 000 at low; repeating 5.5 min wet / 0.5 min dry / park 0.1-1 min). |
| Strength (4.1.4, 5.3) | Withstand stall: arms/blades restrained 15 s at any position, at -30 and +55 C. |
| Temperature (4.1.5) | Operate from -30 to +55 C. |
| Windlift (4.1.6) | Blade element must keep contact with **at least 98 % of Area C** in each wipe direction at a relative air speed of 80 % of vehicle maximum speed but not over 160 km/h, at maximum frequency. |
| Water for wet test (5.2.2) | Evenly distributed spray of at least 820 cm^3/min (50 in^3/min); ambient 10-38 C. |
| Wiped-area evaluation (5.1) | CAD ("computer-based analytical tool capable of surface modeling") or a test buck; all work on the **exterior** glazing surface; areas compared in an **unwrapped (developed) view** of the windshield; the design pattern is evaluated **plus the growth due to wet windshield and high-speed operation** ("effective wipe pattern"). |

### 2.2 J903 terminology worth adopting (FACT, paraphrased)

- **Effective wipe pattern**: the part of the wet glass cleared when the blade goes through a cycle at the highest frequency (i.e. includes dynamic over-travel).
- **Cycle**: blade movement from one extreme of the pattern to the other and back.
- **Tandem pattern** (blades move in the same direction), **opposed pattern** (blades move in opposite directions), **single arm**, **single extending arm**.
- **Arc/arcuate arm**: fixed attitude between arm and blade (pure rotation).
- **Articulate** arm: dual-extension arm restrained at separate base points that lets the blade swivel near the outer end of the pattern, "thereby enlarging the overall wipe pattern".
- **Pantograph**: dual-extension arm that keeps the blade essentially parallel to its mid-stroke attitude.
- **Attack angle**: the angle at which the arm tip presents the blade to the glass, measured from the glass normal to the blade centreline, viewed from blade tip to heel (CCW positive).
- **Oversweeping**: blade travel beyond the wet high-speed pattern limits so that it hits mouldings/frame.
- **Flip over**: the lip of the rubber element reversing its lean when blade travel reverses.
- **Chatter, scalloping, ballooning, streaking, lace curtain, hazing, windlift**: wipe-quality defect names.
- **Heel / tip**: blade ends nearest / farthest from the pivot shaft.

---

## 3. European Union and UNECE

### 3.1 Which document says what (FACT)

- The EU wiper/washer requirement was Council Directive 78/318/EEC, then Commission Regulation (EU) No 1008/2010 (under the General Safety Regulation 661/2009), and since 6 July 2022 is in **Commission Implementing Regulation (EU) 2021/535, Annex IV** ("Windscreen wiper and washer systems"; Part 2 = technical specifications; applies from 6 July 2022, under Regulation (EU) 2019/2144). The technical numbers are unchanged between 1008/2010 and 2021/535 (points 2.1.2 and 2.1.3 of the new annex repeat the 98 % / 80 % requirements; confirmed from search excerpts of the EUR-Lex text, not from a full read).
  - 1008/2010: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32010R1008 (readable copy: https://www.legislation.gov.uk/eur/2010/1008/annex/III)
  - 2021/535: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32021R0535
  - 78/318/EEC (repealed; still the clearest statement of the geometry): https://www.legislation.gov.uk/eudr/1978/318/pdfs/eudr_19780318_adopted_en.pdf
- **UNECE Regulation No. 43** (safety glazing) is *not* a wiper regulation. It is cited because the EU rules define "vision area A" = R43 "test area A" (Annex 18, para 2.2) and "vision area B" = R43 "reduced test area B" (Annex 18, para 2.4) "without the exclusion of the area defined in paragraph 2.4.1" (1008/2010 Art. 2(13)-(14)). R43 text: https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-41-60 (not directly downloadable from this session). I read Annex 18 ("Procedure for determining test areas on windscreens of vehicles in relation to the 'V' points") of the 01 series as reproduced verbatim in Appendix A of the Australian instrument "Vehicle Standard (Australian Design Rule 8/01 - Safety Glazing Material) 2005 Amendment 3": https://www.legislation.gov.au/F2015L00981/asmade/2015-06-29/text/original/word (annex numbering can differ in later R43 revisions).

### 3.2 Requirements (FACT - Regulation (EU) No 1008/2010 Annex III; same numbers in 2021/535 Annex IV Part 2)

| Clause (1008/2010 Annex III) | Requirement |
|---|---|
| 1.1.2 | "The windscreen wiper field shall cover at least 98 % of vision area A". |
| 1.1.3 | "The windscreen wiper field shall cover at least 80 % of vision area B". |
| 1.1.4 | Both are assessed with the system running at the frequency of 1.1.5.1 (the 10-55 cycles/min setting), windscreen wet/soiled per the test procedure. |
| 1.1.5 | At least two sweep frequencies: one of **not less than 10 and not more than 55 cycles/min**; one of **not less than 45 complete cycles/min**; difference between the highest and a lower setting **at least 15 cycles/min**. Intermittent operation may be used to meet these. |
| 1.1.7 | When switched off the arms and blades must return to their position of rest. |
| 1.1.8 | Withstand stalling for at least 15 s (arms restrained at mid-cycle, control at maximum frequency). |
| 1.1.10 | If the rest position is not outside vision area B it must be possible to lift the blades manually off the glass for cleaning. |
| 1.1.11 | Operate 2 min on a dry windscreen at -18 C without degradation. |
| 1.1.13 | Must still meet the 98 % of area A requirement at maximum frequency in a relative air speed of 80 % of vehicle maximum design speed or 160 km/h, whichever is lower; "complete lift-off shall not be permitted" and no partial lift-off within area A. |
| 1.2.4 (washer) | Enough fluid to clear at least 60 % of vision area A. |
| 2.1.10.3 | The technical service may accept an alternative procedure, e.g. **virtual testing**, for the 98 %/80 % check. |
| Art. 2(5) | "wiper field" = the area(s) of the windscreen wiped by the blade(s) when the system operates under normal conditions. |

### 3.3 Geometry of vision areas A and B (FACT - Directive 78/318/EEC Annex IV and UNECE R43 Annex 18; both texts read and they agree)

V points (driver's eye reference points), relative to the R point (seating reference point), for a design seat-back angle of 25 deg. Sign convention: the directive refers to its own figure for positive directions; the Japanese transposition of the same table (section 4.1) spells it out as 68 mm **rearward** of R, 5 mm toward the **outboard** side of the vehicle from R, and 665 / 589 mm **above** R:

| V point | X (mm) | Y (mm) | Z (mm) |
|---|---|---|---|
| V1 | 68 | -5 | 665 |
| V2 | 68 | -5 | 589 |

Correction to X and Z for seat-back angles other than 25 deg (78/318/EEC Annex IV Table II; the table's two columns are dX then dZ):

| Angle (deg) | dX (mm) | dZ (mm) | Angle (deg) | dX (mm) | dZ (mm) |
|---|---|---|---|---|---|
| 5 | -186 | 28 | 23 | -18 | 5 |
| 6 | -177 | 27 | 24 | -9 | 3 |
| 7 | -167 | 27 | 25 | 0 | 0 |
| 8 | -157 | 27 | 26 | 9 | -3 |
| 9 | -147 | 26 | 27 | 17 | -5 |
| 10 | -137 | 25 | 28 | 26 | -8 |
| 11 | -128 | 24 | 29 | 34 | -11 |
| 12 | -118 | 23 | 30 | 43 | -14 |
| 13 | -109 | 22 | 31 | 51 | -18 |
| 14 | -99 | 21 | 32 | 59 | -21 |
| 15 | -90 | 20 | 33 | 67 | -24 |
| 16 | -81 | 18 | 34 | 76 | -28 |
| 17 | -72 | 17 | 35 | 84 | -32 |
| 18 | -62 | 15 | 36 | 92 | -35 |
| 19 | -53 | 13 | 37 | 100 | -39 |
| 20 | -44 | 11 | 38 | 108 | -43 |
| 21 | -35 | 9 | 39 | 115 | -48 |
| 22 | -26 | 7 | 40 | 123 | -52 |

Note on the correction table: the R43 Annex 18 table (01 series, as reproduced in ADR 8/01 Am. 3) is the same except for 1 mm rounding differences at a few angles. R43 values where they differ from the table above: 6 deg dX -176; 8 deg dZ 26; 17 deg dX -71; 23 deg dX -17; 24 deg dZ 2; 31 deg dZ -17; 35 deg dZ -31; 38 deg dX 107; 39 deg dZ -47. The Japanese Attachment 84 table matches the 78/318/EEC values. For current EU work use the R43 values.

**Vision area A** - area of the outer windscreen surface bounded by four planes extending forward from the V points (LHD):

| Boundary | Plane |
|---|---|
| Left | vertical plane through V1 and V2 at **13 deg to the left** of the X axis |
| Top | plane parallel to the Y axis through **V1**, inclined **3 deg upward** from the X axis |
| Bottom | plane parallel to the Y axis through **V2**, inclined **1 deg downward** from the X axis |
| Right | vertical plane through V1 and V2 at **20 deg to the right** of the X axis |

**Vision area B** - area of the outer surface that is **more than 25 mm from the outer edge of the transparent area** and bounded by:

| Boundary | Plane |
|---|---|
| Top | plane parallel to the Y axis through **V1**, **7 deg upward** |
| Bottom | plane parallel to the Y axis through **V2**, **5 deg downward** |
| Left | vertical plane through V1 and V2 at **17 deg to the left** of the X axis |
| Right | the plane **symmetrical to the left plane about the median longitudinal plane of the vehicle** |

(For RHD the left/right roles mirror.)

R43 Annex 18 wording (FACT, 01 series as reproduced in ADR 8/01 Am. 3): identical planes, numbered 1-8: test area A = plane 1 (3 deg up through V1), plane 2 (1 deg down through V2), plane 3 (13 deg left, LHD), plane 4 (20 deg right, LHD); for a single central driving position planes 3 and 4 are at 15 deg each side. Test area B = plane 5 (7 deg up through V1), plane 6 (5 deg down through V2), plane 7 (17 deg left, LHD), plane 8 (mirror image of plane 7 about the longitudinal median plane).
"Reduced test area B" (R43 Annex 18 para 2.4) = test area B minus: (2.4.1) test area A extended per Annex 3 para 9.2.2.1; (2.4.2) at the manufacturer's choice, upper opaque obscuration either bounded below by plane 1 and laterally by plane 4 and its mirror image, or bounded below by plane 1 within a 300 mm wide strip centred on the vehicle median plane (with a further 150 mm-based limit below plane 5); (2.4.3) lower opaque obscuration between plane 6 and a plane 4 deg down through V2 (plane 9); (2.4.4) a further obscuration region bounded by a horizontal plane through V1, plane 3, plane 7/the glass edge and plane 9; (2.4.5) "An area within 25 mm from the edge of the outer surface of the windscreen or from any opaque obscuration", which may not impinge on extended test area A.
The EU wiper rule defines vision area B as this reduced test area B **without** exclusion 2.4.1 - i.e. test area A stays inside vision area B.
R43 datum points (para 2.5): Pr1 forward of V1 and 7 deg above horizontal; Pr2 forward of V2 and 5 deg below horizontal; Pr3 forward of V1 and 17 deg to the left; plus their three mirror images.

INFERENCE:
- EU area A (98 %) is a compact driver-side window: 13 deg left / 20 deg right / 3 deg up / 1 deg down from the eye points. EU area B (80 %) is a full-width band symmetric about the car centreline, 7 deg up / 5 deg down.
- EU area B being symmetric about the vehicle centreline means the passenger-side mirror image of the driver's left limit is included. For maximum-coverage work this is the more demanding "wide" zone; FMVSS Area A (80 %) plays the analogous role in the US.
- The EU 98 % zone (area A) and the US 99 % zone (area C) are both small driver-ahead windows, defined differently (V points vs eyellipse tangents).

---

## 4. Other jurisdictions

### 4.1 Japan (FACT - primary text read, in Japanese)
- Safety Regulations for Road Vehicles, Article 45 (wipers) and the Announcement prescribing details, **Attachment 84 "Technical standard for wipers and washers of passenger cars etc."** (2005-03-31 edition): https://www.mlit.go.jp/jidosha/content/B084.pdf
- Applies to passenger motor vehicles (not 11+ seats, not two-wheelers, not vehicles under 20 km/h).
- 4.1.1 Frequency: maximum wiping frequency **at least 45 cycles/min**; minimum frequency **at least 10 cycles/min**; difference **at least 15 cycles/min**; blades return automatically to the initial position.
- 4.1.3 Wiped area: the wiped region must include **at least 98 % of area A and at least 80 % of area B**.
- 4.1.5 High-speed test at 80 % of maximum speed (**upper limit 120 km/h**): no unwiped residue from blade lift in area A, and the wiped region still includes at least 98 % of area A.
- 4.1.4 Low temperature: operate at least 2 min. Washer: enough to clean 60 % of area A.
- Areas (Appendix): V1 and V2 exactly as in section 3.3 (68 mm rearward, 5 mm outboard, 665 / 589 mm above the R point at 25 deg back angle, with the same correction table). Area A: vertical planes through V1-V2 at 13 deg toward the driver's side and 20 deg toward the other side of the vehicle centreline direction, plane through V1 3 deg up, plane through V2 1 deg down (limited to the light-transmitting part of the glass). Area B: vertical plane through V1-V2 at 17 deg to the driver's side, its mirror image about the vehicle centre plane, 7 deg up through V1, 5 deg down through V2, **excluding glass within 25 mm of the edge of the light-transmitting part**. An "eye point" pair (635 mm above the R point, two points 65 mm apart) is also defined for other tests.
- Net: identical in substance to the EU rule, except the 120 km/h cap.

### 4.2 China - GB 15085-2013 (FACT from seller abstracts/preview only; standard text not read)
- "Motor vehicles - Windscreen wiper and washer systems - Performance requirements and test methods"; replaces GB 15085-1994 and GB 11565-1989; technically based on 78/318/EEC. https://www.chinesestandard.net/PDF.aspx/GB15085-2013
- Wiper field must cover **at least 98 % of area A and at least 80 % of area B** (areas per the Chinese forward-field-of-vision standard referenced in the text); high-speed test at 80 % of maximum speed but not above 160 km/h; low-temperature test at -18 +/- 3 C. Frequencies not visible in the preview (expected to mirror the EU values; not verified).

### 4.3 Australia - ADR 16 "Windscreen Wipers and Washers" (FACT via AI-assisted extraction of the 5-page PDF; not parsed by me directly)
- https://www.infrastructure.gov.au/sites/default/files/migrated/vehicles/design/files/16.pdf (second-edition ADR text; passenger cars from 1 Jan 1973). ADR 42/04 "General Safety Requirements" carries a generic requirement that vehicles with a windscreen have a power-driven wiper.
- Mirrors FMVSS 104 for right-hand drive: at least two speeds; one at least 45 cycles/min; a lower one at least 20 cycles/min and at least 15 below the highest; tested wet, **areas A/B/C at 80/94/99 %**, constructed per SAE J903a (May 1966) "arranged opposite hand", ignoring glass within one inch of the daylight opening; angle tables identical to FMVSS 104 Tables I-IV with left and right swapped and width classes of under 60 in, 60-64 in, 64-68 in, 68 in and over.
- Treat as secondary confirmation that the FMVSS geometry is the historical "Anglo-American" method; check current ADR status before relying on it.

### 4.4 India (FACT from search excerpts only)
- IS 15804:2008 "Automotive vehicles - Windscreen wiping and washing systems" (M1): wiper field at least 98 % of vision area A (and, by the same 78/318/EEC-derived structure, 80 % of vision area B - the second figure not seen directly). IS 15802:2008 covers the wiping system for vehicles other than M1; AIS-045 covers three-wheelers. SAE 2024-26-0366 (file 03, A5.1) describes physical construction of the zones.

### 4.5 Canada (not verified)
- CMVSS 104 is understood to mirror FMVSS 104 (areas A/B/C); I could not retrieve the Canadian text or Technical Standards Document in this session.

### 4.6 Other standards (titles only; not read)
- SAE J198 (Feb 2025): wiper systems for trucks, buses and MPVs of 4 500 kg GVWR or more. SAE J942: passenger car windshield washer systems. SAE J941: motor vehicle drivers' eye locations (eyellipse). SAE J1050: describing and measuring the driver's field of view.
- ISO 9619 (passenger cars - windscreen wiping systems - test method) and JIS D 5710 (wiper arms and blades) are known to exist; searches returned no accessible text.

---

## 5. Comparison table (FACT rows from the texts above)

| Item | US FMVSS 104 (Table IV car) | SAE J903 (1999) | EU 1008/2010 / 2021/535 | Japan Attachment 84 |
|---|---|---|---|---|
| Driver primary zone | Area C: 99 % | Area C: 99 % | Vision area A: 98 % | Area A: 98 % |
| Intermediate zone | Area B: 94 % | Area B: 94 % | - | - |
| Wide zone | Area A: 80 % | Area A: 80 % | Vision area B: 80 % | Area B: 80 % |
| Zone origin | 95th-percentile eyellipse tangents (J941) | same | V1/V2 points from R point (R43 / 78/318/EEC) | V1/V2 points (same table) |
| Primary zone angles (LHD) | L10 / R15 / U5 / D1 | same | L13 / R20 / U3 / D1 | same as EU |
| Wide zone angles (LHD) | L18 / R56 / U10 / D5 | same | L17 / mirror of left plane about car centre / U7 / D5 | same as EU |
| Edge exclusion | 25 mm inside DLO (all areas) | 25 mm inside DLO | Area B only: more than 25 mm from edge of transparent area | Area B: 25 mm |
| High frequency | at least 45 cycles/min | at least 45 | at least 45 | at least 45 |
| Low frequency | at least 20 cycles/min, and at least 15 below the highest | 10 to 55, and at least 15 below the highest | 10 to 55, and at least 15 below the highest | at least 10, and at least 15 below the highest |
| High-speed/windlift | none in FMVSS 104 | contact on at least 98 % of Area C at 80 % vmax (max 160 km/h) | area A requirement still met at 80 % vmax or 160 km/h | 98 % of area A at 80 % vmax (max 120 km/h) |
| Evaluation surface | exterior glazing, wet | exterior glazing, wet, unwrapped view, pattern incl. growth | outer face, wet/soiled; virtual testing allowed | outer surface |

China GB 15085-2013 and India IS 15804 follow the EU column (98 % A / 80 % B); Australia ADR 16 follows the US column (mirrored for RHD).

INFERENCE - which zone set is "harder" for a maximum-coverage design on the Civic: the US wide zone reaches 56 deg to the right and 10 deg up from the eyellipse and needs only 80 %; the EU wide zone is narrower in angle on the driver side (17 deg) but symmetric and needs 80 % after removing a 25 mm rim. Both primary zones sit within roughly +/-20 deg of straight ahead and 1-5 deg around eye height. A design target of "100 % of every regulatory zone and maximum % of DLO" covers all jurisdictions at once.

---

## 6. Search log / not found

Primary texts actually read (parsed directly)
- 49 CFR 571.104 (eCFR API, version date 2026-11-01).
- Regulation (EU) No 1008/2010, full text incl. Annex III and appendices (legislation.gov.uk copy).
- Council Directive 78/318/EEC, OJ L 81, 28.3.1978 (legislation.gov.uk PDF), Annex I section 5 and Annex IV.
- UNECE R43 (01 series) Annex 18, as reproduced in ADR 8/01 Amendment 3 (legislation.gov.au Word file).
- Japan MLIT Announcement Attachment 84 (B084.pdf, Japanese).
- SAE J903 MAY1999 (read through a third-party upload; paraphrased, not stored).

Read only as abstracts / excerpts / AI-assisted extraction (lower confidence)
- NHTSA NPRM of 16 March 2026 (Federal Register page, AI-assisted extraction; consistent with the unchanged eCFR text).
- NHTSA TP-104 data sheet (search excerpt).
- Regulation (EU) 2021/535 Annex IV (search excerpts).
- ADR 16 (AI-assisted extraction of the PDF; the direct download failed twice).
- GB 15085-2013 (seller preview), IS 15804 / IS 15802 / AIS-045 (search excerpts).

Not found / not accessible
- SAE J903a (1966), the edition FMVSS 104 legally incorporates, and its Figures 1-2 (the drawings that show the eyellipse-tangent construction); SAE J903 Oct 2024 text; SAE J941 eyellipse dimensions (needed to actually construct Areas A/B/C: the eyellipse axes, centroid location relative to the SgRP as a function of seat-track travel and back angle). These are paywalled SAE documents. **Action for the project**: obtain J941 (or use the R-point/V-point method as a proxy) before computing US zone percentages.
- UNECE R43 from unece.org (Cloudflare challenge) and from EUR-Lex (HTTP 202 empty); an AI-assisted summary of the long EUR-Lex page returned wrong numbers and was discarded.
- CMVSS 104 / TSD 104 text; Korean KMVSS wiper article; ISO 9619; JIS D 5710; current legal status of ADR 16.
- NHTSA interpretation letters on single-arm wipers (nhtsa.gov not reachable from this session).
- 2016 Civic-specific inputs needed to place the zones (SgRP/R-point coordinates, design back angle, eyellipse location, DLO outline) are not in any regulation; see `01_vehicle_data.md`.
