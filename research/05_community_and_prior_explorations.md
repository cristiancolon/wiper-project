# 05 - Community and prior explorations: "maximum-coverage wipers"

Status: COMPLETE for this pass (written incrementally; see the verdict and the nil-result list at the end).
Research date: 2026-12-01.

Scope: informal / community sources (Reddit, forums, HN, Stack Exchange, blogs, YouTube, GitHub, enthusiast press) on
whether anyone has explored designing a wiper configuration for the highest possible wiped-area coverage, especially a
two-blade, single-motor, unidirectional-crank linkage on a specific car (target: 2016 Honda Civic sedan, 26 in / 650 mm
driver + 18 in / 450 mm passenger).

## Conventions

- **SOURCE** = what the source itself says (paraphrased; short quotes under ~25 words are in quotation marks).
- **INFERENCE** = my own reading / judgement. Never mixed into the SOURCE text.
- **Credibility** is my judgement: high (primary/technical, verifiable), medium (plausible, experienced-sounding, unverified),
  low (anecdote, speculation, or contradicted elsewhere).
- Handles are public usernames only. Dates are post dates (UTC) unless noted.
- Access notes: reddit.com blocks JSON/old-reddit from this environment (HTTP 403), so Reddit threads were discovered through
  web search and read through the public Arctic Shift Reddit archive API (`arctic-shift.photon-reddit.com`), which returns the
  archived post and comment text. Scores are as archived and may differ from live values.
