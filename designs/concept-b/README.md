# Concept B, tilt-rotor tailsitter flying wing

## What it is

A tilt-rotor tailsitter flying wing for the DBF requirements: current design mass 1246 g (MTOW requirement 1470 g), cruise 17 m/s, stall at or below 13.08 m/s. It is modelled on the TU Delft TRE tailsitter (arXiv 2503.02158). It uses no concept A parts (user decision D4). Two motors sit at the leading edge on tilting pivot blocks, two elevons give roll and pitch, and two trailing-edge fins double as landing feet.

Sources: [plan](../../plans/2026-11-30-new-plane.md), [winged VTOL concept](../../knowledge/approaches/winged-vtol-concept.md), [tiltrotor tailsitter mechanism](../../knowledge/approaches/tiltrotor-tailsitter-mechanism.md).

## Status

Fresh run: `plane validate designs/concept-b --tier all --format json` (2026-12-01). Result: 105 PASS, 32 SKIP, 0 FAIL. `accepted` is false, so `plane validate` exits 1.

| Item | Result |
|---|---|
| Counts | 105 PASS / 32 SKIP / 0 FAIL |
| Mass (T3.mass) | 1287 g vs MTOW 1470 g: PASS |
| Hover T/W (T3.hover_tw) | 2.11 (minimum 1.5): PASS |
| Stall (T3.stall) | 11.3 m/s (requirement at most 13.08 m/s): PASS |
| Static margin (T3.static_margin) | 9.0% MAC (target 5% to 15%): PASS |
| Lateral CG (T3.lateral_cg) | 0.1% of span offset (limit 2%): PASS |
| Hover moment (T2.hover_moment) | 0.00 N m: PASS |
| Drop test (T2.sim_drop_loads) | 6 PASS (ESCs, flight controller, receiver, GPS and airspeed mounts). 16 SKIP, one per joint, because the joint rating is a placeholder. |
| Joint loads (T2.joint_load) | 6 PASS (the same six mounts). 16 SKIP, one per joint, because the joint rating is a placeholder. |
| FEA, pivot blocks (T2.fea_strength) | 4 PASS, safety factors 28.23 to 42.77 |
| Part 107 mass (T5.part107_mass) | 1287 g vs 24947 g: PASS |

The 32 SKIPs are the 16 joint-load and 16 drop-load checks above. `designs/concept-b/baseline.json` records these 32 known SKIPs for CI.

Not accepted until the bench tests in [test-list.md](test-list.md) are entered as sourced ratings.

## Key parts

