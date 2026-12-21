---
id: intestinal_capillary_aqp7_cd36_fabp5
type: cell_identity
granularity: cell_state
title: Aqp7+ Intestinal Capillary EC (subclusters C5/SI4; 5.6-23.2%; Aqp7+ Tcf15+ Cd36+ Fabp5+; Prox1-/Pdpn- — NOT lacteal)
aliases:
  - Aqp7+ gut capillary
  - Aqp7+ intestinal capillary endothelial cell
  - C5 (colon) / SI4 (small intestine) capillary
  - glycerol-transporting intestinal capillary
  - AQP7+ capillary EC (IHC-validated)
cl_id: CL:0000115
parent: endothelial_cell
confused_with:
  - endothelial_lyve1_lymphatic
  - endothelial_vein_fabp4_mhc2
  - intestinal_vein_madcam1_ackr1_hev_like
  - colon_microvascular_ec_nkx2_3
  - endothelial_capillary_tmem100_scavenging
core_signature:
  rna:
    pos: [Aqp7, Tcf15, Cd36, Fabp5, Pecam1, Cdh5]
    neg: [Prox1, Lyve1, Pdpn, Ptprc]
  protein:
    pos: [AQP7, CD105, CD31]
---

# Aqp7+ Intestinal Capillary EC (subclusters C5/SI4; 5.6-23.2%)

> A **novel glycerol/fatty-acid-uptake capillary specialization** of the small intestine and colon, resolved as subclusters **C5 (colon)** and **SI4 (small intestine)**, together **5.6–23.2%** of the intestinal endothelial compartment[r1]. Defined by `+Aqp7 +Tcf15 +Cd36 +Fabp5`, it is explicitly **`Prox1− Pdpn−`** — a **lacteal-shaped metabolic capillary that is NOT lymphatic**[r1]. **AQP7 protein was validated** by double immunostaining (`CD105`/`CD31` + AQP7)[r1].

## Contexts

### Mus musculus · Small intestine / Colon (normal, adult)
- **RNA** (`10x Genomics 3' scRNA-seq`, single tube, 5 healthy adult mice pooled across 11 tissues; 39,182 sequenced / 32,567 ECs at 83% on `Pecam1`+`Cdh5`; 86,766 reads/cell, 1,308 genes/cell; Seurat res = 1, k = 10; limma DE; rank-product markers; GSVA vs 615 MSigDB vascular gene sets): +Aqp7[r1], +Tcf15[r1], +Cd36[r1], +Fabp5[r1]; pan-endothelial backbone `+Pecam1`/`+Cdh5`[r1]
- **Subclusters**: **C5** (colon), **SI4** (small intestine); together **5.6–23.2%** of the intestinal EC pool — the widest frequency range of any state in the atlas, indicating strong regional variation[r1]
- **Identity-exclusion**: **`Prox1−`**, **`Pdpn−`** — i.e. NOT a lacteal / lymphatic endothelial cell (see [[endothelial_lyve1_lymphatic]], `CL:0002138`)[r1]
- **Functional program**: glycerol transport (`Aqp7`) plus fatty-acid uptake (`Cd36`, `Fabp5`), with the bHLH TF `Tcf15`[r1]
- **Protein** (double immunostaining, `CD105`/`CD31` + AQP7): **AQP7 protein confirmed** in CD105/CD31-positive endothelium — one of only four protein-level validations in the whole atlas (with ESM1, ISG15, MKI67)[r1]
- **Tissue GSVA (gut)**: **basement membrane / collagen deposition**, **VEGF signalling**, **EC migration** — the **gut vascular barrier** gene set; shared across the intestinal EC compartment, with a hierarchical pairing of **small intestine ↔ colon**[r1]
- **Conserved co-marker context**: **`Aqp7` is one of the ≥2-tissue conserved mouse EC markers** (with `Fabp4`, `Nkx2-3`)[r1] → see [[colon_microvascular_ec_nkx2_3]] for the `Nkx2-3` gut-microvascular line
- **Hierarchical pairing**: the small-intestine cluster pairs with the colon cluster, mirroring `Fabp4`-family lipid handling[r1]
- **Bed context**: this capillary state sits on the interior of the intestinal artery→capillary→vein ladder; see [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]][r1]

## Distinguishing

- **vs [[endothelial_lyve1_lymphatic]] (`CL:0002138`)**: the decisive negative. The `Aqp7+` capillary is **`Prox1− Pdpn−`** and was recovered from the **blood vascular EC sort** (LECs were sorted and pooled separately in this atlas)[r1]. A lacteal-shaped, lipid-handling endothelial cell in the gut is **not** automatically a lacteal
- **vs [[endothelial_vein_fabp4_mhc2]] / [[endothelial_vein_fabp4_mhc2]]-style `Fabp4` states**: `Fabp4`/`Fabp5` fatty-acid binding is shared across several EC states and organs, but `Fabp4`-high venous states are **venous** (`E08-veins-FABP4`, human embryonic) and MHC-II-high; this page is a **capillary** identified by `Aqp7`+`Cd36`, with no MHC-II venous program[r1]
- **vs [[intestinal_vein_madcam1_ackr1_hev_like]]**: the gut venous specialization is `Madcam1+ Lrg1+ Ackr1+ Bgn+` (C6/SI5, 4.7–5.0%) — an **adhesion/chemokine HEV-like venous** state; this page is a **metabolic capillary**. Different bed, different program, both gut-restricted
- **vs [[colon_microvascular_ec_nkx2_3]]**: `Nkx2-3` is a conserved (≥2-tissue) EC marker and the gut-microvascular IBD-risk-locus gene; it is **not** the discriminator between gut capillary and gut vein here. `Aqp7/Tcf15/Cd36/Fabp5` is the state-defining panel
- **vs [[endothelial_capillary_tmem100_scavenging]]**: `Tmem100` is the **lung** tissue-unique lead marker and a human fetal capillary state; the gut capillary does not carry it. Do not port lung capillary markers into gut[r1]
- **vs [[endothelial_cell]]**: the pan-endothelial gate is inherited; `Aqp7 + Tcf15 + Cd36 + Fabp5` plus `-Prox1/-Pdpn` is the added state definition

