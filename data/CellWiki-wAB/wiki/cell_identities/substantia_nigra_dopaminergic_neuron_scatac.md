---
id: substantia_nigra_dopaminergic_neuron_scatac
type: cell_identity
granularity: cell_type
title: Substantia Nigra TH+ Dopaminergic Neuron (Corces 2020 scATAC cluster 7)
aliases: [SN DA neuron, Substantia nigra dopaminergic neuron, neuronal cluster 7, TH+ dopaminergic subset, SUNI DA neuron, DA neuron]
cl_id: CL:0000700
parent: neuron
confused_with: [striatopallidal_msn_striatonigral_reference, neuron, oligodendrocyte]
core_signature:
  chromatin:
    motifs: [SPI1, SOX10, HES1]
    open: [TH, SLC6A3, DDC]
---

# Substantia Nigra TH+ Dopaminergic Neuron (Corces 2020 scATAC cluster 7)

> The **only neuronal subtype restricted to the substantia nigra (SUNI)** in the Corces 2020 postmortem human brain scATAC-seq reference; recovered as neuronal sub-cluster 7 and refined to an `TH+` subset of **N = 403 cells from 2 SUNI donors**. Despite this being the cell type lost in Parkinson's disease, its peak set shows **no significant PD (or AD) heritability enrichment** by LDSC[r1].

## Contexts

### Homo sapiens · Substantia Nigra (cognitively healthy adult, postmortem)
- **Chromatin** (`10x scATAC-seq v1`, ArchR iterative LSI + Harmony, neuronal sub-clustering N = 21,116 → 30 neuronal clusters): cluster 7 resolves as the **only SUNI-specific** neuronal cluster; refined `TH+` dopaminergic subset **n = 403 cells across 2 donors**[r1]
- **Gene-activity** (`MAGIC`-imputed gene scores): +TH[r1], +SLC6A3[r1], +DDC[r1] — the dopaminergic synthesis/transport program used to name the cluster; accessibility, not mRNA, is the primary readout[r1]
- **Motif / footprint**: motif:SPI1[r1], motif:SOX10[r1], motif:HES1[r1] — the cluster-level footprint repertoire reported by the chromVAR/ArchR analysis[r1]
- **Regional specificity is the defining feature**: 13 of the 24 broad clusters in this atlas are region-specific; within the neuronal sub-clustering, cluster 7 is the sole one whose cell membership is essentially confined to SUNI (midbrain, red-nucleus level) rather than shared with isocortex / hippocampus / striatum[r1]
- **Sample-size caveat**: the refined `TH+` set (n = 403, 2 donors) is far below the depth needed for donor-stratified or sex-stratified analysis; the study itself notes sex-segregated clustering was underpowered[r1]
- **Disease relevance**: `TH+` substantia nigra dopaminergic neurons are the cell type lost in PD, yet this atlas reports **no significant PD heritability enrichment in the cluster-7 peak set** — in this cognitively healthy reference the inherited-risk signal localises to non-neuronal elements (microglia, oligodendrocyte) rather than to DA-neuron enhancers[r1]. **Anno pitfall**: the site of disease and the site of heritability enrichment are *not* the same compartment in this reference — do not cite the DA-neuron cluster as the PD-risk element carrier. See [[microglia_ad_pd_risk_element_spi1]] and [[oligodendrocyte_picalm_regulatory_niche]][r1].

## Distinguishing

