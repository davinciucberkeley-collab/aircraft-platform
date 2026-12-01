---
id: concept-b-part-masses
problem: Find sourced published masses (with key specs) for the purchased parts that are placeholders in designs/concept-b/plane.yaml.
asked_by: plans/2026-12-01-overnight.md S14
retrieved: 2026-12-01
---

## Approaches found

One block per part kind. Candidates are listed inside each block. Fields are adapted to part sourcing: vendor in place of "who did it", the mass the page states as the evidence, and the mass as the cost. Concept A parts (Kakute F405 Wing Mini, EMAX ES3054HV, T-Motor MN2212 KV780, APC 9x4.5) are excluded.

### Wing-style flight controller (ArduPilot fixed-wing/VTOL)
- **Who did it:** Holybro (Kakute H7 Wing); Blitz (BlitzH743 Wing); SpeedyBee (F405 Wing). The ArduPilot docs list these as supported boards.
- **Source:**
  - Kakute H7 Wing: https://ardupilot.org/plane/docs/common-kakuteh7wing.html
  - BlitzH743 Wing: https://ardupilot.org/plane/docs/common-blitzh743wing.html
  - SpeedyBee F405 Wing: https://ardupilot.org/plane/docs/common-speedybeef405wing.html
- **Evidence it worked:** claimed only. The pages state mass and size but no flight test. The ArduPilot pages list each board as supported.
- **Cost to us:**
  - Kakute H7 Wing: 28 g (page says "with USB Extender Board"); 45 x 30 x 13.5 mm.
  - BlitzH743 Wing: 35 g; 36.9 x 52 mm.
  - SpeedyBee F405 Wing: 35 g wing board (page also lists a Mini at 19 g); 52 x 32 x 19 mm.
- **Fit with our requirements:** all three are wing-style boards with stated mass, so any of them can replace the FC placeholder. The Kakute H7 Wing mass includes an extender board, so the bare-board mass is not stated. The FC choice is the conductor's.
- Also opened, no mass stated: Matek H743-Wing page (size and mass fields read "tbd"); TBS Lucid H7 Wing (dimensions 54 x 36 x 13 mm, no mass); Holybro Pixhawk6C (dimensions page, no mass).

### GPS module with compass
- **Who did it:** not found. ArduPilot's positioning landing page lists GPS/compass units (for example ARK GPS, Here Plus, Zubax GNSS, mRobotics Location One) and each has its own docs page.
- **Source:**
  - https://ardupilot.org/plane/docs/common-positioning-landing-page.html (opened; list of units, no mass)
  - https://ardupilot.org/plane/docs/common-here-plus-gps.html (opened; no mass)
  - https://ardupilot.org/plane/docs/common-ark-gps.html (opened; no mass)
  - https://ardupilot.org/plane/docs/common-zubax-gnss-positioning-module-gps-compass-and-barometer.html (opened; no mass)
  - https://ardupilot.org/plane/docs/common-mrobotics-location-one-gps.html (opened; no mass)
- **Evidence it worked:** not found.
- **Cost to us:** none found. The Holybro M8N and M9N product pages (linked from the landing page) were refused by the proxy (403), so their mass could not be read.
- **Fit with our requirements:** no sourced mass for a GPS-with-compass unit yet.

### Airspeed sensor (MS4525DO or DLVR class)
- **Who did it:** not found. ArduPilot's airspeed page lists supported sensor types (MS4525, DLVR, Matek DLVR, Holybro DroneCAN DLVR, Matek DroneCAN DLVR).
- **Source:** https://ardupilot.org/plane/docs/airspeed.html (opened; sensor list, no mass)
- **Evidence it worked:** not found.
- **Cost to us:** none found. The Holybro and Matek product pages were not opened (holybro.com refused, 403).
- **Fit with our requirements:** no sourced mass yet.

### ELRS or similar receiver
- **Who did it:** not found.
- **Source:** https://github.com/ExpressLRS/ExpressLRS (opened; no mass stated).
- **Evidence it worked:** not found.
- **Cost to us:** none found. https://www.expresslrs.org/ was refused by the proxy (403).
- **Fit with our requirements:** no sourced mass yet.

### 30-40 A ESC (2-4S)
- **Who did it:** Cobra Motors USA.
- **Source:**
  - https://www.cobramotorsusa.com/esc-40amp.html (opened)
  - https://www.cobramotorsusa.com/airplaneescs.html (opened; product index)
