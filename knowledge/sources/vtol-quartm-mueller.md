---
id: vtol-quartm-mueller
title: QUaRTM: A Quadcopter with Unactuated Rotor Tilting Mechanism capable of faster, more agile, and more efficient flight
authors: Jerry Tang, Karan P. Jain, Mark W. Mueller (High Performance Robotics Lab, UC Berkeley)
year: 2022 (page metadata: published 2022-10-21)
url: https://www.frontiersin.org/articles/10.3389/frobt.2022.1033715
type: paper
retrieved: 2026-11-30
verified: true
---

## Summary
QUaRTM has no wing. It is a quadcopter, not a winged VTOL: the paper's conclusion says the vehicle "does not have wings" (PDF manuscript lines 462-463), so the search-snippet guess of a quadcopter with tilting arms is confirmed and the brief's winged framing does not apply. The four arms hang on sprung hinges, so rotor tilt is passive: the arms tilt 20 degrees forward when hover-range thrust exceeds the spring torque and return when thrust falls. The authors flew an 850 g H-frame prototype outdoors, autonomously, with 4 EMAX MT2208 motors. They report a 12.5 % higher top speed in the tilted state and more than 20 % lower power at 15-20 m/s, with 20 tilt/untilt cycles and no reported failure. Flight tests cover outdoor straight-line speed, one obstacle-avoidance pass, and power-versus-speed runs; no full forward-flight transition is reported.

Second source (same article, author-hosted copy): PDF text at https://hiperlab.berkeley.edu/wp-content/uploads/2022/09/Tang2022_Quartm.pdf (opened and read via pdftotext; line numbers below are the manuscript's printed line numbers). The Frontiers HTML page was also opened for title, author and date metadata. Supplementary material linked from the Frontiers page was not opened. No separate lab project page was opened; the lab member page was linked in the paper's acknowledgment but not opened.

## Usable rules / numbers
- **Flown mass:** total vehicle 850 g (Table 1, "Total vehicle mass"; Section 3.2, PDF lines 234-236). Central body 550 g, each arm 75 g, tilting mechanism 50 g (Table 1). The tilting mechanism is about 6 % of total mass (line 235-236).
- **Span:** not found. The frame is sized to match the area spanned by the four propellers (line 240); the propeller-to-propeller spacing is 27 cm (Table 1, "Distance between adjacent propellers").
- **Wing area / chord:** no wing (lines 462-463). The 0.047 m² "reference area" in Table 1 is the drag-model projection of the vehicle onto its top surface (line 130-131), not a wing.
- **Motors and props:** 4 brushless motors, EMAX MT2208; props 8-inch 8045 ABS (the source prints "8'" and "8045"; line 228). H-shaped frame, laser-cut plywood (lines 225-239).
- **Battery:** not found (the source mentions a battery and a power module only, lines 229, 371; no model, cell count or capacity).
- **Thrust limits:** per-motor maximum 4.5 N (Table 1; line 230). Total maximum thrust 18 N (Table 1). Total thrust needed to tilt at hover 13 N; to untilt at hover 2.5 N (Table 1). Derived by us, not stated in source: 18 N against 0.850 kg × 9.81 m/s² ≈ 8.3 N weight gives about 2.2.
- **Tilt angle:** fixed 20 degrees, forward (lines 56-57; Table 2).
- **Spring:** constant 4 N/cm, rest length 1.75 cm, anchor points given in Table 2 (lines 343, Table 2).
- **Top speed (outdoor, Table 3, 3 trials each):** untilted average 18.77 m/s; tilted average 21.14 m/s. Paper reports tilted 12.5 % higher (line 426).
- **Obstacle avoidance (Table 4, commanded S = 10 m, C = 1 m):** untilted commanded 17.35 m/s, actual 17.70 m/s, clearance 1.03 m; tilted commanded 19.24 m/s, actual 19.03 m/s, clearance 1.24 m (lines 436-443).
- **Power (Section 4.2.4, Figure 14b):** tilted state more than 20 % lower power than untilted at 15-20 m/s (lines 455-458). Speeds tested: 10.0, 12.5, 15.0, 17.5, 20.0 m/s; 5 s steady-state window (lines 447-452). Absolute watt values not given in the text.
- **Hover pitch torque:** reduced 6.03 % in the tilted configuration (line 335).
- **Tilt mechanism (how it holds):** each arm pivots on a hinge with one spring between the body and the arm. The spring torque is large when untilted and small when tilted, which gives hysteresis (lines 60-67). Holding in hover is by spring torque; the paper states that its tilt dynamics neglect aerodynamic forces (lines 139-141). Holding in cruise: not found as an aerodynamic moment; the paper says the all-coupled arms stay in configuration without programmed thrust or torque bounds (lines 396-399).
- **Tilt transition:** untilted to tilted by commanding a high total thrust for a fraction of a second; tilted to untilted by commanding near-zero thrust for a fraction of a second. The controller switches the mapping matrix and adds a position offset (lines 402-411).
- **Arm coupling:** all four arms are linked by a four-bar mechanism so they tilt together (lines 209-214, 225, 232-233). The paper says coupling is required to keep gyroscopic torque from causing unintended tilt (lines 191-199).
- **Control in hover and cruise:** no control surfaces. A cascaded position and attitude controller (PX4 EKF state estimate, lines 364-369, 373-374) computes body torques and total thrust, mapped to four motor thrusts (Eq. 29-33, lines 375-383). Hover and cruise both use differential motor thrust; the tilted-state mapping matrix is used after a transition (lines 404-405).
- **Flight evidence:** outdoor flights at a flat grass field at Richmond Field Station, Richmond (line 359), with autonomous tracking (line 373). Transition test: 20 tilt/untilt cycles with no failure reported (lines 411-412). Straight-line max-speed test in both states (lines 414-425). One obstacle-avoidance trajectory per state (lines 435-443). Power-versus-speed runs (lines 445-458). Flight duration: not found. Forward speed during the transition: not found. Videos: no video link found in the PDF or the Frontiers page text.
- **Authors' limits:** passive tilt in one direction at one fixed angle; cannot reach arbitrary attitudes (lines 467-469). Hover pitch agility is lower than a conventional quadcopter (lines 315-316, 472-474). Slightly reduced thrust and torque range from the untilt bounds, plus a small mass and complexity increase (lines 77-80). Springs need fatigue analysis for long-term use (lines 344-345). Wires routed over the hinges add friction (lines 346-347). The untilted top speed beat the lift-model prediction because the angle of attack reached about -42 degrees, outside the linear model region (lines 428-433). Cruise efficiency is traded away for having no wing (lines 462-463).

## How we could use it
- For S11 (concept comparison), QUaRTM is a no-wing passive-hinge rotor-tilt quadcopter, not a winged VTOL analogue for concept B. Its numbers (850 g, 4 motors, 20 degree passive tilt, outdoor top-speed and power tests) are usable only as a reference point for a passive tilt mechanism, not as a wing analogue.
- The sourced mass breakdown and thrust limits (Table 1) feed any mass or thrust-to-weight check in S11, with the units shown above.
