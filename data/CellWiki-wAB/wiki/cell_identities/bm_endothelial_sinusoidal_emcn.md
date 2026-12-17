---
id: bm_endothelial_sinusoidal_emcn
type: cell_identity
granularity: cell_type
title: Bone Marrow Sinusoidal Endothelial Cell (Emcn+; widespread incl. sub-endosteal; sinusoidal niche anchor)
aliases: [Sinusoidal endothelial cell, BM sinusoidal EC, Emcn+ sinusoidal endothelium, Bone marrow sinusoid endothelium]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [bm_endothelial_arteriolar_sca1_ly6a, adipo_car_cell_perisinusoidal_cxcl12, arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, endothelial_cell]
core_signature:
  rna:
    pos: [EMCN, CDH5, PECAM1]
    neg: [LY6A]
  protein:
    pos: [EMCN, CD31]
    neg: [SCA-1]
---

# Bone Marrow Sinusoidal Endothelial Cell (Emcn+)

> `Emcn+` sinusoidal endothelium of the bone marrow — broadly distributed throughout the marrow **including the (sub-)endosteal region**. It is the **anchor of the sinusoidal niche**, and together with [[adipo_car_cell_perisinusoidal_cxcl12]] forms the marrow's **principal `Cxcl12`/`Kitl` reservoir**[r1].

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J female)
- **RNA** (`10x scRNA-seq`): +Emcn[r1] (sinusoidal EC marker); endothelial core `Cdh5`/`Pecam1(CD31)`-positive as the parent gate requires[→[[endothelial_cell]]]
- **Protein** (`immunofluorescence`): EMCN+ CD31+ sinusoids; the CD31+ signal is what separates this `Emcn+` lumen from the `Pdpn+` fibroblast sleeve and the `Cxcl12+` Adipo-CAR layer[r1]
- **Distribution**: wide marrow distribution, **including sub-endosteal** sinusoids — so `Emcn+` vessels are not a purely central/medullary feature[r1]
- **Niche composition** (`LCM-seq` deconvolution + IF): the **sinusoidal** niche contains **sinusoidal EC + Adipo-CAR**; Adipo-CAR **ensheath `Emcn+` sinusoids** in a peri-sinusoidal position[r1] → [[bone_marrow_niche_four_compartment_spatial_map]]
- **Cytokine economy**: sinusoidal EC + Adipo-CAR constitute the **principal Cxcl12/Kitl reservoir**; the summed cytokine pool is enriched in sinusoidal (and arteriolar) niches relative to the non-vascular niche (p<0.001, limma/voom + Wilcoxon)[r1] → [[vascular_vs_nonvascular_niche_cytokine_output]]
- **Method anchor**: sinusoidal EC was used as the **RNA-Magnet anchor** for the sinusoidal niche; the scoring recovers **Adipo-CAR → sinusoidal** attraction[r1] → [[rna_magnet_niche_attraction_prediction]]
- **Positional read**: this population is the correct denominator-lumen partner for "peri-sinusoidal" calls; their partner Adipo-CAR `Cxcl12+ Alpl− Lepr-hi` cells have a transcriptome similar to `LepR-Cre` cells[r1]
- **Caveat from the same study**: cluster frequency is **not quantitative** (differential dissociation efficiency plus bone-crushing samples); fibroblast abundance in particular is inflated in crushed bone[r1]

### Mus musculus · Femur Bone Marrow (normal, steady state)
- **RNA** (`10x scRNA-seq`, Cre-tdTomato lineage-sorted, VEcad-Cre): **V2 sinusoidal EC cluster** — hi:Stab2[r2], +Flt4(Vegfr3)[r2], +Icam1(CD54)[r2], +Emcn[r2], +Cdh5[r2], +Pecam1[r2], lo:Ly6a(Sca-1)[r2] → alias `V2 sinusoidal EC`
- **Protein / FACS gating**: within the VEcad-Cre tdTomato⁺ gate, the V1/V2 split is `Sca-1+ CD34+ Ly6C+` (arterial) vs `Stab2-hi` sinusoidal[r2]
- **Niche ligand output**: a **major source of `Dll4`, `Dll1`, `Ang` and `Sele`(E-selectin)** — shared with the arterial cluster, not exclusive to it[r2] → [[endothelial_dll4_notch_hspc_myeloid_bias_axis]]
- **`Cxcl12`/`Kitl`**: detected in the endothelial compartment but subordinate to the `LepR+` perivascular MSPCs, which dominate the perivascular cytokine pool (`Cxcl12`, `Kitl`, `Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2`)[r2] → [[adipo_car_cell_perisinusoidal_cxcl12]]
- **5-FU (150 mg/kg i.p.)**: vascular `Ang` **up** while `Dll4`/`Dll1`/`Sele` **down**; vascular/perivascular populations are lost and a cycling (`Mki67+`) fraction expands ~0.7% → 5.4%[r2] → [[bone_marrow_5fu_stress_niche_response_program]]
- **Cross-study agreement**: `Stab2-hi Flt4+ Icam1+` (Tikhonova V2) is the same sinusoidal endothelium described as `Emcn+` here; the marker sets are complementary, not conflicting — but note that **Tikhonova did not use `Emcn` as the V2 marker**, so the merge is by top-marker correspondence, not by exact gene match[r1,r2]
- **Method / caveat**: 2 markers of the sinusoidal programme (`Emcn`/`Stab2`) should be required together before calling a sinusoidal EC from a non-marrow-trained reference[r1,r2]

