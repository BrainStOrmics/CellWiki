---
id: intestinal_vein_madcam1_ackr1_hev_like
type: cell_identity
granularity: cell_state
title: Madcam1+ Intestinal Vein EC / HEV-like (subclusters C6/SI5; 4.7-5.0%; Madcam1+ Lrg1+ Ackr1+ Bgn+)
aliases:
  - Madcam1+ gut vein
  - intestinal HEV-like venule
  - C6 (colon) / SI5 (small intestine) vein
  - MADCAM1+ ACKR1+ intestinal venous endothelium
  - mucosal HEV-like EC (adult mouse)
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - endothelial_ackr1_hev_like
  - intestinal_capillary_aqp7_cd36_fabp5
  - endothelial_vein_sele_proinflammatory
  - endothelial_vein_igfbp5_ephb4
  - endothelial_vein_fabp4_mhc2
core_signature:
  rna:
    pos: [Madcam1, Lrg1, Ackr1, Bgn, Pecam1, Cdh5]
    neg: [Prox1, Lyve1, Pdpn, Ptprc]
---

# Madcam1+ Intestinal Vein EC / HEV-like (subclusters C6/SI5; 4.7-5.0%)

> A **mucosal HEV-like venous specialization**: the gut's venous bed doubles as a **lymphoid-adhesion / high-endothelial-venule-like niche**, resolved as subclusters **C6 (colon)** and **SI5 (small intestine)**, together **4.7–5.0%** of the intestinal endothelial compartment[r1]. Defined by `+Madcam1 +Lrg1 +Ackr1 +Bgn` — the `Madcam1`/`Lrg1`/`Ackr1` adhesion–chemokine axis is the point of contact with the KB's HEV-like post-capillary venule identity ([[endothelial_ackr1_hev_like]])[r1,r2].

## Contexts

### Mus musculus · Colon / Small intestine (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single tube, 5 healthy adult mice pooled across 11 tissues; 39,182 sequenced / 32,567 ECs at 83% on `Pecam1`+`Cdh5`; 86,766 reads/cell, 1,308 genes/cell; Seurat res = 1, k = 10; limma DE; rank-product markers): +Madcam1[r1], +Lrg1[r1], +Ackr1[r1], +Bgn[r1]; pan-endothelial backbone `+Pecam1`/`+Cdh5`[r1]
- **Subclusters**: **C6** (colon), **SI5** (small intestine); **4.7–5.0%** of the intestinal EC pool — a tight, reproducible frequency, unlike the wide-ranging `Aqp7` capillary range[r1]
- **Adhesion–chemokine module**: `Madcam1` (α4β7 integrin ligand), `Ackr1` (DARC; chemokine transporter/carrier), plus `Lrg1` (leucine-rich α-2 glycoprotein 1) and `Bgn` (biglycan, ECM)[r1]
- **Bed**: **vein** — sits at the venous end of the intestinal artery→capillary→vein ladder through `Vwf`/`Vcam1`-type large-conduit poles; see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1]
- **Functional interpretation**: a gut-specific, lymphoid-adhesion/HEV-like **venous** niche — the mucosal counterpart of a post-capillary venule specialized for lymphocyte trafficking[r1]
- **Tissue GSVA (gut)**: basement membrane / collagen deposition, VEGF signalling, EC migration (**gut vascular barrier**); small intestine ↔ colon hierarchical pairing[r1]
- **Protein**: **no protein validation** — the atlas's four immunostains were `AQP7`, `ESM1`, `ISG15`, `MKI67` only. `Madcam1`/`Ackr1`/`Lrg1`/`Bgn` are **transcript-level**[r1]

### Homo sapiens · Rectum (LARC, post-total-neoadjuvant-therapy) — the KB's human tumor HEV-like venule
- **RNA** (`10x 5' scRNA + scTCR-seq`): `+ACKR1`, `+SELP`, `+SELE`, `+IL33`, `+MADCAM1`, `+PECAM1`, `-CHST4`, `-LYVE1`, `-CXCL12`; cluster `Endo-ACKR1`[r2] → [[endothelial_ackr1_hev_like]]
- **Cross-atlas correspondence (inference, not alignment)**: `MADCAM1` and `ACKR1` are **shared** between [r2]'s tumor post-capillary venule state and [r1]'s gut venous subcluster. Kalucka 2020 is the **gut-specific adult mouse instance** of the `ACKR1`/`MADCAM1`-positive venular adhesion program; [r2] adds the human tumor + therapy context (`SELP`/`SELE`/`IL33`, CD8-Tem coupling, TNT expansion)[r1,r2]

## Distinguishing

