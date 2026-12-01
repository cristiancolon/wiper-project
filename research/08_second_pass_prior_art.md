# 08 - Second-pass prior-art sweep (gaps left by files 02 and 03)

Status: COMPLETE for this pass (2026-12-01). Gaps that remain are listed in section 6.

Scope: fill the gaps listed in `02_wiper_mechanisms_and_patents.md` section F and `03_academic_literature.md` Part F,
and search specifically for prior art close to the project's leading design: one post, a primary arm carrying the
650 mm blade, the 450 mm blade on a forearm hinged near the arm tip, the fold steered by a drag link from a SECOND
CRANK PIN on the motor crank (so the fold depends on motor angle, not arm angle, and the outward and return strokes
differ).

Conventions (same as files 02/03)
- **[FACT]** = read in the cited source. **[EXCERPT]** = seen only as a search-engine excerpt of the source, not the
  full page. **[RECALL]** = from my own memory of a document I could not open in this session; treat as unverified.
- **[AI-READ]** = taken from an automated question-answering extraction of a web page (used for non-US patents after
  Google Patents blocked direct fetches); quoted strings are as returned by that tool. One such summary was caught
  contradicting the patent text (section 2.8), so treat AI-READ entries as leads to be re-read, not as verified.
- **[INFERENCE]** / **SYNTHESIS** = my reasoning.
- US patent text was read from the OCR text layer of the PDFs; non-US patents through Google Patents pages (machine
  translation). I did not study the drawings except where stated.
- Nothing here repeats an entry already in file 02 table B.1 or file 03 Part A unless new information was found; in
  that case the entry says "already in 02/03" and gives only the new part.

Contents
1. Documents the first pass could not obtain
2. Prior art closest to the articulated two-blade design
3. Published wiped-area percentages and pivot/arm optimisation
4. Linkage theory for a multi-lobed periodic function with pin joints only
5. Table of new patents and papers
6. Looked for and still not found
7. Implications for the design (my synthesis)
8. Source list

---

## 1. Documents the first pass could not obtain

### 1.1 Kratz et al., SAE 2014-36-0264 - located the thesis version; host not reachable from this session

- The SAE paper itself is still paywalled (6 pages, 23rd SAE Brasil congress, 30 Sep 2014). No slides or preprint found.
- **New: the paper is the conference version of a master's dissertation.** Sueli Kratz, "Estudo de otimizacao de um
  sistema limpador de para-brisa", Escola Politecnica da Universidade de Sao Paulo (unit 3, programme 3151), deposited
  2016, DOI **10.11606/D.3.2016.tde-21072016-102111**, landing page
  `https://teses.usp.br/teses/disponiveis/3/3151/tde-21072016-102111/` (the DOI resolves there). USP theses are open
  access, so the full text with the objective function, constraints and numbers should be downloadable. [FACT for
  title/DOI: scite.ai author record listing both works; co-author T. A. H. Coelho is the likely supervisor - not
  verified.]
- I could not read it: `teses.usp.br` reset the connection for `curl`, returned HTTP 400 to the scraping service and is
  outside the session's allowed domains for the fetch tool. **Action: someone with ordinary web access should download
  this PDF; it is the single most relevant unread document for the "optimised plain arms" baseline.**
- [EXCERPT] from the same record (abstract fragments shown by search engines): the work studies the wiper system as
  "item obrigatorio em todos os veiculos por ser um item de seguranca"; the method was "applied to an existent
  windshield wiper system of a domestic passenger car"; "the cleaning area was maximized as well as the mechanism has
  been optimized within the imposed limits by constrains"; the methodology "has proved to be a potential tool in
  developing new projects, since the early phases of vehicle development".

### 1.2 SAE J903 - an open national standard reproduces the old J903 text and figures

SAE J903a (1966), the edition FMVSS 104 cites, is still not available (not in the Public.Resource.Org "gov.law.sae"
collection on the Internet Archive, which does hold J942-1965, J902a-1967, J826 and J1100). However:

