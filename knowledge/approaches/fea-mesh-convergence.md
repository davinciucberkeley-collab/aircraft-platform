---
id: fea-mesh-convergence
problem: How do FEA users show that a peak-stress result is mesh-independent, and what does each method cost (refinement count, ratio, acceptance criterion, singularity handling, elements through thickness)?
asked_by: plans/2026-12-02-concept-b-gaps.md S23
retrieved: 2026-12-09
---

## Approaches found

Scope note: the primary-source hosts in the brief (NASA GRC, NAFEMS, Autodesk, CU Boulder GSA, MIT OCW, Code_Aster, dhondt.de, NTRS, OSTI, MDPI, Wikipedia) were blocked or unreachable from this sandbox, so every source below is an arXiv preprint opened with curl. They are research papers, not textbook or vendor guidance. Quoted numbers are from the PDF text unless marked "abstract only".

### Grid Convergence Index (GCI) from Richardson extrapolation, three or more meshes
- **Who did it:** Aycan, Topuz, Kadem (aorta CFD, 2023); Wang, Jiang, Zhang, Zhang, Zhang, Luo (TPMS lattice FEM with solid elements, 2025). Bect, Zio, Perrin, Cannamela, Vazquez (2021) compare the GCI paradigm with a Bayesian/Gaussian-process alternative; abstract only.
- **Source:** https://arxiv.org/pdf/2309.05509 (read as PDF text); https://arxiv.org/pdf/2506.04028 (read as PDF text); https://arxiv.org/abs/2103.14559 (abstract only)
- **Evidence it worked:** 2506.04028 reports a GCI study of effective Young's modulus on three element sizes (0.1, 0.2, 0.4 mm). Two-parameter voxel model: p = 2.756, GCI12 = 1.031 %, GCI23 = 6.965 %, Ra = 1.00005. Plain voxel model: p = 1.358, GCI12 = 15.932 %, GCI23 = 40.838 %, Ra = 0.99999. Ra is the asymptotic-range check, and the paper says Ra near 1 means the solution is in the asymptotic range. 2309.05509 is CFD (wall shear stress, five mesh resolutions per geometry) and reports Tet-mesh failures: "an extreme order of convergence value, such as p=18.77 for the medium mesh triplet of Tet, was observed alongside a small GCI value", and "the medium mesh triplet of Tet and Poly-Hexacore exhibit high GCI values of 24% and 14% for WSS". Both papers state Roache's safety factor: "Fs = 3 is used when two sets of element sizes are used and Fs = 1.25 for three and more sets of element sizes" (2506.04028). 2309.05509 gives the same rule: "3.0 for two different grid spacings, and 1.25 for three or more".
- **Cost to us:** Three meshes minimum for p and the asymptotic check (Ra), plus a second triplet if the first fails. The solver run count is about 3x per study, and each run must be in the monotonic range. The papers report that tetrahedral meshes gave non-monotonic or divergent results. Mass and part count: unknown (not applicable). Build time: unknown.
- **Fit with our requirements:** Gives a quantitative error band (GCI %) and an explicit test (Ra near 1) that could answer review R17. It is most defensible on a smooth, non-singular quantity. Our peak sits at a clamp, so the raw peak may not be in the asymptotic range (see the next approach).

### Three nested meshes, monotonic check, floor from the two finest meshes
- **Who did it:** Kamche, Franklin (2026), brake-disc emulator verification on a carbon-carbon aircraft brake disc, peak von Mises stress.
- **Source:** https://arxiv.org/pdf/2607.16447 (read as PDF text; abstract at https://arxiv.org/abs/2607.16447)
- **Evidence it worked:** Measured. Three nested meshes at 15, 8 and 4 mm (10645, 60914 and 391480 nodes). Peak von Mises: 107.22, 213.84 and 225.70 MPa, "demonstrating monotonic convergence where the coarsest mesh under-resolves the stress concentrations." The author avoided Richardson extrapolation on the coarse mesh "because the coarse mesh lies outside the asymptotic convergence regime", and estimated the floor from the two finer meshes: relative difference 0.0525 to 0.0640 for von Mises (11.85 MPa at the reference case). The paper calls the stress floor "more sensitive and case-dependent" than temperature (relative difference 0.002).
- **Cost to us:** Three meshes, with the coarsest mesh discarded from the floor. Element type is not stated in the text read. Build time: unknown. The paper runs on a 4 mm finest mesh, which is much coarser than our 1.5-element-per-wall target, so the trend may not carry over directly.
- **Fit with our requirements:** Closest match to the question. It shows a peak-stress floor expressed as a percent between the two finest meshes, and it gives a concrete example where the coarse mesh is outside the asymptotic range. It does not give a threshold that should be adopted; that is a conductor decision.