- **vs [[endothelial_ackr1_hev_like]]**: that page is the **human, rectal-cancer, post-TNT** `Endo-ACKR1` state `ACKR1/SELP/SELE/IL33/MADCAM1+` and `CHST4−`[r2]; this page is the **normal adult mouse gut vein** `Madcam1/Lrg1/Ackr1/Bgn+`[r1]. Shared core tokens (`ACKR1`, `MADCAM1`), but species, disease frame and marker panel differ (`SELP`/`SELE`/`IL33` absent from the mouse subcluster's reported signature)[r1,r2]. **Cross-linked; not merged**
- **vs `CHST4+` canonical HEV**: the atlas does **not** report `Chst4` for this subcluster (and [r2]'s human state is explicitly `CHST4−`)[r1,r2]. "HEV-like" here is a **program-level** label, not a bona fide HEV annotation; do not propagate it into a lymphoid-organ HEV ontology term
- **vs [[intestinal_capillary_aqp7_cd36_fabp5]]**: the gut capillary (C5/SI4) is a **metabolic** `Aqp7/Tcf15/Cd36/Fabp5` state; this page is the **venous** `Madcam1/Lrg1/Ackr1/Bgn` adhesion state. Two different beds and programs, both gut-restricted
- **vs [[endothelial_vein_sele_proinflammatory]]**: that is a **human tumor** `SELE`+ proinflammatory venous state (top leukocyte-adhesion score, MHC-II high, T-cell-adjacent, favorable OS)[r3]; this page is a **normal mouse gut** venous adhesion state with no tumor/therapy context
- **vs [[endothelial_vein_igfbp5_ephb4]] / [[endothelial_vein_fabp4_mhc2]]**: human **embryonic/fetal** vein subclusters (`E10-veins-IGFBP5`, `E08-veins-FABP4`); this page is **adult mouse**. Different lifecycle stage, different species — never merge
- **vs [[colon_microvascular_ec_nkx2_3]]**: `Nkx2-3` is the conserved gut-microvascular marker (IBD risk locus; post-capillary venule TNFSF10 autocrine)[r4]; it is not the state discriminator here (`Madcam1`/`Lrg1`/`Ackr1`/`Bgn` is)
- **vs lymphatic EC ([[endothelial_lyve1_lymphatic]])**: LECs were **sorted and pooled separately** in this atlas; this subcluster is blood-vascular (`+Pecam1/+Cdh5`, `-Prox1/-Lyve1/-Pdpn`)[r1]
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; the adhesion module is the added state

## Annotation Pitfalls

- **"HEV-like" ≠ HEV, and `Chst4` was never tested here**: the mouse subcluster's reported signature is `Madcam1`/`Lrg1`/`Ackr1`/`Bgn`. The HEV sulfotransferase `CHST4` (the discriminating negative in the human state[r2]) is **not reported either way** in [r1]. Do not claim `Chst4−` for the mouse gut vein, and do not claim `Chst4+` HEV
- **`Madcam1` is expressed by non-endothelial cells**: MAdCAM-1 is high in **mucosal stromal/lymph-node reticular cells** and in some epithelial contexts; EC attribution requires the pan-endothelial backbone plus `-Ptprc`. The atlas sorted on `Pecam1`+`Cdh5` with exclusion of `Acta2`/`Col1a1`/`Pdgfrb`/`Ptprc`, which mitigates but does not remove this
- **`Ackr1` = `DARC`**: one gene, two names. A `DARC+` protein label and an `Ackr1+` RNA label are the same marker — do not treat them as independent
- **`Ackr1` dropout**: ACKR1 is appreciable-dropout in droplet data; gate on the collective `Madcam1`+`Lrg1`+`Ackr1`+`Bgn` panel rather than `Ackr1` alone
- **Shared tokens do not equal shared state across species/tissues**: `MADCAM1` and `ACKR1` are shared with the human tumor venule (r2) and `ACKR1+` venules also exist in **normal colorectum** (`ACKR1+` venules there do **not** co-express `SELE/SELP/IL33/MADCAM1` at the tumor levels)[r2]. Do not assume the mouse normal-gut subcluster equals either
- **No protein or in-situ validation**: none of `Madcam1`, `Lrg1`, `Ackr1`, `Bgn` was stained in this study. The "adhesion/lymphocyte-trafficking" reading is a marker-based annotation — no functional assay, no cell-adhesion experiment, no immune-cell co-localization
- **The frequency (4.7–5.0%) is a composition statistic under dissociation bias**: mucosal venules are fragile; the tight range across colon and SI is suggestive but the recovery estimate is absent
- **Only 2 subclusters, no regional claim**: C6/SI5 are colon/SI instances of the same program; the atlas does not resolve Peyer's-patch vs lamina-propria vs submucosal localization
- **Gut GSVA claims are compartment-level** (basement membrane/VEGF/migration), not specific to this venous subcluster
- **`Bgn` (biglycan) is an ECM gene expressed by fibroblasts/stroma**; `Lrg1` is a secreted glycoprotein also made by liver and other cells. Neither is EC-exclusive — keep the pan-endothelial backbone

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r3] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3
- [r4] Kalucka-adjacent KB reference for `Nkx2-3` gut microvasculature: `colon_microvascular_ec_nkx2_3` (see that page's own references) | year: na | if: na | weight: 1

## Notes

- `cell_state` child of [[endothelial_cell]]; `CL:0000115`.
- Context: [[kalucka2020_murine_endothelial_atlas]]; organizing principle: [[tissue_dominant_over_vascular_bed_ec_identity]]; bed coordinate: [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]].
- **Human counterpart (cross-linked, not merged)**: [[endothelial_ackr1_hev_like]] — `ACKR1`/`SELP`/`SELE`/`IL33`/`MADCAM1` post-capillary venule in rectal cancer; Kalucka 2020 supplies the **normal adult mouse, gut-restricted** instance of the same adhesion program[r1,r2].
- **Gut-restricted sibling**: [[intestinal_capillary_aqp7_cd36_fabp5]] (the metabolic gut capillary).
- **Other human venous states (different species/lifecycle)**: [[endothelial_vein_sele_proinflammatory]], [[endothelial_vein_igfbp5_ephb4]], [[endothelial_vein_fabp4_mhc2]].
- **Open questions**: ① whether `Chst4` is expressed in mouse gut venous EC (untested here) — the single gene that would settle HEV vs HEV-like; ② whether this subcluster is anatomically enriched around Peyer's patches / isolated lymphoid follicles (needs spatial data; none exists); ③ whether `Madcam1+` gut veins expand in intestinal inflammation (IBD models) and whether they are the axis of α4β7-integrin-directed therapy; ④ protein-level co-localization of MAdCAM-1 with ACKR1 in mouse intestine.