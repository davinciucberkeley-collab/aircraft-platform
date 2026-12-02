---
id: foam-wing-fin-foot-joints
problem: How do builders attach vertical fins or landing feet to foam wings (especially tailsitters that land on their fins) so the joint survives landings?
asked_by: plans/2026-12-02-concept-b-gaps.md S21
retrieved: 2026-12-02
---

## Approaches found

Only two approaches had an opened source that actually covers a foam fin or foot joint. Several other candidates were found only as search snippets or were blocked (see Gaps), so they are not cited as approaches.

### Plate sandwich clamp for wire landing gear (inner plate + outer plate, screws clamp the wire)
- **Who did it:** Flite Test blog article "Strengthening leading edges and undercarriages" (byline not extracted from the page; the article is written in first person by a scratch builder who built a Spitfire-type foamboard plane).
- **Source:** https://www.flitetest.com/blogs/articles/strengthening-leading-edges-and-undercarriages (opened via https://www.flitetest.com host; the non-www host returned no data)
- **Evidence it worked:** Claimed only. The author says the design "spreads the impact of landing over a larger area of foam without creating a shear line", that they flew the Spitfire with it "for five months now without any problem", and that "there have been a few hard landings in that time". No drop test, force or photo-measured number is given. If the wire bends, it can be bent back.
- **Cost to us:** Per wing: one large inside plate and one smaller outside plate (both 3D printed, STL files linked from the article), four cheese-head screws joining the plates to make a "foamboard sandwich", two more screws clamping the wire, and a bent wire gear. The article gives no mass or cost. Build effort: the inside plate needs a relief cut in the spar and the wing must be built around the plate. The same article adds a carbon rod (3 mm) in a hot-glue groove along the leading edge as tip-crumple resistance (claimed; no number).
- **Fit with our requirements:** Good principle for spreading landing load into the wing (the plate, not the thin trailing edge, takes the bearing load), but the article is for a conventional wire gear on a wing with a spar, not a vertical fin, and concept B's trailing edge is only 1-6.6 mm thick at the fin station, so the inside plate would need to fit inside the wing at the spar, not at the trailing edge.

### Butt-glued foamboard joints with a doubler on the joint (ArduPilot "Box Kite" tailsitter)
- **Who did it:** hwurzburg (ArduPilot forum user), foamboard "Box Kite" copter tailsitter build guide.
- **Source:** https://discuss.ardupilot.org/t/box-kite-copter-tailsitter-build-instructions (opened)
- **Evidence it worked:** Claimed only. A forum reply from DaveSprague (2021-12-12) says the author flew "short hover hops" with a link to a video, and the author says yaw in VTOL is sluggish; the guide's own text says the joints are "butt hot-glued but KMF2 doubler is shortened on each side to allow end" (the sentence is cut off in the extracted page). No landing-load test. The box kite has no landing fins or feet described in the opened text.
- **Cost to us:** Parts list is 3 foamboard sheets (20 in x 30 in), 4 1804-size motors (listed; the list line is cut off in the extract), 2 9 g servos, hot glue, spray contact cement, bamboo cross braces, music wire elevon links. No mass or joint-load data in the page. Joint is a butt hot-glue joint with a doubler, which is the weakest joint type in our list for bending or pull-out loads.
- **Fit with our requirements:** Weak fit. It shows a foam tailsitter that flies, but the fin/foot joint is not described and butt glue does not give the root strength concept B needs. Useful only as a counter-example for joint type.

### Other candidates (not counted as approaches; sources not usable)
- **Fin slot through the wing with root ribs and glue (modelflying.co.uk, foamboard flying wing):** search snippet only. The fetch returned no data (curl exit 000). Not cited as an approach.
- **Plywood root doubler 1/8 in with 5 min epoxy (sites.google.com/site/naviback/foam-wings):** search snippet only. Fetch returned no data (exit 000, one retry). Not cited.
- **Carbon tube bonded into a hot-wire channel, carbon tow shear web (same naviback page):** search snippet only. Not cited.
- **Carbon rod through the wing to carry a tail (Flite Test RQ-7 Shadow scratch build):** search snippet only; the Flite Test URL returned 404. Not cited.
- **MiniHawk-VTOL (3D-printed plank wing with twin vertical stabilizer fins, not foam):** https://hackaday.io/project/175286-minihawk-vtol (opened). The fins are tail stabilizers, not landing feet. The author says that over "the accumulated set of crashes ... most parts of the airframe" were broken, while the motor-tilt servo arms were fine. Glued arms are the only joint noted to fail, and only by a commenter's guess. Not a foam landing-foot approach; not counted.
- **Retractable wings to reduce frontal area (arXiv 2511.04251, Liang, Guo, Lyu, coaxial dual-rotor reconfigurable tailsitter):** https://arxiv.org/pdf/2511.04251v1 (opened). Not a fin or foot joint. Relevant only as an alternative to landing fins: the authors state retracting all wings reduces frontal area by 66.2% to address wind disturbance in multirotor mode. Not counted as a fin approach.
- **ArduPilot Blackfly-type copter tailsitter (SITL model):** https://discuss.ardupilot.org/t/copter-tailsitters/45514?page=16 (opened). The sim model needed "vertical fins on the top wing (same size and shape as the visual, none on the bottom wing)". No real build joint or landing load is described. Context only.

## Comparison
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| Plate sandwich clamp for wire gear (Flite Test) | not found | 2 printed plates + 6 screws + wire per gear | medium (spar relief, plate in wing) | claimed: 5 months flying, "a few hard landings", no numbers |
| Butt-glued foamboard with doubler (ArduPilot box kite) | not found | 3 sheets + servos + hot glue; no fins | low | claimed: short hover hops video; no landing-load data |

## Gaps
- No opened source gives a fin-root-to-spar joint for a foam tailsitter, and none gives a measured load, failure force or mass for any foam fin or foot joint. Concept B's 70 N peak per fin (0.3 m drop test) and 93 N at full weight cannot be checked against any source here.
- Blocked and not opened (curl returned no data): https://sites.google.com/site/naviback/foam-wings (two attempts), https://www.modelflying.co.uk/?p=7593, https://medium.com/rc-soaring-digest/tinamou-2dfe684afd62, https://flitetest.com/articles/radio-controller-starhopper (non-www), https://hub.wsu.edu/aerospace/prototype-cargo-plane/. The WSU page and the naviback page would likely have the carbon-spar and removable-spar details.
- Not fetched: RCGroups (no tailsitter thread was found by search), hackaday.com Starhopper article. Search results for RCGroups returned no matching thread.
- The Flite Test undercarriage article's byline was not extracted, so the author is named only generically.
- Whether a plate sandwich or fin-root plywood doubler fits inside a 1-6.6 mm trailing edge at y ±400 is untested; this needs a CAD check by the conductor.
- Landing feet on tailsitters vs. landing on fins: no source found that describes a foam tailsitter landing on its fins with a measured drop or landing count.
