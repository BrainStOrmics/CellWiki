---
id: limb_mesenchyme_distal_rdh10_interdigital_death
type: cell_identity
granularity: cell_state
title: RDH10+ Distal Mesenchyme — LHX2+ MSX1+ Retinaldehyde-Synthesizing Interdigital Cell-Death Domain
aliases: [RDH10+ distal mesenchyme, RDH10+ DistMes, interdigital distal mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_mesenchyme_transitional_irx1_msx1_digit_boundary]
core_signature:
  rna:
    pos: [RDH10, MSX1, LHX2]
    neg: [IRX1]
---

# RDH10+ Distal Mesenchyme

> autopod 三域之一：`LHX2+ MSX1+` 且 **`RDH10+`** —— 合成**视黄醛（retinaldehyde）**，为**视黄酸驱动的指间细胞死亡**提供底物[r1]。
> 属**增殖性**域；**被排除于 `FGF10` 域**，与 **IDS（指间间隙）** 相邻[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / autopod, PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +RDH10[r1], +LHX2[r1], +MSX1[r1], -IRX1[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:interdigital[r1] — 相邻 [[limb_ids_vs_digit_cell_death_survival_module|IDS]]；**`FGF10` 域被明确排除**[r1]
- **Proliferation**: 三 autopod 域均增殖[r1]

## Distinguishing

- **vs [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]**: 共享 `+LHX2 +MSX1`；判别轴是 **`RDH10`**（本域 `+`，远端域 `-`）[r1]。
- **vs [[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]**: 过渡域为 `+IRX1`；本域 `-IRX1`[r1]。
- **vs 指间间隙（IDS）细胞死亡程序**: IDS 的细胞死亡装置包括 **BMP2、BMP7、ADAMTS1、RDH10、CRABP1**，以及并指相关基因 **DLX5、MYCN、TWIST1**；数字程序侧为 **CYP26B1**（视黄酸分解代谢）、**TGFB2**、**WWP2**、**PIEZO2**、**C1QL1** —— 见 [[limb_ids_vs_digit_cell_death_survival_module]][r1]。**`RDH10` 是 IDS 侧富集基因**，故本域是 IDS 程序的**细胞供给者**，而**不是** IDS 本身。

## Annotation Pitfalls

- **`RDH10` 是代谢酶而非"细胞死亡执行"标记**：本域提供**视黄醛**底物；**视黄酸分解代谢在数字侧由 `CYP26B1` 执行** —— 把 `RDH10+` 读作"正在死亡的细胞"或把 `CYP26B1+` 读作"IDS 基因"都会反向[r1]。
- **`RDH10` 的器官广谱性**：`RDH10` 在胚胎多组织参与视黄酸合成，**不可**用作"肢间充质"的跨组织门控。
- **与远端域的高度转录组相似**：本域与 [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]] 共享 `LHX2/MSX1`，仅 `RDH10`（与 `TFAP2B`/`SP9`）分域 —— 在只做解离聚类、无空间信息时极易混簇[r1]。
- **IDS 轴的时间/平面限定**：IDS vs digit 的差异表达是 **PCW6.2 足板、冠状（coronal）切面** 的比较；**其余数字无显著 DEG（统计效力受限）**，仅大趾给出 ID2/ZNF503/PLK2/LEMD1 上调、HOXD11 下调 —— 不可外推到所有数字或所有切面[r1]。
- **Visium 分辨率**：原文自陈空间分辨率低、scRNA 与 Visium 覆盖面不匹配；**同一像素 `FGF8+FGF10` 仅 0.05**，说明邻近配体的域归属须以像素级共定位统计为准，而非"相邻即共表达"[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **autopod 三域**：见 [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]、[[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]；本域为三者中唯一 `RDH10+`[r1]。
- **FGF10 排斥**：`FGF10` 位于足板近指骨处并被排除于本域与 IDS —— 见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]（`FGFR2–FGF10` 共定位 0.89）[r1]。
- **与指骨/软骨**：指骨侧富集 `C1QL1`（与 `COL2A1` 相关）、以及短指症相关基因 `NOG`、`PTH1R`、`COL11A2`、`SOX9`、`FGFR3`[r1]。
- **数据基础**：125,955 scRNA-seq 细胞 / 67 簇；Visium PCW5–PCW8，Space Ranger v1.1.0；PCW6 穿透 18 min、更老样本 24 min，10 μm 冰冻切片[r1]。