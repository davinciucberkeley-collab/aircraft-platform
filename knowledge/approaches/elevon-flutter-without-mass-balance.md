---
id: elevon-flutter-without-mass-balance
problem: Find how RC and small-UAV builders stop control surface flutter without adding lead mass balance, and when balance is still needed at this scale, for a 1470 g foam flying wing with 17 m/s cruise.
asked_by: plans/2026-11-30-elevon-scout.md S3
retrieved: 2026-11-30
---

## Approaches found

Searches run (10 web searches): RC elevon and foam wing flutter; aileron flutter with pushrod slop and servo fixes; control surface flutter in small UAVs and when mass balance is required; elevon flutter in small flying-wing UAVs; RC flying-wing aileron flutter with metal-gear servos and pushrods; hinge-gap sealing against elevator flutter; foam tailsitter elevon balance weights; Minnflyer hinge-gap myth article; torque-rod and linkage aileron cures; flutter speed and test-rig data for small models. Pages opened are listed in the final report. Most RC evidence is forum posts and magazine articles, so every "evidence" entry below is a builder report, not a measured test, unless it says otherwise.

### Remove linkage slop and stiffen the pushrod run
- **Who did it:** Model Aviation library author of the slope-soaring article on a flutter fix (author not named on the page); RCU forum posters on elevator flutter; Motion RC blog (no named author shown in the fetched text).
- **Source:** https://library.modelaviation.com/article/radio-control-slope-soaring-200602 (also https://www.rcuniverse.com/forum/arf-rtf-75/214700-little-play-elevator-can-cause-flutter.html and https://library.modelaviation.com/article/control-surface-flutter)
- **Evidence it worked:** Slope article: flutter from wire torque-rod links that were not stiff enough at high speed was cured by gluing carbon-fiber tubes over the 1/16-inch wire links, followed by five more days of flying, including 28 mph steady winds gusting to 40 mph, with no further flutter. This is one flight-experience report, no measurement. Model Aviation control-surface article: checks of linkage and tightening servo mounts did not cure the author's aileron flutter on his model, so this approach was not enough by itself there. RCU elevator thread: proposed cures (tighten linkage, stiffen wooden pushrods with carbon tape, fix servo and horn fittings) with no reported outcome.
- **Cost to us:** Mass unknown (no grams given for carbon tube or wire). Parts: a few tubes, spacers and fittings. Complexity: low. Build time: unknown.
- **Fit with our requirements:** Plausible first step that could remove the need for the 16.1 g lead strip, but the sources show it is not sufficient on every model, and at our 17 m/s no source reports a flutter speed to compare against.

### Seal the hinge gap
- **Who did it:** Multiple RCU forum posters (pattern and beginner boards); Model Aviation control-surface article author.
- **Source:** https://www.rcuniverse.com/forum/rc-pattern-flying-101/2796121-sealing-hinge-gaps.html (also https://library.modelaviation.com/article/control-surface-flutter and https://www.rcuniverse.com/forum/beginners-85/430270-control-flutter-hinge-line-gaps-myth-revealed.html)
- **Evidence it worked:** Claimed only. Posters report no flutter after sealing gaps for years, using iron-on covering strips, 3M tape, clear packaging tape, mylar film, or silicone. The Model Aviation article says sealing can cure many cases, and the author's own full-span sealing did not stop his aileron flutter. A separate RCU thread argues that gaps do not cause flutter and that looseness is the real cause; the thread is split and reports no controlled test. Overly tight seals can add servo load.
- **Cost to us:** Mass unknown (tape or film grams not stated). Parts: none beyond tape or film. Complexity: very low. Build time: minutes per surface.
- **Fit with our requirements:** Cheapest option to try on the elevons, but the evidence is weak and contested, so it should not be relied on alone for a no-balance design.

### Use light, stiff, low-inertia surfaces
- **Who did it:** RCU forum posters, including one who sheeted stabilisers with 1/32 ply and elevators with 1/16 balsa; one poster (jfitter) recommends reducing control-surface inertia first.
- **Source:** https://www.rcuniverse.com/forum/aerodynamics-76/2065497-flutter-fixes.html (also https://www.rcuniverse.com/forum/aerodynamics-76/2944917-mass-blancing-ailerons-2.html and https://www.rcuniverse.com/forum/aerodynamics-76/1201752-how-cure-flutter.html)
- **Evidence it worked:** Claimed only. The stabiliser-sheeting poster found the surfaces "unexpectedly stiff" and a reduced dead band near neutral, and did not report a flutter result. Posters say to keep surfaces light and stiff relative to their mass, to use softer wood at the back and harder wood at the front, and to avoid denser balsa. The jfitter post treats mass balance as a last resort. No measured frequency or speed data.
- **Cost to us:** Mass unknown. Lighter surfaces should reduce the inertia that drives flutter, but no source gives gram figures. Parts: none extra. Complexity: low, a build-method change.
- **Fit with our requirements:** Directly targets the 6.7 g elevon mass, but it can only be shown to work by test on our own wing; no source quantifies it.

### Drive the surface at two points or add a second servo
- **Who did it:** RCU forum poster who fixed Goldberg Tiger II aileron flutter; RCU posters who interconnect ailerons and drive each at two points.
- **Source:** https://www.rcuniverse.com/forum/aerodynamics-76/1201752-how-cure-flutter.html (also https://www.rcuniverse.com/forum/aerodynamics-76/2944917-mass-blancing-ailerons-2.html)
- **Evidence it worked:** One reported result: a second aileron servo mounted part way out each wing, with a short pushrod and a secured horn, fixed aileron flutter that the kit torque rods did not. The two-point drive and interconnect claims are opinion from posters; no test. Opinions conflict: one poster advises against linking ailerons, another recommends it.
- **Cost to us:** Mass of an extra servo unknown (the sources give no servo grams for this case). Parts: one extra servo, pushrod and horn per drive point. Complexity: moderate. Build time: unknown.
- **Fit with our requirements:** Adds a servo, which works against the goal of going lighter than the balance option, unless it lets the surface be lighter or a smaller servo be used. Not sized for a 6.7 g surface in any source.

