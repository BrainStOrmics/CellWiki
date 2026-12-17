---
id: intestinal_enterochromaffin_cell
type: cell_identity
granularity: cell_type
title: Enterochromaffin Cell (EC; Tph1+ Tac1+, Reg4 barely detectable)
aliases: [EC, Enterochromaffin, EC-Reg4-negative, Tph1+ EEC, Serotonin-producing EEC, 5-HT EEC]
cl_id: CL:0000164
parent: intestinal_enteroendocrine_cell
confused_with: [intestinal_enterochromaffin_reg4, intestinal_eec_gip_ffar4_sik, intestinal_enteroendocrine_cell]
core_signature:
  rna:
    pos: [Tph1, Tac1, Chga, Chgb, Ffar2]
    neg: [Reg4, Afp, Gip]
---

# Enterochromaffin Cell (EC)

> 小肠 **血清素（5-HT）** 谱系的肠内分泌细胞，以 **`Tph1`（色氨酸羟化酶 1）+ `Tac1`** 判别；Haber 2017 用 smFISH 把它与 [[intestinal_enterochromaffin_reg4]] 分成两支，本页对应 **`Tph1+ / Reg4−`** 的经典 EC[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis)
- **RNA** (`10x 3′ droplet`, 533 EECs / n = 8 小鼠): +Tph1[r1], +Tac1[r1], +Chga[r1], +Chgb[r1], +Ffar2[r1], lo:Reg4[r1]（`Reg4` 几乎检不出）, -Afp[r1]
- **原位验证** (`smFISH` + ChgA `IFA`): **Reg4 探针（绿）与 Tph1 探针（红）双标**在 ChgA⁺ 上皮内分成两群 —— 本群为 **`Tph1+ Reg4−`**[r1]
- **`Ffar2` 阳性**：`Ffar2` 表达于 EEC 前体与 EC，**在 GIP 亚群中缺如**——用于与 [[intestinal_eec_gip_ffar4_sik]] 分开[r1]
- **GPCR 化学感受**：EC 富集 >10 个 GPCR（含 `Gpbar1` 胆汁酸受体）[r1]

## Distinguishing

- **vs [[intestinal_enterochromaffin_reg4]]**：EC-Reg4 为 `Reg4+ Afp+ Tph1+`；本群 `Reg4` **几近不可测**、`Afp` 阴。判别必须以 **smFISH Reg4/Tph1 双标**（而非 10x 短读长层面的 `Reg4` 单基因计数）读取[r1]。
- **vs [[intestinal_eec_gip_ffar4_sik]]**：GIP 亚群 `Gip+ hi:Ffar4`、`Ffar2` 缺如；本群 `Ffar2+`、`-Gip`[r1]。
- **vs [[intestinal_enteroendocrine_cell]]（泛 EEC）**：`Chga/Chgb/Neurog3` 为谱系门控，不能分亚群；EC 判定须 `Tph1`/`Tac1`[r1]。
- **`Sct`/`Cck` 无判别力**：`Sct` 在所有成熟 EEC 亚群中表达、`Cck` 在 5 个亚群中共表达（见 [[intestinal_eec_hormone_agnostic_taxonomy]]），不得据此把 EC 从 EEC 中划出[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0000164` 为**泛 EEC 借用**；本文未给 EC 专用 CO 编号。
- **`Reg4` 的读数限制**：`Reg4` 在 10x 3′ 短读长中检出偏低，本文以 **smFISH（Reg4 绿 / Tph1 红 + ChgA IFA）** 建立二分，故「`Reg4−`」系**原位口径**结论，不等于该基因在 EC 中绝对沉默[r1]。
- **功能证据级别**：`Tph1` 为血清素合成限速酶，属**注释性功能联想 + 表达证据**；本文未做 5-HT 产物的定量或扰动实验[r1]。
- **EEC 数目口径**：533 EEC（553 pre-doublet，已剔 16 个 `Chga/Chgb+ × Lyz1/Defa5/Defa22+` 双体）[r1]。