---
id: cd8_t_ttr_like_blood_associated
type: cell_identity
granularity: cell_state
title: Blood-Associated Ttr-like CD8+ T Cell (Peripherally Recruited)
aliases: [blood-associated Ttr-like, peripherally recruited Ttr-like CD8, Ttr06, circulating Ttr-like]
cl_id: CL:0000625
parent: cd8_t_ttr_like_tumor_reactive
confused_with: [cd8_t_exhausted_layn, cd8_t_precursor_exhausted_texp]
core_signature:
  rna:
    pos: [IFNG, GZMK, CCL4, CD74, HLA-DRA]
    lo: [ENTPD1, LAYN, LAG3]
---

# Blood-Associated Ttr-like CD8+ T Cell (Peripherally Recruited)

> Tissue/tumor Ttr-like CD8+ T cells whose TCR matches a blood-detected clone — an **operational definition of peripheral recruitment**; antigen-experienced but *less exhausted*, MHC-II-high, and enriched at baseline in complete responders.

## Contexts

### Homo sapiens · Colorectum (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA + scTCR-seq`): intermediate-to-hi PDCD1[r1], +GZMK[r1], +GZMH[r1], +CCL4[r1], +CCL4L2[r1], +IFNG[r1], +HLA-DRA[r1], +HLA-DRB1[r1], +HLA-DQB1[r1], +HLA-DQA1[r1], +CD74[r1], lo:ENTPD1[r1], lo:LAYN[r1], lo:LAG3[r1]
- **Definition**: tissue Ttr-like cell whose TCR matches a clone detected in peripheral blood (`Ttr06` = blood-enriched circulating substate of the compartment)[r1]
- **Exhaustion gradient**: circulating < blood-associated < blood-unassociated Ttr-like (i.e. this state sits in the middle of the axis)[r1]
- **Response association**: blood-associated Ttr-like abundance is **CR > PR at baseline** (`P`=0.046, one-sided t test) and sustained post-treatment[r1]
- **Clonal origin timing**: post-treatment blood-associated clones derive *both* from baseline (pre-existing recruitables) and from newly emerged clones[r1]
- **Infiltration dynamics**: `IFNG` is markedly upregulated in Ttr-like cells upon blood → tumor entry[r1]
- **Cross-modal link**: the MHC-II component overlaps the baseline predictive signature [[circulating_cd8_mhc2_predictive_signature]] (`HLA-DRA/HLA-DQA1/HLA-DQB1/CD74`)[r1]

### Mus musculus · Colon (MC38-OVA / anti-PD-1)
- **RNA** (`scRNA`): peripheral `PD-1+ CD8+` cells are enriched for `TCF1+` precursors, supporting a peripheral source of tumor-reactive precursors[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: terminal Text is `LAYN/ENTPD1/TIGIT/LAG3`-hi; this state is `lo:ENTPD1/LAYN/LAG3` with retained `GZMK/GZMH`[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp (`Ttr01`) is defined by minimal exhaustion plus the highest Texp score; blood-associated cells are defined by *TCR matching a blood clone*, with `HI IFNG/MHC-II` and a distinct tissue-versus-blood transcriptional shift[r1].
- **vs non-Ttr-like circulating CD8**: non-Ttr-like blood CD8 cells are `HI CCR7, TCF7, LEF1, IL7R, KLRB1`; Ttr-like blood cells are `HI NKG7, CCL5, GZMA, GZMH, GZMB, GNLY, PRF1, LGALS1, HLA-DRB5, LAG3, CEBPD, CD74, CD38, PCLAF, MKI67, RRM2`[r1].

## Annotation Pitfalls

- **The definition underestimates abundance**: only a few circulating cells per patient share a tumor TCR because of scTCR-seq capture limits, so "peripherally recruited" calls are a lower bound[r1].
- **Clone-origin timing is not resolvable** by TCR sharing alone (pre-existing vs de novo recruitment cannot be separated clonally)[r1].
- **No lymph node sampling** — the two-phase priming model (lymphoid → periphery → tumor) cannot be tested in this cohort[r1].
- **Peripheral signature is derived at baseline** and requires the full 4-gene MHC-II panel; single-gene thresholds are not transferable[r1].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Child state of [[cd8_t_ttr_like_tumor_reactive]] (`parent`), defined operationally by blood-matching TCR rather than by markers.
- Cohort frame and blood sampling design: [[crc_neoadjuvant_pd1_blockade]]; assay limits: [[scrna_10x_3p]].
- Mouse validation (MC38-OVA) supports enrichment of `TCF1+` precursors within peripheral `PD-1+` CD8 T cells[r1].