---
id: pancreatic_acinar_cell_reg1a
type: cell_identity
granularity: cell_type
title: Pancreatic Acinar Cell (REG1A-marked; FOXA2/FOXA3 program) — subdivided into acinar-s vs acinar-i
aliases: [Pancreatic acinar cell, Acinar cell (pancreas), REG1A+ acinar cell, Exocrine acinar cell, acinar, Acinar cell (human pancreas, Tosti 2021)]
cl_id: CL:0002079
parent: epithelial_cell
confused_with: [pancreatic_ductal_cell_cftr, intestinal_paneth_cell]
core_signature:
  rna:
    pos: [REG1A, PRSS1, CEL, CTRB1, CTRB2, GP2, CPA1, CPA2]
    neg: [CFTR, KRT19, INS, GCG]
  chromatin:
    motifs: [FOXA2, FOXA3, RBPJL]
---

# Pancreatic Acinar Cell (REG1A+)

> Pancreatic exocrine zymogen-secreting cell: `REG1A+ PRSS1+ CEL+ CTRB1/CTRB2+ GP2+`. In Chiou 2021 the acinar chromatin state carries the **strongest exocrine T1D regulatory signal** (GP2 locus, summed PPA=0.951).

## Contexts

### Homo sapiens · Pancreas (normal)
- **Chromatin** (`sci-ATAC-seq`, 131,554-nucleus atlas): an acinar cluster among 28 snATAC clusters, identified by `REG1A`[r1]
- **Chromatin** (`sci-ATAC-seq`): the acinar TF program is **`motif:FOXA2` / `motif:FOXA3`** (chromVAR deviation mean z>2; matched to TF expression TPM>1) — the canonical endoderm-organizing pioneer factors, shared with pancreatic endocrine cells[r1]
- **Chromatin** (`sci-ATAC-seq`, **CEL** flagship): distal acinar-specific cCREs are **co-accessible with the CEL promoter** (Cicero, score>0.05, ≤500 kb, promoter ±500 bp of GENCODE v19 TSS) — the paper's second canonical co-accessibility example alongside the ductal `AQP1` link[r1]
- **RNA** (`scRNA` reference, 90,495 cells / 29 clusters): acinar cells matching the snATAC acinar cluster; **GP2** is an acinar-specific zymogen-granule protein[r1]

