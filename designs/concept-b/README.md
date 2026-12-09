# Concept B, tilt-rotor tailsitter flying wing

## What it is

A tilt-rotor tailsitter flying wing for the DBF requirements: current design mass 1126 g (MTOW requirement 1470 g), cruise 17 m/s, stall at or below 13.08 m/s. It is modelled on the TU Delft TRE tailsitter (arXiv 2503.02158). It uses no concept A parts (user decision D4). Two motors sit at the leading edge on tilting pivot blocks, two elevons give roll and pitch, and two trailing-edge fins double as landing feet.

Sources: [plan](../../plans/2026-11-30-new-plane.md), [winged VTOL concept](../../knowledge/approaches/winged-vtol-concept.md), [tiltrotor tailsitter mechanism](../../knowledge/approaches/tiltrotor-tailsitter-mechanism.md).

## Status

Fresh run (B59, 2026-12-09, plywood fins tied into the spar): `plane validate designs/concept-b --tier all --format json`. Result: 124 PASS, 46 SKIP, 0 FAIL. `accepted` is false, so `plane validate` exits 1. The SKIPs are the known ones in `designs/concept-b/baseline.json` (fin joint messages now carry the new loads).

| Item | Result |
|---|---|
| Counts | 124 PASS / 46 SKIP / 0 FAIL |
| Mass (T3.mass) | 1126 g vs MTOW 1470 g: PASS |
| Hover T/W (T3.hover_tw) | 2.42 (minimum 1.5): PASS |
| Stall (T3.stall) | 9.8 m/s at 44.1 g/dm^2 (requirement at most 13.08 m/s): PASS |
| Static margin (T3.static_margin) | 8.0% MAC, CG x 56 mm (target 5% to 15%): PASS |
| Lateral CG (T3.lateral_cg) | 0.2% of span offset (limit 2%): PASS |
| Hover moment (T2.hover_moment) | 0.08 N m: PASS |
| Drop test (T2.sim_drop_loads) | 6 PASS (ESCs, flight controller, receiver, GPS and airspeed mounts). 23 SKIP, one per joint, because the joint rating is a placeholder. |
| Joint loads (T2.joint_load) | 6 PASS (the same six mounts). 23 SKIP, one per joint, because the joint rating is a placeholder. |
| FEA, pivot blocks (T2.fea_strength) | Landing SF 19.8 to 23.1; thrust SF 4.0 (right) and 5.8 (left): PASS. Minimum SF for the printed pivot block: 4.0 (thrust). |
| FEA, yokes (T2.fea_strength) | 7 mm motor plate, through pin bore (B65), bore end hemispherical r 1.5 and R1.5 fillets at the lug/plate edge (B66, advisor A3; radius is a placeholder method choice). Default mesh, before to after: landing SF 2.7 to 1.2 (right) and 2.6 to 1.23 (left); thrust SF 4.4 to 1.95 and 4.5 to 2.01: PASS. Minimum SF for the printed yoke: 1.2 (landing, right) at the default mesh. At the finest mesh the landing SF is 0.94 (right) and 0.95 (left), a FAIL for that record; thrust 1.56 and 1.62; NOT CONVERGED, see (h). Finest-mesh peak, yoke-local coordinates (x, y, z), landing and thrust, both sides: (1.29, -9.13, 0.74) (right) and (1.29, -9.13, 0.74) (left): on the pin-bore wall, plate side (x > 0), at the cylinder-to-hemisphere junction (radius 1.49 from the bore axis). Before B66 the same record peaked at local (1.37, -9.0, -0.03) (right) and (0, -8.5, 1.5) (left). The yoke landing SF was 0.85 and 0.88 at 5 mm, so the plate was made 7 mm deep (fallback in AD2). |
| Part 107 mass (T5.part107_mass) | 1126 g vs 24947 g: PASS |

Not accepted until the bench tests in [test-list.md](test-list.md) are entered as sourced ratings.

## Detailed geometry

`plane mesh` builds the component meshes in `meshes/` from `cad/shapes.yaml`.

- **Real meshes:** wing (MH 78 section, coordinates in [mh78.dat](../../knowledge/data/airfoils/mh78.dat)); tilt yokes, pivot blocks and 693ZZ bearings (both sides); fins; motors; tilt and elevon servos; GPS.
- **Still boxes:** battery, flight controller, ESCs, receiver, airspeed module, pitot. No opened source gives a finer shape for these.
- **Props** stay swept discs, for the prop-strike check.

