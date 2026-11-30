---
id: winged-vtol-concept
problem: Which published winged-VTOL concepts at roughly 0.5-5 kg fit concept B (MTOW at most 1470 g, cruise 17 m/s, stall at most 13.08 m/s), with evidence each flew and what each would cost us.
asked_by: plans/2026-11-30-new-plane.md S11
retrieved: 2026-11-30
---

Requirement arithmetic checked: 0.5 x 1.2 x 13.08^2 x 0.75 = 77.0 N/m2 (7.85 kg/m2). At 1.47 kg (14.42 N) the wing area must be at least about 0.187 m2.

Nothing here recommends one approach. Table rows are ordered flown first; that is evidence order, not a recommendation.

Mass basis used for every "VTOL-specific mass" below (all values at 1470 g, all estimate, none from a source unless said): counts tilt mechanisms and tilt servos, motors/ESCs/props/arms that exist only for hover, and landing gear added for VTOL. Does not count the wing, fuselage, battery, autopilot, or control-surface servos and motors that a same-size fixed-wing would also carry. Money and build-time ranges are also estimate.

## Approaches found

### TRE-tailsitter (tilt-rotor + elevon tailsitter), TU Delft, 2025
- **Who did it:** Ziqing Ma, Ewoud Smeur, Guido de Croon (TU Delft), arXiv 2503.02158, March 2025.
- **Source:** https://arxiv.org/pdf/2503.02158 (opened, full text read)
- **Evidence it worked:** flown. Autonomous outdoor waypoint tracking at 16 m/s airspeed with hover-forward-hover transitions, 6.7 m/s wind with 10.28 m/s gust, a wind-tunnel test, a comparison flight against an elevon-only tailsitter, and a pivot takeoff and landing about the tail.
- **Flown vehicle:** 489 g with a 650 mAh battery; span 0.5 m; area 0.071 m2 (about 68 N/m2); 2 motors, 2 tilt servos (up to 63 deg), 2 elevon servos; Pixracer with Paparazzi, not ArduPilot or PX4.
- **Hover thrust-to-weight:** not given in what I read.
- **Cost to us:** VTOL-specific mass estimate 40-80 g (2 tilt servos and brackets; the two motors also drive cruise, so they are not counted). Parts: 2 motors, 4 servos, 2 tilt mechanisms. Complexity high (custom INDI/WLS controller, no ArduPilot/PX4 port found). Build time estimate 3-5 weeks. Money estimate USD 600-1000.
- **Fit with our requirements:** wing loading about 68 N/m2 as flown, inside 77. The roughly 4 % static margin (my arithmetic from the paper's CG 0.03 m and aerodynamic center 0.0357 m, mean chord about 0.142 m) reflects where the authors put the CG, not a limit of the concept; CG is a design variable. Drop test unknown (the paper shows pivoting about the tail, not a 0.3 m drop).
- **Main risk:** research-grade controller not available in ArduPilot or PX4.

### Rohr et al., tiltwing UAV (RC Canadair CL-84 replica), ETH Zurich, 2019
- **Who did it:** David Rohr, Thomas Stastny, Sebastian Verling, Roland Siegwart, IEEE RA-L 2019, arXiv 1903.10623.
- **Source:** https://arxiv.org/pdf/1903.10623 (opened, abstract and system description read)
- **Evidence it worked:** flown. Flight tests across hover, transition and cruise; commercial RC kit refitted with Pixhawk running PX4, airspeed sensor and GNSS.
- **Flown vehicle:** 1.9 kg; span 0.94 m; 2 main propellers that tilt with the wing plus a tail propeller; about 20 min cruise, about 5 min hover. Actuators per the paper: wing tilt, main-propeller thrust vectoring, tail-propeller thrust (and its tilt for yaw), ailerons, elevator, rudder.
- **Hover thrust-to-weight:** not given in what I read.
- **Cost to us:** VTOL-specific mass estimate 150-250 g (wing-tilt mechanism and servo, tail propeller with motor, ESC and tail-tilt servo). Parts: 3 motors, wing-tilt actuator, tail-prop tilt actuator, aileron, elevator and rudder servos. Complexity high (loaded wing-tilt joint, over-actuated control). Build time estimate 4-6 weeks. Money estimate USD 700-1100.
- **Fit with our requirements:** PX4 hardware matches the autopilot assumption. Wing loading and static margin are not stated in what I read (unknown). Drop test unknown.
- **Main risk:** wing-tilt hinge strength; the control system is custom, not stock PX4.

### QUaRTM (passive rotor-tilt quadcopter, NO WING), UC Berkeley HiPeRLab, 2022
- **Who did it:** Jerry Tang, Karan P. Jain, Mark W. Mueller.
- **Source:** https://www.frontiersin.org/articles/10.3389/frobt.2022.1033715/full (opened); verified details in knowledge/sources/vtol-quartm-mueller.md (verified: true).
- **Evidence it worked:** flown as a wingless 850 g quadcopter (outdoor top-speed and power tests). Not a winged aircraft; rate it as a passive-tilt mechanism that could go on a winged airframe, which no source has done.
- **Hover thrust-to-weight:** about 2.2 (paper table: 18 N maximum thrust; my arithmetic on 850 g weight 8.3 N).
- **Cost to us:** VTOL-specific mass estimate about 85 g (paper's 50 g mechanism at 850 g, scaled linearly), 0 added actuators; money under USD 100 estimate; build time for mechanism about 1 week estimate, plus unknown wing-integration work.
- **Fit with our requirements:** no wing, so wing loading, static margin and cruise are not addressed; hover T/W is covered above; drop test not tested.
- **Main risk:** never shown on a wing; custom controller; spring thresholds (13 N tilt, 2.5 N untilt on the 850 g vehicle) need re-sizing.

### MiniHawk-VTOL (tilt-rotor tricopter plank wing), hobby, 2020-2022
- **Who did it:** Steve Carlson (Hackaday.io, GitHub files), versions 1 and 2.
- **Source:** https://hackaday.io/project/175286-minihawk-vtol (opened). Repo note: knowledge/diy-projects/minihawk-tilt-rotor-vtol.md.
- **Evidence it worked:** partly flown. Forward flight is smooth but tippy; hover-to-forward transitions are temperamental because the tilt servos stall, and fail occasionally even with upgraded servos.
- **Flown vehicle:** mass unknown (battery about 160 g listed); span 800 mm; area 0.156 m2; 3 motors (2 tilting, 1 fixed rear); 4 servos (2 tilt, 2 elevon); ArduPlane-compatible controller.
- **Hover thrust-to-weight:** unknown (no thrust data in the source).
- **Cost to us:** VTOL-specific mass estimate 120-200 g (2 tilt servos, printed nacelle arms, rear lift motor, ESC and prop). Parts: 3 motors, 3 ESCs, 4 servos. Complexity medium-high. Build time estimate 3-4 weeks. Money estimate USD 500-900. Our 0.187 m2 minimum area is 20 % above its 0.156 m2.
- **Fit with our requirements:** ArduPilot matches. Wing loading unknown (mass unknown). Static margin unknown (the page only gives a 28 mm CG mark). Drop test unknown.
- **Main risk:** documented tilt-servo stall during transition.

### Phoenix dual-rotor tailsitter (flying wing), University of Toronto, 2019
- **Who did it:** Yilun Wu, Xintong Du, Rikky Duivenvoorden, Jonathan Kelly, arXiv 1810.03196. Open source on GitHub.
- **Source:** https://arxiv.org/pdf/1810.03196 (opened, full text read)
- **Evidence it worked:** partly flown. One-minute hover tracking and waypoint transitions at a commanded 1.25 m/s indoors; no cruise-speed forward flight shown.
- **Flown vehicle:** 650 g; airframe 200 g (foam, carbon tubes, printed parts); 21 cm per side (total span not stated); 2 motors (TMotor 2208, 8 in props, up to 500 g thrust each); 2 elevon servos; PX4-based custom software; about 20 min hover.
- **Hover thrust-to-weight:** about 1.5 (2 x 500 g on 650 g; my arithmetic from the paper's figures).
- **Cost to us:** VTOL-specific mass estimate 0-30 g (no tilt parts; the two motors double as cruise motors; only printed landing gear counted). Parts: 2 motors, 2 servos. Complexity low in hardware, high in control tuning. Build time estimate 2-3 weeks. Money estimate USD 400-700. Its wing is far smaller than our 0.187 m2, so this is a new design.
- **Fit with our requirements:** foam, carbon tube and printing match our build; a symmetric airfoil is used for hover, which is not stated to reach cl_max 0.75; static margin unknown; drop test unknown.
- **Main risk:** cruise transition not demonstrated; hover in wind.

## Comparison
| Approach | Mass (flown) | Parts | Complexity | Evidence | Static margin / drop test fit |
|---|---|---|---|---|---|
| TRE-tailsitter (TU Delft, 2025) | 489 g, 0.5 m | 2 motors, 4 servos, 2 tilt mechanisms | High (custom controller) | flown | about 4 % as flown (authors' CG choice, not a limit of the concept); drop test unknown |
| Rohr tiltwing (ETH, 2019) | 1.9 kg, 0.94 m | 3 motors, wing tilt, tail-prop tilt, aileron, elevator, rudder | High | flown | static margin unknown; drop test unknown |
| QUaRTM (Berkeley, 2022) | 850 g, no wing | 4 motors, hinges and springs, 0 servos | Low mechanism, wing integration untested | flown (wingless only) | not applicable (no wing); drop test not tested |
| MiniHawk-VTOL (hobby, 2021) | unknown, 0.8 m | 3 motors, 4 servos, printed nacelles | Medium-high | partly flown | static margin unknown; drop test unknown |
| Phoenix tailsitter (Toronto, 2019) | 650 g, span not stated | 2 motors, 2 servos | Low hardware, high tuning | partly flown | static margin unknown; drop test unknown |

## Gaps
- No source gave a static margin (except TRE's authors' CG) or a 0.3 m drop test for any candidate.
- No candidate is flown at 1470 g; nearest are TRE (489 g) and Rohr (1.9 kg). All scaled masses, money and build times are estimates.
- The VTOL-specific mass basis does not count up-sizing the shared motors for hover, so it favours TRE and Phoenix (whose motors double as cruise motors) over candidates with separate lift motors.
- Hover thrust-to-weight is not given for TRE, Rohr or MiniHawk.
- No stock ArduPilot or PX4 transition is shown except Rohr (PX4 hardware, custom controller).
- No passive tilt on a winged airframe was found.
- Lift-plus-cruise: only one example found, a 4.56 kg, 2.4 m QuadPlane with hover/loiter flight only, arXiv 2512.09343 (https://arxiv.org/html/2512.09343v2, opened; author Hyung-Jin Yoon); scale reference, not a candidate. About 1.5 kg lift-plus-cruise with flight evidence was not found.
- Not opened: the MiniHawk GitHub README, par.nsf.gov MiniHawk paper. Phoenix total span and Rohr wing area not found.