- Some forum/press pages block direct fetching and were read through an automated page-extraction tool (marked "via
  automated extraction"); quotes from those pages were not hand-verified against the page.
- YouTube videos were not watched; only titles/channels and third-party descriptions are recorded.

## Summary (read this first)

- **Verdict:** I found no public hobbyist, forum, blog, video or open-source project that optimises a two-blade,
  single-motor wiper linkage for maximum wiped area on a specific production car. The individual ingredients all exist
  (see the verdict table near the end). Treat this as "not found after the searches listed", not as proof of absence.
- **Closest production precedents:** (a) GM's 1968+ tandem system with an *articulated driver-side arm* that wipes to the
  A-pillar, and later Mercedes/BMW two-blade systems with a variable-reach arm; (b) the Mercedes single-arm "eccentric sweep"
  (about 86% of the glass, per a journalist's recollection of the press launch); (c) Honda's own 2006-2015 Civic opposed
  layout, which 10th-gen owners compare directly with the 2016+ tandem layout.
- **Closest informal explorations:** a Math.SE question posing "most effective wiper setup" as an (unsolved) packing
  problem; an r/AskEngineers thread asking for the "best single actuator wiper design to wipe as much surface area as
  possible" that got no answers; student four-bar simulators on GitHub that print "area wiped" but optimise nothing; a UT
  Austin student replica of the Mercedes mechanism; Project Binky's hand-calculated custom linkage.
- **10th-gen Civic specifics:** 26 in / 18 in confirmed by multiple owners; tandem pattern; owners' theory that the switch
  from the previous opposed pattern was to keep the top-centre (Honda Sensing camera) wiped; no owner reports of 27/19 or
  28/20 blades; no owner-measured arm lengths or pivot positions found.
- **Why OEMs do not maximise area (best-sourced reasons):** the design target is the regulatory vision zones (99/94/80%),
  the wiper system is designed late around packaging, tandem single-motor is cheapest, and engineering effort goes to
  blade pressure, durability under snow load and weight.
- **Document order:** Themes 1-6, addenda (two late finds that matter: A1 articulated-arm precedents, A2 blade-margin
  evidence), the verdict, then searches that found nothing and access limitations.

---

## Theme 1 - "Why don't wipers cover everything?" explanations

### 1.1 Reddit r/explainlikeimfive - "how come a car's windshield wipers don't cover the whole area of the windshield?"
- URL: https://www.reddit.com/r/explainlikeimfive/comments/18azgku/eli5_how_come_a_cars_windshield_wipers_dont_cover/
- Date: 2023-12-05. OP: u/ghostriderghostrider. 53 comments.
- SOURCE: Top answer (u/amontpetit, +100) frames the windshield as "effectively a rectangle" whose top corners are little used;
  full coverage would be "incredibly complex" for "a marginal improvement"; two arcs are "simple, effective".
  u/demanbmore: extra parts/motors add cost and failure points "to clear an additional 10-15% of the windshield that you're
  hardly looking through". u/Carloanzram1916: a side-to-side (linear) wiper needs an exposed track across the glass that
  "would get full of debris", and the blade would need to move very fast. u/Uncle-Badtouch: both a full-height sliding blade
  and extending/retracting blades "have been tested", cost more and "hardly provide any additional benefits" (no source given).
  u/LetsJerkCircular: "Honda Civic owner checking in. It's got that widow's peak behind the rearview".
- Numbers: "10-15%" unwiped (unsourced estimate by a commenter).
- Counter-arguments in replies: u/demanbmore himself points to the Mercedes single wiper as an existence proof that more
  coverage is possible and "may have even reduced complexity" by using one blade. u/2squishmaster argues that wiper count does
  not change required motor speed, only tip speed.
- Credibility: low-medium. Lay explanations; the qualitative points (cost, complexity, legal vision zone is what matters)
  match what engineering sources say, but no numbers are sourced.

### 1.2 Reddit r/explainlikeimfive - "it's 2015 why don't window wipers wipe the whole windshield?"
- URL: https://www.reddit.com/r/explainlikeimfive/comments/2vdt02/eli5_its_2015_why_dont_window_wipers_wipe_the/
- Date: 2015-02-10. OP: u/becauseyouhadtoshit. 5 comments.
- SOURCE: u/Tangent_: unwiped parts are "outside the main viewing area"; Mercedes "had an articulating single wiper system
  that covered a good percentage more than the traditional dual wipers", presumably dropped for cost. u/creep_nu: extra joints,
  tolerances, weight, electrical load "for a system that is going to clear what, 15% more".
- Numbers: "15% more" (guess).
- Credibility: low-medium (consistent folk wisdom, no sources).

### 1.3 Reddit r/Showerthoughts - "they still haven't designed windshield wipers that clear the whole windshield"
- URL: https://www.reddit.com/r/Showerthoughts/comments/cbm69o/considering_how_technologically_advanced_cars/
- Date: 2019-07-10. OP: u/REUB3N_WILLARD. Score ~5.7k, 201 comments.
- SOURCE: Popular complaint thread; almost no engineering content. Replies drift to Rain-X, Dyson air-blade patents,
  Robert Kearns (intermittent wiper lawsuits). u/PositiveSupercoil: wipers are safety-critical so "complicating the system
  could lead to higher failure rates".
- INFERENCE: Useful mainly as evidence that the unwiped area is a widely shared irritation (5.7k upvotes) but that the
  popular discourse does not go beyond "it would be complicated".
- Credibility: low (as an engineering source).

### 1.4 Reddit r/cars - "What makes car companies decide the movement of their wiper blades?"
- URL: https://www.reddit.com/r/cars/comments/g1vi05/what_makes_car_companies_decide_the_movement_of/
- Date: 2020-04-15. OP: u/Banditodaburrito. 51 comments.
- SOURCE: Top reply points to the "Geometry" section of Wikipedia's Windscreen wiper article. u/JerziDevil (+47): "On my civic,
  there's this almost imperceptible sliver that bugs me"; dreams of a car "where the wipers perfectly and entirely clear the
  whole windshield". u/LazyProspector: BMW i3 (opposed) "would clean it from the middle out so no triangle"; Mercedes E-Class
  has one arm that "pivots a little to clear that section". u/tompoeschel (E55 owner): the articulated arm is "super cool and
  effective" but if "one arm is barely misaligned, the whole thing jams up and breaks". u/Drzhivago138: opposed layouts on GM
  U-body vans and Ford Kuga/Escape/Focus were chosen because one design serves both LHD and RHD markets. u/KITT222: hidden
  (under-cowl) park is for aero/wind noise. u/MachWun: Bad Obsession Motorsport hand-built a wiper transmission for their
  AWD Mini ("Project Binky") - "very enlightening seeing how they got all the throws and arcs correct".
- Credibility: medium (owner experience with the Mercedes articulated arms is first-hand; LHD/RHD rationale is widely
  repeated in the trade press).

### 1.5 Reddit r/answers - "Why do all cars have a triangular shaped region on their windshield that the wipers can never reach?"
- URL: https://www.reddit.com/r/answers/comments/5ourwo/why_do_all_cars_have_a_triangular_shaped_region/
- Date: 2017-01-19. OP: u/Va1kyria.
- SOURCE: u/TheRickiestMorty: circular sweep on a roughly rectangular surface can never cover it all; "the wipers are mounted in
  a way to cover most of the drivers view". u/footyDude links a GlobalSpec diagram of different wiper configurations and
  their reach.
- Credibility: low-medium.

### 1.6 Jalopnik - "Fuck This Triangle" (enthusiast press rant)
- URL: https://jalopnik.com/fuck-this-triangle-1796924609
- Date: 2017-07-14. Author: Kristen Lee.
- SOURCE: Complaint piece about the "triangle-ish island of water that festers in the gap between pivot-style wiper blades".
  Concedes "that small patch of windshield isn't top priority" but its central location makes it hard to ignore. Notes that
  "quite a few" tandem systems eliminate it, and that opposed wipers "do away with the triangle but leave another triangle up
  top", largely hidden by the mirror. Proposed fix: "just make the wipers a little longer."
- INFERENCE: The article identifies exactly the two residual zones a two-blade system trades between: the lower-centre
  "island" between the two arcs (tandem) versus the top-centre notch (opposed). No analysis of why blades cannot simply be
  lengthened (collision at park / overlap zone, A-pillar overrun).
- Credibility: low as engineering, high as evidence of popular demand.

### 1.7 Ars Technica - "Have you looked at your windshield wipers lately?" (supplier/OEM interviews) + Hacker News thread
- URL: https://arstechnica.com/cars/2017/02/have-you-looked-at-your-windshield-wipers-lately/ (2017-02-12; page metadata says
  "Ars Staff"; 99% Invisible attributes the piece to Paul Lukas)
- HN discussion: https://news.ycombinator.com/item?id=13630670 (2017-02-12, 262 points, 158 comments)
- SOURCE (article): Doug Patton (Denso International America): "The wiper system is usually designed pretty late in the
  process" and "is usually designed to work within the rest of the vehicle design." Tandem "is more cost-effective, but
  sometimes it doesn't fit"; opposed arms usually mean "there was no room for the motor in the middle area". Matt Gausden
  (Hyundai): opposed "actually provides better wiping coverage" (article's paraphrase) but with two motors "you need more
  high-level electronics to make sure the two motors are synchronized, or else your blades are going to hit each other".
  Regulation: the article gives minimum wiped percentages for three zones - Area C (driver's direct line of sight) 99%,
  Area B 94%, Area A (most of the windshield) 80%. If a design cannot meet them "they may have to change the windshield
  angle and curvature, or even the hood placement". Long curved arms exist because lower-rake windshields let air get under
  blades. Denso's wiper group: "15 or 20 people for North America, and globally ... several hundred".
  NHTSA spot-checked 33 vehicles since 2000; all passed.
- SOURCE (HN comments): u/to3m and others praise the Mercedes monowiper; u/spitfire: single wipers "leave a huge blindspot
  ... by the top corners"; u/kbenson and u/shezi correct this - the Mercedes arm extends toward the corners, sweeping "more of
  a beveled square", with an M-shaped inner boundary. u/costcopizza: surprised the article omitted the monowiper.
  u/spuz asks whether US rules prohibit the monowiper (no authoritative answer given).
- INFERENCE: This is the best "informal" statement of why OEMs do not maximise coverage: the design target is a regulatory
  pass mark (80/94/99% of defined vision zones, not of the glass), the wiper system is designed late and subordinate to
  packaging, and tandem single-motor is the cheapest architecture. Nobody in the article or the thread talks about optimising
  the linkage itself for area.
- Credibility: high (named senior engineers at Denso and Hyundai; regulatory percentages match FMVSS 104 / SAE J903 as
  commonly cited). Note that the article describes opposed systems as two-motor; that looks like a simplification, since
  linkage-driven opposed systems appear to exist too (see 2.2 on the 2006-2015 Civic - unverified).

### 1.8 Reddit r/hondafit - "My wipers don't reach the whole windscreen"
- URL: https://www.reddit.com/r/hondafit/comments/1l6ijcb/my_wipers_dont_reach_the_whole_windscreen/
- Date: 2025-06-08. OP: u/chrlmnrdls (2011 Honda Jazz).
- SOURCE: u/alnyland: on a 2009 Fit "I switched to a 28" blade on the main wiper (from 24" factory) and still have a 14" on the
  small wiper. It reaches the top on the drivers side". u/Kooky_Narwhal8184: wipers are mirrored LHD vs RHD so the driver's
  side gets the coverage. u/13870034: "I have not seen wipers that covers the whole area except for Mercedes' mono wipers."
  u/B00TT0THEHEAD describes re-clocking the arm on its splined shaft to shift the pattern.
- INFERENCE: Evidence that on at least one Honda (tall Fit windshield) owners have upsized the driver blade by 4 in without
  reported collision - but that car has a tiny 14 in passenger blade, i.e. lots of clearance. Not transferable to the Civic
  without checking geometry.
- Credibility: medium (first-hand owner report, no photos of the result examined).

---

## Theme 2 - Alternative architectures people propose or praise

### 2.1 Mercedes "eccentric sweep" single wiper (the community's default answer to "who maximised coverage?")
The Mercedes monoblade is cited in almost every thread above as the one production attempt to push coverage.

- **Spannerhead blog - "Technical Curiosities: Mercedes' Monoblade Wiper"**
  URL: https://www.spannerhead.com/2012/11/28/technical-curiosities-mercedes-monoblade-wiper/ (2012-11-28, author "Matt S.")
  SOURCE: The system was "attempting to achieve a cross between the coverage of two blades and the economy and aerodynamic
  advantages of a single blade"; a cam-type hub "moved the arm away from the pivot twice, retracting it in between so the wiper
  would not overextend the top of the windshield". Claimed primary advantage "was aerodynamic"; it was "more expensive to
  produce and repair", long blades were hard to find, and it caused a "decidedly non-luxurious rocking motion" on high speed.
  Comment by Frank Barrett (2014-06-16), who says he attended the 300E press launch: "the wiper covered 86 percent of the
  windshield area." Comment by Blogzilla (2023-01-14): "It was no better than the opposed wipe two blade system. The opposed
  wipe two blade system wipes more of the corners".
  Numbers: 86% of windshield area (a journalist's recollection of a Mercedes press figure - the likely origin of the "86%"
  number that circulates online).
  Credibility: medium (enthusiast blog; the 86% is second-hand but from someone claiming to have been at the launch).
- **Junkyard Mob - "The Mercedes 'Wunder Wiper' That Sucked"**
  URL: https://www.junkyardmob.com/misc/mercedes-mono-wiper (2022-06-07, "Editorial Team")
  SOURCE: Repeats "86% coverage of the windshield, up a whole 6% from what is required by law via the NHTSA"; says a single
  wiper "couldn't clear the screen as fast as a dual wiper system" so the motor "had to be more powerful"; failure leaves
  "without any wipers at all"; alleges internal research found a "hypnotizing effect".
  INFERENCE: The "6% over the legal 80%" framing compares a whole-glass percentage with the FMVSS Area-A percentage, which
  are different denominators - treat as rhetorical. No sources given for the "hypnotizing" claim.
  Credibility: low (opinionated, unsourced).
- **MBWorld forum - "Why is the One Wiper gone?"**
  URL: https://mbworld.org/forums/general-mercedes-discussion/39187-why-one-wiper-gone.html (started 2003-05-13)
  SOURCE (read through an automated page-extraction tool because the site blocks direct fetches - quotes not hand-verified):
  owners' reasons are (1) cost/commonality - "so they don't have to maintain 2 different systems" (DL_AMG); (2) cannot keep
  up in heavy rain - "can't keep up with a 2-blade system in heavy downpours" (GJR); (3) reliability - "always breaking after
  a few years" (KILLERHERTZ); (4) the car rocks at the fastest setting (several owners); (5) streaking. MTI: "The mono wiper
  covered the european requirement of 70% of the windshield and was more aerodynamic at high speed". voudou58 claims the
  opposite (dual wipers "more aerodynamically efficient").
  Credibility: low-medium (owner speculation; the contradictory aero claims show nobody has data).
- **PeachParts forum - "Why did Mercedes do away with the one wiper?"**
  URL: https://www.peachparts.com/shopforum/home/forum/general-discussions/off-topic-discussion/224484-why-did-mercedes-do-away-with-the-one-wiper (2008-12-14)
  SOURCE: Mostly nostalgia. LUVMBDiesels: single wiper suited "the windshield shape of those cars"; newer shapes plus
  off-the-shelf shared parts explain the return to two. Pete Geither: "when the one wiper makes a sweep, it actually rocks
  the car." BoomInTheTrunk: the in/out motion "just seems like something else that will break".
  Credibility: low-medium.
- **Reddit r/EngineeringPorn - "The linkage of the center mounted windshield wiper of a Mercedes W202 C Class"**
  URL: https://www.reddit.com/r/EngineeringPorn/comments/cj1xct/the_linkage_of_the_center_mounted_windshield/ (2019-07-28, u/p80prancingelk)
  SOURCE: OP: the linkage "essentially lengthens or shortens the reach of the arm depending on the angle". u/Berkamin: "The
  corners aren't covered, but still, better than a simple arc." u/Antisocialbumblefuck: it "slows to unusable speeds when
  worn" unless re-greased mid-life.
- **Hacker News** (item 20973323, 2019-09-14): u/MontyCarloHall - "complex gearing system to vary the blade radius to better
  cover the windshield's corners"; "prone to breakage". u/jacquesm and u/todd8 (owners) report no failures.
- **Videos (titles/channels via YouTube oEmbed; not viewed)**: "Mercedes-Benz 300D W124 - Mono Windshield Wiper and jets (Slow
  Motion)" - furulevi - https://www.youtube.com/watch?v=KHtEAMwcWI4 ; "MechDesigner: Mercedes-Benz Wiper Blade
  Mechanism...How it works" - Kevin Stamp (MechDesigner) - https://www.youtube.com/watch?v=_quBiMLqNoc ; "Mercedes Benz Mono
  Wiper Animation" - mekanizmalar - https://www.youtube.com/watch?v=LdNu113Ep2U ; "Mercedes-Benz Mono-Wiper at Work" - Josh
  Brinson - https://www.youtube.com/watch?v=HKGhKrQmK68 ; "W124 - HOW-TO - Mono Wiper Removal Lube and Reassembly" -
  https://www.youtube.com/watch?v=4PDh2G41dgU.
- INFERENCE (overall): The community consensus is that the best-known coverage-maximising production design achieved roughly
  86% of the glass with one blade and one unidirectional motor, at the cost of a geared/cam hub with a sliding joint, higher
  inertia (car-rocking), slower clearing per unit area and a maintenance burden. Notably the same eccentric idea survives on
  later Mercedes *two-blade* systems (see 1.4: "one arm ... pivots a little to clear that section"), i.e. a four-bar /
  articulated driver-side arm that modulates effective reach. That is the production precedent closest to "single motor, two
  blades, non-circular driver sweep".

### 2.2 Opposed ("butterfly" / "clap-hands") two-blade layouts
- Praised by 8th/9th-gen Civic owners (4.1), BMW i3 owner (1.4), Jalopnik (1.6) and the Ars article (1.7: "better wiping
  coverage"). Spannerhead commenter: opposed "wipes more of the corners. It doesn't wipe the center top".
- Reasons given for using it: packaging when there is no room for a central motor (Denso, 1.7); one design for LHD and RHD
  (1.4); large or strongly curved windshields (6th Gear Automotive, below).
- Reasons given against: two motors need synchronising "or else your blades are going to hit each other" (Hyundai, 1.7);
  unwiped top-centre where cameras/mirror live (4.1); looks distracting (4.1). 
- INFERENCE: Opposed layouts need not be two-motor. Parts catalogues that surfaced in search list a single front wiper motor
  (76505-SNA-...) plus front wiper link parts (76530-SNA-..., 76520-SNA-...) for the 2006-2011 Civic sedan, which is consistent
  with one motor driving both opposed arms through a linkage - but I did not confirm the motor count, and found no community
  source documenting that linkage's layout. Verify before relying on it.

### 2.3 Pantograph / parallelogram (bus-style) and linear (side-to-side) wipers
- Reddit r/engineering - "Why hasn't anybody made a car with a rear wiper that goes side-to-side to cover the whole window"
  URL: https://www.reddit.com/r/engineering/comments/5rbjj2/idea_why_hasnt_anybody_made_a_car_with_a_rear/ (2017-01-31,
  u/AnimusFoxx, 235 points, 172 comments).
  SOURCE: u/Javbw (+120): a printer-like sliding carrier "wouldn't have the ability to work when filled with dirt and last
  for the life of the car", and needs a second rail "to counteract blade pressure on the glass". u/TheCapedMoosesader: linear
  wipers are "regularly used on large ships... They're unreliable, because dirt, ice, and 'gunk' regularly build up in the
  track." u/TBBT-Joel: marine straight-line wipers exist but boat glass is flat, "not compound curved which makes this a lot
  harder". u/straighttoplaid: "long linear motion is really hard. Rotational motion is very cheap and easy". u/dirtyuncleron69:
  better "a gear to keep the blade vertical and a longer arm radius like bus windshield wipers".
  Credibility: medium (several practising engineers; consistent reasoning).
- Hacker News on Tesla's electromagnetic linear-wiper patent: https://news.ycombinator.com/item?id=20972563 (2019-09-14, 139
  points). SOURCE: u/Animats: "Sliding tracks in a dirty environment are usually a headache, because of the big exposed
  bearing surface." u/KaiserPro: curved tracks matching the glass are hard to make, and "keeping constant force for all parts
  of the windscreen is much harder with a track". u/masklinn: pantograph wipers "work horizontally" but "you can't 'park' the
  wipers out of view". u/ghaff: "very prone to jamming in snow and ice".
  Credibility: medium.
- CivicX poster Slickone (4.1): bus/ship horizontal-sweep wipers are "the best wiping wiper design" but "have to be stored
  vertically".
- The Autopian - "This Could Be A Fix For The Stupid Little Arcs So Many Rear Window Wipers Make"
  URL: https://www.theautopian.com/this-could-be-a-fix-for-the-stupid-little-arcs-so-many-rear-window-wipers-make/
  (2022-09-30, author "The Bishop"). SOURCE (via automated extraction): proposes "two wiper arms that would sweep inwards
  like a Renault Alpine" with the arms attached to a horizontal wiper "beam" in tracks "so the beam would stay parallel to the
  window". Commenters suggest the Mercedes single wiper, a side pivot with a parallel-arm linkage, top-mounted wipers,
  pantographs, or air jets; one argues weather variables give any such mechanism a "calculated rate of failure".
  Credibility: low-medium (design sketch by a professional designer writing as a hobbyist; no analysis).
- INFERENCE: For this project (packaging unconstrained, must park out of view), the recurring objections are (a) exposed
  linear bearings, (b) curved glass, (c) nowhere to park a vertical blade. A-pillar parking is the obvious answer to (c) and is
  what buses/trucks and the Tesla Cybertruck do, but nobody in these threads evaluates it for a sedan.

### 2.4 Three wipers, "more wipers", top-mounted
- Reddit r/Justrolledintotheshop - "Never seen any car or truck with 3 wippers before"
  https://www.reddit.com/r/Justrolledintotheshop/comments/16a1mfd/never_seen_any_car_or_truck_with_3_wippers_before/
  (2023-09-04). SOURCE: u/kwajagimp (MG Midget owner): three wipers were "a height-to-width ratio thing - that the swing on a
  two wiper system either wouldn't cover enough of the windscreen, or they'd run off the top"; all three run off one motor.
  u/Bakom_spegeln describes hobby single-wiper conversions on VW Golf/Jetta Mk1-3 for a "DTM look".
- 6th Gear Automotive blog - "History Of The Windshield Wiper Part 4: Modern Wiper Systems"
  https://www.6thgearautomotive.com/2022/11/06/history-of-the-windshield-wiper-part-4-wiper-mechanisms-on-modern-passenger-cars/
  (2022-11-06, author "tycho"). SOURCE: "the perfect mechanism cleans most of the windshield's surface" but must be cheap,
  low-energy and small for aero. Plain single wiper: "Large portions of the windscreen are not wiped". Extendable single
  blades (Audi A2, Mercedes 190/E-Class, Subaru XT) add cost/complexity. Parallel (tandem) is "a compromise"; opposite gives
  "a slightly larger wiper area" but "the system's dynamics are more complex". Triple wipers on 1960s British sports cars were
  fitted to meet US coverage law; "Any windshield could be as clean and dry as a mirror [if] only an automaker would fit 10
  wipers, right?"
  Credibility: low-medium (hobby blog; contains errors such as "three motors" for triple systems).
- The Autopian - "I Love Windshield Wipers: Here Are My Favorites"
  https://www.theautopian.com/i-love-windshield-wipers-here-are-my-favorites/ (2023-03-19, Rob Spiteri). SOURCE (via
  automated extraction): favourites are the FJ Cruiser's three wipers, the Ford Escape's stacked opposed arms that "come out
  one at a time", the Mini Clubman rear barn-door pair; commenters add the Porsche 993's overlapping pair, Tesla Semi ("2
  arms, 1 blade") and the Mercedes extending single wiper "clearing a nearly perfect rounded rectangle on each pass".
  Credibility: low (enthusiast listicle) but a handy catalogue of architectures.
- 99% Invisible - "Behind the Screens: Windshield-Clearing Designs from Wipers to Spin Windows"
  https://99percentinvisible.org/article/behind-screens-windshield-clearing-designs-wipers-spin-windows/ (2017-04-10).
  SOURCE: Summarises the Ars piece (credits it to Paul Lukas); notes truck wipers can be "mounted centrally but up high on
  glass" (top-mounted), and that sophisticated monoblades "extend and retract as they trace their paths for more complete
  coverage". Reader Darren Mclellan: the mono wiper's advantages "were vastly out weighed by the complexity".

### 2.5 "No wiper" alternatives that always derail these threads
Rain-X / hydrophobic coatings, Dyson-style air blades, McLaren ultrasonic claims, spinning clear-view screens (ships),
heated/gold-film glass. See r/AskEngineers "Are there any effective alternatives to the traditional windshield wiper design?"
https://www.reddit.com/r/AskEngineers/comments/722muh/are_there_any_effective_alternatives_to_the/ (2017-09-24, u/AskyBear).
Out of scope for a wiped-area project; recorded only because they absorb most of the discussion.

---

## Theme 3 - Simulations, code and maths treatments

### 3.1 Math Stack Exchange - "The most effective windshield-wiper setup. (Packing a square with sectors)"
- URL: https://math.stackexchange.com/questions/2232157/the-most-effective-windshield-wiper-setup-packing-a-square-with-sectors
- Date: 2017-04-13. Asker: Harambe. Score 62, ~2.4k views, 2 answers, no accepted answer.
- SOURCE: Asks "what is the best configuration of window wipers for cleaning the maximum area of window?" abstracted as packing
  a square with *non-overlapping* circular sectors whose centres lie on the boundary, each sector taking "the maximum angle
  possible where the radius doesn't leave the square". Without that rule the answer is trivially the whole square (infinitely
  many thin sectors); with it, legal configurations "resemble apollonian gaskets". Asker concedes "real windshield wipers do
  overlap, and that's fundamental to their effectiveness". Suggested variants: fixed number n of wipers; allow overlap;
  rectangles and other polygons. Answer by SmileyCraft (2019-11-06): partial results - for semicircles under a monotone curve
  the greedy "largest first" placement is optimal; closed form for a wedge f(x)=hx is "pi*h / (8*sqrt(h^2+1))"; full proof of
  the conjectured optimum for the square is left open. Answer by "yolo" (2018-02-25): translating full-height blades from
  the middle to the sides would be optimal if pivots are not required; otherwise suggests three wipers with alternating
  overlap. Comments: John Alexiou - "Windshield wipers allow overlap"; Ethan Bolker - the greedy algorithm is conjectured best
  in the limit; Dominique - make it bilevel: minimise wiper count while maximising area; Narasimham - "Some wipers displace
  parallelly on pantograph mechanisms".
