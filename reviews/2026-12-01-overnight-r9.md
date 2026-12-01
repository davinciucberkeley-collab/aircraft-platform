# Review: overnight batch 2 S14, B33, B35, B36, B34 (designs/concept-b, core FEA hash) @ 5852f22 (HEAD 3d95885, agent log only after 5852f22)

Scope: `git diff 61896e2..HEAD -- designs/concept-b core tests knowledge/approaches/concept-b-part-masses.md` on `claude/admiring-hamilton-2g2xv0`. Briefs: `plans/2026-12-01-overnight/briefs/{S14,B33,B34,B35,B36}.md`. Plan Results from "R8 (opus)" on (`plans/2026-12-01-overnight.md`). Previous scorecard: `reviews/2026-12-01-overnight-r8.md`. It had no blocking issues, so the first section below checks its non-blocking findings.

## R8 findings: were they addressed?
| R8 item | Status |
|---|---|
| NB1 FEA hash keyed to raw file bytes | Done by B36 (see the criteria below) |
| NB2 tilt-servo parent vs description | Done by B35. The decision changed to "glued into the wing", so the description now matches `parent: wing`. |
| NB3 `method: clamp` on the six tape mounts | Done by B35. All six are `method: tape`, and T1.attachment says "tape joint OK". |
| NB4 "A 1470 g" wording | README fixed. **plane.yaml line 1 still reads "flying wing, 1470 g"**. R8 named the header too, but B34's scope was the README only. |
| NB5 battery box missing from placeholders | Done. It is in the README Placeholders "Battery" line. |
| NB6 shorten the placeholder section | Done (about 60 lines down to a 12-line grouped summary plus the grep command) |
| NB7 hook false positive | Still happens. My read-only pytest/validate run was flagged for `plans/agent-log.jsonl`, which the hooks themselves appended (subagent_stop at 06:52:17 and the violation record). I reverted nothing. |

## Automated (from `plane validate --tier all`)

`plane validate designs/concept-b --tier all`: exit 1 (`accepted: false`). JSON counts: 137 checks, 105 PASS / 32 SKIP / 0 FAIL.

| Tier | Result | Details |
|---|---|---|
| 0 Schema | PASS | "matches schema v0.5" |
| 1 Geometry | PASS | 55 PASS. T1.interference "no clipping between unattached parts" (the FC turned 90 deg now clears the spar). T1.attachment: "fc-mount: tape joint OK", "tilt-servo-r/l: glued joint OK", esc-r/l tape OK |
| 2 Physics | SKIP | 19 PASS, 32 SKIP (T2.joint_load x16, T2.sim_drop_loads x16, placeholder ratings). fc-mount 1.2 N and peak 5.1 N <= 15 N. esc-r/l 2.1 N and peak 8.8 N <= 12.5 N. hover_moment 0.00 N*m. FEA 4 PASS: SF 29.85 / 42.88 (r), 27.34 / 39.22 (l) |
| 3 Aero | PASS | mass 1246 g vs MTOW 1470 g; stall 11.1 m/s; static margin 8.7% MAC (NP 70, CG 50); lateral CG 0.0%; hover T/W 2.18 |
| 4 Manufacturing | PASS | 23 parts; pivot blocks fit jacobs-fdm-fortus; fins fit jacobs-laser |
| 5 Standards | PASS | Part 107 mass 1246 g vs 24947 g; registration (informational) |

`plane baseline check --all`: exit 0. concept-b "Known results: 32 (FAIL 0, SKIP 32). Unchanged: 32. Regressions: 0. Improvements: 0." c0-lift-cruise, concept-a and tiltwing-cakir: Regressions 0. example-tailsitter-wing: "Accepted. No baseline needed."

`python -m pytest -q`: **281 passed**, 57 warnings (trimesh divide-by-zero), 156 s, exit 0.

`plane check-citations`: "No citations added relative to HEAD.", exit 0.

