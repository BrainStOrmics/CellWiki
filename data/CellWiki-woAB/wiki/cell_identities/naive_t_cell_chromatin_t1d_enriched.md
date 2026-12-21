---
id: naive_t_cell_chromatin_t1d_enriched
type: cell_identity
granularity: cell_state
title: Naive T Cell (snATAC Chromatin State, T1D-Enriched)
aliases:
- Naive T cell snATAC cluster
- T1D-enriched naive T chromatin state
- PBMC naive T cluster
cl_id: CL:0000898
parent: t_cell
confused_with:
- memory_cd8_t_cell_chromatin_rorc
- cd4_t_cell
- cd8_t_cell
core_signature:
  rna:
    pos:
    - CD3D
    - CD3E
    - IL7R
    - CCR7
    - TCF7
    neg:
    - CD8A
    - GZMB
    - FOXP3
  chromatin:
    motifs:
    - TCF7
    - LEF1
    open:
    - naive_T_specific_cCRE
---

# Naive T Cell (snATAC Chromatin State, T1D-Enriched)

> `CD3+ IL7R+ CCR7+ TCF7+` unprimed peripheral T cell resolved purely at the chromatin level in blood; carries the **single strongest T1D credible-set cCRE enrichment of all 28 snATAC clusters** (`Z = 5.57`, FDR `2.26×10⁻⁵`)[r1].

## Contexts

### Homo sapiens · PBMC (normal)
- **Chromatin** (`10x scATAC`): motif:TCF7[r1], motif:LEF1[r1], open:naive_T_specific_cCRE[r1]; cell-type-specific cCRE set is the top T1D-GWAS-enriched compartment among 28 clusters (Z=5.57, FDR=2.26×10⁻⁵)[r1]
- **Chromatin** (`scATAC` diff): clustering used **Harmony** (donor, sex, assay) → 30-NN cosine graph → Leiden; low-quality/doublet nuclei (`n=20,029`) removed before calling[r1]
- **RNA** (`scRNA` reference, label transfer): the matched 90,495-cell / 29-cluster public PBMC+islet reference is used to name this cluster, but the cluster boundary itself is chromatin-defined; on that reference the naive state reads `+CD3D`, `+CD3E`, `+IL7R`, `+CCR7`, `+TCF7` and is `-CD8A`, `-GZMB`, `-FOXP3`[r1]

## Distinguishing

- **vs [[memory_cd8_t_cell_chromatin_rorc]]**: this state lacks the memory-state **RORC** chromVAR motif program and is `-CD8A/-GZMB`; memory CD8+ is a separate cluster with the second-strongest T1D enrichment (Z=4.80)[r1].
- **vs [[cd4_treg_tnfrsf9]]**: Tregs are separable at chromatin level by **FOXP3** gene-body accessibility, which is absent here[r1].
- **vs activated/cytotoxic CD8 states**: those clusters sit lower in the T1D enrichment ranking (activated CD4+ 4.62, cytotoxic CD8+ 4.49) and carry effector-motif programs rather than a `TCF7/LEF1` naive program[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Chromatin-resolution identity**: this page records a *snATAC-defined* state, not an expression-defined subtype — the granularity gain (naive vs memory vs Treg vs cytotoxic) exists in open-chromatin space where scRNA atlases collapse clusters[r1].
- **Interpretation caveat**: cCRE enrichment means T1D fine-mapped credible-set variants preferentially fall in this cluster's cell-type-specific cCREs; it does **not** imply the naive state is the causal cell. Enrichment can reflect shared lineage regulatory elements also active in effector/memory progeny[r1].
- Enrichment is computed on the 136 fine-mapped credible signals (92 main + 44 independent; median credible-set size 31 variants)[r1]; see [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]] for the cross-cell-type ranking.
- Context page: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]].