# Concept B, tilt-rotor tailsitter flying wing

## What it is

A 1470 g tilt-rotor tailsitter flying wing for the DBF requirements: MTOW 1470 g, cruise 17 m/s, stall at or below 13.08 m/s. It is modelled on the TU Delft TRE tailsitter (arXiv 2503.02158). It uses no concept A parts (user decision D4). Two motors sit at the leading edge on tilting pivot blocks, two elevons give roll and pitch, and two trailing-edge fins double as landing feet.

Sources: [plan](../../plans/2026-11-30-new-plane.md), [winged VTOL concept](../../knowledge/approaches/winged-vtol-concept.md), [tiltrotor tailsitter mechanism](../../knowledge/approaches/tiltrotor-tailsitter-mechanism.md).

## Status

Fresh run: `plane validate designs/concept-b --tier all --format json` (2026-12-01). Result: 105 PASS, 32 SKIP, 0 FAIL. `accepted` is false, so `plane validate` exits 1.

| Item | Result |
|---|---|
| Counts | 105 PASS / 32 SKIP / 0 FAIL |
| Mass (T3.mass) | 1196 g vs MTOW 1470 g: PASS |
| Hover T/W (T3.hover_tw) | 2.27 (minimum 1.5): PASS |
| Stall (T3.stall) | 10.9 m/s (requirement at most 13.08 m/s): PASS |
| Static margin (T3.static_margin) | 8.6% MAC (target 5% to 15%): PASS |
| Hover moment (T2.hover_moment) | 0.00 N m: PASS |
| Drop test (T2.sim_drop_loads) | 6 PASS (ESCs, flight controller, receiver, GPS and airspeed mounts). 16 SKIP, one per joint, because the joint rating is a placeholder. |
| Joint loads (T2.joint_load) | 16 SKIP, one per joint, because the joint rating is a placeholder |
| FEA, pivot blocks (T2.fea_strength) | 4 PASS, safety factors 28.41 to 42.88 |
| Part 107 mass (T5.part107_mass) | 1196 g vs 24947 g: PASS |

The 32 SKIPs are the 16 joint-load and 16 drop-load checks above. `designs/concept-b/baseline.json` records these 32 known SKIPs for CI.

Not accepted until the bench tests in [test-list.md](test-list.md) are entered as sourced ratings.

## Key parts

| Part | Mass (g) | Sourced or placeholder |
|---|---|---|
| Motors, 2 x Cobra C-3510/20 Kv1000 | 141 each | Sourced: S12c C5 and Cobra chart (per plane.yaml comment) |
| Props, 2 x APC 10x4.7-SF | 15 each | Diameter sourced (B20 brief). Mass placeholder. |
| Battery, 3S LiPo | 320 | Placeholder. Capacity and mass not from source. |
| Tilt servos, 2 x metal-gear 9 g class | 14 each | Class from S12a A1. Mass estimate, placeholder. Model placeholder. |
| Elevon servos, 2 x EMAX ES08MD II | 12 each | Sourced: ELV retailer listing (per plane.yaml comment) |
| Flight controller | 25 | Placeholder. Model not picked. |
| ESCs, 2 x 30 A | 25 each | Placeholder. Class added by conductor. |
| Wing, hot-wired XPS | 233 | Placeholder. Scaled from 180 g (B21-3). |
| Carbon tube spar | 25 | Placeholder. |
| Pivot blocks, 2 x printed PETG | 35 each | Placeholder. S12a A1 estimate 25 to 45 g. |
| Elevons, 2 x XPS | 18 each | Placeholder (includes balance). |
| Receiver | 5 | Placeholder. |
| GPS | 20 | Placeholder. |
| Airspeed sensor | 8 | Placeholder. |
| Fins, 2 x | 20 each | Placeholder. |

## Placeholders

Every value below is marked "placeholder - not from source" or `rating_basis: placeholder` in `plane.yaml`. Grep count: 58 lines. Two are prose (the header line 8 and the notes line 329). The other 56 hold the 58 values below. Some lines hold more than one value, so there is one line here per component and field.

Materials:
- `xps-foam` | notes | density
- `carbon-tube` | notes | diameter
- `carbon-tube` | notes | density

Wing:
- `wing` | geometry.lifting_surface.airfoil | reflexed flying-wing airfoil (name)
- `wing` | geometry.lifting_surface.thickness_ratio | 0.15
- `wing` | mass_g | 233

Carbon spar:
- `wing_spar` | geometry | radius 5, length 990
- `wing_spar` | position | x = 105
- `wing_spar` | mass_g | 25
- `wing_spar` | manufacturing.part_number | carbon tube 10 mm OD

Elevons:
- `elevon_r`, `elevon_l` | geometry | chord 50, span 380, thickness_ratio 0.2
- `elevon_r`, `elevon_l` | mass_g | 18 each (includes balance)
- `elevon_r`, `elevon_l` | geometry.lifting_surface.airfoil | flat

