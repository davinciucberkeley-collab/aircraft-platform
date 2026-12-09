# Plan: close concept B's top design gaps (2026-12-02)

Conductor: Opus (main session). Follows `standards/agents.md` v0.2. Continues `plans/2026-12-01-concept-b-detailed.md` (read its Handoff and `reviews/2026-12-02-detailed-r17.md`).

## Request (user's words), task checklist
- [ ] "yes do both, first update the report then keep working" (after: "update your shared report page … or start on the fin-joint gap next?")
  - [x] Report page updated (same link, version 3).
  - [ ] Fin-joint gap (R17 gap 1)
  - [ ] Mass basis: wing and fin material densities (R17 gap 2): wing done (B58); fins wait on the user's material
  - [ ] Finer yoke FEA mesh / convergence (R17 gap 3): later unit, after 1-2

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
| AU7 | Auditor | easy | Haiku | this plan, agent log | report to conductor | end of wave 2 |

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