### Singularity handling: local refinement or evaluate away from the corner
- **Who did it:** Wichrowski, Noomen (2026), CutFEM for finite-strain elasticity with corner singularities.
- **Source:** https://arxiv.org/abs/2607.02334 (abstract only; full PDF not read)
- **Evidence it worked:** Claimed in abstract. "The exact solution's corner singularity caps the convergence rate identically for fitted and unfitted methods. Local mesh refinement removes this bound: we verify the recovery of optimal rates numerically for first-order elements." The result is for a Kolosov-Muskhelishvili-type corner at mixed Dirichlet-Neumann junctions, and the abstract says the method "attains optimal h-convergence for quadratic and cubic elements on a smooth test case."
- **Cost to us:** Local refinement at the corner, so a second, locally refined mesh region. Complexity: moderate; needs a graded or local mesh. Build time: unknown.
- **Fit with our requirements:** Supports the idea that the peak at a re-entrant or clamp corner should not be judged by global refinement alone. It is a CutFEM paper, not a CalculiX or tetrahedral study, so transfer is indirect.

### Recovered-stress error estimation (superconvergent patch recovery)
- **Who did it:** Soriano, Estrada, García, Fernández (2012), SPR-type recovery with equilibrium and displacement constraints, with h-adaptive refinement.
- **Source:** https://arxiv.org/abs/1211.3821 (abstract only; full PDF not read)
- **Evidence it worked:** Claimed only in abstract: "the converge rate of the error of the recovered solution is higher than that of the FE one." No numbers were read.
- **Cost to us:** Needs post-processing of the stress field and an error estimator; no refinement ratio given in the abstract. Build time: unknown.
- **Fit with our requirements:** Possible alternative to counting meshes, but it estimates error in a recovered field, which would need a separate check on our CalculiX output. Evidence is weak here.

## Comparison
| Approach | Mass | Parts | Complexity | Evidence |
|---|---|---|---|---|
| GCI with Richardson, three or more meshes (Fs = 1.25; Ra check) | not applicable | not applicable | medium: at least three runs plus p and Ra calculation; tetrahedral results diverged in one study | measured: TPMS modulus GCI12 1.031 % and 15.932 % (two modeling methods); aorta Tet GCI 24 % (WSS); papers, not validated against a standard |
| Three nested meshes, two finest for floor (no Richardson on coarse) | not applicable | not applicable | low to medium: three runs, one floor calculation | measured: brake disc peak von Mises 213.84 vs 225.70 MPa; floor 5.25 to 6.40 % |
| Local refinement at singular corner | not applicable | not applicable | medium to high: graded or local mesh | claimed only (abstract): optimal rates recovered for first-order elements after local refinement |
| Superconvergent-patch recovered stress error estimate | not applicable | not applicable | medium: post-processing and estimator | claimed only (abstract) |

## Gaps
- **Quadratic tetrahedra through thickness for bending:** not found in any opened source. The arXiv searches for "second-order tetrahedra", "quadratic tetrahedral" and "locking" returned no relevant papers. The "two quadratic layers" figure in earlier search snippets is unverified and is not used here.
- **Acceptance criterion:** no opened source gives a fixed percent threshold for peak stress between the two finest meshes. The only numbers are 5.25 to 6.40 % (brake disc, one case-set) and GCI values reported per study. The conductor must choose a threshold, with a source.
- **Peak at a clamp or re-entrant corner:** only one opened source (2607.02334, abstract) addresses singularities, and it is a CutFEM paper. The question of excluding a band around the clamp (our 2 mm) and how to pick the band width is not answered by any opened source.
- **Blocked primary sources:** NASA GRC GCI tutorial, NAFEMS mesh convergence article, Autodesk mesh convergence help, CU Boulder GSA mesh convergence, MIT OCW, Code_Aster, dhondt.de (CalculiX), NTRS, OSTI and Wikipedia were unreachable (DNS failure from WebFetch, then curl reported blocked per coordinator). MDPI returned 403. These are the sources most likely to give the CalculiX/NAFEMS-specific guidance the brief asked for.
- **Transfer:** all numerical evidence is from CFD, lattice modulus, or a brake-disc stress model with a different mesh range (4 to 15 mm). None uses 1.5-element-per-wall meshing on 3D-printed PETG parts.
