---
id: drug2cell_druggable_target_scoring
type: assay
title: drug2cell — ChEMBL Drug-Target → Cell-State Druggability Scoring
modality: rna
aliases: [drug2cell, drug2cell (Teichmann lab), ChEMBL drug-target cell-state score, druggable target scoring]
---

# drug2cell — ChEMBL Drug-Target → Cell-State Druggability Scoring

> A Python package that maps **ChEMBL drug–target pairs** onto a single-cell/single-nucleus expression matrix to score **how druggable each cell state is**, then prioritises drugs by **ATC class**, **bioactivity**, and **clinical trial phase**[r1]. Applied here to the human cardiac atlas, it flagged the pacemaker cell's own ion channels as targets *and* surfaced **non-cardiac drugs with chronotropic liability**[r1].

## Detection Biases

- **Expression ≠ pharmacology**: the score is a weighted sum over drug-target transcripts in a state; a `+HCN4` state scores high for ivabradine whether or not the channel is functional, trafficked, or correctly isoform-matched[r1]. Treat output as a **hypothesis ranking**, not a mechanism.
- **State-resolution dependence**: scores are computed over **clusters/states**, so the result inherits the granularity of the clustering. In this atlas P cells only appear after **subclustering aCM/vCM clusters**, so a whole-heart run without subclustering would silently score "cardiomyocyte" and lose the target[r1].
- **Target catalogue breadth**: ChEMBL drug–target pairs are human-curated and biased toward **well-studied, established targets** (GPCRs, ion channels, kinases). Absent/neglected targets (e.g. `CLIC5`, `KCNK13`) score near zero because of database coverage, not biology[r1].
- **Atrial/nodal target bias by prevalence**: a target expressed in a *rare* state (SAN P cells are a small fraction of the atrium) contributes a small footprint to any whole-atlas average, so per-state instead of per-tissue aggregation is mandatory[r1]

## QC & Artifact Signals

- **Trial-phase / ATC confidence is part of the score, not decoration**: ATC class + highest clinical phase separates "approved cardiac drug" from "drug approved in another indication that happens to bind a cardiac channel" — the entire value of the method lies in this second group[r1]
- **Ambient / low-count expression can create false targets**: a low-level ambient transcript for a highly expressed non-cardiac gene yields a spurious druggability signal; require the target to pass the state's own expression cutoff[r1]
- **Donor-level replication**: the scored state must be present in multiple donors (here 25 donors) before a target is reported[r1]

## Cross-modal Alignment

- **RNA-only modality**: drug2cell consumes expression matrices only; the atlas's snATAC and Visium arms are not inputs. Pair it with [[cell2location_spatial_deconvolution_nmf]] to check whether the scored state physically occupies a niche, and with open-chromatin evidence ([[ccs_gwas_open_chromatin_pacemaker_enrichment]]) to check the target locus is actually accessible in that state[r1]
- **Functional readout required**: hiPSC-CM electrophysiology was the ground-truth check for this run — `HCN4/HCN1/GLP1R` expressed at mRNA + IF; **GLP-1 decreased peak-to-threshold time (positive chronotropy)** while **ivabradine increased Pk2Pk (negative chronotropy)**[r1]
- Shares the RNA detection-bias profile of [[snrna_seq]] when applied to nuclear data

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Reported cardiac output of this run** — P-cell targets: `HCN1/HCN4` (ivabradine), `CACNA1D`/`CACNA1G`/`CACNA1C`, `TRPV1`, `ADRB1/ADRB2`, `CHRM2`, `GLP1R`, `AGTR1`; flagged **non-cardiac chronotropes**: **liraglutide** (GLP-1 analogue) and **perampanel** (anti-epileptic, AMPA-receptor antagonist → cardiac AMPA/glutamate receptor axis)[r1]
- **Reading discipline**: "druggable in state X" is a *transcript-weighted ranking*; the liraglutide chronotropy result is the reason this assay is worth running at all — it converts a database join into a **drug-repositioning lead**[r1]
- Used in this atlas together with a custom **neural–GPCR CellPhoneDB module (>1,000 new LR pairs)** — the two modules share the same GPCR-centric blind spot and should be read together[r1]
- Companion: [[san_pacemaker_cell_hcn1_tbx3]] (the scored pacemaker state), [[av_node_pacemaker_cell_kcnk13]] (AVN-specific `KCNK13`, a database-sparse target)[r1]