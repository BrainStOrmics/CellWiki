---
id: utricle_supporting_cell
type: cell_identity
granularity: cell_type
title: Utricle Supporting Cell (U.S1 General, U.S2 Striolar, U.S3 Differentiating; SOX2+)
aliases:
- U.S1
- U.S2
- U.S3
- Utricle SC
- Vestibular supporting cell
- General supporting cell
- Striolar supporting cell
- Differentiating supporting cell
- utricular_supporting_cell_esc_ssc
- Utricular Supporting Cell (ESC Tectb+ Cyp26b1+ / SSC Isl1+; Bmp6-Extrastriolar)
- ESC
- SSC
- extrastriolar supporting cell
- utricle supporting cell (ESC/SSC)
- Tectb+ SC
- Isl1+ SC
cl_id: CL:0002169
parent: epithelial_cell
confused_with:
- basilar_papilla_supporting_cell
- nascent_regenerated_hair_cell_type2_like
- utricular_roof_epithelial_cell
- utricular_type_ii_hair_cell_sox2
core_signature:
  rna:
    pos:
    - SOX2
    - Tectb
    - Cyp26b1
    - Isl1
    - Bmp6
    - Dync1i1
    - Luzp2
    neg:
    - MYO7A
---

# Utricle Supporting Cell

> **SOX2+** non-sensory cell of the chicken utricular epithelium; resolves into three CellTrails states that subserve vestibular hair-cell turnover and share a common hair-cell/supporting-cell progenitor lineage.

## Contexts

### Gallus gallus · Utricle (normal)
- **RNA** (`Smart-seq2`): +SOX2[r1]; all utricle supporting cells fall in **cluster 3**[r1]
- **RNA** (`CellTrails` states): **U.S1 = general** supporting cell, **U.S2 = striolar** supporting cell, **U.S3 = differentiating** supporting cell[r1]
- **Differential enrichment**: only **55 genes enriched relative to basilar-papilla supporting cells** (versus 186 in the reverse direction), yet **striolar-versus-general heterogeneity in the utricle exceeds that seen in the basilar papilla**[r1]
- **Immunostaining**: SOX2 protein-positive; VIM and F-actin/DAPI used to resolve the epithelial mosaic[r1]

### Gallus gallus · Utricle (homeostatic turnover)
- **RNA** (`Smart-seq2`): the **differentiating state U.S3** transiently shares transcriptional features with nascent hair cells, and nascent utricle hair cells ([[nascent_regenerated_hair_cell_type2_like]], state U.S6) collapse with regenerating basilar-papilla hair cells into a single shared cluster[r1]

### Gallus gallus · Utricle (sisomicin ablation / 3 wk PST)
- **Phenotype**: supporting cells are the regenerative reservoir; regenerated hair cells reappear as TMEM255B+ / CALB2+ by 3 weeks, with extrastriolar regenerates carrying the CABP1+ type-II profile and striolar regenerates remaining SOX2-positive (no type I recovery)[r1]

<!-- merged from utricular_supporting_cell_esc_ssc -->
### Mus musculus · Utricle (normal, 3 / 12 / 24 mo; male C57BL/6J)
- **RNA** (`10x 3' v3.1 snRNA-seq`, 14,398 utricular nuclei, Leiden res 0.5; see [[mouse_inner_ear_aging_snrna_xia2025]]):
  - **ESC**: +Tectb[r2], +Cyp26b1[r2], +Olfr1511[r2], +Dync1i1[r2], +Luzp2[r2]
  - **SSC**: +Isl1[r2], +Dync1i1[r2], +Luzp2[r2], +Tectb[r2] — i.e. `Tectb`, `Dync1i1` and `Luzp2` are **shared across both** SC zones, and only `Isl1` (SSC) vs `Cyp26b1`/`Olfr1511` (ESC) discriminate[r2]
