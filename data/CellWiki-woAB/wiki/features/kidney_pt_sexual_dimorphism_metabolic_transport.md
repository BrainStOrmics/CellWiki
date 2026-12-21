---
id: kidney_pt_sexual_dimorphism_metabolic_transport
type: feature
feature_kind: program
title: Proximal Tubule Sexual Dimorphism — S3 Highest Disparity
aliases: [PT Sex Dimorphism, Kidney Sexual Dimorphism, S3 Sex Bias]
modalities: [rna]
key_cells: [kidney_proximal_tubule_s1_s2_s3]
---

# Proximal Tubule Sexual Dimorphism — S3 Highest Disparity

> The proximal tubule S3 segment exhibits the highest sexual disparity of all nephron compartments, with sex-restricted metabolic enzymes and transporters driven by differential hormone receptor expression.

## Composition / Mapping

- **S2 Segment**: Male-restricted `Cyp2e1`; Female-restricted `Cyp4a14`. Lower-level sex bias extends via `Acsm3` (male) and `Prlr` (female) [r1].
- **S3 Segment (Highest Disparity)**:
  - *Female-enriched*: `Slc7a12`, `Prlr`, `Dio1`, `Ttr`, `Akr1c18`, `Gm4450`, `Spp1`, `Rdh16`, `Lrp2`, `Cubn`. TF profile: higher `Ar`, `Ghr`; lower `Esr1` vs male [r1].
  - *Male-enriched*: `Cyp7b1` (cholesterol metabolism). Distinct `Ace`/`Ace2` stoichiometry noted [r1].
- **Broad PT Sex-Biased Programs**: Organic anion transport (`Slc22a6`, `Slc22a8`), amino acid transport (`Slc7a12`, `Slc7a13`), drug metabolism (`Fmo5`, `Cyp4a14`), cholesterol handling (`Cyp7b1`), hormone regulation (`Agt`, `Hsd17b2`) [r1].

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: Sex-biased genes robustly detected; however, male S3 cells are severely underrepresented (~10% expected frequency) due to isolation-induced cell death, potentially skewing quantitative comparisons [r1]. See [[kidney_male_s3_ischemia_stress_vulnerability]].

## Specificity & Pitfalls

- **Underrepresentation Artifact**: Male S3 dropout during dissociation may cause false negatives for male-specific markers in bulk or low-depth datasets [r1].
- **Hormone Receptor Paradox**: Female S3 shows higher `Ar` (androgen receptor) despite female phenotype; suggests complex regulatory logic beyond simple ligand availability [r1].
- **Strain Specificity**: Characterized in C57BL/6J; sex dimorphism magnitude may vary across mouse strains.

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Female S3 distinct Ace/Ace2 ratio may have implications for sex-specific responses to ACE inhibitors.
- Shared sex-biased transporters (Slc22a6/8) are relevant for pharmacokinetic sex differences.
