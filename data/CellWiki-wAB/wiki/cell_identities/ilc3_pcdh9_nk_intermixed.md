---
id: ilc3_pcdh9_nk_intermixed
type: cell_identity
granularity: cell_state
title: ILC3 — PCDH9+ Small Cross-Tissue Cluster (Intermingled with NK; No Productive TCR Chains)
aliases:
- PCDH9+ ILC3
- ILC3
- ILC3 PCDH9
- PCDH9+ ILC
cl_id: CL:0001069
parent: immune_cell
confused_with:
- nk_cell
- cd8_t_mait_klrb1
- cd8_t_cell
core_signature:
  rna:
    pos:
    - PCDH9
    - RORC
    - IL7R
    - KIT
    neg:
    - CD3D
    - CD3E
    - TRAC
---

# ILC3 — PCDH9+ Small Cross-Tissue Cluster

> A **small** innate-lymphoid cluster distinguished by **`PCDH9`**, partly **intermingled with the NK compartment** (`FCGR3A(CD16)+` / `NCAM1(CD56)+` clusters), and containing **no productive TCR chains** in the paired TCR data — the atlas' positive criterion for an ILC rather than a T cell.

## Contexts

### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/TCR, 16 tissues, 12 organ donors, 357,211 QC-passed cells): +PCDH9[r1], +RORC[r1], +IL7R[r1], +KIT[r1], -CD3D[r1], -CD3E[r1], -TRAC[r1]
- **Cluster label**: the curated cross-tissue immune type `ILC3`; the cluster string is retained in `aliases`[r1]
- **Size and placement**: a **small** population, **partly intermingled with the NK clusters** (`FCGR3A+`/`NCAM1+`, two NK clusters resolved)[r1]
- **Key negative criterion**: **NK/ILC clusters contain no productive TCR chains** in the paired VDJ data — in contrast to the 50–60% single-productive-pair rate of the αβ T compartment[r1]
- **Marker logic**: `PCDH9` is the distinguishing marker separating this cluster from the NK clusters; the atlas does not split ILC3 into NCR+ vs LTi-like subsets[r1]
- **Neighbouring innate-like states**: γδ T (`Tgd_CRTAM+`, `ITGAD+`), the non-TCR-confirmable `Trm_Tgd` gut γδ population, and MAIT ([[cd8_t_mait_klrb1]]) sit in the same unconventional-lymphocyte region of the taxonomy[r1]
- **Innate compartment boundary**: innate lymphoid and NK cells are separated from T cells by the absence of productive TCR rearrangements, not by `CD3D` transcript dropout[r1]
- **Cohort caveat**: 6 donors uniform protocol vs 6 tissue-adapted protocol; critical-illness donors; no healthy-donor baseline for compartment comparisons; small clusters are the most exposed to per-donor sampling and QC filtering[r1]

## Distinguishing

- **vs [[nk_cell]]**: NK clusters are `FCGR3A(CD16)+` or `NCAM1(CD56)+` and cytotoxic (`GNLY`/`NKG7`/`KLRF1`/`NCR1`); this ILC3 cluster is `PCDH9+` and the TCR data show no productive chains in either compartment — the split is `PCDH9+` vs the NK marker clusters, with acknowledged partial intermingling[r1].
- **vs [[t_cell]] / [[cd8_t_cell]]**: T cells retain `CD3D`/`CD3E`/`TRAC` and productive αβ or γδ chains; ILC3 has neither, so `CD3` negativity must be checked with the VDJ result rather than transcript dropout alone[r1].
- **vs [[cd8_t_mait_klrb1]]**: MAIT carries a productive `TRAV1-2` αβ pair and `SLC4A10`; ILC3 has no productive TCR chains and `PCDH9`[r1].
- **Intermingling is a real annotation hazard**: `PCDH9+` cells sit inside/near NK clusters, so a pure clustering-based call will split this population between the NK and ILC labels.

## Annotation Pitfalls

- **Boundary artefact, not a lineage split**: the authors describe the ILC3 population as **partly intermingled with NK**, so per-donor ILC3 counts are unstable and any "ILC3 proportion" is a clustering-threshold statement[r1].
- **Absence of TCR chains ≠ absence of TCR transcripts**: NK/ILC clusters can show low germline TCR transcript reads; the call rests on **no productive rearrangement**, which requires the paired VDJ data to be available for the droplet[r1].
- **`PCDH9` is a protocadherin, not an ILC-specific gate**: it was reported here as the discriminator within this atlas' clustering; it has no established ILC3-restricted function — do not port `PCDH9+` to external datasets as a validated ILC3 marker[r1].
- **No lineage-defining marker panel was validated orthogonally**: unlike the atlas' Aire migDC claim (smFISH) or the CRTAM protein claim (TCR stimulation), the ILC3 call carries no dedicated flow/IF validation in this study[r1].
- **ILC1/ILC2 are not annotated here**: only an `ILC3` type is curated; absence of ILC1/ILC2 clusters does not mean they are absent from these tissues[r1].
- **Small-cluster sampling**: ILC3 is a low-abundance population recovered per donor; a donor-level absence may be sampling, and the acuity/protocol confounds (6/12 tissue-adapted; critical-illness donors) apply directly[r1].
- **Cluster string must not leak into `id`**: `ILC3` belongs in `aliases`[r1].
- **Annotation transfer**: this type is one of the 41 curated cross-tissue immune types folded into the 101-label [[celltypist_logistic_regression_annotation]] reference, where a small training representation bounds classifier performance[r1].

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Parent set to [[immune_cell]] (innate lymphoid branch) because the T-cell anchors are explicitly excluded by the absence of productive TCR chains.
- The productive-TCR-absent criterion is also the atlas' basis for placing NK/ILC apart from T cells[r1].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].