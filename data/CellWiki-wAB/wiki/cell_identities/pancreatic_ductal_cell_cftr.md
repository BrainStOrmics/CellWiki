---
id: pancreatic_ductal_cell_cftr
type: cell_identity
granularity: cell_type
title: Pancreatic Ductal Cell (CFTR-marked; HNF1B-motif ductal cCREs; AQP1 promoter co-accessibility; rs7795896 ductal enhancer target)
aliases: [Pancreatic ductal cell, Ductal cell (pancreas), CFTR+ ductal cell, HNF1B+ pancreatic ductal cell]
cl_id: CL:0002078
parent: epithelial_cell
confused_with: [pancreatic_acinar_cell_reg1a, cholangiocyte_epcam_krt19_high]
core_signature:
  rna:
    pos: [CFTR, KRT19, AQP1, SOX9, HNF1B]
    neg: [PRSS1, CEL, INS]
  chromatin:
    motifs: [HNF1B]
---

# Pancreatic Ductal Cell (CFTR+)

> Pancreatic exocrine duct epithelium: `CFTR+ KRT19+ AQP1+ SOX9+ HNF1B+`, forming the bicarbonate-secreting ductal tree that drains acinar secretion. In Chiou 2021 this is the **ductal chromatin state carrying the flagship T1D enhancer mechanism** (`rs7795896`).

## Contexts

### Homo sapiens · Pancreas (normal)
- **Chromatin** (`sci-ATAC-seq`, 131,554-nucleus atlas): a ductal cluster among 28 snATAC clusters; the ductal-specific cCRE repertoire is dominated by **`motif:HNF1B`** (chromVAR deviation mean z>2, matched to matched-cell-type TF expression TPM>1; TFClass mapping of JASPAR 2018 CORE, 580 motifs)[r1]
- **Chromatin** (`sci-ATAC-seq`): cell-type-specific cCRE set (of 448,142 cCREs across 28 clusters, 25,436 are cell-type-specific; mean 77,812 cCREs/cluster)[r1]
- **Chromatin** (`sci-ATAC-seq`, **AQP1** flagship): a distal ductal-specific cCRE is **co-accessible with the AQP1 promoter** (Cicero; 1,028,428 links genome-wide, score>0.05, ≤500 kb, promoter = ±500 bp of GENCODE v19 TSS) — the paper's canonical example that co-accessible cCRE targets are significantly more likely to be expressed in the matching cell type (Fisher's exact test, TPM>1)[r1]
- **Chromatin** (`sci-ATAC-seq`, **rs7795896**): the T1D credible-set variant `rs7795896` (PPA=0.63) lies in a **ductal-specific distal cCRE** co-accessible with the **CFTR promoter**, overlapping a predicted **HNF1B motif**; an HNF1B ChIP-seq site sits directly beneath the same element[r1]
- **RNA** (`scRNA` reference, 90,495 cells / 29 clusters): ductal cells matched to the snATAC cluster; note ductal nuclei are resolved by chromatin only — no ductal-specific scRNA population is contributed by this study's own reference[r1]

### Homo sapiens · Pancreas (normal / T1D GWAS variant attribution)
- **Genetic** (`T1D GWAS 520,580 samples`): ductal-specific cCREs were tested for enrichment of 136 fine-mapped T1D credible signals; ductal ln-enrichment **3.28**, behind acinar 3.35 and INS-high beta 3.58, all **below** the lymphoid/innate leaders (activated CD4 4.25, cytotoxic CD8 4.04, pDC 4.00, classical mono 3.78)[r1]
- **Genetic** (`control GWAS`): in contrast, **T2D and glycemic traits** — not other autoimmune diseases — enrich pancreatic ductal cCREs[r1]
- **Functional** (`Capan-1` ductal cells): the T1D risk allele at `rs7795896` **reduces enhancer activity** (594 bp reporter P=1.15×10⁻²; 180 bp P=3.35×10⁻²) and **reduces protein binding** (bound fraction C=0.007 vs T=0.081); **CRISPRi** of the enhancer (CFTREnh) **reduces CFTR expression** (P=1.77×10⁻⁴) with no change in other locus genes[r1]
- **Functional** (`GTEx pancreas eQTL`): the CFTR eQTL (P=4.31×10⁻⁴) **colocalizes** with the T1D signal (PP_shared=91.8%), risk allele → decreased CFTR; the eQTL is significant **only through a ductal-cell-proportion interaction** (P=2.37×10⁻⁴)[r1]

