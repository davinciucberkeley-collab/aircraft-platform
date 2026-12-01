# Plan: concept B follow-ups (2026-12-01)

Conductor: Opus (main session). Follows `standards/agents.md` v0.2 and `skills/agent-roles/SKILL.md`. Continues `plans/2026-11-30-new-plane.md` (read its Handoff).

## Request (user's words), task checklist
- [ ] "are you still working? if not do those next steps you listed"
  - Read as: the handoff's open items this session can do, plus the four follow-ups listed as needing approval (the user's "do those" is that approval). Bench tests are physical and cannot be done here; they stay open for the team.
  - [x] FEA on the PETG pivot blocks (B25): OpenCAE set up here (venv + calculix-ccx + gmsh/pytetwild + GL libs); pivot_block_r/l landing 0.41/0.44 MPa, thrust 0.29/0.32 MPa vs 12.6 MPa → 4 PASS (safety factor ≥ 28)
  - [x] Hook: exempt `plans/agent-log.jsonl` from the post-Bash write check (conductor; conductor-edits rows added first). Concurrent conductor writes to plan files can't be told apart from an agent's write, so they stay flagged; not exempted.
  - [x] `checks.py`: a tailsitter with a declared hover_pose still uses -x as up (B27)
  - [x] Schema: optional attachment `description` field (construction method) (B28, schema 0.5)
  - [x] agents.md: note that cloud harnesses may not grant subagents the Agent tool (so briefing mode), as seen on T10 (conductor; `standards/agents.md` Nesting section)
  - [x] Fresh final review (R6: accept)
  - [ ] Bench tests: **not doable here** (team; `designs/concept-b/test-list.md`)

## Failure modes
1. OpenCAE may not run on Linux (README documents Windows only), or need a GUI/Qt env, or CalculiX/Gmsh/fTetWild may be missing. → B25 installs from package managers only, stops and reports on the first blocker it can't clear in 2 tries; no rewrites of OpenCAE or platform code.
2. FEA might FAIL the 12.6 MPa allowable. → that is a real result; the fix goes subtract-first in a new unit, not a threshold change.
3. Platform changes (hook, checks.py, schema) break existing designs or tests. → each unit runs the full test suite and validates every design in `designs/`; results must match before/after except the intended change.
4. The checks.py change could hide a real modelling error. → the new rule applies only when `morphology.vtol_method == tailsitter`, and a test covers concept-b both with and without hover_pose.
5. Schema change without a version bump breaks the version rules. → add `description` as optional in a new schema 0.5, with the same "needs schema_version 0.5" check pattern as 0.2–0.4 (`checks.py` ~line 44); 0.1–0.4 files validate unchanged.
6. Hook edits: only the main session may edit `tools/agent_hooks.py` and `tests/` (with dated `plans/conductor-edits.md` rows, added BEFORE the edit). The conductor does the hook fix itself (small, test-backed), per agents.md.
7. Concurrent agents editing core/ and schema/ at once → B27 and B28 run one after the other, not in parallel.

## Open decisions and permissions
- None needed from the user to start (approval given). Network: OpenCAE source comes from public GitHub through the git proxy; CalculiX/Gmsh via apt/pip (package managers allowed). If a non-registry host is needed, B25 stops and the conductor makes one batched request.
- Pushing to `claude/admiring-hamilton-2g2xv0` only; no PRs (user, 2026-11-30).

## Order
Hook fix first (stops the false positives that blocked builders), then B25 (FEA, longest) in parallel with B27 (checks.py), then B28 (schema, after B27, same core/ area), then the agents.md note, then R6.

## Agent table

| Step | Role | Tier | Model | Input | Output | Pass criterion |
|---|---|---|---|---|---|---|
| B25 | Builder | hard | Sonnet | brief `plans/2026-12-01-concept-b-followups/briefs/B25.md`: clone OpenCAEModel, install CalculiX/Gmsh/fTetWild from package managers, `plane fea --setup`, `plane fea concept-b --all` | FEA results stored where `plane fea` writes them for concept-b; report | `plane validate designs/concept-b --tier all` shows T2.fea_strength PASS or FAIL (not SKIP), or a named blocker after 2 tries |
| B27 | Builder | hard | Sonnet | brief `.../briefs/B27.md`: `core/aircraft_platform/checks.py` hover-up rule + a test | edits to `core/aircraft_platform/checks.py`, new test in `tests/` | full pytest green; concept-b hover T/W identical with and without `flight.hover_pose: cruise`-style tilt-0 pose; every other design's validate counts unchanged |
| B28 | Builder | hard | Sonnet | brief `.../briefs/B28.md`: schema 0.5 optional attachment `description` | edits to `schema/plane.schema.json`, `checks.py` version check, test | full pytest green; all designs validate unchanged; a 0.5 file with `description` validates; a 0.4 file with it fails with the version message |
| R6 | Reviewer | hard | Opus | this plan's diff (hook, checks.py, schema, FEA results, agents.md note) | `reviews/2026-12-01-concept-b-followups-r6.md` | validators + pytest run and pasted; each change scored against named criteria; process section |
| AU2 | Auditor | easy | Haiku | this plan, agent log | report to conductor | run if the task passes 1 h |

Conductor-only (no agent; agents.md: only the main session edits `tools/agent_hooks.py`): hook exemption in `post_bash` for `plans/agent-log.jsonl` + a test in `tests/test_agent_hooks.py`, with dated conductor-edits rows first; the agents.md note (standards text).

