---
id: chiou2021_t1d_gwas_snatac_pancreas_pbmc
type: context
title: T1D GWAS + Pancreas/PBMC snATAC-seq Epigenomic Atlas (Chiou 2021)
species: Homo sapiens
tissue: Pancreas; PBMC
uberon_id: UBERON:0001264
aliases:
- Chiou 2021 T1D snATAC
- T1D epigenomic atlas
- T1D GWAS snATAC pancreas PBMC
- Chiou T1D cCRE atlas
conditions:
- normal
---

# T1D GWAS + Pancreas/PBMC snATAC-seq Epigenomic Atlas (Chiou 2021)

> Single-nucleus chromatin atlas of the **two tissues biologically implicated in type 1 diabetes** — non-diabetic human **pancreas (with intact islets)** and **peripheral blood mononuclear cells** — used to assign 136 fine-mapped T1D credible signals to cell-type-specific cCREs. **131,554 nuclei / 28 snATAC clusters**, 448,142 cCREs, 1,028,428 Cicero co-accessibility links, anchored on a **520,580-sample T1D GWAS (18,942 cases / 501,638 controls; 92 loci / 136 signals)**[r1].

## Study Design & Sampling

| Arm | Platform | Tissue | Yield | Key QC |
|---|---|---|---|---|
| **snATAC (pancreas)** | [[sci_atac_seq_polyploid_nucleus_workflow]] (combinatorial indexing) | Pancreas, incl. **intact islets** | part of 131,554 nuclei / 28 clusters | >500 reads per nucleus[r1] |
| **snATAC (blood)** | [[scatac_seq]] (10x Chromium) | PBMC | part of 131,554 nuclei / 28 clusters | >2,300–4,000 reads; FRiP >0.3[r1] |
| **Expression reference** | public scRNA-seq ([[scrnaseq]]) | Pancreatic islet + PBMC | **90,495 cells / 29 clusters** | Cell Ranger 4.0.0 / GRCh37; 10,014 low-quality + 5,286 doublets removed[r1] |
| **GWAS arm** | 9 European cohorts, TOPMed-imputed (61.9 M variants) | — | **520,580 samples** (18,942 cases / 501,638 controls) | 92 loci (59 known + 33 novel), 81 genome-wide significant, 136 credible signals (92 main + 44 independent; 36 novel)[r1] |

- **Donors**: non-diabetic **nPOD** (pancreas) and **Hemacare** (PBMC) — i.e. this atlas maps *healthy* regulatory landscapes, not diabetic tissue[r1].
- **Integration**: scanpy PCA (50 PCs) → **Harmony** (donor, sex, assay batch) → 30-NN cosine graph → Leiden; 20,029 low-quality/doublet nuclei removed[r1].
- **Why combinatorial indexing for pancreas**: intact islets and acinar tissue are difficult to dissociate into viable single cells, favoring nuclei + split-pool barcoding[r1].
- **Fine-mapping**: credible sets via DENTIST; median credible-set size 31 variants; 24% of signals ≤5 variants; 28% single-variant (PPA >0.50)[r1].
- **Motif layer**: chromVAR on JASPAR 2018 CORE (580 motifs → TFClass); threshold mean chromVAR deviation z >2 per cell type, matched to TF expression (TPM >1)[r1].

## Spatial Compartments

> No spatial assay was performed — this is a **dissociation-based** (single-nucleus) atlas. Compartment labels below are tissue-of-origin partitions, not imaged niches.

- **Endocrine islet compartment**: [[pancreatic_beta_cell]] (INS-high), [[pancreatic_alpha_cell]], somatostatin delta cell, pancreatic polypeptide cell — with **multiple chromatin states per endocrine type** where scRNA normally collapses to one[r1].
- **Exocrine compartment (acinar)**: [[pancreatic_acinar_cell_reg1a]] — REG1A-marked; FOXA2/FOXA3 chromatin program[r1].
- **Exocrine compartment (ductal)**: [[pancreatic_ductal_cell_cftr]] — CFTR-marked; HNF1B motif program; AQP1 promoter co-accessibility[r1].
- **Circulating lymphocyte compartment (PBMC)**: [[naive_t_cell_chromatin_t1d_enriched]], [[memory_cd8_t_cell_chromatin_rorc]], [[cd4_treg_tnfrsf9]], activated CD4+ T, cytotoxic CD8+ T, [[adaptive_nk_cell_chromatin]][r1].
- **Circulating myeloid compartment (PBMC)**: [[plasmacytoid_dendritic_cell]] and classical monocyte[r1].
- **Pancreas tissue-resident immune compartment**: pancreatic CD8+ T cells and [[pancreatic_resident_macrophage_c1qb]] (C1QB-marked) — **present in snATAC but absent from the matched expression atlases**[r1].
- **Parenchymal TF programs**: FOXA2/FOXA3 (pancreatic endocrine + exocrine), HNF1B (ductal), RORC (memory CD8+ T)[r1].

## Cell Roster

### normal
- **Endocrine (islet)**: [[pancreatic_beta_cell]] (INS-high), [[pancreatic_alpha_cell]], pancreatic delta cell, pancreatic polypeptide (PP) cell — each resolved into **>1 chromatin state**[r1]
- **Exocrine**: [[pancreatic_acinar_cell_reg1a]], [[pancreatic_ductal_cell_cftr]][r1]
- **Lymphoid (blood)**: [[naive_t_cell_chromatin_t1d_enriched]], [[memory_cd8_t_cell_chromatin_rorc]], [[cd4_treg_tnfrsf9]], activated CD4+ T cell, cytotoxic CD8+ T cell, [[adaptive_nk_cell_chromatin]][r1]
- **Myeloid (blood)**: [[plasmacytoid_dendritic_cell]], classical monocyte[r1]
- **Pancreas-resident immune (snATAC-only)**: pancreatic CD8+ T cell, [[pancreatic_resident_macrophage_c1qb]][r1]
- **Absent from matched scRNA reference**: pancreatic CD8+ T cells and resident macrophages; conversely scRNA resolves some islet states that snATAC collapses — the two modalities are **complementary, not redundant**[r1]

