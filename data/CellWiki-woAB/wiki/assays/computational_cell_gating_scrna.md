---
id: computational_cell_gating_scrna
type: assay
title: Computational Cell-Type Gating in scRNA-seq (marker-based inclusion/exclusion, e.g. CD3- / NCAM1+ or KLRF1+ NK gating, Scrublet doublet filtering)
modality: rna
aliases:
- in-silico gating
- computational gating
- marker-based gating
- digital gating
- Scrublet doublet filtering
- Scrublet
---

# Computational Cell-Type Gating in scRNA-seq

> Assigning a cell type **in silico** from the transcriptome — a positive marker requirement plus exclusion markers and doublet/QC filters — instead of surface-sorting cells up front. The gate is the analysis's de facto cell definition, so its blind spots become the atlas's blind spots.

## Detection Biases

- **Transcript dropout is read as marker negativity**: `NCAM1` (CD56), `FCGR3A` (CD16) and `KLRF1` are low-abundance in droplet 5′/3′ libraries (see [[scrna_10x_3p]]), so an inclusion gate on them **loses true-positive cells**, preferentially the most mature or the most stressed ones[r1].
- **`EOMES` is an unsafe NK marker**: shared with T cells and ILC1 — the Tang 2023 atlas uses **`KLRF1` (NKp80) preferentially over `EOMES`** for this reason[r2].
- **Negative gates are not evidence of absence**: `CD3D/CD3G/CD3E` negativity (`CD3⁻`) can follow from T-cell transcript dropout in a doublet or from ambient RNA dilution, and conversely NK↔NK-like-T doublets pass a per-gene threshold gate[r2].
- **Cluster-level, not cell-level, exclusion**: contaminating **B** (`CD19`, `MS4A1`), **myeloid** (`LYZ`, `C1QA`, `CD68`) and **epithelial** (`EPCAM`, `KRT18`/`KRT19`) clusters are removed after clustering; cells inside a "good" cluster that carry ambient contamination survive[r2].
- **Bias is tissue- and state-dependent**: the authors explicitly caveat that computational gating **may exclude some NK cells and that bias across tissue or developmental states is unassessed**[r2] — a pan-cancer gate calibrated on blood is not guaranteed to be unbiased in tumor or in immature states.

## QC & Artifact Signals

- **Base QC thresholds (Tang 2023)**: discard cells with **< 200 genes**, **> 10% mitochondrial UMI**, and **Scrublet `doubletScore` > 0.3**[r2].
- **Scrublet is a per-library, per-droplet call**: its threshold (`>0.3`) is a fixed heuristic; with heterogeneous public compendia the same cutoff applied across chemistries yields unequal doublet retention[r2].
- **Purity claimed indirectly**: purity is argued from **absence of an ILC signature** and **uniform `KLRF1` expression across subsets** — both are negative/consistency arguments, not a clonality or lineage-tracing proof[r2].
- **Non-NK lymphoid loss is asymmetric**: gating on `CD3⁻` removes NK-T and NK-like T cells wholesale (see [[cd8_nk_like_fgfbp2_cytotoxic]]) — a genuine biological boundary, but also the reason NK and NK-like T frequencies cannot be compared on the same denominator.
- **QC thresholds interact with the stress axis**: a `DNAJB1`/`HSPA1A`-high state ([[nk_tank_dnajb1_hsp40]]) carries elevated stress transcripts, so mitochondrial/UMI QC must be checked to confirm it is retained rather than filtered out[r2].

## Cross-modal Alignment

- **Protein validation is mandatory for gated states**: Tang 2023 confirms [[nk_tank_dnajb1_hsp40]] by mIF/flow (`CD56^dim CD16^hi HSP40⁺`) in liver cancer (6 HCC, 1 ICC) and adaptive NK MHC-II by flow in HCC — the transcript gate alone does not establish the phenotype[r2].
- **Digital gating vs sorted-cell atlases**: FACS-sorted `CD45⁺`/`CD3⁻` libraries (e.g. [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]]) set the denominator at the wet-lab gate; in-silico gating sets it after clustering — **proportions are not comparable across the two designs**[r2].
- **Marker vocabulary drift across atlases**: the same NK compartment is labelled `NK_CD16hi_FGFBP2` / `NK_CD16low_GZMK` in the NSCLC atlas ([[nk_cd56bright_cd16low]], [[nk_fgfbp2_cd16hi_cytotoxic]]) but `c1..c9` inside [[nk_cd56dim_cd16hi_cytotoxic]] and [[nk_cd56bright_cd16low]] here — reconcile on markers, not on label names[r2].
- Cross-modal gene/protein name mapping (`CD56`↔`NCAM1`, `CD16`↔`FCGR3A`, `NKp80`↔`KLRF1`) must be applied before comparing gates with protein panels (see [[cite_seq]])[r2].

## References

- [r1] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7
- [r2] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- **Reference implementation (Tang 2023)**: `CD3⁻` (`CD3D`/`CD3G`/`CD3E` absent) **and** `NCAM1⁺ or KLRF1⁺`; removal of B / myeloid / epithelial clusters; Scrublet `doubletScore > 0.3` discarded; `<200` genes and `>10%` mitochondrial UMI excluded[r2].
- Applies to [[pan_cancer_nk_atlas_tang2023]]; the gating step precedes [[bbknn_batch_integration]] in that pipeline.
- Lint note: this is an **analysis step**, not an antibody panel — record the marker list and the QC thresholds together, since the QC thresholds are what make the gate reproducible.
- **Always state the excluded lineages**: an NK gate keeps the lymphoid but silently reshapes the myeloid/B landscape; the same atlas could not be used to count B or myeloid cells.