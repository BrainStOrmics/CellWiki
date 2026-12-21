---
id: intestinal_goblet_cell
type: cell_identity
granularity: cell_type
title: Intestinal Goblet Cell
aliases: [Goblet cell, Intestinal goblet cell, Muc2+ goblet, Globlet (paper shorthand), RELMβ+ goblet]
cl_id: CL:0000160
parent: epithelial_cell
confused_with: [airway_goblet1_tff2_muc5b, airway_goblet2_lipf_dccp, intestinal_paneth_cell, intestinal_tuft_cell]
core_signature:
  rna:
    pos: [Retnlb, Tff3, Klf4, Muc2, Agr2, Spdef]
    neg: [Lyz1, Defa, Lgr5]
  protein:
    pos: [RELMβ]
---

# Intestinal Goblet Cell

> Mucus-secreting secretory cell of the small intestinal epithelium; `Klf4` is the canonical goblet regulator and `Retnlb` (RELMβ) is its best-resolved effector. **Gut clade — distinct from airway goblet identities.**

## Contexts

### Mus musculus · Small intestine (normal)
- **RNA** (`10x 3' droplet`): **a single cluster** in homeostatic epithelium (no mature subset structure recovered at this depth); `+Klf4`, `+Muc2`, `+Tff3`, `+Retnlb`, `+Agr2`, `+Spdef`, `-Lyz1`, `-Defa`, `-Lgr5`[r1].
- **Protein** (`IFA` on tissue sections): **RELMβ protein secretion confirmed** in goblet cells[r1].
- **RNA** (`SMART-Seq2`, CD24a⁺ full-length): goblet signature reproduced in plate-based validation[r1].

### Mus musculus · Small intestine (*Heligmosomoides polygyrus*, day 3 / day 10)
- **RNA** (`10x 3' droplet`): goblet-intrinsic **anti-parasitic program induced** — `+Retnlb`, `+Wars`, `+Pnlipr2` (FDR < 1e-5)[r1].
- **Protein** (`IFA`): RELMβ secretion confirmed under infection as well[r1].
- **Composition**: goblet cells **expand** under helminth infection, with concomitant enterocyte reduction and tuft expansion (see [[pathogen_specific_vs_shared_iec_inflammatory_module]])[r1].

### Mus musculus · Small intestine (*Salmonella enterica* SL1344, 48 h)
- **RNA** (`10x 3' droplet`): pan-epithelial `+Reg3b`, `+Reg3g` induction also present in goblet cells (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]])[r1].

### Homo sapiens · Small intestine & Colon (normal, 8 regions)
- **RNA** (`10x Multiome`, snRNA-seq; 9 adult donors, no GI disease): goblet cells are one of the 16 epithelial clusters recovered across all 8 anatomical regions (duodenum → sigmoid colon)[r2].
- **RNA** (`10x Multiome`, snRNA-seq, subclustering): **two maturation states resolved**, unlike the single homeostatic cluster of r1 — **immature goblet** `+KLK1`, `+RETNLB`, `+CLCA1` 与 **mature goblet** `+MUC2`, `+TFF1`, `+SYTL2`[r2].
- **RNA** (`10x Multiome` + `CODEX`): goblet-cell **frequency is higher in colon than in small bowel** — one of the dominant epithelial compositional shifts along the SB → colon axis (alongside `CD66+` enterocyte gain and Paneth loss)[r2].
- **Chromatin** (`scATAC`, `ArchR`, TSS ≥ 5, IterativeLSI): goblet-lineage TFs are **motif-validated** — `KLF4`、`ATOH1`（footprint confirmed）、`FOXA3`[r2].
- **Chromatin** (`scATAC`, regional comparison — 候选机制): 结肠方向 goblet 比例的升高与**结肠 stem 细胞中 FOX-motif 可及性升高**（TF deviation score 更高）相伴，作者据此提出 **FOX-motif 可及性为结肠 goblet 偏多的候选驱动**（*相关性证据，非功能验证*）[r2].
- **Chromatin** (`scATAC`, region-specificity): `KLF4` 亦在**结肠 enterocyte** 中呈阳性，构成 colon-specific 的 TF 使用差异；勿把 `KLF4` 读作 goblet 专属[r2].
- **Spatial** (`CODEX 54-antibody`, 2.7M cells / 64 sections, 标签由 [[hickey2023_stellar_codex_cell_transfer]] 迁移): goblet 属**共享特征细胞类型**，进入 CODEX + snRNA 跨模态整合（[[maxfuse_codex_snrna_integration]]，匹配率 92.1%），其转录谱被迁移到 CODEX 细胞用于邻域 DEG 分析[r2].

## Distinguishing

- **vs airway goblet ([[airway_goblet1_tff2_muc5b]], [[airway_goblet2_lipf_dccp]])**: shared `MUC2`/`TFF3`/`SPDEF` mucin machinery, but the intestinal page uses gut-specific `Klf4`/`Retnlb` and is validated by gut-tissue IFA. **Do not merge airway goblet clusters into this identity**; airway subsets are `TFF2`- or `LIPF`/`DCCP`-partitioned, a distinction not recovered here.
- **vs [[intestinal_paneth_cell]]**: both secretory; Paneth are `+Lyz1`, `+Defa`, crypt-base, `Klf15+` and recovered by large-cell-enriched sorting — goblet are `-Lyz1`, `-Defa`[r1].
- **vs [[intestinal_tuft_cell]]**: tuft cells are `Dclk1+`, `Il25+`, `Trpm5+`; goblet are `-Dclk1`, `-Trpm5`.
- **vs immature goblet (r2 新增)**: 人 8 区域图谱在同一 goblet 谱系内分出 immature（`KLK1`/`RETNLB`/`CLCA1`）与 mature（`MUC2`/`TFF1`/`SYTL2`）两态 — 判型用 `MUC2`/`TFF1`/`SYTL2` vs `KLK1`/`RETNLB`/`CLCA1`，**不要**把 immature 当作另一分泌谱系或与 [[intestinal_paneth_cell]] 混并[r2]。
- **vs [[colon_best4_enterocyte_otop2_otop3_ca7]]**: 后者为 `-MUC2` 吸收性侧枝；goblet 为 `MUC2+`/`TFF1+` 分泌谱系，且只有 goblet 随 SB → colon 升高[r2]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Hervieu, A., Denefel, K., Avraham-Davidi, I., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46
- [r2] Hickey, J. W., Becker, W. R., Nevins, S. A., Horning, A., Caraccio, C., Vendrame, F., ... & Nolan, G. P. (2023). Organization of the human intestine at single-cell resolution. Nature, 619(7969), 572-584. 10.1038/s41586-023-05915-x | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Single cluster in homeostasis**: no goblet subtypes were resolved here — absence of substructure reflects depth/power, not proven homogeneity ([[negative_binomial_sampling_power_model_iec]]).
- Anti-parasitic program (`Retnlb`, `Wars`, `Pnlipr2`) is **infection-induced and goblet-intrinsic** (FDR < 1e-5), a distinct program from the shared inflammatory module.
- Goblet expansion under *H. polygyrus* is the compositional counterweight to the stem/enterocyte attrition seen in *Salmonella* — the two pathogens drive **opposing** compositional strategies (see [[pathogen_specific_vs_shared_iec_inflammatory_module]]).
- Crypt-enriched dissociation and CD24a⁺ sorting both recover goblet cells adequately; unlike Paneth cells, no dedicated enrichment assay is needed ([[intestinal_large_cell_enriched_epithelial_sort]]).