### Homo sapiens · Pancreas (normal)
- **RNA** (`snRNA-seq`, citric-acid/sucrose nuclei buffer; >120,000 adult nuclei + ~10,528 neonatal): acinar cells are **~70% of adult pancreatic nuclei** — by far the largest compartment; broad acinar markers **`+CPA1`, `+CPA2`, `+PRSS1`**; acinar TFs **`RBPJL`** and **`FOXP2`** (RNAscope probe RBPJL #581131 validates the acinar identity in situ)[r2]
- **RNA** (`snRNA-seq`, sub-clustering): acinar cells resolve into **three sub-states** — [[pancreatic_acinar_secretory_state]] (acinar-s), [[pancreatic_acinar_idling_state]] (acinar-i) and [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]] (acinar-REG+)[r2]
- **RNA** (`snRNA-seq`, quantitative): acinar-s devotes **~50% of its transcriptome** to digestive enzymes, acinar-i **<4%** — the quantitative split that defines the two principal states[r2]
- **Regulon** (`pySCENIC`, 30,000-nucleus downsampled run): acinar identity regulons are **`GATA4`, `NR5A2`, `MECOM`** (present in acinar-s, absent in acinar-i) plus **`XBP1`** (UPR arm of the secretory state); `CREB3L1` is **shared** between acinar-s and acinar-i[r2]
- **Trajectory** (`PAGA` + pseudotime): acinar-i is a **PAGA central node** connecting the ductal and endocrine clusters, occupying an **intermediate pseudotime position** between acinar-s and ductal cells — the basis for the authors' **acinar→ductal plasticity** proposal (hypothesis-level; see pitfall)[r2]
- **Spatial** (`ISS / SSAM`, 83-gene CARTANA panel; segmentation-free mapping; 800 µm radius, 200 distance rings, vortex observed/expected): acinar compartments are **spatially ubiquitous**, occupying ~80% of tissue in the acinar-i signature; acinar-REG+ is the only acinar state with a **specific neighbourhood** (islet delta/gamma cells + macrophages)[r2]
- **Spatial in situ** (`RNAscope v2`, FFPE 4 µm, Mask R-CNN nuclei segmentation, k-means k=3 abundance classes): `CPB1` (#569891) and `AMY1A/AMY2A-AMY2B` (#503551-C2) split nuclei into **high vs low abundance classes**, validating the acinar-s / acinar-i split[r2]

### Homo sapiens · Pancreas (normal / T1D GWAS variant attribution)
- **Genetic** (`T1D GWAS 520,580 samples`): acinar cCRE ln-enrichment **3.35** — higher than ductal (3.28) and lower than INS-high beta (3.58); all far below the lymphocyte/innate leaders (activated CD4 4.25, cytotoxic CD8 4.04, pDC 4.00, classical mono 3.78)[r1]
- **Genetic** (`GP2 locus`): **3 T1D variants, summed PPA=0.951**, lie within an **acinar-specific cCRE co-accessible with the GP2 promoter** — the cleanest regulatory-GWAS example in the paper[r1]
- **Genetic** (`BCAR1 locus`): `rs72802342` (PPA=0.30) sits in an acinar-specific cCRE **co-accessible with the CTRB1/CTRB2 promoters** (both trypsinogens; the historically known T1D-associated exocrine locus)[r1]
- **Genetic** (`CEL locus`): exocrine-specific accessibility plus the rare promoter variant **rs541856133** (MAF=0.0015, OR=3.01)[r1]
- **Genetic** (`control GWAS`): **T2D and glycemic traits** — not other autoimmune diseases — enrich pancreatic acinar cCREs[r1]
- **Genetic** (`directional test`): T1D signals with **increased pancreatic disease risk** have higher cPPA in exocrine cCREs (**P=0.027**) but **not** in T-cell cCREs (P=0.36) — arguing exocrine regulatory variation is intrinsic to pancreatic pathology rather than a downstream effect of islet autoimmunity[r1]

## Distinguishing

- **vs [[pancreatic_ductal_cell_cftr]]**: acinar = `REG1A+ PRSS1+ CEL+ GP2+ CTRB1/2+` with `motif:FOXA2/FOXA3`; ductal = `CFTR+ KRT19+ AQP1+ SOX9+` with `motif:HNF1B`. Their T1D-credible cCRE sets (GP2/CTRB/CEL vs CFTR) are largely **distinct** and are missed by whole-islet or immune-only references[r1].
- **vs [[intestinal_paneth_cell]]** (an `REG1A`/zymogen cross-organ trap): Paneth cells also express `REG` family members and secretory-granule genes; anchor on pancreas context plus `+PRSS1/+CEL/+CTRB1/+GP2` rather than on `REG1A` alone. The same caution applies to the `REG3A/REG3G/REG1B`-high acinar state [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]] (Tosti 2021)[r2].
- **Within acinar (Tosti 2021 sub-states)**[r2]: **acinar-s** = digestive enzymes ~50% of transcriptome, high UMI/nucleus, `GATA4`/`NR5A2`/`MECOM` regulons present, in-situ `CPB1`/`AMY2A/B` **high** → [[pancreatic_acinar_secretory_state]]; **acinar-i** = enzymes <4%, regulons absent, PAGA hub → [[pancreatic_acinar_idling_state]]; **acinar-REG+** = `REG3A/REG3G/REG1B`-high subset of `CPB1+` acinar → [[pancreatic_acinar_reg3a_acute_ductal_metaplasia_like]]. Note the `r1` chromatin-level acinar cluster and the `r2` snRNA sub-states are **different-resolution views** of the same compartment, not competing taxonomies.
- **vs pancreatic endocrine states** (INS-high beta etc.): `-INS`, `-CHGA/-SYP`; endocrine cells share the `motif:FOXA2/FOXA3` endoderm program but not the zymogen module[r1].

## Annotation Pitfalls

- **`GP2` is also an M-cell/FAE gene** (see [[intestinal_microfold_cell]]): GP2 marks microfold cells in gut-associated lymphoid tissue, so `+GP2` is **not** pancreas-exclusive — require acinar co-markers.
- **Co-accessibility ≠ causality**: Cicero links are correlative across cells (1 Mb window, ≤500 kb distance, score>0.05); the authors explicitly flag this and note it requires variation across cells[r1].
- **Fine-mapping granularity**: the GP2 locus signal is a **sum of 3 variants** (summed PPA=0.951), and `rs72802342` alone has PPA=0.30 — the credible-set median across the study is 31 variants, so single-variant attribution must be avoided[r1].
- **Rare-variant direction**: `rs541856133` (MAF=0.0015) with OR=3.01 is a **risk-increasing** rare promoter variant, i.e. opposite in frequency–effect architecture to the common regulatory signals; do not pool it with common-variant enrichment statistics[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Quadri, M., Dendrou, C. A., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. 10.1038/s41586-021-03552-w | year: 2021 | if: 50.5 | weight: 48
- [r2] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Downstream feature pages**: [[gp2_acinar_causal_ccre_t1d]], [[cel_ctrb_trypsinogen_acinar_ccre]], [[pancreatic_exocrine_intrinsic_t1d_risk_model]].
- **TF program caveat**: `FOXA2/FOXA3` is a **shared** endoderm program (endocrine + exocrine), so it does not distinguish acinar from beta/alpha/delta cells at the motif level[r1].
- **Context page**: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]]; assay: [[sci_atac_seq_polyploid_nucleus_workflow]].
- **Cross-page caution**: the acinar T1D enrichment (`ln-enrichment 3.35`) and exocrine cPPA result (P=0.027) are *statistical* attributions of genetic signal to acinar chromatin, not measurements of acinar dysfunction in T1D islets.