- **IS 7827 (Part I) - 1975, "Electrical wind screen wipers: Part I Wiper system" (Bureau of Indian Standards), free at
  `https://archive.org/details/gov.in.is.7827.1.1975`.** [FACT, read from the archive's OCR text] Its clause 4.2 and
  Appendix A reproduce the SAE J903 (early-1970s edition) drafting and evaluation procedure almost word for word:
  - "The design wipe pattern will be shown plus the growth due to wet wind screen, high speed system operation, and a
    relative air speed of 110 km/h. This growth should be determined experimentally. NOTE - Normally this growth is
    about 5 deg at each end of the wiped area."
  - "All calculations should be made in the unwrapped view." Lay out glass, DLO and "eyellipse as shown in Fig. 1 & 2
    and the areas A, B and C ... using the angles from Table 1"; develop the unwrapped view; transfer pattern and areas;
    "calculate the percentages of areas A, B and C that are wiped with design pattern plus growth".
  - Fig. 1 (side view): the glazing reference line is a horizontal plane **63.5 cm** above the "manikin H point with
    seat in rearmost position"; the up/down planes are tangent to the 95 % eyellipse. Fig. 2 (plan view): left/right
    planes tangent to the 95 % eyellipse, measured from the "plan view reference line"; for individual seats that line
    passes through "the geometric centre of the 95 percent eyellipse ... defined as the midpoint of the line
    connecting the geometric centre of each individual eyellipse" (left-eye and right-eye ellipses).
  - Only glass "not within 25 mm of the edge of the daylight opening (pillar, division bar, header, etc)" counts.
  - Rationale text (useful for understanding why the three areas exist): Area A "serves to optimize the design wipe
    pattern and minimize encroachment of pillars or headers ... recognizing the geometric characteristics of both
    tandem and opposed systems"; Area B is "a broad horizontal band ... permitting only minor interruption"; Area C
    "shall be 100 percent cleanly wiped ... This serves to control and restrict the location and size of peaks, moons,
    and the outboard angle of the left-hand blade."
  - Its table is one row set only (angles 18/56/10/5, 14/53/5/3, 10/15/5/1 - the same numbers as FMVSS 104 Table IV,
    with left and right exchanged for right-hand drive) with minima 80 / 95 / 100 % in the table and in Fig. 3 (the
    OCR of the running text reads "93" for B, probably a scan error) - i.e. not the FMVSS 80 / 94 / 99.
  - Other requirements: minimum frequency 30 cycles/min; endurance 500 h (about 200 000 cycles, light duty) or 750 h
    (about 700 000 cycles, heavy duty), later amended to 800 000 and 1 200 000 cycles; stall and temperature tests.
- IS 7827 (Part 3/Sec 1) - 1993, wiper arms [FACT]: "the force at the tip of the arm shall not be less than 28 grams
  per 25 mm length of wiper blade" (= 11.0 N/m - the same as the "1 oz per inch" rule in file 03 D1); arms are
  classified by length and by "bending angle" in 1 deg steps up to 16 deg.
  `https://archive.org/details/gov.in.is.7827.3.1.1993`
- NHTSA's own test procedure TP-104-08 (26 Jun 1996) was read in full [FACT]: it contains **no** eyellipse data - the
  laboratory is handed "a master windshield pattern containing AREAS A, B and C" supplied through the agency (in
  practice the manufacturer's pattern; every report in section 3 ticks "manufacturer's windshield pattern used: yes").
  The wiped outline is traced with a grease pencil at the highest wiper speed with 50-100 in3/min of water, "plus the
  growth due to the high speed operation and the 1 mph air flow". So compliance is checked against the car maker's
  own construction of the areas.

### 1.3 SAE J941 eyellipse - numbers

FMVSS 104 as in force cites J941 (1965); the March 2026 proposal would switch to J941 (2010) via J903 (2024) (file 04).
Both generations are given.

**(a) The original (Meldrum-based) eyellipse, in J941 from 1965 to the 1997 revision.**
Source: Manary, Flannagan, Reed, Schneider, "Development of an improved driver eye position model", SAE 980012 (1998),
open copy at `https://mreed.umtri.umich.edu/mreed/pubs/Manary_1998_980012.pdf` [FACT, read in full].
- Based on Meldrum's 1965 Ford study of about 2300 drivers in three convertibles with fixed seat-back angle.
- Inputs: SgRP, seat-track travel (two classes, 100-133 mm and over 133 mm) and design back angle L40.
- 95th-percentile eyellipse as J941 predicted it for the paper's 33 test vehicles (Table 4, "Eyellipse SAE"):
  **axis lengths X 199 mm, Y 105 mm, Z 86 mm; tilt 6.4 deg in side view; -5.4 deg in plan view**; mean centroid 914 mm
  behind the ball-of-foot point and 892 mm above the accelerator heel point.
- [INFERENCE] The mean seat height H30 of those 33 vehicles (Table 1) is 261 mm, so the old J941 centroid sits about
  **630 mm above the SgRP** at design back angles of 20-27 deg - consistent with the 635 mm reference plane used by
  J903/FMVSS 104 and with the "eye point 635 mm above the R point" used elsewhere (file 04).
- [RECALL, not verified in this session] The tabulated old axis lengths are 198.9 / 104.9 / 86.4 mm for seat-track
  travel over 133 mm and 173.8 / 104.9 / 86.4 mm for 100-133 mm; the 99th-percentile set is 268.2 / 148.9 / 122.2 mm.
  The rounded 199 / 105 / 86 above is the verified part.

**(b) The current eyellipse (J941 SEP2002; as far as I could establish the adjustable-driver-seat tables were not
changed in the 2008 and 2010 revisions, see the last bullet).**
Sources: search-engine excerpts of two secondary reproductions of the J941 tables - V. Bhise, "Ergonomics in the
Automotive Design Process" (CRC Press, 2012), ch. 3, and Appendix E of a French doctoral thesis (HAL tel-00948391) -
which agree with each other [EXCERPT]; the thesis host blocks automated access and the book is not open access.
- Centroid (vehicle axes: X rearward, Z up; mm):
  - **Xc = L1 + 664 + 0.587 (L6) - 0.176 (H30) - 12.5 t**
  - **Ycl = W20 - 32.5, Ycr = W20 + 32.5** (left and right eye; mid-eye at W20)
  - **Zc = H8 + 638 + H30**
  - L1 = X of the pedal/ball-of-foot reference point, L6 = horizontal distance from that point to the steering-wheel
    centre, H30 = height of the SgRP above the accelerator heel point, H8 = Z of the heel point, W20 = Y of the SgRP,
    t = 1 with a clutch pedal, 0 without. Note: Zc - (H8 + H30) = **638 mm above the SgRP**; X does not depend on the
    SgRP at all (it is driven by the steering-wheel position).
- Axis lengths, seat-track travel over 133 mm: **95th percentile X 206.4, Y 60.3, Z 93.4 mm**; 99th percentile X 287.1,
  Y 85.3, Z 132.1 mm. For track travel up to 133 mm the 95th X axis is 173.8 mm (Y, Z unchanged).
- Orientation: [RECALL, not verified in this session] the X axis is tilted **12 deg** downward toward the front in side
  view and the ellipsoid is not rotated in plan or rear view. (Manary's raw average over 33 vehicles was 9.3 deg side
  and 0.3 deg plan, so a side tilt of 9-12 deg and zero plan rotation is safe either way.)
- 2008/2010 changes [EXCERPT from the SAE record]: X referenced to the ball-of-foot reference point instead of the
  pedal reference point; for seats with more than 40 mm of vertical adjustment Z is taken 20 mm above the full-down
  H-point path instead of at mid-height; a "lower by about 20 mm and forward by 10 mm" centroid shift is stated for
  fixed (second-row) seats. NHTSA's NPRM: the J941 (2010) "terminology and values ... are not identical to those in
  SAE J941 (1965)".

**(c) What this gives the project.** [INFERENCE]
- Old vs new: the driver-side/left-right extent of the pair of eye ellipses shrinks from about 105 + 65 = 170 mm to
  60 + 65 = 125 mm, the vertical extent grows from 86 to 93 mm, and the centroid moves up a few millimetres (630-635 to
  638 mm above SgRP) and rearward. Areas built with the 2010 eyellipse are therefore slightly NARROWER and slightly
  TALLER than areas built with the 1965 one. Because the angles (up to 56 deg right) dominate the footprint, the
  difference on the glass is of the order of 20-40 mm at the side boundaries.
- Recipe for the simulation: place the mid-eye centroid 638 mm above the SgRP (635 mm for the 1965 construction) and
  at X from the formula; left/right tangents at Y = W20 -/+ (32.5 + 30.2) mm for the new ellipse (-/+ (32.5 + 52.5) mm
  for the old, ignoring its 5.4 deg toe); upper/lower tangents at about -/+ 47 mm about the centroid for the new ellipse
  (half of 93.4 mm, slightly more after the 12 deg tilt: the vertical half-extent of a 206.4 x 93.4 mm ellipse tilted
  12 deg is sqrt((103.2 sin 12)^2 + (46.7 cos 12)^2) = 50.5 mm), and -/+ 44 mm for the old one (sqrt((99.5 sin 6.4)^2 +
  (43.2 cos 6.4)^2) = 44.3 mm). The tangent points of inclined planes shift along the ellipse; for the small up/down
  angles of Table IV (1-10 deg) this changes the plane positions by only a few millimetres.
- For the Civic the missing inputs are still the SgRP, H30 and L6 (not published, file 01). Typical compact-sedan
  values (H30 about 250-270 mm, L6 about 550-600 mm) put the centroid about 940-970 mm behind the ball-of-foot point.
  **Check the constructed areas against the measured sizes in section 3.1**: for eleven cars the manufacturers' Area A
  is 0.60-0.85 m2, B 0.46-0.55 m2 and C 0.14-0.19 m2.

### 1.4 Valeo "from the wiper motor to the blade", Bosch handbook chapter, Mercedes 86 % - still not found

- Valeo/Valeoscope wiper technical handbook: searches for the title in three wordings returned only Valeo Service
  product pages and a 2014 Silencio blade catalogue. Not found.
- Bosch Automotive Handbook wiper chapter: no open copy or excerpt found in English or German. One small Bosch primary
  number turned up: the Bosch Motorsport "Wiper Direct Actuator" calibration sheet states a maximum wiping range of
  160 deg for that reversing drive [EXCERPT]. Partial substitutes for design rules: IS 7827 (1.2 above), the Valeo
  commercial-vehicle catalogue (file 02 D.1) and Wexco (file 03 D1).
- Mercedes-Benz primary source for "86 %": none. A German-language search surfaced only the hh-autos.com article
  that file 02 already judged unreliable; nothing on group.mercedes-benz.com or media.mercedes-benz.com. Status
  unchanged: an unsourced launch-era claim with unknown denominator.

## 2. Prior art closest to the articulated two-blade design

### 2.0 How this section was searched

- Google Patents page for GM US 5,119,524 (the first-pass "closest" patent): its backward citations, cited-by list and
  "similar documents" were read once, then Google Patents began answering HTTP 503 ("Sorry...") to this session after
  one call to its `xhr/query` endpoint, so most later reading used other routes.
- USPTO Patent Public Search full text (USPAT 1976-, USOCR 1920-1975 OCR, US-PGPUB) through a structured search
  provider, with BRS queries restricted to CPC B60S1/ (queries listed in section 6).
- Full text of US patents: `https://patentimages.storage.googleapis.com/pdfs/US<number>.pdf` (has an OCR text layer,
  even for 1950s patents) read with `pdftotext`. OCR of pre-1976 patents is noisy; reference numerals were checked
  against the surrounding sentences, not against the drawings (I did not view the drawings unless stated).
- Non-US documents: a browser-based scrape of the Google Patents page with a question-answering extraction
  (marked **[AI-READ]**: an automated summary plus quoted claim text, not my own line-by-line reading).

### 2.1 Headline result

**The idea "second blade hinged at the tip of the primary arm and swung by a link" is 37 years older than the GM
patent, and the GM patent is not alone in its own period.** The chain is:

| Year (priority) | Document | Second blade | What steers it | Reference frame of the steering |
|---|---|---|---|---|
| 1954 | US 2,787,018 Smith | lever bar pivoted at the outer end of an extension of the wiper arm | pitman rod to a bracket clamped at the wiper shaft | **body** (function of arm angle only) |
| 1969 | DE 19 07 386 Bosch | shorter blade hinged on the main blade's inner end | support arm pivoted on the body beside the wiper shaft | body [AI-READ] |
| 1987 | US 4,912,802 Valeo | short blade on a support pivoted to both arms of a non-parallel four-bar arm | the two arms themselves + one "further link" | **body** (both arm axes are body-fixed) |
| 1988 | US 5,079,794 = EP 0 349 503 Volvo (Lake) | blade pivoted at its centre on the arm tip | two parallel links to the drive housing (double parallelogram) | **body** |
| 1988 | FR 2 640 212 Valeo (Eustache) | secondary arm and blade hinged at the outer end of the main arm | toothed belt + pinion rolling on a body-fixed sector | body [AI-READ] |
| 1991 | US 5,119,524 GM (already in file 02) | secondary arm on a bell crank at the primary arm tip | drag link to a body anchor near the post | **body** |
| 1994 | FR 2 723 054 Peugeot/Citroen | outer arm section with its own blade, hinged on the inner section | toothed belt or bevel shaft from a frame-fixed pulley | body [AI-READ] |
| 2005 | KR 10-0757129 Hyundai | auxiliary blade on a slide member | link + guide driven by main and auxiliary arms | body [AI-READ] |
| 2006 | JP 2008-013006 Asmo | sub-blade fixed on the main arm of a four-bar arm whose coupler carries the main blade | the four-bar arm itself | body [AI-READ] |
| 2022 | FR 3 134 361 / US 2025/0263047 Forges de Belles Ondes | secondary blade under the main blade of a pantograph arm | second small pantograph | body |

In every one of these the fold angle is a single-valued function of the primary arm angle, because the steering link,
belt or gear is anchored to the vehicle (or to a second body-fixed arm). The secondary blade therefore **retraces on the return
stroke**. I found **no document in which the fold of a second, tip-hinged blade is driven from a second pin on the
continuously rotating motor crank** (or from any member whose phase differs from the arm's), i.e. none that combines
the Smith/GM articulated layout with a non-retracing cycle. That combination is, as far as this search reached, new.
(Limits of the search: section 6.)

The ingredients each exist separately:

- *Two pins on one motor crank* is ordinary practice: Stevens US 3,449,966 (1967) describes "a double rotary crank
  ... having a first crankpin ... and a second crankpin", each carrying its own link. Every
  centre-driven tandem linkage is of this kind (Dooner 2016; Chen 2023 in file 03).
- *Two cranks on one motor shaft, one for the sweep and one for a pattern-modifying joint*: Marchal US 4,790,046
  (1985; see 2.6) and Denso US 11,117,551 (2017; see 2.8). Marchal's is the only one of the two whose cycle does not
  retrace.
- *A blade whose out and return paths differ because it is carried on a coupler driven directly by the rotating
  crank*: Kato US 3,422,480 (1967) - new, see 2.3 - in addition to Marchal US 4,790,046 and Daimler DE 37 42 635
  (file 02).

### 2.2 Second blade hinged on the primary arm (new documents)

**N1. US 2,787,018 - S. J. Smith, "Windshield wiper", filed 6 May 1954, granted 2 Apr 1957.** Cited by GM '524 and
named in Lake '794 as the known art. https://patents.google.com/patent/US2787018A/en
- Mechanism [FACT, OCR text]: an ordinary oscillating carrier arm C2 carries the main blade W2. A spring clip 12
  clamps a rigid extension arm 16 to C2, reaching to a terminus 18 "adjacent to the outer reach of the wiper W2".
  "Pivotally mounted on the outer end 18 of carrier arm 16 on a pivot 21 is a lever bar 22 adapted to carry an
  auxiliary wiper blade 23." The lever bar has a tail 22' on the other side of pivot 21; a rod 15 (guided in a sleeve
  on the clip) runs from the tail back to a U-shaped bracket 28 slipped over the wiper shaft S and "firmly secured
  ... against movements about the axis of shaft S. The bracket 28, in effect, is a crank and the rod 15 is a pitman so
  that, as the carrier arm C2 is swung ... relative movement is imparted to the rod 15 to cause the lever bar 22 to
  swing about the axis of its pivot 21." The auxiliary blade swings between a position at about a right angle to the
  arm (arm upright) and a position extending the arm.
- To model: four-bar {ground: shaft S to bracket eye 27; arm S-21; lever tail 21-24; rod 24-27}. Fold = f(arm angle).
- Claimed benefit [FACT]: wipes "otherwise inaccessible portions, especially center portions" of wide, low
  ("full-vision"/"wrap-around") windshields; claim 2: an "auxiliary path radially outward of said arcuate path and
  extending through an angle of substantially 90 deg"; claim 3: the auxiliary path is "of varying width". Sold as a
  clip-on accessory.
- Relevance: this is the GM '524 kinematic chain, 37 years earlier.

**N2. US 5,079,794 - Jan Lake (Kungalv, Sweden), "Vehicle window cleaning arrangement", filed 12 Jun 1989, granted
14 Jan 1992; European family member EP 0 349 503 A1, applicant Volvo AB, priority 29 Jun 1988.**
https://patents.google.com/patent/US5079794A/en
- Mechanism [FACT]: rear-window wiper arm 5 on a shaft 6 that reciprocates through 180 deg, with a normal blade 7. "An
  additional wiper blade 9 is pivotally journalled on the arm 5, via a pivot connection 10 on the outer extremity of
  said arm. The pivot connection 10 is located on the centre point of the blade 9", and the blade is joined on either
  side of that pivot to two link arms 11, 12 whose inner ends are pivoted to the drive housing 3 at 15 and 16. The
  axes 10/13/14 and 6/15/16 "form the corners of two isosceles triangles, which are congruent" - "a double
  parallelogram system which eliminates the effect of dead" points when the arm passes through 180 deg. The second
  blade therefore stays horizontal whatever the arm angle.
- To model: blade 9 translates on a circle of radius = arm length; orientation constant.
- Claimed benefit [FACT]: the second blade "functions as an extension of the standard blade on both sides of the
  centre position", so "the whole width of a window whose width is several times greater than its vertical extension"
  can be cleaned. Its background states the general problem as leaving "the smallest possible area unswept" and
  describes Smith '018 as an additional blade "pivotally mounted at one end of the outer extremity of the wiper arm,
  such as to function as an extension of the standard wiper blade".
- Relevance: tip-hinged second blade, all links, two-link drive that survives a 180 deg sweep without a dead point (the
  duplicated parallelogram is a standard cure for the change-point of a single parallelogram).

**N3. US 4,912,802 - B. Raymond, Valeo Systemes d'Essuyage, "Screen wiper assembly", French priority 24 Dec 1987.**
Cited by GM '524. https://patents.google.com/patent/US4912802A/en
- Mechanism [FACT]: single wiper built as a four-bar arm: a driving arm on a first fixed axis, a freely rotating arm
  on a second fixed axis "substantially parallel to the first axis but offset", the outer ends joined by a link that
  carries the main blade. "The effective lengths of the two arms ... are different", so the link (and blade) turns
  relative to the line of the axes over the sweep. In addition, "a second wiper blade the length of which is much
  smaller than that of the first blade, the second blade being situated closer to the axes of rotation", sits on a
  support pivoted to both arms at intermediate points (a ball joint to a transverse extension of the second arm and,
  through a "further link", to the first arm; support and further link "form the branches of a 'compass'" that is
  acute in the bottom position and wider at the other extreme). "The orientation of the second blade with respect to
  the first blade is different between one extreme position of the sweep and the other."
- To model: two couplers across the same pair of rockers; second coupler is a dyad (support + further link).
- Claimed benefit [FACT]: "allows the swept area ... to be substantially increased"; in park both blades are parallel
  to each other and to the lower edge; at the other extreme the main blade is about 90 deg from park and the second
  blade lies at an angle to it.
- Relevance: two blades of unequal length on ONE arm assembly with link-controlled relative orientation, from a major
  supplier. The second blade is inboard (near the pivots), not at the tip.

**N4. US 4,641,390 - K. A. Michalke, Chrysler Motors, "Windshield wiper extension mechanism", filed 23 Sep 1985.**
Cited by GM '524. https://patents.google.com/patent/US4641390A/en
- Mechanism [FACT]: "a wiper arm and a drag arm" with "a three-link parallelogram arrangement": the outer end of the
  wiper arm is pivoted to a pair of parallel inner and outer links whose other ends carry a blade support link "such
  that the blade is maintained parallel with the wiper arm. The free end of the drag arm is pivotally connected to an
  intermediate point on the inner link." Result: the blade is "at a radially minimum location when ... at its rest or
  park position and a radially maximum location upon the blade traversing a predetermined arc". For single or
  coordinated double wipers.
- Relevance: all-link reach control (no gears, no slider) using a body-pivoted drag arm; one blade.

**N5. US 3,551,938 - S. Yonke, General Motors, "Articulated windshield wiper for flat front vehicles", filed 4 Sep
1968.** Cited by GM '524. [FACT] Two arms (one on the driven pivot, one on a second pivot) carry two blade holders
that are hinged to each other, with "a single wiper blade extending along substantially the entire length of both"
holders - a blade that bends at a hinge so the pattern's lower edge follows the lower glass edge. Relevance: a
two-segment carrier steered by two body-pivoted arms. https://patents.google.com/patent/US3551938A/en

**N6. US 3,525,115 - H. Zoltok, "Windshield wiper assembly", filed 12 Apr 1968.** [FACT] "An auxiliary wiper blade
mounted to the main wiper arm below the main blade of a pantograph wiper assembly in order to clean the area below
and unswept by the main wiper blade." Rigid mounting; bus-type. Same idea with its own small pantograph: Forges de
Belles Ondes FR 3 134 361 A1 / US 2025/0263047 A1 (priority 12 Apr 2022) [FACT, abstract]: "A secondary wiper blade
..., placed beneath the main wiper blade ..., is mounted on the pantographic arm ... by means of a pantographic
device that is intended to offset the secondary wiper blade".

**N7. US 2,827,653 - J. B. Dyer and P. H. Rutherford, General Motors, "Windshield wiper apparatus", filed 31 Aug
1953.** [FACT] Wrap-around windshield: main blades plus "bevel gear driven ... auxiliary blades" whose pivot
"substantially bisects the angle between the front and side portions"; in park "the main blade will be positioned
against the cowl ... and the auxiliary blade will be positioned against the main blade". Gears, not links; noted
because of the stacked park, which is how the project's articulated design also parks.
https://patents.google.com/patent/US2827653A/en

**N8. Passive or cam-steered second blades (for completeness).** US 2,775,780 Pisano (1953): "complemental blades",
the secondary one "weighted" (gravity-steered). US 2,629,891 (S. H. Greene, "Full sweep windshield wiper", filed 18 Mar 1950): auxiliary
blade on a rod sliding in a tubular arm beside the main blade, pulled by a wire from "a pattern cam corresponding in
shape to the contour of the windshield" at reduced scale (about 1:2) - the earliest cam-profiled reach I found, and
the conceptual ancestor of GM US 4,570,283 in file 02. KR 10-0757129 B1 Hyundai (priority 20 Oct 2005) [AI-READ]:
rear-window main arm + auxiliary arm + connector; main blade on a first slide member, "auxiliary blade" on a second
slide member moved linearly by a link and guide to wipe the area seen in the interior mirror.

### 2.3 Different outward and return paths, links only (new documents)

**N9. US 3,422,480 - Masumi Kato (Japan), "Windshield wiper apparatus", filed 30 Nov 1967, granted 21 Jan 1969
(CPC B60S1/3409).** https://patents.google.com/patent/US3422480A/en
- Mechanism [FACT, OCR text]: "a crank arm 2 having a pin 3 at its outer end. A wiper arm 7 is pivotally connected at
  one end to the pin 3 and has a wiper blade 8 rigidly fixed to the other end thereof. A pin 4 is mounted on the body
  ... and provides a pivotal axis for an oscillation lever 5. At the outer end of the lever 5 is mounted a pin 6 by
  means of which the lever 5 and the wiper arm 7 are pivotally connected." So the wiper arm IS the coupler of a
  crank-rocker and the blade sits on the coupler extension beyond the rocker joint. Link rods 12, 13 copy the motion
  of pin 3 and of the lever to a second identical wiper. Variant (Fig. 4): the crank pin rides on a slide on the
  crank and is guided by a body-fixed cam groove, to shape the loop. No dimensions are given.
- Stated behaviour [FACT]: the blade "is moved along different paths in the first and the second halves of the
  wiping movement in every revolution of the crank arm"; it "produce[s] a wiped ... area of quasi-fan-shape during
  one half ... and ... a wiped area of different quasi-fan-shape during the other half"; "both ... when combined ...
  form a quasi-rectangular region"; "the lower end of the blade describes a loop"; the blade is "substantially
  vertically lifted in the initial stage of the forward movement".
- Claimed benefits [FACT]: "a wiped area wider or greater than that obtainable from the conventional wiper apparatus
  which utilizes the wiper blades of the same length"; and, because the blades "are not merely turned over at the
  opposite ends ... but, instead, describe loops", "a highly reduced amount of impact load and ... noise".
- Relevance: the earliest explicit statement I found of the project's central trick (the union of two different
  half-cycles from a continuously rotating crank, links only). It is the patent counterpart of the Karakus and Tanik
  2018 coupler-blade paper in file 03. Open question it raises for us: Kato claims quieter reversal, but a blade that
  loops does not flip its lip in the usual way (see section 7).

**N10. US 6,272,717 B1 - Saraydar, "Single pivot windshield wiper attachment apparatus", filed 22 Apr 1999
(continuation-in-part of US 5,946,765).** [FACT] A pivot arm on the drive-arm attachment carries "a pair of wiper
elements such that each ... moves over a corresponding first arcuate path when the drive arm is rotated in a first
direction and ... a corresponding second arcuate path when the drive arm is rotated in an opposite direction"; the
rocking is produced by blade friction and limited by a stop. Relevance: direction-dependent (non-retracing) paths
obtained passively; it shows the union-of-two-strokes idea in a retail accessory, with the caveat stated in the patent
that the paths "may include numerous random paths which are dependant upon the material and friction".
https://patents.google.com/patent/US6272717B1/en

### 2.4 Other link-only pattern modifiers found on the way

- US 4,707,876 Magneti Marelli (1985) [FACT, abstract]: a lever on the operating shaft articulated to the wiper arm,
  plus "a rocker link pivotally connected to the lever and articulated ... about an eccentric pin fixed relative to
  the operating shaft"; "enables the wiping angle covered by the arm to be increased" and lets a single arm park
  horizontally. A pin-jointed angle amplifier at the arm head (compare Denso US 5,920,948 in file 02).
- US 6,591,444 B1 Mitsuba (Hoshino, priority 13 Sep 1999) [FACT, abstract]: main wiper arm pivoted on the body; a
  first link pivoted on the arm at an intermediate point, a second link from it to the driven wiper shaft - a four-bar
  arm drive whose stated purpose is to "regulate overrun of a wiper arm".
- US 4,621,389 Marchal (Grare, French priority 6 Apr 1984) [FACT, abstract]: main arm with a rocker at its tip and an
  auxiliary arm to a second clevis pin - the hardware family of Marchal US 4,790,046 (file 02 P25); this one is about
  letting the two-arm assembly lift off the glass.
- US 3,599,270 Nissan (Mori, filed 4 Feb 1970) [FACT, abstract]: "quadric chain mechanism" in which "a rotatable crank
  arm and a rotatable guide arm ... hingedly connected by a rod" draw a "nearly trochoidal" path for the blade centre
  while the blade stays "perpendicular or nearly perpendicular to the horizontal"; "sweeping practically the total
  area of the windshield". A second Nissan patent beside US 3,590,415 (file 02 P34), this time with links instead of a
  belt.
- US 7,003,845 B2 Honda (Kagawa, Japanese priority 15 Nov 2002) [FACT]: one-piece cranked arm - the pivot shaft is
  "displaced towards a center of the windscreen from an edge", a lever runs from it out past the edge and the wiper
  arm is fixed to the lever "so as to form and maintain an acute angle"; object "a larger wiping area with a simple
  construction". (Answers file 02 gap F.12: there IS a Honda coverage patent, but it is a rigid offset arm, not a
  linkage.)
