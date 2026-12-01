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

### S15, 2026-12-01: GPS module with compass (Holybro)
- **Who did it:** Holybro (M9N GPS; M9N & M10 GPS V2 IP67).
- **Source:**
  - https://holybro.com/products/m9n-gps (opened; spec table, V1 and V2 columns)
  - https://holybro.com/products/m9n-m10-gps-v2 (opened; spec table)
- **Evidence it worked:** claimed only (manufacturer spec table).
- **Cost to us:** M9N GPS V1: 32 g, dimension phi50 x 14.4 mm. M9N & M10 GPS V2 (IP67): 36.8 g, phi51 x 18.5 mm. Both: IST8310 compass, input 4.7-5.2 V, under 200 mA at 5 V, UBX/NMEA output. The M9N page's V1/V2 column order is read from flat text, so check the V1 and V2 pairing on the live page before using.
- **Fit with our requirements:** a GPS with compass and a stated mass. Pick V2 for the IP67 rating. The M10 page (https://holybro.com/products/m10-gps-module) returned 404, so no M10-only mass is sourced.

### S15, 2026-12-01: Airspeed sensor (Holybro DroneCAN DLVR and standard)
- **Who did it:** Holybro.
- **Source:**
  - https://holybro.com/products/high-precision-dronecan-airspeed-sensor-dlvr (opened; spec list and comparison chart)
  - https://holybro.com/products/digital-air-speed-sensor-standard (opened; comparison chart)
- **Evidence it worked:** claimed only (manufacturer spec).
- **Cost to us:** DroneCAN DLVR: sensor module 17.4 g (chart, first column), 29 x 35.5 x 16.5 mm, working 4.75-5.25 V, about 100 mA; kit with pitot tube and tubing 38.3 g. Standard page chart lists sensor module weights of 4.1 g and 2.6 g for the I2C variants (MS4525/AS1318C/MS5525 class). The chart column labels are not confirmed in the flat text, so do not assign 4.1 g or 2.6 g to a named sensor until the live page is checked.
- **Fit with our requirements:** a DLVR-class sensor with a stated module mass and a kit mass. The 38.3 g kit includes the pitot tube, which is the closer comparison for the placeholder.

### S15, 2026-12-01: ELRS receiver
- **Who did it:** not found on the allowed hosts.
- **Source (opened, no receiver mass):** https://www.expresslrs.org/ ; https://www.expresslrs.org/hardware/pwm-receivers/ ; https://www.expresslrs.org/hardware/spi-receivers/ ; https://www.expresslrs.org/hardware/hardware-selection/ ; https://www.expresslrs.org/quick-start/receivers/iflight900/ ; https://www.expresslrs.org/quick-start/receivers/diy900/ ; https://www.expresslrs.org/quick-start/receivers/matek2400/ ; https://www.expresslrs.org/quick-start/receivers/betafpv900/ ; https://www.expresslrs.org/quick-start/receivers/jumper900/
- **Evidence it worked:** not found.
- **Cost to us:** none found. The homepage says "from 0.46g nano receivers" (generic, not a named part). Receiver pages link to makers (for example emax-usa.com, flywoo.net, betafpv.com), and none of those hosts are on the allowed list, so they were not opened.
- **Fit with our requirements:** no sourced mass for a specific ELRS receiver.

### S15, 2026-12-01: APC 10x4.7-SF propeller
- **Who did it:** APC Propellers.
- **Source:** https://www.apcprop.com/product/10x4-7sf/ (opened). The S14 slug 10x47sf returned 404 on this host, not 403.
- **Evidence it worked:** claimed only (manufacturer spec table).
- **Cost to us:** Product Weight 0.42 oz, which is about 11.9 g (converted by us). Diameter 10 in, pitch 4.7 in, hub 0.50 in, Slow Flyer, product code LP10047SF.
- **Fit with our requirements:** this resolves the propeller placeholder with a sourced mass.

### S15, 2026-12-01: 3S LiPo, 2200-4000 mAh, at least 20 C
- **Who did it:** Tattu (GensTattu store).
- **Source:** https://www.genstattu.com/tattu-1800mah-75c-3s1p-lipo-battery-pack-with-xt60-plug.html (opened)
- **Evidence it worked:** claimed only (retailer spec).
- **Cost to us:** Tattu 1800 mAh 3S 75C, 11.1 V, XT60: net weight 159 g (+/-20 g), 105 x 35 x 19.3 mm, 75 C continuous, 150 C burst. Capacity is below the 2200-4000 mAh range, so it fails the capacity requirement but is the only in-range-C candidate with a sourced mass.
- **Fit with our requirements:** no candidate in the 2200-4000 mAh range has a sourced mass yet. The category page (https://www.genstattu.com/3s-11-1v-lipo-battery.html, opened) lists Gens Ace 2200 mAh 3S 25 C, but its mass was not opened, so it is not a sourced candidate.

### S15, 2026-12-01: Metal-gear servo, 9-25 g class, torque at 6 V
- **Who did it:** not found.
- **Source:** https://emaxmodel.com/ and https://www.emaxmodel.com/ (opened; homepage only, no servo product page with mass or torque).
- **Evidence it worked:** not found.
- **Cost to us:** none found. No EMAX servo page was reached.
- **Fit with our requirements:** no sourced servo mass or torque yet.

### S16, 2026-12-01: Metal-gear servo, 9-25 g class (motor tilt)
- **Who did it:** EMAX (emaxmodel.com).
- **Source:**
  - https://emaxmodel.com/ (opened; homepage, links to the servo category)
  - https://emaxmodel.com/servos-dark.html (opened; category list with weights)
  - https://emaxmodel.com/servo-detail-dark.html?servo=emax-es08ma-ii-12g-mini-metal-gear-analog-servo-for-rc-model-robot-pwm-servo (opened)
  - https://emaxmodel.com/servo-detail-dark.html?servo=emax-es3059md-12g-metal-digital-actuator-for-rc-model-and-robot-pwm-actuator (opened)
  - https://emaxmodel.com/servo-detail-dark.html?servo=emax-es3004-17g-3-5kg-0-13sec-23t-metal-gear-analog-servo-for-rc-airplane-es3104-upgrade (opened)
- **Evidence it worked:** claimed only (manufacturer spec page).
- **Cost to us:**
  - ES08MA II, 12 g mini metal-gear analog (SKU 0102003010 / 0102003024). Weight 12 g on the page. Torque at 6 V: not stated.
  - ES3059MD, 12 g metal-gear digital actuator (SKU 0102003034). Weight 12 g on the page. Torque at 6 V: not stated.
  - ES3004, 17 g metal-gear analog (SKU 0102004010). Weight 17 g on the page. The title gives 3.5 kg and 0.13 s with no voltage. The category page gives the same figures for the 17 g family and also gives no voltage. So the torque at 6 V is not confirmed.
  - ES3302, 12.4 g mini metal-gear analog: mass from the category page text only; its detail page was not opened.
  - The brief's suggested ES08MD II, ES3352MD and ES9051 do not appear on the category page, so they were not checked.
- **Fit with our requirements:** three opened pages give a mass in the 9-25 g window. None states torque at 6 V, so the torque requirement has no sourced number. ES3054HV (concept A) is excluded. The 12 g parts are the lightest; ES3059MD is digital.

### S16, 2026-12-01: 3S LiPo, 2200-4000 mAh, at least 20 C
- **Who did it:** Gens Ace (sold by GensTattu).
- **Source:**
  - https://www.genstattu.com/3s-11-1v-lipo-battery.html (opened; 3S category list)
  - https://www.genstattu.com/gens-ace-2200mah-3s-25c-11-1v-g-tech-lipo-battery-pack-with-deans-plug/ (opened on the www host; the non-www host returned 403)
- **Evidence it worked:** claimed only (retailer spec table).
- **Cost to us:** Gens Ace 2200 mAh 3S 25C 11.1 V, Deans plug, Air Classic series: net weight 166 g (+/-20 g), 106 x 34 x 22 mm (tolerances +/-5, +/-2, +/-2 mm), 25 C, AWG14 wire, 100 mm leads. The page's capacity field reads "2000-2999", and the title says 2200.
- **Fit with our requirements:** in range on capacity (2200 mAh) and C (25 C is at least 20). The connector is Deans, not XT60, so the ESC and power-lead side needs checking. This is the only in-range 3S candidate with a sourced mass so far. The Tattu 1800 mAh from S15 is out of range.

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
| S15, 2026-12-01: GPS with compass | Holybro M9N GPS V1 / M9N & M10 GPS V2 | 32 (V1); 36.8 (V2) | phi50x14.4 / phi51x18.5 mm, IST8310, 4.7-5.2 V, <200 mA | https://holybro.com/products/m9n-gps ; https://holybro.com/products/m9n-m10-gps-v2 |
| S15, 2026-12-01: Airspeed sensor | Holybro DroneCAN DLVR | 17.4 (module); 38.3 (kit with pitot) | 29x35.5x16.5 mm, DroneCAN, 4.75-5.25 V | https://holybro.com/products/high-precision-dronecan-airspeed-sensor-dlvr |
| S15, 2026-12-01: ELRS receiver | none found | not found | not found | 9 expresslrs.org pages opened, no mass |
| S15, 2026-12-01: APC 10x4.7-SF prop | APC 10x4.7SF (LP10047SF) | about 11.9 (0.42 oz, converted) | 10 in, pitch 4.7 in, Slow Flyer | https://www.apcprop.com/product/10x4-7sf/ |
| S15, 2026-12-01: 3S LiPo 2200-4000 mAh, 20 C+ | none in range with mass; Tattu 1800 mAh 3S 75C (out of capacity range) | 159 (+/-20) | 1800 mAh, 75 C, 150 C burst, 105x35x19.3 mm | https://www.genstattu.com/tattu-1800mah-75c-3s1p-lipo-battery-pack-with-xt60-plug.html |
| S15, 2026-12-01: Metal-gear servo | none found | not found | not found | emaxmodel.com homepage only |
| S16, 2026-12-01: Metal-gear servo 9-25 g | EMAX ES08MA II 12 g; ES3059MD 12 g; ES3004 17 g | 12; 12; 17 | torque at 6 V not stated on any page | https://emaxmodel.com/servo-detail-dark.html?servo=emax-es08ma-ii-12g-mini-metal-gear-analog-servo-for-rc-model-robot-pwm-servo ; https://emaxmodel.com/servo-detail-dark.html?servo=emax-es3059md-12g-metal-digital-actuator-for-rc-model-and-robot-pwm-actuator ; https://emaxmodel.com/servo-detail-dark.html?servo=emax-es3004-17g-3-5kg-0-13sec-23t-metal-gear-analog-servo-for-rc-airplane-es3104-upgrade |
| S16, 2026-12-01: 3S LiPo 2200-4000 mAh, 20 C+ | Gens Ace 2200 mAh 3S 25C (Deans) | 166 (+/-20) | 2200 mAh, 25 C, 106x34x22 mm | https://www.genstattu.com/gens-ace-2200mah-3s-25c-11-1v-g-tech-lipo-battery-pack-with-deans-plug/ |

## Gaps
- **Blocked hosts (403 from the proxy, not retried):** holybro.com (M8N and M9N GPS product pages), www.expresslrs.org, www.innov8tivedesigns.com, www.apcprop.com. Needed hosts: holybro.com, www.expresslrs.org, www.apcprop.com. Innov8tive Designs was not fetched successfully, so its pages are unknown.
- **PX4 flight-controller docs:** https://docs.px4.io/main/en/flight_controller/ was fetched but its HTML carries no board list with mass. A PX4 board page is needed for a second source on the FC.
- **Wing FC mass caveat:** the Kakute H7 Wing 28 g includes the USB extender board, and the BlitzH743 and SpeedyBee masses may or may not include their connectors. Check the bare-board mass before using the number.
- **ESC class mismatch:** the sourced ESC is 40 A, the placeholder is the 30 A class. The Cobra 33 A page (esc-33amp.html, linked from the Cobra homepage) was not opened.
- **Servo, battery and prop:** no source opened for a metal-gear servo, a 3S LiPo, or the APC 10x4.7-SF mass. Searches for these were limited to hosts already in this environment, so these remain open.
- **Receiver and airspeed:** the allowed pages gave no mass. Vendor pages (Holybro, Matek, ExpressLRS) are the next step and need host access.
- **S16, 2026-12-01, servo torque:** none of the three EMAX servo pages opened (ES08MA II, ES3059MD, ES3004) states torque at 6 V. The ES3004 3.5 kg figure has no voltage. Torque at 6 V needs a manufacturer datasheet or a retailer page that gives the voltage.
- **S16, 2026-12-01, 3S battery:** only the Gens Ace 2200 mAh 3S 25C (Deans plug) has a sourced mass in range. Tattu 2200-4000 mAh 3S masses were not found. The genstattu.com non-www product pages returned 403, a guessed www slug returned 404, and the Tattu 30C and Tattu batteries listings opened had no 3S 2200-4000 mAh entries. The XT60 variant of the 2200 mAh pack, if one exists, was not checked.
- **S16, 2026-12-01, fetch budget:** 12 fetches used (emaxmodel.com home and servo category, three servo detail pages, genstattu 3S category, Gens Ace 2200 page with three failed attempts, Tattu batteries and Tattu 30C listings).
- **S16, 2026-12-01, out of scope:** git status shows designs/concept-b/plane.yaml modified (3 insertions, 3 deletions). S16 did not write to it and did not revert it.

### S17, 2026-12-01: Flight-controller ports for airspeed and compass (Kakute H7 Wing)
- **Who did it:** Holybro (Kakute H7 Wing); ArduPilot docs for the board.
- **Source:** https://ardupilot.org/plane/docs/common-kakuteh7wing.html (opened via curl, 2026-12-01)
- **Evidence it worked:** claimed only (board spec page; no flight test on the page).
- **Cost to us:** 28 g (with USB Extender Board), 45 x 30 x 13.5 mm. Ports: one CAN port ("port 1 parameters should be used"); "2x I2C ports for external compass, airspeed, etc."; 6 UARTs; 5 V BEC rated for "Air Speed Sensor". No analog airspeed input is listed on the page; not found.
- **Fit with our requirements:** the board has one CAN port, so a DroneCAN airspeed sensor is possible, and it has two I2C ports, so an I2C sensor is possible. Both interface types are open.

### S17, 2026-12-01: Airspeed sensor candidates (Holybro, DroneCAN and I2C)
- **Who did it:** Holybro. ArduPilot's airspeed page lists the Holybro DroneCAN DLVR and Holybro I2C sensors as ArduPilot partner sensors.
- **Source:**
  - https://ardupilot.org/plane/docs/airspeed.html (opened; partner list, interface rules)
  - https://holybro.com/products/high-precision-dronecan-airspeed-sensor-dlvr (opened via curl; Shopify variant data and spec chart)
  - https://holybro.com/products/digital-air-speed-sensor-standard (opened via curl; variant data and comparison chart)
- **Evidence it worked:** claimed only (manufacturer spec). ArduPilot lists both as supported, with no flight test cited.
- **Cost to us:**
  - Candidate 1, DroneCAN DLVR (model DLVR-L10D). Sensor module 17.4 g (spec chart, first column). Dimensions 29 x 35.5 x 16.5 mm on the DLVR page and 29 x 37 x 16.7 mm on the standard page's chart. Working 4.75-5.25 V, about 100 mA. Interface DroneCAN. Pitot kit mass: 38.3 g from the S15 read; this run's HTML text does not show it, so re-check before use. Stock at read time: L10D sensor board only, in stock; L10D PT40 and PT60 kits, sold out; L20D sensor board only, in stock; "Pitot Tube Only" PT40 and PT60, in stock (these are separate SKUs 32022 and 32023, and compatibility with the L10D is not checked here).
  - Candidate 2, I2C standard range (MS5525DSO, MS4525DO, AS1318C). Chart gives sensor module weights of 4.1 g, 4.1 g and 2.6 g, and dimensions 25 x 17 x 13 mm and 22 x 20 x 11.4 mm. The chart columns cannot be matched to named sensors from the flat text, so no module mass is assigned to a named part. Interface I2C. Stock at read time: MS5525DSO sensor only, PT40 and PT60 all in stock; MS4525DO sensor only and PT40 sold out, PT60 in stock; AS1318C sensor only in stock, PT40 and PT60 sold out. Pitot-kit mass not stated.
  - Shopify variant "weight" fields read 80 g for most PT40 and PT60 kits and 5 g for "Pitot Only" PT40. These look like shipping allowances, so they are not used as masses.
- **Fit with our requirements:** the DLVR module (17.4 g) needs the CAN port and is in stock as a bare board. The I2C sensors need an I2C port (two are on the Kakute H7 Wing) and are mostly in stock for MS5525DSO. The mass gap between the two classes is not settled, because the I2C module masses are not matched to parts. The R11 figure of about 30 g is not reproduced by these chart numbers (the DLVR module at 17.4 g against an I2C class at 2.6 to 4.1 g is about 13 to 15 g per module).
- Also listed on the ArduPilot page but not opened (blocked): Matek DLVR and Matek DroneCAN DLVR (mateksys.com, 403 from the proxy).

### S17, 2026-12-01: Compass placement and interference rules
- **Who did it:** ArduPilot documentation team (general guidance; not a specific build).
- **Source:**
  - https://ardupilot.org/plane/docs/common-magnetic-interference.html (opened via curl)
  - https://ardupilot.org/plane/docs/common-compass-setup-advanced.html (opened via curl)
- **Evidence it worked:** claimed only (ArduPilot guidance; the page cites theory and general practice, not a measured test).
- **Cost to us:** no mass or dimensions.
- **Rules as stated (quotes under 10 words):**
  - Magnetic-interference page: "mounted on a mast up and away from magnetic source" (external compass or GPS+compass, away from the power distribution board).
  - "Keep the wires ... as short as possible" (PDB, ESCs and battery).
  - "Twist the wires ... grounded shielding where possible."
  - "decreases as a function of the cube of the distance" (field from a current loop).
  - "semi-spherical fields as large or larger than their diameter" (PDB traces).
  - Advanced compass setup page: "One of your compass offsets exceeds 600" is the stated sign of interference.
  - No numeric separation between a compass and a battery or ESC is stated on either page. "15 ft (5 m) minimum" (powerline, electrical box) is a calibration-site distance, not an onboard placement rule.
- **Fit with our requirements:** the page gives placement rules (mast, away from power, short and twisted wires) but no millimetre distance. The layout pass (B41) needs a distance from the page's rules, or a measured offset check (the 600 offset threshold) after build.

## S17 gaps
- No numeric compass-to-battery or compass-to-ESC distance on the opened ArduPilot pages.
- No analog airspeed input on the Kakute H7 Wing page; not found.
- Pitot-kit mass for the Holybro sensors is not in the fetched HTML; the 38.3 g figure is from S15, not re-confirmed.
- Chart columns for the I2C module masses (4.1, 4.1, 2.6 g) cannot be matched to named sensors.
- Matek DLVR page blocked (403). Matek 4525DO and Matek DroneCAN DLVR not opened.
- Fetch budget: 8 of 15 used (kakute, airspeed, two Holybro pages, compass advanced, positioning landing, magnetic interference, one Matek attempt blocked at 403).

### S18, 2026-12-01: Kakute H7 Wing battery current and compass placement
- **Who did it:** Holybro (Kakute H7 Wing); ArduPilot docs for the board.
- **Source:** https://ardupilot.org/plane/docs/common-kakuteh7wing.html (opened via curl, 2026-12-01). No Holybro product page was linked from it; the only Holybro link is the shop root (https://shop.holybro.com/), which was not opened.
- **Battery current through the board:** yes, the board reads battery current. The page says "The board has a built-in voltage and current sensor" and lists "Integrated 6S, 120A battery monitor." The power section says "Separate stacked power supply and power monitor board for isolation," so the sensing sits on a stacked board. The page does not say whether battery current runs through the FC board's own traces or only through the stacked board.
- **Rated current:** current sensor reads up to 120 A (page text). The BECs are 5 V 2 A (3 A peak), 6 V/7.2 V 6 A (8 A peak), 9 V/12 V 2 A, 3.3 V 1 A. No PDB or ESC power-pad current rating is stated.
- **Compass placement:** not stated. The page says "This board does not include a GPS or compass" and gives a JST-GH GPS/Compass connector, with no distance or placement rule.
- **Fit with our requirements:** the board carries battery monitoring (120 A sensor) on or beside the power section, so the R12 concern is real on the power side. The page gives no distance from the sensor to a compass. Separation needs the magnetic-interference guidance from S17 or a bench test.
