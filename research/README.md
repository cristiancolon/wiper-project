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
| `assets/` | 39 patent PDFs, 14 open-access papers, the Honda parts diagram and service-manual pages, glass and linkage photos, blueprint previews, a Valeo catalogue and the Mercedes mono-wiper service sheet |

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
  wiped area on a specific car. The ingredients exist separately.
* Reported whole-glass coverage: 44 to 63 % for conventional layouts
  (Stoyanov 2023), 63 % for a blade on a four-bar coupler (Karakus and Tanik
  2018), "86 %" for the Mercedes eccentric mono-wiper (a press-launch
  recollection, no primary source).
* Closest patents to the final design:
  * GM US 5,119,524: a second blade hinged at the tip of the primary arm and
    steered by a drag link to the body.
  * Daimler DE 37 42 635 and Marchal US 4,790,046: different paths on the out
    and return strokes.
  * Mitsuba US 6,065,179 and Nissan US 3,590,415: all-link near-straight wipe
    of a rectangular field.
* NHTSA interpretation 9194: the wiped area is counted over the complete
  out-and-back cycle, so a mechanism whose return path differs from its
  forward path gets credit for the union.

**Rules used as constraints**

* Transmission angle in every four-bar loop at least 30 degrees (literature
  practice 40 to 140 degrees; Valeo quotes about 103 degrees maximum wipe
  angle for one plain crank-rocker stage).
* FMVSS 104 requires 45 cycles per minute on high and at least 20 on low; the
  simulation speeds use those figures.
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
  angles, clearances and parking.
* A continuously rotating crank does not have to retrace its path: the blade
  pose over one revolution is a closed loop, and the return half can sweep
  different glass from the outward half.
