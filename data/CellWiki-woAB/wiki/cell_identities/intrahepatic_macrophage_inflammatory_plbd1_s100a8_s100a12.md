---
id: intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12
type: cell_identity
granularity: cell_type
title: Inflammatory Intrahepatic CD68+ Macrophage — PLBD1-high MARCO-negative CD163-low; S100A8/A9/A12+ VCAN+ CXCL8+ (MacParland cluster 4)
aliases: [MacParland cluster 4, cluster 4 macrophage, inflammatory intrahepatic macrophage, PLBD1-high macrophage, recruited inflammatory macrophage, MARCO-negative macrophage, CD68+ CD163-low macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic, kupffer_cell_cd163_vsig4, monocyte, dendritic_cell]
core_signature:
  rna:
    pos: [PLBD1, S100A8, S100A9, S100A12, VCAN, CXCL8, LYZ, CD74]
    hi: [HLA-DRA, HLA-DPB1]
    neg: [MARCO, CD5L, VSIG4]
  protein:
    pos: [CD68, HLA-DR]
    lo: [CD163]
---

# Inflammatory Intrahepatic CD68+ Macrophage (PLBD1-high, MARCO-negative)

> Transcriptionally **recently-recruited, inflammatory** macrophage of the human liver: `PLBD1-high`, `MARCO-negative`, `CD163-low`, with `S100A8/S100A9/S100A12`, `VCAN`, `CXCL8` and broad `HLA-DR/DP/DQ`[r1]. It is the high-responder of the two human intrahepatic macrophage populations — **more TNF-α than the MARCO+ Kupffer cell after the same LPS + IFN-γ stimulus**, which is the direct functional discriminator between them[r1]. Present in **all five** donor livers[r1].

## Contexts

### Homo sapiens · Liver (NDD grafts, total liver homogenate)
- **RNA** (`10x 3' v2 scRNA`, 5 neurologically-deceased donors, 8,444 cells, 20 clusters): +PLBD1[r1], +S100A8[r1], +S100A9[r1], +S100A12[r1], +VCAN[r1], +CXCL8[r1], +LYZ[r1], +CSTA[r1], +CD74[r1], +S100A6[r1], +EVI2A[r1], +MNDA[r1], +TYROBP[r1], +FCN1[r1], +IL18[r1], +C1QC[r1]
- **HLA program (high)**: +HLA-DPB1[r1], +HLA-DPA1[r1], +HLA-DRA[r1], +HLA-DRB1[r1], +HLA-DRB5[r1], +HLA-DQA1[r1] — the antigen-presentation arm that the MARCO+ resident population does not carry at this level[r1]
- **Negative polarity (the discriminator)**: `marco-negative`, `plbd1-high`, `cd163-low` — the inverse of [[kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic]] (cluster 10, `MARCO+ CD5L+ VSIG4+`)[r1]
- **Pathway enrichment**: enriched inflammatory pathways relative to the MARCO+ population[r1]
- **Functional assay (ex vivo stimulation)**: after **LPS 1 µg/ml + IFN-γ 25 ng/ml**, produces **MORE TNF-α** than the MARCO+ Kupffer cells of the same livers — the paper's direct functional discriminator between the two intrahepatic macrophage populations[r1]
- **Consistency across donors**: present in **all five** livers (i.e. not a single-donor artefact)[r1]
- **Abundance caveat**: cluster sizes in this dataset are **not** in-situ frequencies (total liver homogenate, no sorting, dissociation-sensitive lineages under-captured)[r1]
- **Spatial distribution NOT validated in situ**: the study's IHC validation covered `CD32B` (central-venous LSEC) and `MARCO` (periportal Kupffer cell) — **not** this population[r1]. Its lobular/localisation claim is transcript-level only

## Distinguishing

