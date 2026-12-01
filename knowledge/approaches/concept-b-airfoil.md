---
id: concept-b-airfoil
problem: Find 2-4 reflexed flying-wing airfoil candidates for concept B (220 mm chord, 17 m/s, Re about 1.5e5-2.5e5) with thickness at the internal-part stations.
asked_by: plans/2026-12-01-concept-b-detailed.md S20
retrieved: 2026-12-01
---

STATUS: coordinates and station thicknesses are from the UIUC files. NO published polar was obtainable (airfoiltools.com unresolvable/reset on retry; mh-aerotools.de, aerodesign.de, bigfoil.com, www3.nd.edu proxy 403; UIUC Airfoils at Low Speeds PDF has none of these sections). All Cm0 and Clmax numbers below are COMPUTED, NeuralFoil 0.3.3 (pip, model xlarge), alpha -4..14 deg step 0.5, NOT a published polar. Cm is about the quarter chord. Cm0 = Cm interpolated at Cl=0 on the pre-stall branch. Confidence flags from NeuralFoil: E186 0.61-0.75 and MH 64 0.64-0.80 at Clmax (low); others 0.92-0.98.

## Approaches found

### MH 45
- **Who did it:** listed in UIUC coordinate database; designer and flying-wing use not verified from an opened source.
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/mh45.dat (coordinates, opened); https://m-selig.ae.illinois.edu/ads/coord_database.html (listing, opened)
- **Evidence it worked:** not found (no polar or flight data opened)
- **Cost to us:** none beyond fit; t/c 9.85% at 27.6% chord, camber 1.71% at 32.1% (computed from file); Cm0 not found; Clmax not found
- **Fit with our requirements:** thickness at x=28/45/62/113.5/125/136.5 mm = 18.8/21.2/21.6/17.0/15.3/13.3 mm. Battery 22 mm over x 28-62: max 21.6 mm, no margin for skin. Servos 24 mm: do not fit (17.0 at 113.5). FC 13.5 mm at x115-145: fits only at x<=136.5 with skin margin ~0 (13.3 at 136.5 is below 13.5). GPS may protrude.

### MH 60
- **Who did it:** listed in UIUC database; designer not verified
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/mh60.dat (opened)
- **Evidence it worked:** not found
- **Cost to us:** t/c 10.08% at 27.7%, camber 1.82% at 36.9%; Cm0, Clmax not found
- **Fit with our requirements:** 19.1/21.6/22.2/17.8/16.0/14.0 mm. Battery 22 mm just fits at x 62 (22.2) but not x 28 (19.1) or 45 (21.6); servos 24 mm do not fit; FC 13.5 mm fits at x<=136.5 with no skin margin.

### S5010
- **Who did it:** listed in UIUC database; designer not verified
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/s5010.dat (opened)
- **Evidence it worked:** not found
- **Cost to us:** t/c 9.83% at 27.6%, camber 2.20% at 27.6%; Cm0, Clmax not found
- **Fit with our requirements:** 18.5/20.9/21.6/17.0/15.1/13.1 mm. Same pattern as MH 45: battery 22 mm does not fit; servos 24 mm do not fit.

### E186
- **Who did it:** listed in UIUC database; designer not verified
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/e186.dat (opened)
- **Evidence it worked:** not found
- **Cost to us:** t/c 10.27% at 31.0%, camber 1.31% at 26.7%; Cm0, Clmax not found
- **Fit with our requirements:** 18.1/21.2/22.5/18.5/16.6/14.6 mm. Thickest at the rear stations; battery fits only at x 62 (22.5); servos 24 mm do not fit (18.5 max at 113.5); FC fits to x 136.5 (14.6 > 13.5).