- Numbers: none for real windshields.
- INFERENCE: The closest *pure-maths* prior art. It idealises away exactly the things that matter for the Civic problem
  (overlap is allowed and unavoidable, blades are annular sectors not full sectors, pivots are below the glass, the glass is a
  curved trapezoid, there are two blades of given length, and the motion comes from one linkage). It does show the question
  has been posed as an optimisation and remains unsolved even in its toy form.
- Credibility: high as mathematics; low relevance to hardware.

### 3.2 Other Stack Exchange / textbook treatments (area-swept exercises)
- Math.SE "How to find area covered by a car windshield wiper when it swaps a certain angle?"
  https://math.stackexchange.com/questions/3889478/ (2020-10-31, Chris Steinbeck Bell). A T-shaped wiper on a rectangular
  window sweeping 120 deg; answer pi/16 - sqrt(3)/16 m^2. Commenter TonyK: "Can you imagine a worse design for a windscreen
  wiper?"
- Engineering.SE "How does a windshield wiper work?" https://engineering.stackexchange.com/questions/15625/ (2017-06-01, Mason
  Wheeler). Accepted answer (Jonathan): crank-rocker four-bar with the wiper fixed to the rocker's pivot shaft; Solar Mike
  describes the two-wiper version: "2 fixed points, 2 swinging arms, 2 linking bars and 1 rotating bar".
