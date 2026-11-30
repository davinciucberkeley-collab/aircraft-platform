# Review: knowledge/approaches/elevon-mechanism-comparison.md (S4 rework) @ 5653727 + uncommitted (branch scout-elevon-mechanisms)

Reviewer R2 (Opus, fresh). Re-review of one reworked file. From R1 (`reviews/2026-11-30-elevon-scout.md`) I read only its Blocking issues section and its URL spot-check table; the table was needed to pick URLs R1 had not opened.

## Automated

### `plane validate designs/concept-a --tier all` (exit 1, **Accepted: no**)
The `plane` entry point is not on PATH, so I ran it as `PYTHONPATH=core python3 -m aircraft_platform.cli`. This batch does not change `designs/`; `git diff --stat` shows only `standards/review-scorecard.md`. I ran the design check because the baseline masses come from it.

| Tier | Result | Details |
|---|---|---|
| 0 Schema | PASS | matches schema v0.4 |
| 1 Geometry | FAIL | `ModuleNotFoundError: No module named 'rtree'`: the tier did not run (environment) |
| 2 Physics | SKIP | 159 rows; the tier is marked SKIP after the tier-1 error; `T2.sim`: mujoco not installed |
| 3 Aero | FAIL | `T3.static_margin` FAIL 16.8% MAC (target 5–15%); `T3.planform_matches_geometry` WARN -8.9% area; mass, stall, lateral CG and hover T/W PASS |
| 4 Manufacturing | PASS | 106 rows |
| 5 Standards | PASS | Part 107 and registration |

`plane baseline check designs/concept-a`: FAIL, with 3 regressions (T1, T1.error and T2.sim), all from the missing `rtree` and `mujoco` modules and not from a design change.

**Stop-rule note:** Tier 1 cannot run in this environment. I went on because the reviewed artifact is a knowledge file that changes no design, and the validator that applies to it (the citation check, below) did run. If the conductor reads the stop rule strictly, this review waits on an environment fix.

### `plane check-citations` (exit 0)
`No citations added relative to HEAD.` The knowledge files are untracked, so the CLI diff sees none of them. I ran the same checker (`citations.extract_citations` + `check_detail`) on the file directly, without changing git:

| URL | Lines | Status |
|---|---|---|
| https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo | 14, 31, 62, 76 | WARN: no claim text to compare |
| https://www.getfpv.com/emax-hv-high-voltage-servo-es3054hv.html | 14 | WARN: no claim text to compare |

0 FAIL, 5 WARN. I opened both pages by hand (below).

### Arithmetic (recomputed from `designs/concept-a/plane.yaml`, one side)
wng-006 6.7 + mec-001 20.5 + mec-002 1.0 + mec-003 0.97 + mec-004 1.0 + hwc-002 0.27 + wng-007 16.1 + wng-008 (ll + lu) 7.6 + wng-009 2.0 + wng-010 0.5 = **56.64 g**. Lead + caps + damper = 26.2 g. The first six parts sum to 30.44 g. All three match S4.

| Setup | Recomputed g | S4 g | Recomputed saved | S4 saved |
|---|---|---|---|---|
| D1 | 19.97 | 20.0 | 36.67 | 36.7 |
| D2 | 21.94 | 21.9 | 34.70 | 34.7 |
| D3 | 28.47 | 28.5 | 28.17 | 28.2 |
| D4 | 32.94 | 32.9 | 23.70 | 23.7 |
| K3 | 46.17 | 46.2 | 10.47 | 10.5 |
| K1 | 48.14 | 48.1 | 8.50 | 8.5 |
| K2 | 54.67 | 54.7 | 1.97 | 2.0 |

The table is correctly sorted by grams saved. One part is missing from the brief's list: mec-005 (clevis pin, 0.03 g per side; its description says it was carried inside the rod before D-194). Including it gives 56.67 g, which rounds to 56.7. See non-blocking 4.

### URLs opened (not in R1's sampled table)
The S4 file cites only two URLs, and R1 checked both (its rows 1–2). I re-opened both pages and also opened four S1–S3 URLs whose claims S4 relies on.