## Cleanups (user, 2026-12-01: "do the cleanups R6 suggested")
- [x] One `_version_at_least` helper instead of the version lists in checks.py (B29): 8 conditions replaced, messages unchanged; pytest 276 passed; all 8 designs' validate counts and exit codes identical. Edge case: a file with no schema_version now counts as 0.1 for the version checks (before: 6 of the 7 checks already fired; only the v0.2 check didn't; corrected per R7). schema_version is required by the schema, so such a file already fails T0.schema; accepted.
- [x] README.md:8 schema version line (conductor, docs): now v0.5, lists the 0.4/0.5 additions
- [x] Merge the agents.md tactician note into the Nesting paragraph (conductor, standards text)

| Step | Role | Tier | Model | Input | Output | Pass criterion |
|---|---|---|---|---|---|---|
| B29 | Builder | easy | Haiku | brief `plans/2026-12-01-concept-b-followups/briefs/B29.md` | edit to `core/aircraft_platform/checks.py` | pytest green; no version tuples left; every design's validate counts unchanged |
| R7 | Reviewer | hard | Opus | cleanup diff | `reviews/2026-12-01-concept-b-cleanups-r7.md` | pytest + validate pasted; no behaviour change; scorecard |

- R7 (opus): **accept with fixes** (`reviews/2026-12-01-concept-b-cleanups-r7.md`). pytest 276; all designs' counts and accepted flags identical. Blocking: B29's helper crashed with ValueError on a non-numeric schema_version ("v0.5", null) where before it gave a T0.schema FAIL → sent back to B29 (same unit). Non-blocking, done by the conductor: hook gap (rewrite the log, commit it, restore the working copy) closed by never exempting the log when the command committed it (+ test, fails on old code; hook tests 60 passed); agents.md "for the same reason" claim about the 2026-11-11 tactician removed (unsupported; restored the original wording); plan note on the edge case corrected; conductor-edits row added describing the current hook rule. Not done: README version list → pointer to the schema (optional).

- B29 rework (haiku): **pass.** Malformed schema_version → T0 FAILs, no exception; new test fails on old code; pytest 277 passed; all designs' counts identical. R7 blocking item closed. Cleanups complete; continued in `plans/2026-12-01-overnight.md`.

## Overrides
- None.

## Results
- Hook fix (conductor): `tools/agent_hooks.py` post_bash drops `plans/agent-log.jsonl` from violations; 2 new tests in `tests/test_agent_hooks.py` (log-only change silent; real write alongside the log still flagged). New test fails on the old code, passes on the new; suite 58 passed.
- Tactician Agent tool: `.claude/agents/tactician.md` already lists Agent; this cloud harness didn't grant it to the subagent. So the fix is the agents.md note, not a config change.
- B25, B27: briefs written, launched in parallel.
- B25 (sonnet): **pass.** T2.fea_strength SKIP → 4 PASS. Validate 105 PASS / 32 SKIP / 0 FAIL (remaining SKIPs: joint_load ×16 + sim_drop_loads ×16 for the test-list joints). Results in `designs/concept-b/fea/`. One snag fixed (gmsh needed libGLU). `plane validate` still exits 1 on those SKIPs.
- B27 (sonnet): **pass.** `_hover_up` returns -x for any tailsitter (3+/4- lines); new `tests/test_hover_up_tailsitter.py` (fails on old code, passes on new); full suite 272 passed; every design's validate counts unchanged (concept-b differs only by B25's FEA). Conductor re-ran the new test: 2 passed.
- B28: launched.
- B28 (sonnet): **pass.** Schema 0.5: optional `attachment.description`; T0.version FAIL if used below 0.5; 0.3/0.4 feature checks accept 0.5. New `tests/test_attachment_description.py` (3 tests, fail before / pass after). Full suite 275 passed; all 8 designs' validate counts identical before/after. Conductor checked the viewer: no hard-coded schema versions.
- R6: launched on the batch.
- R6 (opus): **accept**, no blocking issues (`reviews/2026-12-01-concept-b-followups-r6.md`). pytest 275 passed; check-citations exit 0; concept-b 105 PASS / 32 SKIP / 0 FAIL. B27 is correct for every tailsitter in designs/; B28 follows the version pattern; B25 loads match (thrust 17.71 N, landing 33.05 N from the drop peak, conservative); conductor-edits rows were in the same commits as their files. Non-blocking: (a) the agent-log exemption let a builder rewrite or truncate the log unflagged → **fixed by the conductor**: exempt only a pure append (pre-snapshot size + hash of the log; post checks the prefix), new test `test_bash_post_flags_agent_log_rewrite`, hook tests 59 passed; (b) one `_version_at_least` helper instead of six version lists (not done; candidate unit); (c) README.md:8 still says schema v0.3 (stale before this run; not done); (d) merge the agents.md note into the Nesting paragraph (not done).
- What still blocks concept-b `plane validate` exit 0: only the 32 SKIPs (joint_load + sim_drop_loads) for the 16 joints in `designs/concept-b/test-list.md`, which need bench-tested ratings from the team.

## Cost check
| Role | Model | Runs | Steps |
|---|---|---|---|
| Builder | Sonnet | 3 | B25, B27, B28 (hard rows: toolchain setup, validator logic, schema) |
| Reviewer | Opus | 1 | R6 |
- No launch outside the table; no escalations; AU2 not needed (run under 1 h). No Opus/Sonnet builder-ready work: B25/B27/B28 were declared hard (platform code, schema, unknown toolchain).
- Conductor did the hook change and its tests itself (agents.md: only the main session edits tools/agent_hooks.py), with conductor-edits rows dated today before the edits.
