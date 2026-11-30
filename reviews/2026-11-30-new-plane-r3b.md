# Review: knowledge/approaches/winged-vtol-concept.md (S11 rework) @ e60f646

Batch: wave 1 rework of `plans/2026-11-30-new-plane.md` (S11 rework commit e60f646, after R3 `reviews/2026-11-30-new-plane-r3.md`). Reviewer: R3b, Opus, fresh instance (not R3).

## Automated (from `plane validate --tier all`)
| Tier | Result | Details |
|---|---|---|
| all | N/A | `plane` is not installed; run from source (`PYTHONPATH=core`, scratchpad venv): `plane: cannot load designs/concept-b: [Errno 2] No such file or directory`. No design exists yet; this batch is research only. |

`plane check-citations --base-ref de7e4f2` (run from source), exit 0:

```
| https://arxiv.org/pdf/2503.02158 |  | - | WARN (could not verify: no claim text to compare) |
| https://arxiv.org/pdf/1903.10623 |  | - | WARN (could not verify: no claim text to compare) |
| https://www.frontiersin.org/articles/10.3389/frobt.2022.1033715/full |  | - | WARN (could not verify: no claim text to compare) |
| https://hackaday.io/project/175286-minihawk-vtol |  | - | WARN (could not verify: no claim text to compare) |
| https://arxiv.org/pdf/1810.03196 |  | - | WARN (could not verify: no claim text to compare) |
| https://arxiv.org/html/2512.09343v2 |  | - | WARN (could not verify: no claim text to compare) |
| https://www.frontiersin.org/articles/10.3389/frobt.2022.1033715 | QUaRTM: ... | Frontiers \| QUaRTM: ... | PASS |
| https://hiperlab.berkeley.edu/wp-content/uploads/2022/09/Tang2022_Quartm.pdf | QUaRTM: ... | - | WARN (could not verify: non-HTML content (application/pdf)) |
```

8 URLs (the PMC URL R3 flagged is gone), 0 FAIL, 1 PASS, 7 WARN.

## Sources opened by R3b
Downloaded with curl into the session scratchpad and read with `pdftotext -layout`. 4 of 8 URLs (50 %).

| URL | Checked | Result |
|---|---|---|
| https://arxiv.org/pdf/2503.02158 (TRE) | Pivot takeoff "pitches up steadily off the ground by pivoting around its tail"; Fig. 6 defines Iyy' about the "tail pivot axis"; landing "pivots back to the ground in an inverse manner". CG 0.03 m, AC 0.0357 m from LE; wing 0.06 m centre at 0.16 m chord plus 2 x 0.22 m panels tapering 0.16 to 0.12 m (area 0.0712 m2, mean geometric chord 0.142 m, MAC 0.1435 m). No hover thrust or motor thrust figure found. | match. Scout's tail correction is right; R3's "belly" was wrong (the paper's only "belly" is ArduPilot's separate Thrust Vectored Belly Sitter project, cited as prior work). |
| https://arxiv.org/pdf/1810.03196 (Phoenix) | "Each motor ... capable of generating a maximum of 500 g of thrust"; vehicle "a mass of 650 g in total"; 21 cm span each side. | match. 1000 / 650 = 1.54. |
| https://hiperlab.berkeley.edu/wp-content/uploads/2022/09/Tang2022_Quartm.pdf (QUaRTM) | Table 1: total mass 850 g, maximum total thrust 18 N, per-prop 4.5 N, tilt 13 N, untilt 2.5 N. | match. 18 / (0.850 x 9.81 = 8.34) = 2.16, "about 2.2". |
| https://arxiv.org/pdf/1903.10623 (Rohr) | Actuators: main-propeller thrust vectoring, tail propeller, tail-propeller thrust-vector tilt for yaw, ailerons, elevator, rudder, wing tilt; 0.94 m, 1.9 kg. No thrust figure found in the text. | match |

## R3 blocking issues, re-checked first
| # | R3 issue | Status | Evidence |
|---|---|---|---|
| 1 | Static-margin column | FIXED | TRE now reads "about 4 % ... reflects where the authors put the CG, not a limit of the concept; CG is a design variable" (arithmetic checks: 0.0057 / 0.142 = 4.0 %). Rohr "unknown"; QuadPlane cut. No unsourced band claims left. |
| 2 | Cost-to-us mass on one basis; Rohr part count | FIXED | One basis stated at the top (tilt parts, hover-only motors/ESCs/props/arms, VTOL landing gear; excludes airframe, battery, autopilot, surfaces). Each candidate's mass line says what it includes. Rohr parts now list 3 motors, wing tilt, tail-prop tilt, aileron, elevator and rudder, matching the paper. |
| 3 | Hover T/W line per candidate | FIXED | TRE and Rohr "not given in what I read" (R3b found none either); MiniHawk "no thrust data ... unknown"; Phoenix 1.5 and QUaRTM 2.2 with the arithmetic shown, both correct against the sources. Gaps repeats which are missing. |
| 4 | Process miss (conductor launched non-builder-ready scout briefs) | LOGGED | Plan Results: "Process miss (R3 blocking 4), logged", with the lesson for later waves. |