- US 5,009,459 General Motors (H. W. Charles, "Wiper system for raked windshield", appl. no. 497,172, granted 1991)
  [FACT, abstract]: "two ... fixed length wipers are
  oscillated about pivot points located midway along the side edges of the windshield", giving "a larger area wipe
  pattern ... than ... equivalent length wipers mounted in conventional locations"; pivots under the door-mirror
  housings. A layout not in file 02's taxonomy (side-edge pivots).
- US 3,453,679 (D. O. Thorlakson, filed 5 Sep 1967) [FACT, abstract]: sprung blade-to-arm swivel so the blade wipes more "of the
  outboard wing portions"; same class as VW DE 25 13 273 (file 02 P24).

### 2.5 Non-US two-blade articulated arms (new documents)

All four entries below were read through the automated page extraction **[AI-READ]**; the quoted sentences are from
the Google Patents abstract or claims as returned by that extraction.

**N11. FR 2 640 212 A1 - J.-P. Eustache, Valeo Systemes d'Essuyage, "Windscreen wiper with a developing wiper
element" (essuie-glace a element d'essuyage a developpement), priority 9 Dec 1988.**
https://patents.google.com/patent/FR2640212A1/en
- Mechanism: "a main arm 1 pivoting about a spindle 2 ... carrying a main windscreen wiper element 3, a secondary arm
  4 carrying a secondary wiper element 5 which can rotate relative to the main wiper element 3 and one end of which is
  close to the outer radial end of the main wiper element"; "a rotation rod 12 for the secondary arm ... is secured to
  the outer radial end of the main arm". Drive: toothed wheel 13, toothed belt 14, second toothed wheel 15 and a
  pinion 16 rolling on "a fixed notched sector 17 centred on the axis of rotation 2 of the main arm".
