---
id: tiltrotor-tailsitter-mechanism
problem: How others built the motor tilt mount and tilt servo, autopilot support, and two-motor propulsion for a 1470 g tilt-rotor tailsitter flying wing (concept B, TRE-style).
asked_by: plans/2026-11-30-new-plane.md S12
retrieved: 2026-11-30
---

Nothing here picks an approach. Row order is evidence order, not a recommendation. Mass figures marked "estimate" are mine; "unknown" and "none found" mean the opened sources did not say.

Our validator needs for (a): joints carry 3 g landing x 1.5 ultimate; printed PETG peak stress at most 12.6 MPa; no clipping across the full tilt range (checked every 15 deg). No source below gives joint loads or stresses; every such check is ours to compute.

## Approaches found

### (a) Motor tilt mount and tilt servo

#### A1. Printed pivot block on two 693ZZ bearings, one servo per motor, ball-link pushrod (hwurzburg TVBS and tilt-tri builds)
- **Who did it:** forum user hwurzburg (ArduPilot forum): C1 Chaser TVBS, Wing Wing Z-84 TVBS (about 650 g all-up), AR Pro Wing tilt-tricopter, AtomRC Dolphin (3D printed PETG mounts).
- **Source:** https://discuss.ardupilot.org/t/60945 (Z-84 build guide); also https://discuss.ardupilot.org/t/55917 (C1 Chaser), https://discuss.ardupilot.org/t/79697 (AR Pro Wing), https://discuss.ardupilot.org/t/111745 (Dolphin).
- **Evidence it worked:** flown by the author. Z-84: VTOL takeoff and landing, about 10 A in hover on 4S, about 45 min with a 3000-3500 mAh Li-ion pack. States the printed pivot block breaks first, not the wing mount, when crashed. No tilt torque, mount mass or joint load figures given.
- **Hardware as listed:** 2 x 3x8x4 mm bearings per motor (4 listed for the Z-84), 3 mm bolts as pivots, one ball link plus quick link from servo arm; servo EMAX ES-09MD (9 g class) on Z-84 and C1; 9 g metal-gear digital on Dolphin. The C1 build used 10x10 mm carbon tubes 200 mm long to hold the mounts to the wing; the AR Pro Wing used 300 mm tubes. Motors on these are 2204 class on 6-inch props, 2806.5 on 9-inch (AR Pro), all well under our load.
- **Tilt range:** servo set for plus/minus 45 deg or 0-90 deg per the author; ArduPilot TVBS note asks for at least 45 deg either side, 60 deg preferred.
- **Cost to us:** mount mass unknown (estimate 25-45 g per side for printed block, bearings, bolts, pushrod, not including servo; 9 g servo class about 9-14 g each, estimate). Parts per side: 1 printed block, 2 bearings, 1-2 bolts, 1 ball link, 1 servo. Print and fit about 1-2 days per pair (estimate). Our 1470 g needs about 1100 g thrust per motor, far above these 6-inch 2204-class builds, so servo and block sizing is not proven at our load.
- **Fit with our requirements:** closest flown ArduPilot analog of our layout (two wing motors, elevons, no tail). Joint strength vs 3 g x 1.5 and PETG 12.6 MPa: unverified, we must compute.

#### A2. Printed mount, no bearings, cheapest 9 g servo (hwurzburg MiniTalon, 2.2 kg tilt-tricopter)
- **Who did it:** hwurzburg, ArduPilot forum, 2.2 kg MiniTalon converted to tilt-tricopter.
- **Source:** https://discuss.ardupilot.org/t/38840 (post 119, opened via the post JSON).
- **Evidence it worked:** flown. Author says there is some slop and imprecision but ArduPilot copes; he flew in 15 mph wind with gusts to 20 and saw yaw wag from over-tuning, and planned to add bearings and a smoother double-ball-bearing servo for a tighter tune and durability. Vehicle mass 2.2 kg; the author says a fresh build would be about 1.8 kg.
- **Cost to us:** lowest part count of any option (print plus one cheap servo per side, no bearings). Mass unknown. The slop it reports is the known cost: a tighter tune is limited.
- **Fit with our requirements:** same 1-2 kg band as ours; slop makes the "no clipping" check less certain because real travel differs from commanded. Joint loads unknown.

