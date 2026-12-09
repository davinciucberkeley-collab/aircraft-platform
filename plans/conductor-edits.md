# Conductor edits

The main session (conductor) may not edit core/, tests/, designs/, schema/ or .github/ directly. The edit gate in tools/agent_hooks.py allows such an edit only when this table has a row with today's date (UTC), the repo-relative file path and a non-empty Reason. Each row is evidence for review. Prefer handing the change to a builder.

| Date | File | Reason |
|---|---|---|
| 2026-11-23 | .claude/agents/scout.md | Agent standard v0.2: scouts now research how others solved a problem and record options in the approaches template |
| 2026-11-23 | .claude/agents/reviewer.md | Agent standard v0.2: a fresh reviewer for each batch, and each review asks what could be removed |
| 2026-11-23 | .claude/agents/tactician.md | Agent standard v0.2: fix briefs consider removing, modifying and consolidating before adding; two failed fixes stop |
| 2026-11-23 | .claude/agents/advisor.md | Agent standard v0.2 adds the advisor role as a read-only Opus agent definition for drifting work |
| 2026-11-23 | .claude/agents/auditor.md | Agent standard v0.2 adds the auditor role as a read-only Haiku agent that checks long runs for stalls |
| 2026-11-30 | tests/test_agent_hooks.py | test_post_agent_writes_log_line hard-coded the plan name 2026-11-18, so it failed on every other day and blocked CI; it now uses TODAY like the fixture |
| 2026-12-01 | designs/concept-b/plane.yaml | Commit only: the conductor commits and pushes builder-written content (B20, then B21 fixes) per the user's "just push to the branch"; the conductor writes none of it. The post-Bash check counts committed files as edits. |
| 2026-12-01 | designs/concept-b/README.md | Commit only, same reason as plane.yaml (B20 wrote it). |
| 2026-12-01 | designs/concept-b/test-list.md | Commit only: B22 wrote it; the conductor committed it (48e9ac8). Row added after the commit, so a process miss, logged in the plan. |
| 2026-12-01 | tools/agent_hooks.py | User-approved follow-up ("do those next steps you listed"): exempt plans/agent-log.jsonl from post_bash write violations; the hooks append it themselves during other agents' commands (about 10 false positives this run, one blocked B20). Plan: plans/2026-12-01-concept-b-followups.md. |
| 2026-12-01 | tests/test_agent_hooks.py | Test for the agent-log exemption above. |
| 2026-12-01 | designs/concept-b/fea/pivot_block_l.json | Commit only: written by `plane fea` (B25, plans/2026-12-01-concept-b-followups.md); row added before the commit. |
| 2026-12-01 | designs/concept-b/fea/pivot_block_r.json | Commit only: written by `plane fea` (B25, plans/2026-12-01-concept-b-followups.md); row added before the commit. |
| 2026-12-01 | core/aircraft_platform/checks.py | Commit only: B27 wrote it (tailsitter hover up = -x with or without hover_pose); row added before the commit. |
| 2026-12-01 | tests/test_hover_up_tailsitter.py | Commit only: B27's new test; row added before the commit. |
| 2026-12-01 | schema/plane.schema.json | Commit only: B28 wrote it (schema 0.5, optional attachment.description); row added before the commit. |
| 2026-12-01 | tests/test_attachment_description.py | Commit only: B28's new test; row added before the commit. |
| 2026-12-01 | core/aircraft_platform/checks.py | Commit only: B29 wrote it (_version_at_least helper, no behaviour change on valid files); row added before the commit. |
| 2026-12-01 | tools/agent_hooks.py | R6/R7 follow-up: the agent-log exemption now covers only a pure append that the command did not commit (supersedes the reason in this file's earlier row today); + 2 tests in tests/test_agent_hooks.py. |
| 2026-12-01 | designs/concept-b/baseline.json | Commit only: written by `plane baseline update` (B30, plans/2026-12-01-overnight.md); row added before the commit. |
| 2026-12-01 | core/aircraft_platform/fea.py | Commit only: B36 (plans/2026-12-01-overnight.md, R8 finding: FEA freshness ignores free text); row added before the commit. |
| 2026-12-01 | core/aircraft_platform/mcp_server.py | Commit only: B36 (plans/2026-12-01-overnight.md, R8 finding: FEA freshness ignores free text); row added before the commit. |
| 2026-12-01 | core/aircraft_platform/studio.py | Commit only: B36 (plans/2026-12-01-overnight.md, R8 finding: FEA freshness ignores free text); row added before the commit. |
| 2026-12-01 | tests/test_fea.py | Commit only: B36 (plans/2026-12-01-overnight.md, R8 finding: FEA freshness ignores free text); row added before the commit. |
| 2026-12-01 | tests/test_fea.py | Commit only: B38 adds a test (R9); row added before the commit. |
| 2026-12-01 | designs/concept-b/plane.yaml, README.md, test-list.md, fea/*.json | Record only (AU2): overnight commits of builder-written concept-b files by B31, B32, B33, B34, B35, B37 (plans/2026-12-01-overnight.md); the gate is satisfied by today's earlier per-path rows. |
| 2026-12-01 | core/aircraft_platform/cad.py | Commit only: B48 (plans/2026-12-01-concept-b-detailed.md, plane mesh command); row added before the commit. |
| 2026-12-01 | core/aircraft_platform/cli.py | Commit only: B48 (plans/2026-12-01-concept-b-detailed.md, plane mesh command); row added before the commit. |
| 2026-12-01 | tests/test_cad.py | Commit only: B48 (plans/2026-12-01-concept-b-detailed.md, plane mesh command); row added before the commit. |
| 2026-12-01 | README.md | Record (R14): B48 added the 'Detailed parts: plane mesh' section; committed in 3766d84 without its own row (README is not gated; row added for the record). |
| 2026-12-02 | designs/concept-b/cad/shapes.yaml | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_r.json | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_l.json | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/bearing_far_l.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/bearing_far_r.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/bearing_near_l.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/bearing_near_r.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/pivot_block_l.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/pivot_block_r.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/yoke_l.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/yoke_r.stl | Commit only: B49/B54 (plans/2026-12-01-concept-b-detailed.md), written by builders or by plane mesh/plane fea; row added before the commit. |
| 2026-12-02 | designs/concept-b/plane.yaml | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/README.md | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/test-list.md | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/baseline.json | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_r.json | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_l.json | Commit only: B49/B54; row added before the commit. |
| 2026-12-02 | designs/concept-b/plane.yaml, test-list.md | Commit only: B55 text fixes (R15); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/wing.stl | Commit only: B50 (MH 78 wing, written by plane mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/cad/shapes.yaml, plane.yaml, test-list.md, fea/*.json | Commit only: B50; row added before the commit. |
| 2026-12-02 | designs/concept-b (B56 wing cut fixes: shapes.yaml, plane.yaml comment, test-list.md, meshes/wing.stl, fea/) | Commit only: B56 (R16); row added before its commit. |
| 2026-12-02 | designs/concept-b/meshes/fin_r.stl, fin_l.stl (+ shapes.yaml, plane.yaml, test-list.md, fea/) | Commit only: B51 (laser-cut fins as meshes); row added before the commit. |
| 2026-12-02 | designs/concept-b (B52: shapes.yaml, plane.yaml, meshes/ for motors, servos, GPS; fea/, test-list.md, README.md) | Commit only: B52; row added before its commit. |
| 2026-12-02 | designs/concept-b/meshes/fin_r.stl | Commit only: B51 (fins). Per-file row added after commit aba94a1, where a combined row didn't match the gate (conductor process miss, logged in the plan). |
| 2026-12-02 | designs/concept-b/meshes/fin_l.stl | Commit only: B51 (fins). Per-file row added after commit aba94a1, where a combined row didn't match the gate (conductor process miss, logged in the plan). |
| 2026-12-02 | designs/concept-b/cad/shapes.yaml | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_l.json | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_r.json | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_l.json | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_r.json | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/plane.yaml | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/test-list.md | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/elevon_servo_l.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/elevon_servo_r.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/gps.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_l.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_r.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/tilt_servo_l.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/tilt_servo_r.stl | Commit only: B52 (bought-part shapes); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/elevon_servo_l.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/elevon_servo_r.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/gps.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_l.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_r.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/tilt_servo_l.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/meshes/tilt_servo_r.stl | Commit only: B52 (new mesh); row added before the commit. |
| 2026-12-02 | designs/concept-b/README.md | Commit only: B53 (detailed-design README); row added before its commit. |
| 2026-12-02 | designs/concept-b/cad/shapes.yaml | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/README.md | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/test-list.md | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_r.stl | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/meshes/motor_l.stl | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_r.json | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_l.json | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_r.json | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_l.json | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/baseline.json | Commit only: B57 (R17 fixes); row added before its commit. |
| 2026-12-02 | designs/concept-b/plane.yaml | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/README.md | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/test-list.md | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/baseline.json | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_r.json | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/yoke_l.json | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_r.json | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-02 | designs/concept-b/fea/pivot_block_l.json | Commit only: B58 (wing mass from S22 density); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/cad/shapes.yaml | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/fin_l.stl | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/fin_r.stl | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/wing.stl | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/plane.yaml | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/test-list.md | Commit only: B59 (plywood fins, spar tab); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/cad/shapes.yaml | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/fin_l.stl | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/fin_r.stl | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/wing.stl | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/plane.yaml | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | designs/concept-b/test-list.md | Commit only: B60 (R18 fixes: spar saddle, bench-test direction, texts); row added before its commit. |
| 2026-12-09 | standards/design-standards.yaml | Conductor: add structure.fea_convergence (D2, sources arXiv 2506.04028, 2309.05509, 2607.16447 via S23); builders may not edit standards (B61 stopped correctly; conductor brief error). |
| 2026-12-09 | core/aircraft_platform/cli.py | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | core/aircraft_platform/fea.py | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | tests/test_fea.py | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/ | Commit only: B61 (plane fea --convergence, yoke study); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_l.json | Commit only: B61 study output (CLI-written by B61). Row added after commit 8063adb: the earlier row named the untracked directory, not the files (hook flag, conductor process miss). |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_r.json | Commit only: B61 study output (CLI-written by B61). Row added after commit 8063adb: the earlier row named the untracked directory, not the files (hook flag, conductor process miss). |
| 2026-12-09 | designs/concept-a/fea/avn-001.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/avn-008.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-001.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ll.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-lr.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ul.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ur.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-006.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-007-l.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-007-r.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-008.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-003-l.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-003-r.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-005-l.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-005-r.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ll.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-lr.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ul.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ur.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-003-c.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-004-l.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-004-r.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-005-l.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-005-r.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-ll.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-lu.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-rl.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-ru.json | Commit only: B62 (concept-a FEA rerun after the standards hash change); row added before its commit. |
| 2026-12-09 | standards/design-standards.yaml | Conductor: correct structure.fea_convergence per R19 (D3): drop the ad-hoc two-mesh fallback, add NOT CONVERGED, effective ratio from node counts. |
| 2026-12-09 | core/aircraft_platform/cli.py | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | core/aircraft_platform/fea.py | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | core/aircraft_platform/opencae_runner.py | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/avn-001.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/avn-008.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-001.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ll.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-lr.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ul.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-003-ur.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-006.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-007-l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-007-r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/cge-008.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-003-l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-003-r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-005-l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/fin-005-r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ll.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-lr.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ul.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/ger-001-ur.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-003-c.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-004-l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-004-r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-005-l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-005-r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-ll.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-lu.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-rl.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-a/fea/wng-008-ru.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | tests/test_fea.py | Commit only: B64 (convergence maths per sources, fallback flag, FEA reruns); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/cad/shapes.yaml | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_l.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_r.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/yoke_l.stl | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/yoke_r.stl | Commit only: B65 (yoke pin through-bore); row added before its commit. |
| 2026-12-09 | designs/concept-b/README.md | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/cad/shapes.yaml | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_l.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/convergence/yoke_r.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_l.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/pivot_block_r.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_l.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/fea/yoke_r.json | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/yoke_l.stl | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
| 2026-12-09 | designs/concept-b/meshes/yoke_r.stl | Commit only: B66 (yoke bore end + fillets, A3); row added before its commit. |
