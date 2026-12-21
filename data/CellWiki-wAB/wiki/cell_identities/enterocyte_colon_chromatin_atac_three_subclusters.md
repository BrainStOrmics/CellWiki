---
id: enterocyte_colon_chromatin_atac_three_subclusters
type: cell_identity
granularity: cell_type
title: Colon Epithelial Chromatin States — 3 Colon Clusters and 2 Goblet Clusters (colon vs small-intestine) plus Small-Intestine Enterocyte Cluster
aliases: [GI epithelium chromatin clusters, colon epithelial cluster, small-intestine enterocyte cluster, goblet (colon) chromatin cluster, goblet (small intestine) chromatin cluster, zhang2021 GI epithelial cluster]
cl_id: CL:0000584
parent: intestinal_enterocyte
confused_with: [colonocyte, intestinal_goblet_cell, colon_best4_enterocyte_otop2_otop3_ca7, intestinal_tuft_cell, intestinal_paneth_cell]
core_signature:
  rna:
    pos: [EPCAM, CDH1, KRT8, KRT18, CDX2]
    neg: [PTPRC, PECAM1, COL1A1]
  chromatin:
    motifs: [CDX2, HNF4A, FOXA1, KLF4]
---

# Colon Epithelial Chromatin States (Atlas Chromatin Clusters)

> GI-epithelium arm of the 30-tissue adult chromatin atlas: the epithelial compartment resolves into **3 colon epithelial clusters**, **1 small-intestine enterocyte cluster**, and **2 goblet clusters separated by colon vs small-intestine origin** — i.e. in accessibility space the *gut epithelium itself* splits along the **colon ↔ small-intestine developmental axis**, not along tissue-donor identity[r1]. This page records **chromatin-level cluster identity**; the transcript-level enterocyte/goblet identities live on [[intestinal_enterocyte]], [[intestinal_goblet_cell]] and [[colon_best4_enterocyte_otop2_otop3_ca7]].

## Contexts

### Homo sapiens · Colon (adult, postmortem GTEx/ENTEx) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq`, SnapATAC two-round clustering): GI epithelium is one of the major groups in round 1 and splits into subclusters in round 2; the colon arm contributes **3 colon epithelial clusters** + the **colon-origin goblet cluster**[r1].
- **Chromatin** (`sci-ATAC-seq`): cluster marker calls come from **promoter accessibility** used as a gene-activity proxy (no RNA readout in this assay), with PanglaoDB markers as the annotation reference[r1].
- **Chromatin** (`sci-ATAC-seq`, cCRE restriction): the **GI-epithelium-restricted cCRE** that harbours rs16940186 is open in exactly this set of GI clusters — colon epithelial clusters, the small-intestine enterocyte cluster and the goblet clusters (see [[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]])[r1].
- **Composition** (`cCRE accessibility`): the epithelium carries the **ulcerative-colitis GWAS enrichments nominal at P < 0.02** in colon epithelial cells — the gut-arm example of the atlas GWAS mapping (see [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]])[r1].

### Homo sapiens · Small intestine (adult, postmortem GTEx/ENTEx) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq`): **1 small-intestine enterocyte cluster**, separable from the 3 colon epithelial clusters[r1].
- **Chromatin** (`sci-ATAC-seq`, goblet split): the goblet lineage yields **2 clusters, one colon-origin and one small-intestine-origin** — the cleanest single demonstration in this atlas that goblet identity splits on **regional origin** rather than on donor[r1].
- **Chromatin** (`sci-ATAC-seq`, rare gut types): the rarest epithelial populations surviving the two-round clustering are **enterochromaffin 0.060%**, **tuft 0.050%** and **Paneth 0.045%** of nuclei — these are not subclusters of the clusters on this page but separate rare gut types, recovered because the second clustering round preserves rare populations (see [[two_round_hierarchical_snatac_clustering]])[r1].

### Homo sapiens · Colon & Small intestine (fetal, reprocessed Domcke 2020 arm) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq`, reprocessed with identical QC/clustering): the fetal arm yields the corresponding GI epithelial clusters and is integrated with the adult arm, giving **222 combined cell types** and **1,154,611 cCREs** (14.8% of the genome) — see [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]][r1].
- **Chromatin** (`cCRE` cross-life-stage): gut epithelium sits on the **conserved** side of the fetal–adult divergence axis, unlike neuron/glia/skeletal myocyte (see [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]])[r1].

