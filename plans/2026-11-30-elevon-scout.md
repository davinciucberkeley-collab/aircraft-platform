# Plan: elevon mechanism scout (2026-11-30)

Conductor: Opus. Follows `standards/agents.md` v0.2. First real run of the v0.2 roles.

## Request (user's words)
- [x] "go ahead with the scout" — the first real run of the new setup: scouts benchmark mechanisms the way Douglas described (2026-11-18: "send out a sonnet tactician to find the top five best wing flap mechanisms and benchmark them").

## Problem
Concept A (`designs/concept-a`, 1470 g tailsitter flying wing, XPS foam wing, tape hinges) drives each 6.7 g elevon with a 20.5 g EMAX ES3054HV servo, arm, 1.2 mm Z-bend pushrod and horn. To stop flutter it added a 16.1 g lead balance strip (WNG-007, D-187 v2) and a 2.5 g silicone hinge damper (WNG-009/010) per elevon: 37.2 g of fixes on two 6.7 g surfaces. Question for the scouts: how do comparable builds hinge, drive and keep elevons flutter-free, and what does each option weigh?

## Failure modes
- Scouts return forum opinion with no evidence → template requires "evidence it worked" and "claimed only" when there is none.
- Scouts drift to full-size aircraft practice → briefs limit to RC/UAV builds under about 5 kg, or papers on small UAV control surfaces.
- Invented URLs or numbers → only opened pages; reviewer spot-checks; CI citation check.
- Overlap between scouts → disjoint topics (hinge / drive / flutter).

## Open decisions and permissions
- None needed from the user to run. Choosing a mechanism for concept A or the new plane is a later conductor decision, after the report.
- Web search and fetch for scouts. Writes only under `knowledge/approaches/` (scouts) and `reviews/` (reviewer).

## Order
Wave 1: S1–S3 in parallel. Wave 2: S4 compares them against concept A. Wave 3: R1 reviews the batch.

## Agent table

| Step | Role | Tier | Model | Input | Output | Pass criterion |
|---|---|---|---|---|---|---|
| S1 | Scout | easy | Haiku | brief `plans/2026-11-30-elevon-scout/briefs/S1.md` | `knowledge/approaches/elevon-hinges.md` | every template field filled; ≥3 approaches or "None found"; every URL opened |
| S2 | Scout | easy | Haiku | brief `.../briefs/S2.md` | `knowledge/approaches/elevon-actuation.md` | same |
| S3 | Scout | easy | Haiku | brief `.../briefs/S3.md` | `knowledge/approaches/elevon-flutter-without-mass-balance.md` | same |
| S4 | Scout | hard | Sonnet | S1–S3 outputs + concept A masses above | `knowledge/approaches/elevon-mechanism-comparison.md` | ranked table with grams per side vs concept A's 56.6 g (49.0 g + 7.6 g lens caps/stops, corrected after R1); no new claims without an opened source |
| R1 | Reviewer | hard | Opus | S1–S4 outputs | `reviews/2026-11-30-elevon-scout.md` | scorecard: 20% of URLs opened and checked; Process section from `plans/agent-log.jsonl` |
| R2 | Reviewer | hard | Opus | reworked S4 file + R1's blocking issues | `reviews/2026-11-30-elevon-scout-r2.md` | R1 blocking issues checked first; arithmetic against the 56.6 g baseline; no new blocking issues |

## Overrides
- Hooks: not overridden, but not running. This session started outside the repo, so none of the `.claude/settings.json` hooks loaded: the plan gate, the edit gate, the post-Bash write check and the agent log. `plans/agent-log.jsonl` was not written (the documented limit in `standards/agents.md#how-this-is-enforced`). The conductor lists every launch under Results instead.

## Rework (after R1)
- R1 blocking 1 → S4 fixes its own file (same unit, SendMessage): evidence for dropping lead stated as S3 found it, baseline rated on the damper, at least one setup that keeps the lead, lens caps added to the baseline.
- Conductor input error: the S4 brief's baseline left out WNG-008 lens caps + stop bosses (4 × 3.8 g; 7.6 g per side), which also form the ±21° elevon stops. Corrected in the brief.
- R1 blocking 2 → recorded under Overrides and Results; can't be fixed for this run.
- R1 non-blocking: scorecard anchor `#declaring-agents-up-front` → `#planning` fixed in `standards/review-scorecard.md`.
- R2: fresh reviewer re-checks R1's blocking issues first. Verdict: accept with fixes (12 g servo voltage, CG/static margin, process record). Text fixes sent back to S4 (same unit) and checked by the conductor: 6.0 V requirement on D1, D2, K1 and K3; savings marked gross with the static-margin estimates; box-kite count corrected; horn caveat reworded; K2 dropped. Process record completed below.
- Brief gap (R2): the S4 baseline part list omits mec-005 clevis pin, 0.03 g per side (baseline 56.67 g). Too small to change any row; noted here.

## Results

### Launches (conductor's record, since the agent log didn't run)
| Step | subagent_type | Model | Runs | Output |
|---|---|---|---|---|
| S1 | scout | haiku | 1 | knowledge/approaches/elevon-hinges.md |
| S2 | scout | haiku | 1 | knowledge/approaches/elevon-actuation.md |
| S3 | scout | haiku | 1 | knowledge/approaches/elevon-flutter-without-mass-balance.md |
| S4 | scout | sonnet (hard row) | 1 + 2 rework messages | knowledge/approaches/elevon-mechanism-comparison.md |
| R1 | reviewer | opus | 1 | reviews/2026-11-30-elevon-scout.md |
| R2 | reviewer | opus | 1 | reviews/2026-11-30-elevon-scout-r2.md |

### Cost check
3 Haiku, 1 Sonnet, 2 Opus agents. No Opus or Sonnet run did builder-ready work. The conductor wrote only the plan, briefs, plan corrections and one standards anchor fix.

### Process findings
- Hooks don't load in a session started outside the repo, so nothing enforced this run. Future runs should start Claude Code from the repo folder.
- Both reviews worked as intended. R1 caught the lead-evidence slant and the conductor's baseline error; R2 caught the servo voltage and the CG effect.
- Briefs lacked "queries to start from" (skills/research/SKILL.md). Add them next time.
- This was not full benchmark mode: no design variants were built or validated. That's the next step if a setup is chosen.

### What the conductor takes from it (no decision made yet)
- No source gives a measured flutter speed or hinge/linkage mass at our scale, and the best-documented case says lead balance was the only fix that worked. Dropping the lead isn't supported without our own test.
- Concept A's static margin is already 16.8% (limit 15%), and every candidate saving sits behind the CG, so mass saved there also moves the CG forward.
- The cheapest next step is a bench or ground test, not more research: weigh the real parts, and run a lead-off flutter check on one elevon at 17 m/s (car-top or a fast pass).