## Distinguishing

- **vs [[bm_endothelial_arteriolar_sca1_ly6a]]**: arterial EC are `Sca-1(Ly6a)+` arteriole-restricted, `Alpl+`, `Cxcl12-low`; sinusoidal EC are `Emcn+`. Note that the **arteriolar niche's** high cytokine output comes from the arteriolar wall mesenchyme, not from arterial EC[r1]. The Tikhonova pair gives a marker-level version of the same split: **`Stab2-hi`/`Flt4`/`Icam1(CD54)` (V2, sinusoidal) vs `Podxl`/`Icam2(CD102)`/`Ly6a-hi` (V1, arterial)**[r2].
- **Ligand expression is NOT discriminating**: `Dll4`, `Dll1`, `Ang` and `Sele` are produced by **both** sinusoidal (V2) and arterial (V1) endothelium[r2] — do not attribute a `Dll4`-high cell to the sinusoidal niche on ligand counts alone.
- **vs [[adipo_car_cell_perisinusoidal_cxcl12]]**: the CAR cell is the peri-sinusoidal partner — `Cxcl12+ Alpl− Lepr-hi`, VCAM1+ CD200-mid CD61-lo — and is `Pecam1−`/non-hematopoietic mesenchyme, not endothelium[r1]. A peri-sinusoidal CAR cell is **adjacent to** an `Emcn+` sinusoid, never **part of** it.
- **vs [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]] / [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]**: those are `Pdpn+ Pdgfra+` fibroblasts with no `Emcn`/`Cdh5` signal; note the shared `Pdpn` hazard — `Pdpn` marks marrow fibroblasts and lymphatic/acinar-type epithelia, **not** these blood sinusoids[r1].
- **vs [[endothelial_cell]] (lineage anchor)**: the marrow sinusoidal state keeps the core endothelial gate but adds the niche-anchor role; keep lineage annotations here, not on the lineage page.

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schimmelpfennig, M., Hernández-Malmierca, P., Nombela-Arrieta, C., Steinmetz, L. M., Trumpp, A., & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3
- [r2] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Alias merge**: the Tikhonova **V2 sinusoidal EC** cluster maps to this page; keep `V2 sinusoidal EC` and `Stab2-hi sinusoidal EC` searchable in `aliases` rather than opening a sibling page. The merge rests on convergent sinusoidal identity (`Stab2`/`Flt4`/`Icam1` ↔ `Emcn`), not on a shared marker — both studies restricted to CD45⁻ non-hematopoietic cells[r1,r2].
- **Derived-batch provenance**: Tikhonova 2019 = 17,374 cells (9,622 steady-state + 7,752 post-5-FU), 11 steady-state clusters, VEcad-Cre/Lepr-Cre/Col2.3-Cre × Rosa26-LSL-tdTomato, CD45⁻ Ter119⁻ tdTomato⁺ sort, 10x scRNA-seq, Seurat CCA + MAST DE[r2] — see [[tikhonova2019_bone_marrow_microenvironment_scrna]].

- **Sub-endosteal sinusoids break the "endosteum = arteriole" assumption**: because `Emcn+` sinusoids extend into the (sub-)endosteal region[r1], an endosteally-dissected LCM sample is **not** a pure osteoblast/arteriole neighbourhood — [[cibersort_deconvolution_of_lcmseq_niches]] is what separates the contributions.
- **Assay context**: 7,497 cells, 32 clusters, median 1,999 genes/cell; 8–12-week C57BL/6J females; spatial assignment by CIBERSORT deconvolution of LCM-seq niche profiles plus immunofluorescence — see [[lcm_seq_laser_capture_microdissection_rnaseq]].
- **Method use**: this page is the canonical sinusoidal anchor for [[rna_magnet_niche_attraction_prediction]]; reuse the same anchor cell when reproducing sinusoidal-attraction scores rather than re-deriving a "sinusoid" signature.
- **Related pages**: [[bone_marrow_niche_four_compartment_spatial_map]], [[vascular_vs_nonvascular_niche_cytokine_output]], [[hspc_continuum_broadly_distributed_no_niche_enrichment]].