- AMC 12B 2025 Problem 12 (AoPS wiki; the site blocked direct access, so this is from a search-result summary): area cleaned
  by a wiper whose blade stays vertical, solved with Cavalieri's principle as an equivalent rectangle (answer 10.5 sq ft).
  INFERENCE: this is the pantograph (translating-blade) case, where swept area = blade length x horizontal travel.
- Standard "annular sector" exercises: Reddit r/MathHelp https://www.reddit.com/r/MathHelp/comments/16t1et7/ ; YouTube
  "Area of Sector: Find the Area Swept by a Windshield Wiper Blade" (Mathispower4u) https://www.youtube.com/watch?v=Q5nESumhcpo ;
  "Windshield Wiper Math" (Andy Math) https://www.youtube.com/watch?v=_AY-M4vl-R4. None optimise anything.
- Reddit r/theydidthemath "[Request] Windshield Wiper Triangle" (see 4.5): an owner explicitly asked for the maximum blade
  lengths that minimise the unwiped triangle; nobody computed it.

### 3.3 Reddit r/AskEngineers - "What is the best single actuator wiper design to wipe as much surface area as possible?"
- URL: https://www.reddit.com/r/AskEngineers/comments/4yaora/ask_what_is_the_best_single_actuator_wiper_design/
- Date: 2016-08-18. OP deleted (follow-ups by u/Brlala). 6 comments.
- SOURCE: The question is almost word-for-word this project's objective (single actuator, maximise wiped area). It was treated
  as a homework question (u/tuctrohs: "This looks like a homework help question") and received no technical answer. The asker
  says they want "insights on the available mechanism that can achieve the results or even a car model with the wiper system".
- INFERENCE: Evidence that the problem is set as university coursework, and that the public Q&A record contains no worked
  answer.
- Credibility: n/a (no content), but a notable nil result.

### 3.4 GitHub - wiper mechanism simulators (all analysis of a *given* linkage; none optimise coverage on a real windshield)
Searched GitHub repository search for: "wiper mechanism", "windshield wiper linkage", "wiper simulation", "wiper coverage",
"windshield wiper optimization", "wiper kinematics", "wiper four bar", "windscreen wiper mechanism". READMEs read via
raw.githubusercontent.com.
- Jeevesh28/Wiper-Mechanism (JavaScript, 4 stars; with jatin-47/Wiper-Mechanism) https://github.com/Jeevesh28/Wiper-Mechanism -
  an "interactive browser simulation of a windshield wiper driven by a four-bar linkage"; the user can change bar lengths and
  "read off velocities, accelerations and the area wiped." Models a crank-rocker driving a *parallelogram* (pantograph)
  arm so "the blade ... stays upright". Live demo linked from the README (a copy is reportedly hosted on Engineers Edge; that
  page could not be opened). The closest thing
  to a public "coverage calculator", but for a single bus-style blade with no windshield outline.
- yildizs20/wiper-mechanism-kinematics (MATLAB/Adams/Simscape; ITU "MAK 324 - Theory of Machines" term project, 2026) -
  "a single central crank drives the left and right wiper arms simultaneously through a symmetric double four-bar
  arrangement"; Watt II six-bar, mobility 1; result "both wipers sweep 55.5831 deg, with a phase difference between the left
  and right arms". Kinematic analysis and validation only.
- bbaisley16/Windshield-Wiper-Dynamics (Python; NYU Tandon dynamics course) - four-bar crank-rocker with nominal dimensions
  ground 150, crank 35, coupler 130, rocker 75 mm, rocker pivot to wiper tip 190 mm; kinematics only.
- SilasHenderson/wiper_blade_surface_coverage_test_with_canvas2d (HTML, 2020) - README: "draw arm as it follows finite steps
  with constraints / sum pixel color data to get surface area swept by arm". A pixel-count swept-area test; no optimisation.
- vinaysrivastava273/Wind-Screen-Wiper, soumyadeep9474/Windscreen-Wiper-Mechanism, ss-812/WiperMechanism,
  SambhawDrag/Mechanism-Sessional-ME29002- and several similar MATLAB repos - IIT Kharagpur "Mechanism Sessional" course
  projects: 4R Grashof wiper model, velocity/acceleration/torque plots, some "displaying the wiping area".
- INFERENCE: The wiper four-bar is a stock undergraduate mechanisms assignment worldwide; public code is plentiful but stops
  at kinematics of an assumed linkage. I found no repository that (a) takes a real windshield outline, (b) handles two blades
  with collision constraints, or (c) searches the linkage parameter space for maximum wiped area.
- Credibility: medium (student code; fine as method examples: loop-closure kinematics, pixel/raster area counting).

### 3.5 University of Texas at Austin "Robot Mechanism Design" wiki - "Mercedes Mono-Wiper" student project
- URL: https://cloud.wikis.utexas.edu/wiki/spaces/RMD/pages/51072117/Mercedes+Mono-Wiper (pages updated 2022-05-12/13;
  credited on the page to Joshua Hale, Ashwin Hingwe and Andrew Zhang)
- SOURCE: Students re-created the eccentric-sweep mechanism as a working prototype. They decompose it into "3 linked 4-bar
  mechanisms": crank-rocker -> double rocker -> crank-slider, with the slider's crank "driven by a planet and ring gear", which
  "allows the complex planar motion with only one degree of freedom" (mobility calculation given: 9 links, 11 full joints, 1
  half joint, DoF = 1). "The wiper arm base rocker has a range of motion of 2.16 radians (124 degrees) for a full rotation of
  the input crank"; simulated with a 250 mm wiper. They note "the complexity in mechanical design allows for extreme
  simplicity in electrical design ... constant speed rotation from a DC motor". Prototype "slips at less than ~1 Nm of torque
  on the wiper arm". Conclusion: the monowiper "was unviable for Mercedes-Benz. With reliability problems and relatively
  slower clearing".
- INFERENCE: A good public worked example of a single-DOF, unidirectional-motor, variable-reach wiper - kinematic loop
  equations plus a physical build. It replicates rather than optimises, and gives no coverage number.
- Credibility: medium (student project, but with explicit kinematics and a prototype).

### 3.6 Interactive geometry and commercial model galleries
- GeoGebra "Windshield Wiper" https://www.geogebra.org/m/CkBE2rNC (created 2015-06-08 per GeoGebra API; classroom applet).
- YouTube "GeoGebra Tutorial 4 - Wipers Mechanism" (Amazing Engineering) https://www.youtube.com/watch?v=Q8Pwt2dFW9o.
- MapleSim model gallery "Windshield Wiper Mechanism" https://www.maplesoft.com/products/maplesim/modelgallery/detail.aspx?id=194
  (four-bar converting motor rotation to sweep; multi-domain demo). Altair Community "Windshield Wiper Kinematics & Loads in
  Inspire Motion" https://community.altair.com/discussion/35406/ (multibody loads tutorial).
- No Desmos wiper-coverage model turned up in search.
- INFERENCE: demonstrations of mechanism motion; none address coverage optimisation.

