---
id: skin_t_cell_clonality_shared_lesional_nonlesional
type: feature
feature_kind: program
title: Lesional–Non-Lesional Shared T-Cell Clonotypes (p<0.01; Tc IL13/IL22 and Tc17/Th17 highest clonality, lowest diversity)
aliases: [skin T-cell clonality, lesional non-lesional clonotype sharing, Tc17 clonal expansion, Tc IL13/IL22 clonality]
modalities: [rna, repertoire]
key_cells: [skin_cd8_tc_il13_il22_atopic_dermatitis, skin_cd8_tc17_th17_psoriasis_epidermal]
---

# Lesional–Non-Lesional Shared T-Cell Clonotypes

> scRNA-seq **TCR clonotyping** in paired lesional / non-lesional skin shows **shared clonotypes between lesional and non-lesional tissue within donors (p<0.01)**, and identifies the two disease-skewed CD8+ states — **Tc IL13/IL22** and **Tc17/Th17** — as the **most clonal, least diverse** populations (p<0.05)[r1].

## Composition / Mapping

- **Sharing result**: T-cell clones are **shared between lesional and non-lesional skin of the same donor** (p<0.01) → the non-lesional compartment is not clonally naive; it already contains disease-associated clones[r1]
- **Highest clonality / lowest diversity states** (p<0.05):
  - **Tc IL13/IL22** — `IL13+ IL22+ IFNG+ AREG+ RGS1+ NR4A1/2+ ID2+ PRDM1+ MAP3K8+ DUSP2+`, dominant in **dermis** of lesional AD ([[skin_cd8_tc_il13_il22_atopic_dermatitis]])[r1]
  - **Tc17/Th17** — `IL17A+ IL17F+ IFNG+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+`, dominant in **epidermis** of lesional psoriasis (p<0.001) ([[skin_cd8_tc17_th17_psoriasis_epidermal]])[r1]
- **Clonal (lesional) T-cell transcriptional correlate**: clonally expanded lesional T cells upregulate
  - **co-stimulation**: `CD63`, `TNFRSF18`, `JAML`[r1]
  - **TCR signalling**: `EVL`, `LAT`, `LCK`, `JAK1`[r1]
- **Method**: TCR clonotyping from scRNA-seq (paired with the 10x 3' gene-expression libraries), comparing clonotype presence across paired lesional / non-lesional samples within donors[r1]

## Cross-modal Behavior

- **Readout is clonotype-level, not cluster-level**: clonality/diversity metrics are per state; they are computed on TCR sequence, not on the transcriptome[r1]
- **No surface-protein validation** reported for the clonal-states ↔ co-stimulation link (`CD63`/`TNFRSF18`/`JAML` are RNA-level)[r1]
- **Contrast with the myeloid/endothelial arm**: the clonality claim concerns adaptive T compartments; the developmental co-option thesis concerns Mac2/VE3 ([[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]])[r1]

## Specificity & Pitfalls

- **Shared clones ≠ identical clonal abundance**: lesional and non-lesional sharing is a **presence** claim within a donor; clonotype frequency differs and is not the tested statistic[r1]
- **p<0.01 / p<0.05 are as reported** — the underlying n of paired donors is small enough that clonotype-sharing tests should be read as supportive, not as a population-level effect size[r1]
- **Highest clonality / lowest diversity is relative**: Tc IL13/IL22 and Tc17/Th17 are the top of this atlas's distribution, not "oligoclonal" in an absolute sense[r1]
- **TCR capture is incomplete** — `10x 3'` TCR enrichment misses a fraction of clones, so diversity is systematically **overestimated** (see [[scrna_10x_3p]])[r1]
- **Do not infer recruitment direction from clonality**: shared clones between lesional and non-lesional tissue cannot distinguish expansion-in-situ from trafficking between the two sites[r1]
- **Skin-type specificity**: lesional prominence of Tc IL13/IL22 in **AD dermis** and Tc17/Th17 in **psoriasis epidermis** means a single "clonal T cell" signature should not be pooled across diseases[r1]

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Registered context: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- Related disease-state pages: [[skin_cd8_tc_il13_il22_atopic_dermatitis]], [[skin_cd8_tc17_th17_psoriasis_epidermal]]; adjacent innate compartment: [[skin_ilc_innate_lymphoid_skin_fetal_to_adult]].
- Epithelial/immune interaction arm of the same atlas: [[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]].