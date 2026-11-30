# Review: knowledge/approaches/elevon-{hinges,actuation,flutter-without-mass-balance,mechanism-comparison}.md @ 5653727 + uncommitted (branch scout-elevon-mechanisms)

Reviewer R1 (Opus), fresh for this batch. Plan: `plans/2026-11-30-elevon-scout.md`. Briefs: `plans/2026-11-30-elevon-scout/briefs/S1.md`–`S4.md`.

## Automated

| Tier | Result | Details |
|---|---|---|
| `plane validate --tier all` | N/A | Batch is research under `knowledge/`, not a design; no `designs/<id>` changed. |
| Frontmatter parse (skills/research/SKILL.md pass check) | PASS | All 4 files parse as YAML; keys id, problem, asked_by, retrieved present; asked_by = plan + correct step id; retrieved 2026-11-30. All three template headings present in all 4. |
| `plane check-citations --base-ref origin/main` | SKIP | Ran from source (`PYTHONPATH=core`; `plane` is not on PATH). Output: `No citations added relative to origin/main.` exit 0. It checked nothing: all 4 files, the plan and the briefs are untracked (`git status`: `?? knowledge/approaches/`), so the diff is empty. The manual URL check below stands in for now. It must run in CI once the files are committed. |
| S4 arithmetic (recomputed) | PASS | Concept A: 6.7+20.5+1.0+0.97+1.0+0.27+16.1+2.0+0.5 = 49.04 g; fixes 16.1+2.5 = 18.6 g. Setup 1: 6.7+12.0+1.0+0.27 = 19.97 g (saved 29.07). Setup 2: +0.97+1.0 = 21.94 g (saved 27.10). Setup 3: 6.7+20.5+1.0+0.27 = 28.47 g (saved 20.57). Setup 4: 32.94 g (saved 16.10). Every figure in S4 rounds correctly, and the table is sorted by grams saved. |

### URL spot-check (11 of 36 distinct URLs = 31%; all 4 files covered; both S4 retailer pages included)

| # | File | URL | Result | Reason |
|---|---|---|---|---|
| 1 | S4 | https://www.racedayquads.com/products/emax-es08md-ii-12g-digital-metal-gear-servo | PASS | Page lists the ES08MD II at 12 g, 1.6 kgf.cm at 4.8 V and 2.0 kgf.cm at 6.0 V, metal gear. Matches S4. |
| 2 | S4 | https://www.getfpv.com/emax-hv-high-voltage-servo-es3054hv.html | PASS | Lists ES3054HV at 20.3 g and "3.4/4.7 kgf.cm" with a 6.0–8.4 V range and no voltage per value. Matches S4, including its note that the voltage isn't stated. |
| 3 | S1 | https://airfieldmodels.com/.../film_hinges/index.htm | PASS | No weights. Author has never had one fail, warns flexing could crack them, replaces them every 2–3 seasons when fuel lifts the edges, limits them to slow/small/light or lightly loaded models, and doesn't mention flutter. All as S1 says. |
| 4 | S1 | https://flitetest.com/articles/RC_Plane_Hinge_Types | PASS | Says tape "tends to lose adhesion over time", pin hinges are very strong and used on larger gas planes with epoxy, and gives no weights. |
| 5 | S1 | https://www.hobbysquawk.com/forum/.../32837-foam-hinge-failure | PASS | Gee Bee Y crash from hinge separation; "guaranteed to fail... eventually"; "a few flights... years"; Trojan rudder failed after about 20 flights; Pitts with tape reinforcement passed 100 flights in a year. All supported. |
| 6 | S2 | https://library.modelaviation.com/article/how-do-it-direct-drive-200712 | PASS | Over 100 flights on each surface in a full season, and a "more locked feel" (not measured). No mass or free-play figures. Author is Rick Byrd (S2 says "not extracted"). |
| 7 | S2 | https://dept.aem.umn.edu/~SeilerControl/Papers/2016/KrauseEtAl_16TR_SingleControlSurfaceUAV.pdf | PASS | Hitec 125MG at 49 oz-in vs 18 oz-in needed; four flights; flight 3 had one elevon failed in trim and stayed controllable; elevons given full authority after flight 2. Flutter "not a concern" from a 0.1 in tip-deflection estimate (S3's reading is also right). |
| 8 | S2 | https://arxiv.org/html/2503.02158v1 | PASS | 489 g with a 650 mAh battery, 16 m/s, "without actuator saturation", wind-tunnel angles 0/±18.9/±37.8/±63° shared by elevon and rotor tilt. Part of the page was read (first 100k of 135k characters). The paper gives a servo time constant and rate limit but not a servo product or mass, which fits S2's "not stated". |
| 9 | S2/S3 | https://motionrc.com/blogs/motion-rc-blog/control-surface-flutter-balance-and-vne | PASS | Says removing pushrod backlash does not prevent flutter, that mass balance is "the only sure solution", that models have no published VNE, and gives no weights. Supports both S2's Gaps and S3. |
| 10 | S3 | https://library.modelaviation.com/article/control-surface-flutter | PASS | .40 Ugly Stick aileron flutter. Checking linkages, tightening servo mounts and sealing the full span did not help; "nothing helped until static balance was done" (1/16 in wire + solder). Sealing "will cure many cases". Matches S3. |
| 11 | S3 | https://library.modelaviation.com/article/radio-control-slope-soaring-200602 | PASS | Wire links to the torque rods weren't stiff enough; carbon tubes glued over the 1/16 in wire fixed it; five more days of flying with 28 mph winds gusting to 40 and no flutter. Matches S3. |

