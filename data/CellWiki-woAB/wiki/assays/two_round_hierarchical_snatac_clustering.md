---
id: two_round_hierarchical_snatac_clustering
type: assay
title: Two-Round Hierarchical Clustering of Chromatin Accessibility (30 major groups → 111 cell types)
modality: chromatin
aliases: [two-round clustering, hierarchical snATAC clustering, coarse-then-subcluster, SnapATAC two-round clustering, 30 major groups 111 cell types]
---

# Two-Round Hierarchical Clustering of Chromatin Accessibility

> A **hierarchical clustering protocol for single-nucleus chromatin accessibility**: a coarse first round partitions ~1.3 M nuclei into **30 major groups**, then a second round **subclusters within each group** to reach **111 cell types** in the adult arm (and 111 in the fetal arm). **22/30 (73%)** of the major groups split further; the scheme is what makes rare gut populations detectable[r1].

## Protocol Architecture

- **Round 1 (coarse)**: cluster all nuclei at low resolution on the SnapATAC embedding → **30 major groups**. Round 1 is what makes the second round computationally tractable and keeps a global reference frame for cross-tissue comparison[r1].
- **Round 2 (within-group)**: re-cluster **within each major group** at higher resolution, with the group as the feature/context boundary rather than the whole atlas → **111 cell types** total[r1].
- **Split rate**: **22 of 30 (73%)** major groups subdivide; the remaining 8 are homogeneous at this depth[r1].
- **Engine**: [[sci_atac_frozen_tissue_pan_tissue_workflow]] — SnapATAC on 5-kbp bins with batch correction; the same scheme is applied to the adult 30-tissue arm and the reprocessed fetal 15-tissue arm so the two are comparable[r1].
- **Annotation of round-2 clusters**: promoter accessibility as a gene-activity proxy plus PanglaoDB marker sets — no expression modality in the workflow[r1].
- **Why not a flat partition**: a single global resolution can either merge tissue-restricted types into a pan-organ group or fragment a large compartment; the two-round scheme lets each lineage be resolved at the resolution it actually supports[r1].

## Detection Biases

- **Rare-population recovery is the point, and it is quantifiable here**: the rare gut populations recovered after subclustering are **enterochromaffin 0.060%**, **tuft 0.050%** and **Paneth 0.045%** of nuclei[r1]. A flat clustering at the resolution that yields 111 cell types would be expected to swallow these into the goblet/endocrine neighbourhood.
- **Asymmetric resolution across groups**: because resolution is set per group, two clusters from *different* major groups are **not** equally resolved and their separations are not on a common scale[r1].
- **The 8 unsplit groups are not proven homogeneous**: no split at this depth is a power statement, not evidence of a single regulatory program[r1].
- **Subclustering can also oversplit**: a group that contains an accessibility continuum (a maturation axis, an activation gradient) can be cut into arbitrary pieces — check the DA cCRE count between sibling clusters before calling them distinct types[r1].
- **Composition claims inherit the nuclear denominator**: proportions such as "0.060% of nuclei" are nuclear fractions from postmortem frozen tissue, not organismal abundances[r1].
- **Depth-driven asymmetry**: with median 2,822 fragments/nucleus, a small cluster's cCRE support is aggregate-only, so a round-2 split with thin cCRE support should be treated as provisional[r1].

## QC & Artifact Signals

- **Split rate as a QC readout**: 22/30 major groups splitting is the expected shape; a run where nearly every group splits (or nearly none does) points at a resolution/graph problem rather than biology[r1].
- **Cluster-count stability**: the productive check is whether a round-2 cluster carries its own **differential-accessibility cCRE set** against its sibling — the atlas's downstream layers (restricted cCREs, CRMs, motif dictionaries) are built per round-2 cluster, so a cluster without unique accessible signal does not survive downstream[r1].
- **Batch correction before, not after**: 30 organs × many donors pooled in one graph; batch correction inside the SnapATAC embedding precedes both rounds[r1].
- **Cross-arm consistency**: the fetal arm was subjected to the **same** two-round scheme, which is what allows cluster-level fetal-vs-adult comparison at all[r1].
- **Not the same scheme as the cardiac atlas**: the heart atlas used round-1 modularity Leiden → round-2 **constant Potts model** to defeat the resolution limit (see [[classic_potts_model_rare_population_preservation]]). Both are two-round, but the objective differs — cluster labels are **not** comparable across the two atlases[r1].

## Cross-modal Alignment

- **Hierarchy survives transcription-free annotation**: round-1 groups correspond to broad lineage compartments that are recoverable on **promoter accessibility alone**, which is what makes the atlas usable for GWAS cell-type enrichment without any expression arm[r1].
- **Downstream consumers of the hierarchy**: cell-type-restricted cCRE entropy → [[cell_type_restricted_ccre_entropy_framework]]; CRM inference across 222 cell types; per-cell-type TF motif dictionaries → [[tf_motif_module_master_regulator_dictionary_zhang2021]]; stratified LDSC cell-type–trait enrichment → [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]]; ABC distal linkage → [[abc_activity_by_contact_promoter_capture_hic_linkage]].
- **A cluster label is a granularity claim**: use round-1 labels for cross-tissue comparison and round-2 labels for within-lineage discrimination — mixing the two is the most common annotation error with a hierarchical atlas[r1].
- **Sibling scheme in the same atlas family**: [[sci_atac_frozen_tissue_pan_tissue_workflow]] for the upstream nuclei work; [[scatac_seq]] for the general sparsity behaviour that motivates hierarchical clustering in the first place.

## References

- [r1] Zhang, K., Wu, S., Zhang, Z., Zhang, L., Zhang, K., ... & Zhang, M. Q. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Companion contexts**: [[adult_30_tissue_sciatac_atlas_zhang2021]] (30 major groups → 111 cell types) and [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] (same scheme, 111 fetal cell types).
- **Companion assay pages**: [[sci_atac_frozen_tissue_pan_tissue_workflow]], [[abc_activity_by_contact_promoter_capture_hic_linkage]].
- **Contrast page**: [[classic_potts_model_rare_population_preservation]] — the heart atlas's two-round scheme uses a constant Potts model in round 2 instead of within-group re-clustering; treat the two as different protocols.
- **Transferable rule**: when a rare population is reported absent from a chromatin atlas, check both the **clustering objective** and the **round** before reading absence as biology[r1].