- **Evidence it worked:** claimed only (manufacturer spec sheet).
- **Cost to us:** 48.4 g (weight without connectors). Spec: 40 A continuous, 50 A burst for 15 s, 2 to 6 S LiPo, 6 A switching BEC. The index page also lists a 33 A ESC (esc-33amp.html) that was not opened, so its mass is unknown.
- Size 64 x 26 x 13 mm (same page, opened 2026-12-01 by B37)
- **Fit with our requirements:** the 40 A model is 40 A, not the 30 A class in the placeholder, and its input range is 2 to 6 S. The 33 A page would be the closer match, but it still needs opening to get its mass.

### Metal-gear servo, 12-25 g class, torque at 6 V (motor tilt)
- **Who did it:** not found.
- **Source:** none opened. Servo vendors were not among the allowed hosts or the hosts that resolved.
- **Evidence it worked:** not found.
- **Cost to us:** none found. The search was not run beyond the allowed hosts, so this is a gap.
- **Fit with our requirements:** no sourced servo mass or torque yet.

### 3S LiPo, 2200-4000 mAh, at least 20 C continuous, with mass
- **Who did it:** not found.
- **Source:** none opened for battery vendors.
- **Evidence it worked:** not found.
- **Cost to us:** none found.
- **Fit with our requirements:** no sourced battery mass yet.

### APC 10x4.7-SF propeller mass
- **Who did it:** APC Propellers (apcprop.com).
- **Source:** https://www.apcprop.com/product/10x47sf/ was refused by the proxy (403); not opened.
- **Evidence it worked:** not found.
- **Cost to us:** none found.
- **Fit with our requirements:** blocked on host www.apcprop.com.

## Comparison
| Part kind | Candidate | Mass g | Key spec | Source |
|---|---|---|---|---|
| Wing-style FC | Holybro Kakute H7 Wing | 28 (with USB Extender Board) | 45 x 30 x 13.5 mm | https://ardupilot.org/plane/docs/common-kakuteh7wing.html |
| Wing-style FC | Blitz BlitzH743 Wing | 35 | 36.9 x 52 mm | https://ardupilot.org/plane/docs/common-blitzh743wing.html |
| Wing-style FC | SpeedyBee F405 Wing | 35 (wing board); 19 (Mini) | 52 x 32 x 19 mm | https://ardupilot.org/plane/docs/common-speedybeef405wing.html |
| GPS with compass | none found | not found | not found | positioning landing page and unit pages listed above; no mass stated |
| ELRS receiver | none found | not found | not found | https://github.com/ExpressLRS/ExpressLRS (no mass) |
| Airspeed sensor | none found | not found | sensor types only | https://ardupilot.org/plane/docs/airspeed.html |
| 30-40 A ESC (2-4S) | Cobra 40 A ESC | 48.4 (without connectors) | 40 A continuous, 50 A for 15 s, 2-6 S, 6 A BEC | https://www.cobramotorsusa.com/esc-40amp.html |
| Metal-gear servo | none found | not found | not found | no source opened |
| 3S LiPo 20 C | none found | not found | not found | no source opened |
| APC 10x4.7-SF prop | none found | not found | not found | https://www.apcprop.com/product/10x47sf/ refused (403) |

## Gaps
- **Blocked hosts (403 from the proxy, not retried):** holybro.com (M8N and M9N GPS product pages), www.expresslrs.org, www.innov8tivedesigns.com, www.apcprop.com. Needed hosts: holybro.com, www.expresslrs.org, www.apcprop.com. Innov8tive Designs was not fetched successfully, so its pages are unknown.
- **PX4 flight-controller docs:** https://docs.px4.io/main/en/flight_controller/ was fetched but its HTML carries no board list with mass. A PX4 board page is needed for a second source on the FC.
- **Wing FC mass caveat:** the Kakute H7 Wing 28 g includes the USB extender board, and the BlitzH743 and SpeedyBee masses may or may not include their connectors. Check the bare-board mass before using the number.
- **ESC class mismatch:** the sourced ESC is 40 A, the placeholder is the 30 A class. The Cobra 33 A page (esc-33amp.html, linked from the Cobra homepage) was not opened.
- **Servo, battery and prop:** no source opened for a metal-gear servo, a 3S LiPo, or the APC 10x4.7-SF mass. Searches for these were limited to hosts already in this environment, so these remain open.
- **Receiver and airspeed:** the allowed pages gave no mass. Vendor pages (Holybro, Matek, ExpressLRS) are the next step and need host access.