Note: MH 64 also fetched (https://m-selig.ae.illinois.edu/ads/coord/mh64.dat), t/c 8.58%, 16.5/18.5/18.9/14.9/13.4/11.7 mm; not saved (thinner, fits less).

### EH 2.0/12 (thicker, 12%)
- **Who did it:** listed in UIUC database; designer not verified
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/eh2012.dat (opened)
- **Evidence it worked:** not found
- **Cost to us:** t/c 11.99% at 28.8%, camber 1.99% at 25.9%; computed Cm0 -0.007 (Re 1.5e5) / +0.006 (2.5e5); computed Clmax 1.14
- **Fit with our requirements:** 22.0/25.3/26.3/22.3/20.5/18.4 mm. Battery 22 mm fits at x 28-62 with 0-4 mm spare (22.0 at x 28 has no skin margin); servos 24 mm do not fit at x 113.5-136.5 (22.3 down to 18.4).

### MH 78 (thicker, 14.45%)
- **Who did it:** listed in UIUC database; designer not verified
- **Source:** https://m-selig.ae.illinois.edu/ads/coord/mh78.dat (opened)
- **Evidence it worked:** not found
- **Cost to us:** t/c 14.45% at 20.4%, camber 2.68% at 16.8%; computed Cm0 +0.033 / +0.044; computed Clmax 1.11 (1.5e5) / 1.42 (2.5e5), so the Re 1.5e5 value is much lower
- **Fit with our requirements:** 29.6/31.8/31.1/22.8/20.4/17.9 mm. Battery fits with 7-10 mm spare; servos 24 mm fit only near x 113.5 (22.8 is still below 24), so move servos forward to x <= ~100 or lie them flat. Cm0 is positive; MH 78 reflex vs sweep trim not assessed. Whether it is a flying-wing section: not verified.

Also computed (not saved): EH 3.0/12 (eh3012.dat, 11.98%, 22.0/25.3/26.3/22.3/20.4/18.3 mm), Cm0 -0.004/+0.006, Clmax 1.24/1.22; MH 64 Cm0 -0.031/-0.018, Clmax 1.06/1.09.

## Comparison
Cm0 and Clmax: computed, NeuralFoil 0.3.3, not a published polar; shown as Re 1.5e5 / 2.5e5.
| Name | t/c | Cm0 (computed) | Clmax (computed) | mm at x=28/45/62/113.5/125/136.5 | Fits / needs moves | Source |
|---|---|---|---|---|---|---|
| MH 45 | 9.85% @27.6% | -0.018 / -0.007 | 1.20 / 1.23 | 18.8/21.2/21.6/17.0/15.3/13.3 | battery and servos need moves | uiuc coord/mh45.dat |
| MH 60 | 10.08% @27.7% | -0.020 / -0.008 | 1.19 / 1.21 | 19.1/21.6/22.2/17.8/16.0/14.0 | battery marginal at x 62 only; servos move | uiuc coord/mh60.dat |
| S5010 | 9.83% @27.6% | -0.013 / -0.004 | 1.24 / 1.24 | 18.5/20.9/21.6/17.0/15.1/13.1 | as MH 45 | uiuc coord/s5010.dat |
| E186 | 10.27% @31.0% | -0.000 / +0.010 (low confidence) | 1.00 / 1.01 (low confidence) | 18.1/21.2/22.5/18.5/16.6/14.6 | battery marginal; servos move | uiuc coord/e186.dat |
| EH 2.0/12 | 11.99% @28.8% | -0.007 / +0.006 | 1.14 / 1.14 | 22.0/25.3/26.3/22.3/20.5/18.4 | battery fits; servos move/lie flat | uiuc coord/eh2012.dat |
| MH 78 | 14.45% @20.4% | +0.033 / +0.044 | 1.11 / 1.42 | 29.6/31.8/31.1/22.8/20.4/17.9 | battery fits; servos near x 113.5 only just not | uiuc coord/mh78.dat |

Thickness is geometric from the saved coordinates, no skin subtracted. Cm0 below zero means nose-down moment, i.e. not a self-trimming reflexed section for a tailless wing without other trim.

## Gaps
- No published polar obtained; all aerodynamic numbers are NeuralFoil estimates (include its own error, especially E186 and MH 64, and at Clmax).
- Servo bay (x 113.5-136.5, 24 mm) does not fit in any candidate; the thickest, MH 78, gives 22.8 mm at x 113.5 only.
- Not checked: PW51, other reflexed 12-15% sections beyond EH 2.0/12, EH 3.0/12, MH 78. Whether MH 78 is a tailless section is unverified.