## Criteria (judgment items)
| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| requirements.mtow_g (S14/B33: Kakute H7 Wing 28 g, 45 x 30 x 13.5 mm) | PASS | I fetched https://ardupilot.org/plane/docs/common-kakuteh7wing.html with curl. Its Specifications say "45mm x 30mm x 13.5mm" and "28g (with USB Extender Board)", which match plane.yaml and S14. It is an STM32H743 board with 14 PWM outputs (6 needed) and 2S-8S input. |
| requirements.mtow_g (S14/B33: Cobra 40 A ESC 48.4 g) | PASS | I fetched https://www.cobramotorsusa.com/esc-40amp.html with curl. It says "Weight (Without Connectors) 48.4 grams", 40 A continuous, 50 A for 15 s, 2 to 6 LiPo cells. Mass and part are correct. **The same table also gives "ESC Size (Inc. Caps, in mm) 64 x 26 x 13".** S14 did not record it, so B33 (correctly, per its brief) kept 45 x 25 x 8 labelled "box size placeholder - not from source". README says "Replace by measuring the Cobra 40 A". See Non-blocking 1. |
| schema/plane.schema.json (B33: FC turned 90 deg) | PASS | The fix modifies rather than adds. Box [30, 45, 13.5] at x = 130 spans x 115-145, 5 mm clear of the spar (x 100-110), and T1.interference passes. Connector access is unaffected: the page says "USB-C port and boot button on separate dongle", so USB does not depend on board orientation. Thickness: the model wing is a slab 220 x 0.15 = 33 mm (geometry.py `h = c * tr / 2`). A 15% symmetric 4-digit section at x/c 0.52-0.66 is about 28-22 mm thick, so the 13.5 mm board fits with margin even on a real airfoil. The plane.yaml wing comment "thickness_ratio 0.15 (-> 25.5 mm)" is stale: it is from the old 170 mm chord. It predates this batch (Non-blocking 4). |
| design-standards.yaml#landing_load_factor (B33: fc-mount rating 15 N) | PASS | 5 N/cm x 30 mm shorter in-plane side = 15 N. The comment and `rated_load_n` agree. |
| schema/plane.schema.json (B33: fc-mount description agrees with the modelled joint) | **FAIL** | The description still says "rated from adhesion to PS 5 N/cm x **36** mm pad", but the comment and rating are 30 mm / 15 N. B33 updated the comment and rating but not the B31 description, so the two disagree again (the class of mismatch that R8 NB2 said not to leave). |
| User decision D4 (plans/2026-11-30-new-plane.md:10), checked against schema/plane.schema.json part_number | PASS | Kakute H7 Wing (H743) is a different board from concept A's "Kakute F405 Wing Mini" (designs/concept-a/plane.yaml:50). Cobra 40 A is not EMAX ES3054HV. |
| schema/plane.schema.json (B35: `tape` / `glued` methods) | PASS | Both values are in the schema enum. T0 passes, and T1.attachment reports "tape joint OK" / "glued joint OK". (check_id, status) counts are unchanged (105/32/0), and no T4 row changed. |
| schema/plane.schema.json (B35: tilt-servo decision vs S12 section (a)) | PASS | S12 A1 (knowledge/approaches/tiltrotor-tailsitter-mechanism.md:16-22) is "one servo per motor, ball-link pushrod", "one ball link plus quick link from servo arm". A3 (:32) has a servo holder "glued into wing/boom". Both support a fixed airframe servo with a pushrod, and the glued foam pocket is our choice within that. The decision is recorded in plan Results ("supersedes the 2026-11-30 table entry"). The model, description and test-list rows (pull-out of an epoxied servo, pass targets 3.5 N kept) agree. The tilt servo (24 mm tall at x 38.5-61.5) fits a 33 mm section. The old table row plans/2026-11-30-new-plane.md:182 still reads "servo screwed to the printed block" with no pointer (Non-blocking 5). |
| design-standards.yaml#fea_allowable_printed_petg_mpa (B36: what the new hash covers) | PASS | It strips only `description`, `name`, `authors`, `lineage`, `notes`. Walking the schema for these property names finds only top-level, `materials.*.notes`, and `component/cavity/attachment.description`. All are free text. The FEA runner reads none of them: its case/load `name`s are generated internally (fea.py:287-296), and `design.data` is a plain `yaml.safe_load` (design.py:119), so the dump is deterministic. Everything else is kept, which includes inputs the runner does not use (requirements, other parts' manufacturing). That only means some edits mark results stale when they need not, which is the safe direction. Meshes, standards and runner bytes are hashed as before (`_hash_rest`). |
| design-standards.yaml#fea_allowable_printed_petg_mpa (B36: legacy hash accepted) | PASS | `legacy_part_hash` is the old raw-bytes hash, unchanged. A legacy record counts as current only when the file is byte-identical to when it was written, which is exactly the old rule, so it can never accept a stale result. New records use `part_hash`. One `is_current` helper is used at all three call sites (fea.py:435, mcp_server.py:209, studio.py:222). After a record's first text edit, the next `plane fea` writes a new-style hash. |
| design-standards.yaml#fea_allowable_printed_petg_mpa (B36: changed existing test) | PASS | The test is updated, not weakened. The old assert "a comment edit makes the result stale" is now wrong by design. The test still checks the stale path through `tier2_fea` (SKIP "out of date") with a real input change (`mass_g: 8` → 9; concept-a:42 has that line, so the replace is not a no-op). The new tests cover comment-only edits (current), mass and position edits (stale), and legacy current-until-edit. Small gap: the brief asked for an *attachment* description edit, but the test edits the top-level and a component description. The strip is recursive, so this is equivalent in practice (Non-blocking 6). |
| requirements.mtow_g (B34 README vs plane.yaml and validate) | PASS | Matches my run: 105/32/0, 1246 g, T/W 2.18, stall 11.1 m/s, SM 8.7%, hover moment 0.00, drop/joint 6 PASS + 16 SKIP, FEA SF 27.34-42.88, accepted false. "1470 g" appears only as the MTOW. Spot checks of placeholder values against plane.yaml all match: elevon servo box 23x12x24, pivot block 30x24x30, motor r17.5 x 40, prop disc 10 mm, receiver/GPS/airspeed boxes, battery 100x40x22. All 10 relative links resolve. The one inaccuracy is inherited: "ESCs: box size ... Replace by measuring". The source gives 64 x 26 x 13 (Non-blocking 1). |

