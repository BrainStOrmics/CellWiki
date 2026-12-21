---
id: fibroblast_pi16_progenitor
type: cell_identity
granularity: cell_state
title: PI16+ Perivascular Fibroblast Progenitor (c05-PI16)
aliases: [c05-PI16, PI16+ fibroblast, PI16+ progenitor fibroblast, Universal perivascular fibroblast progenitor, progF, PI16+ DPT+ stromal progenitor]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_col15a1_progenitor, mycaf_sfrp2_intermediate, pericyte]
core_signature:
  rna:
    pos: [PI16, DPT, MFAP5, ACKR3, FBN1, SLPI, CD34, CAV1]
    neg: [ACTA2, LRRC15, FAP, EPCAM, PTPRC, PECAM1]
  protein:
    pos: [CD34, CD55, PDGFRB]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [FOXP2]
---

# PI16+ Perivascular Fibroblast Progenitor (c05-PI16)

> 人类跨组织通用（universal）血管周成纤维祖细胞态；核心门控：`PI16+ DPT+ MFAP5hi CD34+ ACKR3+`，`-ACTA2 -LRRC15`。横跨 11 组织稳定存在，肿瘤中显著耗竭，是肌成纤维细胞谱系的**上游供体**之一。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x scRNA-seq`): +PI16[r1], +DPT[r1], +MFAP5[r1], +ACKR3[r1], +FBN1[r1], +SLPI[r1], +CD34[r1], +CAV1[r1], -ACTA2[r1], -LRRC15[r1]; 另见 +IGFBP6[r1], +SEMA3C[r1]
- **Chromatin** (`SCENIC regulon`): motif:FOXP2[r1]（FOXP2 regulon 直接驱动 `CD34`/`CD55`）
- **Spatial** (`10x Visium`): niche:perivascular_compartment[r1]
- **Protein** (`mIHC`): +CD34[r1], +CD55[r1], +PDGFRB[r1], -CD45[r1], -CD31[r1], -CD326(EPCAM)[r1]
- **谱系排除（RNA）**: `-EPCAM`（上皮）、`-PTPRC`（CD45，白细胞）、`-PECAM1`（CD31，内皮）、`-ACTA2`、`-LRRC15`、`-FAP`（myCAF）[r1]

### Homo sapiens · Pan-cancer / Tumour core (tumor)
- **RNA** (`10x scRNA-seq`): 相对正常组织比例从 **25% → 5%**（****）[r1]；保留 `+PI16/+DPT`，但下调 `+FBN1/+SLPI`[r1]
- **Spatial** (`Visium / Ro/e`): 富集于**肿瘤邻近正常组织（adjacent-normal）**而非肿瘤核心[r1]
- **状态维持**（体外刺激）: `+CXCL12`、`+IL6`、`+LIF` 维持祖细胞态；`+TGFB1` 驱动向肌成纤维细胞分化；`+TNFa`/`+IL1a` 转向 iCAF[r1]

### Homo sapiens · Various tissues (inflamed)
- **RNA** (`10x scRNA-seq`): 炎症为**中间激活态**——c05 比例轻度下降，组织特异性 FC 仍保留[r1]
- **Niche** (`NicheNet`): niche:cellular_module_CM1[r1]（与 [[mycaf_sfrp2_intermediate]]、CX3CR1+ CD8 Temra、CD14+ 单核、LYVE1+ 巨噬细胞共存，血管周抗肿瘤）→ 见 [[fibroblast_cellular_module_cm1_antitumor]]

### Homo sapiens · Various tissues (tumor)  <!-- perivascular / CM1 variant -->
- **Ligand–receptor** (`NicheNet`): +CCL5（配体）→ `ACKR4` on CD8 memory T cells → 招募记忆 CD8 T[r1]；另见 CD34–SELL、CXCL12–ACKR3、ADAM15–ITGB1、C3–C3AR1、SEMA3C–NRP1[r1]
- **Program** (`activation score`): 全谱系中激活评分最低端（健康 < 炎症 < 肿瘤）→ 见 [[fibroblast_activation_score_gradient]]

## Distinguishing

- **vs [[fibroblast_col15a1_progenitor]]（c03-COL15A1）**: 同为通用祖细胞，但 c05 定位于**血管周**、以 `PI16/MFAP5/ACKR3/FBN1/SLPI` 为特征；c03 定位于**上皮周/基底膜**、以 `COL15A1/LAMA2/COL18A1/APOD/APOE/IGF1/MDK` 为特征[r1]。二者共享 `+CD34`、`+DPT` 与 `FOXP2` regulon[r1]。
- **vs [[mycaf_sfrp2_intermediate]]（c16-SFRP2）**: c16 已获得 `+SFRP1/SFRP2/SFRP4`、肌成纤维细胞特征升高；c05 为 `-SFRP1 -SFRP2`、`-ACTA2`[r1]。
- **vs [[pericyte]]（c08-RGS5）**: 壁细胞以 `+RGS5/+ACTA2/+MCAM` 为特征，c05 为 `-ACTA2 -RGS5`[r1]。
- **vs 组织特异性静息成纤维细胞（c02-ADAMDEC1 / c10-PRG4 / c06-ADH1B）**: 那些仅在单/少数组织中占优，c05 为**跨 11 组织通用**簇（universal FC）[r1]。

## References

- [r1] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **跨模态解耦**：`PI16` 为短转录本且 GC 含量高，10x 3' scRNA-seq 中 dropout 明显；snRNA-seq/Visium 亦偏低。蛋白层 `CD34+ CD55+ PDGFRB+` 可作为稳健替代门控[r1]。
- **来源与命名**：原始簇标签 `c05-PI16`，正文亦称 "progF"（progenitor fibroblast）组成成分；`CL:0000057` 为宽带锚点，非亚型特异[r2]。
- **谱系位置**：c05 →（IL1β + TGFβ）→ [[mycaf_sfrp2_intermediate]] → [[mycaf_lrrc15_terminal]]；该链条为计算推断（RNA velocity / PAGA / CellRank），**未做体内谱系示踪**[r1]。详见 [[myofibroblast_terminal_differentiation_convergence]]。
- **预后方向**：c05 与 c03 合称 progF；**progF-hi/myoF-lo** 显著预后更好（pan-cancer HR 0.74, p<0.001）→ 见 [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- **命名坑点**：文献中 `PI16+` 成纤维亦被称作 "universal progenitor" / "perivascular adventitial fibroblast"，与小鼠 `Pi16+` 通用成纤维祖细胞对应，但**不能直接等同**于小鼠数据[r1]。