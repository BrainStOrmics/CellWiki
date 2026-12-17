---
id: colon_fibroblast_rspo3_isc_niche_wnt2b
type: cell_identity
granularity: cell_type
title: RSPO3+ WNT2B+ Crypt-Niche Fibroblast (ISC support via RSPO3-LGR5; immune-recruiting chemokines)
aliases: [RSPO3+ fibroblast, RSPO3+ WNT2B+ fibroblast, Crypt-niche fibroblast, WNT2B+ RSPO3+ stromal cell]
cl_id: CL:0000057
parent: fibroblast
confused_with: [colon_fibroblast_iaf_il11_il13ra2_osmr, fibroblast_adamdec1_lamina_propria, fibroblast_col15a1_progenitor]
core_signature:
  rna:
    pos: [RSPO3, WNT2B, WNT4, DKK3, FOXL1, CXCL14]
    neg: [IL11, IL24, IL13RA2, OSMR]
---

# RSPO3+ WNT2B+ Crypt-Niche Fibroblast

> **Crypt-top/niche** colonic fibroblast subset, a subset of the broader `WNT2B+` crypt-like fibroblast compartment; provides **ISC niche support via the RSPO3–LGR5 axis** and carries chemokines that recruit immune cells into the niche[r1].

## Contexts

### Homo sapiens · Colon (homeostasis)
- **RNA** (`10x 3' droplet`, LP fraction): +RSPO3[r1], +WNT2B[r1], +WNT4[r1], +DKK3[r1], +FOXL1[r1]
- **RNA** (`10x 3' droplet`, crypt–villus positional axis): this subset sits on the **crypt-like** pole of the colonic fibroblast positional program — `WNT2B`, `WNT4`, `DKK3` — as opposed to the villus-like pole `BMP4`, `BMP5`, `WNT5A`/`WNT5B`[r1]
- **RNA** (`10x 3' droplet`, telocyte markers): `FOXL1`, `DKK3`, `WNT5B` are distributed **broadly** across fibroblast subsets, so they cannot be used to isolate this subset[r1]
- **Spatial** (`in situ hybridization`, RNAscope-type): crypt-niche localization validated in situ[r1]
- **Niche** (`Ramilowski receptor–ligand`): **RSPO3 → LGR5** on [[intestinal_stem_cell_lgr5]] as the documented ISC-support axis; the subset additionally expresses chemokines that recruit immune cells to the crypt niche[r1]

### Homo sapiens · Colon (Ulcerative colitis)
- **RNA** (`10x 3' droplet`, paired non-inflamed / inflamed): retained as a fibroblast subset; the disease-dominant stromal change is the emergence of the IAF state (see [[colon_fibroblast_iaf_il11_il13ra2_osmr]]), not a comparable expansion of this subset[r1]
- **Genetics** (`CRC prognosis`): the subset's signature is **enriched for genes associated with poor CRC prognosis**[r1]

### Homo sapiens · Small intestine and Colon (normal, 8-region atlas)
- **Taxonomy** (`10x Multiome snRNA + CODEX 54-marker`): the gut **stromal compartment is resolved into 16 types**, of which **8 are fibroblast subtypes**; the crypt fibroblast appears in that 8-subtype set as **`RSPO3`-high + `GREM1`-high** (WNT agonist + BMP antagonist) — an independent human dataset corroborating the crypt-niche identity described from [r1][r2]. See [[hickey2023_human_intestine_singlecell_atlas]].
- **RNA** (`snRNA-seq`, sibling fibroblast subtypes in the same atlas): `S1` = `ADAMDEC1`-high (lamina-propria-like, cf. [[fibroblast_adamdec1_lamina_propria]]); `S2` = `WNT5B`/BMP-signalling (villus-positional, matching the villus-like pole of [r1]); `S3` = `KCNN3`-high; plus the crypt `RSPO3`-high/`GREM1`-high fibroblast of this page[r2].
- **Spatial** (`CODEX` multicellular neighbourhoods): **8 stromal neighbourhoods** are among the 18–20 resolved communities; the **stromal neighbourhood is the second layer of the lumen-ward community zonation hierarchy** (Smooth Muscle → Stromal → Adaptive-Immune → Plasma-Cell-Enriched → Secretory Epithelial → Mature/CD66+ Epithelial) — see [[hickey2023_intestine_community_zonation_hierarchy]].
- **Regional composition** (`SB → colon`): endothelial cells **decrease** and **smooth muscle increases** along the small-bowel → colon axis; the **smooth-muscle neighbourhood is the only stromal neighbourhood that increases** SB → colon, and the increase holds within muscularis externa (i.e. **not** a sampling artifact)[r2].
- **Niche** (`L–R prediction`, colon-enriched): stromal interactions include **FN1 (myofibroblast) → PLAUR (enterocyte)**, nominated but not validated by Molecular Cartography[r2].
- **Assay caveat** (`L–R subsetting`): all L–R and CODEX-integration work in [r2] was run on an **initial subset of donors (B001/B004/B005/B006)** with non-identical QC (no 3× droplet rule, pK = 0.09, scTransform not used for epithelial subclustering) and was **not re-run** on the full dataset[r2].

