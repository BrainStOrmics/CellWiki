---
id: memory_cd8_t_cell_chromatin_rorc
type: cell_identity
granularity: cell_state
title: Memory CD8+ T Cell (snATAC Chromatin State, RORC Program)
aliases:
- Memory CD8 T snATAC cluster
- RORC-high memory CD8 chromatin state
- PBMC memory CD8 cluster
cl_id: CL:0000906
parent: cd8_t_cell
confused_with:
- naive_t_cell_chromatin_t1d_enriched
- cd8_t_cell
- adaptive_nk_cell_chromatin
core_signature:
  rna:
    pos:
    - CD8A
    - CD8B
    - CD3D
    - IL7R
    - CD45RO
    neg:
    - CCR7
    - FOXP3
  chromatin:
    motifs:
    - RORC
    open:
    - memory_CD8_specific_cCRE
---

# Memory CD8+ T Cell (snATAC Chromatin State, RORC Program)

> `CD8A+ CD8B+ CD3D+ IL7R+` antigen-experienced cytotoxic-lineage T cell whose chromatin is marked by **chromVAR RORC motif enrichment**; holds the **second-strongest T1D credible-set cCRE enrichment** among PBMC lymphocyte states (`Z = 4.80`, FDR-significant)[r1].

## Contexts

### Homo sapiens · PBMC (normal)
- **Chromatin** (`10x scATAC`): motif:RORC[r1], open:memory_CD8_specific_cCRE[r1]; cell-type-specific cCRE set enriched for T1D credible-set variants (Z=4.80, FDR-significant; ranked below naive T 5.57, above activated CD4+ 4.62 and cytotoxic CD8+ 4.49)[r1]
- **Chromatin** (`scATAC` TF program): **RORC** is called as the cluster's TF program by chromVAR (JASPAR 2018 CORE, 580 motifs → TFClass) using the paper's dual gate — mean chromVAR deviation z-score >2 per cell type **and** matched TF expression TPM >1[r1]
- **RNA** (`scRNA` reference, label transfer): named against the 90,495-cell / 29-cluster public PBMC+islet scRNA reference; the memory-vs-naive boundary is chromatin-defined[r1]

## Distinguishing

- **vs [[naive_t_cell_chromatin_t1d_enriched]]**: naive state is `-CD8A/-GZMB` and carries a `TCF7/LEF1` naive program; this cluster additionally opens the **RORC** motif program[r1].
- **Memory gate (expression proxy)**: on the matched scRNA reference the memory state is `+IL7R`, `+CD45RO`, and `-CCR7` (contrast the naive cluster's `+CCR7`), and is `-FOXP3` (excluding the [[cd4_treg_tnfrsf9]] cluster)[r1].
- **vs parental [[cd8_t_cell]]**: the lineage-level page covers the whole cytotoxic compartment (including effector/Temra/exhausted states); this page is the **memory-restricted chromatin state** only.
- **vs [[adaptive_nk_cell_chromatin]]**: adaptive NK is `CD3-` and sits at a markedly weaker T1D enrichment (Z=3.50)[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **RORC in a CD8 memory state is unusual**: RORC is canonically the Th17/ILC3 lineage master regulator, so its chromVAR enrichment here marks a type-17-like chromatin program rather than a canonical Tc1 memory program — interpret the motif call as a *chromatin program annotation*, not as proof of IL-17 protein production[r1].
- **Enrichment ≠ causality**: T1D cCRE enrichment reflects where fine-mapped credible-set variants land; the paper's control analyses show **other autoimmune GWAS** also enrich lymphocyte cCREs, while **T2D and glycemic traits** enrich pancreatic endocrine/acinar/ductal cCREs instead[r1].
- **No pancreas-resident counterpart signal**: pancreas-resident immune clusters in the same atlas show no T1D cCRE enrichment (pancreatic CD8+ T Z=0.65, resident macrophage Z=−0.56)[r1] — blood and intrapancreatic CD8+ T chromatin are not interchangeable here.
- Ranking table: [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]]. Context page: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]].