## Annotation Pitfalls

- **The lacteal trap**: gut capillaries are anatomically adjacent to lacteals and share a lipid-transport flavour. The atlas's explicit statement is that this population is **not** lymphatic (`Prox1− Pdpn−`)[r1]. Any pipeline that annotates gut ECs by proximity to villi, by lipid genes, or by `Fabp4`/`Aqp7` alone will merge lacteals with this capillary — **require `Prox1`/`Pdpn`/`Lyve1` negatives**
- **`Aqp7` is not gut-exclusive**: `Aqp7` is among the **≥2-tissue conserved EC markers** in this very atlas, so `Aqp7+` alone cannot identify the intestinal capillary. Use the gut tissue context plus `Tcf15`/`Cd36`/`Fabp5`[r1]
- **`Cd36` and `Fabp5` are broadly expressed**: both are high in macrophages, epithelium and adipocytes; EC attribution requires the pan-endothelial backbone and `-Ptprc`[r1]
- **Only AQP7 is protein-validated**: the immunostain panel was `CD105`/`CD31` + AQP7. `Tcf15`, `Cd36`, `Fabp5` have **no protein or in-situ confirmation** in this study[r1]
- **The immunostain does not prove anatomical location**: AQP7+ CD105/CD31+ endothelium was demonstrated, but not that these cells are villus-core capillaries rather than, say, submucosal vessels; no spatial co-localization of the full panel was performed[r1]
- **"Glycerol/FA uptake" is a marker-based functional annotation, not a measured flux**: `Aqp7`/`Cd36`/`Fabp5` are transport-handling genes; no tracer uptake, no knockout, no functional assay was done. Do not write "this capillary transports glycerol" as an established fact
- **The 5.6–23.2% range is a regional/composition statistic under dissociation bias**: the atlas pools 5 animals and 11 tissues in a single tube; enterocyte-adjacent ECs are fragile. The wide range almost certainly mixes biological regional variation (villus vs crypt, SI vs colon) with recovery bias[r1]
- **Two subclusters, one page**: C5 and SI4 are reported as the colon and small-intestine instances of the same program; treat them as one state with regional representation, not two types[r1]
- **`Aqp7` expressers exist outside endothelium** (kidney proximal tubule, adipocytes, cardiac myocytes) — ambient RNA from these tissues would masquerade in a pooled single-tube design; the gut sample is the relevant context here[r1]
- **Gut GSVA claims are compartment-level**: the basement-membrane/VEGF/migration gene sets describe the **intestinal EC compartment**, not this subcluster specifically[r1]

## References

- [r1] Kalucka, J., de Rooij, L. P. M. H., Goveia, J., Rohlenova, K., Dumas, S. J., Meta, E., ... & Carmeliet, P. (2020). Single-cell transcriptome atlas of murine endothelial cells. Cell, 180(4), 764-779.e20. 10.1016/j.cell.2020.01.015 | year: 2020 | if: 45.5 | weight: 42.5

## Notes

- `cell_state` child of [[endothelial_cell]]; `CL:0000115`.
- Context: [[kalucka2020_murine_endothelial_atlas]]; organizing principle: [[tissue_dominant_over_vascular_bed_ec_identity]]; bed coordinate: [[endothelial_arteriovenous_pseudotime_axis_adult_mouse]].
- **Gut-restricted siblings**: [[intestinal_vein_madcam1_ackr1_hev_like]] (the gut HEV-like **vein**), [[colon_microvascular_ec_nkx2_3]] (`Nkx2-3` gut microvasculature), [[crc_endothelial_ps10_tip_angiogenic_proliferating]] (human CRC tumor EC, `pS10` tip/proliferating).
- **Do not merge with lacteals** — see [[endothelial_lyve1_lymphatic]].
- **Cross-tissue overlays that can co-occur here**: [[endothelial_interferon_activated_isg15_cross_tissue]] (IFN hub, present in brain/heart/muscle/spleen in this atlas — not reported in gut)[r1].
- **Open questions**: ① whether the `Aqp7+` capillary is villus-core- or crypt-localized (no spatial data); ② whether the `Aqp7`/`Cd36`/`Fabp5` module reflects a genuine dietary-lipid handling role, testable by fasting/high-fat-feeding; ③ whether it is conserved in human gut endothelium — and whether `AQP7` marks the same population in human intestinal single-cell atlases; ④ whether the wide 5.6–23.2% frequency range is regional (SI vs colon) or technical.