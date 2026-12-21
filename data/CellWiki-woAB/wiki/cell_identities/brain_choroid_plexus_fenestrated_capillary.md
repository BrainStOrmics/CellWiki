---
id: brain_choroid_plexus_fenestrated_capillary
type: cell_identity
granularity: cell_state
title: Choroid Plexus Fenestrated Capillary EC (brain subcluster B9; 1.4%; Plvap+ Esm1+ Plpp1/3+ Cd24a+ Nrp1+; BBB-exempt)
aliases:
  - Choroid plexus EC
  - B9 choroid plexus capillary
  - Plvap+ Esm1+ brain EC
  - fenestrated brain capillary (choroid plexus)
  - BBB-exempt brain endothelial cell
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - brain_endothelial_adult_mouse_pglyrp1_foxq1
  - endothelial_esm1_tumor_angiogenic
  - endothelial_angiogenic_tip_apln_col4a2_cross_tissue
  - tabula_muris_brain_endothelial_heterogeneous
  - ependymal_cell
core_signature:
  rna:
    pos: [Plvap, Esm1, Plpp1, Plpp3, Cd24a, Nrp1, Pecam1, Cdh5]
    neg: [Mfsd2a, Prox1, Lyve1, Ptprc]
  protein:
    pos: [ESM1, CD105, CD31]
---

# Choroid Plexus Fenestrated Capillary EC (brain subcluster B9; 1.4%)

> A **novel specialized brain endothelial phenotype** resolved by the adult mouse cross-tissue EC atlas: brain subcluster **B9**, **1.4%** of brain ECs, `+Plvap +Esm1 +Plpp1 +Plpp3 +Cd24a +Nrp1`[r1]. It carries a **fenestrated / vascular-leak program** and is therefore **BBB-exempt** — the single explicit exception to the brain's blood–brain-barrier identity, and the reason the atlas's brain compartment cannot be annotated as a uniform barrier endothelium[r1]. **ESM1 protein was validated** by double immunostaining (`CD105`/`CD31` + ESM1)[r1].

## Contexts

### Mus musculus · Brain / Choroid plexus (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single tube, 5 healthy adult mice pooled across 11 tissues; 39,182 sequenced / 32,567 ECs at 83% on `Pecam1`+`Cdh5`; 86,766 reads/cell, 1,308 genes/cell; Seurat res = 1, k = 10; limma DE; rank-product markers): +Plvap[r1], +Esm1[r1], +Plpp1[r1], +Plpp3[r1], +Cd24a[r1], +Nrp1[r1]; pan-endothelial backbone `+Pecam1`/`+Cdh5`[r1]
- **Cluster**: brain subcluster **B9**; **1.4%** of brain ECs[r1]
- **Program**: **fenestrated / vascular-leak** (`Plvap` = PLVAP/plasmalemma vesicle-associated protein, the canonical fenestral diaphragm protein; `Plpp1`/`Plpp3` phospholipid-phosphatase pair) plus a **pro-angiogenic** flavour (`Esm1`, `Nrp1`)[r1]
- **BBB-exempt**: the subcluster is the explicit **exception** to the brain blood–tissue-barrier program; `Mfsd2a` (brain BBB capillary marker) is not its identity[r1]
- **Protein** (double immunostaining, `CD105`/`CD31` + ESM1): **ESM1 protein confirmed** in CD105/CD31-positive endothelium — one of only four protein-level validations in the whole atlas (with AQP7, ISG15, MKI67)[r1]
- **Intra-tissue bed exception**: in the 1,180-metabolic-gene sub-analysis, brain shows bed-specific metabolic genes `Alpl` (arterial), `Glul` (capillary), `Car4` (vein/capillary/IFN-EC) — **with choroid plexus as the stated exception**[r1]
- **Position on the bed axis**: does **not** sit on the brain's artery→capillary→vein ladder (`Gkn3/Hey1` → `Mfsd2a/Rgcc` → `Slc38a5`) — see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1]
- **Anatomical rationale**: the choroid plexus is a **fenestrated, secretory** vascular bed (CSF production), i.e. the expected site of a BBB-exempt endothelium inside the CNS[r1]

## Distinguishing

