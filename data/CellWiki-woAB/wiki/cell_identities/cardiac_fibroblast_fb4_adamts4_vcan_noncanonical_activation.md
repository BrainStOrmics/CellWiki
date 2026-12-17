---
id: cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation
type: cell_identity
granularity: cell_state
title: Cardiac Fibroblast FB-S4 (cluster 14) — ADAMTS4+ VCAN+ AXL+ Non-Canonical Activation State (POSTN/FAP/COMP-Negative)
aliases: [FB-S4, FB S4, Cluster 14, FB4 (Tucker 2020), ADAMTS4+ VCAN+ AXL+ cardiac fibroblast, Non-canonical activated cardiac fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, cardiac_activated_fibroblast_fb4_postn, cardiac_fibroblast_fb3_nox4_igf1, pericyte, smooth_muscle_cell]
core_signature:
  rna:
    pos: [ADAMTS4, VCAN, AXL, DCN, ELN, ABCA6]
    neg: [POSTN, FAP, COMP, PTPRC, PECAM1]
---

# Cardiac Fibroblast FB-S4 (cluster 14) — ADAMTS4+ VCAN+ AXL+ Non-Canonical Activation State

> 心脏成纤维细胞 **cluster 14** 的重塑/促纤维化状态：判别基因为 `ADAMTS4`、`VCAN`、`AXL`（各 AUC 0.69）[r1]。关键**阴性结果**：本簇对 `POSTN`、`MYH11`、`FAP`、`CHAD`、`COMP` **均无富集** —— 即任何以 POSTN/FAP 为轴的心肌成纤维细胞注释体系都会把该群系统性误标为「myofibroblast」[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — four chambers, lateral wall)
- **RNA** (`snRNA`, 10x 3' v2, CellBender + scVI, 287,269 nuclei / 7 donors / LA·RA·LV·RV): +ADAMTS4[r1], +VCAN[r1], +AXL[r1]（子簇判别阈值：AUC >0.65 且 lnFC >0.50；三者并列的绝对值均为 0.69）
- **RNA** (negative, **explicitly tested**): **no enrichment** of +POSTN[r1], +MYH11[r1], +FAP[r1], +CHAD[r1], +COMP[r1] —— 本簇不是肌成纤维/收缩壁细胞表型
- **RNA** (`snRNA`, 泛间质成纤维细胞继承程序): +DCN[r1], +ELN[r1], +ABCA6[r1]（与 clusters 1/2/14 共享，无判别力）
- **In situ** (`RNA-ISH`, 心肌实质): `DCN` 定位显示本簇为**器官-wide 间质（organ-wide interstitial）**分布 —— 不是局灶病变区限定的群，四个腔室均见[r1]
- **Compositional delta** (`snRNA`): 成纤维细胞占 post-QC 核 **32.4%**（cluster 1/2/14）；FB-S4 为其中三个具独立生物学子簇之一（另二为 FB-S2 `NPPA`-enriched、FB-S3 `NOX4/IGF1`）[r1]
- **Chamber contrast** (`snRNA`): 成纤维细胞腔室 DEG **765**（非心肌细胞之首，高于 EC 354 / MΦ 320 / PC 125）；**右心房为最 divergent 腔室**；成纤维细胞方向翻转基因（`CILP`、`ITGBL1`：LA+ RV−，在 atrial 与 ventricular 对比间符号相反）是腔室 DE 分析的警示[r1] —— 见 [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]
- **Heritability / druggability** (`LDSC` + tier-1 druggable genome): fibroblast 为 9 个具选择性可药靶基因的区室之一（见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]]）[r1]

## Distinguishing

