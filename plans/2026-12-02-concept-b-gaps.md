# Plan: close concept B's top design gaps (2026-12-02)

Conductor: Opus (main session). Follows `standards/agents.md` v0.2. Continues `plans/2026-12-01-concept-b-detailed.md` (read its Handoff and `reviews/2026-12-02-detailed-r17.md`).

## Request (user's words), task checklist
- [ ] "yes do both, first update the report then keep working" (after: "update your shared report page … or start on the fin-joint gap next?")
  - [x] Report page updated (same link, version 3).
  - [x] Fin-joint gap (R17 gap 1): B59 + B60 (R18 fixes)
  - [x] Mass basis (R17 gap 2): wing sourced (B58); fins 3 mm plywood per the user, density still a placeholder (B59)
  - [ ] Finer yoke FEA mesh / convergence (R17 gap 3): **reopened by R19** (fallback maths wrong; yoke_l fails under the sources' formula) → B63 (reproducible meshes) → B64 (maths, NOT CONVERGED) → B65 (pin bore through)

## Problem
- **Fin joint:** each laser-cut fin (also the landing foot) is glued/slot-tab into the wing trailing edge, where MH 78 foam is 1-6.6 mm thick; the drop test puts about 70 N peak on each fin joint (92-94 N target at MTOW), rating a placeholder; no fin slot is cut in the wing mesh (the fin overlaps the wing by 681 mm³).
- **Mass basis:** wing 233 g placeholder (no sourced XPS density); fins 20 g each for 174 cm³ with no named material.

## Failure modes
1. A stronger fin joint adds mass at the trailing edge → static margin drops (now 12.0 %). Check SM after every change; subtract/modify first.
2. Sourced densities may change total mass and CG noticeably (wing is the biggest part) → static margin and stall recomputed; if SM leaves 5-15 %, stop and decide.
3. Scouts on allowed hosts only (flitetest, rcgroups, hackaday, ardupilot, arxiv, mdpi, 3m, tesa, …); a needed host goes to "Needs the user", not a prompt.
4. Any geometry change stales FEA (whole-aircraft drop loads) → rerun `plane fea --all` every time.
5. Hook false flags: commit only when no agent is running; one conductor-edits row per file before each commit.

## Open decisions
- D1 (conductor, after S21/S22): fin joint approach and fin material; escalate to the user only if it changes the aircraft's layout or adds a part with a real cost/mass trade-off.

## Order
Wave 1: S21 and S22 in parallel → conductor decision → wave 2: B58 (wing fin slot + fin joint + material densities applied) → R18 review → later: FEA convergence unit.

## Agent table

| Step | Role | Tier | Model | Input | Output | Pass criterion |
|---|---|---|---|---|---|---|
| S21 | Scout | easy | Haiku | brief `plans/2026-12-02-concept-b-gaps/briefs/S21.md` | `knowledge/approaches/foam-wing-fin-foot-joints.md` | 3+ approaches for attaching fins/landing feet to foam flying wings or tailsitters so they survive landings, each with an opened source, evidence, mass/part cost; or none found |
| S22 | Scout | easy | Haiku | brief `.../briefs/S22.md` | `knowledge/approaches/foam-and-fin-material-densities.md` | sourced densities (kg/m³) for XPS foam boards used in RC wings, and for 2-4 laser-cut fin materials (plywood, coroplast, depron, acrylic, G10); every URL opened |
| B58 | Builder | easy | Haiku | brief `.../briefs/B58.md`: wing mass from S22 density | plane.yaml wing mass + comment, README; fea rerun | 0 FAIL; SM 5-15 % (stop if not); baseline check exit 0; mass cites S22 |
| B59 | Builder | hard | Sonnet | brief `.../briefs/B59.md`: 3 mm plywood fins, root tab to the spar | shapes.yaml (fin, wing slot), plane.yaml (fin joint, mass), test-list, README; mesh + fea | 0 FAIL; SM 5-15 %; FEA PASS; baseline check exit 0 |
| R18 | Reviewer | hard | Opus | wave diff | `reviews/2026-12-02-gaps-r18.md` | validators pasted; scorecard |
| B60 | Builder | easy | Haiku | brief `.../briefs/B60.md`: R18 fixes (spar saddle, bench-test direction, text) | shapes.yaml, plane.yaml, README, test-list; mesh + fea | 0 FAIL; FEA PASS; watertight; SM 5-15 %; baseline exit 0 |
| S23 | Scout | easy | Haiku | brief `.../briefs/S23.md` | `knowledge/approaches/fea-mesh-convergence.md` | 2+ convergence methods (refinement ratio, acceptance criterion, elements through thickness, singularity handling), each from an opened source; or none found |
| B61 | Builder | hard | Sonnet | brief `.../briefs/B61.md` (D2): `plane fea --convergence` (core/ + tests + standards entry) and the yoke convergence study | core/aircraft_platform/fea.py, cli, tests; study results in designs/concept-b/fea/ or a study file | tests pass; existing fea results unchanged at default; study meets the chosen criterion or reports it doesn't |
| B62 | Builder | easy | Haiku | rerun `plane fea designs/concept-a --all` (its 28 stored results hash the standards file, staled by the fea_convergence entry) | designs/concept-a/fea/*.json | same verdicts and SFs as before; baseline check --all exit 0 |
| R19 | Reviewer | hard | Opus | diff c5af43c..df0637c (B60, B61, B62, standards entry) | `reviews/2026-12-09-gaps-r19.md` | validators and tests pasted; scorecard; verdict on the convergence method and the yoke corner |
| B63 | Builder | hard | Sonnet (stopped: cause found, fix deferred, D4) | brief `.../briefs/B63.md`: FEA meshing reproducible (R19 high) | opencae_runner.py/fea.py fix + test; FEA reruns if meshes change | repeat runs identical; suite green; FEA all PASS; baseline exit 0 |
| B64 | Builder | hard | Sonnet | brief `.../briefs/B64.md`: convergence maths per sources, NOT CONVERGED verdict (R19 blocking) | fea.py, cli.py, tests, README; study rerun | suite green; study rerun; README honest; 0 FAIL; baseline exit 0 |
| B65 | Builder | hard | Sonnet | brief `.../briefs/B65.md`: yoke pin bore through (subtract first; fillets only by a later decision) | shapes.yaml; mesh, fea, convergence | 0 FAIL; FEA PASS; convergence result reported |
| A3 | Advisor | hard | Opus | B61-B65 results, R19, the study files: why the yoke peak won't converge and what to do instead (2 fixes failed: loop rule) | recommendation to the conductor | names the approach and the role to do it |
| B66 | Builder | easy | Haiku | brief `.../briefs/B66.md` (A3): hemispherical bore end + three R1.5 fillet prisms, exact profiles | shapes.yaml, README; mesh, fea, convergence | 0 FAIL; FEA PASS; peaks in local coordinates; baseline exit 0 |
| AU7 | Auditor | easy | Haiku | this plan, agent log | report to conductor | end of wave 2 |

## AU7 follow-ups (conductor)
- Subtract-first record for D1 (AU7 finding): removing or reshaping the trailing-edge foam can't help, because the foam there is only 1-6.6 mm thick and the fin carries ~73 N in the drop. A bigger glue pad on the same thin foam still loads the same thin skin. The chosen fix adds no new part: it modifies the fin outline (a forward tab) and subtracts a slot from the wing, so the load goes into the carbon spar.
- The AU7 'R18 missing' finding was a misread: R18 was still running at audit time. The visual request is recorded in the 2026-12-09 user line above (renders sent twice: before and after B59).
- AU7 commit timing: cfa16b2 was committed before B59 launched; the agent_done 8 s later is a hook timestamp artefact, not a concurrent agent. 6ad65e6 vs a subagent_stop 10 s later: same pattern; no agent had files open.

- R18 (opus): no blocking issues; validate 124/46/0, baseline exit 0. Medium: flat tab front touches the round spar on one line (fix: R5 saddle, slot from x 105); bench test pulled the wrong way (landing pushes the fin into the spar). Low: stale texts (foam density note, plywood material entry, fin rating comment, README pivot SF, test-list credit). All go to B60 (modify, no new parts).
- B60 attempt 1 (haiku): **stopped** on 2 FAIL, T1 interference spar/fin 3.2 mm³ each: the brief's polyline arc sat on r 5, so its chords cut the tube (conductor brief error, process miss). Amendment 1: arc at r 5.2 (glue line), 10° steps. Fix attempt 1 of 2 for this problem.
- B60 attempt 2 (haiku): **pass.** Saddle r 5.2 at 10° steps; validate 124/46/0, FEA all PASS (yoke SF 3.37 min), baseline exit 0 (conductor verified), meshes watertight, fins 58 g, total 1126 g, SM 8.0 %; bench test now push-into-spar + side load; R18 text fixes done.
- AU7 (haiku): see follow-ups above.

- Gap 3 (FEA convergence): `plane fea` has no mesh-size option (size is fixed in core/aircraft_platform/fea.py), so a study needs a platform change. Scout first (S23), then D2 picks the method and criterion, then B61. Subtract/modify check: no existing option to reuse; the change is a parameter on the existing command, not a new tool.

- S23 (haiku): attempt 1 blocked (used WebFetch, which can't resolve hosts here; the brief said curl). Retry on arxiv.org (the only reachable reference host; nafems, NASA, OSTI, Code_Aster, CalculiX docs, MIT OCW blocked, mdpi 403): 3 papers opened. Roache Fs = 1.25 (three meshes) / 3 (two meshes); a brake-disc peak von Mises study on 3 nested meshes, floor 5.25-6.40 %; no fixed % threshold and no elements-through-thickness guidance found.
- D2 (conductor): three meshes at r = 1.5 (method choice), GCI with Fs 1.25, two-mesh Fs 3 fallback when p isn't usable; verdict = SF still ≥ 1 after adding the error band to the finest peak (avoids inventing a % threshold). New standards entry `fea_convergence` with the arXiv sources. → B61.

- B61 attempt 1 (sonnet): code + 5 tests done (suite 294 passed); **stopped** correctly: the brief told a builder to edit standards/, which builders may not (conductor brief error, process miss). Conductor added `structure.fea_convergence` itself (conductor-edits row). Resumed B61 for the study.

- B61 attempt 2 (sonnet): **study done.** Sizes 4.0/2.67/1.78 mm; no case gave a usable p, so all used the two-mesh band (Fs 3). yoke_r landing SF 2.35 → banded 2.25, thrust 3.88 → 3.53; yoke_l landing 2.46 → 1.74, thrust 3.91 → 2.52. All PASS the D2 verdict, but yoke_l peak keeps rising with every refinement (not converged): the peak sits at the inner corner where the pin lug meets the yoke plate (x -22.4, y -267.5, z -6), a sharp re-entrant corner, which is a stress singularity. Default-mesh SF 3.4 overstated the margin by about 30 %. `--all` results unchanged; tests 294 passed (conductor re-ran after B61's last edit); validate 0 FAIL.
- Side effect: the FEA record hash includes the standards file, so the new entry staled concept-a's 28 stored results (baseline check exit 1, concept-a only) → B62 rerun. Follow-up for review: hash only the standards keys FEA uses, so unrelated standards entries don't stale every result.
- Design follow-up (not started): a fillet at the yoke lug/plate corner would remove the singularity; needs a conductor decision on radius and a re-run of the study.

- B62 (haiku): stopped on its own ±2 % rule. 64/68 SFs identical; all statuses unchanged (all PASS); baseline check --all exit 0. The 4 cge-003 struts moved a lot (e.g. ll landing 12.33 → 5.98, ur 6.35 → 8.84). Conductor check: the old records date from 2026-11-17 (before commit 53109f4 changed the OpenCAE path) and use the 'direct-mesh' route with different node counts (19344 → 18495); the peaks sit at the same corner in both. So it is a mesher/version change exposing a non-converged corner peak, the same issue the yoke study found, not caused by this wave. Conductor decision: accept the rerun (verdicts unchanged; the lowest cge-003 SF is now 4.14). Follow-up: run `--convergence` on concept-a cge-003 and consider fillets there too.

- R19 (opus): **blocking:** the D2 two-mesh fallback (3 x relative change, PASS when p ≤ 0) is not the sources' formula; under it yoke_l fails. yoke_r is not converged either (mirror yokes' peaks differ 19-28 % on the same mesh; meshes refine by ~1.23-1.31, not 1.5). B62's cause was misstated: mesh nondeterminism. The peak is on the blind pin-bore floor, not the lug/plate edge. Hashing the whole standards file is the safe direction (a key-tracking hash is better later). Conductor process miss: D2 was my formula, not the sources'; and I inferred B62's cause from dates instead of a rerun (R19 H3).
- D3 (conductor): (1) reproducible meshing first (B63); (2) maths per sources: effective r from node counts, three-mesh GCI only, NOT CONVERGED when p isn't usable, no ad-hoc fallback (B64; conductor updates the standards entry); (3) geometry: subtract first, pin bore through (B65). Key-tracking hash: later.

- B63 (sonnet): **stopped**, cause found: concept-a cge-003's STL (byte-identical every run) has sliver triangles, so Gmsh fails and every run falls back to fTetWild, which is nondeterministic (no seed; threads, simplify, optimize and taskset all ruled out). Gmsh-route parts reproduce. No repo changes. It also found a stray `__tracked_surface.stl` (10.8 MB, written by pytetwild into the cwd) in the repo root; conductor deleted it.
- D4 (conductor): for this plan, detect and record (reproducible: false and the route in each record; NOT CONVERGED for a fallback study; the fallback runs in its work folder), folded into B64 as amendment 1, plus a check that the yoke meshes reproduce at the finest scale. **Follow-up outside this plan:** repair or clean the STL so Gmsh meshes cge-003 (and any other fallback part), then rerun concept-a FEA. That was B63's fix attempt 1 for this problem; a second attempt goes to the advisor first.

- B64 (sonnet): **pass.** Yoke finest mesh reproduces (21006 nodes twice, Gmsh route). Study (effective r 1.22-1.31): yoke_r landing p 15.3 and thrust oscillatory → **NOT CONVERGED** (SF_fine 2.35 / 3.88); yoke_l landing p 1.08, band 51 %, SF 2.46 → 1.63 PASS; thrust p 1.17, band 62 %, SF 3.91 → 2.41 PASS. Mirror yokes' peaks differ by 19 %/28 % at the middle mesh and 5 %/1 % at the finest. README (h) rewritten. Records now carry route_detail and reproducible; fTetWild runs in a temp cwd. FEA reruns: only the 4 fallback cge-003 records moved (now flagged not reproducible; all PASS); yoke SFs unchanged. Tests 299 passed (conductor ran the full suite); baseline exit 0 (conductor verified); validate 0 FAIL.

- B65 (sonnet): through-bore done; FEA --all PASS (default-mesh yoke SF landing 2.72 r / 2.63 l, thrust 4.44 / 4.45; was 3.47/3.37 and 5.7/6.2); validate 0 FAIL; baseline exit 0. Study: **all four cases NOT CONVERGED (oscillatory)**; finest-mesh SF yoke_r landing 1.61, thrust 2.67; yoke_l 2.46 / 3.94. **Correction (A3):** B65's 'lug/plate root' was a misread. The bore only goes through the lug; its x>0 half stops at y -9 inside the plate (the pin axis lies on the plate face), so a new flat bore floor remains and the yoke_r peaks sit on its edge (local y -9.0). Conductor brief error: I didn't check that the bore axis lies on the plate face. Second failed fix on 'yoke peak not converged' (B61/B64 method, B65 geometry) → loop rule: advisor A3 before any fillet.

- A3 (opus): root cause = sharp re-entrant edges (blind bore floor at y -9; 90° lug/plate edges), whose stress has no finite limit, so no refinement can converge. Recommends: round the bore end and fillet the lug/plate edges (easy builder, exact profiles); only if still oscillatory, ratio 2 in standards, then local refinement; no averaged or offset stress; SF_fine 1.61 is not a margin. Bench proof-load of the yoke is valid but needs hardware (user). Stop: studies on geometry with sharp edges; accepting peak locations without converting to local coordinates.
- D5 (conductor): follow A3; R 1.5 fillets as a method choice; profiles computed by the conductor (B66).

- B66 (haiku): geometry done exactly as briefed, watertight, validate 124/46/0 (conductor recounted from JSON: B66 misread the tier column as 101/69), FEA --all PASS, baseline exit 0. **Result worse:** default-mesh yoke landing SF 2.7 → 1.2 (the default mesh also changed: 5.9k → 8.9k nodes, so not like-for-like); finest-mesh landing peak 13.4 MPa, SF 0.94 / 0.95 (per-case FAIL), all four NOT CONVERGED. Peak at local (1.29, -9.13, 0.74): the bore continues past the lug into the plate, and because the pin axis lies on the plate face (x = 0), it leaves a half-round groove in the plate face whose edges meet the face at 90°. Same root cause as A3 found: **the pin axis on the plate face**, not the bore end shape. Third failed fix on this problem.
- **Conductor stop (loop rule):** no more geometry patches on the yoke. The options need the user: (1) move the pin axis off the plate face (the yoke, pin, bearing and pivot-block positions change: a mechanism layout change); (2) bench proof-load test of a printed yoke at the landing ultimate load (hardware); (3) both. The B66 geometry stays committed as the current honest state; it can be reverted to B65 in one commit.

## Overrides
- None.

## Results
- Report page updated (version 3) before this plan.
- S21 and S22 launched in parallel (knowledge/ only, separate files).
- S21 (haiku): only 2 relevant opened sources: Flite Test plate-sandwich clamp for wire undercarriage (claimed months of hard landings, no numbers) and the ArduPilot box-kite tailsitter's butt-glued foamboard with doubler (hover hops, no landing data). No source gives a foam fin-root load or mass: the fin joint is an engineering call, not something to copy.
- S22 (haiku): sourced only Depron extruded polystyrene sheet 40 kg/m³ (3 mm) / 33 kg/m³ (6 mm) (datasheet PDF via RCGroups) and a claimed 28-45 kg/m³ for XPS; the 233 g wing placeholder implies 58 kg/m³ (high); no fin material density found (manufacturer sites 403).
- D1 (conductor): (a) wing mass from the sourced Depron density as the XPS proxy, 40 kg/m³ (the higher, conservative value) × wing volume → B58 now; (b) fin joint: tie the fin root into the carbon spar instead of the thin trailing-edge foam (extend the fin root as a tab through a slot to the spar, epoxied) → needs the fin material: asked the user what sheet their laser cutter uses (no sourced density found); B59 after the answer.
- B58 (haiku): **pass.** Wing mass 233 → 162 g (mesh volume 4.06e6 mm³ × 40 kg/m³, Depron datasheet as the XPS proxy; covering/tape not included); total 1121 → 1050 g; CG x 46 → 43; SM 12.0 → 13.1 %; stall 9.8 → 9.5 m/s; hover T/W 2.43 → 2.59; FEA all PASS; validate 124 / 46 / 0 (conductor verified); baseline unchanged; test-list regenerated at 1050 g; README updated.
- Waiting on the user's fin material answer for B59.
- User (2026-12-09): "yeah sure that plywood is fine, keep running and give me a visual of the current design that I can share". Fins are 3 mm birch plywood; density 700 kg/m³ placeholder (no source). Visual: isometric and three-view PNGs rendered from the exported GLB (scratchpad, not a design page), sent to the user.
- B59 brief written (`briefs/B59.md`); expected effect: fins ~20 → ~55-60 g each, CG aft, SM down several points; stop rule at 5-15 %.
- B59 (sonnet): **pass.** Fins 20 → 58 g each (mesh 82 923 mm³ × 700 kg/m³ placeholder); total 1050 → 1126 g; CG x 43 → 56; SM 13.1 → 8.0 %; stall 9.5 → 9.8 m/s; hover T/W 2.59 → 2.42; fin/wing overlap 681 → 0 mm³; fin-joint drop peak ~73 N, bench target ~95 N; FEA all PASS (yoke SF 3.37); validate 0 FAIL and baseline exit 0 (conductor verified). SM 8 % is inside the limit but has less room; lightening holes in the fins are the first subtract option if later mass goes aft.
