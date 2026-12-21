---
id: cd8_t_ttr_like_tumor_reactive
type: cell_identity
granularity: cell_state
title: Tumor-Reactive-Like (Ttr-like) CD8+ T Cell Compartment
aliases: [Ttr-like CD8, Ttr-like, tumor-reactive-like CD8+ T cell, Tex-like CXCL13+ CD8, Ttr01-Ttr06]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [cd8_t_exhausted_layn, cd8_t_precursor_exhausted_texp, cd8_t_ttr_like_blood_associated]
core_signature:
  rna:
    pos: [CXCL13, PDCD1, ENTPD1, LAYN, GZMK, NR4A2]
    neg: [CCR7, TCF7]
---

# Tumor-Reactive-Like (Ttr-like) CD8+ T Cell Compartment

> Tumor/tissue CD8+ T cells bearing a Tex-like exhaustion phenotype plus `CXCL13`, operationally annotated as neoantigen/MANA-specific; a **graded** precursor-exhausted (`Texp`) → terminally exhausted (`Text`) differentiation axis spanning six states.

## Contexts

### Homo sapiens · Colorectum (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA + scTCR-seq`): +CXCL13[r1], +PDCD1[r1], +ENTPD1[r1], +LAYN[r1], +GZMK[r1], +NR4A2[r1], -CCR7[r1], -TCF7[r1]
- **Annotation**: CellTypist projection against a melanoma neoantigen-specific (MANA-specific) reference assigns the compartment to the neoantigen/tumor-reactive class[r1]
- **Compartment size**: 8,116 cells / 395 TCR clones tracked across tumor, adjacent normal, and peripheral blood[r1]
- **Substates (Ttr01–Ttr06, graded not discrete)**:
  - `Ttr01` = [[cd8_t_precursor_exhausted_texp]] (`GZMK+ NR4A2+`, minimal exhaustion, highest Texp score)
  - `Ttr02` = [[cd8_t_exhausted_layn]] (`LAYN`-hi, collective `ENTPD1/TIGIT/LAG3`-hi)
  - `Ttr03` = intermediate exhausted (`LAYN`-higher than Ttr01, below Ttr02)
  - `Ttr04` = proliferating (`MKI67`, `PCLAF`, `RRM2`)
  - `Ttr05` = IFN-stimulated-gene-high (`ISG`-hi)
  - `Ttr06` = circulating / blood-enriched, poorly exhausted, minimal `ENTPD1/LAYN/LAG3` (see [[cd8_t_ttr_like_blood_associated]])
- **Clonal behaviour categories**: newly emerged / expanded / shrunk / diminished[r1]
- **Response-linked dynamics**:
  - **CR** — baseline `Text` (Ttr02) and proliferating `Text` (Ttr04) are depleted post-treatment and replaced by `Texp` (Ttr01) → "reinforcement" of a reinvigorated precursor pool[r1]
  - **PR** — both `Texp` and `Text` accumulate (incomplete block of terminal exhaustion, persistent residual antigen)[r1]
  - **SD** — Ttr-like compartment deficiency at baseline and throughout[r1]
- **Clonal-category asymmetry**: PR is dominated by expansion of **newly emerged** clones; CR by **diminished** clones[r1]
- **Protein / in situ** (`mIF`, `CXCL13+CD3+CD8+` as % of `CD3+`): CR Pre ~0.62 → On ~0.15 → Post ~0.12 (`P`=2.8e-05); PR Pre ~0.20 → On ~0.33 → Post ~0.37[r1]

### Homo sapiens · Lung (NSCLC / external re-analysis)
- **RNA** (`scRNA` re-analysis): the `GZMK+ NR4A2+` Texp proportion tracks the same precursor→terminal exhaustion axis; validated at the level of subtype proportion, not of CR/PR labels[r1]

### Mus musculus · Colon (MC38-OVA / anti-PD-1)
- **RNA** (`scRNA`): peripheral `PD-1+ CD8+` cells are enriched for `TCF1+` precursors that feed tumor-infiltrating Ttr-like cells[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: the compartment page describes the *axis*; `cd8_t_exhausted_layn` is its terminal pole (Ttr02, `LAYN/ENTPD1/TIGIT/LAG3`-hi, no residual `GZMK`).
- **vs [[cd8_t_precursor_exhausted_texp]]**: `Texp` (Ttr01) is `GZMK+ NR4A2+` with minimal exhaustion score; both belong to the same clonal compartment and are assigned by a graded exhaustion score rather than by discrete markers[r1].
- **vs conventional [[cd8_t_cell]] effector/memory states**: Ttr-like cells carry persistent `+PDCD1/+ENTPD1/+CXCL13` with `-CCR7/-TCF7`, and share TCR clones across tumor/blood/normal compartments[r1].
- **Caveat**: tumor reactivity is *inferred* (CellTypist projection plus shared TCR clones); the study provides no direct experimental proof of bona fide tumor-reactive T cells[r1].

## Annotation Pitfalls

- **"Ttr-like" is a compartment, not a single cluster** — do not treat Ttr01–Ttr06 as separate lineages; they form a continuum and exhaustion scores are sensitive to the exact gene set (`HAVCR2/ENTPD1/LAYN/LAG3`)[r1].
- **Operational blood-recirculation definition underestimates abundance**: only tissue cells whose TCR matches a captured blood clone are called peripherally recruited (see [[cd8_t_ttr_like_blood_associated]])[r1].
- **No lymph node sampling**, so the two-phase priming model linking precursor maintenance to secondary lymphoid organs is untested in this cohort[r1].
- **scTCR-seq capture limits** restriction of clone-origin timing; per patient only a few circulating cells share a tumor TCR[r1].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Paired `10x 3' scRNA-seq + scTCR-seq` dataset: 975,275 high-quality cells, 91 fine clusters across 169 matched tumor/normal/blood samples (see [[crc_neoadjuvant_pd1_blockade]], [[scrna_10x_3p]]).
- The compartment maps onto the tumor-enriched NMF4 program via its terminal pole ([[tme_program_tumor_enriched_nmf4]]); its Texp pole is the pool that survives in CR.