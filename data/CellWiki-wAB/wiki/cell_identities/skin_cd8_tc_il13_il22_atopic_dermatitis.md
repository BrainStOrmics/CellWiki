---
id: skin_cd8_tc_il13_il22_atopic_dermatitis
type: cell_identity
granularity: cell_state
title: CD8+ Tc IL13/IL22 — Atopic Dermatitis–Dominant Dermal T Cell (IL13+ IL22+ IFNG+ AREG+ RGS1+)
aliases: [Tc IL13/IL22, CD8+ Tc IL13/IL22, IL13+ IL22+ CD8 T cell, Tc2-like CD8 T cell, AD-dominant CD8 T cell]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [skin_cd8_tc17_th17_psoriasis_epidermal, skin_t_cell_epidermal_resident_memory_poised]
core_signature:
  rna:
    pos: [IL13, IL22, IFNG, AREG, RGS1, NR4A1, ID2, PRDM1]
    neg: [IL17A, IL17F, CD4, IL26]
  protein:
    pos: [CD8A, CD3]
    neg: [CD4]
---

# CD8+ Tc IL13/IL22 — Atopic Dermatitis–Dominant Dermal T Cell

> 表达 2 型/组织重塑细胞因子的 CD8+ T 细胞状态：`IL13+ IL22+ IFNG+ AREG+`，并带组织驻留（`RGS1`）、活化（`NR4A1/NR4A2`, `ID2`）、效应分化（`PRDM1`）与 AP-1/磷酸酶反馈（`MAP3K8`, `DUSP2`）程序；Reynolds 2021 中在**特应性皮炎皮损真皮**占优势。

## Contexts

### Homo sapiens · Skin (atopic dermatitis, lesional dermis)
- **RNA** (`scRNA 10x 3′`): +IL13[r1], +IL22[r1], +IFNG[r1], +AREG[r1], +RGS1[r1], +NR4A1[r1], +NR4A2[r1], +ID2[r1], +PRDM1[r1], +MAP3K8[r1], +DUSP2[r1]
- **Enrichment**: AD **皮损真皮** vs 非皮损 p=0.04[r1]
- **Clonality**: 本文两个**最高克隆性 / 最低多样性**状态之一（p<0.05）；与本状态配对的另一状态为 Tc17/Th17（[[skin_cd8_tc17_th17_psoriasis_epidermal]]）[r1]
- **Clonal activation program**: 克隆型 lesional T 细胞上调 +CD63[r1], +TNFRSF18[r1], +JAML[r1]（共刺激）与 +EVL[r1], +LAT[r1], +LCK[r1], +JAK1[r1]（TCR 信号）

### Homo sapiens · Skin (atopic dermatitis, non-lesional)
- **RNA** (`scRNA 10x 3′`): 与非皮损存在**供体内共享克隆型**（p<0.01），即该状态并非仅由皮损新生募集[r1]

### Homo sapiens · Skin (psoriasis)
- **RNA** (`scRNA 10x 3′`): 相对方向相反 —— 银屑病皮损的优势状态是 `IL17A/IL17F` 高、`KLRB1+ RBPJ+ CXCL13+` 的 Tc17/Th17（p<0.001）；本状态不占优势[r1]

## Distinguishing

- **vs [[skin_cd8_tc17_th17_psoriasis_epidermal]]**: 本页 `IL13/AREG`-high、`IL17A/IL17F`-neg；后者 `IL17A+ IL17F+ IL26+ KLRB1+ RBPJ+ CXCL13+`[r1]。这是 AD vs 银屑病的**互斥偏斜轴**。
- **vs [[skin_t_cell_epidermal_resident_memory_poised]]**: 后者无效应细胞因子面板，且位于表皮；本页为 **真皮**、具 2 型效应输出[r1]。
- **vs CD4+ Th2**: 本页 `+CD8A` 且 `-CD4`；跨物种不得把「Tc2」当成 Th2 同义词[r1]。
- **`PRDM1`(BLIMP-1) 与 `DUSP2`** 是效应分化的读出，非谱系门控[r1]。

## Annotation Pitfalls

- **`IL13`/`IL22` 在 10x 3′ 中 dropout 严重**：判读应结合 `AREG`/`RGS1`/`NR4A1` 等下游标志；不可因单基因阴性排除本状态[r1]。
- **`IFNG` 共表达 ≠ Th1/Tc1**：本状态同时携带 `IL13+ IL22+ IFNG+`（混合型细胞因子谱），不可据 `IFNG+` 归为经典 Tc1[r1]。
- **皮损/非皮损比例须按层**：图谱为表皮与真皮分别建库，本状态的优势**仅指真皮**层面；跨层比较无效[r1]。
- **小簇统计功效**：AD 富集 p=0.04，接近阈值 —— 作者未做独立队列验证；引用时须同时给出 p 与对照轴（L vs NL）[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 克隆性页：[[skin_t_cell_clonality_shared_lesional_nonlesional]]；对照状态：[[skin_cd8_tc17_th17_psoriasis_epidermal]]。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。