No invented URLs or numbers were found in the sample.

## Criteria (judgment items)

| Criterion | Result | Reason |
|---|---|---|
| S1 brief pass check + knowledge/TEMPLATE-approaches.md | PASS | All headings filled; each of 5 approaches has a Source URL; 5 comparison rows. |
| S2 brief pass check + template | PASS | All headings filled; each of 6 approaches has a Source URL; 6 comparison rows. |
| S3 brief pass check + template | PASS | All headings filled; each of 6 approaches has a Source URL; 6 comparison rows. |
| S4 brief pass check + template | PASS | All headings filled; every setup has grams per side with each part's source (concept A or URL); table sorted by grams saved; "What would settle it" has one line per setup. |
| standards/agents.md#scouting (options with evidence, "None found" not padded) | PASS | S1–S3 each give 5–6 approaches with evidence levels. Missing masses are "unknown", not guessed. Searches are listed. |
| S1–S3 briefs, scope (RC/UAV under about 5 kg; no full-size) | PASS | Kitplanes (S1) and EAA (S3) are named as full-size and not used for an approach. S2's sources are 0.49–2.25 kg UAVs plus RC builds. |
| CLAUDE.md "Only cite sources you opened" | FAIL (non-blocking) | S2 Gaps gives the EAA flutter URL and says it was "returned by search but not opened". It isn't used as support, but the brief allows only opened URLs. Remove it or open it. |
| S4 brief "For a new part, use a mass from a manufacturer page… or write unknown" | FAIL (non-blocking) | S4 used two retailer listings and said so. I checked both and the numbers are correct, but the rule asked for a manufacturer page. |
| S4 brief "Check each setup can actually work as elevons" | PASS | Every setup keeps one servo per elevon. S4 correctly excluded S2's "one servo drives a pair" (Gaps, conflict 1). |
| S4 brief "evidence level of its weakest part" + "Don't add claims S1–S3 don't support" (Setup 0) | FAIL (blocking) | Setup 0 names mass balance as its weakest part ("claimed only" for the 90% figure). But S3's best-documented case, verified at URL 10, is balance fixing flutter after linkage, servo-mount and sealing fixes had failed. The damper, which S4 says has no source, is the weakest part. |
| S4 brief "If S1–S3 conflict, report the conflict" / standards/agents.md#scouting (evidence it worked) for setups 1–4 | FAIL (blocking) | All 4 alternatives drop the lead and rely on sealing and slop removal, the fixes that failed in S3's best case and that Motion RC (URL 9) says don't prevent flutter. S4 never states this, and the table rates them close to the baseline. See Blocking 1. |
| S4 brief "risk to us, including hover control authority" | PASS | Torque for setups 1–2 is flagged (2.0 vs 4.7 kgf.cm), the voltage ambiguity is in Gaps, and the Eclipson lock-up is cited. |
| skills/research/SKILL.md pass check (no invented URLs or numbers) | PASS | 11/11 sampled URLs support their claims. |
| skills/research/SKILL.md "own words, ≤10 words quoted" | PASS | Every quote found is 10 words or fewer. |
| skills/research/SKILL.md stop rules (blocked → recorded, not paraphrased) | PASS | S1 lists blocked or partly read pages (Wikibooks, Modelairplanenews) and does not use them. |

