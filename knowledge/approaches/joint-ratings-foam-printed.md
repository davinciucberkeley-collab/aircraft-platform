---
id: joint-ratings-foam-printed
problem: published load capacities (N, with test basis) for the joint methods concept-b uses on an XPS foam wing with printed PETG parts
asked_by: plans/2026-11-30-new-plane.md S13
retrieved: 2026-12-01
---

## Approaches found

Result in brief: only manufacturer data for a foam-tape product (tesa, not VHB/3M) and a qualitative Velcro product brochure were opened. No published rating was found for epoxy-into-XPS, the PETG/693ZZ/steel-pin seat, hinge tape, prop adapters, slot-and-tab, or screws into PETG. The 3M VHB 4910 data sheets could not be opened (Cloudflare block on curl), so VHB-class ratings are missing.

### Epoxy or foam-safe glue bond into XPS foam (method 1)
- **Rating:** None found. No published N or N/cm² value for epoxy or glue bonded to XPS was opened. XPS compressive figures seen in patent text were not opened as pages and are not used.
- **Test basis:** None found.
- **Who did it:** None found.
- **Source:** None found. Searches and results: (a) web search "epoxy adhesive bond expanded polystyrene foam pull-out test N" (allowed hosts www.mdpi.com, arxiv.org): hits were mortar/ETICS pull-off studies and patents, none opened; (b) web search "XPS extruded polystyrene foam compressive tensile shear strength kPa datasheet": hits were MDPI 2073-4360/12/1/47 (https://www.mdpi.com/2073-4360/12/1/47/pdf), which returned HTML with no PDF text (not usable), and patents (not opened).
- **Evidence it worked:** None found.
- **Cost to us:** unknown.
- **Fit with our requirements:** No number to size the wing-spar or block-r/l glue joints; the conductor needs an FEA or a bench test.

### Printed PETG seat with 693ZZ bearing and steel pin (method 2)
- **Rating:** None found. No 693ZZ static load figure was opened (no bearing data page on an allowed host was reached). No PETG pin-bearing value was opened.
- **Test basis:** None found.
- **Who did it:** None found.
- **Source:** None found. Searches: (a) web search "FDM PETG bearing pin bearing strength MDPI" (www.mdpi.com): the closest hit was https://www.mdpi.com/2073-4360/15/7/1660 ("On the Pin-Bearing Strength of Additively Manufactured Polymer Parts", PLA and ABS, ASTM D5961). The page returned HTTP 403 "Access Denied" from the proxy, so nothing was read. Other hits were PETG tensile papers, not opened.
- **Evidence it worked:** None found.
- **Cost to us:** unknown.
- **Fit with our requirements:** The tilt-r/l rating still needs FEA or a test; the MDPI PLA/ABS paper would be a method reference only, not a PETG rating.

### Hinge tape or tape hinge on foam (method 3)
- **Rating:** None found. The page opened gives no number.
- **Test basis:** None found.
- **Who did it:** Flite Test (article describing tape hinges).
- **Source:** https://www.flitetest.com/articles/RC_Plane_Hinge_Types (opened; the page is about hinge types in general and says tape hinges suit small electric foam planes, with no strength data).
- **Evidence it worked:** claimed only (qualitative description, no measured value).
- **Cost to us:** unknown.
- **Fit with our requirements:** Confirms the tape-hinge method is conventional for foam electric planes, but gives no load for the elevon-r/l full-span hinge. A web search "hinge tape pull test foam" returned an RCGroups live-hinge thread and a Flite Test foam-core article; both were search hits only, were not opened, and nothing is taken from them.

### Propeller on motor shaft or prop adapter (method 4)
- **Rating:** None found. Not searched in this run: the brief's allowed hosts had no prop-adapter page, and the search budget went to methods 1-3 and 5-6.
- **Test basis:** None found.
- **Who did it:** None found.
- **Source:** None found.
- **Evidence it worked:** None found.
- **Cost to us:** unknown.
- **Fit with our requirements:** The prop-r/l rating stays a test-list item unless the conductor authorises a search on the motor-maker's adapter data.

### Hook-and-loop strap and pad (Velcro) for a battery (method 5)
- **Rating:** None found as a number. The Velcro brochure gives only "medium peel and shear" for the woven hook and loop; no N, N/cm, or lbf value.
- **Test basis:** None found (the brochure states no test method).
- **Who did it:** Velcro BVBA, Velcro Industrial (product brochure "VELCRO Brand Made in USA for PPE", © 2020).
- **Source:** https://www.velcro.com/wp-content/uploads/sites/44/2020/07/VELCRO%C2%AE-Brand-Made-in-USA-Industrial.pdf (opened with curl and pdftotext; it lists Hook 88, HTH 745, HTH 805, Loop 1000 as nylon, with qualitative peel and shear ratings).
- **Evidence it worked:** claimed only (qualitative; no measured value).
- **Cost to us:** unknown (the brochure gives no mass or size data for a strap).
- **Fit with our requirements:** Cannot size the battery-bay strap (14.1 N static, 58.8 N drop peak per the validator) from this source. A Velcro shear or peel datasheet with a test method is needed. Velcro web search (allowed host www.velcro.com) returned product pages (not opened) and a "How do VELCRO brand fasteners work" blog (not opened); those pages were search hits only.

### VHB-class or double-sided foam tape (methods 6; servos, ESCs, FC, receiver, GPS, airspeed) 
- **Rating:** 3M VHB 4910 could not be opened. The tesa products below are the only foam-tape ratings opened; they are not VHB-class.
- **Test basis:** tesa 4964: test standard not stated in the text read. tesa 4952: test standard not stated in the text read. Substrate ABS in both cases (initial adhesion).
- **Who did it:** tesa (manufacturer datasheets).
- **Source:**
  - https://www.tesa.com/en-us/industry/tesa-4964.html (opened). Published: tensile strength 80 N/cm (45.68 lbs/in); adhesion to ABS (initial) 7.3 N/cm (4.17 lbs/in); static shear resistance at 23°C "medium" (no number). Product: 390 µm cloth-backed natural-rubber tape, not a foam tape. Converted: 80 N/cm x 2 cm = 160 N for a 20 mm wide strip (converted, illustration only; not published).
  - https://www.tesa.com/en/industry/tesa-4952-4.html (opened). Published: tensile strength 10 N/cm; adhesion to ABS (initial) 5 N/cm; static shear resistance at 23°C "good" (no number). Product: 1150 µm double-sided PE foam tape. Converted: 10 N/cm x 2 cm = 20 N for a 20 mm wide strip (converted, illustration only).
  - 3M VHB 4910 (not opened): https://multimedia.3m.com/mws/media/2366536O/3m-vhb-tape-specialty-tape-4910.pdf and https://multimedia.3m.com/mws/media/1416405O/vhb-4910f-tds-gb.pdf. Both returned a Cloudflare "Attention Required" page to curl, so no value is taken from them. Search-result snippets for these URLs described overlap shear and peel figures, but those figures were not on a page opened in this run and are not used.
- **Evidence it worked:** claimed only (manufacturer datasheets; no joint test).
- **Cost to us:** unknown (mass and part count not in these sources; tape thickness is given: 390 µm and 1150 µm).
- **Fit with our requirements:** Gives tape tensile and ABS adhesion, not a joint load on foam. A static-shear or holding-force number for a VHB-class tape on XPS is still needed; the 3M sheet is the likely source once a fetch route exists.

### Slot-and-tab, laser-cut plate glued into an XPS slot (method 7)
- **Rating:** None found. Not searched in this run.
- **Test basis:** None found.
- **Who did it:** None found.
- **Source:** None found.
- **Evidence it worked:** None found.
- **Cost to us:** unknown.
- **Fit with our requirements:** The fin-r/l landing-foot load (96.4 N drop peak per the validator) has no rating from this run; it needs a test or a foam-bond source (see method 1).

### Screws into printed PETG or heat-set inserts (method 8)
- **Rating:** None found.
- **Test basis:** None found.
- **Who did it:** None found.
- **Source:** None found. Searches: web search "3D printed PETG screw pull-out strength self-tapping insert FDM" (www.mdpi.com, arxiv.org): hits were PETG compression and tensile papers (not opened). The search summary says no screw pull-out data for FDM PETG was found; no page on this subject was opened.
- **Evidence it worked:** None found.
- **Cost to us:** unknown.
- **Fit with our requirements:** The tilt-servo-r/l M2 self-tapping screws in PETG have no rating from this run.

## Comparison
| Method | Rating as published | Converted | Test basis | Substrate | Source URL |
|---|---|---|---|---|---|
| Epoxy or glue into XPS | None found | n/a | None found | XPS | None found |
| PETG seat, 693ZZ bearing, steel pin | None found | n/a | None found | PETG | None found (MDPI 2073-4360/15/7/1660 returned 403) |
| Hinge tape on foam | None found (qualitative only) | n/a | None found | foam tape | https://www.flitetest.com/articles/RC_Plane_Hinge_Types |
| Prop on shaft or prop adapter | None found | n/a | None found (not searched) | n/a | None found |
| Hook-and-loop strap and pad | "medium peel and shear" (no number) | n/a | None found | nylon woven hook and loop | https://www.velcro.com/wp-content/uploads/sites/44/2020/07/VELCRO%C2%AE-Brand-Made-in-USA-Industrial.pdf |
| Foam tape (tesa 4964, cloth tape, not VHB) | 80 N/cm tensile; 7.3 N/cm ABS adhesion (initial) | 80 N/cm = 160 N per 20 mm (converted, illustration); 7.3 N/cm (no conversion) | test standard not stated on page | ABS | https://www.tesa.com/en-us/industry/tesa-4964.html |
| Foam tape (tesa 4952, PE foam, not VHB) | 10 N/cm tensile; 5 N/cm ABS adhesion (initial) | 10 N/cm = 20 N per 20 mm (converted, illustration); 5 N/cm (no conversion) | test standard not stated on page | ABS | https://www.tesa.com/en/industry/tesa-4952-4.html |
| VHB-class foam tape (3M VHB 4910) | not opened (Cloudflare block) | n/a | n/a | n/a | https://multimedia.3m.com/mws/media/2366536O/3m-vhb-tape-specialty-tape-4910.pdf (blocked) |
| Slot-and-tab into XPS | None found (not searched) | n/a | None found | n/a | None found |
| Screws into PETG or heat-set insert | None found | n/a | None found | PETG | None found |

## Gaps
- No 693ZZ static load figure: no bearing data page on an allowed host was reached. The tilt-r/l seat needs a bearing datasheet (for example the bearing maker's page) or an FEA or test.
- No 3M VHB 4910 value: both multimedia.3m.com PDFs returned a Cloudflare "Attention Required" page to curl. Retry through a different route or ask the conductor to approve a WebFetch-free path. Search-result snippets from 3M are not used.
- MDPI pin-bearing paper 2073-4360/15/7/1660 returned 403 (Access Denied) from the proxy. Its PLA/ABS data is not PETG and would not be a rating anyway.
- No XPS strength datasheet (tensile, shear, compressive) with a test standard was opened. The only XPS hit (MDPI 2073-4360/12/1/47) returned HTML without PDF text.
- No epoxy-to-XPS or epoxy-to-EPS pull test was found.
- No hook-and-loop shear or peel number with a test method: the Velcro brochure is qualitative. The Velcro product pages returned by search were not opened.
- No prop-adapter or prop-retention data was searched.
- No screw pull-out data for FDM PETG or heat-set inserts was found.
- Searches made (about 30 calls in total, including fetches): VHB 4910 data sheet (WebSearch on multimedia.3m.com and www.3m.com); hook-and-loop strap shear (WebSearch, patents only); tesa foam tape holding force (WebSearch, www.tesa.com); FDM PETG pin-bearing (WebSearch, www.mdpi.com); hinge-tape pull test (WebSearch, rcgroups and flitetest); foam UAV joint pull test (WebSearch, arxiv.org); XPS strength (WebSearch, mdpi and arxiv); PETG screw pull-out (WebSearch, mdpi and arxiv); epoxy into EPS pull-out (WebSearch, mdpi and arxiv); Velcro industrial strap data (WebSearch, www.velcro.com).
- Concept A joint note (knowledge/sources/dbf-concept-a-joint-capacities.md) read for joint methods only: it records "none found" for the foam-tape and strap lines and the one 38.8 N value is a design input in cad/amodel/electrical.py, not a published rating. Not used here.