| # | Used in S4 for | URL | Result | Finding |
|---|---|---|---|---|
| A | Eclipson: servo locked after the arm was extended; servos "too small"; ±45° | https://discuss.ardupilot.org/t/eclipson-e-vtol-3d-printable-dual-motor-tailsitter | PASS | Elevon deflection saturates in hover moves and wind. The builder reports a crash after an apparent servo lock with SERVO_RATE 70 and the arm extended 2 holes. A reviewer in the thread calls the servos too small, suggests a 30 g, 4 kg/cm heli servo, and says ±45° and 35–40% chord are needed. AUW 800 g. |
| B | Horn caveat: "patent written for built-up rib wings, not foam" | https://patents.google.com/patent/US7229046B2/en | PASS, with a wording issue | The horn "takes the place of an otherwise required structural rib", so it adds no weight. Opening height 0.76 in. The patent describes a wood/composite model with a tubular spar and mentions neither balsa ribs nor foam, so "built-up rib wings" is an inference. |
| C | "Forum claim that sealing gaps worked for years" | https://www.rcuniverse.com/forum/rc-pattern-flying-101/2796121-sealing-hinge-gaps.html | PASS | One poster seals every gap and has "never once had flutter". The thread names covering, Blenderm, packing tape, film and silicone; one poster's taut seal made the aileron feel like "cold molasses". No tests. It is a single-poster claim, as S4 says. |
| D | Conflict 1: "S2's own box-kite example uses two servos per wing" | https://discuss.ardupilot.org/t/box-kite-copter-tailsitter-build-instructions | **FAIL** | The parts list gives **2 × 9 g servos in total**; the author corrected an earlier "four". One wing's elevons are linked by bamboo rods to those the servos drive on the other wing, "to save weight". So the box kite is an example of one servo driving a pair of surfaces, not of two servos per wing. S4 inherits the error from S2 (`elevon-actuation.md` line 27). |
| E | ES08MD II mass and torque (re-check) | racedayquads (above) | PASS | 12 g; 1.6 kgf.cm at 4.8 V, 2.0 kgf.cm at 6.0 V; **operating voltage 4.8–6.0 V**; 23 × 11.5 × 24 mm |
| F | ES3054HV mass and torque (re-check) | getfpv (above) | PASS | 20.3 g; "3.4/4.7 kgf.cm" with no voltage given per value; **voltage 6.0–8.4 V** |

## Criteria (judgment items)

None of `standards/design-standards.yaml` covers flutter, servo torque margin, elevon travel or stops. I scored those items against `standards/agents.md#scouting` ("evidence that it worked, what it costs us…, and fit with our requirements") and proposed criteria in Non-blocking 8.

| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| agents.md#reviews: R1 blocking 1(a), the lead-drop evidence stated | PASS | Line 17 gives S3's Model Aviation sequence (linkage, mounts and full-span sealing failed; static balance cured) and Motion RC's "slop removal does not stop flutter". It weighs the one stiffened-rod cure and the sealing claim as single reports, and every D row points back to it. |
| agents.md#reviews: R1 blocking 1, every no-lead setup rated accordingly | PASS | D1–D4 and their table rows all say "claimed only, with contrary evidence". Line 17 adds that no source shows a no-lead 6.7 g elevon flutter-free at 17 m/s. |
| agents.md#reviews: R1 blocking 1(b), baseline rated on the damper | PASS | Setup 0 is rated "not found (damper)", and the lead is recorded as the best-supported part. The table shows both. |
| agents.md#reviews: R1 blocking 1(c), at least one setup keeps the lead | PASS | K1–K3 keep the lead, caps and damper and save 8.5, 2.0 and 10.5 g. |
| agents.md#how-this-is-enforced / #overrides: R1 blocking 2, the plan's record of the missing log | FAIL | The Overrides line gives the hook, the reason and the substitute, but the substitute ("lists every launch under Results") is empty. The line also names only the plan gate and the agent log, while the edit gate and the post-Bash write check did not run either. |
| agents.md#scouting: cost to us (mass) | PASS | The baseline and all seven setups match my recomputation to 0.1 g. The parts are listed, estimates are marked, and unknown masses (tape, tube, servo box) are named. |
| agents.md#scouting: fit, every setup works as elevons | PASS | Every setup keeps one servo per elevon. S2's one-servo-per-pair idea is excluded, because elevons move in opposite directions for roll. |
| agents.md#scouting: fit, the 12 g servo's torque and voltage for hover (D1, D2, K1, K3) | **FAIL** | The ES08MD II is rated 4.8–6.0 V and the ES3054HV 6.0–8.4 V (pages E, F), so they share only 6.0 V. S4 never says the swap works only on a servo rail at or below 6.0 V. Its "2.0 vs 4.7 kgf.cm" compares the 12 g servo at 6.0 V with an ES3054HV figure at an unstated, probably higher, voltage. Gaps notes that the voltage is unknown but draws no conclusion from it. |
| agents.md#scouting: fit, loss of the ±21° stops | PASS | Line 18 says the WNG-008 caps are the stops, so dropping the lead drops them. It gives the replacement (endpoint limits) as an estimate with no source, covers glitch and power-up risk, the extra load from more travel (Eclipson), and the gain in hover authority as untested. Gaps repeats it. A minor omission is in Non-blocking 5. |
| design-standards.yaml#static_margin | **FAIL** | No setup mentions CG. All the removed or swapped parts sit at x = 140–200 mm, aft of the CG (x = 20.5 mm), on a design that already fails at 16.8% MAC. My estimate (from `plane mass`, new parts at the old positions, NP fixed at 59 mm): D1 20.6%, D2 20.3%, D3 19.8%, D4 19.2%, K3 17.8%, K1 17.5%. Every setup moves further from 5–15%, so the "saved" grams may not be net. |
| requirements.cruise_speed_mps (17 m/s flutter) | PASS | S4 says no source gives a flutter speed at our scale and gives a stepped-speed test past 17 m/s for each no-lead setup. |
| agents.md#scouting: links opened, never invented | FAIL (non-blocking) | 5 of 6 checks support the file. Conflict 1 misstates the box-kite page (row D). The exclusion it supports still holds on the opposite-motion rule alone. |
| agents.md#fixing-subtract-before-adding | PASS | The D rows remove parts and the K rows modify them. The only additions (carbon tube, tape) are marked as unknown mass. |
| agents.md#scouting: "none found" stated rather than padded | PASS | Gaps lists the missing masses, the stop replacement, the hover hinge moment, the supply voltage, the flutter speed and the damper as not found. |

## Blocking issues

1. **The 12 g servo swap ignores voltage, and the torque comparison mixes voltages (D1, D2, K1, K3).** The ES08MD II is rated 4.8–6.0 V and the ES3054HV 6.0–8.4 V; they overlap only at 6.0 V. Fix in S4:
   - In each of the four rows' Fit or Main risk, say that the swap needs the servo rail at 6.0 V or lower. If concept A runs its HV servos above 6.0 V, this means a rail change; the rail voltage is not known.
   - State the torque as 2.0 kgf.cm (6.0 V) against 3.4/4.7 kgf.cm (voltage per value not stated), not "2.0 vs 4.7".
   - Add this to Gaps.