- **Protein / in-situ** (`immunofluorescence` + RNAscope): **ISL1 protein** concentrates in the **striola**, confirming the SSC assignment spatially[r2]; **`Bmp6` mRNA is restricted to the extrastriolar region**, matching the ESC pool[r2]
- **Hair-cell exclusion**: SCs are `Myo7a⁺`-negative by tissue imaging and lack the pan-HC transcript gate of the utricular hair-cell subtypes (e.g. [[utricular_type_ii_hair_cell_cdk15]], [[utricular_type_i_hair_cell_agbl1]])[r2]; note that `Bmp6` is also expressed by the type II HC1 [[utricular_type_ii_hair_cell_sox2]], so `Bmp6⁺` alone is not an SC gate[r2]
- **SOX2 caveat**: `Sox2` is **not** a clean SC-vs-HC separator in the mouse utricle here — the type II HC1 subtype carries `Sox2` as a discriminator[r2]. The avian utricle shows the same trap ([[utricle_supporting_cell]])[r2]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **Aging DEG burden**: **ESC is among the utricle's largest aging-DEG populations**, alongside the hair-cell subtypes, UF1 and [[utricular_roof_epithelial_cell]] (REC1)[r2]
- **Heterogeneity**: at 24 mo, transcriptional variance increases in **most** utricular populations, with the most pronounced cases being the striolar type I HC [[utricular_type_i_hair_cell_kcnj16]] and the type II HC1 [[utricular_type_ii_hair_cell_sox2]] — the SC pools are not called out as heterogeneity extremes[r2]
- **Organ-shared aging genes** (cochlea ∩ utricle, not SC-restricted): up at 12 mo *Ptgds, Apoe, Atp1a2, Otos, Apod, Rplp1, Hsp90aa1, Hsp90ab1, Rpl13, Tcf25, Tpt1*; down at 24 mo *Gpc6, Cdh18, Lsamp, Msi2, Rora, Grip1, Foxp1, Syn3, Ptprt, Txnip*[r2]
- **Inflammaging neighbourhood**: the shared up-gene set across ≥3 cell types (`Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa`) is reported cell-type-resolved in the study; the SC contribution is not separately quantified — attribution of the cytokine source goes to [[inner_ear_macrophage_iba1]][r2] (see [[inner_ear_inflammaging_shared_signature]])

## Distinguishing

- **vs [[basilar_papilla_supporting_cell]]**: same lineage and `SOX2+` gate, but utricle SC show position-dependent (striolar vs general) substructure and far fewer organ-enriched transcripts (55 vs 186)[r1].
- **vs [[nascent_regenerated_hair_cell_type2_like]]**: the **U.S3 differentiating** state is the confusable partner — it transiently shares features with nascent hair cells. Nascent hair cells have exited the SC program (`+TMEM255B`, `+MYO7A`, vestibular module `NREP`/`CALB2`/`SYN3`/`CRABP1`), whereas U.S3 remains `SOX2+` without a committed hair-cell marker set[r1].
- **vs [[utricle_hair_cell_type2_extrastriolar]] / [[utricle_hair_cell_type2_striolar]]**: these are `+TMEM255B`, `+CABP1`/`+MYO1H` and `+MYO7A` by immunostaining; supporting cells are not[r1].

<!-- merged from utricular_supporting_cell_esc_ssc -->
- **vs [[utricle_supporting_cell]] (avian)**: same compartment and `SOX2⁺` logic in the bird, but the chicken page uses CellTrails states U.S1/U.S2/U.S3 from **Smart-seq2**; the mouse page uses `Tectb`/`Cyp26b1` vs `Isl1`. There is **no one-to-one mapping** between U.S1/U.S2/U.S3 and ESC/SSC, so do not merge the labels[r2]
- **vs [[utricular_roof_epithelial_cell]]**: roof RECs are `Sox2⁻ Tectb⁻`; SCs are `Tectb⁺`. REC3 carries `Bmp6`, but in the roof rather than the sensory extrastriola[r2]
- **vs [[utricular_type_ii_hair_cell_sox2]]**: `Bmp6⁺ Sox2⁺` is **also** this type II HC1 gate — separate by the pan-HC markers (`Myo7a` by IF; `Ptprq`/`Otof`/`Tmc1` in the cochlear HC set) and by hair-bundle morphology[r2]
- **vs [[utricular_type_i_hair_cell_kcnj16]] / [[utricular_type_ii_hair_cell_cdk15]]**: striolar HCs sit directly above SSC in the striola; `Isl1⁺` cells that are also `Myo7a⁺` should be treated as doublets or ambient contamination[r2]
- **vs cochlear supporting cells** ([[cochlear_pillar_deiters_cell]], [[cochlear_hensen_phalangeal_sulcus_cell]]): `Bmp6` is the **pan-nonsensory marker in the cochlea** (every nonsensory EC except pillar cells) but in the utricle it is **regional** (extrastriolar) — the polarity of the same gene differs by organ[r2]

