---
id: endothelial_cell
type: cell_identity
granularity: lineage
title: Endothelial Cell
aliases: [Vascular endothelial cell, Blood endothelial cell, Lymphatic endothelial cell, EC, Liver sinusoidal endothelial cell, LSEC, Liver endothelial cell]
cl_id: CL:0000115
parent: null
confused_with: [pericyte, fibroblast, epithelial_cell]
core_signature:
  rna:
    pos: [PECAM1, CDH5, VWF, CLDN5, KDR, PLVAP]
    neg: [PTPRC, EPCAM, PDGFRB]
  protein:
    pos: [CD31, CD144]
    neg: [CD45, CD326]
  chromatin:
    motifs: [ERG, SOX17]
---

# Endothelial Cell

> Mesoderm-derived cells lining blood (arterial, capillary, venous, tip) and lymphatic (`PROX1+ LYVE1+ PDPN+`) vasculature. In the liver, sinusoidal endothelial cells are a **spatially instructive niche**: pericentral ECs supply the Wnt morphogen field that establishes the pericentral hepatocyte zonation program[r4].

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +PECAM1[r1], +CDH5[r1], +VWF[r1], +CLDN5[r1], +KDR[r1], +PLVAP[r1], -PTPRC[r1], -EPCAM[r1], -PDGFRB[r1]
- **Protein** (`CITE-seq/mIHC`): +CD31[r2], +CD144[r2], -CD45[r2], -CD326[r2]
- **Chromatin** (`scATAC`): motif:ERG[r1], motif:SOX17[r1]

### Mus musculus · Liver (fasted, normal lobule; zonation)
- **Recovery** (`MARS-seq` + smFISH spatial reconstruction): liver endothelial cells are one of the **three recovered populations** (with hepatocytes and Kupffer cells) from >1,500 dissociated cells; the non-parenchymal fraction was obtained from a dedicated mouse, separate from ND-filter hepatocyte enrichment[r4]
- **Position assignment**: individual ECs receive a porto-central layer (1 = pericentral / central vein, 9 = periportal) by probabilistic layer-likelihood from smFISH landmarks, then the same algorithm assigns coordinates to their transcriptomes[r4]
- **Zonated fraction**: the majority of EC-expressed genes are zonated along the lobule axis — in human liver the matching sinusoidal-EC figure is 67% (806/1,198)[r1], and mouse ECs show pervasive porto-central zonation relevant to the co-zonation axis[r4] → [[hepatocyte_lsec_cozonation_scavenger_module]]
- **Pericentral pole = Wnt source**: pericentral/central-vein endothelium is the **source of Wnt morphogens** that establish the pericentral hepatocyte program — the inverse pole to the blood-flow-aligned O₂/nutrient/hormone gradients[r4] → [[liver_pericentral_wnt_morphogen_field_ec_source]]
- **Functional consequence (hepatocyte side)**: APC-KO up-regulated genes (i.e. Wnt-activated) peak at layer 1 (810/3,496, median layer 1), down-regulated genes at layer 6 (193/3,496, p<10⁻³¹); lowly expressed pericentral `Axin2` confirms Wnt-target zonation[r4]
- **niche annotation**: label ECs as `niche:pericentral_endothelium` (Wnt source) vs periportal sinusoidal EC rather than as separate cell types — the zonation is graded across the 9 layers[r4]

## Distinguishing

- vs [[pericyte]] / [[smooth_muscle_cell]]: `+PECAM1(CD31)/+CDH5/+CLDN5/+VWF` and negative for mural `RGS5/PDGFRB/MYH11`[r1,r2].
- Lymphatic vs blood EC: lymphatic endothelial cells specifically express `+PROX1/+LYVE1/+PDPN`[r1].
- **vs [[kupffer_cell_cd163_vsig4]] in liver**: Kupffer cells are the other non-parenchymal recovery in the mouse atlas and sit adjacent to sinusoids; they are `+Cd163 +Vsig4` myeloid cells and must not be folded into the EC gate. Note the reciprocal artifact trap — the disputed `KC2`/`B cell2` clusters co-express LSEC markers (`CD206/ESAM/CD26/CD31/CD38`) with no unique DEGs and were judged **LSEC doublets** (see [[kc2_lsec_doublet_artifact_b_cell2]] and the contradictions log)[r4].
- **vs [[hepatocyte]] in liver**: hepatocytes are the `Alb+ Pecam1−` parenchymal majority. Note that **pericentral EC identity cannot be inferred from hepatocyte markers** (e.g. `Glul`, `Cyp2e1`) — those mark the *hepatocyte* zonation readout of the EC-derived Wnt field[r4].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., ... & Itzkovitz, S. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Canonical Cell Ontology anchor: `CL:0000115`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: endothelial_cell`.
- **Liver sinusoidal EC (LSEC) as a zonated, instructive niche**: the Halpern 2017 mouse atlas places vessel-resident endothelium on a 9-layer porto-central coordinate and identifies the pericentral EC population as the **Wnt source** for hepatocyte zonation[r4]. This is a *positional/instructional* role, not a new lineage — keep this page as the lineage anchor and record the position function on the derived feature pages.
- **Cross-species divergence in the zonated fraction**: human sinusoidal EC 67% (806/1,198 genes, BH-ANOVA P<0.01, mCEL-Seq2)[r1] vs mouse ~50% genome-wide in the 9-layer reconstruction (Kruskal–Wallis q<0.2)[r4]. Different species, platform and statistic — treat as complementary magnitudes, not a conflict.
- **Assay**: mouse EC positions rely on [[smfish_single_molecule_rna_fish_landmarks]] landmark inference fused to [[mars_seq_single_cell_rnaseq]] transcriptomes ([[mfphosphor_landmark_positional_registration_scrnaseq_smfish]]); zonation was measured in **fasted** mice and is dynamic under circadian/feeding state[r4].