### Keep flight speed below the flutter onset (speed limit)
- **Who did it:** Model Aviation control-surface article author; EAA builder articles (full-size, see Gaps); RCU posters.
- **Source:** https://library.modelaviation.com/article/control-surface-flutter (also https://www.modelaviation.com/node/1374 and https://motionrc.com/blogs/motion-rc-blog/control-surface-flutter-balance-and-vne)
- **Evidence it worked:** Claimed only. Sources agree that flutter appears at high speed and that the first step is to reduce airspeed, usually by throttling back or climbing. None gives a numeric RC flutter speed or a never-exceed limit for a model. The Motion RC page says models usually have no published VNE.
- **Cost to us:** 0 g. Cost is performance: the limit must sit above normal flight speed and below flutter onset, and no source gives that onset speed. Our cruise is 17 m/s, about 38 mph.
- **Fit with our requirements:** Costs no mass but gives no design value; the conductor would need our own flutter speed from analysis or test before this can be a limit.

### Static mass balance (baseline for comparison)
- **Who did it:** Model Aviation library author who statically balanced ailerons on a model where linkage and servo fixes failed; RCU forum posters who report balance as the one fix that works.
- **Source:** https://library.modelaviation.com/article/control-surface-flutter (also https://www.rcuniverse.com/forum/aerodynamics-76/2065497-flutter-fixes.html and https://www.rcuniverse.com/forum/aerodynamics-76/2944917-mass-blancing-ailerons-2.html)
- **Evidence it worked:** Model Aviation article: static balancing with 1/16-inch music wire and solder, set until the aileron sat level, eliminated that model's aileron flutter after linkage checks, servo mount tightening and full-span sealing had failed. RCU posters claim balance cures "at least 90%" of flutter problems and that one tip weight counters about a third of the unbalanced moment; these are claims only. The mass-balance thread reports one poster's balancers as flutter-free but notes upgraded horns were fitted at the same time, so the balancers are not proven as the cure.
- **Cost to us:** Not stated in any source. Our current design carries 16.1 g per elevon. Balance on the Model Aviation example added weight only as solder on wire; grams unknown.
- **Fit with our requirements:** This is the current solution and the baseline for the others. The sources suggest it is the most reliable fix when a surface is tail-heavy and loose linkage has been ruled out, but none gives a weight for a surface of our size.

## Comparison
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| Remove linkage slop and stiffen pushrods | unknown (carbon tube or wire grams not stated) | a few tubes, spacers, fittings | low | one slope-article flight report; other cures unreported |
| Seal hinge gap | unknown (tape or film grams not stated) | tape or film only | very low | claimed only by posters; contested |
| Light, stiff, low-inertia surfaces | unknown | none extra | low (build method) | claimed only; one unflown stiffness observation |
| Two-point drive or second servo | unknown (no servo grams for this case) | extra servo, pushrod, horn | moderate | one reported aileron fix; interconnect advice conflicts |
| Speed limit (reduce airspeed) | 0 g | none | none to build; needs flight limit | claimed only; no numeric RC limit found |
| Static mass balance (baseline) | unknown (our design: 16.1 g per elevon) | lead or wire, mount | low | one model-level fix; claimed 90% figure is unverified |

## Gaps
- **No gram figures.** None of the opened sources gives a mass for any control surface, pushrod, servo, hinge or balance weight at RC or small-UAV scale. Every mass cell is "unknown". No option can be compared to the 16.1 g lead strip or the 2.5 g silicone damper on grams.
- **No measured flutter data at our scale.** No source gives a flutter speed, frequency or test result for an RC or small-UAV elevon at about 17 m/s. Evidence is forum and magazine reports only.
- **Servo stiffness and metal gears: not found.** Searches returned servo-gear failure threads, but I did not open them, and the opened pages give no stiffness or gear-type test. Servo choice is therefore unsupported by evidence in this run.
- **Sealed or inset hinges: contested.** One thread disputes whether gaps cause flutter at all; no controlled comparison of sealed against open hinges was found.
- **When balance IS needed at this scale: thin.** The only RC-scale sources that discuss it are the Model Aviation Ugly Stick article and the forum threads, and none gives a rule or weight. The forum "90%" and "one third" figures are unverified posts.
- **Full-size sources excluded by the brief.** The EAA control-surface flutter article (a homebuilt Emeraude account) and the EAA "control surface balancing in homebuilts" article (homebuilt aircraft; it says rigid, play-free surfaces "may not need" static balance, and that balance is required only where plans call for it) were opened but are full-size practice and are not used above. The Lockheed Martin body-freedom-flutter paper (BFF_JGCD) was opened and does not cover control-surface flutter or mass balance.
- **Analysis-only UAV source.** The UMN single-elevon UAV design report was opened. It says flutter is "not a concern" from a tip-deflection estimate, and no flutter test was run, so it is not evidence that a stiff elevon is flutter-free.
- **Not opened (search hits only):** NASA NTRS and DTIC flutter reports, TU Delft and core.ac.uk papers, the IFASD papers, and the RCU servo-gear thread. These may bear on servo stiffness or flutter theory and should be opened if the conductor needs them.
- **Blocked sources:** none were paywalled or unavailable in this run.
