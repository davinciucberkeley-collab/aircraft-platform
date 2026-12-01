# Review: overnight batch B31, B30, B32 (designs/concept-b) @ 5c14f7f (HEAD 96ad6c5; nothing under designs/concept-b changed after 5c14f7f)

Scope: `git diff 7439db9..HEAD -- designs/concept-b` (plane.yaml descriptions + schema 0.5, fea/pivot_block_{l,r}.json rerun, baseline.json, README.md). Briefs: `plans/2026-12-01-overnight/briefs/B30.md`, `B31.md`, `B32.md`. Plan: `plans/2026-12-01-overnight.md` (Results read first). This is the first review of this batch. The previous review (`reviews/2026-12-01-concept-b-cleanups-r7.md`) covered other files, so there are no carried-over blocking issues to recheck.

## Automated (from `plane validate --tier all`)

`plane validate designs/concept-b --tier all`: exit 1 (`accepted: false`). Counts from the JSON run: 105 PASS / 32 SKIP / 0 FAIL.

| Tier | Result | Details |
|---|---|---|
| 0 Schema | PASS | "matches schema v0.5" |
| 1 Geometry | PASS | watertight, connectivity (23 components), 24 attachments, motor_has_prop x2, interference, 4 articulations, 16 pose checks |
| 2 Physics | SKIP | T2.joint_load: 16 SKIP (placeholder ratings) + 6 PASS (esc-r/l 12.5 N, fc 18 N, receiver 7.5 N, gps 12.5 N, airspeed 5 N). T2.sim_drop_loads: 16 SKIP + 6 PASS. hover_moment PASS 0.00 N*m; sim_rest PASS (0.000 m/s, 0.0 deg); sim_stable PASS; T2.fea_strength 4 PASS (SF 31.05 / 42.88 / 28.41 / 39.22) |
| 3 Aero | PASS | mass 1196 g vs 1470 g; stall 10.9 m/s; static margin 8.6% MAC; lateral CG 0.0%; hover T/W 2.27 |
| 4 Manufacturing | PASS | 23 parts; pivot blocks fit jacobs-fdm-fortus; fins fit jacobs-laser |
| 5 Standards | PASS | Part 107 mass; registration (informational) |

`plane baseline check --all`: exit 0, **Result: pass**. concept-b: "Known results: 32 (FAIL 0, SKIP 32). Unchanged: 32. Regressions: 0. Improvements: 0." Every other design: Regressions 0. example-tailsitter-wing: "Accepted. No baseline needed."

`python -m pytest -q`: **278 passed**, 57 warnings (trimesh divide-by-zero), 156 s, exit 0.

`plane check-citations`: "No citations added relative to HEAD.", exit 0.