## Distinguishing

- **vs [[colon_fibroblast_iaf_il11_il13ra2_osmr]]**: IAFs are `+IL11/+IL24/+IL13RA2/+OSMR/+FAP/+TWIST1/+WNT2` CAF-like and expand 189-fold in inflammation; this page's subset is `-IL11/-IL24/-IL13RA2/-OSMR`, homeostatic, and crypt-positioned[r1].
- **vs [[fibroblast_adamdec1_lamina_propria]]**: `ADAMDEC1+` lamina-propria fibroblasts are a distinct crypt-villus-axis fibroblast cluster at the top of the crypt; do not equate the two `WNT2B+`-adjacent clusters.
- **vs [[fibroblast_col15a1_progenitor]]**: `COL15A1+` peri-epithelial progenitor is a progenitor-state annotation in a different tissue context; the `WNT2B/WNT5B/FOXL1` telocyte-marker program is not its discriminant.
- **Naming caution**: **"WNT2B+ fibroblast" is the parent compartment, "RSPO3+ fibroblast" is this subset.** RSPO3 alone is not a sufficient gate for the whole crypt-like compartment, and `WNT2B+` alone does not identify this subset.
- **Naming caution, second atlas** [r2]: Hickey 2023 labels the homologous human crypt fibroblast by the **`RSPO3`-high / `GREM1`-high** pair and indexes the 8 fibroblast subtypes as `S1`–`S8`-style clusters; the `S1 (ADAMDEC1-hi)` / `S2 (WNT5B/BMP)` / `S3 (KCNN3-hi)` labels are **cluster names of that atlas, not ontologically distinct cell types**. Map by marker profile, not by cluster number.
- **`GREM1` is an add-on, not a contradiction** [r2]: BMP antagonism (`GREM1`) plus WNT agonism (`RSPO3`) is the canonical dual crypt-niche signal; [r1]'s crypt-like vs villus-like axis (`WNT2B`/`WNT4`/`DKK3` vs `BMP4`/`BMP5`/`WNT5A`/`WNT5B`) is compatible, since `GREM1` is a BMP **antagonist** expressed in crypt, not a villus BMP ligand.
- **vs smooth muscle / myofibroblast** [r2]: `MYH11`/`ACTA2`/`DES`-high smooth muscle and myofibroblasts are a **separate stromal compartment** (not a fibroblast subtype); the SB → colon increase in stroma is driven by smooth muscle, **not** by this crypt fibroblast.

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, G. X. Y., Herbst, R. H., Rogel, N., Slyper, M., Waldman, J., Sud, M., Andrews, E., Velonias, G., Haber, A. L., Jagadeesh, K., Vickovic, S., Yao, J., Stevens, C., Dionne, D., Nguyen, L. T., Villani, A.-C., Hofree, M., Creasey, E. A., Huang, H., Rozenblatt-Rosen, O., Garber, J. J., Khalili, H., Schoeman, M. A., Ananthakrishnan, A. N., Yajnik, V., Regev, A., & Xavier, R. J. (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42
- [r2] Hickey, J. W., Becker, W. R., Nevins, S. A., Ginsburg, A., Newman, J. E., Greene, C. S., ... & Neumann, E. K. (2023). Organization of the human intestine at single-cell resolution. Nature, 619(7970), 572-584. 10.1038/s41586-023-05915-x | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`cl_id` 说明**：`CL:0000057`（fibroblast）为本体借用；`parent: fibroblast`。本文未把人结肠成纤维细胞细分为独立的本体类型，8 个 fibroblast 簇均为簇级标注。
- **"subset of WNT2B+ fibroblasts"**：本页与 crypt-like 位置程序（`WNT2B`/`WNT4`/`DKK3`）的关系为**包含关系**，不是并列的两套生物学实体；位置程序的对照轴是 crypt-like vs villus-like（`BMP4`/`BMP5`/`WNT5A`/`WNT5B`）。
- **RSPO3–LGR5 的证据层级**：ISC 支持为**受体–配体共表达 + 已知 LGR5 依赖的 RSPO 生物学**推断（Ramilowski 网络与 ligand↔receptor+ 相关性）；本文**未**做结肠类器官的 RSPO3 敲除/阻断实验，也**未**做 `RSPO3` 蛋白层验证。
- **"poor-CRC-prognosis genes" 的证据层级**：为该 subset signature 在 TCGA/外部 CRC 表达数据上的**基因富集**，非该子集特异性生存模型（该页与 IAF 的 `rho=0.67` 相关性分析是另一条独立结论，勿互换）。
- **免疫招募趋化因子**：作者报告该 subset 携带招募免疫细胞进入 crypt niche 的趋化因子；未做趋化实验验证。
- **与 anti-TNF 抗性无关**：anti-TNF 抗性富集最强的基因群归 [[colon_fibroblast_iaf_il11_il13ra2_osmr]]（`IL13RA2`/`TNFRSF11B`/`IL11`），不得写在本页。