#### A3. Custom printed yoke with servo-holding vectoring mechanism glued into wing/boom (iampete, FT Bronco TVBS, under 1 kg)
- **Who did it:** forum user iampete, FT Bronco thrust-vectored belly sitter.
- **Source:** https://discuss.ardupilot.org/t/30433
- **Evidence it worked:** flown, hover about 3-4 min on a 4S 1800 mAh pack; 2 x RS2205 2600 kv with 5045 three-blade props. Known failure: two Power HD 1810MG vectoring servos lost metal gears (3 stripped) and one had a burnt driver; author says the vectoring mechanism loads the servos heavily, suggests a larger servo and notes the 3D printed yoke held up. He also says a weaker yoke might protect servos, and that hover yaw in wind was weak.
- **Cost to us:** mass unknown. Evidence of servo failure at under 1 kg all-up is the main cost signal: at our 1470 g servos need more margin, size unknown.
- **Fit with our requirements:** warning example for servo sizing and gear type (metal gears stripped in crashes). Not a design to copy; no loads given.

#### A4. TRE-tailsitter custom printed tilt mechanism, servo at leading edge (TU Delft)
- **Who did it:** Ma, Smeur, de Croon, TU Delft.
- **Source:** https://arxiv.org/pdf/2503.02158 (full text read)
- **Evidence it worked:** flown outdoors and wind-tunnel tested at 15 m/s with tilts tested at 0, 18.9, 37.8 and 63 deg. Maximum tilt 63 deg. Servo model in the controller: time constant 3.25 ms and rate limit 12.54 rad/s (about 718 deg/s). The mechanism is described as a customized 3D print (Fig. 3, image only); servo model, torque, bearing type, mount mass: not stated in the text.
- **Cost to us:** unknown for the mount; vehicle total is 489 g, so mount and servos are a small part of 489 g, scaled to 1470 g is an estimate only (servo and block roughly 3x heavier by simple mass scaling, estimate).
- **Fit with our requirements:** same layout as concept B at one-third mass. Tilt range 63 deg gives margin over the 45 deg minimum ArduPilot docs ask for; our 15 deg check steps (0, 15, ..., 60) fit inside it, but 63 deg itself is not a multiple of 15.

#### A5. Four-bar tilt linkage vs zero-torque nacelle (MiniHawk-VTOL), repo note
- **Who did it:** Steve Carlson, Hackaday.io.
- **Source:** https://hackaday.io/project/175286-minihawk-vtol (opened in S12 rework: confirms servo static torque in hover and transition trouble); also repo note knowledge/diy-projects/minihawk-tilt-rotor-vtol.md.
- **Evidence it worked:** partly flown. Original four-bar linkage put static torque on the servos and they stalled in transition; fixed by a redesigned zero-torque nacelle. Other failures from the note: hinge pins worked loose from vibration (glue or knurl them), props struck nacelles until servo endpoints were set, servos stalled at hard stops.
- **Cost to us:** extra print iteration (one redesign). Mass unknown.
- **Fit with our requirements:** lessons directly relevant to the no-clipping check and servo stall; no numbers.

#### Comparison (a)
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| A1 printed block, 693ZZ bearings, ball-link, 9 g servo | unknown (estimate 35-60 g per side with servo) | block, 2 bearings, bolts, link, servo | low-medium | flown at about 650 g to 2 kg, builds documented |
| A2 printed block, no bearings, cheap 9 g servo | unknown | block, link, servo | lowest | flown at 2.2 kg, slop reported |
| A3 printed yoke with servo holder (Bronco) | unknown | yoke, servo holder, servo | medium | flown under 1 kg, servo gear failures |
| A4 TRE custom print, 63 deg tilt | unknown | not stated | not stated | flown at 489 g, wind-tunnel tested |
| A5 zero-torque nacelle (MiniHawk) | unknown | printed nacelle, servo | medium | partly flown, stall fixed by redesign |

