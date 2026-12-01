# Review: concept-b follow-ups batch (`git diff 6710a79..HEAD`) @ 371e648

Reviewer: R6, Opus, fresh. Plan: `plans/2026-12-01-concept-b-followups.md`. Briefs B25, B27, B28 read.

## Automated

`python -m pytest -q`: **275 passed**, 57 warnings (trimesh RuntimeWarnings), 135 s.

`plane check-citations`: "No citations added relative to HEAD." exit 0.

`plane validate designs/<id> --tier all` (row results counted from the Result column):

| Design | exit | PASS | WARN | SKIP | FAIL | Accepted |
|---|---|---|---|---|---|---|
| c0-a1 | 1 | 240 | 0 | 1 | 19 | no |
| c0-a2 | 1 | 217 | 0 | 1 | 15 | no |
| c0-a3 | 1 | 260 | 0 | 1 | 16 | no |
| c0-lift-cruise | 1 | 216 | 0 | 1 | 16 | no |
| concept-a | 1 | 469 | 1 | 64 | 4 | no |
| **concept-b** | **1** | **105** | 0 | **32** | **0** | **no** |
| example-tailsitter-wing | 0 | 61 | 0 | 0 | 0 | yes |
| tiltwing-cakir | 1 | 90 | 1 | 0 | 37 | no |

The plan says every design other than concept-b validates the same as before. I did not re-run the old code, so I only checked concept-b's numbers against the plan: 105 / 32 / 0 matches what B25 reported.

### concept-b tier table
| Tier | Result | Details |
|---|---|---|
| 0 Schema | PASS | 1 PASS, matches schema v0.4 |
| 1 Geometry | PASS | 55 PASS |
| 2 Physics | SKIP | 19 PASS (hover_moment 0.00 N*m, sim_rest, sim_stable, T2.fea_strength x4 PASS); 32 SKIP = T2.joint_load x16 + T2.sim_drop_loads x16, "rating is a placeholder, not checked" |
| 3 Aero | PASS | 5 PASS (hover T/W 2.27) |
| 4 Manufacturing | PASS | 23 PASS |
| 5 Standards | PASS | 2 PASS |

T2.fea_strength rows: pivot_block_r landing 0.41 MPa (SF 31.05), thrust 0.29 MPa (SF 42.88); pivot_block_l landing 0.44 MPa (SF 28.41), thrust 0.32 MPa (SF 39.22). The allowable is 12.6 MPa (`design-standards.yaml#fea_allowable_printed_petg_mpa`).

## Criteria (judgment items)
| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| design-standards.yaml#fea_allowable_printed_petg_mpa (B25 plausibility) | PASS | I opened both `designs/concept-b/fea/*.json`. Load cases: **landing** = sim drop-test envelope for tilt-r/l, \|F\| = sqrt(30.285² + 13.239²) = 33.05 N = 22.0 N (`T2.sim_drop_loads` tilt-r, unfactored) x 1.5. That is about 4.8x the static 3 g x 1.5 load (6.9 N, `T2.joint_load` tilt-r), so it is conservative. **Thrust** = 17.714 N along -x = (13.34 N max thrust, i.e. 1360 g, minus 1.53 N subtree weight) x 1.5, which matches exactly. Support = block-r/l faces glued to the wing; load applied at the motor contact; equilibrium_ok true. Peak stress sits at the pivot point [-22, ±267.5, z], as expected. A 0.3-0.4 MPa peak is plausible for a solid 48.7 mm block (walls p5 24 mm) carrying about 33 N. Displacement 0.6 µm. The mesh is coarse (4 mm max, 3449 nodes), but a safety factor of at least 28 leaves room for any stress concentration it misses. |
| design-standards.yaml#ultimate_factor | PASS | Both FEA cases apply 1.5 once: sim drop peaks are unfactored (sim.py), and the record has `ultimate_factor: 1.5`. |
| design-standards.yaml#hover_thrust_to_weight_min (B27 `_hover_up`) | PASS | Up = -x is right for every tailsitter in designs/. concept-a motors are canted to [-0.956, ±0.165, ±0.241], so the projection correctly counts 95.6% of the thrust (T/W 2.72). example-tailsitter-wing and concept-b motors point along [-1, 0, 0]. None of the three declares a hover_pose, so no existing result changes. The one case where -x would be wrong is a hover_pose that turns the rotors to +z, i.e. a tiltrotor labelled as a tailsitter. That gives hover T/W of about 0 and a FAIL, which correctly flags the wrong label instead of hiding it. Tests: the concept-b test compares results with and without `hover_pose: cruise`, and the tiltwing test pins T/W 1.581. Both are meaningful. |
| schema/plane.schema.json (B28 version pattern) | PASS | The enum gains 0.5, and the description and field text follow the 0.2-0.4 style. T0.version now accepts 0.5 for every earlier feature. The 0.2 check (`== "0.1"`) needed no change. The only other version enumeration in core/ is the importer `importers/dbf.py:407`, which writes `"0.4"`. Its output (concept-a) has 0 of 121 attachments with `description` and still gets T0 PASS at v0.4, so it is fine. viewer/, mcp_server.py and export.py contain no schema version literals (grep). The 3 tests cover passing at 0.5, failing at 0.4 with the version message, and a 0.5 copy of concept-b using earlier features. |
| schema/plane.schema.json (hook-fix side effects, B-hook) | N/A | No standards/ criterion covers hook behaviour (see Process row and suggestion 1). |

