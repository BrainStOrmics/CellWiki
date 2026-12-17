---
id: intestinal_microfold_cell
type: cell_identity
granularity: cell_type
title: Microfold (M) Cell (RANKL-induced; Tnfaip2/M-sec+ Gp2+; FAE-restricted, 0.38% of FAE; absent from primary survey)
aliases: [M cell, Microfold cell, Microfold (M) cell, Tnfaip2+ M cell, Gp2+ M cell, M-sec+ cell, FAE M cell]
cl_id: CL:0000682
parent: epithelial_cell
confused_with: [intestinal_enterocyte, intestinal_goblet_cell, intestinal_tuft_cell, dendritic_cell]
core_signature:
  rna:
    pos: [Tnfaip2, Gp2, SpiB]
    neg: [Dclk1, Chga, Muc2, Lyz1]
  protein:
    pos: [GP2, M-SEC]
    neg: [DCLK1]
---

# Microfold (M) Cell

> 滤泡相关上皮（**FAE**，follicle-associated epithelium）内特化的**抗原取样**上皮细胞：由 **RANKL** 信号诱导，`Tnfaip2`（**M-sec**）+ `Gp2` 判别；**在 Haber 2017 的初始（primary）上皮调查中几乎缺席（1/7,216）**，需**FAE 分离**或 **RANKL 器官培养**才能回收[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis, FAE) 
- **RNA** (`10x 3′ droplet`, **4,700 FAE cells** / n = 5 小鼠): +Tnfaip2[r1], +Gp2[r1], +转录因子（如 `SpiB`，FDR < 0.001，Fisher 合并 p）[r1]
- **比例**：FAE 内 **0.38%**，构成 **18 细胞** 的 in vivo 簇；**富集 p < 1e-4**[r1]
- **缺席于 primary survey**：7,216 细胞中仅 **1 个** M-signature⁺ 细胞 —— 属**检出下限**问题（0.38% < 0.75% 阈值），见 [[negative_binomial_sampling_power_model_iec]][r1]

### Mus musculus · Small Intestine (RANKL-treated organoids)
- **RNA** (`10x 3′ droplet`, **5,434 organoid cells** / n = 4 池化孔): **384 个 RANKL 诱导 M 细胞**；RANKL 处理 **0 / 3 / 6 天** 时间序列诱导 M 程序[r1]
- **交叉验证**：**体外（in vitro）signature 在体内（in vivo）FAE 中验证成立**（FDR < 0.001；Fisher 合并 p）[r1]
- **工作流/工具**：见 [[fae_follicle_associated_epithelium_isolation]]

## Distinguishing

- **vs [[intestinal_enterocyte]]**：吸收性 enterocyte 为 `-Tnfaip2/-Gp2`、`Lct+ Fabp6+`；本群为 RANKL 依赖的 FAE 限定群[r1]。
- **vs [[intestinal_paneth_cell]]**：Paneth 为 `Lyz1+ Defa+`（`Lyz1` 阳）；本群 `Lyz1` 阴、`-Chga`（非 EEC 谱系）[r1]。
- **vs [[intestinal_goblet_cell]]**：goblet 为 `Klf4+ Muc2+ Retnlb+`；本群 `Muc2` 阴[r1]。
- **vs [[intestinal_enteroendocrine_cell]]**：EEC 为 `Chga/Chgb+`；本群 `Chga` 阴[r1]。
- **vs [[intestinal_tuft_cell]]**：tuft 为 `Dclk1+ Trpm5+ Il25+`；本群 `-Dclk1`[r1]。
- **vs 树突状细胞/免疫细胞**：M 细胞为 `EPCAM+` 上皮、`-Ptprc`；其抗原摄取功能不等同于 haematopoietic DC（本文未做 DC 侧比较）[r1]。
- **频率判读陷阱**：**「未回收 ≠ 不存在」** —— primary survey 缺席是 0.38% 流行率低于 0.75% 检出下限所致，不得据此判 M 细胞在稳态小肠不存在[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0000682`（M cell / microfold cell）为本体借用；`parent: epithelial_cell`。
- **统计口径与限制（必读）**：**体内 signature 基于 n = 18 细胞簇**，采用 **in vitro/in vivo Fisher 合并 p** 推断（FDR < 0.001）——属低细胞数推断，非独立重复定量[r1]。
- **FAE 可视化使用 50 细胞降采样**（作者自陈）[r1]。
- **`Tnfaip2`（M-sec）** 为 RANKL 下游的膜 trafficking 效应分子；本文证据为**表达 + 诱导时间序列**，未做 M-sec 蛋白层或抗原转运功能实验[r1]。
- **GWAS 关联**：作者报告 M 细胞 signature 与免疫应答相关 GWAS 信号的关联；属**富集性联想**（非因果）[r1]。
- **物种**：仅小鼠；人类 M 细胞的本页 marker 不得直接搬运[r1]。