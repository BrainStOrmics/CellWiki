---
id: intestinal_tuft2_tslp_cd45_hybrid
type: cell_identity
granularity: cell_type
title: Tuft-2 Cell — Immune-Like TSLP+ CD45(Ptprc)+ Tuft Subtype (first non-haematopoietic CD45+ cell; Th2 cytokine output; enriched in EpCAM+/CD45+ FACS and day-10 helminth infection)
aliases: [Tuft-2, Tuft2, Intestinal Tuft-2, Tslp+ tuft, Ptprc+ tuft, CD45+ tuft cell, Immune-like tuft cell]
cl_id: CL:0002204
parent: intestinal_tuft_cell
confused_with: [intestinal_tuft_cell, airway_tuft2_alox5ap_gfi1b_spib, t_cell, dendritic_cell]
core_signature:
  rna:
    pos: [Tslp, Ptprc, Dclk1, Trpm5, Il25, Il4ra]
    neg: [Gfi1b, Cd3e, Cd3d, Trbc1, Spib]
  protein:
    pos: [DCLK1, CD45]
    neg: [CD3E, TRBC1]
---

# Tuft-2 Cell — Immune-Like TSLP+ CD45(Ptprc)+ Tuft Subtype

> [[intestinal_tuft_cell]] 的**免疫样（immune-like）**亚型：**唯一表达 `Tslp`（FDR < 0.1）与 `Ptprc`（CD45）** 的 tuft 亚群，是文献报道的**首个非造血来源 CD45⁺ 细胞**；smFISH、IFA 与 FACS **三重模态验证**[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis)
- **RNA** (`10x 3′ droplet`, 166 tuft 重聚类 / n = 6 小鼠): +Tslp[r1]（FDR < 0.1）, +Ptprc[r1], +Dclk1[r1], +Trpm5[r1], +Il25[r1]（**低于 Tuft-1**）, +Il4ra[r1], -Gfi1b[r1], -Cd3e[r1], -Cd3d[r1], -Trbc1[r1], -Spib[r1]
- **原位验证** (`smFISH`): **`Ptprc`/`DCLK1` 双标** —— CD45 转录本位于 `Dclk1+` 上皮细胞内[r1]
- **蛋白验证** (`IFA`): **DCLK1 + Gfi1b-GFP + CD45** 三重染色 —— CD45 蛋白与 DCLK1 共定位（非造血报告小鼠 Gfi1b-eGFP）[r1]
- **FACS 验证**：**Gfi1b-GFP⁺ 细胞的 EpCAM⁺/CD45⁺ 分选**（n = 3 小鼠，332 cells）；EpCAM⁺/CD45⁺ 测序数据中 Tuft-2 占比**显著偏斜（hypergeometric p < 0.05–0.0005）**[r1]
- **`Tslp` 验证**：smFISH + **qPCR** 双验（FDR < 0.1）[r1]
- **与其他亚型的对比**：`Il25` **在两个成熟亚型均表达**，但 **Tuft-2 的 `Il25` 低于 Tuft-1**；`Il33` 两者皆不表达[r1]

### Mus musculus · Small Intestine (*Heligmosomoides polygyrus* day 10)
- **RNA** (`10x 3′ droplet`): **Tuft-2 在 tuft 内占比 17.2% → 43.0%（d10, FDR < 0.05）** —— `Tslp+` 亚型随 2 型免疫上移[r1]
- **组成**：tuft 总体 1.9% → 6.3%（d3）→ 8.5%（d10，FDR < 1e-10）[r1]

## Distinguishing

- **vs [[intestinal_tuft_cell]]（pan-tuft / Tuft-1）**：pan-tuft 门控 `Dclk1+ Trpm5+ Il25+` 在两者皆阳，**不能分亚型**；Tuft-2 须以 **`Tslp` + `Ptprc`（CD45）** 判定。Tuft-1 为神经发育签名、CD45 阴[r1]。
- **vs T 细胞（重要伪影，见 Notes）**：**CD45 门控放宽会引入 T 细胞污染**（`Cd3e/Cd3d/Trbc1` 阳性），本文已在事后剔除；**判定须 `Dclk1+` 上皮门控 + `-Cd3e/-Cd3d/-Trbc1`**[r1]。
- **vs [[airway_tuft2_alox5ap_gfi1b_spib]]（气道 tuft-2，重要）**：气道 Tuft-2 以 **`Alox5ap`(FLAP) + TFs `Gfi1b/Spib/Sox9`** 定义，其 `Ptprc` 仅 **FDR = 0.064（边际、未显著）**；**肠 Tuft-2 的 `Ptprc` 达显著并经三模态验证，且 `-Gfi1b/-Spib`** —— 两者**不是同一亚型**，禁止跨器官合并[r1]。
- **vs [[intestinal_enteroendocrine_cell]]**：EEC 为 `Chga+`、`-Dclk1`；Tuft-2 为 `Chga−`[r1]。
- **vs 免疫细胞（CD45⁺ 泛读法）**：`EpCAM⁺/CD45⁺` 亦见于上皮–白细胞双体/粘附；本群经 `Dclk1` 上皮身份 + IFA 共定位（非双体）确认[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0002204`（tuft cell）为本体借用；本体层级经 `parent` 继承 [[intestinal_tuft_cell]]。
- **已知技术伪影**：**宽松 CD45⁺ 门控导致 T 细胞污染**，本文**事后（post hoc）剔除**——后续引用本群比例时须确认其 CD45 闸门与双体剔除策略[r1]。
- **Feature 页**：[[tuft2_cd45_positive_nonhematopoietic_state]]（smFISH / IFA / FACS 三重验证）。
- **统计口径**：`Tslp` FDR < 0.1；亚型签名在 droplet 与 CD24a⁺ 全长两数据集**均 FDR < 0.01**；感染 arm 为 **n = 2 小鼠/点**，亚型偏斜 FDR < 0.05 属边际，需独立复核[r1]。
- **CD45 阳性的机制未解**：本文提供表达与蛋白证据，**未做** `Ptprc` 在非造血细胞的转录调控（如异常启动子/环境 RNA）排查；亦未排除低丰度 ambient RNA 对 `Ptprc` 的部分贡献（smFISH 与 IFA 共定位为此提供反证）[r1]。
- **`Gfi1b-eGFP`** 为造血/巨核谱系的报告品系，本文借其富集 EpCAM⁺/CD45⁺ 细胞（n = 3 小鼠，332 cells）[r1]。