### T1D GWAS enrichment (annotation read-out, not a disease state)
- **Strongest T1D cCRE enrichment**: [[naive_t_cell_chromatin_t1d_enriched]] (Z=5.57, FDR 2.26e-5), [[memory_cd8_t_cell_chromatin_rorc]] (4.80), activated CD4+ T (4.62), cytotoxic CD8+ T (4.49), [[adaptive_nk_cell_chromatin]] (3.50), [[cd4_treg_tnfrsf9]] (3.26) — see [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]][r1]
- **No enrichment in pancreas-resident immune cells**: pancreatic CD8+ T (Z=0.65, FDR 1.0), [[pancreatic_resident_macrophage_c1qb]] (Z=−0.56, FDR 1.0)[r1]
- **Parenchymal states trail but remain positive**: INS-high beta 3.58, acinar 3.35, ductal 3.28 (ln-enrichment)[r1]
- **Exocrine credible-set variants**: [[gp2_acinar_causal_ccre_t1d]], [[cel_ctrb_trypsinogen_acinar_ccre]], [[cftr_rs7795896_ductal_enhancer_t1d]] — largely **distinct from stimulated-immune and islet chromatin**, i.e. missed by whole-islet or immune-only references[r1]
- **Coding / rare-variant signals**: 15% (21/136) of signals carry nonsynonymous candidates — see [[t1d_coding_rare_variant_signals]][r1]

## Annotation Pitfalls

- **"T-cell dominance" is an enrichment statement, not a sufficiency claim**: T1D heritability concentrates in lymphocyte cCREs, but **exocrine (acinar/ductal) cCREs also carry credible-set variants** — see [[pancreatic_exocrine_intrinsic_t1d_risk_model]][r1].
- **Pancreas-resident immune enrichment is negative — not evidence of absence of immune involvement**: the Z≈0 / FDR 1.0 result for pancreatic CD8+ T and resident macrophages says only that *these clusters' specific cCREs* carry no excess of T1D credible variants, unlike circulating lymphoid clusters[r1].
- **snATAC resolves more states than scRNA in some compartments and fewer in others**: endocrine chromatin splits alpha/beta/delta into multiple states; pancreatic CD8+ T and C1QB+ macrophages exist only in snATAC. Neither modality alone defines the taxonomy[r1].
- **cCRE-overlap ≠ causality**: **75% (103/136)** of signals have ≥1 variant (PPA >0.01) in *some* cCRE — many cCREs are shared across cell types. Cell-type **specificity** is the informative layer, and Cicero co-accessibility is correlation, not causation, requiring variation across cells — see [[chou2021_t1d_ccre_variant_annotation]][r1].
- **Fine-mapping rarely isolates a single variant**: median credible set = 31 variants; 28% of signals are single-variant. Exon-level "the causal variant" language is unwarranted for the rest[r1].
- **Assay batch is confounded with tissue**: pancreas = sci-ATAC-seq, PBMC = 10x scATAC — Harmony regresses assay, but cross-tissue chromatin comparisons inherit platform differences[r1].
- **Donors are non-diabetic**: this is a *regulatory-prior* atlas; disease-state remodeling (insulitis, beta-cell loss) is not sampled[r1].
- **Acting window is unknown**: exocrine regulatory variants could act during development, under environmental challenge, or during disease progression[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Regulatory architecture**: **448,142 cCREs** across 28 clusters (mean 77,812/cluster), of which **25,436 are cell-type-specific**; genes within 100 kb of specific cCREs show significantly more specific expression and GO enrichment for specialized functions[r1].
- **Cicero**: **1,028,428 distal cCRE–promoter co-accessibility links** (score >0.05; 1 Mb window, ≤500 kb distance; promoter = ±500 bp of GENCODE v19 TSS); co-accessible targets are significantly more likely expressed in the matching cell type (TPM >1)[r1].
- **Control GWAS specificity**: other autoimmune diseases also enrich lymphocyte cCREs, whereas **T2D and glycemic traits** enrich pancreatic endocrine, acinar and ductal cCREs — the tissue split is disease-specific, not a generic property of the cCRE set[r1].
- **Genetic correlations**: RA rg=0.44, SLE 0.35, ulcerative colitis −0.18, fasting insulin 0.18, CAD 0.12, T2D 0.10; pancreatic cancer rg=0.25 (not significant)[r1].
- **Flagship co-accessibility examples**: a distal cCRE co-accessible with the **AQP1** promoter in ductal cells; distal cCREs co-accessible with the **CEL** promoter in acinar cells[r1].
- Companion feature pages: [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]], [[chou2021_t1d_ccre_variant_annotation]], [[cftr_rs7795896_ductal_enhancer_t1d]], [[gp2_acinar_causal_ccre_t1d]], [[cel_ctrb_trypsinogen_acinar_ccre]], [[t1d_coding_rare_variant_signals]], [[pancreatic_exocrine_intrinsic_t1d_risk_model]].
- Companion assay page: [[sci_atac_seq_polyploid_nucleus_workflow]], [[scatac_seq]], [[snrna_seq]].