## Annotation Pitfalls

- **`Isl1` requires protein-level confirmation**: the SSC claim rests on **ISL1 immunofluorescence** concentrating in the striola; snRNA-seq `Isl1` counts are low and dropout-prone. Treat the IF as the primary evidence and the transcript as a soft corroborator[r2]
- **`Bmp6` is a spatial, not a lineage, marker in the utricle**: it is not a pan-SC gate. In the cochlea `Bmp6` is the pan-nonsensory epithelial marker (absent in MYO7A⁺ hair cells, absent in pillar cells); applying that cochlear rule to the utricle will mis-assign type II HC1 cells as SCs[r2]
- **`Tectb` / `Dync1i1` / `Luzp2` are shared between ESC and SSC** — none of the three can be used to separate the two zones; zone calls need `Isl1` (SSC) vs `Cyp26b1`/`Olfr1511` (ESC)[r2]
- **`Sox2` is a hair-cell/SC cross-marker here** (type II HC1 = `Sox2⁺`), unlike the chicken striolar type I `SOX2⁻` logic[r2]
- **Organ-of-origin must be fixed before marker use**: `Rspo2`/`Slc26a4`/`Bmp6` have opposite or domain-restricted meanings in the cochlea and utricle[r2]
- **C57BL/6J *Cdh23*^753A**: these mice carry the ARHL hypomorphic allele; aging conclusions (including the ESC aging-DEG prominence) are strain-flavoured[r2]
- **snRNA-seq, not scRNA-seq**: nuclear capture under-represents cytosolic transcript; see [[snrna_seq]] for the `snRNA diff` caveat[r2]

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. | year: 2025 | if: 4.6 | weight: 4.1
- [r2] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7
- [r3] https://www.ebi.ac.uk/ols4/ontologies/cl | year: na | if: na | weight: 20

## Notes

- **Stated limitation**: the supporting-cell comparison is shallow (small cell numbers, few discriminating genes); treat the U.S1/U.S2/U.S3 split as the informative signal and the 55-vs-186 gene counts as directional[r1].
- **Regenerative biology**: vestibular hair-cell replacement here is homeostatic turnover, not injury-driven; utricle SC do not show the frank blastema-like response seen in the ablated basilar papilla[r1].

<!-- merged from utricular_supporting_cell_esc_ssc -->
- Canonical Cell Ontology anchor: `CL:0002169` (supporting cell of the inner ear / nonsensory epithelium of the organ of Corti), `parent: epithelial_cell`; the utricular ESC/SSC pair is the vestibular instance[r3].
- **Context**: [[mouse_inner_ear_aging_snrna_xia2025]] · **Assays**: [[snrna_seq]] · **Feature**: [[inner_ear_hair_cell_aging_gene_modules]].
- **Neighbours**: [[utricular_roof_epithelial_cell]] · [[utricular_type_ii_hair_cell_sox2]] · [[utricular_type_i_hair_cell_kcnj16]] · [[utricular_type_ii_hair_cell_cdk15]] · [[utricular_type_i_hair_cell_agbl1]].
- **Scope caveat**: utricle only — the cristae, saccule and lagena were not profiled (the cluster formerly called "REC4" was re-assigned to the saccular domain on `Frem2`/`Slc26a7` co-localization)[r2]; fibroblasts were not profiled either.
- **Open question**: whether ESC or SSC serves as the vestibular hair-cell precursor in the adult mouse is not addressed here; the avian literature ([[utricle_supporting_cell]]) treats SCs as the regenerative reservoir[r2].
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `utricular_supporting_cell_esc_ssc` (`Utricular Supporting Cell (ESC Tectb+ Cyp26b1+ / SSC Isl1+; Bmp6-Extrastriolar)`) into `utricle_supporting_cell` with lossless `[rN]` preservation.
