---
id: cardiomyocyte
type: cell_identity
granularity: lineage
title: "Cardiomyocyte (pan-CM: TTN+ MYBPC3+ TNNT2+ RYR2+ PLN+ SLC8A1+)"
aliases: [CM, Cardiac muscle cell, Myocardial cell, Cardiac myocyte]
cl_id: CL:0000746
parent: null
confused_with: [smooth_muscle_cell, pericyte, fibroblast, skeletal_muscle_cell]
core_signature:
  rna:
    pos: [TTN, MYBPC3, TNNT2, RYR2, PLN, SLC8A1]
    neg: [DCN, PECAM1, PTPRC]
  chromatin:
    motifs: [NKX2-5, GATA4, TBX5]
---

# Cardiomyocyte

> Striated, electrically coupled muscle cell of the myocardium; the **largest parenchymal compartment** of the adult human heart and the sole lineage that requires **nucleus-based** profiling ([[snrna_seq]]) to be recovered at all[r1]. Core gate: sarcomere `TTN+ MYBPC3+ TNNT2+` plus Ca²⁺-handling `RYR2+ PLN+ SLC8A1+`[r1]. This is the **lineage anchor**; chamber and state pages hang off it via `parent`.

## Contexts

### Homo sapiens · Heart (normal, adult; 14 donor hearts, 6 regions)
- **RNA** (`10x 3' snRNA-seq`, 363,213 whole-tissue nuclei): +TTN[r1], +MYBPC3[r1], +TNNT2[r1], +RYR2[r1], +PLN[r1], +SLC8A1[r1], -DCN[r1], -PECAM1[r1], -PTPRC[r1]
- **Recovery — modality-stratified, not a biological absence** (`snRNA-seq` vs `scRNA-seq` vs `CD45+` enriched cells): cardiomyocytes are **excluded from droplet scRNA-seq** because of cell size (≥ 40 µm), so the parenchymal majority is only observable in the 363,213-nucleus fraction; conversely ECs and leukocytes are under-recovered in nuclear libraries (see [[cd45_enrichment_cardiac_scrnaseq_workflow]])[r1]
- **Composition (nuclei-based)**: atria **30.1%** CM · ventricles **49.2%** vCM[r1]
- **Composition, sex-stratified (ventricles)**: female **56 ± 9%** vCM vs male **47 ± 11%** (P = 0.03); the CM–fibroblast abundance trade-off is stronger in females (r = −0.8 vs r = −0.4)[r1] → [[cardiac_vcm_fb_abundance_anticorrelation_sex_difference]]
- **Two chamber lineages, five states each**: [[atrial_cardiomyocyte]] (aCM1–aCM5) and [[ventricular_cardiomyocyte]] (vCM1–vCM5); both are assigned to a chamber by a **pan-chamber-divergent** transcriptional program rather than by a single gene[r1]
- **Developmental-origin inference** (authors' inference, not lineage tracing): first heart field → left ventricle (vCM1 pole); second heart field → right ventricle + atria, carrying the **aCM2 / aCM3 / vCM3** shared signature[r1]
- **Spatial** (`Visium` + multiplex `smFISH`/RNAscope v1-v2, ≥ 40 markers, 3 donors): cardiomyocytes recovered as a coherent spot-level population; CM-derived ligand–receptor pairs used for co-occurrence scoring (e.g. FB→CM `FN1`/`COL4A1`/`TNC`–integrin)[r1]
- **Disease-relevant reading** (`ACE2` in situ, RV tissue): `ACE2` is highest in pericytes, then fibroblasts, then cardiomyocytes, with ventricular CM ≈ 2× atrial CM; `TMPRSS2` is absent in CM, pointing to a cathepsin (`CTSB`/`CTSL`) route (see [[cardiac_sars_cov2_ace2_pericyte_fibroblast_tmprss2_independent_route]])[r1]

### Homo sapiens · Heart (normal, adult) · cross-tissue specificity control
- **Classifier** (logistic regression, heart vs **skeletal muscle** vs **kidney** comparators, accuracy 68.6%): **lymphoid** profiles are the most concordant across tissues while **myeloid** profiles are the least — i.e. the cardiomyocyte program itself is tissue-obligate (sarcomere + Ca²⁺ handling) but immune-companion inference must not be transferred across organs[r1]

## Distinguishing

- **vs [[smooth_muscle_cell]] / [[pericyte]]**: both are `+ACTA2/+TAGLN` contractile, but only cardiomyocytes carry the full sarcomere + Ca²⁺-handling module `TTN/MYBPC3/TNNT2/RYR2/PLN/SLC8A1`; mural cells are `MYH11+`/`RGS5+` and lack `RYR2`/`PLN`[r1].
- **vs [[fibroblast]]**: fibroblasts are `DCN+ GSN+ PDGFRA+` and are the compartment that trades off against CM abundance (r = −0.8 in female ventricles)[r1].
- **vs [[endothelial_cell]]**: `PECAM1+ CDH5+ VWF+`; ECs are 12.2% (atria) / 7.8% (ventricles) of nuclei and are the population that scRNA-seq (not snRNA-seq) recovers best[r1].
- **`TTN`/`TNNT2` alone are NOT sufficient**: skeletal muscle shares the sarcomere program — the paper's own cross-tissue comparison used **skeletal muscle** as a comparator and still separated cardiac profiles[r1]. Add `RYR2`/`PLN`/`SLC8A1` (cardiac Ca²⁺ handling) and chamber TFs before calling a population cardiomyocyte.
- **Any `TTN+` cluster coming out of a scRNA-seq (whole-cell) cardiac library should be treated as a fragment/doublet candidate** rather than a cardiomyocyte: bona fide CM are too large for droplet scRNA-seq[r1] (cf. the hybrid-cluster artefact handling the authors flag for NC3, EC9_FB-like and EC10_CM-like clusters).

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **`granularity: lineage`** — this page carries only the **pan-CM gate** plus the child index. Chamber identity belongs to [[atrial_cardiomyocyte]] / [[ventricular_cardiomyocyte]]; the ten resolved states are their `cell_state` children.
- **Assay constraint is the defining caveat of this compartment**[r1]: CM biology in this atlas is **nucleus-derived** (intronic-rich, cytoplasm-free) — apply the [[snrna_seq]] bias profile when comparing to whole-cell cardiac datasets. Nothing in this page was measured in droplet scRNA-seq.
- **Sampling caveat**[r1]: donor hearts were sampled at limited regions (LA, RA, LV free wall, RV free wall, LV apex, interventricular septum); **valves, papillary muscle and the full conduction system were incompletely sampled** — so the absence of a CM state in the atlas is not evidence of its absence in the heart.
- **Donor age/sex/ancestry ranges are narrow**[r1]; the sex-stratified CM fraction difference rests on 14 hearts, and the composition numbers are **nuclei-based**, so they inherit the nuclear recovery bias (CM over-, EC/immune under-represented).
- **No fetal/developmental arm** in this dataset: the first- vs second-heart-field assignment is an **inference from shared adult transcriptional signatures**, not a lineage trace[r1].
- CL anchor `CL:0000746` is used as the lineage placeholder; the paper itself does not assign CL IDs, and the chamber/state children borrow the parent term rather than asserting distinct ontology terms.