## Criteria (judgment items)
| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| schema/plane.schema.json (B31: 0.4 -> 0.5) | PASS | `$defs.attachment.description` is "v0.5. Free text ... Not used by any check". T0 PASS at v0.5. The parsed data differs from 7439db9 only in the descriptions and the version, and validate counts are unchanged (plan Results, B31 run 2). This is the intended use of 0.5. |
| schema/plane.schema.json (B31: each description matches the plan's "joint construction methods" table, plans/2026-11-30-new-plane.md:172-184) | PASS | 24/24 entries checked. Electronics mounts say tesa 4952, not "VHB-class": this follows the later S13/B24 decision (plan :186, :196), which is correct. Each tape description restates its rating comment (5 N/cm x 25/36/15/25/10 mm). |
| schema/plane.schema.json (B31: description agrees with the modelled joint) | PASS | Every description matches the decision table. Two mismatches with the model were there before this batch, and the descriptions only make them visible (see Non-blocking 2-3): tilt-servo-r/l say "into printed PETG" but `parent: wing`; the six tape mounts say tape but `method: clamp` (the schema enum has `tape`). |
| design-standards.yaml#fea_allowable_printed_petg_mpa (B31: FEA rerun after a text-only edit) | PASS | This was the right fix inside the rules. `fea.part_hash` (core/aircraft_platform/fea.py:157-166) hashes the raw bytes of plane.yaml, so any comment or description edit marks the results stale. The rerun reproduced the same SFs, and only `hash`/`generated` changed in fea/*.json. This is a platform smell (Non-blocking 1). |
| design-standards.yaml#landing_load_factor (B30: 32 SKIPs recorded as the baseline) | PASS | The baseline is legitimate, not hiding work. It holds exactly T2.joint_load x16 + T2.sim_drop_loads x16, one pair per placeholder joint, and every joint is a row in test-list.md with a pass target. It contains no FAIL. `accepted` stays false, and validate still exits 1. Any new FAIL/SKIP or changed key is a regression. It follows the same pattern as concept-a (64 SKIP + 4 FAIL known) and tiltwing-cakir (37 FAIL known), and CLI-written (key format matches the others). |
| requirements.mtow_g (B32 README status vs validate) | PASS | The status table matches my run: 105/32/0, 1196 g, T/W 2.27, 10.9 m/s, 8.6%, drop 6 PASS/16 SKIP, FEA 4 PASS SF 28.41-42.88, accepted false. A sum of the 23 `mass_g` values gives 1196 g. One error: "What it is" opens "A 1470 g ... flying wing". 1470 g is the MTOW, not the mass (Non-blocking 4). |
| schema/plane.schema.json (B32 placeholder list, spot check of 10 rows vs plane.yaml lines) | PASS | 10/10 match. xps density (:44), carbon tube diameter/density (:46), wing thickness_ratio 0.15 (:53), wing_spar x = 105 (:66), elevon chord/span/t 0.2 (:75), elevon servo y = +-200 (:97), prop disc thickness (:149), tilt servo model (:173), receiver box (:214), fin 110 x 240 (:237). The battery box 100 x 40 x 22 is "sized for" with "no pack picked" (:195-196) but is missing from section 4, even though Open items (b) names it (Non-blocking 5). |
| schema/plane.schema.json (B32 key-parts sources) | PASS | The sourced rows are motors 141 g (S12c C5, :130) and elevon servos 12 g (ELV retailer listing, :95), and both match. Prop diameter (B20 brief, :149) is right. Tilt-servo class (S12a A1, :166) is right. The other masses are correctly marked placeholder. Links resolve (README links checked in plan Results; review files exist). |

## Blocking issues
None. No automated FAIL, and no criterion or process row FAILs.

## Non-blocking suggestions
1. **Platform (FEA staleness keyed to file text).** `part_hash` hashes the whole plane.yaml bytes, so any comment, description or unrelated-component edit forces `plane fea --all` (B31 run 1 hit this). Simpler alternative: hash a canonical dump of the inputs the runner actually uses (the part's component entry, its attachments/loads, mass/CG inputs), or at least `yaml.safe_load` minus `description`/comments. Propose it as a scout + builder unit. Until then, keep the plan's lesson ("any concept-b YAML edit needs an FEA rerun") in B33's brief, which already reruns FEA.
2. **tilt-servo-r/l parent vs description.** The description says "screwed ... into printed PETG" (plan table: "to the printed block"), but the attachment is `parent: wing` at x = 50 while the block is at x = -7. Either re-parent it to `pivot_block_*` (that changes geometry/checks, so it needs a builder and validate) or change the description to the modelled joint. Do not leave the two disagreeing.
3. **`method: clamp` on the six tape mounts.** The schema enum has `tape`, and the descriptions now say tape. Changing to `method: tape` would make the data say what the descriptions say, so the "tape" part of the descriptions could be removed. Check first whether T1.attachment treats `tape` differently; if it does, leave it.
4. **README "What it is".** Change "A 1470 g tilt-rotor ..." to state MTOW 1470 g, current mass 1196 g. The plane.yaml header line 1 has the same wording.
5. **README Placeholders.** Add `battery | geometry | box 100 x 40 x 22`. It is already in Open items (b). The Drop-test row could also state T2.sim_rest PASS (at rest, 0 deg). Reviews (c) omits r7, but r7 did not touch concept-b, so this is fine.
6. **Simplify/remove.** B31 removed a duplicated table, which is the right direction. The README placeholder section (about 60 lines) duplicates plane.yaml and will go stale after B33 changes masses. Consider replacing it with the grep command plus the grouped Open items (b) list, which carries the same information in about 15 lines. The repeated "rating placeholder" in 16 descriptions duplicates `rating_basis: placeholder` and could be dropped.
7. **Hook false positive.** My read-only validate/baseline/pytest calls were flagged for `knowledge/approaches/concept-b-part-masses.md`, `plans/2026-12-01-overnight.md`, `briefs/B33.md` and `plans/agent-log.jsonl`, which S14 and the conductor's commits (4bef961, 96ad6c5) wrote at the same time. The agent-log exemption (agent_hooks.py:599) does not apply when the log was committed during the command. Plan failure mode 4 covers plans/ files only, not knowledge/. I reverted nothing.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | PASS | builder haiku B31 (2 runs: one launch at 06:28:45, rework sent back), B30 x1 (06:30:57), B32 x1 (06:31:59); scout haiku S14 (06:34:10); reviewer opus R8 (06:34:10). All have `plan: plans/2026-12-01-overnight.md`. |
| Launches not in the plan table | `#planning` | PASS | none. B31/B30/B32/S14/R8 all have rows. B33 has its brief written but has not launched, and it is held for R8. AU2 not yet due (first check-in 07:09). |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | baseline.json row (line 26) is in the same commit as the file (ebe1d6a), which says "row added before the commit". plane.yaml (13), README (14), fea/*.json (18-19) commit-only rows already existed. The conductor wrote no designs/ content. |
| Brief errors logged | `#task-file` | PASS | B31 pass check 3 (did not allow for flow-style lines being rewritten) is logged in plan Results as a conductor brief error, with the verification done (parsed YAML identical apart from descriptions/version) and the FEA lesson carried into the B30/B32 order. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | "No citations added relative to HEAD", exit 0 |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | none. All three builders are Haiku on easy rows. Opus only for R8 (hard row). |

**Verdict: accept with fixes** (fixes are non-blocking: 2-5 above; 1 is a platform follow-up).