### (b) Autopilot support

#### B1. ArduPilot Plane, Q_TAILSIT_ENABLE=1, Q_FRAME_CLASS=10, vectored twin-motor tailsitter
- **Who did it:** ArduPilot dev team documentation; forum builders (TVBS).
- **Source:** https://ardupilot.org/plane/docs/guide-tailsitter.html and https://ardupilot.org/plane/docs/tilt-rotor-tips.html
- **Status:** ArduPilot: SUPPORTED as stock firmware. The docs call tilting designs "vectored tailsitters" and say a dual-motor vectored tailsitter ("TVBS") is just a twin-motor vectored belly sitter. Parameters: Q_TAILSIT_ENABLE=1, Q_FRAME_CLASS=10, Q_TAILSIT_MOTMX=0, tilt outputs SERVOn_FUNCTION 75 (left) and 76 (right), throttle outputs 73 and 74; Q_TILT_TYPE is ignored by tailsitters and the servos must be continuous output. Q_A_ANGLE_BOOST must be disabled on vectored tailsitters (doc warns of a crash if not). Elevons stay under the normal fixed-wing elevon setup. A forum post (https://discuss.ardupilot.org/t/114734) shows a user with elevons 77/78, tilts 75/76, throttles 73/74 on ArduPlane 4.4.4 and Q_FRAME_TYPE=1; the problem there was PreArm errors "on disabled channel" with output assignment, which were not resolved in the first post I read.
- **Transition and hover tuning (docs):** Q_TAILSIT_ANGLE sets the pitch angle at which the controller hands over (60 deg means switch at 30 deg above horizon); Q_TAILSIT_RAT_FW and Q_TAILSIT_RAT_VT set the pitch rates; Q_TAILSIT_ANG_VT for back transition; Q_TAILSIT_THR_VT lowers throttle during back transition; hover uses Q_A_RAT_x copter gains, forward flight uses RLL_RATE and PTCH_RATE gains; Q_TRIM_PITCH fixes hover pitch drift. Q_TAILSIT_VHGAIN (typical about 0.8) and Q_TAILSIT_VFGAIN (typical about 0.2) set how much vectoring is used in hover and forward flight, combined with elevon MIXING_GAIN. Tilt travel: at least 45 deg each side, 60 deg preferred; with less the aircraft skids on takeoff. Pre-arm and mode-switch caution: switching to QHOVER disarmed forces motors forward, risk of prop strike on belly-sitters.
- **Limits:** a forum reply (https://discuss.ardupilot.org/t/92932) says ArduPlane assumes independent tilt of each motor. Docs say tailsitters need a continuous-output servo; CG matters in the extra dimension in hover.
- **Evidence it worked:** many flown TVBS builds on the forum (Z-84 about 650 g, Bronco under 1 kg, C1 Chaser, Dolphin); no published 1.5 kg tilt-tailsitter found.
- **Cost to us:** firmware parameter work, 6 outputs minimum (2 tilt, 2 throttle, 2 elevon), flight-controller choice only needs 6-7 outputs per the builds. Build time for tuning unknown.
- **Fit with our requirements:** only stock path found for our layout.

#### B2. PX4 tailsitter (Duo or Quad) and PX4 tiltrotor type
- **Who did it:** PX4 dev team documentation.
- **Source:** https://docs.px4.io/main/en/frames_vtol/tailsitter.html and https://docs.px4.io/main/en/frames_vtol/tiltrotor.html
- **Status:** PX4: NOT DOCUMENTED for a two-motor tailsitter with tilting motors. The tailsitter page describes a "Duo" as a two-rotor VTOL using elevons to flip into forward flight, and a Quad, with no mention of tilting rotors or vectored thrust, and builds listed are Caipiroshka (Duo) and others. The tiltrotor page describes rotors that swivel 90 deg between multicopter and fixed-wing roles and lists Convergence and ZMO builds, not tailsitters. I could not open source code or an airframe list (github is not an allowed host), so I cannot rule it out: treat as "not supported per docs, source unknown".
- **Docs on tuning:** the page says Duo tailsitters are aerodynamically much more complex in hover and much harder to tune for hover and transition than Quad tailsitters.
- **Evidence it worked:** for fixed-motor Duo tailsitters: video links on the page (Caipiroshka, Woshark). For tilting twin: none found.
- **Cost to us:** would need custom code; build time very large (estimate).
- **Fit with our requirements:** does not cover a tilting layout; elevon-only Duo only.

#### B3. Paparazzi INDI + WLS custom controller (TRE-tailsitter)
- **Who did it:** TU Delft (Ma, Smeur, de Croon).
- **Source:** https://arxiv.org/pdf/2503.02158
- **Status:** neither ArduPilot nor PX4; runs Paparazzi on a Pixracer R15 (Pixracer is also an ArduPilot target; port not found).
- **Evidence it worked:** outdoor waypoint tracking at 16 m/s with transitions, wind 6.7 m/s with gusts. The controller prioritises rotor tilt in vertical flight and elevons in forward flight, with weights scheduled on pitch angle.
- **Cost to us:** research code, not available as stock firmware; unknown porting effort.
- **Fit with our requirements:** proof of the layout only.

#### Do elevons need large hover deflection, or does motor tilt carry hover control?
- ArduPilot docs: non-vectored tailsitters rely on large control surfaces for hover authority; vectored thrust "gives much higher control authority". Typical Q_TAILSIT_VHGAIN about 0.8 shifts most hover control to tilt but is combined with elevon mixing, so elevons still move in hover.
- TRE paper: wind tunnel at 15 m/s shows tilt is stronger for pitch at 50 and 70 percent throttle while elevons give useful pitch only at low throttle (0-30 percent), and elevons are stronger for roll. The controller weights tilt over elevon in vertical flight. In the paper the E-tailsitter (elevon only) failed by elevon saturation in a windy transition; the tilt-rotor completed it by mostly using tilt.
- Net for elevon setup (not a choice): elevons can stay on normal fixed-wing mixing with ArduPilot, and tilt carries hover pitch; roll in hover (which is body yaw about the nose-up axis) is not stated in the ArduPilot page except through differential thrust. Whether elevons need a large hover throw: "unknown", no number found.

#### Comparison (b)
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| ArduPilot Q_TAILSIT_ENABLE=1, CLASS=10 (supported) | none beyond hardware | 2 tilt, 2 throttle, 2 elevon outputs | medium (tuning) | many flown forum builds |
| PX4 Duo tailsitter / tiltrotor (tilting twin not documented) | n/a | n/a | high (custom) | none for tilting twin |
| Paparazzi INDI (TRE) | n/a | custom controller | high | flown, 489 g |

### (c) Two-motor propulsion, hover T/W at least 1.5 at 1470 g

Arithmetic checked: 1470 g x 1.5 = 2205 g total thrust; divided by 2 motors = 1102.5 g per motor (so "about 1100 g" is correct; per motor 10.8 N). In newtons: 14.42 N x 1.5 = 21.6 N total, 10.8 N each. At 1.5 T/W hover throttle in a thrust-matched setup is about 67 percent of maximum; the usable max also drops with voltage sag, so a design margin is advisable (not computed here).

Rework 3: the Cobra manufacturer chart for the C-3510/20 was opened and gives four combinations that meet 1102.5 g per motor (C5-C7 below). C1-C4 are earlier forum and paper data and do not meet it.

What the opened sources do give:

#### C1. Mini-quad motors on 6-inch props, 4S (hwurzburg Z-84 and C1 TVBS)
- **Who did it:** hwurzburg.
- **Source:** https://discuss.ardupilot.org/t/60945 and https://discuss.ardupilot.org/t/55917
- **Evidence it worked:** Z-84 about 650 g: two 2204/2300 kv motors, 20 A ESCs, Gemfan 6x4 props, 4S, 10 A hover, hovers at about 17 percent stick. Static thrust: not given.
- **Cost to us:** scaling to 1470 g is an estimate only: with simple momentum scaling (power per thrust at same disk loading) hover current would be roughly 3.4 times larger, about 34 A on 4S (estimate), and the props must be larger to hold disk loading. Does not meet 1100 g per motor: no thrust data, 2204 class is far lower than needed.
- **Fit with our requirements:** below needed thrust; shows the layout's electrical scale only.

#### C2. 2205-class 2600 kv on 5045 props, 4S (iampete FT Bronco)
- **Who did it:** iampete.
- **Source:** https://discuss.ardupilot.org/t/30433
- **Evidence it worked:** under 1 kg all-up, 2 x 40 A ESCs, 4S needed to take off, hover 3-4 min on 1800 mAh. Thrust figure: not given.
- **Cost to us:** hover endurance short; thrust unknown, so cannot show 1100 g per motor. 4S minimum noted by the author.
- **Fit with our requirements:** battery implication: 4S, 40 A-class ESCs even at 1 kg; at 1470 g expect larger.

#### C3. 2806.5 1300 kv and 9x5 props on 4S, 2 motors tilt (AR Pro Wing tilt-tricopter)
- **Who did it:** hwurzburg.
- **Source:** https://discuss.ardupilot.org/t/79697
- **Evidence it worked:** flown, 35 A ESCs, 4S 7000 mAh Li-ion (only about 4500 mAh usable with VTOL landing); cruise 30 mph at 6.5 A. Static thrust: not given. Mass of the aircraft: not given.
- **Cost to us:** this is a three-motor tilt-tri, not our layout; motor class and 9-inch prop are the nearest size found, but no thrust number.
- **Fit with our requirements:** candidate size class to look up in a thrust table; not verified.

#### C4. T-Motor 2208 with 8 inch props, 500 g each (Phoenix, Toronto)
- **Who did it:** Wu, Du, Duivenvoorden, Kelly.
- **Source:** https://arxiv.org/pdf/1810.03196 (opened in S12 rework: twin TMotor 2208-18 1100 Kv, max 500 g thrust each).
- **Evidence it worked:** hover at 650 g, T/W about 1.5 with 500 g each (my arithmetic).
- **Cost to us:** this combination gives 500 g per motor, less than half our 1100 g. Excluded by thrust.
- **Fit with our requirements:** does not meet; listed only to show the shortfall.

#### C5. Cobra C-3510/20 Kv 1000 with APC 10x5-E, 3S (manufacturer table)
- **Who did it:** Cobra Motors (Innov8tive Designs), published static test chart.
- **Source:** https://www.innov8tivedesigns.com/images/specs/Cobra_3510-20_Specs.htm (opened; motor spec on https://www.cobramotorsusa.com/motors-3510-20.html).
- **Evidence it worked:** manufacturer static data, 11.1 V: 1105 g at 17.48 A (194 W). Motor mass 141 g (per motor), max continuous 32 A, resistance 0.040 ohm, no-load 1.06 A at 14 V, 470 W max on 4S per the chart.
- **Per-motor arithmetic:** need 1102.5 g; 1105 g meets it with 2.5 g (0.2 percent) margin only. Current 17.48 A of 32 A max (55 percent), so electrical headroom is large but thrust headroom is almost none. Two motors: 2210 g, 34.96 A total at full throttle on 3S (estimate: battery must supply about 35 A plus avionics, voltage sag lowers thrust).
- **Cost to us:** 2 motors = 282 g. A 3S pack with at least 35 A continuous. Props 10 in: check wing clearance and tilt sweep.
- **Fit with our requirements:** meets only just; the lightest passing option in this chart, hover at 1.5 T/W means full throttle.

#### C6. Cobra C-3510/20 Kv 1000 with APC 10x6-E, 3S (manufacturer table)
- **Source:** https://www.innov8tivedesigns.com/images/specs/Cobra_3510-20_Specs.htm (opened).
- **Evidence it worked:** 1166 g at 18.77 A (208.3 W) at 11.1 V. Motor 141 g, 32 A max continuous.
- **Per-motor arithmetic:** 1166 vs need 1102.5 g = 63.5 g margin (5.8 percent); two motors 2332 g, 37.5 A total (estimate for pack sizing). Current at 59 percent of max.
- **Cost to us:** 282 g for two motors; same pack class as C5.
- **Fit with our requirements:** meets with small thrust margin. Same motor and prop diameter as C5, only pitch differs.

#### C7. Cobra C-3510/20 Kv 1000 with MAS 10x5x3 (three-blade), 3S, and APC 10x4.7-SF as the high-margin case
- **Source:** https://www.innov8tivedesigns.com/images/specs/Cobra_3510-20_Specs.htm (opened).
- **Evidence it worked:** MAS 10x5x3: 1186 g at 18.08 A (200.7 W) at 11.1 V, margin 83.5 g (7.6 percent). APC 10x4.7-SF: 1360 g at 23.21 A (257.6 W), margin 257.5 g (23 percent), current 73 percent of the 32 A max. Motor 141 g.
- **Cost to us:** same 282 g pair. The 10x4.7-SF case draws 46.4 A for two (estimate), but gives hover margin well above the target.
- **Fit with our requirements:** both meet; the SF prop trades current for margin. Static data only, forward-flight cruise efficiency not given.

#### Comparison (c)
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| Mini-quad 2204 on 6 inch, 4S | not stated | 2 motors, 2 ESC 20 A | low | flown at 650 g; thrust not given |
| 2205 2600 kv on 5045, 4S | not stated | 2 motors, 2 ESC 40 A | low | flown under 1 kg; thrust not given |
| 2806.5 1300 kv on 9x5, 4S | not stated | 2 tilt motors and 35 A ESCs | medium | flown, thrust not given |
| T-Motor 2208 on 8 inch | not stated | 2 motors | low | 500 g each, below need |
| Cobra C-3510/20 + APC 10x5-E, 3S | 141 g per motor | 2 motors, 2 ESC 20-35 A | low | maker table: 1105 g at 17.48 A (barely meets) |
| Cobra C-3510/20 + APC 10x6-E, 3S | 141 g per motor | same | low | maker table: 1166 g at 18.77 A |
| Cobra C-3510/20 + MAS 10x5x3, 3S | 141 g per motor | same | low | maker table: 1186 g at 18.08 A |
| Cobra C-3510/20 + APC 10x4.7-SF, 3S | 141 g per motor | same | low | maker table: 1360 g at 23.21 A |

## Gaps
- (c) Only one motor family (Cobra C-3510/20, 3S, chart at 11.1 V only; 4S rows not in the table I read) is covered. Other manufacturers (T-Motor other models, Scorpion, KDE) were not looked up; www.rcbenchmark.com was refused earlier (403). Thrust values are static bench data, not in-wing; no motor temperature or duration data. Pack sizing figures (about 35-46 A total) are my estimate from the table currents. Earlier-blocked hosts store.tmotor.com and github.com were skipped by instruction.
- (a) No servo torque, mount mass, hinge load or tilt-axis stress was found for any build. TRE does not state servo model or mount mass in the text read (Fig. 3 is an image). The PETG 12.6 MPa and 3 g x 1.5 joint checks must be computed from our own geometry.
- (b) PX4 status for a tilting twin tailsitter is "not documented"; the source tree was not opened. ArduPilot hover-elevon deflection size: not found.
- ArduPilot TVBS forum thread (https://discuss.ardupilot.org/t/15302, 2639 posts) was opened only for the first posts; later posts may hold hover and mount details.
- Arxiv searches for other tilt-tailsitter papers returned no usable list (only the TRE paper and one swashplateless coaxial paper title).
