---
id: cd8_treg_ratio_tnt_response_axis
type: feature
feature_kind: program
title: CD8+/Treg Ratio (CD8/CD4-Treg-TNFRSF9) as TNT Response Axis
aliases:
  - CD8/Treg ratio
  - CD8/CD4-Treg-TNFRSF9 ratio
  - CD8-to-Treg ratio TNT
  - effector-to-Treg balance
modalities: [rna, spatial]
key_cells: [cd8_t_tem_ifng, cd4_treg_tnfrsf9, cd4_treg_klrb1]
---

# CD8+/Treg Ratio (CD8/CD4-Treg-TNFRSF9) as TNT Response Axis

> A composition-level ratio that **falls after nRT but rises after TNT**, proposed as the immunological basis for TNT's response advantage over nRT and nCT in LARC — the denominator being the activated **4-1BB⁺ (TNFRSF9⁺)** Treg state.

## Composition / Mapping

- **Numerator**: tumor CD8⁺ T cells — in this cohort the post-TNT gain is carried by [[cd8_t_tem_ifng]][r1]
- **Denominator**: CD4⁺ Tregs, and specifically the **activated `CD4-Treg-TNFRSF9` (4-1BB⁺)** state — the ratio `CD8 / CD4-Treg-TNFRSF9` is the reported readout[r1]
- **Two dominant Treg clusters** in LARC tumors: [[cd4_treg_tnfrsf9]] (4-1BB⁺, **worse prognosis**) and [[cd4_treg_klrb1]]; both expand their dominant TCR clonotypes **post-nRT**, and both decrease **post-nCT** and **post-TNT**[r1]
- **Direction logic**: Treg frequency ↑ post-nRT; ↓ in paired pre/post TNT samples, **driven by the TNFRSF9⁺ subset** → the ratio inverts its direction between the two radiotherapy-containing arms[r1]

## Cross-modal Behavior

- **RNA** (`10x 5' scRNA + scTCR-seq`, paired): ratio **↓ post-nRT**; ratio **↑ post-TNT** (paired **n=4**)[r1]
- **Cell abundance** (compartment level): CD8⁺ T proportion **↓ post-nRT**, **stable post-TNT**; CD4⁺ T total largely unchanged post-nRT → the ratio movement is driven mainly by the Treg denominator and by CD8⁺ T loss/recovery[r1]
- **Clonal**: Treg dominant-clone expansion ↑ post-nRT and ↓ post-nCT/post-TNT — consistent with the abundance direction; CD8⁺ T tumor↔blood clone sharing ↓ post-nRT and ↑ post-TNT[r1]
- **Spatial / histology**: verified in the same cohort by mIF (CD8 / CD31 / ACKR1 / IFNG / CD69 panels) and by Visium/Stereo-seq colocalization — no dedicated Treg protein panel was reported[r1]
- **Survival linkage**: the `TNFRSF9⁺` Treg pole is the 4-1BB⁺ state associated with **worse prognosis**; the CD8 side loads the effector module [[tme_program_effector_module_cm2]], high CM2 associated with better CRC survival (TCGA)[r1]

## Specificity & Pitfalls

- **Paired n=4 for the TNT ratio**: the direction is internally consistent (CD8 stable, TNFRSF9⁺ Treg down) but the paired test is very small — treat as hypothesis-generating[r1].
- **Ratio ≠ mechanism**: no experiment shows the ratio is causal; it is a composition summary that co-varies with response[r1].
- **Denominator choice matters**: using `CD4-Treg` total vs `CD4-Treg-TNFRSF9` gives different magnitudes, and the `KLRB1⁺` Treg state behaves differently (resting/normal-tissue-like) — always state which Treg subset is in the denominator[r1].
- **Arm contrast is the point**: the same ratio moves in **opposite directions** post-nRT and post-TNT, so a single-arm post-treatment measurement cannot be interpreted without the arm label[r1].
- **Proliferation is suppressed post-treatment** in all cell types → the ratio rise post-TNT reflects Treg loss plus CD8⁺ T recruitment, not differential local expansion[r1].
- **Not a baseline predictor**: this is a post-treatment dynamic readout; the baseline blood biomarker in this cohort is [[peripheral_blood_ifng_signature_baseline]][r1].
- **Cross-cohort transfer is unvalidated**: the ICB-setting CRC cohort [[crc_neoadjuvant_pd1_blockade]] defines a different (Texp/Tex) response axis; do not interchange the two[r1,r2].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Cohort design (nCT / nRT / TNT arms, response strata): [[larc_total_neoadjuvant_therapy_gao2025]].
- Mechanistic companion: [[ifng_endothelial_feedforward_antigen_presentation]] — the loop that supplies the CD8⁺ (IFNG⁺) numerator; module context: [[tme_program_effector_module_cm2]][r1].
- **Clinical interpretation**: TNT adds 6–8 cycles of FOLFOXIRI after short-course RT, and the ratio benefit is arm-specific — supporting TNT over nRT/nCT rather than "more radiotherapy"[r1].