---
id: winged-vtol-concept
problem: Which published winged-VTOL concepts at roughly 0.5-5 kg fit concept B (MTOW at most 1470 g, cruise 17 m/s, stall at most 13.08 m/s), with evidence each flew and what each would cost us.
asked_by: plans/2026-11-30-new-plane.md S11
retrieved: 2026-11-30
---

Requirement arithmetic checked: 0.5 x 1.2 x 13.08^2 x 0.75 = 77.0 N/m2 (7.85 kg/m2). At 1.47 kg (14.42 N) the wing area must be at least about 0.187 m2.

All cost-to-us mass and money figures are my estimates unless a source figure is named. Nothing here recommends one approach. Rows in the Comparison table are ordered flown first. The ranking of evidence is not a recommendation.

## Approaches found

### TRE-tailsitter (tilt-rotor + elevon tailsitter), TU Delft, 2025
- **Who did it:** Ziqing Ma, Ewoud Smeur, Guido de Croon (TU Delft), arXiv 2503.02158, March 2025.
- **Source:** https://arxiv.org/pdf/2503.02158 (opened, full text read)
- **Evidence it worked:** flown. The paper reports autonomous outdoor waypoint tracking at 16 m/s airspeed with hover-to-forward and forward-to-hover transitions, a 6.7 m/s wind with 10.28 m/s gust, a wind-tunnel test, a comparison flight against an elevon-only tailsitter, and a pivoting takeoff and landing around the tail.
- **Flown vehicle:** 489 g with a 650 mAh battery; span 0.5 m; wing area 0.071 m2 (so about 68 N/m2 at that mass); 2 motors, 2 tilt servos (rotor tilt up to 63 deg), 2 elevon servos (4 actuators); Pixracer with Paparazzi software, not ArduPilot or PX4.
- **Cost to us:** at 1470 g the airframe is about 3x the flown mass, so the tilt servos and mounts need to scale up (estimate: 80-150 g for VTOL-specific parts: 2 tilt servos and brackets, plus 2 larger motors). Part count: 2 motors, 4 servos, 2 tilt mechanisms. Complexity: high (WLS incremental nonlinear dynamic inversion controller; no ArduPilot/PX4 port found). Build time: estimate 3-5 weeks including controller work. Money: estimate USD 600-1000.
- **Fit with our requirements:** wing loading fits at about 68 N/m2 flown; the paper puts the CG 0.03 m behind the leading edge against an aerodynamic center at 0.0357 m, which I compute as about 4 % of the mean chord (estimate, below our 5-15 % band; concept A's failure was the other side, 16.8 %); hover moment balance is by differential thrust and tilt, so CG about the thrust line needs care; drop test unknown (the paper shows pivot landing on the tail, not a 0.3 m drop).
- **Main risk:** controller is a research-grade INDI/WLS scheme not available in ArduPilot or PX4, so our autopilot assumption would not hold without custom code.

### Rohr et al., tiltwing UAV (RC Canadair CL-84 replica), ETH Zurich, 2019
- **Who did it:** David Rohr, Thomas Stastny, Sebastian Verling, Roland Siegwart (ETH Zurich ASL), IEEE RA-L 2019, arXiv 1903.10623.
- **Source:** https://arxiv.org/pdf/1903.10623 (opened, system description and abstract read)
- **Evidence it worked:** flown. The abstract states extensive flight tests across hover, transition and cruise; they refitted a commercial RC aircraft with a Pixhawk running PX4, plus an airspeed sensor and GNSS.
- **Flown vehicle:** 1.9 kg takeoff mass; span 0.94 m; 2 main propellers that tilt with the wing plus a tail propeller; roughly 20 min cruise endurance, about 5 min hover; the vehicle has a tilt mechanism, ailerons and elevator (exact servo count not found). It is a commercial kit, not our build.
- **Cost to us:** scaled to 1470 g (estimate: the tilt mechanism for a wing is the heaviest VTOL-specific part, probably 150-250 g plus 3 motors); part count: 3 motors, tilt servo or servos, 2-3 control-surface servos; complexity: high (wing-tilt joint carries thrust and aerodynamic loads; over-actuated control); build time estimate 4-6 weeks; money estimate USD 700-1100.
- **Fit with our requirements:** uses PX4 (matches the autopilot assumption); at 0.94 m span and 1.9 kg its wing loading is not stated in what I read; static margin unknown because the paper does not state it in what I read; a conventional tail makes the 5-15 % band achievable in principle; drop test unknown, tiltwing landing gear carries the hover mass.
- **Main risk:** wing-tilt hinge strength and transition with large stalled-wing regions; the paper's controller is custom, not stock PX4.

### MiniHawk-VTOL (tilt-rotor tricopter plank wing), hobby, 2020-2022
- **Who did it:** Steve Carlson (Hackaday.io project, with GitHub files), versions 1 and 2, 2020-2021.
- **Source:** https://hackaday.io/project/175286-minihawk-vtol (opened, specs and logs read). Existing repo notes: knowledge/diy-projects/minihawk-tilt-rotor-vtol.md.
- **Evidence it worked:** partly flown. The page says forward flight is smooth though tippy, and states that hover-to-forward transitions are temperamental because the tilt servos stall under static torque; transitions fail occasionally even with upgraded servos. A later 2025 arXiv paper (2512.09343, below) calls the platform one with validated hover-to-cruise transitions, but I did not open that paper's cited source.
- **Flown vehicle:** mass unknown (battery listed about 160 g); span 800 mm; wing area 15.6 dm2 (0.156 m2); 3 motors (2 tilting front, 1 fixed rear); 4 servos (2 tilt, 2 elevon); ArduPlane-compatible flight controller listed.
- **Cost to us:** at 1470 g the wing area would need to be at least 0.187 m2, so the geometry must be scaled up by about 20 % in area, and the 5-inch propeller class would not hover 1470 g at thrust-to-weight 1.5 (estimate; not shown in the source). VTOL-specific parts estimate 150-250 g; 3 motors, 3 ESCs, 4 servos; complexity: medium-high (printed nacelle arms, servo torque issue); build time estimate 3-4 weeks (large print volume); money estimate USD 500-900.
- **Fit with our requirements:** ArduPilot support matches; flown wing loading unknown (mass unknown); the page gives a 28 mm CG point behind the leading edge but no static margin; drop test unknown; printed nacelle arms are a joint-strength concern.
- **Main risk:** transition tilt-servo stall (documented), and tilt-mechanism wear.

### Phoenix drone (dual-rotor flying-wing tailsitter), University of Toronto, 2018-2019
- **Who did it:** Yilun Wu, Xintong Du, Rikky Duivenvoorden, Jonathan Kelly (STARS Lab), arXiv 1810.03196 v3, 2019. Open-source files on GitHub.
- **Source:** https://arxiv.org/pdf/1810.03196 (opened, full text read)
- **Evidence it worked:** partly flown. The paper shows one-minute hover tracking and waypoint transitions at a commanded 1.25 m/s indoors; no forward flight at cruise speed is shown.
- **Flown vehicle:** 650 g; airframe 200 g (cast polyurethane foam wing, carbon tubes, 3D-printed parts); the wing is 21 cm per side (span not stated in what I read, so I do not give a total); 2 motors (TMotor 2208 with 8 in props, 500 g thrust each); 2 elevon servos; PX4-based custom software; 20 min hover endurance.
- **Cost to us:** low part count (2 motors, 2 servos, no tilt mechanism); VTOL-specific mass is only the propulsion because the wing and elevons double as the control surfaces; at 1470 g estimate 2 larger motors plus props about 200-300 g; complexity low in hardware, high in control tuning; build time estimate 2-3 weeks; money estimate USD 400-700. The paper's wing is much smaller than our required 0.187 m2, so the scaling is a new design.
- **Fit with our requirements:** foam core, carbon tube and FDM matches the build style; a symmetric airfoil is used for hover, which conflicts with a cl_max of 0.75 only if the airfoil is thick; thrust-to-weight is 1.5 or more only if sized so (two 500 g motors on 650 g gives about 1.5); static margin unknown; drop test unknown, the tail-landing gear is printed.
- **Main risk:** forward flight and cruise transition are not demonstrated, and tailsitter wind sensitivity in hover.

### QUaRTM (unactuated rotor tilting mechanism), UC Berkeley HiPeRLab, 2022 (NO WING)
- **Who did it:** Jerry Tang, Karan P. Jain, Mark W. Mueller, Frontiers in Robotics and AI, 21 Oct 2022.
- **Source:** https://www.frontiersin.org/articles/10.3389/frobt.2022.1033715/full (opened this run; S10's knowledge/sources/vtol-quartm-mueller.md is now `verified: true` and agrees: no wing, 850 g, 20 deg arm tilt). Also opened https://pmc.ncbi.nlm.nih.gov/articles/PMC9634085/ (small page, abstract-level).
- **Evidence it worked:** flown as a wingless quadcopter. Outdoor tests at Richmond Field Station showed tilted configuration max speed about 12.5 % higher than untilted (average about 21.1 vs 18.8 m/s), crash-free speed up 7.5 %, and over 20 % lower power at 15-20 m/s. The paper states the vehicle does not have wings. So it is not a winged aircraft; it is a passive-tilt mechanism that could be put on a winged airframe.
- **Flown vehicle:** 850 g total (central body 550 g, four arms 75 g each, tilting mechanism 50 g or about 6 %); 4 motors; no servos or tilt actuators (hinges and springs only); arm tilt designed at 20 deg in the experiment; reference area 0.047 m2; propeller spacing 27 cm.
- **Cost to us:** the tilt hardware is cheap (springs and 4 hinges; the paper estimates 50 g at 850 g, which I scale to roughly 80-100 g at 1470 g, estimate). Zero added actuators. But on a winged airframe it is untested: the mechanism tilts rotors at high thrust and untilts at a thrust threshold (13 N to tilt and 2.5 N to untilt at hover on the 850 g vehicle) so spring sizing, wing interference and the tilt in cruise (rotors would have to hold the forward position at cruise power) are all open design work. Build time estimate: mechanism 1 week, plus wing-integration and controller work of unknown size. Money estimate: low (under USD 100 for the mechanism).
- **Fit with our requirements:** no wing data, so wing loading, stall, static margin and cruise 17 m/s are not addressed; a quadcopter has thrust-to-weight 2+ (18 N max thrust on 8.3 N weight, about 2.2) so the hover moment balance and T/W fit well; drop test: arms on hinges could absorb or fail on impact, not tested.
- **Main risk:** the concept has never been shown on a winged vehicle; the control law is custom (the paper's thrust-direction controller on its own flight stack), not ArduPilot or PX4.

### Lift-plus-cruise QuadPlane, long-range converted airframe, 2025 (scale reference)
- **Who did it:** authors listed on arXiv 2512.09343 (2025); I did not record names from the page.
- **Source:** https://arxiv.org/html/2512.09343v2 (opened, searched text)
- **Evidence it worked:** partly flown. The paper reports loiter-mode flight and a 30 s altitude-hold hover with roll and pitch error within about 1.5 deg using a simplified configuration; transition and cruise are listed as future work.
- **Flown vehicle:** about 4.56 kg takeoff weight; 2.4 m wingspan; 4 lift motors (about 2 kg thrust each, 12 in props); the forward motor and servos not read; ArduPilot avionics; built by converting a commercial fixed-wing with FDM-printed arms.
- **Cost to us:** this is 3x our MTOW. Scaled VTOL-specific mass estimate: 4 lift motors, props, ESCs, arms about 350-500 g at 1470 g (estimate), which is a large fraction of the budget; no tilt mechanism, only fixed-axis motors; complexity low in mechanisms; build time estimate 2-3 weeks; money estimate USD 600-900. The extra lift motors add drag in cruise.
- **Fit with our requirements:** ArduPilot-style autopilot, which matches; wing loading depends on the host airframe; static margin comes from a conventional tail, so the 5-15 % band is easy; drop test unknown; arms attach to the wing and are a joint-load item (3 g x 1.5).
- **Main risk:** cruise and transition are not shown in this source, and extra motors are dead weight in cruise.

## Comparison
| Approach | Mass (flown) | Parts | Complexity | Evidence | Static margin / drop test fit |
|---|---|---|---|---|---|
| TRE-tailsitter (TU Delft, 2025) | 489 g, 0.5 m span | 2 motors, 4 servos, 2 tilt mechanisms | High (custom INDI/WLS, Paparazzi) | flown | SM about 4 % by my arithmetic (estimate, below band); drop test unknown |
| Rohr tiltwing (ETH, 2019) | 1.9 kg, 0.94 m span | 3 motors, tilt wing plus 2-3 servos | High (wing tilt joint, over-actuated) | flown | SM unknown, conventional tail makes band likely; drop test unknown |
| QUaRTM (Berkeley, 2022) | 850 g, no wing | 4 motors, 4 hinges, springs, 0 servos | Low mechanism, wing integration untested | flown (wingless quadcopter only) | not applicable (no wing); drop test unknown |
| MiniHawk-VTOL (hobby, 2021) | mass unknown, 0.8 m span | 3 motors, 4 servos, printed nacelles | Medium-high | partly flown | SM unknown (CG point given only); drop test unknown |
| Phoenix dual-rotor tailsitter (Toronto, 2019) | 650 g, span not stated | 2 motors, 2 servos | Low hardware, high tuning | partly flown | SM unknown; drop test unknown |
| QuadPlane (2025, converted airframe) | 4.56 kg, 2.4 m span | 4 lift motors plus forward motor | Low mechanism | partly flown | SM likely in band with conventional tail; drop test unknown |

## Gaps
- No source gave a static margin or a 0.3 m drop test for any candidate; the conductor must set those by analysis or test.
- None of the flown candidates is at 1470 g. The nearest flown is TRE at 489 g and Rohr at 1.9 kg. All scaled masses above are estimates.
- TRE uses Paparazzi and a custom controller, and Rohr's controller is custom (PX4 hardware); no source shows the flown concept running a stock ArduPilot or PX4 transition, except the QuadPlane (hover only).
- QUaRTM is a wingless concept; the study of passive tilt on a winged airframe was not found ("No one has done this" in what I opened). Its tilt-at-high-thrust logic needs a design check against cruise at 17 m/s.
- QUaRTM numbers come from my own read of the Frontiers page; S10's verified note (knowledge/sources/vtol-quartm-mueller.md) cross-checks the no-wing finding. The HiPeRLab PDF was not opened by me.
- Not opened or blocked: par.nsf.gov MiniHawk paper and other hosts outside the allowed list; Wingtra/ArduPilot docs were not needed. The MiniHawk GitHub README was not opened. Phoenix's total span, Rohr's servo count and wing area were not found.
- Lift-plus-cruise at our scale (about 1.5 kg) with flight evidence was not found; the one flown-hover example is 4.56 kg.
