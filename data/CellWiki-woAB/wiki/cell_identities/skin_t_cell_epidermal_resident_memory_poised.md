---
id: skin_t_cell_epidermal_resident_memory_poised
type: cell_identity
granularity: cell_state
title: Epidermal Resident Memory-Poised T Cell (RGS1+ PPP1R15A+ CD44+ ID2+ TNFRSF18+ CD96+ TSC22D3+ DUSP4+)
aliases: [Epidermal T cell, Epidermal TRM-poised T cell, Skin TRM, Epidermal resident memory T cell, RGS1+ epidermal T cell]
cl_id: CL:0000905
parent: t_cell
confused_with: [skin_cd8_tc_il13_il22_atopic_dermatitis, skin_cd8_tc17_th17_psoriasis_epidermal]
core_signature:
  rna:
    pos: [RGS1, PPP1R15A, CD44, ID2, TNFRSF18, CD96, TSC22D3, DUSP4]
    neg: [SELL, CCR7, IL17A, IL13]
  protein:
    pos: [CD69, CD103]
    neg: [CD62L]
---

# Epidermal Resident Memory-Poised T Cell

> 表皮内 T 细胞：上调**组织驻留**基因（`RGS1`, `PPP1R15A`）、记忆/效应程序（`CD44`, `ID2`）、活化（`TNFRSF18`）与**抑制性**反馈（`TSC22D3`, `DUSP4`, `CD96`）—— 读数被作者描述为「resident-memory **poised but constrained**」（驻留记忆已就位但被负反馈约束）。

## Contexts

### Homo sapiens · Skin (normal)  <!-- adult interfollicular epidermis -->
- **RNA** (`scRNA 10x 3′`): +RGS1[r1], +PPP1R15A[r1], +CD44[r1], +ID2[r1], +TNFRSF18[r1], +CD96[r1], +TSC22D3[r1], +DUSP4[r1]
- **Compartment contrast（表皮 vs 真皮）**: 真皮 T 细胞为 +IFITM1[r1]，+IFI6[r1]，+LY6E[r1]（ISG-high），转录上更接近**外周血**；表皮 T 细胞的 TRM 程序则上皮限定
- **Treg compartment**: 真皮 Treg 高 `SELL`(CD62L)[r1]（mRNA 与蛋白层一致）；与本页的表皮驻留读数互为对照
- **Disease states**: 疾病偏斜的表皮/真皮状态分别见 [[skin_cd8_tc17_th17_psoriasis_epidermal]]（银屑病表皮）与 [[skin_cd8_tc_il13_il22_atopic_dermatitis]]（AD 真皮）

### Homo sapiens · Skin (atopic dermatitis / psoriasis)
- **RNA** (`scRNA 10x 3′`): 皮损与非皮损之间存在**共享 T 细胞克隆型**（供体内 p<0.01），说明皮损活化并非全新招募而是既有克隆的再激活[r1]
- **Clonal enrichment**: 克隆扩增最强的状态是 Tc IL13/IL22 与 Tc17/Th17（最高克隆性、最低多样性，p<0.05）；克隆型 lesional T 细胞上调 +CD63[r1], +TNFRSF18[r1], +JAML[r1]（共刺激）与 +EVL[r1], +LAT[r1], +LCK[r1], +JAK1[r1]（TCR 信号）

## Distinguishing

- **vs [[skin_cd8_tc17_th17_psoriasis_epidermal]]**: 后者为 `IL17A+ IL17F+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+` 的疾病偏斜状态；本页仅具泛驻留/记忆程序，**无 IL17/IL22 效应面板**[r1]。
- **vs [[skin_cd8_tc_il13_il22_atopic_dermatitis]]**: 后者 `IL13+ IL22+ AREG+`，位于 AD **真皮**；本页为**表皮**限定，且以 `RGS1/PPP1R15A` 组织驻留读数为主[r1]。
- **vs 循环/真皮 T 细胞**: 真皮/血侧 `IFITM1/IFI6/LY6E`（ISG）高；本页 `SELL`-low，且以 `CD96/TSC22D3/DUSP4` 读出「被约束的活化」[r1]。
- **`CD69`/`CD103` 在本页为蛋白层常用 TRM 门控**（本图谱以转录读数组），RNA 层 `RGS1`/`PPP1R15A` 是本文给出的驻留替代读数[r1]。

## Annotation Pitfalls

- **「resident-memory」≠ 效应激活**：`TNFRSF18` 高而 `TSC22D3`/`DUSP4` 同步高时，应读作「 poised/constrained」而非「激活效应态」[r1]。
- **`SELL`(CD62L) 极性**：本页及表皮 T 细胞为 `SELL`-low；若用 `SELL+` 判 T 细胞亚型，会把真皮 Treg（`SELL`-high）当作对照参考而误判本页[r1]。
- **表皮 vs 真皮分流需按取材层**：图谱为酶解分离表皮/真皮后分别建库，跨层比例不可直接比较[r1]。
- **`RGS1` 亦见于其他组织驻留淋巴细胞**（含 `CD161+ CD3−` 的先天淋巴样细胞），单基因不能定 T 细胞身份 —— 需 `CD3D/CD3E` 阳性[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 克隆性分析见 [[skin_t_cell_clonality_shared_lesional_nonlesional]]；取材偏置见 [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]]。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。