- **vs [[brain_endothelial_adult_mouse_pglyrp1_foxq1]]**: the brain tissue container is a **BBB-intact, transmembrane-transport** endothelium (`Pglyrp1`-unique, `Foxq1` regulon, `Mfsd2a`+ capillary rung)[r1]; this page is the **BBB-exempt exception** (`Plvap+ Esm1+`). `Mfsd2a` vs `Plvap` is the cleanest separator; the choroid plexus page is the one that must NOT be forced into the barrier annotation
- **vs [[endothelial_esm1_tumor_angiogenic]]**: `ESM1` (endocan) is shared — both states are **ESM1+ tip/angiogenic-like** endothelium[r1,r2]. But that page is a **human vestibular-schwannoma tumor-specific** VEC subgroup driven by Schwann-cell VEGFA (`VWF/PECAM1/EGFL7/ESM1/KDR/FLT1/NRP1`)[r2], whereas this page is a **physiological, steady-state mouse** fenestrated CNS capillary with `Plvap`/`Cd24a` and no tumor context. **Shared ESM1 motif ≠ same state**; keep both pages
- **vs [[endothelial_angiogenic_tip_apln_col4a2_cross_tissue]]**: the angiogenic/tip-like pool in this atlas is `Apln+ Col4a2+ Trp53i11+` and is recovered from heart, muscle, kidney and testis — **not** brain[r1]. So `Esm1`/`Nrp1` here is a *fenestration* signature, not evidence of membership in the cross-tissue tip pool
- **vs [[endothelial_tip_cxcr4_angiogenic]]**: the pan-cancer tumor tip pole is `CXCR4/ACKR3/KDR/ESM1/COL4A1`, tumor-enriched and clinically adverse[r3]; this page is a normal, organ-resident fenestrated bed. Different species, disease frame and taxonomy
- **vs [[tabula_muris_brain_endothelial_heterogeneous]]**: Tabula Muris reports brain EC heterogeneity **without** a marker-level subtype taxonomy[r4]; this page is an explicit, marker-defined, protein-validated subtype
- **vs lymphatic EC ([[endothelial_lyve1_lymphatic]], `CL:0002138`)**: LECs were **sorted and pooled separately** in this atlas; this subcluster is blood-vascular (`+Pecam1/+Cdh5`, `-Prox1/-Lyve1/-Pdpn`)[r1]
- **vs [[ependymal_cell]]**: ependymal cells line the ventricles and are `Foxj1+` ciliated epithelium, `Pecam1`-negative; choroid plexus **epithelium** is a separate `Ttr`+/`Folr1`+ lineage — this page is the **capillary endothelium** of the choroid plexus, not its epithelium[r1]
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; `Plvap`/`Esm1`/`Plpp1`/`Plpp3`/`Cd24a`/`Nrp1` is the added state

## Annotation Pitfalls

- **Do NOT "fix" this cluster into a barrier capillary**: an annotation pipeline that enforces "brain EC = BBB" will discard B9 as a doublet/artifact. It is a genuine, protein-supported (ESM1) population. The atlas explicitly names choroid plexus as the exception[r1]
- **`Plvap` is not brain-specific**: PLVAP is a general fenestration/leak marker present in many fenestrated beds (kidney peritubular, endocrine, liver-adjacent sinusoids) and in **tumor endothelium**; `Plvap+` alone does not identify choroid plexus. Require the tissue context (`brain`) plus `Esm1`/`Plpp1`/`Plpp3`/`Cd24a`/`Nrp1` and a pan-endothelial backbone[r1]
- **`Cd24a` and `Nrp1` are not EC-exclusive**: `Cd24a` is high in epithelium and `Nrp1` in many endothelial and non-endothelial cells; both are supplementary, not gating[r2]
- **Only ESM1 is protein-validated; the rest are transcript-only**: the immunostain panel was `CD105`/`CD31` + ESM1. `Plvap`, `Plpp1`, `Plpp3`, `Cd24a`, `Nrp1` have **no protein or in-situ confirmation** in this study[r1]
- **The immunostain cannot resolve the subcluster**: `CD105`/`CD31` + ESM1 double staining validates that ESM1+ endothelium exists, but it does **not** prove that the ESM1+ cells are anatomically choroid plexus or that they are Plvap+. Spatial/in-situ co-localization of the full panel was not performed[r1]
- **1.4% frequency is a composition statistic under heavy dissociation bias**: choroid plexus endothelium is fragile and anatomically deep; the true fraction is not established. The atlas reports it without a recovery estimate[r1]
- **The choroid plexus is a specific anatomical structure, not a "brain region"**: do not average it into whole-brain EC proportions, and do not use it as a brain-wide exception rate[r1]
- **"BBB-exempt" is an inference from the fenestration program, not a permeability measurement**: no tracer/leakage assay was done. The claim rests on `Plvap` (fenestral diaphragm) + `Esm1` expression and prior choroid-plexus physiology
- **Naming**: B9 is a single-paper subcluster ID; anchor cross-dataset comparisons on the marker set, not the number[r1]
- **LEC under-profiling / pooled sorting**: a `Prox1+` lymphatic vessel accompanies the choroid plexus in vivo, but LECs were **pooled separately** here — absence of lymphatic markers in this cluster is a design statement[r1]

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4
- [r3] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3
- [r4] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- `cell_state` child of [[endothelial_cell]]; `CL:0000115`.
- Context: [[kalucka2020_murine_endothelial_atlas]]; organizing principle: [[tissue_dominant_over_vascular_bed_ec_identity]].
- **Sits inside** the brain tissue container [[brain_endothelial_adult_mouse_pglyrp1_foxq1]] as its explicit **BBB-exempt exception**; **off-ladder** relative to [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]].
- **Shared ESM1 motif** with [[endothelial_esm1_tumor_angiogenic]] (human, tumor) and with tip-cell states ([[endothelial_tip_cxcr4_angiogenic]]) — cross-linked, **not merged**.
- **Related adult-mouse brain EC pages**: [[tabula_muris_brain_endothelial_heterogeneous]] (heterogeneity container), [[endothelial_tm4sf1_slc38a5_a_v_gradient]] (arteriovenous gradient), [[endothelial_interferon_antiviral_isg_state]] (IC 10 IFN state).
- **Open questions**: ① confirmation that `ESM1`-protein+ endothelium is spatially confined to choroid plexus in mouse (needs `Plvap`+`Esm1`+`Cd24a` multiplex in-situ); ② whether this fenestrated signature is shared with other CNS circumventricular organs (median eminence, OVLT, area postrema) — the atlas has no region metadata; ③ whether the `Esm1`/`Nrp1` component is a **physiological tip-like state** (i.e. active sprouting in adult choroid plexus) or a stable fenestration program.