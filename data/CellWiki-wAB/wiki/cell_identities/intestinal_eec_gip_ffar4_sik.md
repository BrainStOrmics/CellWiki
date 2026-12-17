---
id: intestinal_eec_gip_ffar4_sik
type: cell_identity
granularity: cell_type
title: GIP-Expressing EEC Subsets (SIK, SIK-P; Ffar4-high; Pyy in SIK-P ileum-enriched)
aliases: [SIK, SIK-P, GIP EEC, GIP+ enteroendocrine cell, K-cell, Ffar4+ EEC, GIP-Expressing EEC]
cl_id: CL:0000164
parent: intestinal_enteroendocrine_cell
confused_with: [intestinal_eec_sila_ghrl_gcg_cck, intestinal_enteroendocrine_cell, intestinal_eec_progenitor_neurog3]
core_signature:
  rna:
    pos: [Gip, Ffar4, Cck, Sct, Chga, Chgb]
    neg: [Ffar2, Ghrl, Gcg]
---

# GIP-Expressing EEC Subsets (SIK, SIK-P)

> 小肠上皮 **GIP（glucose-dependent insulinotropic polypeptide）** 表达的成熟肠内分泌细胞，在 Haber 2017 的 8 个成熟 EEC 亚群中占据 **SIK** 与 **SIK-P** 两支；其化学感受特征是 **`Ffar4`（GPR120）最高**，且 **`Ffar2` 缺如**[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis)
- **RNA** (`10x 3′ droplet`, 533 EECs / n = 8 小鼠): +Gip[r1], hi:Ffar4[r1], +Cck[r1], +Sct[r1], +Chga[r1], +Chgb[r1], -Ffar2[r1], -Ghrl[r1], -Gcg[r1]
- **亚群结构**：**SIK** 与 **SIK-P** 两个成熟簇（12 个 EEC 簇 = 4 前体 + 8 成熟）[r1]
- **`Ffar4` 极性**：**`Ffar4` 在 GIP 亚群（SIK / SIK-P）中表达最高**；`Ffar1` 则最高于 SIN 与 `Cck` 阳性亚群[r1]
- **`Ffar2` 缺如**：`Ffar2` 见于 EEC 前体与 [[intestinal_enterochromaffin_cell]]，**在 GIP 细胞中不表达**——本亚群与前体/EC 的正交门控[r1]
- **区域性**：**`Pyy` 标记 SIK-P，ileum 富集（FDR < 0.1）**；`Pyy` 阳性的 ileal 亚群与十二指肠富集的 [[intestinal_eec_sila_ghrl_gcg_cck]] 在扩散图上分离[r1]
- **GPCR 化学感受**：EEC 各亚群均富集 >10 个 GPCR，含 **`Gpbar1`**（胆汁酸受体）[r1]

## Distinguishing

- **vs [[intestinal_eec_sila_ghrl_gcg_cck]]**：SILA 为 `Cck+ Ghrl+ Gcg+` 三阳、`Gpr119` 最高、**十二指肠/近端富集**；本群为 `-Ghrl/-Gcg`、`hi:Ffar4`、且 SIK-P 为 `Pyy+` 远端型。两者虽同为 `Cck+`（`Cck` 在 5 个成熟亚群中共表达，**不具判别力**）[r1]。
- **vs [[intestinal_enteroendocrine_cell]]（泛 EEC）**：泛 EEC 门控（`Chga/Chgb/Neurog3` 谱系）在两方皆阳；亚群判定须靠 **`Gip` + `Ffar4` 极性 + `Pyy`** 组合[r1]。
- **vs [[intestinal_enterochromaffin_cell]]**：EC 为 `Tph1+ Tac1+`、`Ffar2+`、`-Gip`；本群 `Ffar2` 缺如且 `Tph1` 阴[r1]。
- **vs [[intestinal_eec_progenitor_neurog3]]**：前体以 `Neurog3/Neurod1/Sox4` + 递减的干性基因（`Slc12a2/Ascl2/Axin2`）定义，并表达 `Ffar2`；本群为成熟簇、`Ffar2` 阴性[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0000164`（enteroendocrine cell）为**泛 EEC 本体借用**，本文未给出 GIP 亚群专用 CO 编号；本体层级经 `parent` 继承 [[intestinal_enteroendocrine_cell]]。
- **命名口径**：`SIK` / `SIK-P` 为 Haber 2017 的激素无关簇名（由 `Sct`/`Gip`/`Cck` 等字母拼名）；**传统 "K cell" 与本群并非一一对应**——见 [[intestinal_eec_hormone_agnostic_taxonomy]]。
- **`Ffar4` 验证级别**：为**表达层面极值**（亚群间相对比较），未做 GPR120 蛋白/配体功能实验[r1]。
- **统计口径**：亚群富集基因 FDR < 0.01；区域富集 `Pyy` FDR < 0.1（n = 2 小鼠/区域，区域比较检验力有限）[r1]。
- **16 个双体已剔除**（`Chga/Chgb+` × `Lyz1/Defa5/Defa22+`），EEC 数目以 533 为准[r1]。