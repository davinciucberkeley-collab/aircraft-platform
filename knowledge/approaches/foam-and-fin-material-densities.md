---
id: foam-and-fin-material-densities
problem: Find sourced densities (kg/m³, with product and grade) for concept B's hot-wire XPS wing foam and for candidate laser-cut fin materials (3 mm birch ply, coroplast, depron/EPP, acrylic, G10/FR4).
asked_by: plans/2026-12-02-concept-b-gaps.md S22
retrieved: 2026-12-02
---

## Approaches found

Only three sourced density values were found in pages I opened. All other fields are "not found" because the sources were blocked or did not cover them.

### XPS foam board, Depron-branded extruded polystyrene (flooring grade)
- **Who did it:** Depron (product line). Datasheet "Depron® Flooring Panels 3 and 6 mm" is hosted as an RCGroups attachment; the sheet names no separate manufacturer.
- **Source:** https://www.rcgroups.com/forums/showatt.php?attachmentid=2151773 (PDF, 3 pages, opened; text extracted with pdftotext)
- **Evidence it worked:** Measured datasheet values, not RC-tested. "Foam density" 40 kg/m³ for the 3 mm panel and 33 kg/m³ for the 6 mm panel, test method EN ISO 845. Material stated as "Extruded Polystyrene foamsheets", colour dark-grey, sheet 1250 x 800 mm.
- **Cost to us:** Mass for concept B's wing volume (4.0e6 mm³ = 4.0 L, arithmetic): 33 kg/m³ gives about 132 g; 40 kg/m³ gives about 160 g. Laser cutting and hot-wire suitability: not stated.
- **Fit with our requirements:** Usable as a sourced XPS density, but it is a flooring insulation panel, not a hot-wire RC board. The grade used for concept B is not named in the plan.

### XPS hobby estimate (fuselage foam, Hackaday build log)
- **Who did it:** Hackaday.io project "Arduino RC airplane", log by user 0xF (06/27/2016).
- **Source:** https://hackaday.io/project/12432-arduino-rc-airplane (opened)
- **Evidence it worked:** Claimed only. The log says "Data (very rough numbers)": "XPS foam density (fuselage) - 28 to 45 Kg/m3 (lets say 35)". No product, grade, or measurement.
- **Cost to us:** At 35 kg/m³ the wing volume gives about 140 g (arithmetic). Range 28–45 kg/m³ gives about 112–180 g.
- **Fit with our requirements:** Sanity range for XPS only. Not a measured spec.

### Foam board weight variation (Flite Test article, reader comments)
- **Who did it:** Flite Test, article "There is Foam Board and there is Foam Board".
- **Source:** https://www.flitetest.com/articles/there-is-foam-board-and-there-is-foam-board (opened)
- **Evidence it worked:** Claimed only, and from reader comments, not the author's data. One commenter says a local NZ foam board is "around 30% heavier" than the 6 mm Depron in a Flite Test speed kit. Another says a coroplast version of a plane was heavier and needed a bigger motor. No density values in the article.
- **Cost to us:** Not stated in kg/m³.
- **Fit with our requirements:** Qualitative only. Supports weighing a sample of the actual board or sheet before trusting any density.

### Fin materials (3 mm birch ply, coroplast, EPP, acrylic, G10/FR4)
- **None found** with an opened source giving density. Searches were run for each material; the results were either search snippets from pages I could not open, or hobbyist threads with no density. The Flite Test and RCGroups sources above are the only fin-relevant pages opened, and neither gives a density for these materials. No laser-cut suitability note was found in any opened source.

## Comparison
| Approach | Mass (density) | Parts | Complexity | Evidence |
|---|---|---|---|---|
| XPS, Depron flooring-grade datasheet (3 mm / 6 mm) | 40 / 33 kg/m³ (EN ISO 845) | n/a (material) | hot-wire / laser-cut suitability not stated | measured datasheet value |
| XPS, hobby estimate (Hackaday) | 28–45 kg/m³ (author assumed 35) | n/a | not stated | claimed only |
| Foam board, reader comments (Flite Test) | not found in kg/m³; "~30% heavier" by supplier | n/a | not stated | reader anecdote |
| 3 mm birch ply | not found | n/a | laser suitability not stated | none opened |
| Coroplast (corrugated PP) | not found | n/a | not stated | none opened |
| Depron / EPP sheet (RC grade) | not found; flooring-grade XPS 33–40 kg/m³ only | n/a | not stated | none for RC grade |
| Acrylic (cast or extruded) | not found | n/a | not stated | none opened |
| G10 / FR4 | not found | n/a | not stated | none opened |

**Placeholder check (arithmetic from the figures above, not a source):**
- Wing: 233 g over 4.0e6 mm³ implies about 58 kg/m³. That is above the 28–45 kg/m³ range in the opened sources, so the 233 g placeholder looks heavy for XPS.
- Fins: 20 g over 174 cm³ implies about 115 kg/m³. At the 33–40 kg/m³ flooring-grade XPS density, 174 cm³ would weigh about 5.7–7.0 g. No opened source gives a density for ply, coroplast, acrylic, or G10 to compare against the 115 kg/m³ figure.

## Gaps
- **Blocked by proxy (403, not retried):**
  - Owenscorning.com / cdn.shopify.com Foamular 250 datasheet (cdn.shopify.com PDF).
  - idi-insulation.com FOAMULAR-250 PDF.
  - metsagroup.com birch plywood datasheet.
  - en.wikipedia.org Plywood and Extruded_polystyrene pages.
  - www.mdpi.com HTML and PDF pages (1999-4907/13/2/142, 1999-4907/14/1/96, 2073-4360/12/1/47), even though www.mdpi.com is on the brief's allowed list.
  - mdpi-res.com forests-16-00622 PDF.
  - boedeker.com G-10 FR-4 page.
  - interstateplastics.com cast acrylic and PP fluted PDFs.
  - coroplast.com Coroplast Print PDF.
- **Guessed URL that returned 404:** https://www.flitetest.com/articles/hot-wire-foam-cutting.
- **Search-only leads (not opened, so no values used here):** search snippets mentioned values for Foamular 250 and birch plywood (MDPI, Metsä), G10/FR4 (about 1.8–1.85 g/cm³), cast acrylic (about 1.19 g/cm³), and corrugated PP (gsm ranges, not kg/m³). These need an opened source before use. The publishers are named here without URLs.
- **Not found in any opened source:** 3 mm birch ply density, coroplast density, EPP density (RC grade), acrylic density, G10/FR4 density, and laser-cut suitability for all fin candidates.
- **Concept B grade:** the XPS grade or brand for the hot-wire wing is not named in the plan, so the 33–40 kg/m³ flooring value may not match the board actually bought.
- **Suggested check:** weigh a 100 x 100 mm sample of each candidate board or sheet and measure its thickness to get density directly. The conductor should decide whether that is worth doing before changing the placeholders.