| Part | Mass (g) | Sourced or placeholder |
|---|---|---|
| Motors, 2 x Cobra C-3510/20 Kv1000 | 141 each | Sourced: S12c C5 and Cobra chart (per plane.yaml comment) |
| Props, 2 x APC 10x4.7-SF | 11.9 each | Sourced: [APC 10x4.7-SF page](https://www.apcprop.com/product/10x4-7sf/), 0.42 oz converted. Diameter sourced (B20 brief). Disc thickness placeholder. |
| Battery, 3S LiPo | 320 | Placeholder. Capacity and mass not from source. |
| Tilt servos, 2 x metal-gear 9 g class | 14 each | Class from S12a A1. Mass estimate, placeholder. Model placeholder. Glued (epoxy) into foam pockets in the wing next to the pivot blocks; drives the tilt via ball-link pushrods. |
| Elevon servos, 2 x EMAX ES08MD II | 12 each | Sourced: ELV retailer listing (per plane.yaml comment) |
| Flight controller, Holybro Kakute H7 Wing | 28 | Sourced: [ardupilot.org Kakute H7 Wing page](https://ardupilot.org/plane/docs/common-kakuteh7wing.html), mass includes the USB extender board. Mounted turned 90 deg in plan to clear the spar. |
| ESCs, 2 x Cobra 40 A | 48.4 each | Sourced: [Cobra 40 A ESC page](https://www.cobramotorsusa.com/esc-40amp.html), mass without connectors. Box 64 x 26 x 13 mm, same page. Tape pad 13 N (5 N/cm x 26 mm). |
| Wing, hot-wired XPS | 233 | Placeholder. Scaled from 180 g (B21-3). |
| Carbon tube spar | 25 | Placeholder. |
| Pivot blocks, 2 x printed PETG | 35 each | Placeholder. S12a A1 estimate 25 to 45 g. |
| Elevons, 2 x XPS | 18 each | Placeholder (includes balance). |
| Receiver | 5 | Placeholder. |
| GPS, Holybro M10 GPS V2 | 36.8 | Sourced: [Holybro M9N & M10 GPS V2 page](https://holybro.com/products/m9n-m10-gps-v2). Box 25 x 25 x 8 mm is still a placeholder; real size 51 x 51 x 18.5 mm. |
| Airspeed sensor, Holybro DroneCAN DLVR kit (with pitot) | 38.3 | Sourced: [Holybro DLVR airspeed page](https://holybro.com/products/high-precision-dronecan-airspeed-sensor-dlvr). Box 29 x 35.5 x 16.5 mm, real size; moved inboard to y = 86 to clear esc_r and the receiver. |
| Fins, 2 x | 20 each | Placeholder. |

## Placeholders

Every value still marked "placeholder - not from source" (or `rating_basis: placeholder`) in `plane.yaml` falls in one of the groups below. Each line says what is still a placeholder and what would replace it. Part masses for the GPS, receiver, prop, servo and battery need maker sites, which are not yet allowed in the cloud environment, so those are weighed or checked by hand.

- **Materials:** XPS density and carbon tube diameter and density. Replace with a supplier datasheet or a weighed offcut.
- **Battery:** 3S LiPo capacity, mass (320 g) and box (100 x 40 x 22). Replace with a purchase decision for a 3S pack, then weigh and measure it.
- **Receiver:** mass (5 g), box and model. Replace with a purchase decision, then weigh and measure.
- **GPS:** box (25 x 25 x 8 mm) is a placeholder; the real size is 51 x 51 x 18.5 mm. Replace in the layout pass after the battery choice.
- **Tilt servos:** mass (14 g), box (23 x 12 x 24) and model (9 g metal-gear class). Replace with a purchase decision, then weigh and measure.
- **Elevon servos:** box (23 x 12 x 24) and position (y = +-200). Replace by measuring the purchased servo; position follows the wing bay layout.
- **Wing and spar:** airfoil name, thickness ratio 0.15, wing mass (233 g), spar geometry, spar position (x = 105), spar mass (25 g) and tube part number. Replace with an airfoil choice (design decision) and weighing the hot-wired wing; weigh the purchased tube, and fix the position from the spar bay.
- **Elevons:** chord, span, thickness ratio (0.2), flat airfoil and mass (18 g, includes balance). Replace with a design decision, then weigh the hot-wired parts.
- **Pivot blocks:** mass (35 g) and box (30 x 24 x 30). Replace by weighing the printed block; the print size is a decision.
- **Motors and props:** motor body cylinder (radius 17.5, length 40) and prop disc thickness (10 mm). Replace by measuring the Cobra C-3510/20. Prop mass is sourced (11.9 g).
- **ESCs:** none. Mass, model and box size (64 x 26 x 13) are sourced from the Cobra 40 A page.
- **Fins:** size (110 x 240) and mass (20 g). Replace with a design decision, then weigh the laser-cut part.
- **Joint ratings (16 joints):** `rated_load_n` with `rating_basis: placeholder`. Replace with bench tests in [test-list.md](test-list.md) and enter the results as sourced ratings.

The flight controller has no placeholder left (Kakute H7 Wing, sourced above).

To list every placeholder line in the design file:

```
grep -n -i placeholder designs/concept-b/plane.yaml
```

## Open items

**(a) Bench tests.** The 16 joints with placeholder ratings are listed in [test-list.md](test-list.md), with a test method and pass target for each. Also one tape confirmation test on XPS (12.5 N). These are physical tests and need the user.

**(b) Placeholder groups:** see the Placeholders section above.

**(c) Reviews:**
- [reviews/2026-11-30-new-plane-r4.md](../../reviews/2026-11-30-new-plane-r4.md)
- [reviews/2026-12-01-new-plane-r5.md](../../reviews/2026-12-01-new-plane-r5.md)
- [reviews/2026-12-01-concept-b-followups-r6.md](../../reviews/2026-12-01-concept-b-followups-r6.md)
- [reviews/2026-12-01-overnight-r8.md](../../reviews/2026-12-01-overnight-r8.md)
