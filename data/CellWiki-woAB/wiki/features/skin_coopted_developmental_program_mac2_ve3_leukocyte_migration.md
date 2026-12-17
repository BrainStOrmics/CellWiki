---
id: skin_coopted_developmental_program_mac2_ve3_leukocyte_migration
type: feature
feature_kind: program
title: Co-Opted Developmental Gene Modules — Mac2↔Fetal Macrophage (91 genes) and VE3↔Fetal VE (112 genes) — Stress / Chemotaxis / Angiogenesis / Leukocyte Adhesion
aliases: [co-opted developmental program, developmental program re-activation, Mac2 fetal module, VE3 fetal module, 91-gene macrophage module, 112-gene endothelial module]
modalities: [rna, spatial, protein]
key_cells: [skin_macrophage_f13a1_nr4a1_mac2_lesional, skin_fetal_macrophage_dominant_first_trimester, endothelial_ackr1_hev_like, skin_fetal_ve_developmental_endothelium]
---

# Co-Opted Developmental Gene Modules (Mac2 ↔ Fetal Macrophage, VE3 ↔ Fetal VE)

> Reynolds 2021 central thesis: two adult inflammatory skin states — **Mac2** (`F13A1+ NR4A1/2+ KLF4+`) and **VE3** (`SNCG+ ACKR1-hi IL6+ IL33+ SELE+ ICAM1+`) — transcriptionally **re-express first-trimester fetal programs**. Conserved modules: **91 genes** (Mac2 ↔ fetal macrophage) and **112 genes** (VE3 ↔ fetal vascular endothelium), both loading on **stress, chemotaxis, angiogenesis and leukocyte adhesion**[r1].

## Composition / Mapping

### Pair 1 — Mac2 ↔ first-trimester fetal macrophage (91 conserved genes)
- **Stress / heat-shock**: `HSPA1A`, `HSPA1B`, `DNAJB1`, `JUN`, `FOSB`[r1]
- **Chemotaxis**: `CCL3`, `CCL4`[r1]
- **Angiogenic / angiopoietin-linked**: `EGR1`, `PTGS2`, `SOCS3`, `IL6`[r1]

### Pair 2 — VE3 ↔ first-trimester fetal vascular endothelium (112 conserved genes)
- Same GO themes as Pair 1: regulation of angiogenesis, leukocyte chemotaxis, TGF-β signalling, leukocyte adhesion, T-cell activation, IL-8 response[r1]

### Enriched GO terms (both pairs)
- regulation of **angiogenesis**; **leukocyte chemotaxis**; **TGF-β signalling**; **leukocyte adhesion**; **T-cell activation**; **IL-8 response**[r1]

### Conservation statistics
- Conserved-gene modules derived from cross-dataset differential expression (`FindConservedMarkers`, negative-binomial, p<0.05) after integrating adult and fetal skin datasets (Seurat `TransferAnchors`)[r1]
- **Mac2 and VE3 are the only skin cell states significantly enriched** for these leukocyte-migration programs across the 34-state atlas[r1]

## Cross-modal Behavior

- **RNA (`10x Genomics 3' scRNA` + `Smart-seq2`)**: module scores computed per cell state; Mac2 and VE3 carry the module at cluster level[r1]
- **Spatial / in situ (`IHC`, whole-mount IF)**: `F13A` (Mac2) and `ACKR1`/`CD31` (VE3) protein signals confirmed, and the two show **close apposition** in AD and psoriasis lesional tissue[r1]
- **Deconvolution (`AutoGeneS` on bulk RNA-seq, GSE121212)**: module-bearing states tracked in independent bulk cohorts[r1]
- **Functional coupling**: the module is not a marker list only — CellPhoneDB predicts enhanced **VE3–Mac2–lymphocyte** interactions via `ACKR1` (VE3) ↔ `CXCL8`/IL-8 (Mac2), i.e. a paracrine lymphocyte-recruitment axis (see [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]])[r1]

## Specificity & Pitfalls

- **NOT a dissociation artifact**: although the module contains classic immediate-early/stress genes (`HSPA1A/B`, `DNAJB1`, `JUN`, `FOSB`) that overlap [[dissociation_stress_signature]], the authors re-ran the analysis **after removing a dissociation-stress gene module** and the conclusions were retained[r1]. The module's disease and fetal specificity is therefore argued to be biological, not technical.
- **Fetal comparison window is narrow (7–10 PCW)**: the "developmental" reference is first-trimester only; concordance is to that window, not to any later fetal stage[r1]
- **"Co-opted" is a transcriptional-similarity claim**: the support is module-level congruence + in situ apposition + disease-expansion + drug-response tracking. No lineage tracing or functional perturbation demonstrates re-use of the same cells or the same regulatory elements[r1]
- **Do not read the module as a single marker**: 91/112 genes span stress, chemotaxis, angiogenesis and adhesion; scoring must state which theme is being used[r1]
- **Not generalizable across all skin states**: explicitly, only Mac2 and VE3 (of 34 states) are significantly enriched, so a "developmental program score" from these gene sets should not be transferred to keratinocytes, T cells, or fibroblasts without re-derivation[r1]
- **Cell-type specificity is program-level, not absolute**: `IL6`, `CCL3/4` and `HSP` genes are inducible in many lineages; only the *co-enrichment of the whole module* distinguishes Mac2/VE3[r1]

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- The atlas-scale dual-platform design (528,253 cells, n=19; fetal comparator 7–10 PCW) is registered in [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]; the myeloid Smart-seq2 gate used to resolve Mac2 is in [[skin_facs_epidermis_dermis_contiguous_gate_sort]].
- Downstream of this program: [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]] (the predicted + validated ligand–receptor consequence) and [[skin_disease_resolution_mac2_ve3_methotrexate_tracking]] (the clinical-activity coupling).
- Caveat shared with the whole atlas: interfollicular mammoplasty skin sampled to the top reticular dermis only (see [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]).