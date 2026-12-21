---
id: human_heart_sci_atac_snrna_hocker2021
type: context
title: Adult Human Heart Chamber-Stratified sci-ATAC-seq + snRNA-seq Atlas (Hocker 2021)
species: Homo sapiens
tissue: Heart
uberon_id: UBERON:0000948
aliases: [Hocker 2021 heart, humanheart snATAC, catlas human heart, Cardiac cell type-specific gene regulatory programs 2021]
conditions: [normal, dcm]
---

# Adult Human Heart Chamber-Stratified sci-ATAC-seq + snRNA-seq Atlas (Hocker 2021)

> Paired single-nucleus chromatin accessibility + nuclear transcriptome atlas of the **healthy adult human heart**, sampled across all four chambers (LV/RV/LA/RA) from 4 non-failing donors. Designed to resolve **chamber-restricted (atrial vs ventricular) gene regulatory programs** and to connect cell-type-specific cCREs to cardiovascular GWAS heritability[r1].

## Study Design & Sampling

| Modality | Platform | Chambers (n datasets) | Yield | Key QC |
|---|---|---|---|---|
| **snATAC-seq** | [[sci_atac_seq_polyploid_nucleus_workflow]] (combinatorial barcoding) | 4 LV, 4 RV, 3 LA, 2 RA | **79,515 nuclei**; median 2,682 fragments/nucleus | ≥1,000 unique fragments; TSS enrichment ≥7; Scrublet (2-component GMM)[r1] |
| **snRNA-seq** | [[snrna_seq]] (10x Chromium 3′) | 2 LV, 2 RV, 2 LA, 1 RA | **35,936 nuclear transcriptomes**; median 2,184 UMIs / 1,286 genes | 500–4,000 genes/barcode; mito >5% removed; DoubletFinder[r1] |

- **Donors**: 4 adult hearts with no known cardiovascular disease; per-donor **Harmony** regression to remove donor/batch structure[r1].
- **Polyploid nuclei retained (2–8n)**: required because human cardiomyocyte nuclei are frequently polyploid — dropping them systematically destroys the cardiomyocyte compartment[r1].
- **Two-round clustering**: SnapATAC/Nyström spectral embedding (5-kbp bins, MNN batch correction) → round-1 modularity Leiden → round-2 [[classic_potts_model_rare_population_preservation]] (resolution-limit-free, keeps rare clusters)[r1].
- **Cross-modal concordance**: **93%** agreement between snATAC and snRNA annotations via Seurat label transfer (`FindTransferAnchors`/`TransferData`; gene activity from promoter +2 kb)[r1].
- **Portal**: http://catlas.org/humanheart [r1].

## Spatial Compartments

- **Atrial myocardium (LA / RA)**: [[atrial_cardiomyocyte]] — the atrial regulatory program (`NPPA`/`MYH6`/`KCNJ3`/`MYL7`), TBX5-centered[r1].
- **Ventricular myocardium (LV / RV)**: [[ventricular_cardiomyocyte]] — `MYH7`/`HEY2`/`MYL2`/`IRX4`; near-identical chromatin between RV and LV (only 101 DA cCREs)[r1].
- **Endocardium / valvular-adjacent lining**: [[cardiac_endocardial_cell_nrg3_npr3]] — `NRG3`/`NPR3`, not resolved from vascular endothelium in snATAC[r1].
- **Vascular / mural compartment**: [[endothelial_cell]] (`VWF`, `EGFL7`), [[cardiac_pericyte_acta2_tagln_low]] (`ACTA2`/`TAGLN`-low), arterial smooth muscle (`GJA4`, `TAGLN`, `ACTA2`)[r1].
- **Interstitium / ECM**: [[fibroblast]] (`DCN`, `LUM`, `TCF21` motif); [[cardiac_myofibroblast_myh10_mesenchymal]] (`MYH10`) not resolved from SMC in snATAC[r1].
- **Immune / adipose / neural**: [[macrophage]] (`CD163`, `MS4A6A`, SPI1-exclusive), [[lymphocyte]]-like (`IL7R`, `THEMIS`), adipocyte (`ADIPOQ`, `CIDEA`), neural/Schwann-like (`NRXN3`, `GPM6B`)[r1].