R3 non-blocking items: QuadPlane cut to a Gaps line with author (done); QUaRTM block now points to `knowledge/sources/vtol-quartm-mueller.md` (done); PMC URL dropped (done); "HiPeRLab PDF not opened by me" Gaps line removed (done); TRE landing orientation line added, now correctly "about the tail".

## Criteria (judgment items)
| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| design-standards.yaml#static_margin | PASS | TRE figure framed as the authors' CG choice; every other candidate "unknown" or N/A, none guessed. |
| design-standards.yaml#hover_thrust_to_weight_min | PASS | Every candidate has a line; the two numbers given (1.5, 2.2) check against opened sources; the rest are "unknown". Phoenix at 1.54 is just above the 1.5 minimum, as flown at 650 g. |
| requirements.mtow_g (cost to us: VTOL-specific mass) | PASS | One stated basis, applied per candidate, all marked estimate. Caveat in suggestion 1 (shared motors upsized for hover are not counted). |
| requirements.mtow_g + requirements.stall_speed_max_mps (wing-loading arithmetic) | PASS | 0.5 x 1.2 x 13.08^2 x 0.75 = 77.0 N/m2; 14.42 / 77.0 = 0.187 m2; TRE 0.489 x 9.81 / 0.071 = 67.6 N/m2. Unchanged and correct. |
| design-standards.yaml#drop_height_m / #tip_angle_max_deg | PASS | "Drop test unknown" for all; TRE line correctly notes it lands by pivoting about the tail (paper), not a 0.3 m drop. |
| agents.md#scouting (3 or more approaches; brief 3-5 incl. QUaRTM) | PASS | 5 candidates incl. QUaRTM; lift-plus-cruise covered as a Gaps line. |
| agents.md#scouting (only opened links, no invented numbers) | PASS | Every number R3b checked in 4 sources is in the source or is shown arithmetic marked "my arithmetic". |
| agents.md#scouting (evidence ratings) | PASS | Ratings unchanged from R3's check (TRE, Rohr flown; QUaRTM flown wingless; MiniHawk, Phoenix partly flown); consistent with the sources R3b opened. |
| requirements.budget_usd | PASS | All money estimates labelled and under USD 2000. |

## Blocking issues
None.

## Non-blocking suggestions
1. **Basis caveat (one Gaps line, no new research):** the basis excludes motors that "also drive cruise", so TRE (40-80 g) and Phoenix (0-30 g) carry no cost for sizing their two motors to T/W 1.5 at 1470 g, while Rohr and MiniHawk are charged for their hover-only motor. Add one line saying shared-motor upsizing for hover is not counted, so the conductor does not read the column as favouring tailsitters by more than it does.
2. **Simplify:** MiniHawk hover T/W reads "estimate, no thrust data in the source; unknown". It is not an estimate; "unknown (no thrust data in the source)" says it once.
3. **Remove:** the "Static margin / drop test fit" comparison column is now "unknown" in 4 of 5 rows and repeats the Gaps first line. The brief asked for it, so keep it for this file, but later concept briefs could drop it until a source gives the numbers.
4. **Remove:** "Requirement arithmetic checked" at the top and the "Our 0.187 m2 minimum area is 20 % above" line in MiniHawk both restate the same number; fine to keep, nothing else could go without losing decision content.
5. Nothing else in the rework could be cut: QUaRTM is already a pointer plus cost/fit, QuadPlane is already one line.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | PASS | agent_done: scout haiku S10 x3, scout sonnet S11 x2, reviewer opus R3 x1, reviewer opus R3b x1. The S11 rework was a SendMessage to the same agent (subagent_stop for agent a07084aeacf6352d2 at 22:45:55 and again at 22:51:29), so it has no separate agent_done; matches the plan's "same unit, SendMessage". |
| Launches not in the plan table | `#planning` | PASS | R3b has a row (Reviewer, hard, Opus) and the log model is opus. |
| Conductor launches only builder-ready briefs directly | `#who-can-launch-whom`, `#builder-ready-bar` | PASS | R3's FAIL is logged in plan Results with a lesson; no new direct launch of a non-builder-ready brief in this rework (R3b brief names inputs, URL, output and pass check). |
| Escalation after two failures | `#core-rules` | PASS | No new failures. |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | No new rows since R3; the 2026-11-30 test fix was judged by R3. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | 0 FAIL, 1 PASS, 7 WARN (output above). |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | Sonnet did the S11 rework (hard synthesis row); Opus only reviews. |
| Fresh reviewer per batch | `#reviews` | PASS | R3b is a new instance; it read R3 only as its brief requires. |
| Reviewer writes only reviews/ | `#how-this-is-enforced` | PASS | The post-Bash hook logged two `bash_write_violation` lines (22:52:01) for `plans/agent-log.jsonl` during R3b's read-only grep commands in the scratchpad. The log diff is hook-appended lines only (R3b's own agent_done and subagent_stop events): the concurrent-write false positive R3 also hit. Not reverted, so the audit lines stay. AU1 may want the hook to ignore its own appends. |

**Verdict: accept.** R3 blocking issues 1-3 are fixed and 4 is logged; the hover T/W arithmetic (Phoenix 1.54, QUaRTM 2.16) and the TRE tail pivot hold against the opened papers. No new blocking issues; suggestion 1 is a one-line Gaps addition worth making before the conductor ranks concepts.