### 3.7 Cross-reference: formal papers surfaced while searching informal sources (belong in the papers file, listed for the verdict)
- Karakus and Tanik, "Novel compliant wiper mechanism", Mechanical Sciences 9, 327 (2018)
  https://ms.copernicus.org/articles/9/327/2018/ - abstract: a partially compliant four-bar wiper "designed for an L7e car",
  with FEA, fatigue calculation and a prototype. Per a search-tool summary (not verified against the full text), "the major
  optimization criterion is to maximize the swept area, while the transmission angle remains in an acceptable range", with
  coverage measured by image processing.
- SAE 940659 "Development of an Optimum Design Program for Wiper Linkages" (1994) - design variables are link
  lengths/orientations and motor position, with smoothness/torque/packaging constraints (search summary only; paywalled).
- Chen, Hong, Lin and Wang, "Optimization on Linkage System for Vehicle Wipers by the Method of Differential Evolution",
  Applied Sciences 13(1), 332 (2022/2023) https://www.mdpi.com/2076-3417/13/1/332 - per its abstract, minimises the peak
  angular acceleration of the output links of "a commercially available center-driven linkage system" subject to "10 specific
  constraints" that preserve normal wiper function; not an area optimisation.
- INFERENCE: The academic and OEM literature has optimised wiper linkages, but (from what surfaced here) for motion
  quality, torque and packaging with the wipe pattern as a *constraint*, or for a single compliant wiper's swept area.

---

## Theme 4 - 10th-gen Civic (2016-2021, FC/FK) specific wiper information

Summary of what owners say (details per source below):
- Stock blades are 26 in driver / 18 in passenger on sedan, coupe and hatch (hatch rear is 14 in). Confirmed by several
  independent owner posts.
- The 10th gen uses a conventional *tandem* pattern (both blades sweep toward the driver's side). The 8th and 9th
  generation Civics (2006-2015) used an *opposed* ("butterfly") pattern, which a noticeable minority of owners preferred.
- Forum theory for the change: the opposed pattern leaves the top-centre of the glass unwiped, which is exactly where the
  Honda Sensing camera sits.
- I found **no** 10th-gen owner report of successfully upsizing the front blades (e.g. 28/20), and no owner-posted
  measurements of arm lengths or pivot positions. The only upsizing reports are for the hatchback *rear* wiper (14 -> 18 in).
- One owner reports the driver's blade throwing washer fluid onto the driver-side A-pillar and side glass, and another saw the
  tip overrun the glass edge by about an inch with a mis-indexed arm - i.e. little outboard margin for a longer driver blade.

### 4.1 CivicX - "Anyone else misses the previous Windshield Wipers configuration?"
- URL: https://www.civicx.com/forum/threads/anyone-else-misses-the-previous-windshield-wipers-configuration.7131/
- Date: 2016-12-08 (12 posts). OP: ifanaddic.
- SOURCE: OP (former 8th-gen owner) says the 10th gen's "standard configuration" "just doesn't perform as efficiently in rain"
  and snow, and asks why Honda went back; posts photos of both patterns. _dc_: the previous layout "left a large area at the top center of the windshield unswept. This is where the Honda Sensing
  camera is located" - "my theory".
  Draken187: with opposed wipers "you have 2 wipers clearing the center out" instead of one pushing to the middle. Slickone:
  "The best wiping wiper design is on buses, ships, etc", wiping near-horizontally side to side, "but they have to be stored
  vertically." syncro87 (owns both a 9th and a 10th gen): 9th-gen setup "works better
  than any other car I've owned"; guesses the change was cost or windshield shape. Newflyer3 rebuts cost: it is the Sensing
  camera coverage, "hardly anything to do with bean counters". Billy4202: opposed wipers "looked distracting".
- Counter-arguments: several posters do not care or prefer tandem; the camera explanation is an owner theory, not a Honda
  statement.
- INFERENCE: This is the most relevant 10th-gen-specific discussion. It establishes (a) that the same platform lineage has
  used *both* two-blade architectures with a single motor, and (b) a plausible functional constraint that a "maximum area"
  design for this car should respect or at least report: the top-centre camera zone (my unverified recollection is that
  Honda Sensing was optional on most 2016 trims, so a car without it has no camera there, only the mirror mount).
- Credibility: medium (first-hand owner comparisons; the "why" is speculation, though technically sensible).

### 4.2 CivicX - blade size confirmations and fitment notes
- "Wiper Blades ?? OEM or Bosch ?" https://www.civicx.com/forum/threads/wiper-blades-oem-or-bosch.25393/ (2018-06-20, 76 replies).
  SOURCE: BarracksSi: "I'm pretty sure they're 26" and 18". (also, the hatchbacks have 14" for the back window)". Gaelic Vyk
  accidentally fitted an 18 in blade on the hatch *rear*: "It fits, clears everything, and pretty much wipes the whole rear
  window." TAXMASTA also runs 18 in on the rear and added a foam pad where "the wiper end touches off the spoiler".
- "The perfect silicone wiper blades" https://www.civicx.com/forum/threads/the-perfect-silicone-wiper-blades.46994/ (2020-03-10).
  SOURCE: n3umw: "the 18" and 26" OEM wipers on my 2019 Coupe". fenix-silver: PIAA refills are 6 mm wide for short blades and
  8 mm for long ones. hikaru: with one aftermarket blade style on the passenger side "the wiper arm is rubbing against the
  wiper blade" unless an offset adapter is used (blade sits beside rather than under the arm).
- "Bosch Icon Wiper Blades Compatibility" https://www.civicx.com/forum/threads/bosch-icon-wiper-blades-compatibility.13223/
  (2017-07-09). SOURCE: GARz: "Valeo Ultimate 26HK & 18HK for our Civic's."
- Reddit r/civic "2016 windshield wipers?" https://www.reddit.com/r/civic/comments/5ri7qm/2016_windshield_wipers/ (2017-02-01).
  SOURCE: u/batmanofSTEEL (2016 Civic EX-T): Bosch Icon 26A (26 in) front left, 18B (18 in) front right.
- Credibility: high for the 26/18 sizes (multiple independent owners, matches parts catalogues).

### 4.3 CivicX - "[PSA] Wipers are Complicated!!!" (service position; where the blades stop)
- URL: https://www.civicx.com/forum/threads/psa-wipers-are-complicated.68788/ (2021-10-10, mostly about the 11th gen)
- SOURCE: alic: "10th gen has the same function" - holding the stalk when switching off makes the wipers do "a full swipe to the
  left" and stop; "Your driver side wiper will stay to the edge of the windshield, and your passenger side stay in the middle
  of the windshield". He adds: "they design it this way so the wipers can stay low and out of the view of the driver".
  jimmybean123 (10th-gen hatch): when lifted from park "the bigger one comes out really close to the hood".
- INFERENCE: Confirms qualitatively that at the upper reversal the driver blade is near the A-pillar side edge and the
  passenger blade is near the vertical centre of the glass, and that the parked blades sit below the hood trailing edge
  (semi-concealed park). Useful as a sanity check for any reconstructed baseline kinematics.