- To model: fold angle = k x (arm angle) + constant (belt and gear ratio from a body-fixed sector).
- Claimed benefit: "permet d'augmenter sensiblement la surface essuyee dans le coin oppose a l'axe 2, sans entrainer
  d'augmentation sensible de l'encombrement des bras".
- Relevance: same inventor as the Marchal figure-8 patent; this is the project's arm layout (tip-hinged secondary
  blade that unfolds toward the far corner) from the largest wiper supplier, but belt/gear-driven and body-referenced.
  Cites US 2,644,187 (Lacy, filed 1947: a supplemental sprung support on the main arm with the wiping means loosely
  mounted) and Smith US 2,787,018.

**N12. FR 2 723 054 A1 - A. Denis, Automobiles Peugeot + Automobiles Citroen, "Front or rear windscreen wiper
mechanism", priority 27 Jul 1994.** https://patents.google.com/patent/FR2723054A1/en
- Mechanism: "a wiper arm with two linked sections (3 & 4). The first part (3) ... which carries a wiper blade (7) is
  driven in oscillating rotation around an axis (X-X'). The second part (4) of the arm, carrying a second wiper blade
  (5), is linked to the first part ... by means of the pivot (6)." An "additional mechanism drive (8) ... mounted on
  the outer end of the drive shaft" (toothed belt over two pulleys, or a shaft with bevel gears; the first pulley is
  fixed to the frame) keeps "the second part of the wiper arm ... in a vertical position during the range of
  rotational positions occupied by the first part ... and [parks it] also in a vertical position".
- To model: second section translates on a circle (constant orientation), like Volvo N2 but with a belt.
- Claimed benefit: "significantly increases the swept area". Cites Zoltok, GM '938, Toyota EP 0 231 580 and N11.

**N13. JP 2008-013006 A - A. Maruyama, Asmo, "Wiper system", priority 4 Jul 2006.** Cites GM '524.
https://patents.google.com/patent/JP2008013006A/en
- Mechanism: four-bar arm - "a main arm 10 installed onto a pivot axis 3; a sub-arm 20 which rotates around a support
  axis 4; a connecting member 30; and a wiper blade 40 which is connected to the connecting member 30" and changes
  posture as the main arm turns. "A sub-blade 50 is provided, on the main arm 10 ... on a base end of the wiper blade
  40 in the longitudinal direction", with its axis "at an obtuse angle" to the main blade's axis in the stop position
  so that the pair follows the convex lower edge of the glass. One motor.
- Claimed benefit: "the blade length can be increased as a whole by the wiper blade and the sub blade".
- Relevance: two blades whose relative angle changes through the stroke, on one four-bar arm, in the 2000s Asmo
  four-bar family (file 02 P27, P39).

**N14. DE 19 07 386 A1 - Koch, Kolb, Mainka, Ulbrich, Robert Bosch GmbH, "Scheibenwischer fuer Fahrzeuge", priority
14 Feb 1969.** Cited by GM '524. https://patents.google.com/patent/DE1907386A1/en
- Mechanism (claims, German): "dass an dem der Schwenkachse zugekehrten Endabschnitt des Wischblatts ein kuerzeres
  Zusatzwischblatt angelenkt ist, das derart gefuehrt ist, dass die beiden Wischblaetter beim Wischen verschiedene
  Winkelstellungen zueinander einnehmen"; "dass das Zusatzwischblatt an einem Tragarm sitzt, der neben einer
  Antriebswelle fuer den Schwenkarm an der Karosserie des Fahrzeugs drehbar gelagert ist". I.e. a shorter additional
  blade hinged to the INNER end of the main blade and carried by a support arm pivoted on the body beside the wiper
  shaft; the angle between the two blades closes on the out-stroke and opens on the return, and the additional blade
  wipes a field adjoining the main one.
- To model: four-bar {body; wiper arm + main blade; additional blade; support arm}.

**Others in the same citation cluster.** EP 1 092 602 A1 (H. A. Karramanoukian, priority 13 Oct 1999): "a hinged
portion (19) attached to the free end (27) of the wiper"; "a mechanical transmission system ... transmit[s] the
rotary motion of the arm (24), relative to the vehicle body, to the hinged portion ... whereby the hinged portion ...
rotates in the opposite sense to the main wiper arm"; retrofit; cites Smith, Volvo, N11, GM '524 and N12. DE 32 20 501
A1 (Schloer, Schmieder; Daimler-Benz, priority 29 May 1982): "a shorter additional wiper blade which extends in
parallel with the wiper blade and is displaceably mounted ... in the area of its free end and can be displaced via a
control which is dependent on the angle of swing" (push-pull cable from a cam at the wiper drive, spring-returned).
Toyota EP 0 231 580 A2 / EP 0 235 434 A1 (priority 3 Sep 1985/86): two-part "stretchable" arm folded by rack and
pinion (or bevel gears / belt) from a separate actuator for concealed parking - violates the one-motor constraint.
KR 10-0757129 (see N8). JP 2021-049796 A (Kobelco, 2019, construction machinery) and US 2023/0373443 (Webasto, roof
sensor cleaning) cite GM '524 but were not opened.

### 2.6 Correction to file 02: Marchal US 4,790,046 already uses two angularly offset crank pins

File 02 (P25) records that Marchal's main and auxiliary arms are "driven with an angular phase offset" but not how.
Re-reading the saved PDF (`assets/patents/US4790046A.pdf`) [FACT]:
- The motor drives one continuously rotating crank 27 on shaft 28. Its crank pin (articulation 26) drives a first
  crossed-rod four-bar device Q1 (two connecting rods 14, 15 meeting on a pin 18, lever component on shaft 22) that
  oscillates the MAIN arm 4.
- A second crank 36 "is rigid with the crank 27 in such a way that the angle g ... between the median lines of the
  crank 27 and the crank 36 remains constant"; alternatively its pin "could be supported by a further radial arm
  rigid with the crank 27, but angularly offset". It "describes a circular path having the same radius" and drives an
  identical second device Q2, whose output is a hollow shaft 41 coaxial with the main-arm shaft carrying a small crank
  50 with "the articulation pivot 11" of the auxiliary arm 9.
- The auxiliary arm 9 runs from pivot 11 out to the rocker at the tip of the main arm; the rocker carries the blade.
  "The two alternating movements of the main arm and the articulation ... pivot of the auxiliary arm preferably have
  the same amplitude and are angularly offset by an angle which is substantially equivalent to half of the angular
  amplitude."
- Result stated: the blade follows "a first path during an outward stage ... and a second path, which differs from
  the first path, during a return stage"; blade ends trace "a curved and flattened figure 8".

**So the principle "a second pin on the motor crank, at a fixed angular offset, drives the member that steers the
tip joint, and that is what makes the out and return paths differ" is Marchal (French priority 4 Jan 1985).** What
Marchal steers is the radial position of ONE blade, through a second body-pivoted rocker coaxial with the arm. The
project's six-bar steers the fold of a SECOND blade and takes the drag link straight from the second crank pin to the
forearm, omitting Marchal's second four-bar and coaxial shaft (two fewer links). See section 7.

### 2.7 Six-bar, eight-bar, dwell and "two kicks per revolution" searches

- USPTO full text (granted patents 1920-2026), CPC B60S1/ AND ("six-bar" OR "six bar" OR "eight-bar" OR "eight bar" OR
  Stephenson OR "Watt linkage" OR "dwell mechanism" OR "dwell linkage" OR "coupler curve" OR "coupler point"): 11
  hits, none about a wiper linkage (washer nozzles, filler devices, a rail-vehicle pneumatic drive). **Wiper patents do
  not use the textbook vocabulary**; the same mechanisms appear as "four-joint", "articulated", "drag link",
  "pantograph", "cross-over linkage" (file 02 gap F.11 is therefore a vocabulary gap, not a technology gap).
- Structurally, by Gruebler count, these already-documented wipers ARE six-bars or more: any tandem drive (crank, two
  rods, two rockers, frame = Watt/Stephenson six-bar; Dooner 2016 says so explicitly, file 03 A1.8); Smith, Volvo,
  GM '524 and Bosch DE 19 07 386 are an oscillating arm plus a dyad to ground (with the crank and rod: a six-bar);
  Marchal adds a second drive stage, a coaxial rocker, an auxiliary arm and a tip rocker to that; Mitsuba US 6,065,179
  is described in file 02 as a six-link.
- Dwell: no wiper patent or paper found that uses a coupler-curve dwell six-bar to hold a blade (or a fold joint)
  stationary for part of the cycle. Intermittent wiping is done electrically (Kearns) and park by variable-throw
  cranks (file 02 C.5).
- "Two kicks per revolution" from links only: the patents that need a double-frequency motion all use gears or cams
  (file 02 P1, P2, P6, P7: planetary or rack at 2x; "about two revolutions per half cycle"). The one links-only
  double-frequency device found is the trochoid family (Nissan US 3,590,415 with a belt; Nissan US 3,599,270 with a
  "quadric chain"), where the second harmonic comes from a counter-rotating crank, i.e. from a 1:-1 or 2:1 rotation
  that the linkage transmits rather than generates. Theory for generating it with pin joints alone is in section 4.
- **Exception worth using: the dead-centre (toggle) doubler.** A rod-and-lever pair that is swung symmetrically THROUGH
  its aligned position moves its output the same way on both sides of alignment, i.e. the output is an even function
  of the input swing and therefore runs at twice the frequency. Denso US 11,117,551 states it exactly: the lift
  crank's range "includes an intermediate point including a dead center", so for one to-and-fro of the shaft "the
  second driving lever reciprocally swings twice" (2.8). SWF US 5,181,293 (file 02 P15) uses the same effect for one
  lift per sweep. Denso applies it to a reversing motor shaft, but nothing prevents hanging the toggle pair on any
  first-harmonic rocker of a one-way-motor linkage (for example on the primary arm itself or on a relay lever driven by
  the first rod). Cost: two links per doubling; the price is the usual toggle behaviour (very high force gain and
  backlash sensitivity at alignment, zero output velocity there). [INFERENCE for the transfer to a one-way motor.]


### 2.8 Late additions: one motor, two cranks (Denso 2017), an earlier Marchal, and overlap sequencing

**N15. US 11,117,551 B2 - Okada, Sugimoto, Suzuki; Denso, "Wiper device for vehicle", Japanese priorities 10 Jan,
1 May and 28 Nov 2017; PCT filed 26 Dec 2017; granted 14 Sep 2021 (CPC B60S1/245, /36, /3409, F16H21/40, F16H37/12).**
PDF saved. https://patents.google.com/patent/US11117551B2/en
- What it is [FACT, read from the PDF text]: the single-drive-source version of the Denso two-actuator "wiping range
  enlargement" wipers that file 02 lists as violating the constraint (P22, US 10,556,569).
- Arm head: a parallelogram five-bar. "First driving lever" 26 and "second driving lever" 29 both pivot on body-fixed
  axes L1 and L2 "on the same straight line (concentrically)". A "first driven lever" 32 hangs from the tip of 26
  (axis L3); the arm head 33 ("second driven lever", carrying the wiper arm 35) joins lever 32 (axis L4) to the tip of
  lever 29 (axis L5). L5 is the arm's swing centre; raising lever 29 moves that centre "to the upper side of the front
  window", so the blade tip reaches "a position close to the upper corner"; plain swing gives "reference range Z1",
  the combined motion "enlarged range Z2".
