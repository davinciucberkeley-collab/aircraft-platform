---
id: elevon-mechanism-comparison
problem: Compare complete elevon setups (hinge + drive + flutter measure) built from S1-S3 findings against concept A's 56.6 g per side, for a 1470 g tailsitter flying wing at 17 m/s cruise.
asked_by: plans/2026-11-30-elevon-scout.md S4
retrieved: 2026-11-30
---

## Approaches found

Ground rules used for every setup below.
- Elevons move in opposite directions for roll, so every setup keeps one servo per elevon (two per aircraft). S2's "one servo drives a pair" idea is not used (see Gaps, conflict 1).
- Concept A per side (corrected brief, from designs/concept-a/plane.yaml): elevon 6.7 g; servo ES3054HV 20.5 g; arm 1.0 g; Z-bend pushrod with clevis 0.97 g; horn 1.0 g; arm screw 0.27 g (these six sum to 30.44 g); lead strip with tabs 16.1 g (WNG-007); two lens caps with stop bosses 3.8 g each, 7.6 g (WNG-008); silicone damper 2.0 g stator + 0.5 g rotor, 2.5 g (WNG-009/010). Lead + caps + damper = 26.2 g. Total 56.64 g, so 56.6 g. The hinge itself is not itemised in concept A; I treat it as inside the 6.7 g elevon.
- Layout: a 2 x 2 of drive type (pushrod or direct drive) x servo (current 20.5 g or 12 g), each with the lead kept or dropped. "Lead kept" keeps lead, caps and damper (26.2 g). "Lead dropped" removes lead, its caps and, except in setup D4, the damper.
- New-part masses: only two found, both from retailer listings (no manufacturer page reachable in this run): ES08MD II servo 12 g (https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo) and ES3054HV listed at 20.3 g (https://www.getfpv.com/emax-hv-high-voltage-servo-es3054hv.html; concept A's 20.5 g is kept). Hinge tape, film and carbon tube masses: unknown (S1-S3 give none). All "g per side" figures are estimates and exclude those unknown masses, so real totals are slightly higher.
- Servo voltage and torque. The ES08MD II is rated 4.8 to 6.0 V; the ES3054HV is rated 6.0 to 8.4 V. They overlap only at 6.0 V, so D1, D2, K1 and K3 (the 12 g swap) require a servo supply of 6.0 V or lower. Torque at the same voltage: ES08MD II 2.0 kgf.cm at 6.0 V (1.6 at 4.8 V). The ES3054HV page lists 3.4 / 4.7 kgf.cm without saying which voltage applies, so its figure at 6.0 V is unstated (my inference: 3.4 may be the 6.0 V figure, which would make the gap smaller than 4.7 vs 2.0; not confirmed). Our required hinge torque is not in any source (S2 gap).
- Direct-drive horn caveat: dropping the 1.0 g horn is my inference. S2 cites a patent (US7229046B2) for a horn that replaces a structural part, but the patent as I understand it does not mention ribs or foam, so nothing shows a horn can be dropped on our foam elevon. Direct-drive rows below drop the horn; if it stays, add 1.0 g to those rows and subtract 1.0 g from savings.
- Gross savings and CG (reviewer's estimates, not mine). Every part removed or swapped sits at x = 140 to 200 mm, behind the CG at x = 20.5 mm (neutral point about 59 mm). Concept A already misses design-standards.yaml#static_margin at 16.8% MAC (target 5 to 15%). Removing mass behind the CG moves the CG forward and raises static margin further. The reviewer estimates about 17.5% for K1 up to about 20.6% for D1. So every saved-gram figure below is gross: ballast or a CG fix may eat part of it, and that is not netted out here.
- Evidence on dropping the lead (applies to every "lead dropped" setup, D1 to D4). S3's best-documented case is the Model Aviation aileron-flutter article. The author checked the linkage, tightened the servo mounts and sealed the hinge gap along the full span. None of those cured the flutter. Static balance with wire and solder did. S2 (via Motion RC) adds that removing slop does not stop flutter and that mass balance is the only sure fix. Against that, S3 has one slope-soaring report where stiffening torque-rod links with carbon tube cured flutter, and a forum claim that sealing gaps worked for years; both are single reports, not tests. Rating for every no-lead setup: claimed only, and the best-documented case points the other way. No source shows any no-lead 6.7 g elevon flutter-free at 17 m/s.
- Loss of the +/-21 degree stops (estimate, applies to every "lead dropped" setup). The caps form the elevon's mechanical +/-21 degree stops, so dropping the lead drops them. Replacement would have to be servo endpoint or autopilot travel limits (estimate; no S1-S3 source covers this), plus a hard stop if one is wanted. Effects on hover authority and travel: (a) hover wants large deflection in S2's sources (a reviewer suggested about +/-45 degrees; an arXiv tailsitter used +/-63 degrees), so the 21 degree stops may currently cap authority and removing them could raise it, which is a possible gain but untested for our wing; (b) electronic limits do not stop a servo glitch or power-up pulse, so travel is protected only as long as the servo is commanded within limits; (c) S2's Eclipson build locked a servo after extending the arm for more throw, so more travel loads the servo and linkage more; (d) in direct drive the servo's own travel becomes the only limit, so endpoint calibration matters more. The stops were also set with flutter and the cap geometry in mind per the baseline; whether anything else relies on them is not known.

### Setup 0. Concept A baseline (conventional servo/pushrod/horn, lead strip with caps, silicone damper)
- **Who did it:** Our design. Parts correspond to S2 baseline (conventional servo, pushrod, horn) and S3 static mass balance baseline.
- **Source:** concept A figures from the brief; no URL.
- **Evidence it worked:** Weakest part is the damper: no source in S1-S3 covers it ("not found"). The lead is the best-supported part (S3 Model Aviation case, builder reports, not measured at our scale; the RCU "90%" figure is unverified). Rating: not found (damper), so lowest of all rows.
- **Cost to us:** 56.6 g per side (estimate, sum of listed parts): 6.7 elevon + 20.5 servo + 1.0 arm + 0.97 pushrod + 1.0 horn + 0.27 screw + 16.1 lead + 7.6 caps + 2.5 damper. Saved: 0.
- **Fit with our requirements:** Hover travel limited to the +/-21 degree stops. Risk: mass only.

### Setups with the lead dropped (D1 to D4)

#### D1. Direct drive + 12 g servo + tape-sealed hinge, no lead/caps/damper
- **Who did it:** S2 direct-drive servo on the hinge line, S2 smaller servo, S1 hinge tape, S3 seal the hinge gap, S3 low-inertia surface.
- **Source:** S1-S3 files; servo mass https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo; other masses concept A.
- **Evidence it worked:** Weakest part: claimed only, with contrary evidence (see lead sequence above). Direct drive: self-reported flights (S2). Small servo untested for our hinge moment.
- **Cost to us:** About 20.0 g per side (estimate): 6.7 + 12.0 servo + 1.0 arm + 0.27 screw. Pushrod 0.97 and horn 1.0 dropped (horn caveat above). Unknown: tape, plywood servo box. Saved about 36.7 g. Complexity: medium (servo box at hinge line; servo thickness vs wing section unchecked).
- **Fit with our requirements:** Requires a servo supply of 6.0 V or lower. Hover authority: 2.0 kgf.cm at 6.0 V vs an unstated-voltage 3.4 / 4.7 on the current servo, and S2's Eclipson builder judged servos "too small". Landing loads go into servo gears (S2). No stops (see above). Flutter risk high. Static margin about 20.6% (reviewer's estimate; concept A 16.8%).

#### D2. Pushrod + 12 g servo + stiffened rod + tape seal, no lead/caps/damper
- **Who did it:** S2 conventional servo with smaller servo, S3 remove slop and stiffen pushrod (carbon tube over link), S3 seal hinge gap, S1 hinge tape.
- **Source:** S1-S3 files; servo mass as in D1; other masses concept A.
- **Evidence it worked:** Weakest part: claimed only, with contrary evidence. This is exactly the sequence that failed in the Model Aviation case (linkage checks and sealing) before balance fixed it; the one stiffened-rod cure was a different model and one report.
- **Cost to us:** About 21.9 g per side (estimate): 6.7 + 12.0 + 1.0 + 0.97 + 1.0 + 0.27. Unknown: carbon tube, tape. Saved about 34.7 g. Complexity: low.
- **Fit with our requirements:** Requires a servo supply of 6.0 V or lower; same servo torque concern as D1; no stops. Flutter risk high. Static margin: not given by the reviewer.

#### D3. Direct drive + current servo + tape seal, no lead/caps/damper
- **Who did it:** S2 direct-drive servo, S1 hinge tape, S3 seal hinge gap and remove slop.
- **Source:** S1-S3 files; masses concept A.
- **Evidence it worked:** Weakest part: claimed only, with contrary evidence. Direct drive: over 100 flights per surface, self-reported (S2).
- **Cost to us:** About 28.5 g per side (estimate): 6.7 + 20.5 + 1.0 + 0.27. Pushrod and horn dropped (horn caveat). Unknown: tape, servo box. Saved about 28.2 g. Complexity: medium.
- **Fit with our requirements:** Keeps the 4.7 kgf.cm servo and removes linkage slop, so best hover authority among the no-lead setups. Risks: flutter, no stops, servo fit and landing loads.

#### D4. Pushrod + current servo, stiffened rod + tape seal, damper kept, no lead/caps
- **Who did it:** S2 baseline linkage, S3 stiffen pushrod and seal hinge gap, existing damper retained.
- **Source:** S1-S3 files; masses concept A.
- **Evidence it worked:** Weakest part: not found for the damper alone, and the rest is claimed only with contrary evidence.
- **Cost to us:** About 32.9 g per side (estimate): 6.7 + 20.5 + 1.0 + 0.97 + 1.0 + 0.27 + 2.5 damper. Unknown: tube, tape. Saved about 23.7 g. Complexity: lowest change among the no-lead setups.
- **Fit with our requirements:** Hover authority unchanged except stops are gone. Risk: flutter with only the damper.

### Setups with the lead (and caps and damper) kept (K1, K3)
Flutter measure is unchanged from concept A, so the flutter-evidence downgrade above does not apply. Evidence is limited by the damper (not found) and by the new part.

#### K1. Pushrod + 12 g servo, lead/caps/damper kept
- **Who did it:** S2 conventional layout with a smaller servo; S3 static mass balance kept.
- **Source:** servo mass https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo; other masses concept A.
- **Evidence it worked:** Weakest part: the 12 g servo's torque for our hinge moment is untested (claimed only); damper not found.
- **Cost to us:** About 48.1 g per side (estimate): 6.7 + 12.0 + 1.0 + 0.97 + 1.0 + 0.27 + 16.1 + 7.6 + 2.5. Saved about 8.5 g. Complexity: lowest (one part swapped). Note: the lead's inertia loads a smaller servo too, and S2 shows a servo locked on a small, extended-arm build.
- **Fit with our requirements:** Requires a servo supply of 6.0 V or lower. Stops kept. Risk: hover authority from the lower-torque servo (2.0 kgf.cm at 6.0 V vs an unstated-voltage 3.4 / 4.7). Static margin about 17.5% (reviewer's estimate; concept A 16.8%).

#### K3. Direct drive + 12 g servo, lead/caps/damper kept
- **Who did it:** S2 direct-drive servo and smaller servo; S3 static mass balance kept.
- **Source:** servo mass https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo; other masses concept A.
- **Evidence it worked:** Weakest part: claimed only (small servo untested; horn drop is my inference); damper not found.
- **Cost to us:** About 46.2 g per side (estimate): 6.7 + 12.0 + 1.0 + 0.27 + 26.2. Saved about 10.5 g (9.5 g if the horn stays). Unknown: servo box. Complexity: medium.
- **Fit with our requirements:** Requires a servo supply of 6.0 V or lower. Stops kept. Risk: hover authority (2.0 kgf.cm at 6.0 V) and servo fit at the hinge line. Static margin: not given by the reviewer.

## Comparison

Saved grams are gross (see the CG note above). The reviewer's static-margin estimates cover only K1 (about 17.5%) and D1 (about 20.6%); concept A is 16.8%; other rows were not estimated.

| Setup | g per side | saved vs concept A (gross) | Evidence | Main risk |
|---|---|---|---|---|
| D1. Direct drive + 12 g servo, lead/caps/damper dropped | about 20.0 (estimate; excl. unknown tape, servo box) | about 36.7 | claimed only; best-documented case (linkage, mounts, sealing failed; balance cured) contradicts | Flutter with no balance; hover authority (2.0 kgf.cm); no +/-21 degree stops |
| D2. Pushrod + 12 g servo + stiffened rod, lead/caps/damper dropped | about 21.9 (estimate; excl. unknown tube, tape) | about 34.7 | claimed only; same contrary case; one single-report stiffening cure | Flutter; hover authority; no stops |
| D3. Direct drive + current servo, lead/caps/damper dropped | about 28.5 (estimate; excl. unknown tape, servo box) | about 28.2 | claimed only; same contrary case; direct drive self-reported flights | Flutter; servo fit and landing loads; no stops |
| D4. Pushrod + current servo, stiffened rod, damper kept, lead/caps dropped | about 32.9 (estimate; excl. unknown tube, tape) | about 23.7 | damper not found; rest claimed only with contrary case | Flutter with damper as sole fix; no stops |
| K3. Direct drive + 12 g servo, lead kept | about 46.2 (estimate; excl. servo box) | about 10.5 | claimed only (small servo, horn drop); damper not found | Hover authority (2.0 kgf.cm); servo fit |
| K1. Pushrod + 12 g servo, lead kept | about 48.1 (estimate) | about 8.5 | claimed only (small servo); damper not found | Hover authority; servo loading |
| 0. Concept A baseline | 56.6 | 0 | damper: not found; lead: builder reports | Mass |

## What would settle it

Common cheap test: bench-measure each elevon's free play and servo stiffness, then fly stepped speeds up to and past 17 m/s with elevon response logged. None of the S1-S3 sources gives a flutter speed, so the margin is ours to set.
- **D1, D2, D3, D4 (lead dropped):** the same stepped-speed test with the lead and caps removed, plus a check that endpoint limits stand in for the stops. Extras per setup: D1 and D2 log hover saturation and compare servo torque with an estimated hinge moment (not in any source); D2 also measures free play before and after the carbon tube; D3 bench-checks servo fit and arm slop; D4 is the cheapest because the hardware exists.
- **K1, K3 (lead kept):** not flutter tests (flutter measure unchanged); a hover test confirming the 12 g servo holds hover deflection at 6.0 V without saturating or overheating. K3 adds a bench fit check at the hinge line.
- **Setup 0:** Not needed; reference for the same test.

## Gaps

- **Masses:** Hinge tape, film, carbon tube, plywood servo box: unknown; no S1-S3 file or page opened gives grams. The 12 g servo mass comes from a retailer listing, not a manufacturer page. A bench weigh is needed before the saved-gram column is final.
- **Stops:** Nothing in S1-S3 covers replacing mechanical elevon stops with servo endpoint limits; that part is an estimate.
- **Hover torque:** Hinge moment at hover deflection for a 6.7 g elevon: not found. The authority risk for 12 g servo setups cannot be sized.
- **Supply voltage:** The aircraft servo voltage is not in the brief. The 12 g swap needs 6.0 V or lower; the ES3054HV figure's voltage is unstated on its page.
- **CG and static margin:** Only the reviewer's two estimates (K1, D1) exist; savings are gross and ballast cost is not netted out.
- **Flutter speed at 17 m/s:** No S1-S3 source gives a measured flutter speed at our scale; every flutter claim is builder report.
- **Horn in direct drive:** My inference only; no foam evidence for dropping it.
- **Conflicts between S1-S3 files (reported, not resolved):**
  1. S2's "one servo drives a pair of elevons" fit line contradicts the elevon roll requirement of opposite motion. S2's box-kite example uses 2 x 9 g servos in total, not two per wing (S2's wording was wrong, per the reviewer; I did not reopen the page). The exclusion still holds on the opposite-motion rule.
  2. S2 cites Motion RC saying slop removal does not stop flutter and balance is the only sure fix; S3 lists slop removal and stiffening as a plausible first step to drop the lead, citing one cure and one failure.
  3. S2 says damper alternatives were not searched, and S1 says silicone hinge was not separately researched, so no S1-S3 file covers the damper.
