# Concept B, tilt-rotor tailsitter flying wing

## What it is

A tilt-rotor tailsitter flying wing for the DBF requirements: current design mass 1121 g (MTOW requirement 1470 g), cruise 17 m/s, stall at or below 13.08 m/s. It is modelled on the TU Delft TRE tailsitter (arXiv 2503.02158). It uses no concept A parts (user decision D4). Two motors sit at the leading edge on tilting pivot blocks, two elevons give roll and pitch, and two trailing-edge fins double as landing feet.

Sources: [plan](../../plans/2026-11-30-new-plane.md), [winged VTOL concept](../../knowledge/approaches/winged-vtol-concept.md), [tiltrotor tailsitter mechanism](../../knowledge/approaches/tiltrotor-tailsitter-mechanism.md).

## Status

Fresh run: `plane validate designs/concept-b --tier all --format json` (B54, 2026-12-02, after the AD2 yoke fix and the 7 mm motor-plate fallback). Result: 123 PASS, 46 SKIP, 0 FAIL. `accepted` is false, so `plane validate` exits 1.

| Item | Result |
|---|---|
| Counts | 123 PASS / 46 SKIP / 0 FAIL |
| Mass (T3.mass) | 1121 g vs MTOW 1470 g: PASS |
| Hover T/W (T3.hover_tw) | 2.44 (minimum 1.5): PASS |
| Stall (T3.stall) | 10.5 m/s (requirement at most 13.08 m/s): PASS |
| Static margin (T3.static_margin) | 8.7% MAC (target 5% to 15%): PASS |
| Lateral CG (T3.lateral_cg) | 0.2% of span offset (limit 2%): PASS (was 0.0% before the GPS moved to y -120, B44) |
| Hover moment (T2.hover_moment) | 0.07 N m: PASS |
| Drop test (T2.sim_drop_loads) | 6 PASS (ESCs, flight controller, receiver, GPS and airspeed mounts). 23 SKIP, one per joint, because the joint rating is a placeholder. |
| Joint loads (T2.joint_load) | 6 PASS (the same six mounts). 23 SKIP, one per joint, because the joint rating is a placeholder. |
| FEA, pivot blocks and yokes (T2.fea_strength) | 8 PASS. Pivot blocks: landing SF 20.61 to 23.95, thrust SF 4.0 to 5.77. Yokes (7 mm motor plate): landing SF 3.42 (left) and 3.52 (right), thrust SF 5.71 and 6.2. The yoke landing SF was 0.85 and 0.88 at 5 mm, so the plate was made 7 mm deep (fallback in AD2). |
| Part 107 mass (T5.part107_mass) | 1121 g vs 24947 g: PASS |

The 46 SKIPs are the 23 joint-load and 23 drop-load checks above (the B54 additions are the two 693ZZ press-fits and the motor-mount bolts on each side). `designs/concept-b/baseline.json` records these 46 known SKIPs for CI.

Not accepted until the bench tests in [test-list.md](test-list.md) are entered as sourced ratings.

## Key parts