## Blocking issues
1. `designs/concept-b/plane.yaml` attachment `fc-mount` description: change "5 N/cm x 36 mm pad" to "5 N/cm x 30 mm pad". This is a text-only edit, but it still needs one FEA rerun. The stored concept-b records carry the legacy raw-bytes hash (written by B35 before B36), so any byte change makes them stale. Run `plane fea designs/concept-b --all` once to write new-style hashes, then validate and the baseline check. After that, text edits no longer stale FEA.

## Non-blocking suggestions
1. **ESC size is sourced.** The Cobra page S14 opened gives 64 x 26 x 13 mm (including caps). Add it to `knowledge/approaches/concept-b-part-masses.md` and set `esc_r/l` box to [64, 26, 13]. That makes the esc-r/l pad 26 mm, so 5 x 2.6 = 13 N (the current drop peak is 8.8 N). x 8-72 at y +-120 clears the airspeed sensor (y 95-105) and the battery (|y| <= 20). Then drop "box size placeholder" in plane.yaml and the README. Do it together with Blocking 1 in one Haiku unit, then run FEA, validate and the baseline check.
2. **Simplify: elevon-servo-r/l** are still `method: clamp` while described (and test-listed) as "servo epoxied into a foam pocket". The tilt servos are the same joint and are now `glued`. Change both to `glued` (and test-list.md lines 19-20) so one joint type has one method. No new parts.
3. **plane.yaml line 1** "flying wing, 1470 g": change it to "MTOW 1470 g" (R8 NB4, not done because B34 was README-only).
4. **Stale wing comment** (plane.yaml, wing block): "thickness_ratio 0.15 (-> 25.5 mm)" should read 33 mm at the 220 mm chord. It predates this batch.
5. **Superseded decision row.** Add "(superseded 2026-12-01: glued in wing, see plans/2026-12-01-overnight.md Results)" to plans/2026-11-30-new-plane.md:182, so the two tables don't disagree. Update the agent-table B35 pass criterion in the overnight plan the same way. It still says "parent = pivot block if it attaches without moving parts, else stop".
6. **B36 test.** Add one line that edits an attachment `description` in the file (the brief's case). Could B36 be simpler? It is already small (one strip function, one helper). The legacy hash could be removed once every stored `fea/*.json` has been rewritten with `part_hash`. Note that in the plan so it doesn't stay forever.
7. **README Key parts** duplicates masses that are in plane.yaml and will drift as parts get sourced. It could keep only the sourced/placeholder column and the source links. This is optional; it is short now.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | PASS | scout haiku S14 x1 (06:34:10); builder haiku B33 x1 logged (06:40:04; run 2 was a resume after the conductor's FC decision, recorded in Results), B35 x1 (06:42:31), B34 x1 (06:44:34); builder sonnet B36 x1 (06:44:13); reviewer opus R9 (06:52:04). All carry `plan: plans/2026-12-01-overnight.md`. |
| Launches not in the plan table | `#planning` | PASS | S14, B33, B35, B36, B34 and R9 all have rows, with tiers declared before launch. The B35 row's pass criterion was not updated when the conductor changed the tilt-servo decision (Non-blocking 5). The decision itself is logged in Results. |
| Order change (B34 in parallel with B36) | `#planning` | PASS | The plan's Order line says "B33 → B35 → B36 → B34 → R9, one at a time". B34 ran alongside B36, and Results records why ("README vs core, no shared files"). No harm: B34's numbers match my post-B36 run exactly. The Order line itself was not edited (the plan should be edited when it changes). Fold this into Non-blocking 5. |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | Rows 27-30 (fea.py, mcp_server.py, studio.py, test_fea.py) were committed in 2e411db at 06:44:26, before B36's commit 5852f22 at 06:52:02. Rows 13-15, 18-19 cover concept-b plane.yaml, README, test-list and fea/*.json (commit-only, dated today). The conductor wrote no design or core content. |
| Scouting before non-obvious fixes | `#scouting` | PASS | The tilt-servo decision cites S12 (a). The FC turn is a plain modify (no added part), and the hash change is internal platform code with no external precedent needed. |
| Subtract before adding | `#fixing-subtract-before-adding` | PASS | FC clash fixed by rotation (modify), and no part was added in the batch. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | "No citations added relative to HEAD", exit 0 |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | Sonnet only on B36, declared hard in the table before launch (core code, three call sites, back-compat). The brief met the builder-ready bar, so Haiku might have sufficed. This is noted, not scored as a miss, because the hard tier was declared up front. Opus only for R9. |

**Verdict: accept with fixes.** One small blocking fix: the fc-mount description should say 30 mm, then rerun FEA once (the stored records use the legacy hash). Non-blocking 1 (sourced ESC size) is worth doing in the same unit.