Elevon servos:
- `elevon_servo_r`, `elevon_servo_l` | geometry | box 23 x 12 x 24
- `elevon_servo_r`, `elevon_servo_l` | position | y = +-200

Pivot blocks:
- `pivot_block_r`, `pivot_block_l` | mass_g | 35 each
- `pivot_block_r`, `pivot_block_l` | geometry | box 30 x 24 x 30

Motors and props:
- `motor_r`, `motor_l` | geometry | body cylinder radius 17.5, length 40
- `prop_r`, `prop_l` | geometry | disc thickness 10 mm
- `prop_r`, `prop_l` | mass_g | 15 each

Tilt servos:
- `tilt_servo_r`, `tilt_servo_l` | mass_g | 14 each
- `tilt_servo_r`, `tilt_servo_l` | geometry | box 23 x 12 x 24
- `tilt_servo_r`, `tilt_servo_l` | manufacturing.part_number | model (9 g class metal-gear)

ESCs:
- `esc_r`, `esc_l` | mass_g | 25 each
- `esc_r`, `esc_l` | geometry | box 45 x 25 x 8
- `esc_r`, `esc_l` | manufacturing.part_number | 30 A ESC (model)

Battery:
- `battery` | mass_g | 320
- `battery` | manufacturing.part_number | capacity

Flight controller:
- `flight_controller` | mass_g | 25
- `flight_controller` | geometry | box 36 x 36 x 8
- `flight_controller` | manufacturing.part_number | model

Receiver, GPS, airspeed:
- `receiver` | mass_g | 5
- `receiver` | geometry | box 25 x 15 x 6
- `receiver` | manufacturing.part_number | model
- `gps` | mass_g | 20
- `gps` | geometry | box 25 x 25 x 8
- `gps` | manufacturing.part_number | model
- `airspeed` | mass_g | 8
- `airspeed` | geometry | box 20 x 10 x 8
- `airspeed` | manufacturing.part_number | model

Fins:
- `fin_r`, `fin_l` | geometry | size 110 x 240
- `fin_r`, `fin_l` | mass_g | 20 each

Joint ratings (`attachments`, `rated_load_n` with `rating_basis: placeholder`, or a "rating placeholder" description):
- `wing-spar` | rated_load_n | 60 N
- `block-r` | rated_load_n | 60 N
- `block-l` | rated_load_n | 60 N
- `tilt-r` | rated_load_n | 40 N (floor)
- `tilt-l` | rated_load_n | 40 N (floor)
- `prop-r` | rated_load_n | 30 N
- `prop-l` | rated_load_n | 30 N
- `tilt-servo-r` | rated_load_n | 20 N
- `tilt-servo-l` | rated_load_n | 20 N
- `elevon-r` | rated_load_n | 15 N
- `elevon-l` | rated_load_n | 15 N
- `elevon-servo-r` | rated_load_n | 20 N
- `elevon-servo-l` | rated_load_n | 20 N
- `battery-bay` | rated_load_n | 80 N
- `fin-r` | rated_load_n | 80 N
- `fin-l` | rated_load_n | 80 N

## Open items

**(a) Bench tests.** The 16 joints with placeholder ratings are listed in [test-list.md](test-list.md), with a test method and pass target for each. Also one tape confirmation test on XPS (12.5 N). These are physical tests and need the user.

**(b) Placeholder groups and what replaces them:**
- XPS density and carbon tube diameter and density: a supplier datasheet or a weighed offcut.
- Wing airfoil name, thickness ratio and mass: airfoil choice (design decision), then weigh the hot-wired part.
- Carbon spar geometry, position and mass: weigh the purchased tube; position depends on the spar bay in the wing.
- Elevon chord, span, thickness, airfoil and mass: design decision, then weigh the hot-wired parts.
- Elevon servo box and position: measure the purchased servo; position follows the wing bay layout.
- Pivot block mass and box: weigh the printed block; a print-size decision.
- Motor body cylinder: measure the purchased Cobra C-3510/20.
- Prop disc thickness and mass: weigh the purchased APC prop.
- Tilt servo mass, box and model: purchase decision (9 g metal-gear class), then weigh and measure it.
- ESC mass, box and model: purchase decision (30 A class), then weigh and measure it.
- Battery capacity, mass and box: purchase decision (3S pack), then weigh it.
- Flight controller model, mass and box: purchase decision (ArduPilot-capable wing FC), then weigh and measure it.
- Receiver, GPS and airspeed mass, box and model: purchase decisions, then weigh and measure each.
- Fin size and mass: design decision, then weigh the laser-cut part.
- Joint ratings (16 joints): bench tests in [test-list.md](test-list.md). Enter results as sourced ratings.

**(c) Reviews:**
- [reviews/2026-11-30-new-plane-r4.md](../../reviews/2026-11-30-new-plane-r4.md)
- [reviews/2026-12-01-new-plane-r5.md](../../reviews/2026-12-01-new-plane-r5.md)
- [reviews/2026-12-01-concept-b-followups-r6.md](../../reviews/2026-12-01-concept-b-followups-r6.md)
