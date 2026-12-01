# 07 - Reddit deep dive: wiper coverage, wipe patterns and linkage design

Status: COMPLETE for this pass (written incrementally). Read section 1 (summary) and section 2 (verdict) first; section 4
states exactly which subreddits were searched exhaustively and which were not; section 6 lists access failures.
Research date: 2026-12-01.

Scope: Reddit only. Extends `05_community_and_prior_explorations.md`, whose Reddit coverage was partial (the archive title
search it used timed out for the large subreddits). The 24 Reddit threads already summarised in file 05 are listed in
section 5 and are not re-summarised here unless this pass read more of them.

## Conventions

- **SOURCE** = what the post/comment says (paraphrase; short quotes under ~25 words in quotation marks).
- **INFERENCE** = my own reading. Kept in separate, labelled lines.
- **Read status** per thread: `FULL` = post body and the whole archived comment tree were retrieved and read;
  `FILTERED` = the whole archived tree was retrieved, but only the six top-scored comments plus the highest-scored
  comments matching wiper-geometry keywords (capped at 8 to 40 per thread, depending on thread size) were read - used for
  long threads; see section 6;
  `fetched, not read` and `snippet` = not read beyond the title or a search-result excerpt. Linked images, GIFs and videos
  were never viewed.
- **Credibility**: high (first-hand, technical, verifiable), medium (plausible, experienced-sounding, unverified),
  low (anecdote, guess, joke).
- Inside quotations, inch marks are written as "in", typographic apostrophes and quotes are normalised, "..." marks an
  omission and [brackets] mark a corrected typo or an inserted word; wording is otherwise unaltered.
- Handles are public Reddit usernames. Dates are UTC post dates. Scores and comment counts are as archived and can
  differ from live values.

## Access method (what worked, what did not)

See section 6 for the full list of access failures. In brief:

