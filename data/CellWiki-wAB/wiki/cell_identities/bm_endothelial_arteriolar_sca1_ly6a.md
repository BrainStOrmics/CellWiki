---
id: bm_endothelial_arteriolar_sca1_ly6a
type: cell_identity
granularity: cell_type
title: Bone Marrow Arterial Endothelial Cell (Sca-1/Ly6a+ Cdh5+ Pecam1+ Pdpn− CD31+; Alpl+ Cxcl12-low)
aliases: [Arterial endothelial cell, Arteriolar endothelial cell, BM arterial EC, Sca1+ arteriolar endothelium, CD31+ Sca1+ EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [bm_endothelial_sinusoidal_emcn, arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, smooth_muscle_cell, osteo_car_cell_arteriolar_cxcl12_alpl]
core_signature:
  rna:
    pos: [LY6A, CDH5, PECAM1]
    lo: [CXCL12, KITL]
    neg: [PDPN, EMCN]
  protein:
    pos: [CD31, SCA-1]
    neg: [PDPN]
---

# Bone Marrow Arterial Endothelial Cell (Sca-1+ CD31+)

> Endothelium of bone marrow **arterioles**, `Sca-1(Ly6a)+ Cdh5+ Pecam1(CD31)+ Pdpn−`; the luminal anchor of the **arteriolar niche** and a source of `Alpl` at the arteriolar wall. Expresses `Cxcl12`/`Kitl`, but **orders of magnitude below CAR cells**[r1].

## Contexts

### Mus musculus · Femur Bone Marrow (normal, 8–12 wk C57BL/6J female)
- **RNA** (`10x scRNA-seq`): +Cdh5[r1], +Pecam1[r1], +Ly6a(Sca-1)[r1], -Pdpn[r1]
- **Protein / immunofluorescence**: **CD31+ Sca1+** arterioles used as the morphological landmark of the arteriolar niche; arterial EC are `Pdpn−` while the immediately surrounding fibroblast layer is `Pdpn+`[r1]
- **`Alpl` (alkaline phosphatase)**: arterial EC are `Alpl+` — part of the reason ubiquitous `Alpl` at endosteal/arteriolar surfaces prevented CAR-score normalization there[r1]
- **`Cxcl12` / `Kitl`**: expressed, but at levels **orders of magnitude lower than CAR cells**; the principal `Cxcl12`/`Kitl` reservoir is the sinusoidal EC + Adipo-CAR pair[r1] → [[adipo_car_cell_perisinusoidal_cxcl12]], [[vascular_vs_nonvascular_niche_cytokine_output]]
- **Niche composition** (`LCM-seq` deconvolution): the **arteriolar** dissected tissue contains arterial EC, smooth muscle, arteriolar fibroblasts and Osteo-CAR; the arteriolar niche shows one of the highest net cytokine/growth-factor outputs (arteriolar + sinusoidal > non-vascular, p<0.001)[r1] → [[bone_marrow_niche_four_compartment_spatial_map]]
- **Method anchor**: arterial EC (with SMC) served as the **RNA-Magnet anchor** for the arteriolar niche; the scoring recovers Osteo-CAR → arteriolar attraction and SMC → arterial EC attraction[r1] → [[rna_magnet_niche_attraction_prediction]]
- **Caveats from the same study**: osteoclasts, neurons and mature megakaryocytes were missed (size-based loss)[r1]

### Mus musculus · Femur Bone Marrow (normal, steady state)
- **RNA** (`10x scRNA-seq`, Cre-tdTomato lineage-sorted, VEcad-Cre): **V1 arterial EC cluster** — hi:Ly6a(Sca-1)[r2], +Cdh5[r2], +Pecam1[r2], +Icam2(CD102)[r2], +Podxl[r2], +Cxcl12[r2], +Kitl[r2] → aliases `V1 arterial EC`
- **RNA** (`scRNA-seq`, arterial-vs-sinusoidal contrast): `Podxl` and `Icam2(CD102)` are the discriminators against the `Stab2-hi` sinusoidal cluster (V2)[r2]
- **Protein / FACS gating**: arterial EC sort as **Sca-1+ CD34+ Ly6C+**; the `Sca-1(Ly6a)+` surface split is the same axis used in the Baccin arteriolar anchor[r1,r2]
- **Niche ligand output**: a **major source of `Ang` (Angiogenin), `Dll4`, `Dll1` and `Sele`(E-selectin)** — i.e. the vascular Notch-ligand and adhesion arm of the arteriolar niche[r2] → [[endothelial_dll4_notch_hspc_myeloid_bias_axis]]
- **`Dll4` vs `Dll1`**: endothelium (both V1 and V2) is enriched for `Dll4`/`Dll1` relative to `Jag1`; functionally, **endothelial `Dll4` — not `Dll1` — controls HSPC lymphoid output**[r2]
- **5-FU (150 mg/kg i.p.)**: vascular `Ang` **up**, `Dll4`/`Dll1`/`Sele` **down**; vascular/perivascular cell numbers fall and the cycling fraction rises (~0.7% → 5.4%)[r2] → [[bone_marrow_5fu_stress_niche_response_program]]
- **Cross-study agreement**: `Cxcl12`/`Kitl` are detectable in arterial EC here (contra "absent"), but remain far below the sinusoidal EC + Adipo-CAR reservoir[r1,r2] — see **Contradiction C-BM-01** in `contradictions.md`
- **Method / caveat**: CD45⁻ Ter119⁻ tdTomato⁺ sort; Seurat CCA batch correction over 9,622 steady-state + 7,752 5-FU cells; cluster frequency not quantitative[r2]

## Distinguishing

- **vs [[bm_endothelial_sinusoidal_emcn]]**: sinusoidal EC are `Emcn+` and **widely distributed across the marrow including the (sub-)endosteal region**; arterial EC are `Sca-1(Ly6a)+` arteriole-restricted. `Sca-1` vs `Emcn` is the practical split, and the sub-endosteal `Emcn+` sinusoids mean that **"endosteal = arteriolar" must never be assumed**[r1]. A second, independent split is **`Podxl` + `Icam2(CD102)` (V1, arterial) vs `Stab2` -high + `Flt4/Vegfr3` + `Icam1(CD54)` (V2, sinusoidal)**[r2].
- **vs [[bm_endothelial_sinusoidal_emcn]] — ligand attribution**: **both** endothelial subsets express `Dll4`, `Dll1`, `Ang` and `Sele`, so ligand expression alone does **not** identify the subset; use the surface/transcript split above and remember the *function* was assigned to endothelial `Dll4` as a class, not to arterial EC specifically[r2].
- **vs [[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]**: the fibroblast is `Pdpn+ Pdgfra+`; arterial EC are `Pdpn− Cdh5+ Pecam1+`[r1]. `Pdpn` is also the easiest way to see, in IF, that the fibroblast sleeve lies outside the endothelium.
- **vs [[smooth_muscle_cell]]**: `Tagln(SM22)+ Acta2+ Pdpn−` tunica media, lying **outside** the endothelium and **inside** the fibroblast layer; SMC lack `Cdh5/Pecam1`[r1].
- **vs [[osteo_car_cell_arteriolar_cxcl12_alpl]]**: Osteo-CAR are perivascular mesenchyme covering arterioles and are also `Alpl+`, but are `Cxcl12`-high/reticular and `Pecam1−`[r1]. **`Alpl+` alone does not distinguish them.**
- **vs [[endothelial_cell]] (lineage anchor)**: retains the core endothelial gate (`CDH5/PECAM1`)[r1]; this page is the bone-marrow arteriolar specialization.

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schimmelpfennig, M., Hernández-Malmierca, P., Nombela-Arrieta, C., Steinmetz, L. M., Trumpp, A., & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3
- [r2] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Do not read arterial EC as the `Cxcl12`/`Kitl` source.** The summed cytokine pool is enriched in the arteriolar niche, but the contributing cells there are the arteriolar wall mesenchyme (Osteo-CAR) rather than the endothelium[r1]. Tikhonova et al. do detect `Cxcl12`/`Kitl` in arterial EC (V1) but still rank the perivascular/sinusoidal compartment as the dominant source[r2] — the two studies differ in *degree*, not direction (logged in `contradictions.md`).
- **Alias merge**: the Tikhonova **V1 arterial EC** cluster maps to this page; keep both labels (`V1 arterial EC`, `Ly6a-hi arterial EC`) searchable — do **not** create a separate V1 page.
- **Derived-batch provenance**: Tikhonova 2019 = 17,374 cells (9,622 steady-state + 7,752 post-5-FU), 11 steady-state clusters, VEcad-Cre/Lepr-Cre/Col2.3-Cre × Rosa26-LSL-tdTomato, CD45⁻ Ter119⁻ tdTomato⁺ sort, 10x Genomics scRNA-seq, Seurat CCA + MAST DE[r2] — context page [[tikhonova2019_bone_marrow_microenvironment_scrna]].
- **Assay context**: 7,497 cells, 32 clusters, median 1,999 genes/cell; spatial assignment by CIBERSORT deconvolution of LCM-seq profiles ([[cibersort_deconvolution_of_lcmseq_niches]]) plus immunofluorescence. Cluster **frequency is not quantitative** because two dissociation routes (including bone crushing) differ in yield[r1] — see [[lcm_seq_laser_capture_microdissection_rnaseq]].
- **Related pages**: [[bone_marrow_niche_four_compartment_spatial_map]], [[rna_magnet_niche_attraction_prediction]], [[vascular_vs_nonvascular_niche_cytokine_output]].