2. **The CG and static-margin effect is missing (design-standards.yaml#static_margin).** Every setup takes 6–36 g per side off the elevon area, aft of the CG. Concept A already fails static margin high (16.8%), and my estimate takes it to about 17.5–20.6%. Fix in S4:
   - Add one line to each setup's risk: the CG moves forward, and restoring it means moving the battery aft or adding aft mass, which is unknown and could eat into the saving.
   - Add "build as a variant and run `plane validate` (T3.static_margin)" to "What would settle it".
   - Mark the 17.5–20.6% figures as this reviewer's estimate, not a source.
3. **Process (agents.md#how-this-is-enforced, #overrides): the agent log is missing, and the plan's stand-in record is empty.** The log cannot be recovered. What can be fixed now, by the conductor in the plan file:
   - Fill in `## Results` with every launch: step, role, model, tier, and the S4 rework round.
   - Extend the Overrides line to say that the edit gate and the post-Bash write check also did not run. No hook therefore confirmed that S1–S4 wrote only under `knowledge/` and R1 only under `reviews/`.

## Non-blocking suggestions

1. **Box-kite conflict (row D):** restate conflict 1 using only the opposite-motion rule. The page has 2 × 9 g servos in total, with bamboo rods linking the other wing's surfaces. The conductor may also want S2 line 27 corrected; that file is outside this review.
2. **Patent wording (row B):** replace "written for built-up rib wings" with "a wood/composite model; no foam evidence". The page names no balsa ribs.
3. **Hinge mass:** S4 says the hinge is "inside the 6.7 g elevon", but the design lumps hinge tape into WNG-001 ("Wing core … + hinge tape (lumped)"). The sums don't change; reword.
4. **mec-005 clevis pin (0.03 g per side)** is missing from the conductor's brief. The baseline becomes 56.67 g, which rounds to 56.7, and the D1, D3, K2 and K3 savings rise by 0.03 g. This is a fix to the brief, not to S4.
5. **Stops:** the D rows' "Unknown:" lists should include "replacement hard stop (if wanted): mass unknown".
6. **Evidence rating:** the weakest-part rule rates Setup 0, D4 and K1–K3 as "not found" only because the damper sits beside the lead. The table shows both, which is honest. A "Lead kept?" column would make the split visible at a glance.
7. **Could it be simpler; can anything be removed?**
   - **Remove K2.** It saves 2.0 g (1.0 g if the horn stays) for medium work, and K3 dominates it unless the 12 g servo fails. A one-line note would do.
   - **Cut Gaps conflicts 3–5.** They restate S1–S3 disagreements that change no row; keep 1, 2 and 6.
   - **Shorten the stops bullet (line 18)** to about three sentences, and change "a reviewer suggested" to "the Eclipson thread's reviewer" so it isn't read as one of our reviewers.
   - **Merge the D test lines** in "What would settle it": D1–D4 share one stepped-speed test, so write it once and add one delta line per setup.
8. **Proposed criteria** for `standards/design-standards.yaml` (conductor, each needs a source): a servo torque margin over the hinge moment at maximum hover deflection; a minimum elevon travel and mechanical stop rule for tailsitters; servo voltage compatibility with the supply rail; and the flutter evidence required to drop a mass balance. Without these, R2 had to score fit items against agents.md#scouting.
9. **Validator environment:** install `rtree` and `mujoco` before any variant from this report is validated. T1 and T2.sim cannot run now.
10. **Benchmark mode:** the S4 brief calls this benchmark mode, but agents.md#scouting defines that mode as Haiku builders building each option as a design variant and running the same checks. No variants were built. Blocking 2 is the kind of result that variant builds would have caught; the conductor decides whether to do that step.
11. **Citations:** the two URLs carry no claim text, so `check-citations` can only WARN. Re-run the check after the files are committed; untracked files are invisible to it.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | FAIL | No `plans/agent-log.jsonl`; hooks did not load in a session started outside the repo. The plan's Results section, meant as the stand-in, is still empty. |
| Launches not in the plan table | `#planning` | N/A | Cannot be verified without a log. The plan table lists S1–S4, R1 and R2, and the S4 rework is recorded as the same unit (SendMessage), not a new launch. |
| Overrides record | `#overrides` | FAIL | The line has the hook, the reason and the substitute, but the substitute is not done, and it omits the edit gate and the post-Bash write check (Blocking 3). |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | No rows dated 2026-11-30 are needed. The only tracked change is a one-line anchor fix in `standards/review-scorecard.md` (`#declaring-agents-up-front` → `#planning`), outside the edit-gate directories and logged in the plan's Rework section. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | 0 FAIL, 5 WARN (no claim text). The CLI saw 0 citations because the files are untracked; run directly on the file. |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | Per the plan table, S1–S3 ran on Haiku (easy) and S4 on Sonnet (hard: a multi-mechanism synthesis). Not verifiable without the log. |
| Fresh reviewer per batch | `#reviews` | PASS | R2 is a fresh instance and read only R1's Blocking issues section and URL table. |
| Re-review checks previous blocking issues first | `#reviews` | PASS | R1 blocking 1 resolved (all four parts PASS). R1 blocking 2 is still open, partly fixable (Blocking 3). |

**Verdict: accept with fixes.** R1's research blocker is resolved. Before the conductor uses the ranking, S4 needs short text fixes for Blocking 1 (servo voltage and torque) and Blocking 2 (CG and static margin), and the conductor needs to fill in the plan's Results and Overrides record (Blocking 3). None of these requires a rework of the comparison.