| Part | Mass (g) | Sourced or placeholder |
|---|---|---|
| Motors, 2 x Cobra C-3510/20 Kv1000 | 141 each | Sourced: Cobra chart |
| Props, 2 x APC 10x4.7-SF | 11.9 each | Sourced: [APC](https://www.apcprop.com/product/10x4-7sf/) |
| Battery, Gens Ace 2200 mAh 3S 25C (Deans) | 166 (+-20) | Sourced: [GensTattu](https://www.genstattu.com/gens-ace-2200mah-3s-25c-11-1v-g-tech-lipo-battery-pack-with-deans-plug/) |
| Tilt servos, 2 x EMAX ES3059MD | 12 each | Sourced: [EMAX](https://emaxmodel.com/servo-detail-dark.html?servo=emax-es3059md-12g-metal-digital-actuator-for-rc-model-and-robot-pwm-actuator) |
| Elevon servos, 2 x EMAX ES08MD II | 12 each | Sourced: ELV retailer listing |
| Flight controller, Holybro Kakute H7 Wing | 28 | Sourced: [ArduPilot](https://ardupilot.org/plane/docs/common-kakuteh7wing.html) |
| ESCs, 2 x Cobra 40 A | 48.4 each | Sourced: [Cobra 40 A](https://www.cobramotorsusa.com/esc-40amp.html) |
| Wing, hot-wired XPS | 233 | Placeholder |
| Carbon tube spar | 25 | Placeholder |
| Pivot blocks, 2 x printed PETG | 35 each | Placeholder |
| Elevons, 2 x XPS | 18 each | Placeholder |
| Receiver | 5 | Placeholder |
| GPS, Holybro M10 GPS V2 | 36.8 | Sourced: [Holybro](https://holybro.com/products/m9n-m10-gps-v2) |
| Airspeed sensor, Holybro I2C (MS5525DSO) | 4.1 | Sourced: [Holybro](https://holybro.com/products/digital-air-speed-sensor-standard) |
| Pitot tube with tubing | 20.9 | Placeholder, derived from the DLVR kit page |
| Fins, 2 x | 20 each | Placeholder |

Sources, sizes and placement reasons: see the comments in plane.yaml and knowledge/approaches/concept-b-part-masses.md.

## Placeholders

Every value still marked "placeholder - not from source" (or `rating_basis: placeholder`) in `plane.yaml` falls in one of the groups below. Each line says what is still a placeholder and what would replace it. The receiver mass still needs a maker site, so it is weighed by hand.

- **Materials:** XPS density and carbon tube diameter and density. Replace with a supplier datasheet or a weighed offcut.
- **Battery:** none; sourced (Gens Ace 2200 mAh 3S 25C, 166 g +-20 g). Weigh the real pack.
- **Receiver:** mass (5 g), box and model. Replace with a purchase decision, then weigh and measure.
- **GPS:** none; mass and box are sourced.
- **Airspeed and pitot:** airspeed box is real size (25 x 17 x 13 mm, S17); pitot rating and derived mass (20.9 g). Weigh them.
- **Tilt servos:** box (23 x 12 x 24). Mass and model are sourced (ES3059MD); torque at 6 V is not published, so test it.
- **Elevon servos:** box (23 x 12 x 24) at x = 125 and y = +-200 (glued into a foam pocket; pushrod to the elevon horn). Replace by measuring the purchased servo; position follows the wing bay layout.
- **Wing and spar:** airfoil name, thickness ratio 0.15, wing mass (233 g), spar geometry, spar position (x = 105), spar mass (25 g) and tube part number. Replace with an airfoil choice (design decision) and weighing the hot-wired wing; weigh the purchased tube, and fix the position from the spar bay.
- **Elevons:** chord, span, thickness ratio (0.2), flat airfoil and mass (18 g, includes balance). Replace with a design decision, then weigh the hot-wired parts.
- **Pivot blocks:** mass (35 g) and box (30 x 24 x 30). Replace by weighing the printed block; the print size is a decision.
- **Motors and props:** motor body cylinder (radius 17.5, length 40) and prop disc thickness (10 mm). Replace by measuring the Cobra C-3510/20. Prop mass is sourced (11.9 g).
- **ESCs:** none. Mass, model and box size (64 x 26 x 13) are sourced from the Cobra 40 A page.
- **Fins:** size (110 x 240) and mass (20 g). Replace with a design decision, then weigh the laser-cut part.
- **Joint ratings (23 joints):** `rated_load_n` with `rating_basis: placeholder`. Replace with bench tests in [test-list.md](test-list.md) and enter the results as sourced ratings.

The flight controller has no placeholder left (Kakute H7 Wing, sourced above).

To list every placeholder line in the design file:

```
grep -n -i placeholder designs/concept-b/plane.yaml
```

## Open items

**(a) Bench tests.** The 23 joints with placeholder ratings (plus two ball-link pop-off tests) are listed in [test-list.md](test-list.md), with a test method and pass target for each. Also one tape confirmation test on XPS (12.5 N). These are physical tests and need the user.

**(b) Placeholder groups:** see the Placeholders section above.

**(c) Reviews:**
- [reviews/2026-11-30-new-plane-r4.md](../../reviews/2026-11-30-new-plane-r4.md)
- [reviews/2026-12-01-new-plane-r5.md](../../reviews/2026-12-01-new-plane-r5.md)
- [reviews/2026-12-01-concept-b-followups-r6.md](../../reviews/2026-12-01-concept-b-followups-r6.md)
- [reviews/2026-12-01-overnight-r8.md](../../reviews/2026-12-01-overnight-r8.md)

**(d) Foam pocket wall.** Elevon servo pockets: about 0.1 mm of foam per skin by estimate (24 mm servo in a ~24.2 mm section, R12's thickness calculation in reviews/2026-12-01-morning-r12.md). No published minimum wall found (knowledge/approaches/foam-pocket-wall.md, S19). One Flite Test build leaves 1/16 in of the servo sticking out of the pocket and seals servos with hot glue, so servos that sit at or slightly past the skin are used in practice; ours sit flush.

**(e) Airspeed calibration.** The pitot inlet is about 65 mm ahead of the leading edge, near the prop plane; calibrate the airspeed sensor in flight (ArduPilot airspeed calibration) and check for prop-wash error.
