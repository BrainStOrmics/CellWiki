---
id: fibroblast_col15a1_progenitor
type: cell_identity
granularity: cell_state
title: COL15A1+ Peri-Epithelial Fibroblast Progenitor (c03-COL15A1)
aliases: [c03-COL15A1, COL15A1+ fibroblast, COL15A1+ progenitor fibroblast, Universal peri-epithelial fibroblast progenitor, progF, CD34+ CD55+ FOXP2+ fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_pi16_progenitor, icaf_mmp1_inflammatory_myof, mycaf_sfrp2_intermediate]
core_signature:
  rna:
    pos: [COL15A1, DPT, LAMA2, COL18A1, APOD, APOE, IGF1, MDK]
    neg: [ACTA2, MMP1, LRRC15, EPCAM, PTPRC, PECAM1]
  protein:
    pos: [CD34, CD55]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [FOXP2]
---

# COL15A1+ Peri-Epithelial Fibroblast Progenitor (c03-COL15A1)

> 人类跨组织通用（universal）**上皮周/基底膜**成纤维祖细胞态；核心门控：`COL15A1+ DPT+ LAMA2+ COL18A1+ APOD+ APOE+`、`+CD34 +CD55`、FOXP2 regulon。与 c05-PI16 并列为系统发育中的两大**通用祖细胞（progF）**之一。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x scRNA-seq`): +COL15A1[r1], +DPT[r1], +LAMA2[r1], +COL18A1[r1], +APOD[r1], +APOE[r1], +IGF1[r1], +MDK[r1], -ACTA2[r1], -MMP1[r1]
- **Chromatin** (`SCENIC regulon`): motif:FOXP2[r1]（FOXP2 → `CD34`、`CD55` 靶基因）
- **Spatial** (`10x Visium`): niche:peri_epithelial_basement_membrane[r1]
- **Protein** (`mIHC`): +CD34[r1], +CD55[r1], -CD45[r1], -CD31[r1], -CD326[r1]
- **谱系排除（RNA）**: `-EPCAM`（上皮）、`-PTPRC`（CD45）、`-PECAM1`（CD31）、`-ACTA2`、`-LRRC15`、`-MMP1`[r1]

### Homo sapiens · Pan-cancer / Adjacent-normal (tumor)
- **RNA** (`10x scRNA-seq`): 在**肿瘤邻近正常组织（adjacent normal）中占优势**，肿瘤核心中下降[r1]；组成 progF 的高表达端
- **Niche** (`NicheNet`): niche:cellular_module_CM2[r1]（与 naive/memory T 细胞 + cDC2 共存，**抗肿瘤、预后良好**）
- **Program** (`activation score`): 位于激活梯度低端（健康 < 炎症 < 肿瘤）→ 见 [[fibroblast_activation_score_gradient]]

### Homo sapiens · Gut / Skin (inflamed)  <!-- inflammatory-prone tissues -->
- **RNA** (`10x scRNA-seq`): 向 [[icaf_mmp1_inflammatory_myof]]（c19-MMP1）过渡；**IFN + TGFβ** 双信号驱动 `c03 → c19`[r1]
- **Lineage** (`RNA velocity / PAGA`): 亦可经 [[mycaf_sfrp2_intermediate]] 走向 [[mycaf_lrrc15_terminal]][r1]
- **Ligand input** (`NicheNet`): `TGFB1` 为最强促分化配体；`TNFα`/`IL1α` 偏向 iCAF[r1]

### Homo sapiens · Small intestine & Colon (fetal, 8–22 PCW)  <!-- fetal counterpart: S2 peri-cryptal telocyte, r3 -->
- **RNA** (`10x 3' droplet`, full-thickness fetal gut, 24,081 间充质细胞): 胎儿对应群为 **S2 隐窝周 telocyte**（Kinchen S1–S4 命名法）—— `+F3[r3]`, `+NPY[r3]`, `+FOXL1[r3]`, `+PDGFRA[r3]`, `+POSTN[r3]`, `+BMP5[r3]`；三个 S2 簇表达 **TGF-β 超家族（`BMP2`/`BMP4`/`BMP5`）** 与**非经典 WNT（`WNT5A`/`WNT5B`）**、以及 `DLL1–NOTCH2` 与 `NRG1`[r3]
- **Spatial** (`IHC`): `F3+` 信号呈**丘状（hillocks）**，随绒毛出现而升高；11 / 15 / 20 PCW 三个时间点验证[r3]
- **RNA** (`10x 3' droplet`, 区域差异): **终末回肠 vs 结肠 S2 之间 885 个 DEG** — 结肠 `POSTN` 高、终末回肠 `PDGFRA` 高；说明**位置身份先于绒毛/隐窝形成**确立 → 见 [[fetal_gut_proximodistal_identity_precrypt_formation]]
- **Spatial** (`10x Visium deconvolution`): niche:peri_cryptal / subepithelial[r3] → 见 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]
- **Lineage** (`Monocle + RNA velocity`): S2 由未成熟 **S3** 分支而来（S3 分支点受 **NR2F1** 调控）→ 见 [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]

