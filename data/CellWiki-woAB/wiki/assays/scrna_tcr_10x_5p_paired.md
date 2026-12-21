---
id: scrna_tcr_10x_5p_paired
type: assay
title: Paired 10x 5' scRNA-seq + Human TCR Library (5' GEX + V(D)J)
modality: repertoire
aliases: [10x 5' scRNA + scTCR-seq, paired 5' GEX + V(D)J, scRNA-seq/scTCR-seq dual library, 10x 5' paired TCR profiling]
---

# Paired 10x 5' scRNA-seq + Human TCR Library (5' GEX + V(D)J)

> Same-droplet **5' gene expression + full-length V(D)J** library pair; the reference configuration for linking a cell's transcriptome to a clonotype. Here: **CellRanger 6.1.2** (GRCh38) on **NovaSeq 6000**, 1,254,749 CD45⁺ immune cells from **234 NSCLC** tumors[r1].

## Detection Biases

- **5' bias enables V(D)J capture**: only 5' chemistry puts the V primer adjacent to the barcoded end, so TCRα/β chains are recoverable at scale; 3' libraries cannot do this (see [[scrna_10x_3p]])[r1].
- **Clonotype definition is a threshold, not a measurement**: "expanded" is operationalized as **≥3 cells sharing an identical TCRα⁺β⁺ clonotype**[r1]. Clone-size distributions and all downstream "expanded vs non-expanded" contrasts are therefore definition-dependent — an expansion threshold of 2 would shift every group.
- **Paired-chain drop**: only cells with a productive **paired TCRα+β** enter the clonotype frame; cells with a single recovered chain are discarded. Chain-pair recovery is bounded by UMI depth and V/J priming efficiency[r1].
- **Low-abundance transcripts still dropout**: `CXCL13`, `PDCD1`, `CCR8`, `HAVCR2` are 5'-captured but remain low-abundance; treat per-cell negatives as low-confidence (see [[scrna_10x_3p]])[r1].
- **TCR sequencing does not report specificity**: clonal sharing identifies *common ancestry*, not antigen; "tumor-reactive" is a proxy label throughout (TCR-sharing with terminal Tex)[r1].

## QC & Artifact Signals

- **Doublet removal changes clonotype bookkeeping**: Scrublet-based doublet removal was applied before clonotype calls, and a heterotypic doublet of two T cells can fabricate a spurious "shared" clonotype[r1].
- **Sample-level cell-count floors gate every analysis**: the NMF arm required **≥500 immune cells/patient (222 patients)**; the TCR arm retained **214 patients**; the survival arm **159 patients** — do not pool denominators[r1].
- **Harmony by sampleID is mandatory at this scale**: 234 patients were integrated with Harmony on sampleID before Leiden clustering; without it, patient/batch structure dominates and subtype proportions are not comparable[r1].
- **Small subset drops silently**: expanded TCR analyses depend on per-patient clonotype counts; cohorts with few recovered clones will produce unstable "# expanded clonotypes" metrics — note the denominator (expanded clonotypes per patient) when reusing numbers[r1].
- **FACS-enrichment asymmetry**: libraries came from **FACS live non-erythroid enrichment**, so the cell frame is CD45⁺/non-erythroid, not whole tissue — proportions are immune-only and cannot be converted to tumor-wide fractions[r1].

## Cross-modal Alignment

- **Annotation transfer**: CellTypist 1.6.3 label transfer plus AUCell signature scoring was used to name the 51 subtypes; a marker-only reimplementation of the Leiden clusters will not reproduce the subtype labels[r1].
- **Orthogonal protein layer**: FFPE **IHC** (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and **6-color mIF** (CD21, DC-LAMP, FOXP3, CCR8) with HALO quantification — the only protein-level confirmation for the `CCR8⁺ Treg` and `mature TLS` claims[r1].
- **TCR-to-state mapping is the key readout**: cells sharing a clonotype with expanded terminal Tex define the **Tex-relevant** set (see [[texp_fraction_prognostic_axis]]); expanded **CCR8⁺ Treg** clonotypes define the Treg risk axis (see [[ccr8_treg_clonal_expansion_risk]])[r1].
- **Bulk/external reuse is asymmetric**: the single-cell clonotype frame is not transferable, but derived *signatures* (Texp signature) transfer to bulk cohorts (OAK unresectable NSCLC OS; oral-cavity SCC neoadjuvant dataset)[r1].
- **Paired-chain requirement interacts with cell-state calls**: because Texp is defined by TCR sharing, a TCR arm failure silently removes cells from the Texp denominator — report both the clonotype frame and the full cell frame[r1].

## References

- [r1] Liu, Z., et al. (2025). A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer. Cell. 10.1016/j.cell.2025.03.018 | year: 2025 | if: 45.5 | weight: 45

## Notes

- **Extends the paired-5' paradigm** of the [[nsclc_anti_pd1_temporal_tracing_liu2021]] cohort (Liu 2021) from 47 temporally paired biopsies to a 234-patient neoadjuvant resection cohort — same assay family, larger scale, response endpoint (MPR/pCR) and RFS added[r1].
- Contrasts with [[scrna_10x_3p]], where 3' GEX is paired with TCR enrichment but V(D)J is captured by a separate enrichment rather than 5'-adjacent priming.
- Assay card for the **shared-clonotype tracing** vocabulary: see [[tcr_clonotype_tracing_shared_clonotypes]].
- **No pre-treatment sequencing biopsies**: post-treatment only, except 20 paired pre-treatment FFPE slides used for CCR8 IHC — pre/post clonal dynamics cannot be reconstructed in this cohort[r1].