---
id: skin_cd8_tc17_th17_psoriasis_epidermal
type: cell_identity
granularity: cell_state
title: CD8+ Tc17 / Th17 — Psoriasis-Dominant Epidermal T Cell (IL17A+ IL17F+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+)
aliases: [Tc17, Th17, CD8+ Tc17, Tc17/Th17, IL17A+ epidermal T cell, Tc17 psoriasis]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [skin_cd8_tc_il13_il22_atopic_dermatitis, skin_t_cell_epidermal_resident_memory_poised]
core_signature:
  rna:
    pos: [IL17A, IL17F, IL22, IL26, KLRB1, RBPJ, CXCL13]
    neg: [IL13, AREG, CD4]
  protein:
    pos: [CD8A, CD3]
    neg: [CD4]
---

# CD8+ Tc17 / Th17 — Psoriasis-Dominant Epidermal T Cell

> IL-17 轴效应 T 细胞状态：`IL17A+ IL17F+ IFNG+ IL22+ IL26+ KLRB1+ RBPJ+ CXCL13+`；Reynolds 2021 中在**银屑病皮损表皮**占优势（p<0.001），且与 AD 真皮的 Tc IL13/IL22 构成互斥的疾病偏斜配对。

## Contexts

### Homo sapiens · Skin (psoriasis, lesional epidermis)
- **RNA** (`scRNA 10x 3′`): +IL17A[r1], +IL17F[r1], +IFNG[r1], +IL22[r1], +IL26[r1], +KLRB1[r1], +RBPJ[r1], +CXCL13[r1]
- **Enrichment**: **皮损表皮** vs 对照 p<0.001（本文疾病偏斜最强的方向性之一）[r1]
- **Compartment**: 优势区室为**表皮**（对照：AD 优势状态在真皮）[r1]
- **Clonality**: 与 Tc IL13/IL22 同为最高克隆性 / 最低多样性状态（p<0.05）；皮损与非皮损在**同一供体内共享克隆型**（p<0.01）[r1]
- **Clonal activation program**: 克隆型 lesional T 细胞上调 +CD63[r1], +TNFRSF18[r1], +JAML[r1]（共刺激）与 +EVL[r1], +LAT[r1], +LCK[r1], +JAK1[r1]（TCR 信号）

### Homo sapiens · Skin (psoriasis, non-lesional)
- **RNA** (`scRNA 10x 3′`): 与皮损共享克隆型（p<0.01）→ 支持「既有克隆在非皮损即已驻留、皮损处再激活」的解读[r1]

### Homo sapiens · Skin (atopic dermatitis)
- **RNA** (`scRNA 10x 3′`): AD 侧优势状态为 `IL13+ IL22+ AREG+` 的 [[skin_cd8_tc_il13_il22_atopic_dermatitis]]（真皮）；本状态不占优势[r1]

## Distinguishing

- **vs [[skin_cd8_tc_il13_il22_atopic_dermatitis]]**: 本页 `IL17A/IL17F/IL26/KLRB1`-high、`IL13/AREG`-neg；后者相反[r1]。
- **vs [[skin_t_cell_epidermal_resident_memory_poised]]**: 后者为泛表皮驻留/记忆预置态（`RGS1+ PPP1R15A+ CD96+ TSC22D3+`），无 IL-17 效应面板；本页为效应输出态[r1]。
- **CD8+ Tc17 vs CD4+ Th17**: 本页 `parent: cd8_t_cell`（`+CD8A -CD4`）；克隆/细胞因子谱高度重叠，作者将其并记在 `Tc17/Th17` 同一状态名下 —— 引用时须写明是 CD8 侧还是 CD4 侧[r1]。
- **`CXCL13` 亦见于三级淋巴结构相关 T 细胞**：本页在表皮内，不应据此推为 TLS 相关（该图谱未做 TLS 空间定位）[r1]。

## Annotation Pitfalls

- **`IL17A`/`IL17F` 在 10x 3′ 低丰度**：单基因阴性不可排除；本状态更稳的读数是 `KLRB1`(CD161) + `IL22`/`IL26` + `CXCL13` 组合[r1]。
- **`KLRB1`(CD161) 共享于 ILC 与 NK**：判型须以 `CD3D/CD3E` 阳性区分（皮肤 ILC 侧的门控为 `CD161+ CD3−`）[r1]。
- **「Tc17/Th17」合并命名**：图谱把它作为单一状态报告，但 CD8 与 CD4 侧在单细胞层面可分；跨图谱引用必须注明细胞型，避免把 CD4 侧的 `CD4+ RORC+` 结论套到 CD8 侧[r1]。
- **优势区室是表皮**：若用全皮肤匀浆 bulk 验证，表皮/真皮比例会被稀释；须按层取材[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 克隆性页：[[skin_t_cell_clonality_shared_lesional_nonlesional]]；对照状态：[[skin_cd8_tc_il13_il22_atopic_dermatitis]]。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。