## Blocking issues
None in this batch.

What still blocks concept-b from being accepted (`plane validate designs/concept-b` exits 1): only the 32 SKIPs. These are `T2.joint_load` and `T2.sim_drop_loads` for the 16 joints in `designs/concept-b/test-list.md`, all with `rating_basis: placeholder`. They clear when the bench tests produce measured ratings. Nothing else is FAIL or SKIP.

## Non-blocking suggestions
1. **Hook (could it be simpler or tighter):** the one-line filter is the simplest fix and removes about 10 false positives per run. The hole it opens: a builder can now rewrite or truncate `plans/agent-log.jsonl` through Bash without being flagged. For example, it could delete its own `bash_write_violation` lines or forge an `agent_done` model. The Edit/Write gate still blocks the file for builders, and a write to any other file in the same command is still flagged (the second test proves this). So no other write can be hidden behind the log, but the log's own integrity matters for Process review. The impact is limited because the conductor commits the log, so in git a deletion shows as a non-append diff. Cheap fix: in post_bash, exempt the log only if its pre-command content is a prefix of the new content (append-only), and flag otherwise. Forged appends would stay undetectable, which is acceptable. Both new tests are meaningful: the first fails on the old code (per the plan), and the second guards against over-exemption.
2. **B28 (simpler):** the six hand-kept version tuples, plus `!= "0.5"`, will all need editing again at 0.6. A single `_version_at_least(data, "0.4")` tuple comparison would remove that duplication. Standards: `agents.md#fixing-subtract-before-adding`.
3. **README.md:8** still says "schema v0.3", which was already stale and is now two versions behind. Update it to v0.5 or drop the version number.
4. **agents.md note (removable?):** it could be merged into the Nesting paragraph as one sentence. As written it is consistent with the briefing-mode paragraph, so this is optional.
5. **B25 JSONs:** they reference `.studio/...` project and report paths that are not committed, so readers of the repo cannot open them. Note in `designs/concept-b/README.md` that the reports regenerate with `plane fea`. For a later run, propose a mesh-convergence criterion under `standards/` (none exists), rather than judging mesh size ad hoc.
6. B27: nothing to remove. The change shrank the function by deleting the special case.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | PASS | builder sonnet B25, B27, B28 (x1 each); reviewer opus R6. All match the table (hard rows, Sonnet builders). AU2 not run: the run took about 36 min (01:52 to 02:28), under its 1 h trigger. |
| Launches not in the plan table | `#planning` | PASS | none |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | 8 rows dated 2026-12-01. tools/agent_hooks.py and tests/test_agent_hooks.py are conductor edits justified by the user's approval plus the plan's conductor-only line. The FEA JSONs, checks.py, schema and 2 test files are commit-only rows. Each row lands in the same commit as its file (7d1b06b, 3ba0940, cb90f8c, ffce10c), so none is added after its commit, unlike the 48e9ac8 miss last batch. Git cannot show the order within a commit, but the edit gate requires the row before a conductor Edit to tools/ or tests/. standards/agents.md is not protected and the plan assigned it to the conductor. |
| Hook false positives | `#how-this-is-enforced` | PASS | 3 `bash_write_violation` lines (builder) name only plans/*.md and conductor-edits.md, written by the conductor at the same time. The plan already says these stay flagged on purpose, and the briefs told builders to ignore them. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | no new citations; exit 0 |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | B27 (a core check every design depends on), B28 (schema change) and B25 (environment setup with unknown blockers) meet the `#roles` "hard" definition, so Sonnet is right for all three. |
| Tier declared per row | `#roles` | PASS | every row has easy/hard; hard rows name the higher model |

**Verdict: accept.** No blocking issues in the batch. concept-b itself is still not accepted: only the 16 bench-tested joint ratings (32 SKIPs) remain.
