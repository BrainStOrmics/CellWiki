---
id: psychrophilic_protease_dissociation_protocol
type: assay
title: Psychrophilic-Protease Tissue Dissociation Protocol
modality: multiome
aliases: [Cold-Active Protease Dissociation, Kidney Epithelial Dissociation, Modified Cold Protease]
---

# Psychrophilic-Protease Tissue Dissociation Protocol

> Modified cold-active protease dissociation protocol optimized for kidney epithelia to minimize enzymatic stress signatures by varying temperature and incubation time; reduces artifactual gene expression but introduces cell-type-specific recovery biases.

## Detection Biases

- **Epithelial Optimization**: Protocol tuned for tubular epithelium recovery; non-epithelial cells (stromal, vascular, immune) are poorly recovered relative to epithelial compartments [r1].
- **Male S3 PT Loss**: Male S3 proximal tubule cells suffer ~90% loss due to intrinsic ischemia/stress vulnerability that persists even under cold-protease conditions [r1]. See [[kidney_male_s3_ischemia_stress_vulnerability]].
- **Podocyte Underrepresentation**: Strong cell-cell junctions in glomeruli resist enzymatic dissociation; podocytes are severely depleted regardless of protocol [r1].
- **Stress Signature Reduction**: Successfully minimizes heat-shock and immediate-early gene induction compared to warm trypsin/collagenase protocols; however, residual stress genes may still be elevated in sensitive populations [r1].

## QC & Artifact Signals

- **Cell-Type Recovery Skew**: Epithelial-to-non-epithelial ratio is artificially inflated; absolute cell type proportions cannot be inferred without orthogonal quantification (e.g., histology, flow cytometry) [r1].
- **Sex-Biased Dropout**: Differential survival between male and female S3 PT creates artificial sex differences in cluster size and gene expression magnitude [r1].
- **Batch Effects**: Temperature and time variations between preparations can introduce batch-correlated shifts in stress gene expression and cell viability; strict standardization required [r1].
- **Viability Thresholds**: Standard mitochondrial RNA thresholds may need adjustment; stressed-but-viable cells may pass QC while carrying residual stress signatures [r1].

## Cross-modal Alignment

- **scRNA-seq**: Primary intended application; enables high-quality epithelial transcriptomes with reduced stress artifacts [r1].
- **snRNA-seq Alternative**: For stress-sensitive or junction-resistant cell types (podocytes, male S3), single-nucleus approaches bypass dissociation bias entirely; recommended as complementary modality [r1].
- **Spatial Transcriptomics**: Provides ground-truth spatial validation for cell types lost or distorted during dissociation [r1].
- **Flow Cytometry / Histology**: Essential for validating true cellular proportions against dissociation-biased scRNA-seq outputs [r1].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Protocol modifies commercial cold-active protease kits by adjusting temperature (4–8°C range) and incubation duration per tissue type.
- Always report dissociation method and validate key cell type recovery against histological benchmarks.
- Male S3 vulnerability is an intrinsic biological property, not solely a technical artifact; findings have direct relevance to sex-biased AKI pathophysiology.