## Distinguishing

- **vs [[pancreatic_acinar_cell_reg1a]]**: ductal = `CFTR+ KRT19+ AQP1(CA2-biased ductal tree) SOX9+ HNF1B-motif`; acinar = `REG1A+ PRSS1+ CEL+ CTRB1/2+ GP2+ FOXA2/FOXA3-motif`. The two exocrine states have largely **distinct T1D-credible cCRE sets** (acinar GP2/CTRB/CEL vs ductal CFTR)[r1].
- **vs [[cholangiocyte_epcam_krt19_high]]**: biliary cholangiocyte is also `EPCAM+ KRT19hi CFTRhi SOX9+ AQP1+` — the marker panel is **not** organ-discriminating; anchor on anatomical context (pancreas ductal tree vs intrahepatic bile duct) rather than on `KRT19/CFTR/AQP1` alone.
- **vs [[at2_quiescent_wif1_hhip]] / [[ionocyte_pulmonary]]** (an `CFTR+` cross-organ trap): `CFTR` is highly expressed in airway epithelium and pulmonary ionocytes as well (ionocytes carry 54.4% of airway Cftr transcripts in the mouse lung). **Never use `+CFTR` alone as a pancreatic ductal gate**; require pancreas context plus `+KRT19/+SOX9/+HNF1B-motif`.
- **Within ductal**: the T1D-relevant unit is the **cCRE / enhancer state** (`rs7795896`-bearing ductal enhancer), not a separate ductal cell type — the atlas resolves **one** ductal chromatin cluster[r1].

## Annotation Pitfalls

- **Co-accessibility is correlation, not causality**: Cicero links require variation across cells and a 1 Mb/500 kb window; the authors state explicitly that co-accessibility alone is not proof of enhancer–promoter function, hence the orthogonal CRISPRi and reporter assays[r1].
- **Fine-mapping rarely isolates one variant**: `rs7795896` has PPA=0.63 (not a singleton); the credible set median is 31 variants and only 28% of signals are single-variant[r1].
- **Minimal predicted binding change**: the HNF1B motif alteration is predicted to have a small effect on binding — the functional difference (bound fraction 0.007 vs 0.081) is larger than the sequence-level prediction suggests. Do not filter candidate variants on motif-disruption score alone[r1].
- **Cross-assay chromatin comparability**: pancreas (sci-ATAC-seq, hg19, >500 reads) and PBMC (10x scATAC-seq, >2,300–4,000 reads, FRiP>0.3) were profiled with **different assays**; integration used scanpy 50-PC + Harmony (donor, sex, assay) + 30-NN cosine graph + Leiden, with 20,029 low-quality/doublet nuclei removed. Cross-assay enrichment magnitude comparisons (ductal 3.28 vs pDC 4.00) sit on the same joint dataset but on heterogeneous assay depth[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Quadri, M., Dendrou, C. A., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. 10.1038/s41586-021-03552-w | year: 2021 | if: 50.5 | weight: 48

## Notes

- **Tissue slot note**: this page is the **chromatin-resolved** pancreatic ductal state from Chiou 2021; a broader `pancreatic_ductal_cell` lineage page should be created/checked before adding non-chromatin ductal evidence.
- **Downstream feature pages**: [[cftr_rs7795896_ductal_enhancer_t1d]] (mechanism), [[pancreatic_exocrine_intrinsic_t1d_risk_model]], [[chou2021_t1d_ccre_variant_annotation]] (cCRE annotation framework), [[t1d_gwas_ccre_cell_type_enrichment_lymphocyte]] (enrichment ranking).
- **Phenome scan**: the risk allele at the CFTR locus associates with **chronic pancreatitis (OR 1.15)**, **acute pancreatitis (OR 1.07)**, **other pancreatic diseases (OR 1.13)** in UK Biobank/FinnGen, but **not** with other autoimmune diseases (all P>0.05)[r1].
- **Context page**: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]]; assay: [[sci_atac_seq_polyploid_nucleus_workflow]].