- Drive: "a swing crank arm integrally rotatable with a rotation shaft of a single drive source" works the first
  driving lever (through a rod to the driver-side lever, which carries an ordinary second wiper, and a second rod
  across to the passenger side). "An extension-contraction crank arm integrally rotatable with the rotation shaft of
  the drive source" works the second driving lever through a third rod. **Two crank arms on one motor shaft, one for
  sweep and one for the pattern-modifying joint.**
- How the lift gets its double frequency: (first embodiment) the motor is a REVERSING motor - the control unit
  "controls forward and reverse rotation ... so that the rotation shaft has an angular range of less than 180 deg" -
  and the lift crank's range "includes an intermediate point including a dead center", so "when the rotation shaft
  reciprocally pivots forward and reversely once, the second driving lever reciprocally swings twice"; (second
  embodiment) for a rotating motor the two crank arms sit on two toothed wheels joined by a belt with a 2:1 tooth
  ratio so that "the extension-contraction crank arm rotates at a rotation speed two times greater than ... the swing
  crank arm".
- Return stroke [FACT]: "When the backward movement is performed, the enlarged range Z2 is wiped ... in accordance
  with movement opposite to the above-described forward movement" - it retraces. (The automated summary of this page
  said the paths differ; the patent text says otherwise. Another reminder not to trust AI-READ entries for detail.)
- Relevance: the closest modern industrial precedent for the project's DRIVE principle (second crank on the same
  motor shaft, rod to the joint that modifies the pattern). Differences from the project's six-bar: the modifying
  lever is body-pivoted and coaxial with the arm; one blade per arm; the lift is deliberately at twice the wipe
  frequency and symmetric, so the cycle retraces; and with a one-way motor Denso needs a 2:1 belt.

**N16. US 4,512,056 - M. F. Wattier, Equipements Automobiles Marchal, "Windscreen wiper system", French priority 25 Feb
1983.** [FACT, abstract] The blade sits on "a pivotal connector allowing shifting of the position of the blade ... in
a radial direction"; "such radial shifting ... is actuated by a second arm pivoted at one end of the blade-carrying
connector and at the other end to an actuating crank which is driven by a pivotal arm linkage from a drive crank to
the main blade arm" ("two reversing links pivotally attached to an idler"). An all-link radial shift two years before
Marchal's figure-8 patent; here the second arm's crank is slaved to the main arm drive (no independent phase).
https://patents.google.com/patent/US4512056A/en