- Credibility: medium-high (owner procedure descriptions consistent with the owner's manual).

### 4.4 CivicX - reports of the driver blade overrunning the glass / A-pillar proximity
- "Windshield wipers going past windshield." https://www.civicx.com/forum/threads/windshield-wipers-going-past-windshield.40420/
  (2019-08-20). SOURCE: AlphaMoose67: with correct-size blades "I can see the tip going about a inch past the side of the car".
  hicompb18c1 diagnoses not blade length but arm clocking: "it is swinging the right distance, but it starts in the wrong spot".
- "Washer fluid jets aim too low on windshield." https://www.civicx.com/forum/threads/washer-fluid-jets-aim-too-low-on-windshield.33101/
  (2019-02). SOURCE: tinyman392: "My wipers would wipe the washer fluid to the driver side A pillar and actually some to the
  driver side front window".
- "Got windshield replaced ... wipers look off" https://www.civicx.com/forum/threads/got-windshield-replaced-at-dealership-due-to-manufacturing-defect-but-my-windshield-wipers-look-off-is-this-normal-if-not-how-do-i-fix-it.65909/
  (2021-07-13). SOURCE: pandoraa recalls the passenger blade normally parking so low "it would hit the little black trim on
  the left".
- INFERENCE: The stock driver-side outboard margin to the A-pillar is small (an arm mis-clocked by one spline tooth puts the
  tip ~1 in off the glass). So extra area on this car is unlikely to come from simply fitting a longer driver blade.
- Credibility: medium (single-owner reports; mechanism of the fault is a forum diagnosis).

### 4.5 Reddit - upsizing attempts on Civics (mostly 9th gen, not 10th)
- r/civic "Has anyone installed larger-than-oem wipers?" https://www.reddit.com/r/civic/comments/6h3xf6/has_anyone_installed_largerthanoem_wipers/
  (2017-06-14, u/RoloHooligan, 2015 Civic). SOURCE: OP says a sizing site suggests the 2015 "could support a 28" blade on the
  driver's side and a 24" on the passenger side" and wants to "clear a lot more glass near my rear view mirror" for a dashcam.
  u/sum1dum: "I have. They hit each other or go too far and past the windshield. Not on that model civic though".
- r/civic "Longer windshield wipers for 2014 civic" https://www.reddit.com/r/civic/comments/12puy5b/longer_windshield_wipers_for_2014_civic/
  (2023-04-17, u/StarSurf). SOURCE: stock blades leave "a big untouched area in the middle" where a dashcam will sit; replies
  only say "buy the next size up".
- r/Honda "2014 Civic Si windshield wipers hitting each other?" https://www.reddit.com/r/Honda/comments/38uotv/2014_civic_si_windshield_wipers_hitting_each_other/
  (2015-06-06, u/EnMT). SOURCE: opposed blades collide "at about the halfway point"; replies: stock is 26 in driver / 24 in
  passenger, check they are not swapped or that the arms are not mis-clocked.
- r/Honda "What size wiper blades can work for Honda Civic EX 2019?" https://www.reddit.com/r/Honda/comments/vynlet/what_size_wiper_blades_can_work_for_honda_civic/
  (2022-07-14). SOURCE: asked whether 27/19 can replace 26/18; u/tofu2012: "longer wiper blades may hit the body of the car or
  even hit the other wiper arm/blade."
- r/theydidthemath "[Request] Windshield Wiper Triangle" https://www.reddit.com/r/theydidthemath/comments/5mikvd/requestwindshield_wiper_triangle/
  (2017-01-07, u/John-_-Redcorn, 2006 Honda Pilot 24/21 in): "What is the maximum length of wiper blades I can use to minimize
  the size of the triangle left untouched?" Only answer: stop the wipers vertical and look at the clearance; nobody did the maths.
- INFERENCE: The repeated motivation is the dashcam / camera zone near the mirror. Nobody in these threads measured or
  computed the limiting blade length; advice is trial and error. For the 10th gen specifically I found no report of 27/19 or
  28/20 being run.
- Credibility: low-medium (anecdotes, mostly about other generations).

### 4.6 11th-gen Civic comparison (2022+)
- Reddit r/civic "Help with wiper size" https://www.reddit.com/r/civic/comments/1o8re1x/help_with_wiper_size/ (2025-10-17).
  SOURCE: u/ceetoee: 2026 Civic blades "are 24" and 19"", Honda parts 76620-T20-A01 and 76630-T20-A01.
- INFERENCE: Honda shortened the driver blade and lengthened the passenger blade on the successor (24/19 vs 26/18) while
  keeping a tandem layout. Several 11th-gen owner threads complain about the wipers (titles such as "I hate the windshield
  wipers on the 11th gen"); I did not read them, so whether the complaints concern coverage is unknown.

---

## Theme 5 - DIY / hobby builds

### 5.1 Project Binky (Bad Obsession Motorsport) - Episode 18 "Greeks Bearing Gifts (Total wipeout)"
- URL: https://badobsessionmotorsport.co.uk/episode-guide/ (episode dated 2018-07-31; YouTube series)
- SOURCE (episode guide text): "we wrestle with the wiper system ... tackle some trigonometry"; chapter list includes
  "Making new wiper arms", "Making new wiper drive arms and calculating their length", "Finding a mounting point for the front
  wiper motor", "Showing off the front wiper assembly in operation". A Reddit commenter (1.4) calls it "very enlightening
  seeing how they got all the throws and arcs correct".
- INFERENCE: The best-known hobby example of designing a two-blade, single-motor wiper linkage from scratch for a specific
  windshield (classic Mini shell with relocated hardware), sizing the drive-arm (rocker) lengths by trigonometry to hit the
  wanted sweep angles. Goal was correct function in a re-packaged car, not maximum area. I could not view the video, so the
  method details are unverified.
- Credibility: medium-high for craftsmanship (widely respected build series); no published numbers.

### 5.2 UT Austin Mercedes mono-wiper replica - see 3.5 (laser-cut/3D-printed working prototype with herringbone planet/ring gears).

### 5.3 Honda single-wiper ("monowiper") conversions
- Honed Developments blog - "JTCC Inspired Civic Sedan: Single Wiper Conversion"
  https://honeddevelopments.com/jtcc-inspired-civic-sedan-build-13-single-wiper-conversion/ (2016-08-21; EG Civic sedan).
  SOURCE (via automated extraction): removed the driver-side wiper, re-indexed the passenger-side arm on its spline, fitted a
  longer arm from a wagon's rear wiper. "With the standard linkage untouched, the wiper makes it just over halfway across the
  screen"; plans to "look into modifying the linkage in the future" for more angle.
- Honda-Tech threads (could not be fetched - site blocks automated access; search snippets only): "True monowiper DIY for
  Del Sol" https://honda-tech.com/forums/honda-civic-del-sol-1992-2000-1/true-monowiper-diy-del-sol-3305333/ - author
  contrasts a "true" conversion with ones "where they simply adjust the blade angle and remove the drivers side"; an Accord
  thread https://honda-tech.com/forums/honda-accord-1990-2002-2/single-wiper-conversion-232960/ notes a 180-degree single
  sweep "will take 1.5-2 times longer than the two stock blades".
- Reddit: VW Golf/Jetta Mk1-3 single-wiper conversions parked mid-screen "to give it a 1990 DTM look" (u/Bakom_spegeln, 2.4);
  r/EFCivics "Mono Wiper" https://www.reddit.com/r/EFCivics/comments/1pnibjd/mono_wiper/ (arms re-indexed on the splined shaft).
- INFERENCE: These are styling/weight mods that *reduce* coverage; they show hobbyists know the two cheap adjustments
  (re-clock the arm on its spline; change arm/blade length) and that the next step - changing the crank/rocker ratio for
  more sweep - is talked about but rarely documented.
- Credibility: low-medium.

### 5.4 Grassroots Motorsports forum - "Single wiper ?"
- URL: https://grassrootsmotorsports.com/forum/grm/single-wiper/162918/page1/ (2020-01-19, OP lrrs, Kelmark GT kit car)
- SOURCE (via automated extraction): wheelsmithy: Mercedes telescopic wipers are "Way too complex and heavy"; "could change
  your linkage ratios to get more sweep"; "buses use what you are looking at. could be cut down." NorseDave: the W124 "has a
  funky eccentric pivot ... It does cover a lot of the windshield" but tends to break. Nugi: "most linkages can be modified
  for a full sweep." 914Driver describes the 300E pattern: "cut a half circle, retract itself a bit, go straight across the
  center, and then punch out an arc on the other half."
- Credibility: low-medium (hobbyist advice; no builds shown).

### 5.5 Improvised re-timing hack
- Reddit u/New-Ad-5003 (2.4 thread, 2023-09-04): on a 1986 Crown Victoria with worn linkage, removed the driver arm and
  "overclock[ed] the shotgun side so far over that it wiped the driver's side instead".
- INFERENCE: anecdote showing arm re-indexing shifts the pattern without changing sweep angle.

### 5.6 Maker-site items that are *not* coverage projects
- Instructables "Car Wiper Mechanism With Pantograph Linkages and Gears"
  https://www.instructables.com/Car-Wiper-Mechanism-With-Pantograph-Linkages-and-G/ (2024-10-28): generic explainer, three
  short steps, no build data.
- Hackaday tag pages (windshield-wipers, wiper-motor) and "A Wiper Motor 101" (2024-02-02): wiper *motors* reused for robots,
  props and servos; no custom windshield wipe-pattern builds found.
- A Facebook "Linkage" (mechanism-simulator) user-group post about "parallel or pantograph-type wiper mechanisms" surfaced in
  search but could not be read.

---

## Theme 6 - Reasons manufacturers (or people speaking for them) give for not maximising coverage

| Reason | Who says it | Source |
|---|---|---|
| Regulation sets the target: pass marks on defined vision zones (Area C 99%, B 94%, A 80%), not whole-glass area | Ars Technica citing NHTSA rules; Hyundai's Matt Gausden | 1.7 |
| Wiper system is designed late and must fit whatever space the body leaves ("packaging") | Doug Patton, Denso | 1.7 |
| Tandem single-motor is the cheapest; opposed "provides better wiping coverage" but may need two synchronised motors | Patton (Denso), Gausden (Hyundai) | 1.7 |
| Wind lift on low-rake glass: air gets under the blades, so arms are curved to stay tucked low | Patton (Denso) | 1.7 |
| OEM optimisation effort goes to blade pressure distribution, fatigue life under snow load and weight - not area | Sungjin Yoon, Hyundai (Abaqus case study) | below |
| Inertia / motor load: a longer single blade needs a stronger motor, clears more slowly, rocks the car | Mercedes owners, enthusiast blogs | 2.1 |
| Reliability and maintenance of variable-reach hubs (regreasing, wear, total loss of wiping if the single blade fails) | Mercedes owners | 2.1 |
| Exposed linear tracks clog with dirt/ice; curved glass makes tracks hard; nowhere to park a vertical blade | engineers on r/engineering, HN | 2.3 |
| Top-centre must be wiped for ADAS camera (argument for tandem over opposed) | CivicX owners (theory) | 4.1 |
| Aerodynamics/noise: hidden (under-cowl) park; small wipers minimise drag | r/cars commenter; 6th Gear blog | 1.4, 2.4 |
| LHD/RHD commonality (argument for symmetric opposed layouts) | r/cars commenter | 1.4 |
| "Good enough": unwiped corners are outside the driver's needed field of view; extra 10-15% not worth cost | many lay answers | 1.1-1.5 |

- Digital Engineering 24/7 - "The Back and Forth of Windshield Wiper Design" (PR case study for Dassault SIMULIA)
  URL: https://www.digitalengineering247.com/article/the-back-and-forth-of-windshield-wiper-design (2012-09-01; written by
  Lynn Manning of Parker Group for Dassault).
  SOURCE: Hyundai research engineer Sungjin Yoon: "We are looking to optimize both wiping performance and fatigue life".
  "Wiping performance" here means "uniform distribution of pressure between the windshield glass and the wiper blade";
  durability is simulated by blocking the blade with "snow blocks" at the sweep extremes. Wiper systems have "a design life
  average of 1.5 million wipes". Outcome: "a lighter-weight wiper system" with higher link stiffness.
  Credibility: medium-high (vendor PR, but quotes a named OEM engineer and describes the actual workflow).
- The News Wheel - "The Reason Why Vehicle Wiper Blades Are Different Lengths"
  https://thenewswheel.com/the-reason-why-vehicle-wiper-blades-are-different-lengths/ (2024-08-04, editorial team).
  SOURCE: the driver's arm pivots near the side edge and travels "approximately 90 degrees"; equal blades on central pivots
  would give "a lot of unnecessary overlap ... while the top-center and top-corners of the windshield would be neglected";
  designers "identified the optimal layout to clear the most area - particularly on the driver's side".
  Credibility: low-medium (consumer explainer, no sources).
- Quora "Why are vehicle windshield wipers designed to clean in an arc when the windshield is rectangle?"
  https://www.quora.com/Why-are-vehicle-windshield-wipers-designed-to-clean-in-an-arc-when-the-windshield-is-rectangle-Why-not-side-to-side-or-up-and-down-wipers
  SOURCE (via automated extraction; ~7-year-old answers): David Youse ("60 years experience working on cars"): linear wipers
  suffer when "dirt or ice can hinder their operation" and would "park in an upright position in the driver's field of
  vision"; arcs "clean 80% of the glass just fine". Mark M: an arc "requires only a single point of movement - the motor".
  Herman Wallace: a perpendicular-moving linkage "would be far more complex and fragile".
  Credibility: low (lay answers).
- NOT FOUND in informal sources: any manufacturer statement citing *pedestrian-impact* rules or *blade chatter* as a reason
  to limit wiped area, and any statement from Honda about the 10th-gen pattern choice. Pedestrian protection is commonly
  given elsewhere as a reason for breakaway/recessed wiper pivots, but I did not find a community source tying it to coverage.

---

## Addenda to the themes above (found late; kept separate to avoid renumbering)

### A1 (Theme 2) - Hybrid two-blade systems with one variable-reach ("articulated" / four-bar / pantograph) arm
This is the production precedent closest to this project's brief (two blades, one motor, park low, push coverage).

- **Curbside Classic - "Automotive History: The Mystery of GM's Two Wiper Systems (The Answer Was Pretty Obvious)"**
  URL: https://www.curbsideclassic.com/automotive-histories/automotive-history-the-mystery-of-gms-two-wiper-systems-the-answer-was-pretty-obvious/
  Date: published 2020-03-19 (page metadata; updated 2021-10-18). Author: Paul Niedermeyer, with technical input credited to
  Dave Skinner. Read via automated extraction (site blocks direct fetches) - quotes not hand-verified.
  SOURCE: In the 1960s GM ran two layouts in parallel: an "overlap"/centre-meet (opposed) system on upper-trim cars and a
  tandem system on cheaper ones. The author's "obvious" explanation is cost: "the tandem system used significantly fewer
  parts in its mechanism, not needing the center pivot ... and second mechanism arm"; "over volumes of millions of cars,
  every penny adds up." For 1968 GM B/C bodies moved to hidden wipers "using a tandem system with articulation on the
  driver's side". On articulated arms: "Articulated wiper arms were made to clean the windshield all the way to the A
  pillar" - the lower end of the blade swings out until the blade lies parallel to the pillar. Commenter J P Cavanaugh: the 1967
  opposed design "had problems with the new federal standard, probably because of the big unwiped V in the middle"; Pontiac
  responded with articulated arms on both sides that "wiped clean to each A pillar". Commenter T.A. Cowan: on high
  speed the left wiper "will actually fling water a few inches beyond the A pillar".
  INFERENCE: (1) Tandem-vs-opposed has been a cost-vs-coverage trade since at least 1961. (2) When the US wiped-area
  standard arrived (FMVSS 104, late 1960s), GM's answer for maximum area with one motor was a *driver-side articulated
  (four-bar) arm* that makes the blade lie parallel to the A-pillar at the end of the stroke - a non-circular sweep from a
  purely mechanical, unidirectional-motor linkage, with concealed park. That is essentially the architecture family this
  project would be exploring; it was mass-produced 55+ years ago and later mostly dropped (I did not find a source saying why -
  cost is the plausible reason).
  Credibility: medium-high (well-regarded enthusiast history site; knowledgeable commenters; no engineering data).
- **Wikipedia "Windscreen wiper", Geometry section** https://en.wikipedia.org/wiki/Windscreen_wiper (the reference Redditors
  most often link). SOURCE: opposed wipers are "mechanically more complex but can avoid leaving a large unwiped corner of the
  windscreen in front of the front-seat passenger"; pantograph wipers let "the blade ... cover more of the windscreen on each
  wipe" but usually park mid-screen; some cars (it names the Triumph Stag, Lexus and "several US makes") use "a pantograph
  arm on the driver's side and a normal arm for the passenger" to cover more glass where the windscreen is wide but shallow. On some always-sweep-left cars (BMW E39/E60, Peugeot 206,
  Renault Clio II etc.) in RHD form "a linkage allows the right-hand wiper to move outwards towards the corner of the
  windscreen and clear more area". Several sentences carry "citation needed" tags.
  Credibility: medium (uncited in places, but consistent with the Curbside Classic account and with Mercedes owners in 1.4).