## Blocking issues

1. **S4 understates the evidence for mass balance and doesn't carry it into the ranking.** S3's strongest case (Model Aviation, URL 10, verified) shows linkage checks, servo-mount tightening and full-span gap sealing all failing, and static balance alone fixing the flutter. S2's Motion RC source (URL 9, verified) says removing slop does not prevent flutter. In S4:
   - Setup 0 calls balance the weakest part.
   - Setups 1–4 all drop the lead and rely on sealing and slop removal.
   - The Evidence column puts "claimed only" next to "builder reports only", so the setups look about as well supported as the baseline.
   - The table is sorted by grams saved.

   As written, the table would steer a design decision toward dropping the only fix that S1–S3 show working when the others failed. Fix:
   - (a) State that sequence in Setup 0 and in each setup's Evidence line.
   - (b) Rate Setup 0's evidence on the damper (the weakest part, which has no source) and record balance as one flight-proven cure.
   - (c) Add at least one setup that keeps the lead and saves mass elsewhere, for example 12 g servo + lead kept, so the ranking doesn't force "save grams" and "drop balance" together.

   The choice stays with the conductor.
2. **Process: no `plans/agent-log.jsonl`** (standards/agents.md#how-this-is-enforced). The hooks did not run because the session started outside the repo. Models and steps can't be checked from a log; the conductor's report is the only record. The scorecard rule puts process FAILs here. This doesn't change the research content.

## Non-blocking suggestions

Input error found while checking (affects S4's numbers; it came from the brief, not S4):
1. The 49.0 g baseline in the plan and the S4 brief leaves out the WNG-008 lens caps. These are 2 × 3.8 g = 7.6 g per side in `designs/concept-a/plane.yaml`; they cover the lead and double as the ±21° elevon stop bosses. WNG-007's own description says "caps are separate parts WNG-008". Setups that drop the lead may therefore save up to 7.6 g more per side, but they lose the mechanical stops and would need a replacement. The ±21° stop also matters for hover authority. The conductor should correct the baseline (and the 0.03 g clevis pin, MEC-005) in the plan.

Could it be simpler, and could anything be removed? By file:

2. **S1 (elevon-hinges.md):**
   - The moulded EPO living hinge doesn't apply to a hot-wired XPS wing. Move it to Gaps.
   - The "Fit note for conductor" in Gaps repeats the Fit lines. Remove it.
   - Merge the silicone-hinge and BenchCraft bullets into one "no data" line.
   - `id` (`elevon-hinges-foam-control-surfaces`) differs from the filename. Use one slug.
   - The `problem` field drifts from the brief (hinges) to "de-flutter". Restate it as briefed.
3. **S2 (elevon-actuation.md):**
   - Three "approaches" (Eclipson build, tilt-rotor paper, swashplateless paper) aren't drive alternatives; S2 says so itself ("does not offer a lighter option", "not an alternative"). Move them to a short context note in Gaps, leaving 3 real options.
   - Relabel the torque-rod option "one servo per side driving several surfaces"; the box-kite example is per wing, not across the roll axis.
   - Drop the unopened EAA URL.
   - Add the direct-drive author's name (Rick Byrd).
4. **S3 (elevon-flutter-without-mass-balance.md):**
   - "Two-point drive / second servo" adds a servo, which is against the brief's goal. Reduce it to one line in Gaps.
   - The "Searches run" paragraph belongs under Gaps per the template, not under Approaches found.
   - The slop-removal Fit line ("could remove the need for the 16.1 g lead strip") outruns S3's own evidence (the Model Aviation failure) and should say so.
5. **S4 (elevon-mechanism-comparison.md):**
   - Setups 1–3 vary only drive (pushrod or direct) and servo (12 g or 20.5 g). A 2 × 2 grid × balance kept/dropped would be clearer and would cover Blocking 1 with fewer words.
   - Setup 1 lists "S3 low-inertia surface" but keeps the 6.7 g elevon. Remove that component.
   - Dropping the 1.0 g horn in direct drive rests on a patent claim about replacing a rib in a built-up wing. A foam wing has no rib, so mark the 1.0 g as uncertain.
   - Setup 2 says "stiffened rod removes some [backlash] (S3, claimed)". S3 makes no hover-authority claim. Remove it.
   - The 2.0 vs 4.7 kgf.cm comparison mixes voltages; compare at the aircraft's servo voltage once it's known.
   - Use manufacturer pages for servo masses, as the brief requires.
6. **Briefs:**
   - skills/research/SKILL.md says a scout brief must include "queries to start from"; S1–S3 briefs give none.
   - The plan calls S4 "benchmark mode", but standards/agents.md#scouting defines that as Haiku builders building each option as a design variant and running the same checks. That wasn't done, so the ranking rests on estimates. Consider builder rows for the top setups as concept-a variants run through `plane validate`.
7. **Scorecard template:** `standards/review-scorecard.md` cites `standards/agents.md#declaring-agents-up-front`, which doesn't exist in agents.md v0.2. The agent table lives under `#planning`. Fix the anchor.

## Process

| Check | Criterion (standards/agents.md) | Result | Details |
|---|---|---|---|
| Agents run, by role and model (from plans/agent-log.jsonl) | `#how-this-is-enforced` | FAIL | No `plans/agent-log.jsonl`; the hooks did not run because the session started outside the repo. From the conductor's report: S1 scout haiku, S2 scout haiku, S3 scout haiku, S4 scout sonnet, R1 reviewer opus, one launch each. Can't be checked independently. |
| Runs match the plan's agent table (role, tier, model) | `#planning` | PASS | S1–S3 are easy/Haiku rows and ran Haiku; S4 is a hard/Sonnet row and ran Sonnet; R1 is hard/Opus and ran Opus. Based on the conductor's report. |
| Launches not in the plan table | `#planning` | PASS | None reported (no log to confirm). |
| Hard-row justification | `#roles` | PASS | S4 compares mechanisms with moving parts, which the standard classes as hard. Sonnet is the scout's hard-tier model. |
| Conductor edits (plans/conductor-edits.md) | `#how-this-is-enforced` | PASS | No rows dated 2026-11-30, and no gated path (core/, tests/, designs/, schema/, .github/) changed. `git status` shows only new knowledge/ and plans/ files. |
| Citation check (`plane check-citations`) | `#how-this-is-enforced` | SKIP | Ran, but checked 0 URLs because the batch is untracked. Must pass in CI before merge. Manual sample 11/11 PASS. |
| Scout brief builder-ready bar | `#builder-ready-bar` | PASS | S1–S3 have exact output, template, mechanical pass check and stop rule. Starting queries are missing (see suggestion 6). |
| Cost check (builder-ready work done by Opus or Sonnet) | `#cost-check` | PASS | Sonnet ran only the hard row S4; Opus ran only the review. |
| Auditor scheduled | `#audits-and-stalled-agents` | N/A | No sign the run exceeded an hour. |
| Fresh reviewer per batch | `#reviews` | PASS | R1 has seen no earlier batch or review of this work. |
