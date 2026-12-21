---
id: peripheral_blood_ifng_signature_baseline
type: feature
feature_kind: program
title: Peripheral Blood IFNG Signaling Signature (PBL/PBMC, CR vs non-CR Biomarker)
aliases:
  - PBL IFNG signature
  - blood IFNgamma signaling score
  - PBMC IFNG signaling signature
  - peripheral IFNG response signature
modalities: [rna]
key_cells: [cd8_t_tem_ifng, cd8_t_temra_cx3cr1, cd8_t_tm_gpr183, cd8_nk_like_tyrobp]
---

# Peripheral Blood IFNG Signaling Signature (PBL/PBMC, CR vs non-CR Biomarker)

> Systemic transcriptional readout of IFNγ pathway activity in **peripheral blood immune cells** after TNT; rises in CR more than in non-CR and is **ROC-discriminative for complete response** — a candidate blood-based biomarker for TNT response.

## Composition / Mapping

- **Measured on**: peripheral blood immune cells (`PBL`), from the 44 blood samples of the cohort[r1]
- **Pathway definition**: `REACTOME_INTERFERON_GAMMA_SIGNALING` (the same gene set used for the tumor endothelial IFN-signaling score in [[ifng_endothelial_feedforward_antigen_presentation]])[r1]
- **Cell carriers**: blood partners of [[cd8_t_tem_ifng]] — [[cd8_t_temra_cx3cr1]], [[cd8_t_tm_gpr183]], [[cd8_nk_like_tyrobp]]; IFNG signaling is scored across PBL immune cells rather than on one cluster[r1]
- **Tumor counterpart**: tumor IFNγ pathway activity peaks in TNT-treated CR (mIF: IFNγ⁺CD8⁺ density ↑ post-TNT and in CR)[r1]

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA-seq`, PBL): IFNG signaling ↑ in PBL immune cells post-TNT — **especially CR vs pre**[r1]
- **Bulk validation** (in-house **PBMC bulk RNA-seq**): the PBL IFNG signature direction is confirmed at the bulk level[r1]
- **Discrimination**: **ROC** shows the PBL IFNG signature separates **CR from non-CR**[r1]
- **Compartment companion changes**: DCs ↑ in PBL post-treatment (esp. TNT); blood monocytes ↑ post-TNT; tumor↔PBMC shared clone number/size ↑ post-TNT with the highest fraction of **new** IFNG⁺CD8⁺Tem-related clones post-TNT[r1]
- **Arm specificity**: this is a **post-TNT** dynamic; nCT/nRT arms do not show the same PBL IFNG surge[r1]

## Specificity & Pitfalls

- **A post-treatment readout, not a baseline predictor**: the signature rises **after** TNT and best separates CR vs pre — it is not validated for pre-treatment patient stratification (contrast [[circulating_cd8_mhc2_predictive_signature]], which is baseline-applied)[r1,r2].
- **Small CR/non-CR post-TNT groups**: ROC performance is estimated on a very small responder set; no independent prospective validation cohort is reported[r1].
- **Bulk ≠ cell-resolved**: the PBMC bulk RNA-seq confirmation shows the direction but cannot attribute the signal to a cell type[r1].
- **`IFNG` itself is a dropout-prone, low-count transcript** in 10x 5′ scRNA-seq — the signature is pathway-level by design, so scores should be computed as gene-set activity, not from per-cell `IFNG` counts[r1].
- **Confounded by systemic inflammation**: post-TNT peripheral IFNγ signaling may reflect combined RT + chemotherapy and delayed radiation effects, not a tumor-specific immune response[r1].
- **Reuse of the endothelial gene set is intentional** — do not treat the PBL score and the tumor EC IFN-signaling score as independent validations of one another; they share a definition and partly a biological driver[r1].
- **Different cohort, different signature**: the CRC anti-PD-1 cohort's blood predictor ([[circulating_cd8_mhc2_predictive_signature]]) is a 4-gene MHC-II score on circulating CD8⁺ T cells at baseline, not an IFNγ signaling module[r1,r2].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Cohort: [[larc_total_neoadjuvant_therapy_gao2025]]. Tumor-side mechanism: [[ifng_endothelial_feedforward_antigen_presentation]].
- **Why it is plausible as a blood biomarker**: the tumor effector cell ([[cd8_t_tem_ifng]]) is **recruited from blood** TCR-sharing partners post-TNT, so the peripheral IFNγ signal and the tumor effector pool are coupled by the same recruitment event[r1].
- Practically complementary to the tissue ratio [[cd8_treg_ratio_tnt_response_axis]]: the latter needs post-treatment tumor tissue, this one needs only a blood draw[r1].