- **vs [[kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic]] (cluster 10, the counterpart)**: `PLBD1-hi/MARCO-negative/CD163-low` vs `MARCO+/CD5L+/VSIG4+/KLF4+/MAF+/HMOX1+`; and functionally **higher vs lower TNF-α** after identical LPS + IFN-γ stimulation[r1]. Marker set: this population adds `S100A8/A9/A12`, `VCAN`, `CXCL8`, `LYZ`, `CSTA`, `CD74`, `S100A6`, `MNDA`, `TYROBP`, `FCN1`, `IL18`, `EVI2A` plus the `HLA-DR/DP/DQ` block[r1]
- **⚠ `CD163` polarity trap**: `CD163` is *lower* here than in the bona fide resident population, so a `CD163-hi` gate selects **this inflammatory cluster**, not the resident one. Residency in human liver is carried by `CD5L`/`VSIG4`/`MARCO`/`MAF`, not by CD163[r1] — logged in `contradictions.md`
- **vs [[kupffer_cell_cd163_vsig4]] (parent lineage identity)**: that identity's gate is `+CD163 +VSIG4`; `VSIG4` and `CD5L` are absent/low here, and `MARCO` is negative — i.e. this cluster sits **outside** the liver-resident Kupffer gate[r1]
- **vs [[monocyte]] (blood)**: monocytes share `S100A8/A9`, `VCAN`, `FCN1`, `LYZ` — the classic recently-recruited signature. This cluster is a *tissue* macrophage by `+CD68`, `+C1QC`, `+IL18`, `+CD74`, `+HLA-DR` and by its presence in all five livers; still, the transcriptional resemblance to recently recruited monocyte-derived cells is the authors' own interpretation[r1]. Without `CD14`/`FCGR3A`/`CCR2` per-cell reporting in this study, the monocyte-vs-macrophage boundary here is an inference
- **vs [[dendritic_cell]]**: broad `HLA-DR/DP/DQ` could suggest a DC; but no canonical cDC program (`CLEC9A`/`XCR1`/`CD1C`/`FCER1A`) or mregDC program (`LAMP3`/`CCR7`) is reported, and `CD68`/`C1QC`/`LYZ`/`FCN1` support macrophage[r1]
- **vs [[macrophage]] (generic)**: shares `CD68`/`C1QC`, but the defining feature here is the **inflammatory pole within the liver**, defined negatively by `MARCO−/CD5L−/VSIG4−`[r1]

## Annotation Pitfalls

- **Do not annotate this cluster as "Kupffer cell"**: in this dataset the Kupffer/resident reading belongs to the MARCO+ cluster. Conversely, do not annotate the MARCO+ cluster as "inflammatory" — `C5AR1`/`LIPA`/`CTSB` positivity there does not make it the TNF-α-high population[r1]
- **Donor state confound (important)**: neurologically-deceased-donor grafts are **mildly inflamed** (brain death). A `S100A8/A9/A12`-high, `CXCL8`-high population in NDD liver may be partly donor-state-driven; "inflammatory" here is a *relative* statement versus the MARCO+ population, not a disease claim[r1]
- **Cross-species marker transport**: the mouse analogue of the resident population is `MRC1 (CD206)`; the equivalent of `PLBD1-hi` in mouse liver is **not** established in this study — do not map `PLBD1` onto mouse recruited macrophages without independent evidence[r1]
- **`PLBD1` as a single-gene gate**: `PLBD1` is the top discriminating gene but a negative gate on `MARCO`/`CD5L`/`VSIG4` is required for robustness; `S100A8/A9/A12` alone is shared with blood neutrophils/monocytes (and with ambient signal in droplet data)[r1]
- **No in-situ validation, no doublet filtering**: this study applied **no doublet filtering** (deferred because of binucleated hepatocytes and trafficking plasmablasts — see [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]]), and macrophage clusters in a sinusoidal niche are the classic site of macrophage–LSEC and macrophage–hepatocyte doublets. The cross-donor consistency (5/5 livers) and the functional TNF-α assay argue against a purely technical origin, but the spatial claim remains unvalidated[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9, 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Dataset**: 5 neurologically-deceased-donor livers (caudate lobe, segment 1), in-situ HTK flush, unsorted total liver homogenate, 10x Genomics 3′ v2; 8,444 cells / 20 clusters; QC ≥1,500 UMI, hepatocyte-tolerant ≤50% mitochondrial cutoff. Context page: [[macparland2018_human_liver_scrna_atlas]] (pending)
- **Parent**: [[macrophage]] — generic macrophage lineage (`CL:0000235`)
- **Direct functional counterpart**: [[kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic]] — the MARCO+ tolerogenic population; the TNF-α assay (LPS 1 µg/ml + IFN-γ 25 ng/ml) is the discriminator
- **Why this page exists separately from the lineage page**: the human liver "CD68+ macrophage" compartment is **functionally split** in this atlas (tolerogenic vs inflammatory) — and the split runs *against* the classical `CD163`-as-residency-marker intuition[r1]
- **Cross-paper context**: the LSEC–KC `DLL–NOTCH` crosstalk and the human KC `CCR1`/CCL23–CCL14 chemokine axis later assembled from hepatic-myeloid spatial proteogenomics atlases sit downstream of this two-population split[r1]