### Homo sapiens · Multiple tissues (adult + fetal, atlas-scale) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq`, lineage tree): the motif-based lineage tree places GI epithelium in its own motif-enriched branch, separated from other epithelial lineages (see [[tf_motif_module_master_regulator_dictionary_zhang2021]])[r1].
- **Chromatin** (`gene-activity proxy`, promoter accessibility): epithelial assignment rests on promoter-accessibility gene-activity scores for the pan-epithelial gate `+EPCAM`, `+CDH1`, `+KRT8`, `+KRT18` and the gut-lineage TF `+CDX2`, with the mesenchymal/endothelial/immune exclusion `-COL1A1`, `-PECAM1`, `-PTPRC`[r1].
- **Chromatin** (`motif`, chromVAR-style motif accessibility): the GI epithelial clusters' accessible cCREs are enriched for **CDX2** (gut-lineage), **HNF4A** and **FOXA1** motifs — the `FOXA`/`HNF4A` program is consistent with an absorptive enterocyte read, and `FOXA` accessibility is shared with the goblet arm[r1].
- **Coverage** (`ENCODE bulk DNase-seq` correlation): GI epithelial clusters are among the 111 adult cell types of which **44 show no significant correlation with any ENCODE bulk DNase-seq biosample** — bulk chromatin references cannot substitute for single-cell epithelial cCREs (see [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]])[r1].

## Distinguishing

- **vs [[colonocyte]]**: this page's 3 colon epithelial clusters are **chromatin-space (sci-ATAC-seq) clusters**, annotated through promoter accessibility; a `colonocyte` call from expression data is not automatically the same object. Cross-modal transfer between the two is **not** provided by the paper[r1].
- **vs [[intestinal_goblet_cell]]**: the 2 goblet clusters here are the **chromatin** counterparts of the goblet lineage and are split **by regional origin (colon vs small intestine)**; the expression-defined goblet page instead splits immature (`KLK1`/`RETNLB`/`CLCA1`) vs mature (`MUC2`/`TFF1`/`SYTL2`) states. **Different axis, different modality — do not merge the two partitions**[r1].
- **vs [[colon_best4_enterocyte_otop2_otop3_ca7]]**: the BEST4+/OTOP2+ absorptive side-branch was defined in expression and protein (snRNA/CODEX) space; this atlas provides **accessibility only**, so BEST4+ cells are not separately recovered/validated here — absence on this page is **not** evidence of absence[r1].
- **vs [[intestinal_tuft_cell]] / [[intestinal_paneth_cell]]**: tuft (0.050%) and Paneth (0.045%) are **separate rare gut types** in the same atlas run, not subclusters of the colon epithelial clusters[r1].
- **vs tissue-restricted epithelial types elsewhere in the atlas**: thyroid follicular cells, lung pneumocytes and hepatocytes each appear in **exactly one tissue**, whereas the GI epithelium is the counter-example — one epithelium spanning two anatomically distinct organs with a shared cCRE lexicon (the rs16940186 cCRE is open across colon clusters, enterocytes and goblet cells alike)[r1].

## References

- [r1] Zhang, K., Hocker, J. D., Miller, M., Hou, X., Chiou, J., Poirion, O. B., ... & Ren, B. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001.e19. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Modality caveat**: sci-ATAC-seq is **accessibility-only** — no RNA, histone mark, methylation, 3D conformation, TF occupancy or spatial readout. All epithelial annotation on this page is therefore **promoter-accessibility-as-gene-activity-proxy** plus PanglaoDB marker reference; it is not a transcript-level identity claim[r1].
- **Cluster-count caveat**: "3 colon epithelial clusters / 1 small-intestine enterocyte cluster / 2 goblet clusters" counts **chromatin clusters**, produced by two-round hierarchical clustering (30 major groups → 111 cell types) of 615,998 adult nuclei across 30 tissues; the GI epithelium is a small fraction of that total, so per-cluster nucleus counts are not reported here[r1].
- **`cl_id` 说明**: `CL:0000584` (enterocyte) is borrowed as an ontology anchor; `parent: intestinal_enterocyte`. This page is a **multi-cluster chromatin record** (covering colon epithelial + small-intestine enterocyte + goblet clusters), not a single CL term.
- **Regional axis is the dominant partition**: in accessibility space the goblet lineage splits colon vs small intestine; this is the same colon ↔ small-intestine axis seen in expression atlases, but **recovered without any expression data** — supporting the view that regional identity of gut epithelium is imprinted in the regulatory lexicon[r1].
- **Goblet TF motifs**: the goblet clusters' motif program includes `KLF4` and `FOXA` family accessibility, consistent with the goblet-regulator role of `KLF4`; note `KLF4` is **not** goblet-exclusive in chromatin and should not be used as a single-gene gate[r1].
- **Rare-type percentages are atlas-wide**: enterochromaffin 0.060%, tuft 0.050%, Paneth 0.045% are proportions of **all high-quality adult nuclei** (615,998), not of gut epithelium[r1].
- **Donor eligibility**: donors excluded metastatic cancer and chemotherapy within 2 years; postmortem GTEx/ENTEx tissue. Gut-specific postmortem autolysis effects on epithelial nuclei were **not** separately quantified[r1].
- **Related pages**: [[adult_30_tissue_sciatac_atlas_zhang2021]] (adult arm), [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] (fetal arm), [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]] (assay), [[two_round_hierarchical_snatac_clustering]] (clustering), [[cell_type_restricted_ccre_entropy_framework]] (restricted cCRE framework), [[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]] (GI-restricted cCRE case).