**How to rebuild:** `plane mesh designs/concept-b` regenerates `meshes/` from `cad/shapes.yaml`. After any geometry change, rerun `plane fea designs/concept-b --all`.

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
| Wing, hot-wired XPS (foam core = mesh volume x 40 kg/m^3, Depron/XPS proxy via S22) | 162 | Sourced density, mesh volume (4051748 mm^3) |
| Carbon tube spar | 25 | Placeholder |
| Pivot blocks, 2 x printed PETG | 35 each | Placeholder |
| Elevons, 2 x XPS | 18 each | Placeholder |
| Receiver | 5 | Placeholder |
| GPS, Holybro M10 GPS V2 | 36.8 | Sourced: [Holybro](https://holybro.com/products/m9n-m10-gps-v2) |
| Airspeed sensor, Holybro I2C (MS5525DSO) | 4.1 | Sourced: [Holybro](https://holybro.com/products/digital-air-speed-sensor-standard) |
| Pitot tube with tubing | 20.9 | Placeholder, derived from the DLVR kit page |
| Fins, 2 x 3 mm birch plywood (mesh volume 82923 mm^3 x 700 kg/m^3) | 58 each | Material is a user decision (2026-12-09); density 700 kg/m^3 placeholder - not from source |

Sources, sizes and placement reasons: see the comments in plane.yaml and knowledge/approaches/concept-b-part-masses.md.

## Placeholders

Every value still marked "placeholder - not from source" (or `rating_basis: placeholder`) in `plane.yaml` falls in one of the groups below. Each line says what is still a placeholder and what would replace it. The receiver mass still needs a maker site, so it is weighed by hand.

- **Part shapes:** dimensions in `cad/shapes.yaml` are placeholders unless noted: motor can and shaft, motor shaft, servo bodies and tabs (elevon tab span trimmed to ±14 mm to clear the spar, B52), fins, yoke and pivot-block shapes, pin, 693ZZ bearing and seat dimensions. The motor can is sourced (OD 43, body 36 mm, R17). List them with `grep -n -i placeholder designs/concept-b/cad/shapes.yaml`.
- **Materials:** XPS density and carbon tube diameter and density. Wing mass 162 g is the mesh volume times 40 kg/m^3 (Depron XPS datasheet via S22, the conservative end). It is a proxy, not a weighed part. Replace with a supplier datasheet or a weighed offcut.
- **Printed parts:** infill is 100 % placeholder (pivot blocks and yokes; PETG density 1.27 g/cm^3 is sourced). Replace with a print setting from the printer.
- **Bearings:** 693ZZ dimensions (OD 8, ID 3, 4 mm wide) are from the S12a build list, not a datasheet; each bearing is 1 g. Replace by weighing and measuring the purchased bearings.
- **Hardware:** 3 g per side on the yoke (pin, screws, pushrod, ball links). Replace by weighing the built parts.
- **Battery:** none; sourced (Gens Ace 2200 mAh 3S 25C, 166 g +-20 g). Weigh the real pack.
- **Receiver:** mass (5 g), box and model. Replace with a purchase decision, then weigh and measure.
- **GPS:** none; mass and box are sourced.
- **Airspeed and pitot:** airspeed box is real size (25 x 17 x 13 mm, S17); pitot rating and derived mass (20.9 g). Weigh them.
- **Tilt servos:** box (23 x 12 x 24). Mass and model are sourced (ES3059MD); torque at 6 V is not published, so test it.
- **Elevon servos:** box (23 x 24 x 12) laid flat at x = 125 and y = +-200, 12 mm vertical (glued into a foam pocket; pushrod to the elevon horn). Replace by measuring the purchased servo; position follows the wing bay layout.
- **Wing and spar:** wing mass (162 g), spar geometry, spar position (x = 105), spar mass (25 g) and tube part number. The airfoil is MH 78 (UIUC Selig coordinates, 14.45 % thick), so it is not a placeholder. Replace the wing mass by weighing the hot-wired wing; weigh the purchased tube, and fix the position from the spar bay.
- **Elevons:** chord, span, thickness ratio (0.2), flat airfoil and mass (18 g, includes balance). Replace with a design decision, then weigh the hot-wired parts.
- **Pivot blocks:** mass (35 g) and box (30 x 24 x 30). Replace by weighing the printed block; the print size is a decision.
- **Motors and props:** motor shaft (radius 2.5, length 11) and prop disc thickness (10 mm) are placeholders. The motor can (OD 43, body 36 mm) is from the Cobra page (R17). Replace the shaft and prop disc by measuring the Cobra C-3510/20. Prop mass is sourced (11.9 g).
- **ESCs:** none. Mass, model and box size (64 x 26 x 13) are sourced from the Cobra 40 A page.
- **Fins:** material is decided (3 mm birch plywood, user decision 2026-12-09, root tab through a wing slot to the spar). Density (700 kg/m^3), size (110 x 240) and mass (58 g) are still placeholders. Replace with a plywood datasheet or a weighed sheet, then weigh the laser-cut part.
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

**(d) Foam pocket wall.** Elevon servos are laid flat at x = 125, with a 12 mm vertical dimension (the box is 23 x 24 x 12). R12's estimate of about 0.1 mm of foam per skin (24 mm servo in a ~24.2 mm section, reviews/2026-12-01-morning-r12.md) used the 24 mm height, so it must be redone for the flat layout. The GPS and pitot pockets are open through the top skin, so they have no closed wall to check. No published minimum wall found (knowledge/approaches/foam-pocket-wall.md, S19). One Flite Test build leaves 1/16 in of the servo sticking out of the pocket and seals servos with hot glue, so servos that sit at or slightly past the skin are used in practice; ours sit flush.

**(e) Airspeed calibration.** The pitot inlet is about 65 mm ahead of the leading edge, near the prop plane; calibrate the airspeed sensor in flight (ArduPilot airspeed calibration) and check for prop-wash error.

**(f) Thinnest walls.** Thinnest foam web is 1.5 mm, at the spar and GPS. Thinnest closed-pocket skin is 1.37 mm, over the flight controller. Check both during the build.

**(g) FEA mesh.** The yoke walls have 1-2 mesh elements through them. The yoke SF above is a pass with margin, not a converged value (see (h)).

**(h) FEA convergence.** `plane fea designs/concept-b --part yoke_r --part yoke_l --convergence` runs three meshes (nominal element size 4.0, 2.67 and 1.78 mm) and judges the peak von Mises away from the clamps (standards `fea_convergence`). The meshes are independent re-meshes, not nested, and they refine by less than the nominal 1.5: the effective ratios from node counts are r21 (finest to middle) and r32 (middle to coarsest) below. The observed order p uses the unequal-ratio form. The error band is the three-mesh GCI, 1.25 x |f2 - f1| / f1 / (r21^p - 1), and is given only when the series is monotone and 0 < p <= 6; otherwise the case is NOT CONVERGED and no band is given. All four meshes per part came from the Gmsh route (reproducible). Results (f in MPa, finest, middle, coarsest; SF_fine is the finest-mesh SF, SF_banded has the band added):

| Part, case | N1 / N2 / N3 | r21 / r32 | f1 / f2 / f3 | p | Band | SF_fine | SF_banded | Verdict |
|---|---|---|---|---|---|---|---|---|
| yoke_r landing | 27319 / 14739 / 8893 | 1.23 / 1.18 | 13.39 / 11.38 / 10.53 | n/a (tool: oscillatory, flat or diverging) | none | 0.94 | n/a | NOT CONVERGED |
| yoke_r thrust | 27319 / 14739 / 8893 | 1.23 / 1.18 | 8.09 / 6.87 / 6.45 | n/a (tool: oscillatory, flat or diverging) | none | 1.56 | n/a | NOT CONVERGED |
| yoke_l landing | 27245 / 14769 / 8780 | 1.23 / 1.19 | 13.26 / 12.61 / 10.22 | 7.97 (over 6) | none | 0.95 | n/a | NOT CONVERGED |
| yoke_l thrust | 27245 / 14769 / 8780 | 1.23 / 1.19 | 7.77 / 7.43 / 6.26 | 7.58 (over 6) | none | 1.62 | n/a | NOT CONVERGED |

Read this plainly. B66 (advisor A3): the pin bore now ends in a hemisphere of r 1.5 instead of a flat floor, and three R1.5 fillets round the lug/plate edges on both sides (placeholder radius). Both yoke meshes are watertight; volume change +0.06 % (yoke_r 10632.3 to 10638.2 mm3). The rounding did not lower the peak. Before B66 (B65 through-bore) the finest-mesh landing f was 7.83 MPa (yoke_r) and 5.13 MPa (yoke_l), SF_fine 1.61 and 2.46; after B66 it is 13.39 and 13.26 MPa, SF_fine 0.94 and 0.95. Finest-mesh peak (yoke-local, x y z) after B66: (1.29, -9.13, 0.74) on the pin-bore wall at the cylinder-to-hemisphere junction, plate side, both sides and both cases; before B66: (1.37, -9.0, -0.03) (yoke_r, flat-floor edge) and (0, -8.5, 1.5) (yoke_l, bore wall at the plate face). None of the four cases is shown to be converged. Series are oscillatory or flat (yoke_r) or have p above 6 (yoke_l), so no band can be given. The finest-mesh SF (0.94 to 1.62) is below the default-mesh SF in the summary table; the landing case FAILs at the finest mesh (0.94 and 0.95). Mesh-sensitive peak: no yoke result here should be read as tighter than about 30 %. Study files: `fea/convergence/`.
