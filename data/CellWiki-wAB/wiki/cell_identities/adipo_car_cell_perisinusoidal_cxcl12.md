---
id: adipo_car_cell_perisinusoidal_cxcl12
type: cell_identity
granularity: cell_type
title: Adipo-CAR Cell — Peri-Sinusoidal Cxcl12+ Alpl− Leptin-Receptor-hi Bone Marrow Stromal Cell (VCAM1+ CD200-mid CD61-lo)
aliases: [Adipo-CAR, AdipoCAR, Adipo-CXCL12-abundant reticular cell, Cxcl12-abundant reticular cell (adipogenic), LepR+ stromal cell, Adipo-CAR cell]
cl_id: CL:0002506
parent: ng2_msc_bone_marrow_pseudotime_apex
confused_with: [osteo_car_cell_arteriolar_cxcl12_alpl, ng2_msc_bone_marrow_pseudotime_apex, bm_endothelial_sinusoidal_emcn, endosteal_fibroblast_pdpn_pdgfra_col1a1_low, adipocyte_white_subcutaneous_basal_had1]
core_signature:
  rna:
    pos: [CXCL12, LEPR, KITL, VCAM1]
    lo: [ALPL, SP7]
    neg: [PDPN, TAGLN, PECAM1]
  protein:
    pos: [VCAM1, CD200, CD61, CXCL12]
---

# Adipo-CAR Cell (Peri-Sinusoidal)

> Peri-sinusoidal `Cxcl12+ Alpl− Lepr-hi` bone marrow stromal cell that **ensheaths Emcn+ sinusoids** and is the principal `Cxcl12` protein producer; one of the two CAR arms of the Baccin mesenchymal taxonomy.

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J)
- **RNA** (`10x scRNA-seq`, whole femur): +Cxcl12[r1], +Lepr[r1], +Kitl[r1], **-Alpl**[r1], lo:Sp7[r1], -Pdpn[r1], -Tagln[r1], -Pecam1[r1]
- **Protein / surface proxy**: VCAM1+, CD200-mid, CD61-lo — the `CD200mid CD61lo` surface bin separating Adipo-CAR from the `CD200hi CD61hi` Osteo-CAR[r1]
- **Spatial** (`immunofluorescence`): ensheaths **Emcn+ sinusoids** — peri-sinusoidal position, the `sinusoidal niche` stromal partner of [[bm_endothelial_sinusoidal_emcn]][r1]
- **Spatial** (`CIBERSORT deconvolution of LCM-seq`): contributes to the **sinusoidal niche** profile, and the sinusoidal niche carries the largest `Cxcl12`/`Kitl` output among the four dissected niches[r1]
- **Spatial** (`RNA-Magnet`): predicted destination = **sinusoidal niche**, matching its LCM-seq enrichment[r1]
- **Transcriptomic correspondence**: transcriptome similar to **LepR-Cre-labelled** stromal cells (i.e. the classic `LepR+` CAR pool)[r1]
- **Functional class**: a **"professional cytokine-producing cell"** — highest cytokine diversity and highest cytokine-mRNA fraction in the marrow, sourcing `Cxcl12`, `Kitl(Scf)`, `Il7`, `Csf1`[r1]

### Mus musculus · Femur Bone Marrow (normal, steady state)
- **RNA** (`10x scRNA-seq`, Lepr-Cre tdTomato⁺ sort): the **adipogenic pole of the LepR⁺ MSPC pseudotime** — hi:Mgp (**P1**)[r2] and hi:Lpl (**P2**)[r2]; +Vcam1 (hi)[r2], +Esm1[r2], +Cxcl12[r2], +Kitl[r2], lo:Alpl[r2]
- **Surface**: **Vcam1-hi, CD63-lo** — the `CD63-lo` bin is the Tikhonova counterpart of the Baccin `CD200-mid CD61-lo` Adipo-CAR surface read[r1,r2]
- **Functional enrichment**: **CFU-F enriched** (clonogenic stromal progenitors)[r2]; high correlation with the human **CD45⁻ CD271⁺ MSC** signature[r2]
- **Niche ligand output**: **major source of `Cxcl12`, `Kitl`, `Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2`** — i.e. the perivascular (LepR⁺) compartment dominates the perivascular cytokine pool, over the vascular endothelium[r2] → [[vascular_vs_nonvascular_niche_cytokine_output]]
- **Pseudotime position**: P1 (Mgp-high) and P2 (Lpl-high) sit at the **adipogenic end** of the P1/P2 ↔ P3/P4 continuum; P3 (Wif1-high) / P4 (Spp1-high Ibsp-high) are the osteogenic pole on [[osteo_car_cell_arteriolar_cxcl12_alpl]] → [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]]
- **5-FU (150 mg/kg i.p.)**: **P2 expands** at the expense of the osteolineage, and a **novel adipo-primed P5 state (n=161)** emerges[r2]; perivascular `Il7`/`Bmp4` **up** while `Wnt4` **down**[r2] → [[bone_marrow_5fu_stress_niche_response_program]]
- **Cross-study agreement**: Tikhonova P1/P2 are the transcriptomic realisation of the Baccin Adipo-CAR (`Cxcl12+ Alpl− Lepr-hi`); both studies independently place the dominant `Cxcl12`/`Kitl` output in the perivascular rather than the endothelial compartment[r1,r2]

## Distinguishing

- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: both are `Cxcl12+` CAR cells. The **usable split is `Alpl`**: Adipo-CAR is `Alpl−`, Osteo-CAR is `Alpl+`; secondarily `Lepr-hi / Sp7-lo` (Adipo) vs `Lepr-lo / Sp7-hi` (Osteo), and surface `CD200-mid CD61-lo` vs `CD200-hi CD61-hi`[r1]. The Tikhonova axis is a **continuous pseudotime, not a hard boundary**: **P1 `Mgp-hi` / P2 `Lpl-hi` (adipogenic) vs P3 `Wif1-hi` / P4 `Spp1-hi Ibsp-hi` (osteogenic)**, with surface **`CD63-lo` vs `CD63-hi`**, and a 5-FU-induced adipo-primed **P5** appended on the adipogenic side[r2] → [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]].
- **vs [[bm_endothelial_arteriolar_sca1_ly6a]] / [[bm_endothelial_sinusoidal_emcn]]**: both endothelial subsets also produce `Dll4`, `Dll1`, `Ang`, `Sele`, and arterial EC detect `Cxcl12`/`Kitl` — but **`Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2` are perivascular (this page), not endothelial**; that ligand set is the cleanest way to separate the two compartments in a mixed dissociation[r2].
- **vs [[ng2_msc_bone_marrow_pseudotime_apex]]**: the MSC is `Cxcl12-neg/lo Alpl+ Cspg4+ Nes+` and sits at the pseudotime *apex*; Adipo-CAR is a downstream, niche-anchored terminal of that hierarchy[r1].
- **vs [[bm_endothelial_sinusoidal_emcn]]**: both compose the sinusoidal niche, but sinusoidal EC is `Pecam1+ Cdh5+ Emcn+` and `Cxcl12-low` relative to CAR cells — the sinusoidal niche's `Cxcl12`/`Kitl` reservoir is **stromal, not endothelial**[r1].
- **vs marrow adipocyte**: Adipo-CAR is an *adipogenic-primed* reticular cell, not a lipid-laden mature adipocyte; the `Adipo-` prefix denotes the adipogenic CAR arm, and mature marrow adipocytes were not the resolving unit of this dataset[r1].

## Annotation Pitfalls

- **`Alpl` cannot be used at the endosteum**: the report explicitly states `Alpl` is **ubiquitous at the endosteal lining**, preventing CAR-score normalization there — so an `Alpl+` call in endosteal material does **not** convert an Adipo-CAR into an Osteo-CAR[r1].
- **`Cxcl12` transcript vs protein**: Adipo-CAR is the **main Cxcl12 protein producer** by immunofluorescence, but droplet scRNA-seq `Cxcl12` counts are low-abundance and dropout-prone; do not score CAR identity on `Cxcl12` transcript alone[r1].
- **Sinusoids are widespread**: `Emcn+` sinusoids extend into the **(sub)endosteal** region, so "peri-sinusoidal" is **not** equivalent to "central marrow" — a sub-endosteal Adipo-CAR is expected and not a misannotation[r1].
- **Niche inference is deconvolution**: sinusoid assignment comes from CIBERSORT deconvolution of LCM-seq profiles (plus IF), not from in-situ single-cell spatial capture[r1].
- **`Mgp`/`Lpl` are state markers, not identity markers**: `Mgp-hi` (P1) and `Lpl-hi` (P2) are **positions along a continuous adipogenic pseudotime**; a P2 cell is not a different cell type from a P1 cell, and P5 is a *stress-induced state*, not a new lineage[r2] → [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]].
- **`Vcam1-hi CD63-lo` is not available from transcript alone**: `Vcam1` transcript is a reliable positive, but the CD63/CD200/CD61 split separating Adipo-CAR from Osteo-CAR is a **surface-protein** read — do not substitute it with transcript proxies when comparing the two CAR arms[r1,r2].

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grünschläger, F., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3
- [r2] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Alias merge**: Tikhonova **P1 / P2** (`Mgp-hi` / `Lpl-hi` LepR⁺ MSPCs) map to this page; keep `P1 adipogenic MSPC`, `P2 adipogenic MSPC` and the 5-FU-induced `P5` state searchable as aliases/states here rather than as sibling cell_identity pages. P3/P4 belong to [[osteo_car_cell_arteriolar_cxcl12_alpl]].
- **Derived-batch provenance**: Tikhonova 2019 = 17,374 cells (9,622 steady-state + 7,752 post-5-FU), 11 steady-state clusters, Lepr-Cre × Rosa26-LSL-tdTomato (with VEcad-Cre and Col2.3-Cre arms), CD45⁻ Ter119⁻ tdTomato⁺ sort, 10x scRNA-seq, Seurat CCA + MAST DE[r2] — see [[tikhonova2019_bone_marrow_microenvironment_scrna]].

- Cell Ontology anchor used: `CL:0002506` (CXCL12-abundant reticular cell); the same CL id is shared with [[osteo_car_cell_arteriolar_cxcl12_alpl]] in this batch — CL does **not** yet resolve the two CAR arms, so the two pages must be kept distinct by `Alpl` polarity rather than by ontology id[r1].
- **On the `parent` edge**: `parent: ng2_msc_bone_marrow_pseudotime_apex` follows the paper's own RNA-velocity hierarchy (MSC apex → CAR cells), **not** a proven clonal lineage[r1].
- Paired reading: [[car_cells_professional_cytokine_producers]], [[vascular_vs_nonvascular_niche_cytokine_output]], [[bone_marrow_niche_four_compartment_spatial_map]], [[hspc_continuum_broadly_distributed_no_niche_enrichment]].
- **Assay provenance**: 7,497 cells / 32 clusters, median 1,999 genes per cell, 8–12-week C57BL/6J females, whole-femur dissociation with differential dissociation/crush caveats (cluster frequencies are non-quantitative)[r1].