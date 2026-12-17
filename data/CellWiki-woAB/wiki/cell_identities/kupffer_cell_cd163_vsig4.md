---
id: kupffer_cell_cd163_vsig4
type: cell_identity
granularity: cell_type
title: Kupffer Cell (CD163+ VSIG4+; heterogeneous)
aliases: [Kupffer cell, Kupffer cell CD163+ VSIG4+, Liver-resident macrophage, Hepatic macrophage, KC]
cl_id: CL:0000863
parent: macrophage
confused_with: [macrophage, kupffer_cell, hepatic_stellate_cell, lssec_clec4g_lyve1]
core_signature:
  rna:
    pos: [CD163, VSIG4, MARCO, CD68, CSF1R]
    neg: [PECAM1, ALB, EPCAM]
  protein:
    pos: [CD163, CD68]
    neg: [CD31]
---

# Kupffer Cell (CD163+ VSIG4+; heterogeneous)

> Liver-resident sinusoidal macrophage gating `CD163+ VSIG4+`, `-PECAM1 -ALB -EPCAM`; resolved in the non-diseased human liver as a **heterogeneous** compartment whose subpopulations **share gene-expression programs and pathways with endothelial cells**[r1]. In the mouse liver it is one of only **three** populations recovered by dissociation-based spatial reconstruction (Kupffer cells, endothelial cells, hepatocytes), where it serves as the **non-parenchymal spatial reference** against the hepatocyte porto-central axis[r2].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`): +CD163[r1], +VSIG4[r1], +CD68[r1], +CSF1R[r1], +MARCO[r1], -PECAM1[r1], -ALB[r1]
- **Heterogeneity**: this identity is **not a single transcriptional state** — the atlas resolves heterogeneous subpopulations within the CD163+ VSIG4+ gate[r1]
- **Endothelial-shared programs**: the Kupffer subpopulations **share gene expression and pathways with endothelial cells**[r1]. Consequence: `PECAM1`- or ECM-related signal inside a Kupffer cluster is *not by itself* evidence of a doublet, and conversely an EC cluster enriched for scavenger-receptor genes is not automatically Kupffer[r1]
- **Spatial reference**: intrasinusoidal, i.e. inside the [[lssec_clec4g_lyve1]]-lined lumen — anatomically the compartment that shares the sinusoid with the LSEC pole of the porto-central axis ([[hepatocyte_lsec_cozonation_scavenger_module]])[r1]
- **Sorting**: recovered in the *unbiased* sorting output alongside hepatocytes and other immune cells (only endothelial and EPCAM+ compartments required enrichment sorting)[r1]

### Mus musculus · Liver (fasted, lobule spatial reconstruction)
- **RNA** (`MARS-seq`, UMI-corrected): recovered as one of **three** populations in the dissociation-based lobule reconstruction (>1,500 cells total; Kupffer cells, endothelial cells, hepatocytes), i.e. the mononuclear-phagocyte compartment of the sinusoidal lumen[r2]
- **Spatial assignment**: unlike hepatocytes — whose positions are inferred from 6 smFISH **landmark** genes and mapped onto a 9-layer porto-central axis ([[smfish_single_molecule_rna_fish_landmarks]], [[mfphosphor_landmark_positional_registration_scrnaseq_smfish]]) — Kupffer cells carry no landmark-based layer coordinate in this atlas and are used as the **non-parenchymal reference population** (with endothelial cells) against which the hepatocyte zonation map is interpreted[r2]
- **Mouse-vs-human marker caveat**: the `CD163/VSIG4` gate is the *human* (and later mouse) resident-macrophage signature; the Halpern 2017 recovery rests on a **population-level** identity call, not on per-cell `Vsig4` gating, so do **not** back-project `VSIG4` as a Halpern-era mouse marker[r2]
- **Zonation read-out**: the atlas' zonation statistics are computed on the hepatocyte population; the Kupffer compartment provides the sinusoidal/immune reference frame, and its own lobular position bias (if any) is **not** quantified in this source[r2]
- **Assay route**: FACS-based MARS-seq (PI dead-cell exclusion, pulse-width doublet removal, ND-filter enrichment favouring hepatocytes in 3 mice vs non-parenchymal cells in 1 mouse) — non-parenchymal cells therefore come from a shallower sample of the data[r2]

## Distinguishing

- **vs [[macrophage]]** (generic): `+VSIG4` and the liver-resident/sinusoidal assignment; monocyte-derived inflammatory macrophages lack VSIG4 and carry `S100A8/A9/FCN1/VCAN`[r1]
- **vs [[lssec_clec4g_lyve1]]**: LSEC are `+CLEC4G +LYVE1 +FCN3 +PECAM1`; Kupffer cells are `+CD163 +VSIG4` and `-PECAM1`. Because the two compartments **share pathway-level programs**, use the `CD163/VSIG4` ↔ `CLEC4G/LYVE1/PECAM1` pair and, where available, the CD45 protein channel — never a single shared scavenger gene[r1]. At the protein level the same negative gate is `-CD31` (CD31 = PECAM1) against the LSEC `+CD31` channel[r1]
- **vs [[hepatic_stellate_cell]]**: stellate cells are `-PTPRC` and collagen/`ACTA2`-high; Kupffer cells are hematopoietic (`+CSF1R`, `+CD68`)[r1]
- **vs [[hepatocyte]]**: `-ALB -PCK1`; hepatocyte-adjacent ambient ALB RNA in a Kupffer cluster is a known droplet artifact, not identity[r1]
- **`CD163` alone is not Kupffer-specific**: it is broadly shared across monocyte/macrophage states; requiring `+VSIG4` on top of `+CD163` is what anchors the liver-resident reading here[r1]
- **vs [[hepatocyte]] in the spatial-reconstruction setting**: in the Halpern 2017 mouse lobule, hepatocytes are separable from the Kupffer/endothelial non-parenchymal pool by the **landmark gene panel** (`Glul`/`Cyp2e1` pericentral vs `Ass1`/`Asl`/`Alb`/`Cyp2f2` periportal) and by `Ass1`/`Glul` mutual exclusivity within single cells; Kupffer cells are `-Ass1 -Glul` and sit outside the 9-layer hepatocyte coordinate system entirely[r2]
- **Sinusoidal-niche ambiguity is shared by both species' platforms**: the endothelial–Kupffer proximity that produces the human "shared program" hazard[r1] is the same anatomical fact that makes the mouse reconstruction's non-parenchymal pool a mixture of exactly these two populations (plus hepatocyte doublets/ambient) — assignment requires the `CD68/CSF1R` vs `PECAM1/Kdr` axis, not scavenger receptors[r1,r2]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47
- [r2] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., Massasa, E. E., Bayd, R., Amit, I., & Itzkovitz, S. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells, 9 donors, non-diseased resection margins[r1]
- **Conflict to watch (logged)**: the **shared endothelial–Kupffer program** is a genuine annotation hazard in this atlas. It can be read two ways — (i) real cross-lineage pathway sharing (sinusoidal scavenger/uptake biology, cf. [[hepatocyte_lsec_cozonation_scavenger_module]]), or (ii) ambient/doublet contamination in the sinusoidal niche. Both readings are kept; see `contradictions.md`[r1]
- **Not resolved here**: the number and identity of the Kupffer subpopulations (the atlas reports heterogeneity without naming a stable sub-taxonomy), so no `cell_state` children are created from this source[r1]
- **Mouse spatial context added**[r2]: Halpern 2017 recovered Kupffer cells as one of only three liver populations (with endothelial cells and hepatocytes) in fasted mouse liver, using smFISH-anchored 9-layer positional inference on MARS-seq data; the Kupffer population functions as the **non-parenchymal reference frame** for the hepatocyte zonation map, not as a zoned population itself[r2]
- **Species/platform crossover caveat**: the two records use different species (human vs mouse), different chemistries (mCEL-Seq2 vs MARS-seq) and different identity evidence (transcript-level `CD163/VSIG4` gate vs population-level cluster call). Neither record's marker panel should be transported wholesale to the other[r1,r2]
- **Zonation vs identity**: the `CD163+ VSIG4+` gate is a **position-independent** identity claim in both sources — sinusoidal position (periportal vs pericentral) is not part of the Kupffer definition here, and neither source reports a lobular gradient within this population[r1,r2]
- Related: [[macrophage]], [[lssec_clec4g_lyve1]], [[hepatic_stellate_cell]], [[hepatocyte]], [[hepatocyte_lsec_cozonation_scavenger_module]], contexts [[aizarani2019_human_liver_atlas]], [[halpern2017_mouse_liver_zonation_spatial_reconstruction]]; assays [[mars_seq_single_cell_rnaseq]], [[smfish_single_molecule_rna_fish_landmarks]]