- `www.reddit.com/*.json`, `api.reddit.com` and thread JSON returned **HTTP 403** (Reddit's own block page) from this
  environment on the first try and on one retry; `old.reddit.com` returned a 302. The generic page-fetch tool refuses
  reddit.com and the scraping tool reports Reddit as "not supported".
- Discovery therefore used (a) web search restricted to `site:reddit.com`, and (b) the public Arctic Shift Reddit archive
  API (`arctic-shift.photon-reddit.com`) title search, run with an adaptive time-window splitter so that the large
  subreddits which timed out in the earlier pass could be covered.
- Thread reading used the Arctic Shift post-by-ID and comment-tree endpoints (full archived comment trees).

## 1. Summary

**Bottom line.** After an archive-wide title search of the subreddits listed in section 4 and a read of the threads listed
in section 3, I found **no Reddit thread in which anyone designs, simulates or optimises a two-blade, single-motor wiper
linkage for wiped area** - on a Civic or on any car. Reddit's contribution is (a) a large, repetitive body of lay
explanation of why coverage is incomplete, (b) owner field evidence about how thin the margins of stock systems are, and
(c) scattered sightings of production cars that already use a variable-reach arm in a two-blade system. Absence here is
"not found by these searches", not proof (see sections 4 and 6 for what was and was not searchable).

**What Reddit collectively knows (SOURCE synthesis; details and links in section 3)**

1. *The question is perennial and the answer is stock.* r/explainlikeimfive alone has at least 22 threads asking why wipers do not
   wipe the whole windshield (20 in A4, two more in file 05); moderators now remove them as "very commonly asked" (A4). r/NoStupidQuestions, r/Showerthoughts
   (5.7k and 229 points), r/answers, r/cars and r/askcarguys repeat it (A5-A7; file 05). The answers reduce to four points:
   circular arcs cannot tile a near-rectangle; a motor, crank and one sealed rotary joint per arm is cheap and reliable;
   anything that changes reach (telescoping, tracks, extra pivots) adds cost, wear and dirt traps; and only the driver's
   vision zone is regulated. "The Mercedes single wiper did it" is the universal counter-example.
2. *Nobody on Reddit has a sourced coverage number.* Every figure found is an eyeball estimate: "about 90%" for the 9th-gen
   Civic opposed layout (A7) and for a Mazda2's driver blade (A5); "25%" unwiped on the Cybertruck (D2); "only like 60% of the
   passenger window" on a Crown Victoria (B2); "10-15%" unwiped in general (file 05). No thread computes swept area from
   geometry. The one r/theydidthemath request (`5mikvd`, in file 05) went unanswered.
3. *Variable-reach arms inside two-blade, one-motor systems are common in production, but only described by appearance.*
   Reddit users have spotted them on the right-hand-drive Renault Clio II, Twingo II, Wind and Scenic II, Peugeot 206, Opel
   Zafira A / Astra J, BMW E39/E60, the Mercedes W211 (driver blade "moves upward a bit") and W205 (passenger blade "mini
   wobble"), and "a few of the big Lexuses" and Aston Martins ("cantilevered on the passenger side") (B1, B4, C2). When
   r/AskEngineers was asked how the BMW arm works ("probably a four-bar linkage"), nobody answered kinematically (G5).
4. *The Mercedes monoblade is understood as a crank plus planetary gear that modulates arm length* (compared in one thread
   to a Tusi couple), giving an "M"/"W" tip path (B6, D2, C2). Owners' pros: it visibly covers more than two blades. Cons from
   owners: it rocks the car on fast speed, "can't keep up" in the heaviest rain, can smear in the driver's sight line, needs
   lubrication, and later units strip a plastic sector gear (B4, B5, C2, D1).
5. *Opposed versus tandem is a trade of where the hole is.* Opposed removes the lower-centre "shark fin" and wipes both
   A-pillars but leaves a top-centre notch (a problem for dash cams and driver-assist cameras), needs the driver's blade to
   lead, and its blades "start banging into each other" as joints wear (C1, C2, A6). One commenter dates the move to tandem
   to raked windshields: blades grew until "to avoid interference the wipers had to move in the same direction" (A4).
6. *Stock tandem systems run with roughly an inch of blade length and one spline tooth of arm angle in hand.* A Honda Fit's
   driver blade collided with a 16 in passenger blade where 15 in cleared (F5); a C-Max clicked with 28 in where 27 in was
   expected to clear (E6); on the CR-V, HR-V and 10th/11th-gen Civic one spline tooth is the difference between a visible
   A-pillar gap and the blade leaving the glass (A1, A2, F3, F4). Clearance is also consumed in service by blade friction
   (one blade lagging the other), worn linkage bushings (overrun at both reversals), and by speed (an HR-V blade that stops
   short when stationary reaches the pillar on the highway) (E1, E5, A2).
7. *10th-gen Civic facts from owners:* 650 mm driver and 450 mm passenger blades on hook arms, refillable OEM frames;
   noticeable glass curvature at the passenger edge with the factory blade "miss[ing] contact on some parts"; blades (or blade
   and arm) touch at park when one is lifted on 2019-2020 cars; a one-spline indexing error after a windshield replacement
   takes the blade off the glass (F1-F3). No owner posted pivot positions, arm lengths, sweep angles or a measured wipe
   pattern, and nobody reported running longer blades on a 10th gen.
8. *How practitioners say such linkages are laid out:* 2D sketch constraints in CAD, GeoGebra, the planar-mechanism program
   SAM, or "drawing pins, pieces of card, and rubber bands" (G4, G9). That is the whole of Reddit's methods discussion.

**The five things the brief asked to look for**

| Looked for | Found on Reddit? |
|---|---|
| (1) Anyone maximising wiped area or designing a novel linkage | No design work. One "what tool do I use to design my wiper idea" post with no follow-up (G4); one unanswered "best single-actuator design for maximum area" post (file 05, `4yaora`); owner experiments limited to fitting a longer blade (E3, E4, E6, F5). |
| (2) Two blades on one arm; folding or articulated secondary blades | Only the Lamborghini Countach single-arm twin-blade wiper, as a curiosity (B2). Ideas, never developed: small auxiliary "gap-filler" wipers (A6), a second short wiper for the Cybertruck's unwiped strip (D2), two blades that cam over at each reversal (D6). No folding or articulated secondary blade found. |
| (3) Return stroke different from outward stroke | Not found as a design idea. Only incidental observations: an opposed GM system whose upper blade pauses at the top (B2), a blade that misses a patch only on the return stroke through low arm pressure (F5), and the blade-lip "flip" at reversal (G7). |
| (4) Engineers explaining what limits coverage | Yes, at lay level: best single answers are u/tdscanuck and u/dem_brownies (A4), plus regulation/cost (A5) and packaging (G8). No self-identified wiper-system engineer appears in any thread read. |
| (5) 10th-gen Civic facts from owners | Blade sizes, hook arms, curvature remark, contact at park, one-spline overrun (F1-F3). No pivot locations, arm lengths, wipe-pattern photos examined, or larger-blade trials. |

**Inferences for the project (mine, not Reddit's)**

- A documented coverage optimisation of a two-blade, one-motor linkage would be new to Reddit. The variable-reach driver
  or passenger arm it would probably arrive at is not new to production (item 3), which is useful: those cars are physical
  precedents whose parts diagrams and videos can be studied.
- Reddit's field evidence argues for explicit margins in any optimised design: blade-to-blade clearance near park
  (friction lag, joint play, spline pitch), A-pillar overrun at speed, arm spring pressure per unit blade length, and
  blade conformity at the curved passenger edge.
- Lay critiques point at criteria a pure area metric misses: where each stroke leaves its water (D6, C2), which blade
  leads (C2), whether the top-centre camera zone is wiped (C2, E4), and cycle time (D1, D6).
- Because every coverage percentage on Reddit is a guess, any figure the project publishes should state its denominator
  (glass daylight opening versus regulatory zones).

## 2. Verdict

**Question:** has anyone on Reddit explored optimising a two-blade, single-motor (one-direction crank) wiper linkage for
maximum wiped area, ideally on a specific car?

**Answer: no - not found.** Nothing on Reddit combines even two of the three elements "two blades on one motor",
"linkage design or simulation" and "wiped area as the objective". What exists is listed below in order of closeness.

| # | Thread | What it is | Two blades, one motor? | Linkage design or simulation? | Area as objective? | Outcome |
|---|---|---|---|---|---|---|
| 1 | r/AskEngineers `4yaora` (2016; file 05, 3.3) | "best single actuator wiper design to wipe as much surface area as possible" | one actuator; blade count open | asked for | yes | No answers (treated as homework) |
| 2 | r/MechanicalEngineering `avsezj` (2019; G4) | novice with "an idea about windshield wipers" asks which tool to design the mechanism in | unknown | intended | unknown | Tool suggestions only (SolidWorks sketch, GeoGebra, SAM, card and pins); idea never described |
| 3 | r/AskEngineers `1dsoqz` (2013; G5) | "How does a BMW windshield wiper work?" - a production two-blade system with a linkage-type arm | yes | asks how it works | no (one reply: such arms "allow for more coverage") | Parts-diagram link; no kinematic answer |
| 4 | r/carscirclejerk `1x96je2` (2026; B1) | discovery that RHD Renault Clio II, Twingo II, Wind, Scenic II use an "eccentric" driver arm in a tandem system | yes | no (photos, video) | implied ("sweeps a larger area") | Documents production precedent; no analysis |
| 5 | r/cmaxhybrid `ydq7lb`, r/BMWi3 `1po3coy`, r/cars `pnoi3r`, r/Honda `35vwxf` (E3, E4, E6, F5) | owners fitting longer blades to gain area | yes | no (one parameter, trial and error) | yes | +1 in typically contacts the other blade; one unverified claim of +7 in on an opposed-layout i3 |
| 6 | r/crv `1y6dqrn`, r/HRV `1j7e4zc` (A1, A2) | re-indexing the driver arm on its spline to close the A-pillar gap | yes | no | yes (locally) | Works within one spline tooth; overruns the pillar at speed or one tooth further |
| 7 | r/NoStupidQuestions `dscg9q`, r/cybertruck `17i6gue`, r/inventors `1w1xx6k` (A6, D2, D6) | unbuilt ideas: auxiliary gap-filler wipers, second short wiper, full-width vertical blade, cam-over twin blade | varies | no | yes | Dismissed in-thread on cost, water removal, cycle time |
| 8 | r/mechanical_gifs `7fu7lm`, r/EngineeringPorn `cj1xct` (B6; file 05) | animations of the Mercedes single-arm mechanism | no (one blade) | shown, not analysed | yes (by design) | "Planetary gear and crank"; "a pain if it breaks" |

**How sure is "not found"?** Moderately. The archive title search was exhaustive (both `wiper` and `wipers`, all years) for
r/civic (`wiper` only), r/Honda, r/cars, r/explainlikeimfive, r/AskEngineers, r/MechanicalEngineering, r/engineering,
r/EngineeringPorn, r/theydidthemath, r/W124 (`wiper` only), r/math (`wiper` only), r/Mercedes_Benz (`wipers` only) and
r/NoStupidQuestions (`wiper`; `wipers` only in part); section 4
gives the exact status per subreddit, including those where the archive throttled and only web search was available. A
design thread whose title lacks the word "wiper(s)", or one in a subreddit not listed, would have been missed. Given how
uniformly shallow the engineering-subreddit threads are (33 in r/AskEngineers, 4 in r/MechanicalEngineering, 9 in
r/engineering with "wiper(s)" in the title, none on wipe-pattern design), a substantial hidden body of work is unlikely.

## 3. Thread notes, grouped by theme

Thread IDs (e.g. `2frj78`) are Reddit base-36 post IDs; `https://www.reddit.com/comments/<id>` resolves to the thread.

### 3A. Coverage complaints and "why don't wipers cover everything" explanations

#### A1. r/crv - "Honda CR-V Hybrid - Windshield wiper coverage issue CAN be fixed!" (`1y6dqrn`)
- URL: https://www.reddit.com/r/crv/comments/1y6dqrn/honda_crv_hybrid_windshield_wiper_coverage_issue/
- Date 2026-11-26, score 61, 28 comments. Read status: FULL.
- SOURCE: OP (2025 CR-V Hybrid) says the driver's wiper "leaves a fairly large area of the windshield uncleaned" near the
  A-pillar; the dealer adjusted it free and it "now reaches much closer to the A-pillar". u/otterland (+31): "Pull arm off
  spline, rotate up one notch, reinstall." u/_Just__A__Guy: "is what we do at the dealer". Counter: u/bobbyk1985 - "one notch
  is enough to send it over the A-pillar"; reply: "Sometimes you need to cold set the arm for small adjustments."
  u/cwf_2021: "Mine hits the A pillar sometimes". u/otterland also reversed his Fit's rear wiper motor to park on the other side.
- INFERENCE: On a current Honda the outer reversal point is set by which spline tooth the arm is clamped on, the tooth pitch
  is coarse relative to the A-pillar margin (one tooth can be the difference between a visible gap and overrun), and factory
  assembly scatter is large enough that owners see different gaps on the same model.
- Credibility: medium-high (several first-hand reports, one dealer technician).

#### A2. r/HRV - "Wiper windshield coverage LX'25" (`1j7e4zc`)
- URL: https://www.reddit.com/r/HRV/comments/1j7e4zc/wiper_windshield_coverage_lx25/
- Date 2025-03-09, score 14, 20 comments. Read status: FULL.
- SOURCE: OP posts video of a large unwiped gap at the driver's A-pillar on a month-old HR-V. Replies split between "mine is
  not that large" and "mine does this same thing". u/leefurdwithau: the gap is only on high speed/single wipe when stationary;
  after Honda adjusted the arms "they were going too far and hitting the side of the vehicle" at highway speed. u/Melodic-Picture48:
  re-position the arm to swing wider and fit a shorter blade.
- INFERENCE: The outer reversal position is speed- and load-dependent (linkage compliance plus aerodynamic load), so a
  design that wipes right up to the A-pillar when static will overrun at speed. Any "maximum coverage" design needs an
  explicit dynamic overrun margin at the A-pillar.
- Credibility: medium (first-hand owner reports; no measurements).

#### A3. r/BYD - "S7 Windshield Wipers area is terrible" (`1r3oeya`)
- URL: https://www.reddit.com/r/BYD/comments/1r3oeya/s7_windshield_wipers_area_is_terrible/
- Date 2026-02-13, score 2, 6 comments. Read status: FULL.
- SOURCE: OP: a large part of the passenger side is unwiped; "My old 2003 [BMW] 520d does way better than this by their
  implementation of an eccentric mounting of the wiper arm... well known techniques since way back". u/Potential_Bottle_667:
  a 2015 Ford Focus with opposed blades leaves "the only visible unwiped section ... behind the rear view mirror".
- Credibility: low-medium (owner complaint with photo, not examined).

#### A4. r/explainlikeimfive - cluster of "why don't wipers wipe the whole windshield" threads
The archive title search (terms `wiper`, `wipers`) returned 243 r/explainlikeimfive threads; the ones about coverage are
listed here. The two already in file 05 (`18azgku`, `2vdt02`) are not repeated.

| ID | Date | Title (shortened) | Comments | Read |
|---|---|---|---|---|
| `lh8t51` | 2021-02-11 | Why haven't they changed the windscreen wipers to cover the entire window? | 8 | FULL |
| `36adgc` | 2015-05-17 | Why aren't windshield wipers designed to clean the whole windshield? | 3 | FULL |
| `2yi49f` | 2015-03-10 | Why is there always a small triangle ... that wipers can't reach | 3 | FULL |
| `12fdyx6` | 2023-04-08 | no car windshield wipers ever wipes the entire windshield ... Why | 3 | FULL |
| `2na1mr` | 2014-11-24 | Why haven't vehicle manufacturers developed better wiper blades (never cover the entire window) | 7 | FULL |
| `33d45h` | 2015-04-21 | why do windshield wipers go from right to left ... engineering reason? | 5 | FULL |
| `o7tdkp` | 2021-06-25 | Why do wiper blades push the water into the way of the drivers vision | 6 | FULL |
| `40i7d5` | 2016-01-11 | why does the driver side wiper seem to work so much more effectively | 6 | FULL |
| `mpjwmp` | 2021-04-12 | Why do windshield wipers on school buses move differently | 8 | FULL |
| `5b2kqi` | 2016-11-04 | Why dont they make windscreen wipers ... clear all corners, going left to right or up to down? | 3 | FULL |
| `y7ei7m` | 2022-10-18 | Why hasn't windshield wiper blade technology improved much? (score 939) | 364 | FILTERED |
| `1lpdlp6` | 2025-07-01 | Why has there been no upgrades in windshield wiper technology? | 69 | FILTERED |
| `12fc9bk`, `v59se3`, `5j6dfl`, `1phbmj`, `jy2hbr`, `7dfeoo`, `7dfhof`, `5rpamz` | 2013-2023 | same question, removed by moderators as "very commonly asked" / "why don't" | 1 each | FULL (no content) |

URL pattern: `https://www.reddit.com/r/explainlikeimfive/comments/<ID>/`.

- SOURCE (best answers):
  - u/tdscanuck (`lh8t51`, +9): a simple motor/crank is "very cheap, very simple, and very reliable" but "you're stuck with
    moving in arcs". "You can do better by changing the length of the wiper arm during the stroke; some Mercedes do this, at
    the cost of considerable complexity". Bus-style linkages that pivot the blade need the pivot "relatively far away, which
    puts it way past the bottom of the windshield" - "Nobody wants a wiper arm coming out of the middle of the hood". Full
    coverage needs a linear actuator and tracks: "much more prone to wear, much more expensive".
  - u/dem_brownies (`36adgc`, +4): the oscillating pivot is "easy to seal (only one point of dirt ingress...)", "like 10 parts
    total"; a bus-type wiper has a "pivot point on the wiper" that is "another point of failure" and "works best on a flat
    piece, but typical car windshields have significant curvature"; a track "could get jammed or damaged from road dirt".
  - u/protege-moi (`2yi49f`): each wiper covers "about a quarter of a circle"; reverse the direction and the unwiped spot
    moves to the other side; make them opposed and "you'll end up with a triangle shape in the middle". (Diagram linked.)
  - u/gjones550 (`33d45h`): old cars had centre-out opposed wipers; as windshields got more raked "the wipers [got] bigger to
    the point where to [avoid] interference the wipers had to move in the same direction".
  - u/Skatingraccoon, u/cuddlyfreshsoftness: longer blades "would stick up above the roof" at mid-stroke.
  - u/illogictc (`lh8t51`): standardised blade lengths give economy of scale; a car-specific wiper would lose it.
  - u/_corwin (`40i7d5`): the passenger blade parks on a more curved part of the glass ("tips of passenger blades hanging out
    in midair") and flexes through the stroke; blade tips re-wipe glass just dried by the other blade and wear faster.
  - u/Ratnix (`o7tdkp`): tall drivers look through the top of the glass and value the top of the driver-side arc.
  - u/Spiritual_Jaguar4685 (`mpjwmp`): cars have "'wiper blind spots' in the middle bottom and the top left/right".
  - `y7ei7m`: u/Emeraldstorm3 (+22) wishes wipers "also get that corner on the top passenger side"; replies cite the Mercedes
    arm that "extended a bit further as it pointed towards each top corner", opposed layouts, and "Pantograph wipers ... are
    more corner friendly" (u/RedFiveIron). u/Ernst_: whippletree blades distribute force more evenly than beam blades.
- Numbers: none sourced. No one in these 20 threads quotes a coverage percentage.
- INFERENCE: The moderators' removal reasons ("very commonly asked topic") are themselves evidence that this is one of the
  most-repeated questions on the site, and the answer never goes beyond the same four points: arcs on a rectangle, cost and
  complexity, sealing/reliability of one rotary joint, and "the Mercedes did it". The centre-out-to-tandem history offered by
  u/gjones550 (blade length versus interference) is the only comment that links blade length to the choice of layout.
- Credibility: low-medium overall; u/tdscanuck's answer is the most technically complete (unverified engineer).

#### A5. r/askcarguys - "What determines how many wipers a car has?" (`1hbxdb6`)
- URL: https://www.reddit.com/r/askcarguys/comments/1hbxdb6/ - 2024-12-11, score 2, 23 comments. Read status: FILTERED.
- SOURCE: u/arar55: North American rules "specify what minimum percentage of a windshield must be wiped. So, if one wiper covers
  enough, then one wiper is used, because it's cheaper"; "All the random linkages is what costs them more money." u/AKADriver:
  blade sizes diverged "because windshields got taller" and more raked; "My tiny little Mazda2 has one huge blade that
  covers 90% of the windshield and then a little 14 in blade" for "the upper right"; two equal blades "would leave the upper
  third of the windshield untouched." u/op3l: blade length is capped by glass height on the driver's side and by not extending "beyond the
  windshield"; his car is 26 in / 14 in.
- Numbers: "90%" (owner's impression, Mazda2 driver blade); 26/14 in.
- INFERENCE: A clear lay statement of why modern tandem systems are so asymmetric (long driver blade sized to the glass
  height, short passenger blade as a corner filler) - the same logic that produced the Civic's 650/450 mm pair.
- Credibility: low-medium.

#### A6. r/NoStupidQuestions - cluster of coverage / wipe-direction questions (`dscg9q`, `5mgd1u`, `9yxa65`, `ci545r`, `y9xkmm`, `jy2to5`)
- URL pattern: `https://www.reddit.com/r/NoStupidQuestions/comments/<ID>/`. Dates 2017-01 to 2022-10; 5 to 16 comments each;
  scores 2-9. Read status: FULL (all six). The archive title search returned 409 r/NoStupidQuestions threads with
  "wiper"/"wipers" in the title; the great majority are about parking tickets, rear wipers, lifted wipers and blades.
- SOURCE:
  - `dscg9q` "Why are there no windshield wipers that cover edge to edge on a car?": u/cjnhgcyhg (+12): a blade "moving side to
    side or being able to extend and retract while rotating" is harder to build and easier to damage. u/Ranchette_Geezer: a
    top-and-bottom track is possible but arcs are "faster, cheaper and easier to replace". u/CatholicAggie proposes "a few
    smaller windshield wipers to wipe off the parts the 2 main ones miss", timed "not to overlap with the main wipers"; reply:
    cost versus usefulness. u/JellyTheBear: corner-mounted (opposed) wipers "are near perfect. They miss only small part
    around the rearview mirror. Honda Civic or Seat Leon". u/Worf65: a track is "much more vulnerable" than "the simple single
    rotating joint which is easily sealed".
  - `5mgd1u`: "that track would probably jam up constantly"; Mercedes single wiper cited with a video.
  - `9yxa65` "Why can't there just be 1 big windshield wiper instead of 2?": u/neon_overload posts the standard diagram of wiper
    geometries - plain "single arm ... has the worst coverage of the 4 options"; "'Single arm Controlled' seems like it would
    be better overall, but it's mechanically more complex and slower."
  - `ci545r`: u/diogoscf: "the top passenger isn't properly cleaned. If it were the other way around, a part of the wind shield
    directly in front of the driver would remain uncleaned"; u/DaveB44: type-approval laws "may well specify minimum levels".
  - `y9xkmm` (OP wants opposed wipers because tandem leaves "that lil shark fin at the bottom"): converting an existing car is
    "really impractical"; the mechanism is "a single module" under the cowl.
  - `jy2to5` "Why don't windshield wipers go up and down?": simplicity of the sweeping motion; a track would trap leaves.
- Numbers: none.
- INFERENCE: Same four stock answers as r/explainlikeimfive (A4). The only novel suggestion is the small auxiliary
  "gap-filler" wipers - conceptually the nearest thing on Reddit to a secondary blade - and it gets no technical follow-up.
- Credibility: low-medium.

#### A7. r/Showerthoughts - "People can create such huge and amazing technologies, yet they can't create windshield wipers that wipe the whole window." (`cijjsr`)
- URL: https://www.reddit.com/r/Showerthoughts/comments/cijjsr/ - 2019-07-27, score 229, 20 comments. Read status: FILTERED.
- SOURCE: Posted 17 days after the 5.7k-score thread in file 05 (`cbm69o`). Top reply: "They don't need to because you don't look
  at the corners". u/iquitlurktopostthis: "I have no doubt there exists a large number of patented designs which would work",
  but manufacturers pick "the design which fulfills the requirements at [the lowest] cost". u/Sneakyferret07: "My wifes 2012
  Civic has the two windshield wiper[s] ... open up from the middle and wipe to the sides. About 90% coverage."
- Numbers: "About 90%" for the 9th-gen Civic opposed layout (an owner's eyeball estimate; no basis given).
- Credibility: low.

- Addendum to A6 (also read, FULL, little content): `7tilpv`, `d5f0uh`, `d50dft` ("Is there a difference between the 2
  different windshield wiper designs?", 2018-2019, 2-3 comments each) - u/StealthSecrecy and u/jayman419: tandem is cheapest
  because one motor and a linkage keep the blades in sync; opposed "does a slightly better job at covering the most area" but
  "needs two motors and a computer" (a common belief on Reddit; single-motor opposed linkages are described in C1);
  `op9sid` (2021) and `i7i0se` (2020): "They wipe the maximum area with the least engineering required"; "One of your wiper
  blades is longer than the other and needs to wipe first."

### 3B. Variable-reach arms: the Mercedes monoblade and two-blade systems with one eccentric / articulated arm

#### B1. r/carscirclejerk - "Absolutely useless weird trivia about the Mk2 Renault Clio" (`1x96je2`)
- URL: https://www.reddit.com/r/carscirclejerk/comments/1x96je2/absolutely_useless_weird_trivia_about_the_mk2/
- Date 2026-10-18, score 419, 65 comments archived. Read status: FULL.
- SOURCE: OP noticed that the right-hand-drive Clio II keeps the left-hand-drive tandem layout but "Renault installed a clever
  eccentric sweeping wiper for the RHD driver's side, which sweeps a larger area to compensate for the non-mirrored wiper
  setup", visible as "the more complex hinge mechanism". Owners confirm the same arrangement on the RHD Renault Wind (video
  posted), Twingo II and Scenic II; commenters add Peugeot 206, original Twingo, Opel Zafira A and Astra J as other cars with
  an "eccentric" arm, and BMW E39/E60 as cars that have it on both LHD and RHD. One dissent (u/r34c7123): "The wiper isn't
  eccentric, it's just a straight normal wiper." u/MattG801 (Twingo II): downside is that water "flicks off the upper wiper on
  the passenger side into the driver's view". u/GoodOldBadger: Mercedes had opposed wipers decades before the mono wiper.
- INFERENCE: This is direct evidence of the exact architecture closest to the project's brief - a two-blade, single-motor
  tandem system in which one arm is an articulated/"eccentric" (four-bar) arm that extends reach into the far upper corner -
  fitted to cheap mass-market cars (Clio, Twingo, 206), not only to Mercedes/BMW. Nobody in the thread explains the mechanism
  or quantifies the gain.
- Credibility: medium (photo and video evidence posted; mechanism described only by appearance).

#### B2. r/cars - "Fascinating windshield wiper designs" (`2frj78`)
- URL: https://www.reddit.com/r/cars/comments/2frj78/fascinating_windshield_wiper_designs/
- Date 2014-09-08, score 250, 213 comments archived. Read status: FILTERED (top-scored and keyword-matching comments).
- SOURCE: Catalogue thread. Listed designs: Lamborghini Countach single arm with two blades (pantograph-style); Honda Fit
  blade nook; Seat Altea wipers parked in the A-pillars; Mercedes single arm (links to an animation of the mechanism);
  8th-gen Civic opposed pattern with "like 28 inch wipers"; 2012 Ford Focus opposed with "dual direct-drive electric motors"
  that alternate up/down park to even blade set (u/engineerbro22); Pontiac G8 with ~11 in passenger and ~26 in driver blades;
  Crown Victoria: "only like 60% of the passenger window gets wiped"; Colani truck concept with three blades on a central
  rotating hub; Citroen AX/ZX/C1 fixed central single blade with "no reaching mechanism". u/angryundead on a '94 Cutlass
  Supreme opposed system: the top wiper "has to pause longer at apex by just a fraction and it moves ever-so-slightly faster".
  u/urgrandpasdog: with two tandem wipers "one of the top corners of the windshield can't get wiped", so the pattern is
  biased to the driver's side.
- Numbers: "60%" of the passenger side (Crown Vic, impression); blade sizes as above.
- INFERENCE: The Cutlass comment is a first-hand observation of the non-uniform phase/dwell needed between two overlapping
  blades driven from one motor - the same timing problem any collision-free maximum-overlap design has to solve.
- Credibility: medium (owner observations; engineerbro22's flair/claims unverified).

#### B3. r/Cartalk - "What's that car that has a windshield wiper that looks like ... swaying side to side?" (`1oabw7q`)
- URL: https://www.reddit.com/r/Cartalk/comments/1oabw7q/ - 2025-10-19, score 15, 10 comments. Read status: FULL.
- SOURCE: Identification thread. u/NomDePlume007 (+29): "The 124 Mercedes models featured a single windscreen wiper with an
  eccentric mechanism to cover the upper corners of the windshield." W202 also named. No numbers.
- Credibility: low (identification only).

#### B4. r/cars - "Were single blade windshield wipers any good (ala 90's Mercedes) ?" (`5jslxo`)
- URL: https://www.reddit.com/r/cars/comments/5jslxo/ - 2016-12-22, score 3, 11 comments. Read status: FULL.
- SOURCE: Owners: "They worked well, but needs to be correctly maintained. (Lubrication)"; two 200k-mile cars "no issues";
  u/MachWun: the blade "extends towards the outter edges ... and when it's up and down, it pulls the wiper blade down closer
  to the lower portion"; u/Chucky332 and u/Polymathic: it "covers more surface area of the windshield than any 2-wiper set up
  I have seen" (impression). Negatives: two owners "could never get the blades to clear the screen without smearing" in the
  driver's view. u/eneka: "Our 03' e class does that, the drivers side wiper moves upward a bit" (two-blade W211).
- Credibility: medium (first-hand owners; coverage claims are impressions).

#### B5. Mercedes monoblade service threads (r/W201enthusiasts `1ocp0ds`; r/W124 `1rm5njx`, `1v2q0z0`)
- URLs: https://www.reddit.com/r/W201enthusiasts/comments/1ocp0ds/ (2025-10-21, 4 comments);
  https://www.reddit.com/r/W124/comments/1rm5njx/ (2026-03-06, 13 comments); https://www.reddit.com/r/W124/comments/1v2q0z0/
  (fetched, not read). Read status: FULL for the first two.
- SOURCE: W201: "all the teeth on the U-shaped gear were completely broken"; a 3D-printed replacement gear sells for about
  EUR 30 and "works like a charm" after 5 years (u/MrDopey); early mechanisms had metal gears, later ones plastic. W124:
  a wiper parking on the wrong side is fixed by turning the arm 180 degrees on the linkage ("There is a linkage. Take it out
  and you will see").
- INFERENCE: The known weak point of the geared eccentric hub is gear-tooth failure (plastic sector gear), supporting the
  community's "clever but maintenance-sensitive" verdict. No kinematic description is given in these subs.
- Credibility: medium (owner repairs).

#### B6. r/mechanical_gifs - "Wiper mechanism - xpost from r/interestingasfuck" (`7fu7lm`)
- URL: https://www.reddit.com/r/mechanical_gifs/comments/7fu7lm/wiper_mechanism_xpost_from_rinterestingasfuck/
- Date 2017-11-27, score 331, 28 comments archived. Read status: FILTERED (GIF not viewable here).
- SOURCE: Animated GIF of a single-arm extending wiper mechanism, identified by u/Kanevex as the "Late 80's to mid-90's
  Mercedes-Benz wiper mechanism. Cool to use, but a pain if it breaks." u/xfile345: "As the blade approaches the middle of the
  windshield, the blade gets pulled down so that it won't just extend off the glass, but wipes straight across instead."
  u/MuaddibMcFly: compared with an ordinary two-wiper linkage, "a planetary gear and crank aren't that much worse"; a bot
  reply shows the discussion linked it to the Tusi couple (a circle rolling inside one of twice its diameter gives
  straight-line motion). u/ICanAdmitIWasWrong (+48): "I've thought that there must be a simple way to get the corners and I
  never thought of this." u/AlekBalderdash: "Tall person here ... The corners get used, but not by everyone."
- INFERENCE: The best lay description on Reddit of the mechanism class: a crank plus planetary (hypocycloid-type) gear that
  modulates arm length twice per sweep. Nobody derives the path or the coverage. For a two-blade project the relevant
  takeaway is that a gear-phased radial modulation at twice the sweep frequency is what turns an arc into a flattened
  "M"/"W" path.
- Credibility: medium (identification consistent with other threads; mechanism details from a GIF).

#### B7. r/EngineeringPorn - wiper posts (`twxstj`, `vt4c1i`, `xb9ebj`; `cj1xct` is in file 05)
- URLs: `https://www.reddit.com/r/EngineeringPorn/comments/<ID>/`; 2022-04 to 2022-09; 0-7 comments. Read status: FULL.
- SOURCE: `twxstj` (a video on the intermittent-wiper story): u/ZGTI61: "Mercedes Benz reinvented the wipers by removing one of
  them. They found they could cover more glass with a single centrally mounted wiper blade with eccentric length. The W124 and
  W140 had this system." `vt4c1i` ("The tilting wiper is wild", a crossposted GIF) and `xb9ebj` ("Windscreen wipers mechanism",
  a video) have no technical comments.
- Credibility: low (assertion without numbers).

#### B8. Mercedes monoblade owner threads (r/mercedes_benz `2nlbbr`; r/W201enthusiasts `rapqbn`)
- URLs: https://www.reddit.com/r/mercedes_benz/comments/2nlbbr/ (2014-11-27, 11 comments);
  https://www.reddit.com/r/W201enthusiasts/comments/rapqbn/ (2021-12-07, score 13, 18 comments). Read status: FULL (both).
- SOURCE: `2nlbbr`: owners of five-plus cars report the mechanism "just work[s]"; it contains "a large gear" and, per
  u/Kyliobro, the service manual calls for lubrication "to ensure speed with each wipe - one slowed right down ... greased
  it [and] it now flies across the screen"; "the same Mechanism is utilised on the Pagani Zondas" (unverified).
  `rapqbn` ("DTM wiper mod"): u/560guy moved the park position to vertical by re-indexing the crank ("cam") on the motor
  shaft: "It starts from the middle, wipes to the left, full swipe to the right, then half swipes to the left before stopping
  in the center"; he "re-lubricated the transmission and ring gear". Another owner's arm "swipes all the way but doesn't
  extend" - diagnosis: "Transmission is probably seized."
- INFERENCE: Two facts useful for a one-direction-motor design: (i) park position is purely the crank phase at which the
  motor's park switch stops, so it can be placed anywhere in the cycle; (ii) in the Mercedes unit the sweep and the
  extension are separate kinematic paths (the arm can still sweep with the extension gearing seized), with a ring gear in
  the extension path.
- Credibility: medium (first-hand modification and repairs).

### 3C. Opposed versus tandem layouts, wipe direction, LHD/RHD mirroring

#### C1. r/CarsIndia - "Why don't more car companies use these kind of wipers ?" (`1b2sgxp`)
- URL: https://www.reddit.com/r/CarsIndia/comments/1b2sgxp/why_dont_more_car_companies_use_these_kind_of/
- Date 2024-02-29, score 389, 38 comments. Read status: FULL.
- SOURCE: Video of opposed wipers on a Tata Hexa; OP thinks it "probably covers more area" and avoids LHD/RHD variants. Top
  reply (u/cfc19, +329, "Total guess"): needs "an extra gear installed to the wiper motor to reverse the direction" - extra
  cost and failure point. Others wrongly assume two motors; u/Skull_Reaper101 and u/maybeshali say a single motor does it.
  u/OkCall2196 links a short video of a single-motor opposed linkage and calls one link "the weakest link". u/dvishall: with
  wear and backlash "the wipers start banging into each other.... It's a pretty hopeless design". Civic (2007) owners: "Very
  functional." u/Yaksha8 (Hexa owner): blades wear early.
- Credibility: low-medium (popular guesses; two owner reports).

#### C2. r/CarTalkUK - "Which wipers do you prefer?" (`1fsuuqz`)
- URL: https://www.reddit.com/r/CarTalkUK/comments/1fsuuqz/which_wipers_do_you_prefer/
- Date 2024-09-30, score 28, 53 comments. Read status: FULL.
- SOURCE: Poll: A = tandem, B = opposed. OP prefers B because "you don't get a lil shark fin in the middle". u/sjr0754: with B
  check that the driver's-side blade goes first - on a Peugeot 308/Citroen C4 the other order "is annoying in heavy rain".
  u/emersonhardisty likes "the resulting swept area" of B. u/ciaoqueen: "The classic Monoblade, on paper the best wiper ever,
  more coverage than any other design"; and "If type A is cantilevered on the passenger side then it's superior to type B", but
  "very few cars have that, a few of the big Lexuses did and some of the VH Astons do." u/giblets46: the W205 C-Class has two
  wipers but "the smaller passenger side does a mini wobble to 'reach' the corner". Two E-Class owners: the single wiper
  "can't keep up in the worst weather". u/davie18: on an opposed-wiper Civic a dash cam cannot sit in the usual top-centre spot.
  u/upinsmoke28: "I always think the b are going to hit eachother and get stuck".
- INFERENCE: "Cantilevered on the passenger side" and the W205 "mini wobble" are lay descriptions of a variable-reach
  passenger arm in a tandem system - a second production family (besides the Clio/BMW driver-side type in B1) where one of
  two blades changes reach during the stroke.
- Credibility: medium (many first-hand owner impressions, no measurements).

#### C3. r/explainlikeimfive - "Why do windshield wipers push the water to the drivers side?" (`2y6mas`) and "Why do windshield wipers go from right to left?" (`3bcil4`)
- URLs: https://www.reddit.com/r/explainlikeimfive/comments/2y6mas/ and https://www.reddit.com/r/explainlikeimfive/comments/3bcil4/
- Dates 2015-03-06 (score 9, 3 comments) and 2015-06-27 (score 1, 5 comments). Read status: FULL (both).
- SOURCE: u/Kitworks: the driver's side "gets wiped by both wipers. The overlapping arcs cover almost the entire driver's half".
  u/ModMini: the arm's radial motion "leaves an unwiped triangle shaped arc in the corner opposite the wiper arm mount point",
  so the layout puts that triangle on the passenger side, and the blade stops vertical in front of the driver. u/lohborn:
  the left wiper "reaches the highest point right in front of the driver". u/arabchic: reversing the direction would leave
  "a spot in the top left that wouldn't get wiped"; Honda Civics (8th gen) instead send the blades in opposite directions.
- Credibility: low-medium (lay but geometrically correct explanations).

#### C4. r/explainlikeimfive - "Why do car windshield wipers go at the same time but bus windshield wipers do not?" (`1m97xx`)
- URL: https://www.reddit.com/r/explainlikeimfive/comments/1m97xx/ - 2013-09-12, score 1, 4 comments. Read status: FULL.
- SOURCE: u/rupert1920: car wipers "cover overlapping areas. Therefore they need to make sure they don't cover the same area
  at the same time and get tangled up"; bus wipers do not overlap, so two unsynchronised motors are acceptable.
- INFERENCE: States the basic constraint of this project in one line: overlap of the two swept regions is only possible if
  the two blades are mechanically phased.
- Credibility: low-medium.

#### C5. r/NoStupidQuestions - "Why do windshield wipers go from right to left?" (`q0w5ee`) and "Do Windshield wipers wipe in the opposite direction on cars built for ... the left side of the road?" (`dm5z6w`)
- URLs: https://www.reddit.com/r/NoStupidQuestions/comments/q0w5ee/ (2021-10-04, 6 comments) and
  https://www.reddit.com/r/NoStupidQuestions/comments/dm5z6w/ (2019-10-23, 3 comments). Read status: FULL (both).
- SOURCE: Short answers only: park out of sight, single motor under the cowl, "Clears the maximum amount of water from the
  driver's vision"; yes, RHD cars are usually mirrored; Ford Fusion given as an opposed example. No engineering content.
- Credibility: low.

### 3D. Single fixed wipers, pantographs, three wipers, linear and other exotic layouts

#### D1. r/electricvehicles - "A new picture of a Tesla Cybertruck appears to show its lone windshield wiper leaves a lot of the window dirty" (`11pxd7x`)
- URL: https://www.reddit.com/r/electricvehicles/comments/11pxd7x/a_new_picture_of_a_tesla_cybertruck_appears_to/
- Date 2023-03-13, score 35, 161 comments archived. Read status: FILTERED.
- SOURCE: u/Car-face (+104): single wipers are "a solved problem" - previous-gen Toyota Yaris ("Nice little pantograph
  mechanism") and the Mercedes monowiper gave good coverage "through either an eccentric linkage or variable sweep".
  u/droids4evr (+47): monowipers either miss large areas, are "prone to mechanical issues because of the complicated linkages
  required to reach most of the windshield corners", or cannot hold enough pressure along a long blade at speed.
  u/ArlesChatless (Mercedes owner): the system was "relatively mechanically simple and fairly reliable" but "made the car rock
  back and forth on high". u/drdabbles: torque to clear snow with one long arm is high and "the tip is moving absurdly fast and
  is hard to accelerate and decelerate". u/TheBowerbird and others: every windshield has unwiped area when arcs meet a
  rectangle. u/Otispunkmeyer86: the X300 Jaguar XJ used a plain central single wiper - "No pantograph mechanism or eccentric
  cam motion."
- Credibility: medium (consistent with engineering sources; owner anecdote on body rock is first-hand).

#### D2. Cybertruck single-wiper cluster: r/cybertruck `15tgzdc`, `17i6gue`; r/MotorBuzz `1pzvg7g`
- URLs: https://www.reddit.com/r/cybertruck/comments/15tgzdc/ (2023-08-17, score 183, 98 comments),
  https://www.reddit.com/r/cybertruck/comments/17i6gue/ (2023-10-28, score 103, 131 comments),
  https://www.reddit.com/r/MotorBuzz/comments/1pzvg7g/ (2025-12-30, score 462, 158 comments). Read status: FILTERED (all three).
- SOURCE: Photos comparing the Cybertruck's single-blade pattern with a Model Y's. Defenders: "the top 20% of the cybertruck
  windshield is ... heavily tinted and not for typical use"; "It has to meet FMVSS". Critics: "25% of the winshield is not
  covered" (u/bub1q, eyeballed from a photo) and one big blade cannot cycle as fast as two small ones. u/avar proposes a
  second small wiper for the unwiped strip, sweeping only "from say 90 deg to 60 deg, or whatever is sufficient to overlap with
  the main wiper". u/Desperate-Climate960 suggests a "perpendicular wiper system actuated with a linear magnet track". The
  2025 r/MotorBuzz post (a reposted article, unverified) says the ~4 ft blade suffers "pressure [that] differs dramatically
  from root to tip", arm flex and a struggling motor, and that Tesla's next vehicle reverted to two wipers. Many commenters
  hold up the Mercedes monoblade as the single wiper done right; u/Strategerizer quotes a description of it as "driven by a
  motor that only turns one way, using internal gears and rods to move the arm in an outward 'W' pattern".
- Numbers: "top 20%" tinted band; "25%" unwiped (both eyeballed, unsourced); blade "4 feet" (article).
- INFERENCE: Useful as a recent, widely discussed case of what goes wrong when reach is bought with blade length alone:
  pressure distribution, arm stiffness, motor torque and cycle time. The project's 650 mm blade is well inside normal
  practice, but any arm extension that adds effective radius inherits the same scaling.
- Credibility: low-medium (fan forum; article repost not verified).

#### D3. r/teslamotors - "Tesla Roadster makes car show debut at Grand Basel" (`9cwbwy`)
- URL: https://www.reddit.com/r/teslamotors/comments/9cwbwy/ - 2018-09-04, score 468, 122 comments. Read status: FILTERED.
- SOURCE: Sub-thread on the prototype's single two-arm wiper. u/ShelterInFace: "It has two arms. I think it may actually rotate
  on the blade connection so the wiper stays closer to vertical" - i.e. a pantograph - "to reduce the arc so it covers the area
  from left to right better than a normal one arm wiper". A long argument follows over whether Mercedes W126 wipers count as
  "pantograph", settled by reference to the figures in Wikipedia's wiper-geometry section. u/drshuffle proposes a slit under
  the windscreen with a knob carrying a side-to-side blade.
- Credibility: low (speculation from photos).

#### D4. r/mildlyinteresting - "This vehicle has three windshield wipers" (`2atn1y`)
- URL: https://www.reddit.com/r/mildlyinteresting/comments/2atn1y/ - 2014-07-16, score 2023, 285 comments. Read status: FILTERED.
- SOURCE: Toyota FJ Cruiser. u/spence868 (+261): "All fj cruisers have 3. Because of the short wide windshield." u/12LetterName:
  "The one on the drivers side is 16 inches. The other two are 14 inches." u/FantasticTony: "And yet it still leaves those
  little triangles where the wipers don't reach." MGB and 1980s-90s Toyota wagons also cited as three-wiper cars.
- INFERENCE: Three short tandem blades are the production answer to a low aspect-ratio (short, wide) glass; even then the
  inter-blade cusps remain.
- Credibility: medium (owner-confirmed blade sizes).

#### D5. r/whatisthiscar - "What does this rotating windshield wiper come equipped on?" (`1fuigsm`)
- URL: https://www.reddit.com/r/whatisthiscar/comments/1fuigsm/ - 2024-10-02, score 1768, 103 comments. Read status: FILTERED.
- SOURCE: Identified as the Marchi eleMMent / Luigi Colani concept trucks: blades on a central hub that rotates continuously
  through 360 degrees on a circular windscreen. No coverage or mechanism discussion beyond identification.
- INFERENCE: The only "one motor turning one way with no reversing linkage" wiper that turned up - it works only because the
  glass itself is a disc. Not transferable to a trapezoidal windshield.
- Credibility: low (identification only).

#### D6. r/inventors - "Is there any reason this wouldn't work?" (`1w1xx6k`)
- URL: https://www.reddit.com/r/inventors/comments/1w1xx6k/ - 2026-08-29, score 28, 58 comments. Read status: FILTERED.
- SOURCE: OP's sketch (image not examined) of a full-width blade that travels up and down the glass instead of two arcs.
  Objections: "Where would the water go exactly? It would wipe the water up, and as the wiper moves down the water goes down
  the window again" (u/ErwinHolland1991, +44); the mechanism "would have to be fairly complex" and not "space efficient under
  the hood"; cycle time would be longer and "in a heavy rain, the swiping time is key"; "windscreens aren't just rectangles of
  glass"; "linear motion is more of a pain ... than rotational movement". u/kalabaddon suggests two blades on a pivot that cam
  over at each reversal so a different blade wipes each direction.
- INFERENCE: The water-removal objection is a real design criterion that pure "area covered" metrics miss: a wipe pattern
  must end each stroke by pushing water off an edge of the glass (A-pillar or cowl), not parking it inside the field of view.
- Credibility: low-medium (lay critique, but the objections are physically sound).

#### D7. r/Honda - "that wiper so comically small" (`1kvdcum`)
- URL: https://www.reddit.com/r/Honda/comments/1kvdcum/ - 2025-05-25, score 1817, 223 comments. Read status: FILTERED.
- SOURCE: Photo of a very short rear wiper on a GM-built Honda/Acura EV. Mostly brand jokes. u/Grand-wazoo: "an auto-extending
  and retracting rear wiper that reaches the entire window ... a million dollar patent". u/xxxtanacon: should have had a
  top-mounted pantograph wiper. u/News_without_Words: "Mercedes solved this with their articulating singe front wiper."
- Credibility: low.

- Addendum to D2: r/RealTesla `12md4kl` "Cybertruck's Big Dumb Wiper Wipes as Good as It Looks" (2023-04-14, score 143, 131
  comments; https://www.reddit.com/r/RealTesla/comments/12md4kl/). Read status: FILTERED. Mostly ridicule and replacement-
  cost worries. Technical points: u/SafeAndSane04 - with a long arm "the harder it is to maintain contact farther from the
  wiper motor"; u/IrishGoodbye5782 - a single wiper pivoted at the driver's side "puts too much load on the motor", it
  should be centred; u/HotIce05 - "My Model Y wipers don't clean the passenger side at the lowest and highest points in their
  sweep"; u/navigationallyaided - the W124 mono wiper used a standard Bosch/SWF blade with dealer-only refills.

### 3E. Owner modifications: longer blades, re-indexing arms, blades colliding or overrunning the glass

#### E1. r/cars - "My wiper blades are clipping against each other when they are moving" (`7xy22t`)
- URL: https://www.reddit.com/r/cars/comments/7xy22t/my_wiper_blades_are_clipping_against_each_other/
- Date 2018-02-16, score 5, 14 comments. Read status: FULL.
- SOURCE: OP: the driver-blade tip "occasionally gets snagged on the bottom of the passenger side blade at the beginning of
  the arching motion"; it began after running the wipers while frozen to the glass. Diagnoses offered: a blade that is too
  long; an arm slipped "a couple of teeth" on its spline; worn "wiper arm bushings" letting the passenger blade "move ahead of
  the driver side wiper and block its way"; u/onetimerone: after disassembly "almost all models require a particular point in
  the sweep for re-connection to the motor". u/jadenkanam: after a slipped arm the blades "would clip and then catch on each
  other enough to lift off the windshield" at a certain speed.
- INFERENCE: On stock tandem systems the clearance between the driver-blade tip and the passenger-blade heel near park is
  small enough that one spline tooth of slip or bushing wear produces contact. A maximum-overlap design therefore needs a
  stated clearance budget for spline indexing, joint play and speed-dependent lag.
- Credibility: medium (several matching first-hand accounts).

#### E2. r/fordescape - "Is it normal for the wipers not to go all the way to the edge of the windshield on the driver's side?" (`10fjl2m`)
- URL: https://www.reddit.com/r/fordescape/comments/10fjl2m/ - 2023-01-18, score 11, 17 comments. Read status: FULL.
- SOURCE: Photo of an unwiped strip at the driver's edge (2019 Escape, opposed wipers). Fixes reported: re-seat the arms on
  the factory registration marks ("a small notch in the black border ... where the wiper should rest"); one tech had swapped
  the two arms (they carry a stamp for side). u/thermal_shock: after refitting, "My issue was them hitting each other ... had
  to tweak them a bit". Others: "mine does this too", "I hate the blind spot it causes".
- Credibility: medium.

#### E3. r/cars - "Bigger wipers? Camry CE 2001" (`pnoi3r`) and "New wipers leaving tiny triangle =(" (`as39me`)
- URLs: https://www.reddit.com/r/cars/comments/pnoi3r/ (2021-09-13, 9 comments), https://www.reddit.com/r/cars/comments/as39me/
  (2019-02-18, 8 comments). Read status: FULL (both).
- SOURCE: Camry owner (21 in / 19 in) wants a 20 in passenger blade because "The gap between the windshield wipers drives me up
  a tree". Replies: fine "as long as the wipers don't touch when down"; u/TempleSquare: "It's not the motor, it's the spring
  pressure" - a blade ~5 in oversize "wiped slightly worse because more surface area meant less pressure"; u/N0Ultimatum has
  upsized where "the factory wanted it to have a huge unwiped spot at the bottom. Just do the math and make sure they won't
  make contact." Corolla owner (26 in / 16 in): new aftermarket blades of the nominal sizes leave a triangle "about 1.5cm"
  wide at its base between the two blades that the old OEM blades wiped.
- INFERENCE: The lower-centre cusp between the two arcs is sensitive to a few millimetres of actual rubber length (nominal
  "26 in" blades differ by brand), which again shows how tightly stock patterns are trimmed. Longer blades at constant arm
  spring force lower the line pressure - a wipe-quality constraint on simply lengthening blades.
- Credibility: medium (first-hand).

#### E4. r/BMWi3 - "BMW i3 front windscreen wiper blades specifications" (`1po3coy`)
- URL: https://www.reddit.com/r/BMWi3/comments/1po3coy/ - 2025-12-16, score 2, 19 comments. Read status: FILTERED.
- SOURCE: OP asks whether both blades can be 28 in instead of 28 in + 21 in: "Benefits i find is the much increased screen wipe
  area". He then reports: "I tried my driver side 28 in on passenger side. Only difference is the much larger screen coverage
  area, no undesirable side effects seen", and says he once drove an i3 fitted with two 28 in blades. Others: "I would suspect
  it's not possible and they'd collide"; the true driver spec is 750 mm (~30 in); u/dehydrogen (car with the camera option,
  30 in + 21 in): "They would smack into each other if I did not get this sizing. They would not clean the area of the camera".
- Numbers: stock 750 mm (or 28 in) + 21 in; trial of 28 in on the passenger side (+7 in) without reported contact.
- INFERENCE: The only Reddit report found of an owner deliberately upsizing a blade specifically to increase wiped area and
  claiming success - on an opposed-layout car, with no photos or measurements, and contradicted by another owner. Weak
  evidence, but it shows the "just fit a longer blade" experiment is the entire extent of hobbyist coverage optimisation.
- Credibility: low (single unverified claim, disputed in-thread).

#### E5. r/MechanicAdvice - blades catching each other or overrunning (`c2xgib`, `1hhk2xr`, `xw7fv6`); r/fordescape `ge85iv`
- URLs: https://www.reddit.com/r/MechanicAdvice/comments/c2xgib/ (2019-06-20, 19 comments), /1hhk2xr/ (2024-12-19, 43
  comments), /xw7fv6/ (2022-10-05, 6 comments; fetched, not read); https://www.reddit.com/r/fordescape/comments/ge85iv/
  (2020-05-05, 14 comments). Read status: FULL `c2xgib`; FILTERED `1hhk2xr`, `ge85iv`; not read `xw7fv6`.
- SOURCE: `c2xgib` (Vauxhall Corsa, 26 in / 16 in): the driver blade "keeps catching" the passenger blade. u/Waitits2015: the
  wipers are "slightly out of sync": the passenger arm "comes up a fraction of a second before the driver's side. The
  overlap may be enough to cause the interference." OP's fix: new blades - "my drivers side was sticking so
  much it was throwing the timing out". `1hhk2xr` ('06 Accord): blades "smacking the edge of the windshield on both sides of
  the arc"; cause confirmed by OP as worn "wiper linkage BUSHINGS" (a Dorman bushing kit fixed it). `ge85iv` (2014 Escape,
  opposed, two motors): after refitting arms "they wack each other with great force"; fix is to run one cycle with arms off,
  then set each blade on the glass alignment marks; workshop note quoted: "LH wiper pivot arm is always positioned above the
  RH windshield wiper arm".
- INFERENCE: Three separate mechanisms eat clearance in service: blade friction (lag of one blade relative to the other),
  joint wear (overrun at both reversals), and assembly indexing. Each was enough on a stock car to cause contact.
- Credibility: medium-high (problems resolved and causes confirmed by the posters).

#### E6. r/cmaxhybrid - "can I install oversized wipers on passenger side of a 2015 C-Max" (`ydq7lb`)
- URL: https://www.reddit.com/r/cmaxhybrid/comments/ydq7lb/ - 2022-10-26, score 2, 5 comments. Read status: FULL.
- SOURCE: OP: from the passenger seat "the windshield wipers don't wipe as high up the windshield as I would like"; asks
  about a 27 or 28 in blade. Another owner: "mine leave like 1ft unclean on top" and considers cutting down a 29-30 in blade.
  OP's update after trying it: driver side 29 in fitted; a 28 in on the passenger side "was just a hair too long. The wipers works, but there was a tiny,
  audible click at about 1/5 the way through the motion"; he expects 27 in to fit. u/VictorMortimer: "Standard rule with wiper blades: If it fits, it works."
- Numbers: 28 in passenger blade makes contact about one-fifth of the way through the stroke; 27 in presumed to clear.
- INFERENCE: A documented owner experiment aimed explicitly at more wiped area. It locates the interference early in the
  stroke (near park, where the blades are closest), which is the same place E1 and E5 report contact. Margin again ~1 in.
- Credibility: medium (first-hand trial with a specific observation).

#### E7. r/cars - "Is the passenger side wiper usually shorter than the driver side wiper?" (`ltwms`)
- URL: https://www.reddit.com/r/cars/comments/ltwms/ - 2011-10-30, score 1, 10 comments. Read status: FULL.
- SOURCE: u/frankie-dr: "The driver's side wiper is not lengthened, the passenger side wiper is shortened", because "in the resting
  position, the end will normally be near the passenger side edge"; the driver blade "will reach nearly the top". u/anderson2230 (parts trade): most cars from the early 1990s on have two sizes.
  Examples: Ford Contour 22/20 in, Nissan Altima 26/17 in. u/el_muerte17: "Think about the shape of the windshield, the arc each
  wiper follows, and how they overlap each other."
- INFERENCE: States the constraint that sets passenger blade length in a tandem system: at park the passenger blade tip must
  stay inside the glass edge on the passenger side (its pivot is near the centre), not the height of the glass.
- Credibility: medium.

### 3F. 10th-gen Civic (2016-2021) and neighbouring Honda models

The archive title search returned 199 r/civic threads with "wiper" in the title (plus "wipers" titles, see section 4) and
268 in r/Honda. Almost all are blade-replacement, washer or rear-wiper questions. Every thread whose title suggested front
wipe pattern, blade size, blades touching, overrun or arm adjustment was read; the ones with usable content follow.

#### F1. r/civic - "2020 touring, is it normal for the wiper blade to touch like that sometimes?" (`sfp0s7`)
- URL: https://www.reddit.com/r/civic/comments/sfp0s7/2020_touring_is_it_normal_for_the_wiper_blade_to/
- Date 2022-01-29, score 11, 22 comments. Read status: FULL (video not viewable; post body deleted).
- SOURCE: Owner of a 2020 (10th-gen) Touring asks whether it is normal for "the wiper blade to touch like that". Replies:
  "Yeah my 19 does that. Just move them down" (u/Hello_IamBob); "Always has for me"; "It's not hitting unless he picks it up.
  Unrelated to function." (u/nta1646); one suggests a slightly shorter blade and is voted down.
- INFERENCE: The video is gone, so exactly what touches is not recoverable. The replies imply that on 2019-2020 cars the two
  blades (or a blade and the other arm) sit close enough at park that they make contact when one is lifted or disturbed, and
  that owners regard this as normal. That is consistent with near-zero park clearance on the stock 650/450 mm layout, but it
  is an inference from comments, not a measurement.
- Credibility: medium for "contact at park is commonly seen"; low for any geometric detail.

#### F2. r/civic - blade size confirmations for the 10th gen (`19d3zsx`, `bdtwcx`, `hwvt7u`, `7stabn`; r/Honda `asdx5t`, `ej9gmx`)
- URLs: https://www.reddit.com/r/civic/comments/19d3zsx/ (2024-01-22), /bdtwcx/ (2019-04-16), /hwvt7u/ (2020-07-24),
  /7stabn/ (2018-01-25); https://www.reddit.com/r/Honda/comments/asdx5t/ (2019-02-19), /ej9gmx/ (2020-01-03).
  Read status: FULL (all six; each has 1-9 comments).
- SOURCE: 2018 Civic LX: "650 mm for driver, 450 for passenger" (u/GroveStreet_CJ; u/tofu2012 agrees). 2017 Civic: passenger
  blade is 18 in on a U-hook arm; a Bosch 18A (less curved) and 18B (more curved) both "worked completely fine"; "the Civic
  10th gen has quite some windshield curvature"; u/jayemo: the factory blade "left [streaks] and missed contact on some parts
  even with new inserts". 2019 Civic Coupe: one site lists "26 in Driver and 18 in Passenger" (unconfirmed in thread). OEM
  rubber-insert part numbers quoted by u/similar_observation: 76622-TDK-J01, 76632-T6L-H03 (and 76632-T5A-J03 for the
  hatchback rear) - not verified here. Several replies say the OEM blades are refillable frames meant to be kept.
- Numbers: 650 mm / 450 mm (26 in / 18 in) front blades.
- INFERENCE: Confirms the project's blade lengths from owners. The passenger-side curvature remark matters for any design
  that swings the 450 mm blade further outboard: contact pressure at the curved edge is already marginal with stock blades.
- Credibility: medium-high for sizes (multiple owners; matches file 01); part numbers unverified.

#### F3. r/civic - "Honda Civic 2019 rs wiper problem" (`1wvxg1i`)
- URL: https://www.reddit.com/r/civic/comments/1wvxg1i/honda_civic_2019_rs_wiper_problem/
- Date 2026-10-02, score 10, 15 comments. Read status: FULL (video not viewable).
- SOURCE: On a 2019 (10th-gen) Civic the wiper "is wipe over the windshield" and on the way back "damaged the glass";
  the blades are stated to be the correct length and the problem "start[ed] a week ago". u/EBs4G3 (+9): if the windshield was
  replaced "they probably didn't bolt the arms back in the right spot". u/Ancient-Session-6816: "the wiper arm needs to be
  removed and re-positioned one spline"; stop the wipers at the furthest point to check. A side argument about whether a
  puller is needed for the arm.
- INFERENCE: On the 10th gen a one-spline error in arm indexing is enough to carry the stock blade off the glass at the
  outer reversal - i.e. the factory pattern already runs within roughly one spline pitch of the glass edge on that side.
  (File 01 or a service manual would be needed to turn "one spline" into degrees; not stated on Reddit.)
- Credibility: medium (diagnosis from a video by several commenters; consistent with E-section threads).

#### F4. 11th-gen Civic (2022+) threads examined and found not to be about coverage (`1lzkzvs`, `1g7eja9`, `1101yz1`, `108ybcw`, `x3ct71`, `18rfsah`, `1e43d7w`, `1jp3605`)
- URLs: `https://www.reddit.com/r/civic/comments/<ID>/`; 2022-09 to 2025-07; 2 to 93 comments. Read status: FULL for the small
  ones, FILTERED for `1lzkzvs` (93), `1g7eja9` (83), `1101yz1` (37).
- SOURCE: The "11th gen wiper design is terrible" complaints are about (a) washer jets built into the blades that "dribble"
  and get blown off at speed, (b) proprietary blade attachments, and (c) arms that hit the hood unless service mode is used.
  `108ybcw` ("wiper dead spot") is a blade-contact fault in freezing weather, not a pattern gap. Two threads are about
  overrun: `x3ct71` - after a windshield replacement the wipers "go [too] far to the left causing driver-side wiper to hit the
  car itself" and "sit [too] high"; `18rfsah` ('22 EX-L) - driver blade "hitting the exterior of the A pillar", fix is to
  rotate the arm "(1) 'notch' or spline" (u/hallstevenson). `1101yz1` OP notes his 10th gen had cowl "hydro cannons" washers.
- INFERENCE: Same one-spline sensitivity at the driver's A-pillar on the 11th gen as on the 10th (F3) and on the CR-V/HR-V
  (A1, A2). No 11th-gen owner discusses wipe pattern or coverage on r/civic.
- Credibility: medium.

#### F5. Older Civics and other Hondas: sizes, opposed layout, upsizing (`a8bakz`, `mfc3qj`, `10i4yd9`, `6z0ba1`, `1k7ovgr`, `8i95jj`; r/Honda `35vwxf`, `bzdgtp`)
- URLs: `https://www.reddit.com/r/civic/comments/<ID>/` and `https://www.reddit.com/r/Honda/comments/<ID>/`; 2015-2025;
  1-11 comments each. Read status: FULL (all eight).
- SOURCE: 9th-gen (2012-2015) sedan is 26 in driver / 22 in passenger (u/tofu2012, citing the parts catalogue); store guides
  list "26 or 28" and "22 or 24". `a8bakz`: fitting an 18 in instead of 22 in on the passenger side gives "a lopsided wipe" but
  "Going too long is normally more of an issue". `6z0ba1` (2013 EX): because the arms are opposed, an asymmetric-spoiler
  aftermarket blade faces "the wrong way" on the passenger side. `1k7ovgr` (2015 LX owner): the centre-out pattern "drives me
  crazy" - can it be converted? Answer: "Hard stuck." `8i95jj`: 8th-gen driver blade lifts off the glass near the top of the
  stroke (weak arm spring or slipped linkage). r/Honda `35vwxf` (model not stated, 26/24 stock): the parts-store guide lists
  28 in as a driver-only "upgrade"; u/slushozoom: "More like a 60/40 rather than the 55/45 from stock"; OP worries about
  "blades hitting each other"; u/meatwag0n: on a Honda Fit a guide's 24/16 "collided and the driver side popped off. 24/15
  ended up being the correct size." `bzdgtp` (2006 TSX): driver blade misses a patch only on the return stroke - attributed
  to weak arm spring pressure.
- Numbers: 26/22 in (9th-gen sedan); Fit: 16 in collides where 15 in clears (1 in margin).
- INFERENCE: Honda's stock patterns on several models leave about one inch or less of blade-length margin before contact.
- Credibility: medium (owner reports; catalogue-backed sizes).

### 3G. Linkage design, simulation, maths treatments, student and hobby builds

#### G1. r/cars - "How windshield wipers work" (video by u/speedkar9) (`6yv0hr`)
- URL: https://www.reddit.com/r/cars/comments/6yv0hr/how_windshield_wipers_work/ (video: https://youtu.be/Pa4jv8FvjAQ, not watched)
- Date 2017-09-08, score 151, 30 comments. Read status: FULL.
- SOURCE: Teardown video of a conventional motor-crank-linkage assembly; commenters are surprised that "it was just a rotating
  motor and they turn it into bilateral repetitive motion" and by the park-switch contacts under the worm gear. u/95teetee:
  "took the rear wiper motor apart ... and flipped a gear over to reverse the action", moving the park position.
  u/thedudley asks for a W124 follow-up: "so much added complexity".
- INFERENCE: Confirms the lay-audience baseline (unidirectional motor + crank-rocker + park switch on the gear) and that the
  park position is defined by the gear/contact-plate angle, which hobbyists have re-indexed.
- Credibility: medium.

#### G2. r/cars - "Why are wiper motors put on the passenger side wiper?" (`5ws6of`)
- URL: https://www.reddit.com/r/cars/comments/5ws6of/ - 2017-03-01, score 3, 2 comments. Read status: FULL.
- SOURCE: u/Imadethis4things (+12): "The motor runs continuous in one direction, not back and forth. Even were it on the
  driver's side, once the linkage breaks both wipers become inoperable." u/jzap: some cars have the motor in the centre.
- Credibility: medium (correct for conventional crank-rocker systems).

#### G3. Beginner build/CAD questions (r/AskEngineers `1p0eztd`; r/cad `pumm4l`; r/SolidWorks `pumo7u`)
- URLs: https://www.reddit.com/r/AskEngineers/comments/1p0eztd/ (2025-11-18, 10 comments);
  https://www.reddit.com/r/cad/comments/pumm4l/ and https://www.reddit.com/r/SolidWorks/comments/pumo7u/ (2021-09-24, 4 and 5
  comments, same poster). Read status: FULL (all three).
- SOURCE: `1p0eztd`: a hobbyist wants a ~4.5 in miniature wiper for a drain grate; answers describe "a worm gear, dc motor, arm,
  linkage" where "the eccentric design of the linkage arm is what is pulling the wipers back and forth", how to get 40-60
  cycles/min from the worm ratio, and "use ... a wiper motor from a car". `pumm4l`/`pumo7u`: a student modelling a textbook
  wiper linkage asks how the arm attaches; u/MikeBraunAC: the pivot shaft ends in "a teethed cone and an m8 thread", the arm
  has "a matching inside cone" and is clamped by a nut - "a din Norm Feature".
- INFERENCE: No coverage or optimisation content; included to document that the engineering/CAD subreddits' wiper threads
  are at this level.
- Credibility: medium (basic, correct).

#### G4. r/MechanicalEngineering - "Tool to design windshield wipers" (`avsezj`)
- URL: https://www.reddit.com/r/MechanicalEngineering/comments/avsezj/tool_to_design_windshield_wipers/
- Date 2019-02-28, score 1, 5 comments. Read status: FULL.
- SOURCE: OP (u/ismayil1): "I have an idea about windshield wipers and I want to design the mechanics of it. I am completely new
  to the field" - asks for simple software that can animate the motion. Answers: SolidWorks (sketch mode "should do fine for a
  2D motion simulation"), "GeoGebra or some sticks and nails", a paper mock-up then SketchUp, "SAM is good for 2D mechanisms".
  u/GregLocock: "Not all that long ago drawing pins, pieces of card, and rubber bands were common sights in automotive
  drafting shops. They work fine." The idea itself is never described and there is no follow-up post.
- INFERENCE: The one r/MechanicalEngineering thread (of four with "wiper(s)" in the title in the whole archive) in which
  someone sets out to design a wiper mechanism. It stops at tool selection. Useful only as a pointer to how practitioners
  say planar wiper linkages were prototyped: 2D sketch constraints, planar-mechanism software (SAM), or card and pins.
- Credibility: medium for the tooling advice (GregLocock is a long-standing automotive-engineering commenter; unverified).

#### G5. r/AskEngineers - "How does a BMW windshield wiper work?" (`1dsoqz`)
- URL: https://www.reddit.com/r/AskEngineers/comments/1dsoqz/how_does_a_bmw_windshield_wiper_work/
- Date 2013-05-06, score 9, 7 comments. Read status: FULL (linked video not watched).
- SOURCE: OP (u/large-farva): "I'm thinking it's probably a four-bar linkage of some kind ... If it were a four-bar with a
  one-way motor, that means the wipers couldn't reverse if the wipers bind up in snow/ice." u/euneirophrenia links the BMW
  parts-catalogue diagram (realoem.com, model code DT33 - not opened). u/dibsODDJOB: linkage-type arms "allow for more coverage
  area than a typical circular arc could do" and may give more force against snow ("just a guess"). The rest of the thread
  drifts to rain sensors.
- INFERENCE: The only engineering-subreddit thread that asks how a production two-blade variable-reach arm works. Nobody
  answers kinematically. The OP's stall concern (a unidirectional crank cannot back off a jam) is a legitimate design check
  for any single-motor one-way system: torque at the reversal points and snow-load stall.
- Credibility: low-medium (question plus one guess; diagram link is a primary source but was not examined).

#### G6. r/AskEngineers - "Could a windshield wiper system that has a spinning wiper work?" (`3b3qrq`)
- URL: https://www.reddit.com/r/AskEngineers/comments/3b3qrq/ - 2015-06-25, score 0, 9 comments. Read status: FULL.
- SOURCE: Student SolidWorks-class idea: a continuously spinning blade on a swing-in lever. Objections: "Where would the water
  end up? ... This pushes it round and round"; near the hub "there is less movement. Less movement means less water removal";
  blades trail the direction of motion, so what happens at the centre; "The motor will create a blind spot. No way a circle
  will cover more of the windshield area than traditional wipers do" (u/5degreenegativerake). The Colani truck is cited.
- Credibility: low-medium.

#### G7. r/engineering - "Automotive engineers responsible for windshield wipers..." (`8iwbax`)
- URL: https://www.reddit.com/r/engineering/comments/8iwbax/ - 2018-05-12, score 3, 14 comments. Read status: FULL.
- SOURCE: OP asks "what are the design limits to building a truly great wiper system?" No wiper engineer answers.
  u/aeon_floss: arm spring force should be "just enough to allow the blade spring to adapt to the changing contour"; too much
  and "the blade doesn't flip when the arm changes direction, and causes the blade to chatter". u/BelmontBandit: luxury cars
  have "an articulation system that works by first bringing out the wipers from their housing, and then wipes around a constant
  axis to reach more surface area" (Mercedes Magic Vision Control cited).
- INFERENCE: Blade "flip" at each reversal is a kinematic requirement: the blade element must be dragged, so attack angle at
  the reversal points matters for any pattern in which the blade's orientation relative to the arm changes.
- Credibility: low-medium.

#### G8. r/AskEngineers - "Why are England's buses windscreen wipers upside down?" (`1n7c76q`)
- URL: https://www.reddit.com/r/AskEngineers/comments/1n7c76q/ - 2025-09-03, score 12, 13 comments. Read status: FULL.
- SOURCE: Top-mounted bus wipers. u/SeriousPlankton2000 and u/NittyB: "Majority of this stuff just comes down to packaging. If
  passenger cars had easy access/room in the headliners ... they'd be up there too"; u/RomblerSan: on a vertical screen the
  top-parked blade acts as a visor against water running down.
- Credibility: low-medium.

#### G9. r/mechanical_gifs - conventional linkage GIF (`8tf9mw`) and a student linkage project (`k20q4t`)
- URLs: https://www.reddit.com/r/mechanical_gifs/comments/8tf9mw/ (2018-06-24, score 269, 4 comments) and
  https://www.reddit.com/r/mechanical_gifs/comments/k20q4t/ (2020-11-27, score 727, 45 comments).
  Read status: FULL `8tf9mw`; FILTERED `k20q4t`.
- SOURCE: `8tf9mw` "Conversion of motion in an old Mercedes wiper system": a crank and long links driving two pivots;
  u/MrMallow: "This is basically how every wiper system functions". `k20q4t` is not a wiper but a student's one-degree-of-
  freedom curve-drawing linkage, drawn by hand, analysed (kinematics and dynamics) and animated in GeoGebra;
  u/TheRealSpaceTrout: the basic four-bar "is what your windshield wipers use", designed by a hand-drawn three-position
  method; textbooks named: Norton's *Design of Machinery*, Shigley.
- INFERENCE: Evidence that GeoGebra plus textbook four-bar synthesis is the hobby/student toolchain; no one applies it to a
  wiper pattern.
- Credibility: medium.

#### G10. r/robotics - custom wiper drive with a reversing motor and encoder (`1huobvm`)
- URL: https://www.reddit.com/r/robotics/comments/1huobvm/ - 2025-01-06, score 4, 11 comments. Read status: FILTERED.
- SOURCE: OP is "trying to build a custom wiper motor system for a classic car" driven by an Arduino and wants a motor "that's
  reversible and has an encoder"; hobby motors with encoders lack the torque; a 5-wire wiper motor's sense wires gave false
  end-stop pulses. Replies: put an encoder or potentiometer on the output shaft; wiper motors are worm-geared and
  "outrageously powerful".
- INFERENCE: The one hobby build found on Reddit that redesigns the wiper drive chooses electronic reversal (a reversing
  motor with position feedback) rather than a linkage, i.e. the opposite of this project's one-motor/one-direction brief.
  It contains nothing on wipe pattern or coverage.
- Credibility: medium (first-hand, incomplete project).

### 3H. Threads read and found to contain nothing relevant (listed so they are not re-read)

All FULL unless noted. `https://www.reddit.com/comments/<ID>` resolves each.

- r/cars: `2ouk6e` (seized Lancia linkage repair; FILTERED), `5d1md6` (alternatives to wipers; FILTERED), `qfbhtl` (do American
  cars have better wipers - blade pressure anecdotes; FILTERED), `r3ezf5` (Hyundai/Kia stalk display; FILTERED), `m4kblt`
  (fetched, not read), `f887sj` (confused LHD/RHD post), `n3a6sl` (hidden rear wipers), `d4t2qm`/`d4syd2` ("Longer wipers?" -
  removed; one reply: "The longer the wiper blades, the greater the load that the wiper transmission and motor have to deal
  with"), `182kfwv` (top-mounted wipers - removed), `aizcaw` and `7vmvvn` (removed/empty).
- r/civic: `193skjn` ('98 Civic park fault), `df72x8` (intermittent setting), `pjp6yz` (cowl cutting on a 1990 Civic),
  `kkjb96` (fetched, not read), `9qr58c` (squeak), `tp6xqe` (arm part number 76610-TS8-A01 for a 2014 coupe), `1ecl5lf`
  (rear blade upsizing, no replies), `1lm4bb8` (fetched, not read).
- r/Honda: `1263a53` (blade cover left on), `93jljx` (blade lengths, deleted post).
- r/AskEngineers: `1uwf45d` ("Why aren't windshield wipers hidden when they're not in use?" - removed by automoderator, no
  answers), `7bqyxw` (beam-blade pressure distribution; fetched, not read).
- r/engineering: `65glj7` (link to the 99% Invisible wiper-history article; two comments about the podcast).
- r/MechanicAdvice: `1dcbnt9` (blade not contacting glass - worn blade/arm spring).

## 4. Subreddits searched, queries run, hit counts

### 4.1 Archive title search (exhaustive within its limits)

Method: for each subreddit, every archived post from 2008 to 2026-12-01 whose **title** contains the whole word `wiper`
or the whole word `wipers` (two separate queries; the search is not stemmed). Every phrase in the brief's query list that
contains one of those two words ("wiper coverage", "single wiper", "wiper linkage", "wipers hit each other", "10th gen civic
wipers", ...) is a subset of these two queries, so the phrase counts below were obtained by filtering the returned titles
locally with the regular-expression groups G1-G11. A zero in a G column is therefore a true zero for title matches in
that subreddit (subject to the gaps noted).

- Cell format: number of title hits; "(gap N d)" = N days of the date range could not be retrieved (archive time-outs);
  "partial*" = the query was interrupted by throttling and only part of the date range was retrieved; "FAILED" = the
  archive refused the query (throttled) on every attempt; "not run" = not reached before throttling.
- "Unique threads" = distinct posts across both queries. Titles were screened for all of them; the threads actually read
  are those in section 3.

| Subreddit | `wiper` title hits | `wipers` title hits | Unique threads | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| r/cars | 475 (gap 16 d) | 384 | 852 | 13 | 12 | 4 | 18 | 6 | 4 | 13 | 2 | 20 | 22 | 9 |
| r/NoStupidQuestions | 156 (gap 7 d) | partial* | 409 | 11 | 2 | 6 | 3 | 0 | 5 | 4 | 5 | 6 | 11 | 21 |
| r/Honda | 182 | 88 | 268 | 4 | 6 | 1 | 0 | 0 | 0 | 4 | 0 | 13 | 5 | 2 |
| r/explainlikeimfive | 58 | 188 | 243 | 14 | 10 | 7 | 4 | 0 | 5 | 0 | 10 | 3 | 5 | 1 |
| r/civic | 199 | not run | 199 | 6 | 2 | 4 | 1 | 0 | 0 | 0 | 0 | 10 | 3 | 0 |
| r/Mercedes_Benz | FAILED | 89 | 89 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 1 | 0 | 2 |
| r/AskEngineers | 24 | 9 | 33 | 0 | 0 | 3 | 1 | 0 | 2 | 0 | 1 | 0 | 0 | 1 |
| r/W124 | 30 | not run | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 |
| r/EngineeringPorn | 8 | 2 | 10 | 0 | 0 | 0 | 0 | 2 | 1 | 3 | 0 | 0 | 0 | 0 |
| r/engineering | 5 | 5 | 9 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 1 | 0 |
| r/theydidthemath | 8 | 0 | 8 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 2 |
| r/MechanicalEngineering | 3 | 1 | 4 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| r/mechanical_gifs | FAILED | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| r/math | 1 | FAILED | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r/learnmath | 0 | FAILED | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r/askmath | FAILED | FAILED | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r/CrazyIdeas | FAILED | FAILED | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r/mercedes | FAILED | FAILED | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- G1 = coverage / whole / entire / reach
- G2 = blind or dead spot / unwiped / miss / gap / triangle / corner
- G3 = pattern / design / geometry / optimal / simulation / area / math
- G4 = single / mono / one wiper
- G5 = Mercedes / eccentric / pantograph / articulat / telescop
- G6 = opposed / opposite / butterfly / tandem / direction
- G7 = linkage / mechanism / transmission / four-bar / cam / crank
- G8 = linear / side-to-side / up-and-down / three wipers
- G9 = longer / bigger / larger / size / length
- G10 = hit / collide / touch / clip / catch / sync / A-pillar / too far
- G11 = park / hidden / hide

**Totals:** 2156 thread titles containing `wiper`/`wipers` were retrieved across 14 subreddits. All were screened with the keyword groups above; in addition the complete title lists were read for r/explainlikeimfive, r/civic, r/AskEngineers, r/MechanicalEngineering, r/engineering, r/EngineeringPorn, r/theydidthemath, r/math and r/W124, and the keyword-filtered lists for r/cars, r/Honda, r/NoStupidQuestions and r/Mercedes_Benz. 140 threads (from these lists and from web search) were downloaded with their full archived comment trees; 134 of them were read (FULL or FILTERED) and 6 were fetched but not read. The G5 count for r/Mercedes_Benz only reflects the brand name in titles.

Notes on the counts:
- r/explainlikeimfive: of 243 threads, 22 ask why wipers do not cover the whole windshield / leave a triangle (20 in A4
  plus two in file 05); about 50 are "why no rear wiper on sedans"; the rest are rain sensors, lifted wipers, blades.
- r/cars: 852 threads, most removed by moderators as troubleshooting; coverage/mechanism threads read: `2frj78`, `g1vi05`
  (file 05), `5jslxo`, `7xy22t`, `pnoi3r`, `as39me`, `ltwms`, `6yv0hr`, `5ws6of`, `2w0z66` and `7jw9r4` (file 05).
- r/civic and r/Honda: no thread title mentions wipe pattern, coverage, pivot, arm length or sweep; the G1/G9/G10 hits
  are blade sizes, dead spots from blade faults, and arm adjustment.
- r/AskEngineers (33), r/engineering (9), r/MechanicalEngineering (4): every thread title is listed in my working notes;
  those about front-wiper mechanisms or coverage were all read (G3-G8, plus `722muh`, `4yaora`, `5rbjj2` in file 05).
- r/theydidthemath (8) and r/math (1): one relevant thread, `5mikvd` (file 05), unanswered.
- r/NoStupidQuestions `wipers`: 255 hits spanning 2014-2026 were retrieved before the query was interrupted; an unknown
  number of date windows are missing.
- Rows showing FAILED for both queries, or 0 unique threads, mean the archive could not be searched, not that the
  subreddit has no wiper threads.

### 4.2 Subreddits named in the brief that the archive could not search (web search only)

For these the only coverage is the web-search queries in 4.3, so nil results are weak evidence.

| Subreddit | Archive title search | Web-search result |
|---|---|---|
| r/Showerthoughts | not run (throttled) | `cbm69o` (file 05), `cijjsr` (A7); other hits are about wiper speed |
| r/mildlyinfuriating | not run | no coverage thread surfaced (query returned repair threads from other subs) |
| r/CrazyIdeas | FAILED (throttled) | 8 threads surfaced, none about coverage or mechanisms (music-synced wipers, wipers for glasses) |
| r/Justrolledintotheshop | not run | `16a1mfd` (file 05); one W124 mechanism comment seen in a snippet only |
| r/whatisthisthing | not run | one snippet (blade spoiler); r/whatisthiscar `1fuigsm` read (D5) |
| r/Mercedes_Benz, r/mercedes | r/Mercedes_Benz: `wipers` 89 hits (the titles are blade, noise, rain-sensor and fault topics; none mentions the single-arm mechanism or coverage), `wiper` FAILED; r/mercedes: FAILED | `2nlbbr` read (B8); identification threads seen as snippets |
| r/Autos | not run | one snippet: "Aliexpress double wiper blades" (`1q0evoc`, twin-rubber blades, not read) |
| r/Cartalk | not run | `1oabw7q` read (B3); blade-contact fault threads seen as snippets |
| r/MechanicAdvice, r/AskMechanics | not run | `c2xgib`, `1hhk2xr` read (E5); many repair snippets |
| r/3Dprinting | not run | zero relevant results (two queries) |
| r/robotics | not run | `1huobvm` read (G10) |
| r/askmath, r/learnmath, r/Physics | r/learnmath: `wiper` 0 hits, `wipers` FAILED; r/askmath: FAILED; r/Physics: not run | zero results for "area swept by windshield wiper" style queries |
| CivicX-related subs (r/CivicSi, r/civicx, r/Civic_Type_R, r/hondacivic) | not run | nothing surfaced; r/civic (199 `wiper` titles) was searched instead |
| r/mechanical_gifs | `wipers`: 1 hit; `wiper`: FAILED | `7fu7lm`, `8tf9mw`, `k20q4t` read (B6, G9) |

### 4.3 Web-search queries restricted to reddit.com (semantic web index, not Reddit search)

"Results" = pages returned; "new relevant" = Reddit threads not already in file 05 that were then read.

| # | Query | Results | New relevant threads |
|---|---|---|---|
| 1 | why don't windshield wipers cover the whole windshield | 20 | 3 |
| 2 | wiper coverage percentage of windshield single wiper vs two wipers | 25 | 5 |
| 3 | Mercedes mono wiper eccentric mechanism how it works | 25 | 5 |
| 4 | pantograph wiper why don't cars use | 25 | 2 |
| 5 | opposed wipers butterfly wipers why some cars wipers move opposite directions | 25 | 6 |
| 6 | wiper linkage design four bar mechanism project wiper sweep angle | 18 | 0 |
| 7 | 10th gen Civic 2016 wiper blades larger size 28 inch fit hit A-pillar | 11 | 0 |
| 8 | windshield wiper linkage simulation matlab OR solidworks OR python four-bar student project | 10 | 0 |
| 9 | idea telescoping OR extending windshield wiper arm reach corners whole windshield invention | 15 | 1 |
| 10 | area swept by windshield wiper math problem sector annulus | 0 | 0 |
| 11 | BMW E39 OR Lexus OR Mercedes passenger wiper arm articulating extends corner four-bar OR pantograph arm | 0 | 0 |
| 12 | AskEngineers windshield wiper mechanism design why two wipers coverage linkage | 12 | 4 |
| 13 | wipers hit each other after replacing blades longer blade collide | 12 | 5 |
| 14 | W124 wiper mechanism rebuild gears how the single wiper works | 12 | 3 |
| 15 | theydidthemath OR askmath windshield wiper area percentage of windshield wiped | 10 | 0 (one incidental: r/robotics) |
| 16 | Mercedes W210 OR W211 OR W205 passenger wiper arm extends / articulating corner | 2 | 0 |
| 17 | custom wiper linkage build hot rod OR kit car OR race car single motor two wipers geometry sweep angle | 10 | 0 |
| 18 | why is the passenger side wiper shorter than driver side | 10 | 2 |
| 19 | mechanical_gifs windshield wiper mechanism gif | 10 | 3 |
| 20 | 3D printed wiper linkage OR "wiper mechanism" model four bar printable | 0 | 0 |
| 21 | wiper with two blades on one arm OR "double wiper" OR "dual blade" windshield wiper arm design | 2 | 0 |
| 22 | Showerthoughts OR CrazyIdeas windshield wipers that cover the entire windshield idea | 10 | 1 |
| 23 | mildlyinfuriating wipers miss spot on windshield unwiped area | 10 | 0 |
| 24 | Justrolledintotheshop OR whatisthisthing unusual windshield wiper arm extra linkage pantograph | 0 | 0 |
| 25 | mercedes_benz single wiper monoblade why did Mercedes stop coverage percent | 0 | 0 |
| 26 | askmath windshield wiper area swept | 1 | 0 |
| 27 | mercedes_benz mono wiper single wiper W124 W201 | 8 | 2 |
| 28 | CrazyIdeas windshield wipers | 8 | 0 |
| 29 | 3Dprinting windshield wiper linkage printed mechanism | 8 | 0 |
| 30 | Reddit's own search, site-wide (via a data provider): wiper coverage maximize windshield area linkage | 25 | 3 (r/crv, r/HRV, r/BYD) |
| 31 | Reddit's own search in r/AskEngineers (via a data provider): windshield wiper linkage OR mechanism OR coverage | 25 | 0 (4 wiper threads, all already found) |

### 4.4 How the brief's query list maps onto the above

| Brief query | Covered by | Outcome |
|---|---|---|
| wiper coverage; wipers cover whole windshield; why don't wipers cover; unwiped; wiper blind spot; wiper corner | G1, G2; web 1, 2, 22, 23, 30 | Many lay Q&A threads (A1-A7); no numbers, no design work |
| wiper pattern; wiper geometry; optimal wiper; area swept by wiper; wiper simulation; wiper kinematics | G3; web 6, 8, 10, 15, 26 | One unanswered maths request (file 05); no simulation or geometry thread |
| single wiper; mono wiper; monoblade; Mercedes wiper; eccentric wiper | G4, G5; web 3, 14, 25, 27 | B1-B8, D1, D2 |
| pantograph wiper; wiper articulated arm; telescoping wiper; wiper cam | G5, G7; web 4, 9, 11, 16 | Mentions only (B1, B2, C2, D1, D3); no build |
| opposed / butterfly wipers; tandem wipers | G6; web 5 | C1-C5, A6 |
| wiper linkage; wiper mechanism; four bar wiper; wiper transmission design | G7; web 6, 8, 12, 17, 19, 20, 29, 31 | Repair threads plus G1-G10; no design thread |
| linear wiper; three wipers | G8; web 9 | D4, D6; A4, A6 |
| wiper different lengths; longer wiper blades; civic bigger wiper blades | G9; web 7, 18 | E3, E4, E6, E7, F5 |
| wipers hit each other; wipers collide; wiper A pillar | G10; web 13 | E1, E2, E5, A1, A2, F3, F4 |
| wiper park; hidden wipers | G11 | Park/re-indexing in B8, G1; nothing on hiding front wipers as a design topic (one removed r/AskEngineers post) |
| Civic wiper size; 10th gen civic wipers; 2016 civic wiper; civic wiper streak | r/civic and r/Honda title lists; web 7 | F1-F5 |

## 5. Threads already covered in file 05 (not re-summarised)

These 24 Reddit threads are summarised in `05_community_and_prior_explorations.md` (section numbers in brackets) and were
not re-read in this pass, except where the same thread ID also appears in section 3 above.

| Subreddit | Thread ID | Topic (file 05 section) |
|---|---|---|
| r/explainlikeimfive | `18azgku` | how come wipers don't cover the whole windshield (1.1) |
| r/explainlikeimfive | `2vdt02` | it's 2015, why don't wipers wipe the whole windshield (1.2) |
| r/Showerthoughts | `cbm69o` | still no wipers that clear the whole windshield, ~5.7k score (1.3) |
| r/cars | `g1vi05` | what makes car companies decide the movement of their wiper blades (1.4) |
| r/answers | `5ourwo` | triangular region the wipers never reach (1.5) |
| r/hondafit | `1l6ijcb` | my wipers don't reach the whole windscreen (1.8) |
| r/EngineeringPorn | `cj1xct` | linkage of the centre-mounted W202 wiper (2.1) |
| r/engineering | `5rbjj2` | rear wiper that goes side-to-side (2.3) |
| r/Justrolledintotheshop | `16a1mfd` | never seen ... 3 wipers before (2.4) |
| r/AskEngineers | `722muh` | effective alternatives to the traditional wiper design (2.5) |
| r/MathHelp | `16t1et7` | area-swept exercise (3.2) |
| r/AskEngineers | `4yaora` | best single-actuator wiper design to wipe as much area as possible - no answers (3.3) |
| r/civic | `5ri7qm` | 2016 windshield wipers (4.2) |
| r/civic | `6h3xf6` | has anyone installed larger-than-OEM wipers (4.5) |
| r/civic | `12puy5b` | longer windshield wipers for 2014 Civic (4.5) |
| r/Honda | `38uotv` | 2014 Civic Si wipers hitting each other (4.5) |
| r/Honda | `vynlet` | what size wiper blades can work for Civic EX 2019 (4.5) |
| r/theydidthemath | `5mikvd` | [Request] windshield wiper triangle - unanswered (4.5 / nil list) |
| r/civic | `1o8re1x` | help with wiper size (4.6) |
| r/EFCivics | `1pnibjd` | mono wiper conversion (5.3) |
| r/VWiD4Owners | `1g9279i` | wiper blades catching on each other (A2) |
| r/cars | `2w0z66` | can you use bigger wiper blades than recommended (A2) |
| r/cars | `7jw9r4` | blade 1 inch smaller or longer than recommended (A2) |
| r/cybertruck | `sgq1rt` | single-wiper discussion (A2) |

## 6. Access failures and limitations

**Direct Reddit access (all failed)**
- `https://www.reddit.com/r/<sub>/search.json?...`, `https://www.reddit.com/search.json?...`,
  `https://api.reddit.com/r/<sub>/search?...` and `https://www.reddit.com/comments/<id>.json` with the generic user agent
  `Mozilla/5.0 (research-reader)`: **HTTP 403** with Reddit's own HTML block page (first attempt and one retry after a
  pause). `https://old.reddit.com/...search.json`: HTTP 302 (redirect not followed). No further attempts were made and no
  other user agents were tried.
- Built-in page fetch tool: refuses `www.reddit.com` ("unable to fetch"). Built-in web search tool: cannot be restricted to
  reddit.com ("domains are not accessible to our user agent"); with a `site:reddit.com` phrase in the query it returned only
  non-Reddit pages, so it was not used for discovery.
- Firecrawl page scraper: "can't scrape this site because it is currently not supported" for reddit.com thread URLs.

**What was used instead, and its limits**
- *Firecrawl web search restricted to reddit.com* (about 25 queries, listed in section 4). Works, but long keyword
  queries return mostly irrelevant pages and several returned zero results; it is a semantic web index, not Reddit search.
- *Arctic Shift archive API* (`arctic-shift.photon-reddit.com`), public and unauthenticated: title keyword search per
  subreddit and full comment trees by post ID. Limits that matter for interpreting the nil results:
  - Title search only matches whole words in **titles** (not post bodies or comments) and is not stemmed, so `wiper` and
    `wipers` were searched separately. Threads that discuss wipers without the word in the title are only found through web
    search.
  - The service sheds load with a fast "Timeout. Maybe slow down a bit" reply. An adaptive time-window splitter was used for
    large subreddits; a few windows still failed (listed per subreddit in section 4). Three parallel search jobs triggered
    sustained throttling and were stopped; the remaining subreddits were searched by one slow job with back-off.
  - Scores and comment counts are as archived; deleted or removed post bodies show as `[deleted]`/`[removed]`; comment
    trees can contain a few more or fewer comments than Reddit's own count.
  - Images, GIFs and videos linked from posts (i.redd.it, v.redd.it, imgur, YouTube) were **not** viewed. Where a thread's
    evidence is a photo or video, the note says so.
- *Reddit's own search through two third-party data providers* (one site-wide query, two r/AskEngineers queries): worked
  but returned very large payloads; used only as a cross-check. The r/AskEngineers query "windshield wiper linkage OR
  mechanism OR coverage" returned 25 posts of which only four were about wipers, all already found by the archive title
  search - a useful sign that the title search is not missing much there.

**Reading method caveat**
- For long threads (rendered text above roughly 3-12 kB, i.e. more than about 15-40 comments), the whole archived tree was downloaded but only the top-scored comments
  and the highest-scored ones matching wiper-geometry keywords (coverage, linkage, eccentric, pantograph, opposed, collide, pivot, sweep,
  corner, A-pillar, percentages, blade sizes, etc.) were read. These are marked FILTERED. Relevant comments that use none of
  those words could have been missed.

