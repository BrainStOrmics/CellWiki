---
id: intestinal_enterochromaffin_reg4
type: cell_identity
granularity: cell_type
title: Reg4+ Enterochromaffin Cell (EC-Reg4; Reg4+ Afp+ Tph1+)
aliases: [EC-Reg4, Reg4+ EC, Reg4-positive enterochromaffin cell, Afp+ EC]
cl_id: CL:0000164
parent: intestinal_enterochromaffin_cell
confused_with: [intestinal_enterochromaffin_cell, intestinal_eec_sila_ghrl_gcg_cck, intestinal_enteroendocrine_cell]
core_signature:
  rna:
    pos: [Reg4, Afp, Tph1, Chga, Chgb]
    neg: [Tac1, Gip]
---

# Reg4+ Enterochromaffin Cell (EC-Reg4)

> [[intestinal_enterochromaffin_cell]] 的 **`Reg4+ Afp+`** 亚型：仍保留 `Tph1`（血清素谱系），但与经典 EC 以 **`Reg4`/`Afp`** 区分；Haber 2017 由 **smFISH（Reg4 绿 / Tph1 红）+ ChgA IFA** 原位确立[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis)
- **RNA** (`10x 3′ droplet`, 533 EECs / n = 8 小鼠): +Reg4[r1], +Afp[r1], +Tph1[r1], +Chga[r1], +Chgb[r1], -Tac1[r1], -Gip[r1]
- **原位验证** (`smFISH` + ChgA `IFA`): **Reg4（绿）与 Tph1（红）双阳**、ChgA⁺ 的肠上皮细胞；与 `<reg4` 的 [[intestinal_enterochromaffin_cell]] 在同一上皮层内并列（scale bar 20 µm）[r1]
- **判别依据**：**`Reg4`/`Afp` 表达**是本亚型与经典 EC 的唯一分界；`Tph1` 在两支均阳[r1]
- **亚群位置**：8 个成熟 EEC 亚群之一，属 EC 分支的两支之一（另一支为 [[intestinal_enterochromaffin_cell]]）[r1]

## Distinguishing

- **vs [[intestinal_enterochromaffin_cell]]**：经典 EC 为 `Tph1+ / Reg4−（smFISH 口径）`、`Tac1+`；本群 `Reg4+ Afp+`。**不得仅凭 `Tph1` 判 EC 亚型**（两支均阳）[r1]。
- **vs [[intestinal_eec_sila_ghrl_gcg_cck]]**：SILA 为 `Cck+ Ghrl+ Gcg+`、`Gpr119` 最高、近端富集；本群不表达该三联[r1]。
- **vs [[intestinal_enteroendocrine_cell]]（泛 EEC）**：`Chga/Chgb` 泛标记在两者皆阳，无判别力[r1]。
- **`Reg4`-only 陷阱**：`Reg4` 亦可在其它上皮群（如 [[intestinal_goblet_cell]] 邻近分泌谱系）的比对中作为差异基因出现；本页的亚型身份须 **`Reg4` + `Tph1` 双阳 + ChgA 蛋白** 三重确认[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0000164` 为**泛 EEC 借用**；本体层级由 `parent` 继承 [[intestinal_enterochromaffin_cell]]。
- **粒度说明**：本页 `granularity: cell_type`，`parent: intestinal_enterochromaffin_cell` —— 为 EC 内部的**亚型**页；若后续文献显示 `Reg4` 只是同一 EC 的状态差异，应降为 `cell_state` 并保留现 `parent`。
- **`Afp` 的解释**：`Afp` 属非典型 EEC 表达，本文未给功能注释；仅作**判别 marker**，不得外推为肝样功能[r1]。
- **统计口径**：亚群富集基因 **FDR < 0.01**（droplet）；原位结论来自 **smFISH + IFA** 的定性共标，非定量比例[r1]。