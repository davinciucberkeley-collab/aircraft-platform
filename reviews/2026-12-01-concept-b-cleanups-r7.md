# Review: cleanups batch (B29 checks.py helper, README.md:8, standards/agents.md Nesting, hook hardening fe1a956) @ 7483f2c

Scope: `git diff fe1a956..HEAD -- core/aircraft_platform/checks.py README.md standards/agents.md` and `git show fe1a956 -- tools/agent_hooks.py tests/test_agent_hooks.py`. Brief: `plans/2026-12-01-concept-b-followups/briefs/B29.md`. Previous review: `reviews/2026-12-01-concept-b-followups-r6.md`. That review had no blocking issues; this batch addresses its non-blocking items 1–4.

## Automated (from `plane validate --tier all`)
`python -m pytest -q`: **276 passed**, 57 warnings (trimesh divide-by-zero), 145 s.

| Design | Exit | PASS / FAIL / SKIP rows | vs b29-before JSON ((check_id, status) counts, `accepted`) |
|---|---|---|---|
| c0-a1 | 1 | 59 / 201 / 0 | identical (260 results, accepted false) |
| c0-a2 | 1 | 59 / 174 / 0 | identical (233, false) |
| c0-a3 | 1 | 62 / 215 / 0 | identical (277, false) |
| c0-lift-cruise | 1 | 54 / 179 / 0 | identical (233, false) |
| concept-a | 1 | 109 / 287 / 142 | identical (538, false) |
| concept-b | 1 | 86 / 0 / 51 | identical (137, false; SKIPs are the known joint_load/sim_drop_loads) |
| example-tailsitter-wing | 0 | 61 / 0 / 0 | identical (61, true) |
| tiltwing-cakir | 1 | 3 / 125 / 0 | identical (128, false) |

(Row counts come from grepping the table output. The FAIL counts include tier-status columns, so they are larger than the check counts. The JSON comparison is authoritative.) There is no behaviour change on any committed design. `plane check-citations`: "No citations added relative to HEAD", exit 0.

Edge-case probes (a copy of concept-b in the scratchpad, `--tier 0`, schema_version changed):
| schema_version | before B29 (fce622c, tier0_schema) | after B29 |
|---|---|---|
| `"v0.5"` | T0.schema FAIL "not one of [...]" + T0.version FAIL | **ValueError traceback, no scorecard** |
| `null` | (same path as above) | **ValueError traceback** |
| `"0.5.1"`, `0.5` (float) | T0.schema FAIL | T0.schema FAIL (unchanged) |
| missing | T0.schema FAIL (required). Old v0.3/v0.4/v0.5 checks *fired* (`None not in (...)`, `None != "0.5"`); only the v0.2 check did not | T0.schema FAIL; all version checks treat the file as 0.1 |

## Criteria (judgment items)
| Criterion (link into standards/) | Result | Reason |
|---|---|---|
| schema/plane.schema.json (T0 reports schema violations as results) — B29 on valid files | PASS | Same results on all 8 designs. All 7 conditions map correctly: `== "0.1"` becomes `<0.2`; the lists become `<0.3` and `<0.4`; `!= "0.5"` becomes `<0.5`. Messages are unchanged. |
| schema/plane.schema.json — B29 on invalid schema_version | FAIL | When a design uses any version-gated feature, `int()` in `key()` raises on a non-numeric version (`"v0.5"`, `null`), so `plane validate` and MCP `validate_design` crash where they used to report T0.schema FAIL. Fix: catch ValueError in `key()`. |
| schema/plane.schema.json — missing schema_version (B29 flag) | PASS | Treating a missing version as 0.1 matches the T0.schema PASS message default and the schema's `required`, so such a file already fails T0. The plan note's wording "before: they didn't fire" is inaccurate: 6 of 7 checks fired before, and only the v0.2 check did not. |
| agents.md#how-this-is-enforced (post-Bash hook) — fe1a956 closes R6 hole 1 | PASS | `_log_only_appended` flags a rewrite, truncation or deletion, because the old bytes must be an exact prefix (sha256 of the first `size` bytes). A log that was missing before has size 0, so any new content counts as an append, which is correct. A deletion leaves `size > len(data)`, so it is flagged. `append_log` only opens in "a" mode and never rotates. Hooks never truncate, so a concurrent rewrite can only come from the main session; it would flag the running builder, which errs toward a false positive. An old state file without `"log"` is flagged, which is also conservative. |
| agents.md#how-this-is-enforced — remaining gap | PASS (non-blocking) | Commit-then-restore: if a command rewrites the log and commits it, then restores the working copy to old+appends, `_git_committed_between` puts the log in `changed`, but the prefix check reads only the working tree, so it is exempted. This needs a deliberate commit inside a builder's Bash call, and in git it shows as a non-append diff. Forged appends remain undetectable, which R6 accepted. |
| agents.md#how-this-is-enforced — new test meaningful | PASS | `test_bash_post_flags_agent_log_rewrite` replaces the log content between pre and post. The old unconditional filter would leave stdout empty, so `json.loads` would fail. The test therefore fails on the old code and passes now. The existing `..._ignores_agent_log_appended_by_hooks` test still covers the append path. |
| README.md:8 (no criterion; checked against schema/plane.schema.json `schema_version` enum and description) | PASS | The enum tops out at 0.5. The listed additions exist (articulation 0.2, cavities 0.3, point_mass, planform and rating_basis 0.4, description 0.5). The description says "0.1-0.4 files validate unchanged". The list omits kinematic_link and the hover/cruise poses; it is a summary, so this is acceptable. |
| agents.md#who-can-launch-whom (Nesting paragraph) | PASS (wording, non-blocking) | The merge loses no rule and stays consistent with Briefing mode. The new parenthetical says the 2026-11-11 tactician lacked a launch tool "for the same reason" (the harness). The record I opened does not show that: `plans/2026-11-18-agent-enforcement.md` and commit 1addd0e say "that setup is gone", which points to the agent definition, not the harness. |