- **vs [[cardiac_activated_fibroblast_fb4_postn]]（关键歧义，必须显式声明）**: 两页均被称作「FB4」，但**来源文献与 marker 轴完全不同** —— 该页 [r1] 为 Kanemaru 2023 的 `FB4_activated`（`POSTN+ TNC+ COL1A1/2/3A1+ FN1+ TGFBR1/3+`，SAN 中央核心 + 室间隔应激生态位，DCM/HCM 扩增）；本页为 **Tucker 2020 cluster 14**（`ADAMTS4+ VCAN+ AXL+`，`POSTN-/FAP-/COMP-`，器官-wide 间质）。**二者不得合并为同一 `cell_state`，也不得互相搬运 marker**：本页不得以 `POSTN+` 作为门控，该页不得以 `VCAN+/ADAMTS4+` 作为门控。
- **vs [[fibroblast]]（泛成纤维细胞门控）**: 泛 FB 由 `COL1A1/DCN/LUM/PDGFRA` 定义；本页判别轴为 `ADAMTS4/VCAN/AXL` 叠加于泛间质程序之上[r1]。`DCN/ELN/ABCA6` 单独阳性不构成 FB-S4 判别。
- **vs [[cardiac_fibroblast_fb3_nox4_igf1]]（同文献 FB-S3）**: FB-S3 判别基因为 `NOX4` (AUC 0.70) / `IGF1` (0.69)，与本页判别集**无交集**；两页共享 clusters 1/2/14 的泛间质程序。不得因二者均带「fibrosis/activation」语义而合并。
- **vs [[pericyte]] / [[smooth_muscle_cell]]**: 本簇**明确 `MYH11` 无富集**[r1]，故既非收缩性壁细胞亦非典型 myCAF；判型不得依据 `ACTA2`（在 myCAF 与壁细胞间共享）。
- **谱系纯度门控（非本页专属）**: `-PTPRC`（非免疫）、`-PECAM1`（非内皮）、`-EPCAM`（非上皮）[r1]；`AXL` 是巨噬细胞/免疫标记的**双向陷阱** —— `AXL+` 单独阳性不得判为髓系（须联合 `PTPRC/CD68/C1QA` 排除）。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页为 `cell_state`（`parent: fibroblast`）——cluster 14 在 17 簇 / >20 子簇体系中以子簇 marker 定义；`cl_id: CL:0000057` 借用自父代成纤维细胞本体术语，**不表示**存在独立的 FB-S4 CL 编号。
- **命名去冲突**：`FB-S4`/`Cluster 14` 为本文标签（已收入 `aliases`）；`FB4` 一裸名在两篇文献中指向不同状态，本库凡引用必须写全**体系限定名**（`Tucker 2020 FB-S4` vs `Kanemaru 2023 FB4_activated`），并在工作区根 `contradictions.md`（条目 31）中登记该同名异簇。
- **「非经典激活」的读法**：本页的阴性结果是本文最重要的可操作结论 —— 它**重定义了心脏成纤维细胞激活**，即存在**不依赖 POSTN/FAP/COMP** 的促纤维化/重塑程序（`ADAMTS4` 为 aggrecan 降解酶、`VCAN` 为 versican 基质聚糖、`AXL` 为 TAM 受体酪氨酸激酶）[r1]。但这仍是**转录关联**，本文无功能或谱系追踪验证。
- **AUC 下限提醒**：本文子簇判别阈值为 AUC >0.65（非 0.70），`ADAMTS4/VCAN/AXL` 的 0.69 属**刚过阈**的量级 —— 在低深度核里 dropout 概率高，阴性簇 ID 可能把本簇漏掉；作者亦自陈 **AUC 高不代表其他细胞类型中不表达**[r1]。
- **样本量 caveat**：7 例供体（4 女 / 3 男）、无结构性心脏病；罕见细胞类型对差异表达**功效不足**；**非心肌细胞腔室差异基因出现方向翻转**（`CILP`/`ITGBL1`），故任何「LA+ RV−」式极性不得跨腔室对比直接搬运。
- **snRNA 偏置与 QC**：3' poly-A 核内定量，非多聚腺苷酸化转录本低读；本文排除 clusters 5/12、CM-S5、EC-S5 的**胞质片段伪影**（见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]），本簇不在排除之列。环境/胞质溢出可产生错配腔室转录本（如 FB-S2 中检出 `NPPA`、P-S2 中检出 `VWF`）[r1]，故本簇的 `ADAMTS4/VCAN/AXL` 亦应在 RNA-ISH 层面正交确认。