- **vs striatal MSN chromatin** ([[striatopallidal_msn_striatonigral_reference]], same atlas): the MSN clusters (broad cluster 2 majority; neuronal sub-clusters 11–12 striatopallidal, 21 striatonigral) are `GAD2+ SLC32A1+` inhibitory with `PPP1R1B`/DARPP32 accessibility and are **striatum-restricted**, whereas cluster 7 is SUNI-restricted and `TH+`[r1].
- **vs excitatory neurons** (broad clusters 1, 3, 4): `SLC17A6`/`SLC17A7`-anchored, cortical; not midbrain dopaminergic[r1].
- **vs the pan-neuronal program** ([[neuron]]): pan-neuronal markers (`NEFL`, `RBFOX3`, `VGF`, `GRIN1`) are shared across all neuronal clusters and therefore **cannot** separate cluster 7 from any other neuron — the discriminator is regional membership (SUNI) plus the dopaminergic accessibility program[r1].
- **Cluster resolution caveat**: cluster 7 was resolved only after re-clustering the neuronal compartment (N = 21,116). In the 24-cluster broad annotation the DA neurons are not individually resolved — do not look for a "cluster 7" in the broad-cluster numbering[r1].

## Annotation Pitfalls

- **Region-of-origin, not marker, is the strongest evidence here**: bulk region-specific peaks largely reflect the most abundant cell type in that region — a confound the study explicitly acknowledges. A "SUNI-specific peak" is therefore *not* automatically a dopaminergic-neuron peak; single-cell assignment is what separates the two[r1].
- **Do not interpret absent PD enrichment as refutation**: the peak set of this cluster is derived from 403 cells / 2 donors in a **cognitively healthy** cohort, i.e. the disease-relevant (neuromelanin-laden, aged, PD-at-risk) DA neurons were never sampled in an affected state. LDSC non-enrichment in a healthy reference is a power/cell-number caveat, not evidence that DA-neuron regulation is irrelevant to PD[r1].
- **ATAC is not transcription**: this cluster's identity rests on chromatin accessibility and MAGIC-imputed gene activity scores, not on measured `TH` mRNA or TH protein; a `TH`-negative call in scATAC must not be read as a non-dopaminergic neuron[r1].
- **Tier framework does not rescue power**: only 9,707 AD/PD GWAS SNPs (3,245 AD across 44 loci; 6,496 PD across 86 loci) entered the tiered framework, and Tier 1 requires TF-motif disruption (gkm-SVM) and/or allelic imbalance (RASQUAL), both of which need sufficient cells. Cluster-7-level Tier-1 calls are therefore sparse. See [[ad_pd_gwas_non_coding_variant_tier_framework]][r1].

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Greenleaf, W. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. 10.1038/s41588-020-00721-x | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000700` (dopaminergic neuron); lineage `parent: neuron` (`CL:0000540`), with tissue-restricted DA subtype semantics captured on this page[r1].
- **Naming provenance**: the manuscript does not assign a biological name beyond "neuronal cluster 7"; the descriptive id follows the CellWiki rule of stripping single-paper cluster numbers while keeping `cluster 7` and the `TH+` subset label in `aliases`[r1].
- **Assay provenance**: the single-cell layer is 10x scATAC-seq v1 with ArchR iterative-LSI + Harmony integration, Seurat clustering and MAGIC gene-activity imputation; the bulk arm is Omni-ATAC (39 donors, 7 regions, 186,559 reproducible peaks), and H3K27ac HiChIP (6 regions, 833,975 predicted interactions, 40% reproducible) supplies the 3D layer used to assign Tier-2 target genes[r1]. Companion static assay cards: [[scatac_seq_archr_harmony]], [[omniatac_bulk_atac_seq]], [[hichip_h3k27ac]] (to be created in this batch)[r1].
- **Do not transfer to mouse**: the DA-neuron program reported here is a human postmortem scATAC accessibility observation; mouse substantia nigra / VTA DA taxonomies are not interchangeable with this cluster[r1].
- **Cross-reference for the disease-signal asymmetry**: the inheritance signal in this reference is carried by [[microglia_ad_pd_risk_element_spi1]] (only cell type with significant AD heritability enrichment) and [[oligodendrocyte_picalm_regulatory_niche]] (PICALM / KCNIP3–MAL elements); the DA-neuron cluster is the anatomical site of PD, not the heritability-enriched compartment[r1].