## Distinguishing

- **vs [[fibroblast_pi16_progenitor]]（c05-PI16）**: 同为通用祖细胞且共享 `+CD34/+CD55/+DPT` 与 FOXP2 regulon；**c03 = 上皮周/基底膜**（`COL15A1/LAMA2/COL18A1/APOD/APOE/IGF1/MDK`），**c05 = 血管周**（`PI16/MFAP5/ACKR3/FBN1/SLPI`）[r1]。
- **vs [[icaf_mmp1_inflammatory_myof]]（c19-MMP1）**: c19 为 `+MMP1 +SOD2 +CXCL1 +ICAM1 +ISG15` 的炎症-肌成纤维杂合态；c03 为 `-MMP1 -CXCL1`[r1]。
- **vs [[mycaf_sfrp2_intermediate]]（c16-SFRP2）**: c16 高表达 `+SFRP1/SFRP2/SFRP4/+IGF2`，肌成纤维特征更前移；c03 为 `-SFRP1 -SFRP2`[r1]。
- **通用 vs 组织特异**: c03 与 c05 是仅有的两个**通用祖细胞簇**；[[fibroblast_adamdec1_lamina_propria]]（c02，结肠为主）、c10-PRG4（滑膜专属）、c06-ADH1B（肺为主）为组织特异 FC[r1]。

## References

- [r1] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, J., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **跨模态解耦**：`COL15A1` 在 scRNA-seq 中检出尚可，但 `LAMA2`/`COL18A1` 因长转录本在 3' 端计数中偏低；mIHC 层面 `CD34+ CD55+` 蛋白门控更稳健[r1]。
- **来源与命名**：原始簇标签 `c03-COL15A1`；与 [[fibroblast_pi16_progenitor]] 共同被计为 "progF"（progenitor fibroblast）签名组成[r1]。
- **谱系位置**：c03 →（IFN + TGFβ）→ c19（炎症倾向组织）；c03 → c16 → c04（肿瘤）。均为计算推断（velocity/PAGA/CellRank），**未做体内谱系示踪**[r1] → 见 [[myofibroblast_terminal_differentiation_convergence]]。
- **预后方向**：progF-hi/myoF-lo 显著预后更好（pan-cancer HR 0.74）→ 见 [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- **命名坑点**：`COL15A1+` 成纤维在其它文献常被称为 "basement-membrane fibroblast" 或 "CD34+ podoplanin+ adventitial fibroblast"，跨数据集合并前须核对组织来源与 `PI16` 状态[r2]。
- **胎儿等价群的映射级别（r3 新增）**：r3 的 **S2 隐窝周 telocyte**（`F3+ NPY+ FOXL1+`）与本页 c03-COL15A1 的"上皮周/基底膜"生态位**一致**，但两者来自**不同命名体系**（Kinchen S1–S4 vs 本文 fibroblast cluster 编号）与**不同生命阶段**；`COL15A1` 本身未在 r3 的 S2 簇描述中作为门控列出，因此视为**生态位/程序层面的等价**，而非"同一簇"的身份等同。
- **Caveat（r3 的推断层级）**：`BMP2/4/5` + `WNT5A/5B` + `DLL1–NOTCH2` 的 S2→上皮信号为**表达 + 空间邻接**推断；`S3 → S2` 分支为 RNA velocity/Monocle 计算推断，**无体内谱系示踪**[r3]。
- **Caveat（F3 hillocks）**：`F3` 的丘状信号仅 IHC 定性（11/15/20 PCW 三点），无定量；885 DEG 为**终末回肠 vs 结肠**的两两比较，仅提示位置程序，非机制。