**N17. Overlap sequencing by linkage (answers the file 03 gap "no source on tandem collision avoidance").**
- US 3,336,619 - A. Hoyler, "Windshield wiper installation", continuation of an application filed 30 Sep 1959 [FACT]:
  blades that overlap at their inner end positions; the drive moves "the upper one of the blades ... initially faster
  than the lower blade which is retarded ... In this way the upper blade is moved out of the path of the lower blade
  before the latter starts to move through the common area", after which "the lower blade['s] movement is highly
  accelerated ... and makes up for the delay". Both blades are also slowed near their outer ends so that on
  "panoramic" glass they do not lift off.
- US 3,226,755 - R. M. Fox and J. D. Leslie, General Motors, "Windshield wiper mechanism", filed 20 Aug 1958 [FACT]:
  "means for increasing the wiped area of a windshield with a pair of asymmetrically oscillated wiper blades" that
  "overlap adjacent their inboard stroke ends".
- US 3,144,672 - S. Fehrenbach, "Windshield wiper assembly", filed 26 Feb 1962 [FACT, intro]: butterfly (opposed)
  wipers in which "one of a pair of wiper blades partially overlaps the other blade in one end position", using "a
  reversing means in the form of a four-bar linkage".
- Relevance: the stacked park and shared glass in the project's articulated design are a sequencing problem of exactly
  this kind; these patents show it has been solved before with non-uniform (phase-shaped) link drives.

---

## 3. Published wiped-area percentages and pivot/arm optimisation

### 3.1 NHTSA FMVSS 104 compliance-test reports: measured % of Areas A, B, C for named production cars

File 02 (F.10) and file 03 (Part C) found no coverage figure for any named current car. They exist: NHTSA's Office of
Vehicle Safety Compliance publishes a test report per vehicle (contractor: General Testing Laboratories, procedure
TP-104-08). Each gives the manufacturer's Area A/B/C sizes in square inches, the measured wiped percentage of each
(wet, highest wiper speed, pattern traced on the glass) and the measured wiper frequencies. Eleven reports were read
(seven have a text layer; the four 2004 reports are scans and were read from an 80 dpi rendering, so their last digit
may be off by one).

| Vehicle (report no.) | Area A m2 | Area B m2 | Area C m2 | % A wiped | % B wiped | % C wiped | High / low cycles per min |
|---|---|---|---|---|---|---|---|
| 2004 Lincoln LS (scan) | 0.846 | 0.512 | 0.174 | 94.6 | 99.8 | 100 | not read |
| 2004 Nissan Maxima (scan) | 0.778 | 0.541 | 0.180 | 91.2 | 97.1 | 100 | not read |
| 2004 Chevrolet Aveo (scan) | 0.655 | 0.472 | 0.142 | 92.9 | 95.7 | 100 | not read |
| 2004 Chevrolet Malibu (scan) | 0.667 | 0.466 | 0.154 | 92.8 | 97.2 | 100 | not read |
| 2006 Hyundai Sonata (104-GTL-06-001) | 0.737 | 0.510 | 0.170 | 93.4 | 95.0 | 100 | 72.7 / 46.0 |
| 2006 Ford Fusion (104-GTL-06-002) | 0.728 | 0.507 | 0.169 | 91.1 | 94.3 | 100 | 69.3 / 44.7 |
| 2006 Ford Mustang (104-GTL-06-003) | 0.605 | 0.465 | 0.151 | 94.5 | 98.6 | 100 | 72.3 / 49.3 |
| 2006 Mitsubishi Eclipse (104-GTL-06-004) | 0.703 | 0.546 | 0.193 | 92.2 | 95.2 | 100 | 70.0 / 50.0 |
| 2007 Nissan Versa (104-GTL-07-002) | 0.598 | 0.474 | 0.159 | 92.0 | 94.1 | 100 | 69.3 / 46.7 |
| 2007 Hyundai Elantra (104-GTL-07-005) | 0.682 | 0.484 | 0.162 | 95.6 | 95.9 | 100 | 68.0 / 44.7 |
| 2018 Ford Mustang (104-GTL-18-001) | 0.690 | 0.477 | 0.155 | 99.1 | 99.6 | 100 | 84 / 54 |

(Areas converted from in2 with 1 in2 = 6.4516 cm2; frequencies are the 2000 rpm engine-speed runs.) Sources: 2018
Mustang `https://static.nhtsa.gov/odi/ctr/9999/TRTR-645448-2018-001.pdf`; the others from an archive of NHTSA reports at
`https://www.carsandracingstuff.com/library/reports/<n>.pdf` with n = 4574-4577 (2004), 4792-4795 (2006), 5018a and
5019 (2007).

What the table says [FACT + INFERENCE]:
- **No Honda and no 2016 car is in the set read**; I did not find an FMVSS 104 report for any Civic.
- Area sizes: A 0.60-0.85 m2 (mean 0.70), B 0.46-0.55 m2 (mean 0.50), C 0.14-0.19 m2 (mean 0.16). A compact sedan
  (Versa, Elantra, Aveo) has A about 0.60-0.68, B about 0.47-0.48, C about 0.14-0.16 m2. The project's see-through area
  for the Civic is 0.94 m2, so Area A should come out at roughly two thirds to three quarters of it.
- Production tandem systems wipe **91-96 % of Area A** (one 2018 car: 99 %), **94.1-99.8 % of Area B**, and 100 % of C.
  The binding legal requirement is **Area B (94 %)**, where several cars have a margin of 0.1 to 1 point, not Area C.
- Real wiper speeds are well above the legal minima: high speed 68-84 cycles/min (legal minimum 45), low speed
  45-54 cycles/min (legal minimum 20). Any blade-speed or inertia estimate for a new design should use about 70
  cycles/min, not 45.

### 3.2 A manufacturer's design figures: Mercedes-Benz A 220 (model year 2019)

Source: NHTSA, grant of petition for inconsequential noncompliance, Mercedes-Benz AG, Federal Register vol. 87 no. 231,
2 Dec 2022, p. 74209-74211 (docket NHTSA-2020-0021) [FACT].
`https://www.govinfo.gov/content/pkg/FR-2022-12-02/pdf/2022-26270.pdf`
- About 4,145 MY 2019 A 220 / A 220 4MATIC cars. To Mercedes-Benz's own design specification the system wipes **91.4 %
  of Area A, 94.3 % of Area B and 100 % of Area C**. With the manufacturing deviation the worst case is 91.0 % / 93.8 %
  / 100 %, i.e. 0.2 point under the Area B minimum; the lost strip is "at the outer edge of Area B on the driver's
  side - with greater deviation ... toward the top of the windshield".
- So a current premium compact is DESIGNED with a 0.3-point margin on Area B.
- Same notice, on the definition of the measured area: "in 2003 ... NHTSA interpreted that opaque coatings located
  around the edge of the windshield would not be considered part of the daylight opening for purposes of calculating
  the starting point of the wiped area" (letter to Reed, 6 May 2003). Industry then "reported that many vehicles would
  not meet the minimum wiped portion of Area B"; for one manufacturer "all of its vehicles were no more than 93.2 %";
  NHTSA delayed enforcement (letter to Strassburger, 7 Jan 2005). **Consequence for the project: the 25 mm perimeter is
  measured from the inner edge of the black frit band, which is the "see-through area" convention the project already
  uses.**

### 3.3 Other coverage statements found in this pass

- IS 7827 (Part I): "normally this growth is about 5 deg at each end of the wiped area" (wet, high speed, 110 km/h) -
  the pattern used for compliance is larger than the static design pattern by about 5 deg per end. (Wexco's "5 % of the
  sweep angle on each side" in file 03 D4 is the same allowance in different units.)
- Patent statements (not measurements): Kato US 3,422,480 - "a wiped area wider or greater than that obtainable from
  the conventional wiper apparatus which utilizes the wiper blades of the same length"; Volvo US 5,079,794 - sweeps "a
  surface area which is greater than twice the vertical extension or height of the window" in width; Valeo
  FR 2 640 212 - "augmenter sensiblement la surface essuyee dans le coin oppose"; GM US 5,009,459 (side-edge pivots) -
  "a larger area wipe pattern ... than ... equivalent length wipers mounted in conventional locations".
- No supplier brochure, homologation document or journal paper with a percentage of the whole glass (or of the DLO) for
  a named production car was found. The Mercedes "86 %" remains the only such claim and remains unsourced.

### 3.4 Published optimisation of pivot positions / arm lengths for coverage

- Kratz (2016 dissertation, 2014 SAE paper): see 1.1 - the only work found whose objective is wiped area on a real
  car; unread.
- Nothing new beyond file 03 (Alexandru 2009, Buta 2015, Chen 2023, Stoyanov 2023) was found in English, Portuguese or
  German searches. The patent literature states the geometric levers qualitatively only (for example GM US 5,009,459:
  with pivots "midway along the side edges" each blade can be long enough to reach nearly to both the upper and lower
  edges).

---

## 4. Linkage theory: a multi-lobed periodic function from pin joints only

The project's finding is that the fold angle wants about five harmonics of the motor angle (98 % coverage), that a
drag link from a second crank pin reproduces up to about three (83 %), and that a cam does the rest. This section
collects what the literature says about closing that gap without a cam or gears.

### 4.1 Existence and link counts (exact synthesis)

- Kempe (1876) built any algebraic curve from four "calculating" sub-linkages - the **reversor** (reflects/doubles an
  angle), the **multiplicator** (chains reversors to give integer multiples of an angle), the **additor** (adds two
  angles) and the **translator** (parallelograms that carry a direction to another place) [FACT: named in Power,
  arXiv:1511.09002, and in Abbott's MIT thesis]. The reversor and multiplicator are nested similar contraparallelograms
  (antiparallelograms) sharing a vertex, so all the bars at angles q, 2q, 3q ... radiate from one pivot.
- Kempe's proof had a gap: a contraparallelogram can flip into a parallelogram at its change point. Abbott (MIT MS
  thesis 2008, "Generalizations of Kempe's universality theorem", `https://core.ac.uk/download/4408896.pdf`) repairs it
  with "a novel contraparallelogram bracing" and shows O(n^d) bars suffice for a degree-n curve in d dimensions
  (O(n^2) in the plane, improving the earlier O(n^4), and optimal) [FACT via Gallet et al. and search excerpt of the
  thesis abstract].
- Size of the classical construction [FACT, Gallet et al., arXiv:1502.05623, Introduction]: for one ellipse "an
  unoptimized linkage returned by Kempe's procedure has 158 links and 235 joints", whereas their motion-polynomial
  factorisation gives "8 links and 10 joints". General bound (their Proposition 7.10): a bounded rational curve whose
  parametrisation has a denominator of degree d can be drawn by a revolute-only linkage with "at most 3d + 2 links and
  (9/2)d + 1 joints". Their worked degree-6 example (the letter "J") needs "26 links and 37 joints" and, when it moves,
  "one encounters seven collisions" between links.
- [INFERENCE] Applied to our case: a closed curve x(q), y(q) given by a Fourier series with H harmonics is rational in
  t = tan(q/2) with denominator (1 + t^2)^H, so d = 2H. The bound is then **6H + 2 links and 9H + 1 joints: 8 links
  for one harmonic (their ellipse), 20 links / 28 joints for three, 32 links / 46 joints for five.** That is for
  guiding one point (to which the drag link would then be anchored); it ignores link collisions, clearances and
  transmission quality, each of which the authors flag as unsolved. This puts a number on "dozens of links" in the
  project README, and it is the best available exact construction, not a practical design.
- Kempe-style construction of the same thing, for comparison [INFERENCE]: a multiplicator to produce bars at 2q ... Hq
  from the crank (2 bars per extra multiple, more with Abbott's bracing), then a chain of H bars each held parallel to
  its multiplicator bar by translators (2 bars per parallelogram, and a parallelogram for every joint the direction
  has to be carried across). For H = 5 this is of the order of 30-40 bars before bracing - the same order as the
  factorisation bound, with worse change-point behaviour.

### 4.2 Approximate synthesis: what a few bars can do

- **Harmonic content of a single four-bar.** A crank-rocker's output is nearly a pure first harmonic when the crank is
  short relative to the other links; this is the design basis of the "harmonic motion generating linkages" papers of
  Midha, Farhang and co-workers (ASME J. Mech. Trans. Autom. Des., 1985-1988: "Analysis and design of basic linkages
  for harmonic motion generation"; "Synthesis of harmonic motion generating linkages - Part I: function generation,
  Part II: path and motion generation"; "Higher-order analysis ...") [FACT, abstracts]. Their Part I states the
  limitation plainly: with small cranks "only harmonic functions of the input motion may be expected to be
  synthesized for output motions", and Part II that a coupler point then "traces an approximate ellipse". Higher
  harmonics appear only as the crank grows, with amplitudes that fall quickly with order.
- A review of the use of harmonic (Fourier) information as an objective in optimal linkage synthesis: Connor, Douglas,
  Gilmartin, "The use of harmonic information in the optimal synthesis of mechanisms", arXiv:1605.03360 [FACT,
  abstract] - including harmonic content in the objective "aids the search to locate high quality solutions". This is
  the published counterpart of the project's "fit the first H harmonics" approach.
- **Six-bar function generators: 11 accuracy points.** Plecnik and McCarthy, "Kinematic synthesis of Stephenson III
  six-bar function generators", Mechanism and Machine Theory 97 (2016) 112-126, and "Computational design of
  Stephenson II six-bar function generators for 11 accuracy points", ASME J. Mechanisms and Robotics 8 (2016) [FACT,
  abstracts and search excerpts; preprints at escholarship.org]: Stephenson II and III six-bars can match a prescribed
  input-output function at "as many as 11 accuracy points"; earlier Watt II formulations went to nine (McLarnan,
  1963, as cited there). The
  solutions are found by numerical homotopy continuation over very large root counts, and most roots are unusable
  (branch, circuit or order defects).
- [INFERENCE] **Eleven is exactly the number of coefficients of a five-harmonic Fourier series** (one constant, five
  cosine, five sine). So a single six-bar has, in principle, as many free parameters as the five-harmonic fold
  function. The project's result that its six-bar tracks three harmonics well and five badly is therefore not a
  parameter-count limit; it comes from the side conditions (30 deg transmission angle, link proportions, the drag
  link being carried on the moving arm, no branch change), which exact 11-point solutions routinely violate.
  Whether a defect-free 11-point Stephenson solution exists for the specific five-harmonic fold function is an open
  numerical question that this literature gives the tools for (homotopy solve, then filter).
- **Eight-bars.** [INFERENCE + RECALL] Each added dyad adds parameters (an eight-bar function generator has more than
  11 free dimensions), and the published design systems for them (McCarthy's group: Sonawale and McCarthy; Tsuge,
  Plecnik and McCarthy - citations from memory, not checked) are numerical, not closed-form. No published eight-bar example was found that generates a specified five-harmonic
  periodic function with acceptable transmission angles.
- **Even-function (toggle) trick.** See 2.7: a dyad swung symmetrically through its dead centre produces the even
  harmonics (2nd, 4th ...) of whatever first-harmonic motion drives it, with two links and no gear. Combined with a
  direct first-harmonic path this gives 1st + 2nd (+ 4th) content, and with a phase-shifted second crank pin the odd
  cross terms as well. This is the cheapest pin-jointed route to "two kicks per revolution" found in this pass
  [INFERENCE from Denso US 11,117,551 and SWF US 5,181,293].
- **Composition trick.** Driving a crank-rocker from a drag-link (double-crank) four-bar gives a rotating input with
  non-uniform speed; the composed output contains products of the two stages' harmonics, so two cheap stages reach
  orders that neither reaches alone. This is the classical way to shape a rocker motion without a cam (textbook
  dwell and quick-return six-bars) [textbook knowledge; no single source read in this pass]. Marchal's phase-shifted
  twin drive (2.6) and the project's second crank pin are the additive version of the same idea: two first-harmonic
  motions of different phase combined at a floating joint, which is why the fold function comes out rich in second and
  third harmonics.

### 4.3 Dwell six-bars and cognates

- Coupler-curve dwell [textbook knowledge - Norton, "Design of Machinery", ch. 3; Hartenberg and Denavit, "Kinematic
  Synthesis of Linkages" (free at Cornell KMODDL); not re-read in this pass]: pick a four-bar coupler curve with an
  approximately circular arc, attach a dyad whose first link has the arc's radius and is pinned at the arc's centre
  of curvature; the dyad's output link then dwells while the coupler point runs along the arc (single dwell,
  Stephenson III form). A double dwell needs a coupler curve with two arcs of equal radius (or two straight portions
  and a slider), which is why practical double-dwell mechanisms usually include a slider or a cam.
- Relevance: the ideal fold function found by the project (file README) is flat over part of the cycle (forearm held
  folded while the arm is near the pillar, then released). That is a single-dwell requirement, which is the one
  dwell case pin-jointed six-bars do well. It suggests searching specifically for an arm-mounted four-bar whose
  coupler point runs on a near-circular arc about the fold hinge's required link centre during the "held" phase.
- Cognates: every four-bar coupler curve is drawn by three different four-bars (Roberts-Chebyshev; file 03 B3); six-bar
  cognates exist as well (Dijksman, "Six-bar cognates of Watt's form" and "Six-bar cognates of a Stephenson mechanism",
  J. Mechanisms / ASME, early 1970s) [RECALL - citations not verified in this pass]. Use: once a coupler-point anchor
  for the drag link is found with awkward proportions (the project's "60 mm coupler carrying a 940 mm boom"), its two
  cognates draw the identical curve with different link lengths and different ground pivots, and one of them may have
  sane proportions. Timing caveat [RECALL of the textbook property; verify before relying on it]: the cognates trace
  the same curve point-for-point, and the original crank's angular velocity reappears in each cognate on a different
  link - on a ground-pivoted link in one cognate (which can therefore be motor-driven with the timing preserved, up to
  a constant phase) and on the floating coupler in the other (which cannot).

### 4.4 "Fourier linkages" and harmonic synthesisers without gears

- All classical mechanical Fourier synthesisers (Kelvin's tide predictor, the Michelson-Stratton analyser) obtain the
  integer frequency multiples with gears or pulleys and only do the summation with links, cords or springs
  [general knowledge]. I found **no published pin-joint-only harmonic synthesiser** other than the Kempe multiplicator
  and its modern descendants in 4.1.
- The wiper patents agree with that: every double-frequency motion in files 02 and 08 is produced by a gear pair,
  planetary set, belt or cam, with the single exception of trochoid generators that take a second, counter-rotating
  crank as given.


---

## 5. Table of new patents and papers (not in files 02 / 03)

PDF column: "yes" = saved in `research/assets/patents/` in this pass (29 files, 19 MB); "scan" = saved but image-only;
"url" = not downloadable here. Year = priority or first filing. Read: F = full text or the relevant passages read by
me; A = abstract/intro only; AI = automated page extraction only.

### 5.1 Patents

| # | Document | Assignee / inventor | Year | Mechanism in one line | Claimed benefit | Fits one-way motor, links only? | Read | PDF |
|---|---|---|---|---|---|---|---|---|
| N1 | US 2,787,018 | S. J. Smith | 1954 | auxiliary blade on a lever at the tip of an arm extension; pitman rod to a bracket fixed at the wiper shaft | wipes centre areas of wide, low screens; path "of varying width" | yes | F | yes |
| N2 | US 5,079,794 = EP 0 349 503 | Volvo (J. Lake) | 1988 | second blade pivoted at its centre on the arm tip, kept horizontal by two parallel links to the housing | width swept more than twice the window height | yes | F | yes (both) |
| N3 | US 4,912,802 = JP H01-204841 | Valeo (B. Raymond) | 1987 | non-parallel four-bar arm with main blade on the link; short second blade on a support between the two arms | "swept area ... substantially increased" | yes | F | yes |
| N4 | US 4,641,390 | Chrysler (Michalke) | 1985 | drag arm + three-link parallelogram on the arm tip: blade parallel to arm, radius varies | larger area "at selected portions" | yes | A | yes |
| N5 | US 3,551,938 | General Motors (Yonke) | 1968 | two arms carry two hinged blade holders under one long blade | lower pattern edge follows glass edge | yes | A | yes |
| N6 | US 3,525,115; FR 3 134 361 = US 2025/0263047 | Zoltok; Forges de Belles Ondes | 1968; 2022 | second blade under the main blade of a pantograph (rigid; on its own small pantograph) | wipes below the main blade | yes | A | yes; url |
| N7 | US 2,827,653 | General Motors (Dyer, Rutherford) | 1953 | bevel-geared auxiliary blades for wrap-around ends; auxiliary parks stacked on main | side portions wiped | gears | A | yes |
| N8 | US 2,775,780; US 2,629,891; KR 10-0757129 | Pisano; Greene; Hyundai | 1953; 1950; 2005 | gravity-steered second blade; cam-and-wire extended auxiliary blade; slide-mounted auxiliary blade | fuller sweep | passive / cam / yes | A; A; AI | yes |
| N9 | **US 3,422,480** | M. Kato | 1967 | wiper arm IS the coupler of a crank-rocker (crank pin at its root, rocker at mid-arm); loop path | out and return wipe different areas; quieter reversal | yes | F | yes |
| N10 | US 6,272,717 | Saraydar | 1999 | two wiper elements on a friction-rocked pivot arm; each takes a different arc per direction | wider pattern from an accessory | passive | A | yes |
| N11 | **FR 2 640 212** | Valeo (Eustache) | 1988 | secondary blade hinged at the tip of the main arm, unfolded by belt and pinion from a body-fixed sector | more area in the corner opposite the pivot | belt/gear | AI + cover page | scan |
| N12 | FR 2 723 054 | Peugeot + Citroen (Denis) | 1994 | two-section arm, each with a blade; belt or bevel shaft keeps the outer section vertical | "significantly increases the swept area" | belt/gear | AI | scan |
| N13 | JP 2008-013006 | Asmo (Maruyama) | 2006 | four-bar arm with main blade on the coupler + sub-blade fixed on the main arm at an obtuse angle | longer total blade; fits convex lower edge | yes | AI | scan |
| N14 | DE 19 07 386 | Bosch | 1969 | short additional blade hinged to the main blade's inner end, on a body-pivoted support arm | adjoining extra field | yes | AI | url |
| - | EP 1 092 602; DE 32 20 501; EP 0 231 580 / EP 0 235 434 | Karramanoukian; Daimler-Benz; Toyota | 1999; 1982; 1985-86 | counter-rotating hinged end portion (transmission from the arm motion); cable-and-cam sliding extra blade; actuator-folded two-part arm | larger field; "optimum wiping field"; concealment | ?; cam; no (actuator) | AI | yes; url; url |
| N15 | **US 11,117,551** | Denso | 2017 | one motor shaft, two crank arms: one swings the arm, one raises its pivot through a parallelogram five-bar (dead-centre doubler with reversing motor, or 2:1 belt) | wipes near the upper corner; retraces | reversing motor or belt | F | yes |
| N16 | US 4,512,056 | Marchal (Wattier) | 1983 | blade shifted radially on the arm by a second arm from a link-driven actuating crank | larger field | yes | A | yes |
| N17 | US 3,336,619; US 3,226,755; US 3,144,672 | Hoyler; General Motors; Fehrenbach | 1959; 1958; 1962 | non-uniform link drives that sequence overlapping blades | overlap without collision; more area | yes | A | yes; yes; no |
| - | US 4,707,876; US 6,591,444; US 4,621,389 | Magneti Marelli; Mitsuba; Marchal | 1985; 1999; 1984 | eccentric-pin rocker link angle amplifier; two-link arm drive against overrun; main arm + rocker + auxiliary arm lift-off | wider angle; overrun control; serviceability | yes | A | yes |
| - | US 3,599,270 | Nissan (Mori) | 1970 | link-only "nearly trochoidal" straight-ish blade path with upright blade | "practically the total area" | yes | A | yes |
| - | US 7,003,845 | Honda (Kagawa) | 2002 | rigid cranked arm: pivot inboard, lever out past the glass edge, arm at a fixed acute angle | "larger wiping area with a simple construction" | yes | F (opening) | yes |
| - | US 5,009,459 | General Motors (Charles) | about 1990 | two fixed-length wipers pivoted midway up the side edges | larger pattern for raked screens | yes | A | yes |
| - | US 3,449,966; US 3,453,679 | Stevens; Thorlakson | 1967 | double rotary crank with two crankpins (bearing detail); sprung blade swivel | - ; outboard wing portions | yes | A | yes |

Seen by title or one-line search excerpt only (not opened): DE 197 51 461 B4 (Volkswagen 1997, pattern matched to
screen shape), DE 10 2004 026 552 B4 (cross-link drive, "elliptical" field), DE 1 066 890 B (arm driven through a
link, blade on an extension), DE 2 225 339 B2 (geared double bearing for a rectangular field), CH 377 209 A (twin
wiper), EP 0 181 629 A2 = US 4,697,297 (bridge-type four-bar arm), CN 104670167 A ("all-covering" wiper), JP 2021-049796
A (Kobelco), US 2,644,187 (Lacy 1947), US 3,553,761 (Stevens 1958, roof-mounted wipers with auxiliary pivots).

### 5.2 Papers, standards and data

| Item | What it adds | Access |
|---|---|---|
| S. Kratz, "Estudo de otimizacao de um sistema limpador de para-brisa", MSc dissertation, Escola Politecnica USP, 2016, DOI 10.11606/D.3.2016.tde-21072016-102111 | thesis behind SAE 2014-36-0264 (wiped-area maximisation in MATLAB) | located; host unreachable from this session |
| IS 7827 (Part I) - 1975 and (Part 3/Sec 1) - 1993, Bureau of Indian Standards | open text reproducing the old SAE J903 drafting procedure, figures, area rationale, 5 deg growth note; arm force 28 g per 25 mm | archive.org (OCR text of Part I saved in `assets/supplier_docs/`) |
| Manary, Flannagan, Reed, Schneider, SAE 980012 (1998) | old J941 eyellipse parameters (199 / 105 / 86 mm, 6.4 deg, -5.4 deg) and the basis of the 2002 model | open (UMTRI) |
| NHTSA OVSC FMVSS 104 compliance reports, 11 vehicles 2004-2018 | Area A/B/C sizes, % wiped, wiper frequencies | open (six saved in `assets/nhtsa_fmvss104/`) |
| Federal Register 87 FR 74209 (2 Dec 2022), Mercedes-Benz A 220 petition | manufacturer's design percentages 91.4 / 94.3 / 100; frit-edge interpretation history | open (saved) |
| NHTSA TP-104-08 (1996) | how compliance is measured; no eyellipse data | open |
| Gallet et al., Math. Comp. 86 (2017), arXiv:1502.05623 (already in file 03) | new here: exact link/joint counts (3d+2, 9d/2+1; ellipse 8 links vs Kempe 158; "J" 26 links, 7 collisions) | open (saved in `assets/papers/`) |
| Plecnik and McCarthy, MMT 97 (2016) 112-126; ASME JMR 8 (2016) | Stephenson II/III six-bar function generators for up to 11 accuracy points | preprints at escholarship.org (not downloaded) |
| Midha, Farhang et al., ASME J. Mech. Trans. Autom. Des. 1985-1988 | small-crank linkages generate only (near) first-harmonic outputs | abstracts |
| Connor, Douglas, Gilmartin, arXiv:1605.03360 | review: harmonic content as an objective in linkage synthesis | open (abstract read) |
| Abbott, MIT MS thesis 2008 | corrected Kempe proof with braced contraparallelograms; O(n^2) bars in the plane | open (not read in full) |

---

## 6. Looked for and still not found

Search routes used: WebSearch; Firecrawl search and page extraction; USPTO Patent Public Search full text via a
structured provider; Google Patents pages (until blocked); `patentimages.storage.googleapis.com/pdfs/US<n>.pdf`;
archive.org; govinfo.gov; static.nhtsa.gov; arxiv.org.

USPTO full-text queries (all restricted to CPC B60S1/, collections USPAT + USOCR, some also US-PGPUB):
1. (secondary|auxiliary|supplemental|supplementary NEAR2 blade|wiper) AND (primary|main NEAR2 arm|blade) AND
   (pivot|hinge|articulat) AND (link|rod|crank) - 41 families, list read in full.
2. (return|backward|downward NEAR3 stroke|path|travel|movement) AND (different NEAR4 path|trajectory|locus|pattern) AND
   crank - 6 families.
3. (phase NEAR4 shift|offset|displac|differen|lag|advanc) AND crank AND (blade|arm NEAR6 pivot|articulat|hinge|swivel)
   AND (path|pattern|locus|trajectory) - 7 families (only Marchal relevant).
4. "six-bar" | "eight-bar" | Stephenson | "Watt linkage" | "dwell mechanism" | "dwell linkage" | "coupler curve" |
   "coupler point" - 11 families, none a wiper linkage.
5. "figure eight" | "figure 8" | "elliptical path" | "loop-shaped" | "closed loop path" | "non-retracing" | "oval path"
   AND blade AND (crank|link) - 124 families; only the 20 most recent titles were read (found Kato and Stevens).
6. (second|secondary|auxiliary|additional|supplemental NEAR2 blade) AND (second|further|additional|auxiliary NEAR2
   crank|crankpin) AND (pivot|hinge|articulat NEAR5 arm) - 20 families, all titles read, six opened (found Denso N15).

Not found, or not verifiable:
1. **A document combining a tip-hinged second blade with a fold drive taken from the motor crank (or any drive whose
   phase differs from the arm's), i.e. a two-blade articulated arm whose out and return strokes differ.** Not found in
   queries 1, 3, 5 (top 20) and 6, nor in the citation network of GM US 5,119,524 (14 backward, 7 forward, 25
   "similar") and of the Valeo/PSA/Volvo/Asmo cluster. **Limits:** US full text only; Japanese, German, French, Korean
   and Chinese documents were reached only through citations and keyword web search (Google Patents' query endpoint
   answered 503 after one call; WIPO PATENTSCOPE is CAPTCHA-gated; Espacenet was not retried). Query 5's 104 older
   hits were not read. Chinese utility models on "full-coverage" wipers (for example CN 104670167 A) were not examined.
   This is absence of evidence from a partial search, not a freedom-to-operate finding.
2. SAE J903a (1966) and SAE J941 (1965) themselves, and the J941 tables at first hand. The eyellipse numbers in 1.3
   rest on one open SAE paper (old ellipse, rounded), search excerpts of two secondary reproductions (new ellipse:
   centroid equations and axis lengths) and my recollection (12 deg tilt; unrounded old axis lengths; old centroid
   table by back angle - the last not recovered at all). A Scribd upload of an older J941 exists but is not
   machine-readable and I did not use it.
3. The Kratz dissertation full text (host blocked; see 1.1).
4. Valeo "from the wiper motor to the blade" handbook; Bosch Automotive Handbook wiper chapter; a Mercedes-Benz
   primary source for 86 %.
5. An FMVSS 104 compliance report for any Honda, or for any 2016 model. (The NHTSA compliance database itself was not
   queried - nhtsa.gov blocks scripted access; the reports came from static.nhtsa.gov and a third-party archive.)
6. A published percentage of the whole glass or DLO wiped for a named production car.
7. Any wiper patent or paper using a dwell six-bar, or any published pin-joint-only harmonic synthesiser other than
   Kempe-type constructions.
8. Wipe-angle, arm/blade ratio, transmission-angle and tip-speed design rules from Bosch or Valeo passenger-car
   sources. New partial data only: 5 deg growth per end (J903 via IS 7827), 28 g per 25 mm arm force (IS 7827), 160 deg
   maximum range of a Bosch reversing actuator, and measured production frequencies of 68-84 / 45-54 cycles/min.
9. Hosts not reachable from this session: teses.usp.br, mreed.umtri.umich.edu by `curl` (TLS chain; readable through
   the scraping service), theses.hal.science (bot wall), nhtsa.gov document pages by `curl`, patents.google.com after
   the block, freepatentsonline.com, patents.justia.com.

---

## 7. Implications for the design - MY SYNTHESIS (not sourced statements)

Everything in this section is my own inference from sections 1-4.

1. **Where the leading design sits in the prior art.** Its ARM LAYOUT (long blade on a primary arm from one post, short
   blade on a forearm hinged near the tip, unfolding toward the far corner, parked folded/stacked) is old and was
   patented repeatedly: tip-hinged second blade - Smith 1954, Valeo 1988, Volvo 1988, GM 1991, PSA 1994; second blade
   hinged or mounted inboard - Bosch 1969, Valeo 1987, Asmo 2006. Its DRIVE
   PRINCIPLE (a second crank on the same motor shaft, at a fixed angular offset, working the pattern-modifying joint
   so that the return stroke differs from the outward one) is Marchal 1985; a two-crank single-motor drive without
   the non-retracing feature is Denso 2017; a links-only loop path is Kato 1967. **The combination - second-blade fold
   driven directly from a phase-shifted second crank pin, giving a non-retracing two-blade cycle - was not found.**
   The README's "closest prior art" line should cite Smith US 2,787,018 (earliest), Valeo FR 2 640 212 (same layout,
   belt-driven), Volvo US 5,079,794, Kato US 3,422,480 and Denso US 11,117,551 in addition to GM, Daimler and Marchal,
   and should say that Marchal already uses two offset crank pins.
2. **The six-bar is structurally a Stephenson chain** (two ternary links - the two-pin motor crank and the primary arm -
   joined only through binary links: frame, rod, and the drag-link/forearm pair). Texts number the Stephenson
   inversions differently depending on which link is fixed; check a reference before putting "Stephenson I/II/III" in
   the write-up. The relevant synthesis literature is Plecnik and McCarthy's (up to 11 accuracy points).
3. **The three-harmonic ceiling of the six-bar is not a counting limit.** A Stephenson six-bar function generator has
   as many accuracy points (11) as a five-harmonic series has coefficients. The limit observed by the project comes
   from the side constraints. Two things to try before accepting the cam: (a) pose the fold fit as an accuracy-point
   problem (11 well-chosen crank angles) and search globally, then filter for transmission angle and branch, instead
   of least-squares on harmonics; (b) relax the proportion limits one at a time to see which one binds.
4. **Cheapest link-only source of the missing even harmonics: a toggle dyad.** A two-link pair driven through its dead
   centre doubles the frequency (Denso, SWF). A relay lever on the primary arm (which the project already tried as an
   "eight-bar with a relay lever") should be arranged to pass THROUGH alignment near mid-stroke, not to stay on one
   side of it; that is what makes it a second-harmonic generator rather than a nonlinear first-harmonic one. Expect
   poor force transmission exactly at alignment; the forearm load there must be carried by the other path.
5. **A single dwell is what pin-jointed six-bars do well.** If the ideal fold function has one "held" phase (forearm
   folded while the long blade is near the pillar), look for a coupler point with a near-circular arc over that phase
   and hang the drag link from it with length equal to the arc radius. If the proportions come out absurd (the
   project's 60 mm coupler with a 940 mm boom), compute the two Roberts-Chebyshev cognates; one of them keeps the crank
   timing and will have different proportions and a different ground pivot.
6. **If a toothed belt is more acceptable than a cam,** a 2:1 belt-driven second crank (Denso's second embodiment;
   Valeo and PSA use belts for the fold itself) adds an exact second harmonic with no follower, no contact stress peak
   and no separation risk. It breaks the letter of "pin joints only" but is a different class of compromise from a
   cam and deserves its own row in the results table between the six-bar (83 %) and the cam (98 %).
7. **Exact pin-jointed realisation of the five-harmonic fold is not a design option.** The best published
   construction needs about 32 links and 46 joints for a five-harmonic guiding curve (20 / 28 for three harmonics),
   before collisions and transmission quality are considered. The README's "dozens of links" can now cite
   Gallet et al. Proposition 7.10 with these numbers.
8. **Edge and park margins are much tighter than industry practice.** The project keeps the blade centreline 12 mm
   inside the glass edge and parks 3-4 mm clear of the see-through area. J903 (via IS 7827) says the wet, high-speed
   pattern normally grows "about 5 deg at each end"; Wexco says 5 % of the sweep per side; Valeo keeps about 8 % of the
   blade length (52 mm for 650 mm) from the edge. At the forearm hinge radius (885 mm) 5 deg is about 77 mm. Re-run the
   ranking with a growth allowance (for example +/-5 deg on the arm sweep and the corresponding fold overshoot treated
   as forbidden contact with pillar/roof, or simply a 50 mm margin at the two reversals). The articulated design's
   advantage may shrink or grow; the plain-arm and stock rows must be given the same allowance.
9. **Use realistic speeds.** Measured production wipers run 68-84 cycles/min on high and 45-54 on low, not the legal
   45 and 20. Tip-speed ratios in the README are relative and stay valid, but any absolute tip speed, inertia or
   reversal-acceleration figure should be computed at about 70 cycles/min. At that speed "3.0 times factory tip speed"
   for the cam design is very high, and Hoyler's and Kato's remarks about blades leaving curved glass and about
   reversal impact apply.
10. **Legal areas: Area B is the one to watch, and the car's own margin is small.** Production cars wipe 94.1-95.9 %
    of Area B in half the reports read; a Mercedes was designed at 94.3 %. The project's six-bar scores 96 / 98 / 100
    on the model's approximate areas - legal, with more margin on B than most of those cars have (its B is one point
    below the project's own factory-style estimate of 99). Two checks to add: (a) the
    25 mm perimeter is measured from the frit edge (2003 interpretation) - consistent with the project's see-through
    convention; (b) compare the model's Area A/B/C sizes with the measured ranges (compact sedans: A 0.60-0.68, B
    0.47-0.48, C 0.14-0.16 m2). If the model's areas are far outside these, the eye-point assumption is off.
11. **Eyellipse choice.** For the simulation use the 2002/2010 ellipse (206.4 x 60.3 x 93.4 mm, centroid 638 mm above
    the SgRP, about 12 deg nose-down) as the primary case, since that is what the March 2026 proposal adopts, and the
    1965-type ellipse (199 x 105 x 86 mm, about 630-635 mm above the SgRP, 6.4 deg) as the legally current case. The
    two differ by a few tens of millimetres at the area boundaries; report both.
12. **Reversal behaviour is the known weakness of non-retracing wipers.** Marchal's own background says of earlier
    different-path devices that they "have not been totally satisfactory from a practical point of view, which has
    hindered the wide commercial acceptance of such devices"; Saraydar's friction-rocked accessory admits "random
    paths". For the forearm blade, which turns about a hinge near one end while the arm carries it, parts of the
    rubber lip see a velocity reversal at different times. A lip-direction map (sign of the velocity component normal
    to the blade, along the blade, over the cycle) would show where the lip must flip mid-blade - a check none of the
    patents make and that the project's rig can do cheaply.
13. **Sequencing precedent.** The stacked park and the shared glass between the two blades are the same problem
    Hoyler (1959) and GM (1958) solved for overlapping tandems by making one blade lead. The 105 deg lead of the second
    crank pin already does this; it is worth stating in the write-up that lead/lag sequencing of overlapping blades by
    linkage phase is established practice.
14. **Other layouts surfaced that the taxonomy in file 02 lacks:** side-edge pivots (GM US 5,009,459), a blade on the
    coupler of the drive four-bar itself (Kato), and a short second blade INBOARD on a four-bar arm (Valeo US
    4,912,802; Asmo JP 2008-013006). The inboard-second-blade variant is a candidate family the search has not run:
    650 mm blade on the coupler of a four-bar arm, 450 mm blade fixed or linked nearer the pivots.

---

## 8. Source list (this pass)

Patents: Google Patents pages `https://patents.google.com/patent/<ID>/en` for every ID in section 5.1; US full texts
from `https://patentimages.storage.googleapis.com/pdfs/US<number>.pdf`; search through USPTO Patent Public Search
(`https://ppubs.uspto.gov/`).

Standards, regulations, data
- IS 7827 (Part I) - 1975: https://archive.org/details/gov.in.is.7827.1.1975 ; (Part 3/Sec 1) - 1993:
  https://archive.org/details/gov.in.is.7827.3.1.1993 ; (Part 3/Sec 2) - 1985: https://archive.org/details/gov.in.is.7827.3.2.1985
- NHTSA TP-104-08: https://www.nhtsa.gov/sites/nhtsa.gov/files/tp-104-08.pdf
- NHTSA compliance reports: https://static.nhtsa.gov/odi/ctr/9999/TRTR-645448-2018-001.pdf ;
  https://www.carsandracingstuff.com/library/reports/4792.pdf (also 4793, 4794, 4795, 4574-4577, 5018a, 5019)
- 87 FR 74209, Mercedes-Benz petition: https://www.govinfo.gov/content/pkg/FR-2022-12-02/pdf/2022-26270.pdf
- 91 FR (16 Mar 2026) FMVSS 103/104 proposal (already in file 04):
  https://www.govinfo.gov/content/pkg/FR-2026-03-16/html/2026-05023.htm
- SAE J941 public records (scope and revision notes only): https://saemobilus.sae.org/standards/j941_201003-motor-vehicle-drivers-eye-locations
- SAE J1100 (2001) public-law copy (eyellipse-referenced dimensions H14, H49, H124): https://archive.org/details/gov.law.sae.j1100.2001

Papers and theses
- Manary et al., SAE 980012: https://mreed.umtri.umich.edu/mreed/pubs/Manary_1998_980012.pdf
- Kratz dissertation: https://doi.org/10.11606/D.3.2016.tde-21072016-102111 ; record: https://scite.ai/authors/sueli-kratz-p5ZJLY
- Gallet et al.: https://arxiv.org/abs/1502.05623 ; Power: https://arxiv.org/abs/1511.09002 ; Abbott thesis:
  https://core.ac.uk/download/4408896.pdf ; Connor et al.: https://arxiv.org/abs/1605.03360
- Plecnik and McCarthy preprints: https://escholarship.org/uc/item/85c6d8hm (and related items at escholarship.org)
- Midha/Farhang records: https://scholarsmine.mst.edu/mec_aereng_facwork/1359 , /1866 , /1867 , /1570
- Secondary reproductions of J941 (excerpts only): V. Bhise, "Ergonomics in the Automotive Design Process", CRC Press
  2012, ch. 3; HAL thesis tel-00948391, Appendix E (https://theses.hal.science/tel-00948391v1)