## Cell Roster

### normal
- **Cardiomyocyte**: [[atrial_cardiomyocyte]], [[ventricular_cardiomyocyte]] (both resolved in snATAC; 12 snRNA clusters collapse onto 9 snATAC clusters)[r1]
- **Endothelial / endocardial**: [[endothelial_cell]] (resolved), [[cardiac_endocardial_cell_nrg3_npr3]] (**unresolved** — submerged in the EC cluster)[r1]
- **Mesenchymal**: [[fibroblast]], arterial smooth muscle cell, [[cardiac_pericyte_acta2_tagln_low]], [[cardiac_myofibroblast_myh10_mesenchymal]] (**unresolved** — submerged in the SMC cluster)[r1]
- **Immune**: [[macrophage]] (`SPI1` motif exclusive to this cluster), [[lymphocyte]][r1]
- **Other**: cardiac adipocyte, nervous/Schwann-like cell[r1]

### dcm
- **Bulk H3K27ac intersection (18 DCM vs 18 healthy LV)**: 4,406 increased-activity and 3,101 decreased-activity LV enhancers were mapped back onto this single-cell atlas — 45% of increased enhancers are fibroblast-accessible, 67% of decreased enhancers are cardiomyocyte-accessible; **see the compositional-shift caveat** in [[dcm_hf_enhancer_remodeling_compositional_caveat]][r1]
- **No HF GWAS heritability enrichment** in any cardiac cell type (power-limited by locus count)[r1]

## Annotation Pitfalls

- **snATAC non-resolution is not absence**: two identities present in snRNA ([cardiac_endocardial_cell_nrg3_npr3], [[cardiac_myofibroblast_myh10_mesenchymal]]) are not separated by snATAC — sparsity, and deliberately conservative clustering, submerge them in sibling clusters. Do not treat the 9-cluster snATAC partition as the full taxonomy[r1].
- **Chamber composition is not chamber program**: donor/chamber **cell composition variance is large**, which is the paper's own stated rationale for using single-cell rather than bulk chromatin when calling chamber-specific regulation[r1].
- **Motif P-values in figures are uncorrected** (hypergeometric) — treat the 231 chromVAR motif signatures as a ranked candidate dictionary, see [[cardiac_cell_type_tf_motif_dictionary_231]][r1].
- **Bulk-vs-single-cell intersection inherits composition confounding** — any "cell-type-X enhancer" claim derived from bulk H3K27ac must be read against cell-proportion changes[r1].
- **Ventricle symmetry is a real result, not a power artifact**: only 101 RV-vs-LV DA cCREs against 12,962 LA-vs-LV — see [[chamber_da_ccre_asymmetry_atrial_ventricular]][r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- **Relationship to sibling cardiac contexts**: this page is a **parentless context** and is deliberately distinct from **Litviňuková 2020** (whole-heart cell taxonomy, snRNA-only, no chromatin) and **Kanemaru 2023** (spatial/niche-resolved, Multiome + Visium). Hocker 2021 contributes a **chamber-stratified chromatin regulatory layer**, not a new cell-type taxonomy[r1].
- Companion feature pages produced by this atlas: [[chamber_da_ccre_asymmetry_atrial_ventricular]], [[gata_combinatorial_code_cardiac_chambers]], [[cardiac_cell_type_tf_motif_dictionary_231]], [[kcnh2_intronic_af_enhancer_rs7789146]], [[dcm_hf_enhancer_remodeling_compositional_caveat]], [[classic_potts_model_rare_population_preservation]].
- Companion assay pages: [[sci_atac_seq_polyploid_nucleus_workflow]], [[cell_type_stratified_ldsc_gwas_enrichment]], [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]].
- **287,415 consensus cCREs** (union MACS2 peaks, blacklist-filtered) across the 9 snATAC clusters, covering **4.7% of the genome**; 67% overlap prior genome-wide cCRE annotation and recover 98.6% / 95.4% of two prior bulk heart enhancer sets; 75% are ≥2 kbp from an annotated promoter[r1].