## Blocking issues
1. **B29 crash on non-numeric schema_version** (schema/plane.schema.json, T0 must report rather than raise). Reproduction: set `schema_version: "v0.5"` in a copy of concept-b and run `plane validate --tier 0`; it raises `ValueError: invalid literal for int() with base 10: 'v0'`. Before B29 the same run gave T0.schema FAIL. Minimal fix in `_version_at_least.key`: `try: return tuple(int(x) for x in str(v).split(".")) except ValueError: return (0,)`. Then T0.schema reports the error and the gated checks fire, as they did before. Add one test with `schema_version: "v0.5"` plus a gated feature that asserts a T0.schema FAIL result and no exception. The brief's pass check ("no behaviour change", committed designs only) could not catch this, because every committed design has a valid version.

## Non-blocking suggestions
1. **Plan note (simpler/correct):** in the Cleanups section, change "before: they didn't fire" to "before: all but the v0.2 check fired". The conclusion ("accepted") stands.
2. **agents.md (removable):** drop the trailing parenthetical about 2026-11-11, or revert it to the old "that setup is gone". The cause given now is unsupported, and the paragraph reads complete without it.
3. **Hook (simpler/tighter):** no simpler correct form exists; storing size and hash is minimal. To close the commit-then-restore gap cheaply, also refuse the exemption when the log is in `_git_committed_between(...)`. Commits are the conductor's job, so a builder's command should never commit the log. Optional: add a truncate-to-empty test. Nothing to remove.
4. **B29 (simpler):** the helper removed 7 hand-kept literals, so the net change is a subtraction (agents.md#fixing-subtract-before-adding). Making the 7 `if` blocks table-driven would save more lines but would also churn the messages, so it is not worth doing now.
5. **README.md:8 (removable):** to stop it going stale at every bump, consider replacing the version/feature list with "see `schema_version` in schema/plane.schema.json". This is the third time this line has needed an update.
6. **conductor-edits.md row 16 (agents.md#overrides, "a real reason"):** the date and file rows satisfy the gate, but the reason describes the original unconditional exemption, not the fe1a956 pure-append tightening. Append one clause so the override log matches the code.

## Process
| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | PASS | builder haiku B29 x1 (line 114, 06:11:27); reviewer opus R7 x1 (line 118). Both match the Cleanups table: B29 easy/Haiku, R7 hard/Opus. |
| Launches not in the plan table | `#planning` | PASS | none. The table was committed in 499b76c (06:11:25), before the B29 launch (06:11:27). |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | Row 24 (checks.py, B29, commit only) is in the same commit as the file (63aed5e). The fe1a956 hook and test edits are covered by rows 16 and 17, dated 2026-12-01; their reason text is stale (suggestion 6). The conductor edited README.md and standards/agents.md directly (5e3c192); neither is a protected path, and the plan assigns both to the conductor. |
| Hook false positives | `#how-this-is-enforced` | PASS | One `bash_write_violation` (builder, 06:12:16) names only the plan file, which the conductor was writing at the time. The B29 brief told the builder to ignore these. |
| Uncommitted state | `#how-this-is-enforced` | PASS | The only dirty file is plans/agent-log.jsonl, with one hook-appended `subagent_stop` line. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | PASS | no citations added; exit 0 |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | B29 was builder-ready work and ran on Haiku. The conductor's own edits were docs or standards text and the hook, which only the conductor may edit. |

## Verdict
**Accept with fixes.** Fix blocking issue 1 (a ValueError guard plus one test). Everything else is accepted as is.