- Owner experience of the Mercedes two-blade articulated arm (1.4): effective, but intolerant of mis-assembly ("the whole
  thing jams up and breaks").

### A2 (Themes 1 and 4) - More on blade upsizing and how little margin OEMs leave
- Reddit r/VWiD4Owners "Wiper blades catching on each other?" https://www.reddit.com/r/VWiD4Owners/comments/1g9279i/wiper_blades_catching_on_each_other/
  (2024-10; replies through 2025-12). SOURCE: on a VW ID.4 the catalogue sizes are 28/18 in. u/Crazysmom measured an
  aftermarket 28 in blade "about 1/4-1/2" longer than the original one" and the blades then caught each other.
  u/Big_Secretary_4666: with 28 and 18 "my wipers either hit eachother, or bump the trim on the edge"; fitting 28 and 17
  "Problem totally fixed". u/catechizer: "There's just not nearly enough margin for error with the 'officially' recommended
  blades" - a caught blade "flew off" on the highway.
  INFERENCE: on at least one modern tandem system the stock blade tips are within roughly 6-12 mm of interference, i.e. the
  OEM already sized the blades to the collision limit of *that* linkage. A different car, but a useful prior: expect the
  Civic's 26/18 to be near the limit for its stock linkage, so gains must come from changing the kinematics, not the blades.
  Credibility: medium (several independent owners, one with a tape-measure comparison).
- Reddit r/cars "Can you use bigger wiper blades than are recommended?" https://www.reddit.com/r/cars/comments/2w0z66/can_you_use_bigger_wiper_blades_than_are/
  (2015-02-16). SOURCE: u/verdegrrl: "The blades may snag on one another or wipe onto the A pillar". u/strawberycreamcheese:
  "there's no reason for a manufacturer to recommend a smaller blade size than the biggest that would fit". u/duckwagon:
  "Never do this. I know from first-hand experience what kind of damage can occur."
- Reddit r/cars "Is it okay to use a windshield wiper blade that is 1 inch smaller or longer" https://www.reddit.com/r/cars/comments/7jw9r4/
  (2017-12-15). SOURCE: u/Tangent_: a longer passenger blade only helps "that tiny spot between the blades at the very
  bottom of the windshield, otherwise it'll probably just overlap the edge of the glass".
- Reddit r/cybertruck "Tesla giga wiper compared to test track wiper" https://www.reddit.com/r/cybertruck/comments/sgq1rt/
  (2022-01-31). SOURCE: discussion of the single A-pillar-parked wiper; search snippet of one comment worries "it'll leave
  ~20% of the passenger side windshield untouched"; others note a vertical park should "knife through the air" but "could
  obstruct visibility" at the A-pillar.
  INFERENCE: the one current production A-pillar-parked single wiper draws the same coverage criticism as plain monowipers.

---

## "Has anyone done this before?" - verdict

**What the question is:** optimise a *two-blade, single unidirectional motor* linkage for *maximum wiped area* on *one
specific production car* (2016 Civic sedan, 26 in + 18 in blades), with out-of-sight park and no blade collision, ignoring
packaging.

**Short answer (my judgement from the searches listed in this file):** I did not find any public hobbyist, forum, blog,
video or open-source project that does this. Each ingredient exists somewhere; the combination does not appear in the
informal record. Inside the industry the same mathematics is routine, but it is run with the opposite objective (meet the
regulatory zones at minimum cost within the packaging), and the results are not published per car.

**Closest prior explorations, ranked by how much of the problem they cover:**

| # | Item | Two blades? | Single motor? | Specific car? | Maximises area? | What it concluded |
|---|---|---|---|---|---|---|
| 1 | GM 1968+ tandem with articulated driver arm; later Mercedes two-blade articulated arm (A1, 1.4) | yes | yes (assumed; sources do not state motor count) | yes (production) | partly - wipes "all the way to the A pillar" | Works; dropped later (cost/complexity presumed); intolerant of mis-assembly |
| 2 | Mercedes eccentric-sweep monoblade (2.1) and the UT Austin replica (3.5) | no (one) | yes | yes | yes - explicit goal | ~86% of glass (press-launch recollection); expensive, heavy, slower, maintenance-sensitive |
| 3 | Honda's own 8th/9th-gen opposed layout vs 10th-gen tandem (4.1) | yes | probably (unverified, see 2.2) | same model line | no - different trade-off | Owners split; opposed leaves top-centre unwiped (camera zone) |
| 4 | Project Binky ep. 18 (5.1) | yes | yes | yes (one-off Mini) | no - correct function in new packaging | Hand-calculated drive-arm lengths by trigonometry; works |
| 5 | Math.SE "most effective windshield-wiper setup" (3.1) | n wipers | n/a | no (unit square) | yes | Open problem even when idealised; conjectured greedy optimum |
| 6 | r/AskEngineers "best single actuator wiper design to wipe as much surface area as possible" (3.3) | n/a | yes | no | yes (as asked) | No answers - dismissed as homework |
| 7 | GitHub simulators (3.4) | mostly one | yes | no | no (area is a read-out) | Kinematics of an assumed four-bar; pixel-count area |
| 8 | Owner blade upsizing (1.8, 4.5, A2) | yes | yes | yes | crude, one parameter | +1 in often collides; Fit tolerated +4 in on driver side; ID.4 stock is at the limit |
| 9 | Formal papers that surfaced (3.7) | varies | yes | generic | Karakus and Tanik: yes, for one compliant wiper | Optimisation is feasible; published objectives are swept area (single wiper), smoothness, torque |

**What the community concluded, in one paragraph (SOURCE synthesis):** Two plain arcs are "good enough" because the law and
the driver only need defined vision zones; the leftover is variously estimated at "10-15%" of the glass (unsourced guesses)
and sits in corners, a top-centre notch, or a lower-centre island depending on layout. Opposed layouts are generally said to
wipe more but put the gap where cameras now live and can need more hardware. The only celebrated "max coverage" production
design, the Mercedes monoblade, is remembered as reaching about 86% with a mechanically elaborate single arm and as not worth
its cost and upkeep. Linear/track wipers are dismissed for dirt, ice and curved glass; pantographs for their mid-screen park.
Upsizing blades on a stock linkage runs into blade-to-blade or A-pillar contact within about an inch.

**INFERENCES for this project (mine, not the sources'):**
1. *Novelty:* a documented, reproducible optimisation of a two-blade single-motor linkage for maximum wiped area on a named
   car would be new to the public/hobby record. It is not new as an engineering idea: GM, Mercedes, BMW and others
   productionised variable-reach driver arms decades ago.
2. *Where the area is:* community descriptions of tandem patterns point to four unwiped regions - upper passenger corner,
   top-centre "widow's peak", lower-centre island between the arcs, and the lower outboard corners/A-pillar strip. Any design
   should report each separately, and report both "% of glass" and "% of the regulatory zones", because the informal sources
   constantly confuse the two denominators (e.g. "86% vs the legal 80%").
3. *Levers, in rising order of leverage and complexity,* as evidenced above: blade length (limited to roughly +0 to +1 in on
   a stock linkage); arm re-indexing (moves the pattern, no area gain); rocker/crank ratio (sweep angle); independent phase
   between the two rockers so blades can overlap more without colliding; a four-bar/articulated driver arm that changes
   effective radius and blade angle through the stroke; a pantograph arm on one side; a geared/cam variable-reach hub.
4. *Constraints the community flags that the brief does not mention:* top-centre must stay wiped if the car has the Honda
   Sensing camera (my recollection is that Sensing was optional on most 2016 trims - verify); blade lift at speed with longer
   arms on a low-rake glass; inertia and motor torque with longer blades (car-rocking on the Mercedes); snow-load stall;
   wear sensitivity of articulated arms; and that stock tip-to-tip clearance is probably already millimetres.
5. *Benchmarks to beat or cite:* 80/94/99% regulatory zone pass marks (1.7); ~86% whole-glass for the Mercedes single arm
   (2.1); "10-15%" popular estimate of what stock systems leave unwiped (1.1, 1.2).
6. *Method precedents worth borrowing:* loop-closure kinematics as in the student repos and the UT Austin wiki; raster/pixel
   counting for swept area (SilasHenderson repo; Karakus and Tanik reportedly use image processing - search summary only); Project Binky's approach of working
   back from desired sweep angles to drive-arm lengths.

---

## Searches and sources that turned up nothing (or could not be accessed)

**Nil or irrelevant results**
- CivicX forum search (XenForo, guest): `"28 inch" wiper` (0 results); `wipers "hit each other"` (0); title-only `wiper blade
  size` (0); `wiper linkage`, `wiper coverage`, `wiper arm length`, `longer wiper blade`, `wiper "A-pillar"` (results exist
  but none about upsizing front blades, pivot locations, arm lengths or a measured wipe pattern). No owner-posted arm-length or
  pivot-position measurements for the 10th gen were found anywhere.
- Reddit (via web search with `site:reddit.com`): "wiper linkage simulation four bar mechanism wiper coverage optimization"
  (irrelevant hits only); "why don't cars use pantograph wipers like buses coverage" (0); "custom wiper linkage built /
  designed ... 3D printed" (irrelevant); "mildlyinfuriating wipers don't reach spot" (only repair questions and an
  r/ExplainLikeImCalvin joke thread).
- Reddit title search through the Arctic Shift archive for "wiper"/"wipers": r/MechanicalEngineering (nothing on coverage),
  r/theydidthemath (one unanswered request), r/mechanical_gifs (one GIF, no discussion), r/EngineeringPorn (one relevant
  post), r/AskEngineers (two relevant threads). The same search **timed out** for r/cars, r/explainlikeimfive,
  r/NoStupidQuestions, r/Showerthoughts, r/mildlyinfuriating, r/CrazyIdeas, r/Autos, r/Justrolledintotheshop and r/3Dprinting,
  so those subreddits were covered only through web search, not exhaustively.
- Hacker News (Algolia): "monoblade wiper" (0 stories); "wiper coverage", "wiper linkage", "wiper mechanism" (nothing
  relevant beyond the two threads cited).
- Stack Exchange API search for "wiper": Mechanics, Physics, Puzzling, DIY, Aviation - only repair/electrical/unrelated
  questions; nothing on wipe-pattern design or coverage.
- GitHub repository search: "windshield wiper optimization" (0); "wiper coverage" (one trivial canvas test); no repository
  optimising coverage or modelling a real windshield outline.
- Desmos: no wiper coverage model found. Kaggle: nothing relevant (only unrelated windshield image datasets).
  Thingiverse/Printables/MyMiniFactory: only blade-to-arm adapters, no linkages.
- Hackaday / Hackaday.io: only projects reusing wiper motors.
- YouTube (via web search): no Engineering Explained, Donut Media or Technology Connections video on wiper coverage or wipe
  patterns was found; hits were repair how-tos, monowiper demos and maths-exercise videos. Video contents were not viewed -
  only titles/channels (via oEmbed) and third-party descriptions.
- Jason Torchinsky "wiper taxonomy": not found as such. The Autopian has related pieces by other authors (cited above). A
  Jalopnik wiper explainer that still appears in search indexes (`/you-forgot-the-coolest-wipers-ever-gen-2-vipers-1793307939`)
  now returns 404.
- Hagerty, Road & Track: no article on wiper coverage/layout found (Road & Track, Car and Driver and MotorTrend are also
  blocked for the web-search tool used here).
- Any statement from Honda on why the 10th gen went from opposed to tandem: not found. Any Honda/OEM statement tying wiped
  area to pedestrian-impact rules or blade chatter: not found in informal sources.
- 10th-gen Civic owners running 27/19 or 28/20 front blades: not found.

**Access limitations (so absence here is weak evidence)**
- reddit.com: JSON, old.reddit and search endpoints return HTTP 403 from this environment; threads were read from the Arctic
  Shift archive (scores/comments as archived; deleted posts missing; rate-limited).
- honda-tech.com: 403 to direct fetch and the scraping tool timed out - only search snippets seen.
- mbworld.org, peachparts.com, grassrootsmotorsports.com, curbsideclassic.com, theautopian.com (429), quora.com: blocked for
  direct fetch; read through an automated page-extraction tool that returns model-generated summaries. Quotes from those
  pages are marked "via automated extraction" above and should be spot-checked before being cited anywhere formal.
- artofproblemsolving.com (IP-banned), engineersedge.com (TLS error), crx.honda-perf.org monowiper article (no response),
  Facebook groups: not readable.
- civicx.com guest view worked directly (search and threads), but guests may not see every post or attachment; photos in
  the threads were not examined.
