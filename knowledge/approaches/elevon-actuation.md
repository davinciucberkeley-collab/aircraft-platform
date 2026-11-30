---
id: elevon-actuation
problem: Find lighter ways than a 20.5 g servo, 1.2 mm Z-bend pushrod, 16.1 g balance strip and 2.5 g damper per 6.7 g elevon, for a 1470 g foam tailsitter flying wing that needs large hover deflections.
asked_by: plans/2026-11-30-elevon-scout.md S2
retrieved: 2026-11-30
---

## Approaches found

### Direct-drive servo on the hinge line (in-wing servo, no pushrod)
- **Who did it:** Model Aviation article "How do it: direct drive" (2007 issue, author not extracted), and US patent US7229046B2, "Servo mounting system for direct drive of an aircraft control surface."
- **Source:** https://library.modelaviation.com/article/how-do-it-direct-drive-200712 ; https://patents.google.com/patent/US7229046B2/en
- **Evidence it worked:** Self-reported only. The article author logged more than 100 flights on each control surface over one season and reports a tighter feel than linkage setups (not measured). The patent claims less lost motion, no linear hinge loads and fewer parts, with no test data given. A forum thread (https://www.rcuniverse.com/forum/giant-scale-aircraft-3d-aerobatic-110/6692224-direct-drive-servos.html) has one poster who ran direct-drive ailerons on a foamy for about three years. Claimed only.
- **Cost to us:** Installed system mass unknown (patent and article both omit it). Patent says the horn replaces a structural rib, so it adds no weight (claimed). Each servo needs a fitted plywood box at the hinge line; the patent gives a 0.76 in servo-height opening (dimension from patent, not checked against our servo). Free play: "unknown" (article gives only a goal of minimal slop, no measurement). Removes the Z-bend pushrod; servo mass stays. Hard landings pass straight to the servo gears (forum); a breakaway arm was the reported workaround.
- **Fit with our requirements:** Removes the pushrod and most slop and moves servo mass onto the hinge line, but does not by itself cut the servo mass, and the hard-landing gear risk matters for a foam tailsitter.

### Conventional in-wing servo, pushrod and horn (baseline)
- **Who did it:** University of Minnesota AEM senior design team, report by Krause et al. (2016) on a hand-launched flying wing with two elevons; Unmanned Tech Shop knowledge-base article on RC wing servos.
- **Source:** https://dept.aem.umn.edu/~SeilerControl/Papers/2016/KrauseEtAl_16TR_SingleControlSurfaceUAV.pdf ; https://www.unmannedtechshop.co.uk/blogs/knowledge-base/how-to-set-up-rc-wing-servos-fixed-wing-fpv
- **Evidence it worked:** Krause report: four flights; the aircraft stayed controllable after one elevon failed at trim (flight 3), and one flight had a landing with a failed surface. Early flights had "not enough elevator authority" until full authority was given. Unmanned Tech Shop gives guidance only and no test data. Servo mass not stated in the Krause report.
- **Cost to us:** Krause used a Hitec 125MG micro wing servo (49 oz-in against an estimated need of 18 oz-in); its mass is not stated. Unmanned Tech Shop cites 3-6 g micro servos for 30-50 cm foam wings and a 4.3 g wing servo as an example; it gives no per-surface mass. Pushrod mass unknown. Parts: one servo, one pushrod, one horn per surface (our current layout).
- **Fit with our requirements:** Same architecture as concept A, so it is the reference point; the only cited lighter option within it is a smaller servo, and the source says slop from loose linkage causes most flight problems and recommends precision stoppers over Z-bends.

### Stiff link rod or torque-rod, one servo drives a pair of elevons
- **Who did it:** An RC forum builder who used a carbon-fibre rod system on a flying wing (https://www.rcuniverse.com/forum/2774425-post6.html); the "Box kite copter tailsitter" build instructions on the ArduPilot forum, where two servos drive one wing's elevons and bamboo rods link the other wing (https://discuss.ardupilot.org/t/box-kite-copter-tailsitter-build-instructions); and an RCU discussion of torque rods on aileron surfaces (https://www.rcuniverse.com/forum/kit-building-121/11299882-torque-rods-love-em-hate-em.html).
- **Evidence it worked:** The carbon-rod poster reports about two years and more than 200 flights without problems (self-reported). The original 3 kg/cm elevon servos gave poor control and were replaced with 5.5 kg-cm digital servos at 6 V; full elevon throw about 45 degrees. The box-kite author says bamboo rods save weight (claimed only; no figure). The torque-rod thread has no measured play or stiffness figures; several members moved to dual servos after problems and one reported a locked servo on a dual setup. Claimed only.
- **Cost to us:** Box kite parts list gives 2 x 9 g servos per wing with bamboo link rods and music-wire ends; mass of the link rods and per-elevon mass unknown. Carbon rod servo mass not stated. Parts: fewer servos (one servo can drive two surfaces) but more rods, horns and connectors (box kite list: six 1/4A horns, six micro connectors). Complexity: rods must be recessed so the hinge line sits on the pivot; an overlong or thin rod can flutter.
- **Fit with our requirements:** Could cut servo count from one per elevon to one per pair, which might cut servo mass if a 9 g class servo has enough torque for our hinge moment, but no source tests that; a single servo failure leaves both surfaces uncontrolled.

### Tailsitter elevons with large hover deflection (single-builder build log)
- **Who did it:** Builder of the "Eclipson E VTOL 3D printable dual motor tailsitter" on the ArduPilot forum, with a reviewer's comments.
- **Source:** https://discuss.ardupilot.org/t/eclipson-e-vtol-3d-printable-dual-motor-tailsitter
- **Evidence it worked:** Partly. The pilot's log shows the surfaces hitting max deflection often during hover moves and in wind; the builder reports the aircraft "flyable in MANUAL" but needing caution. The build crashed (#3 build), and a servo locked after SERVO_RATE was raised to 70 and the arm extended; the builder then rebuilt. Reviewer recommended about 35-40% chord and +/-45 degree throw (advice, not tested). Claimed only for the hover results.
- **Cost to us:** Test build 800 g AUW (about 20 dm2 wing). Servo mass unknown; a reviewer suggested a 30 g digital flybarless heli servo (4 kg/cm, 0.1 s/60 degrees) because the original servos were "too small" (suggestion, not tested). Linkage type (pushrod or direct) not stated. Pilot added arm length for throw and that loaded the servo.
- **Fit with our requirements:** Shows the hover-deflection need and the failure mode of extending servo arms; points to servo torque and speed as the limit. It does not offer a lighter option.

### Tailsitter with in-airframe tilt and elevon deflection of +/-63 degrees
- **Who did it:** Authors of an arXiv paper on a tilt-rotor tailsitter UAV (arXiv 2503.02158).
- **Source:** https://arxiv.org/html/2503.02158v1
- **Evidence it worked:** The abstract claims outdoor autonomous waypoint tracking at 16 m/s, including transitions, "without actuator saturation" (claimed in abstract). The page excerpt shows an indoor pivot takeoff figure and a wind-tunnel test of elevon deflections of 0, +/-18.9, +/-37.8 and +/-63 degrees. No measured actuator data (deflection, saturation count) in the excerpt read.
- **Cost to us:** Aircraft mass 489 g including a 650 mAh battery. Servo or actuator model and mass not stated. Linkage type not stated; the tilt mechanism is a "customized 3D print design". Surface deflection +/-63 degrees is a design maximum shared with rotor tilt.
- **Fit with our requirements:** Closest in mass class to what we want to test (489 g vs our 1470 g), and it shows large deflection is possible with a tailsitter, but it is a tilt-rotor design and does not tell us the actuator mass or free play.

### Dual-rotor tailsitter with one servo per elevon (2.25 kg class)
- **Who did it:** Authors of "Swashplateless-elevon Actuation for a Dual-rotor Tail-sitter VTOL UAV" (arXiv 2309.13559).
- **Source:** https://arxiv.org/html/2309.13559
- **Evidence it worked:** Flight tests reported in the paper: hover median x-position error 3.83 cm (one controller) vs 1.77 cm (the other); the two controllers are labelled CEA and SEA in the paper and the excerpt did not define them, so the paper's own label applies. Fixed-wing flight reached 9.6 m/s. Measured, from the paper.
- **Cost to us:** Two KST DS215MG V3.0 servos, one per elevon. Servo mass not stated. Linkage not described. Aircraft 2.25 kg total with battery.
- **Fit with our requirements:** A servo-per-elevon tailsitter with measured flight data, but heavier than our target and no mass or play data for the elevon actuation. Its main swashplateless idea is about rotors, not elevons, so it is not an alternative to our linkage.

## Comparison
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| Direct-drive servo on hinge line (no pushrod) | Installed mass unknown; removes pushrod, servo stays | 1 servo + plywood mount per surface | Medium: needs a fitted servo box; gear loads on hard landing | Self-reported flights (>100 per surface); patent claims |
| Conventional in-wing servo + pushrod + horn (baseline) | Servo mass not stated (cited micro servos 3-6 g for small foam wings); pushrod unknown | 1 servo, 1 pushrod, 1 horn per surface | Low to medium; Z-bends wear into play | Krause report: 4 flights, one surface failure survived |
| Link rod / torque rod, one servo per elevon pair | Per-surface mass unknown; box kite cites 2 x 9 g servos per wing | Fewer servos; more rods, horns, connectors | Medium: rods must be recessed; thin rods can flutter | Self-reported 200+ flights (carbon rod); no measured play |
| Tailsitter elevons at large hover deflection (Eclipson build) | Servo mass unknown; 800 g test AUW | Pushrod/horn type not stated | High: servo loading and arm extension caused a lock-up | Build log; partly flown; reviewer advice |
| Tilt-rotor tailsitter with +/-63 degree surfaces | Aircraft 489 g; actuator mass not stated | Not stated | Not stated | Abstract claim; wind-tunnel deflection test |
| Dual-rotor tailsitter, servo per elevon (DS215MG) | Servo mass not stated; aircraft 2.25 kg | 2 servos; linkage not described | Not stated | Measured hover and fixed-wing flight data in paper |

## Gaps
- No source gave grams per control surface for any approach, and no source measured free play (slop) in grams or degrees of backlash. Per-surface mass for the lighter options is therefore "unknown".
- Pull-pull cables: the searches returned RCU and Motion RC pages on pull-pull systems, but I did not open any of them, so no pull-pull claim is made here.
- Flutter and balance: the Motion RC article (https://motionrc.com/blogs/motion-rc-blog/control-surface-flutter-balance-and-vne) says removing linkage slop will not stop flutter and that mass balance is "the only sure solution". That bears on whether the 16.1 g balance strip can be dropped; the article gives no balance weights or VNE figures. The EAA flutter article (https://www.eaa.org/eaa/aircraft-building/BuilderResources/next-steps-after-your-airplane-is-built/operating-articles/general-operation/control-surface-flutter-problems) was returned by search but not opened.
- Hinge damper (2.5 g) alternatives were not searched.
- Servo torque needed for our 6.7 g elevon at our hinge moment is not in any source; the sources give servo torque examples only (Krause 49 vs 18 oz-in; Reaper 5.5 kg-cm; reviewer 4 kg/cm).
- The Flite Test versa wing build page was opened; it gives no elevon drive details or masses (its 8.5 g servo figure appears only in a product name, so it is not used).
- Excluded: the swashplateless paper's rotor mechanism has no elevon servo; it is not an elevon-actuation option.
- Searches run (11 web searches): tailsitter elevon servo pushrod build; direct-drive elevon in-wing hinge line foam wing; pull-pull cable RC elevon; flutter mass balance elevon small UAV; tailsitter elevon large deflection hover torque rod; torque rod elevon in-wing RC; Wikibooks control surfaces and linkages (page not opened); micro servo in-wing elevon grams slop; tailsitter elevon deflection servo weight paper; pull-pull elevon foam weight; swashplateless elevon servo mass; plus fetches listed above.
