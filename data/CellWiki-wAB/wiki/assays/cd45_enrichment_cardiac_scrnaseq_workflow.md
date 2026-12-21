---
id: cd45_enrichment_cardiac_scrnaseq_workflow
type: assay
title: Complementary Cell/Nucleus Library Design with CD45+ Enrichment (snRNA-seq for CM; scRNA-seq for EC/immune)
modality: multiome
aliases: [CD45+ enrichment cardiac workflow, complementary cell/nucleus library design, heart cell+nucleus dual library, 3-library cardiac design]
---

# Complementary Cell/Nucleus Library Design with CD45⁺ Enrichment

> A **three-library, 10x Chromium 3′** design in which one tissue is sampled three ways and the three libraries are read against each other: **whole-tissue nuclei** (unbiased, the only route to cardiomyocytes), **whole-tissue cells** and **CD45⁺-magnetically-enriched cells** (deep immune compartment)[r1]. The central design constraint is **modality-stratified recovery bias** — no single library gives a valid composition estimate of the heart.

## Detection Biases

- **Whole-tissue nuclei (snRNA-seq, n = 363,213)** — the *only* route to **cardiomyocytes**: droplet whole-cell workflows exclude cells of diameter ≥ 40 µm, so the largest parenchymal compartment of the heart is invisible to cell-based libraries[r1]. Unbiased with respect to size-driven loss, but **under-recovers endothelial cells and leukocytes** relative to whole-tissue cells[r1].
- **Whole-tissue cells (scRNA-seq, n = 45,870)** — enriches **endothelium and immune** populations; contains **no cardiomyocytes** by construction[r1].
- **CD45⁺-enriched cells (n = 78,023)** — magnetic enrichment for the immune compartment, yielding **21 immune states** (13 myeloid + 8 lymphoid) that the unbiased libraries alone cannot resolve. Frequency estimates from this library are **enrichment fractions, not tissue fractions**[r1].
- **Cross-library composition is structurally non-comparable.** A % of CM from the nucleus library, a % of EC from the cell library and a % of T cells from the CD45⁺ library answer three different questions. Every abundance claim from the atlas must name its library[r1] → [[litvinukova2020_adult_human_heart_cell_atlas]]
- **Nucleus-side bias is the mirror image of cell-side bias** — nuclear libraries deplete cytoplasmic transcripts, so classic cytoplasmic markers drop out and are **not** lineage-negative evidence (see [[snrna_seq]])[r1].
- **CD45⁺ enrichment is a phenotype gate, not an unbiased sort.** Cells are selected on a single surface protein; `CD45`-low or `CD45`-negative immune-adjacent populations (and any immune cells with surface-epitope loss) are lost before sequencing — do not read absence from the CD45⁺ library as absence from the tissue[r1].

## QC & Artifact Signals

- **Cardiomyocyte enrichment is a QC check, not a biological finding**: a "cells" library with abundant `TTN`/`TNNT2` is a nuclei-contamination or doublet signal; a nucleus library without `TTN` may indicate depletion of the largest nuclei during isolation[r1].
- **Size-biased doublet asymmetry**: large cells (CM, mature adipocytes) tend to appear as mixed-transcript clusters rather than singlets. In this atlas `NC3`, `EC9_FB-like`, `EC10_CM-like`, `PC4_CM-like`, `NC2` and `NC4` carry hybrid programs and are the expected artifact sites; the authors treat them explicitly as flagged clusters[r1].
- **Pericyte `PC3_str` "transition" state**: excess residual pan-EC transcripts (`PECAM1`/`CDH5`) with a pericyte core program in the nucleus+cell mix, and RNA-velocity support for a pericyte→EC direction — the authors call this **controversial**, and it is a candidate doublet/ambient artifact site rather than a validated transition[r1].
- **Ambient / nuclear soup**: whole-tissue nucleus preparations at this scale carry ambient transcript from the most abundant templates (`TTN`, `MYH7`, mitochondrial) — background-adjusted cluster markers are required for rare states (EC8_ln at ~1%, vCM5 at ~1%)[r1].
- **Cross-donor comparability**: 14 hearts across 6 regions with deep generative-VAE integration; region/donor composition differences must be read per-region, since the same state's % differs by chamber by design (e.g. vCM1 63.9% LV vs 36.7% RV)[r1].

## Cross-modal Alignment

- **Library-to-library mapping is the intended analysis pattern**: states are defined on the nucleus library (all 11 major types present), an immune panel is deepened on the CD45⁺ library, and endothelial states are refined on the whole-cell library[r1].
- **When transferring a cell-based marker set to nuclei (or vice versa)**: treat absent cytoplasmic/ribosomal transcripts as **technical, not negative**; prefer the compartment-level anchor (`TTN`/`MYBPC3`/`TNNT2` for [[cardiomyocyte]], `PECAM1`/`CDH5`/`VWF` for [[endothelial_cell]]) rather than a single cytoplasmic gene[r1] → [[snrna_seq]]
- **Spatial alignment**: Visium co-occurrence was used to test a subset of CellPhoneDB predictions (arterial `JAG1`/`NOTCH2` supported; venous `DLL1`–`NOTCH3` **not** confirmed)[r1] → [[cardiac_arteriovenous_notch_jag_interaction_axis]]
- **Orthogonal validation**: multiplex smFISH (RNAscope v2 on FFPE, v1 on fresh-frozen) across three donors validated 40+ markers, incl. `PRELID2`, `CNN1`, `FHL1`, `FAP`, `PTX3`, `LINC001133`, `PPP2R2B` and epicardial `BNC1⁺/CDH5⁻` cells[r1]
- **Reference-comparison extension**: the same design logic enabled the heart-vs-skeletal-muscle-vs-kidney logistic-regression classifier (68.6% accuracy, lymphoid most concordant, myeloid — and cardiomyocytes — least)[r1]

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **This page is the cardiac instance of a general principle**: cell-vs-nucleus recovery stratification is a property of the tissue's cell-size and adhesion distribution, and the same trade-off has been cataloged for liver. Treat the library table as the *prior* required before any cardiac frequency claim.
- **Sampling**: 14 adult donor hearts, 6 regions (LA, RA, LV free wall, RV free wall, LV apex, interventricular septum) → [[litvinukova2020_adult_human_heart_cell_atlas]]
- **Workflow summary**: tissue dissociation → nuclei isolation (whole-tissue nuclei library) / cell suspension (whole-tissue cell library) / magnetic CD45⁺ selection (immune library) → 10x Chromium 3′ → deep generative VAE integration → 11 major types → subclustering.
- **Limits of the design (authors' own caveats)**: surgical sampling bias (valves, papillary muscle, conduction system incomplete); narrow donor demographics; CD45⁺ library is a targeted enrichment, not a survey.