---
id: plasma_cell_itga8_cercam_tissue_resident
type: cell_identity
granularity: cell_state
title: Tissue-Resident Quiescent Plasma Cell (CD38+ XBP1+ SDC1+ ITGA8+ CERCAM+)
aliases: [ITGA8+ plasma cell, CERCAM+ plasma cell, Tissue-resident plasma cell, Plasma cell, Plasma_cell_ITGA8_CERCAM, PC]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [plasma_cell, plasmablast, b_cell]
core_signature:
  rna:
    pos: [SDC1, XBP1, CD38, ITGA8, CERCAM, MZB1, JCHAIN]
    lo: [MKI67]
    neg: [MS4A1, CD27]
---

# Tissue-Resident Quiescent Plasma Cell (CD38+ XBP1+ SDC1+ ITGA8+ CERCAM+)

> Long-lived, **quiescent** (`MKI67-`) antibody-secreting cell of the jejunum lamina propria, liver and bone marrow, marked by the adhesion/surface pair **`ITGA8` + `CERCAM`** on top of the canonical plasma-cell program (`CD38`/`XBP1`/`SDC1`/`MZB1`). It carries the **highest somatic hypermutation of the B lineage** and its clones stay **tissue-restricted** (mostly 2-tissue sharing) — the cellular substrate of local, long-term humoral memory.

## Contexts

### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/BCR, 16 tissues, 12 organ donors, 357,211 QC-passed cells of which 329,762 immune; 41 curated cross-tissue immune types): +SDC1[r1], +XBP1[r1], +CD38[r1], +ITGA8[r1], +CERCAM[r1], +MZB1[r1], +JCHAIN[r1], lo:MKI67[r1], -MS4A1[r1]
- **Cluster label**: the curated cross-tissue type `Plasma cell` (ITGA8+ CERCAM+); the cluster string is kept in `aliases`, the identity `id` uses the biological descriptor[r1]
- **Tissue distribution**: **jejunum lamina propria** (the LP fraction carries the plasma-cell load; jejunum was split into epithelium JEJEPI vs lamina propria JEJLP), **liver**, and **bone marrow**; absent from the naïve-B-dominated lymphoid compartments[r1]
- **Quiescence**: `MKI67`-low/negative, i.e. separated from the proliferating **plasmablast** (`CD38+ XBP1+ SDC1+ MKI67+`) that occupies spleen, liver, BM and blood[r1]
- **Isotype usage (organ asymmetry)**: gut plasma cells are **IgA2-biased**; **bone marrow, liver and spleen plasma cells are >20% IgG2**[r1]
- **SHM**: somatic hypermutation is lowest in naive B cells and **highest in plasma cells**; the distal isotypes (**IgG4, IgG2, IgA2**) carry the most mutations — the signature of **sequential class switching** (`IgM/IgD` → `IgA1/IgG1` → `IgA2/IgG2`)[r1]
- **Clonal geometry**: expanded clones (>10 cells) partition into 2-tissue (spleen/liver/BM — plasma cells), 3–4-tissue, and ≥5-tissue (memory B cells) sharing classes; plasma-cell clones are therefore **tissue-restricted**, i.e. long-term local humoral memory — see [[bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing]][r1]
- **Mixed-isotype clones are rare** in the paired BCR data, so isotype asymmetry is not explained by shared-clone spillover[r1]
- **Cohort caveat**: 6 donors were processed with a uniform protocol and 6 with a tissue-adapted protocol (standing confound); several donors had acute critical illness, and the reference set has no healthy-donor baseline for compartment comparisons[r1]

## Distinguishing

- **vs [[plasma_cell]] (parent)**: the parent page carries the pan-plasma-cell gate (`MZB1`/`SDC1`/`XBP1`/`PRDM1`/`TNFRSF17`, `-MS4A1/-PAX5`); this state adds the **tissue-residence pair `ITGA8`/`CERCAM`** and `lo:MKI67` quiescence, and is defined operationally by its tissue-restricted, 2-tissue-sharing clonal behaviour[r1].
- **vs plasmablast**: plasmablast is `MKI67+` (cycling, `CD38+ XBP1+ SDC1+`) and is IgA1/IgG1-switched; this page's plasma cell is quiescent and skewed to the **distal** isotypes (IgA2/IgG2/IgG4) with the highest SHM[r1].
- **vs [[b_cell]] / memory B**: memory B cells retain `MS4A1`/`CD19`/`TNFRSF13B(TACI)`, are class-switched to IgA1/IgG1, and their clones are **broadly multi-tissue (≥5 tissues)**; plasma cells are `MS4A1-` and 2-tissue-restricted[r1].
- **vs age-associated B cells (`ITGAX+ TBX21+`)**: ABCs are `CR2(CD21)lo CD27-`, IgM-dominated, unswitched and **not clonally expanded**; they are not antibody-secreting cells[r1].
- **Residence is not a single marker**: `ITGA8` and `CERCAM` should be read jointly with the plasma-cell core (`SDC1`/`XBP1`/`CD38`) and quiescence (`lo:MKI67`); neither gene is a standalone plasma-cell gate.

## Annotation Pitfalls

- **Ig transcripts dominate the transcriptome** and bleed into neighbouring droplets — high `IGHG1/IGKC/JCHAIN` ambient RNA can make any droplet look plasma-cell-like (see [[ambient_rna_contamination]]); require `SDC1`/`XBP1`/`MZB1` co-detection plus `ITGA8`/`CERCAM`[r1].
- **`ITGA8`/`CERCAM` are residency-pair markers, not activation markers**: do not interpret them as a germinal-centre or stress program; they were reported as the discriminators of the tissue-resident quiescent plasma-cell type in this atlas[r1].
- **Isotype callouts are compositional**: `>20% IgG2` (BM/liver/spleen) and "IgA2-biased" (gut) are per-organ proportions of the plasma-cell compartment, not a per-cell gate — a single `IGHG2+` cell does not assign the organ[r1].
- **Tissue-adapted vs uniform protocol confound**: 6/12 donors per protocol; gut lamina propria is exactly the tissue most sensitive to digestion protocol, so gut plasma-cell proportions and isotype fractions inherit that bias[r1].
- **Critical-illness donors**: neither acute-phase nor healthy-donor baseline exists, so the quiescent long-lived claim rests on `MKI67`-low transcript state rather than on survival kinetics[r1].
- **2-tissue sharing is a threshold artefact-sensitive metric**: it derives from clones with >10 cells in paired BCR data; small clones cannot be assigned to a sharing class and are dropped[r1].
- **No protein-level validation of ITGA8/CERCAM** in this study (RNAscope, flow cytometry, immunofluorescence and qPCR were reported for the atlas' selected claims; the plasma-cell type call itself is transcript-level)[r1].
- **CellTypist reference bias**: this type is one of the 41 curated types folded into the 101-label [[celltypist_logistic_regression_annotation]] reference, so re-annotation of external data inherits its training-set representation[r1].

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Child state of [[plasma_cell]]; sibling of the cycling plasmablast state.
- Clonal geometry (2-tissue sharing) is documented at [[bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing]].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].