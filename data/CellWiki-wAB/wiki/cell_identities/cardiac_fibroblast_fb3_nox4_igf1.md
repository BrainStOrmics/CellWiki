---
id: cardiac_fibroblast_fb3_nox4_igf1
type: cell_identity
granularity: cell_state
title: Cardiac Fibroblast FB-S3 — NOX4+ IGF1+ Fibrosis-Associated State (Tucker 2020)
aliases: [FB-S3, FB S3, FB3 (Tucker 2020), NOX4+ IGF1+ cardiac fibroblast, Fibrosis-associated cardiac fibroblast FB-S3]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, cardiac_activated_fibroblast_fb4_postn, cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation, pericyte]
core_signature:
  rna:
    pos: [NOX4, IGF1, DCN, ELN, ABCA6, ABCA8, ABCA9]
    neg: [PTPRC, PECAM1, EPCAM]
---

# Cardiac Fibroblast FB-S3 — NOX4+ IGF1+ Fibrosis-Associated State

> 成人心脏间质成纤维细胞（clusters 1/2/14；泛 FB 门控 `DCN+ ELN+ ABCA6/8/9+`）内部的一个**纤维化相关状态**：`NOX4`（AUC 0.70）与 `IGF1`（AUC 0.69）为其判别基因[r1]。`NOX4` 是 NADPH 氧化酶亚型（ROS 生成），故本状态的读法是**氧化应激/纤维化倾向**，而非肌成纤维细胞收缩表型。

## Contexts

### Homo sapiens · Heart (adult, normal — four chambers, lateral wall)
- **RNA** (`snRNA`, 10x 3' v2, CellBender + scVI, 287,269 nuclei / 7 donors / LA·RA·LV·RV 侧壁): +NOX4[r1], +IGF1[r1]（判别阈值：子簇 AUC >0.65 且 lnFC >0.50）
- **RNA** (`snRNA`, 泛间质成纤维细胞继承程序): +DCN[r1], +ELN[r1], +ABCA6[r1], +ABCA8[r1], +ABCA9[r1] —— 该程序与 clusters 1/2/14 共享，**无判别力**，仅作 FB 谱系归属依据
- **In situ** (`RNA-ISH`, 心肌实质): `DCN` 定位读作**间质性（interstitial）**分布，即本状态属心肌间质而非心外膜/血管外膜[r1]
- **Compositional delta** (`snRNA`, 成纤维细胞区室): 成纤维细胞占 post-QC 核 **32.4%**，为心脏第二大区室（cluster 1/2/14）；FB-S3 为其中三个具独立生物学子簇之一[r1]
- **Chamber contrast** (`snRNA`, per-chamber DEG): 成纤维细胞是**非心肌细胞中腔室差异最大**的区室（**765 DEGs**），高于内皮 354、巨噬细胞 320、周细胞 125；**右心房为全体谱系中最 divergent 的腔室**[r1] —— 见 [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]
- **Heritability / druggability** (`LDSC` + tier-1 druggable genome): FB 为 9 个具细胞类型选择性可药靶基因的区室之一（adipocyte 17 > CM 14 > **fibroblast 9**）[r1]

## Distinguishing

- **vs [[fibroblast]]（泛成纤维细胞门控）**: 泛 FB 由 `COL1A1/DCN/LUM/PDGFRA` 定义；本页判别轴是 **`NOX4+ IGF1+`** 叠加于泛间质程序之上[r1]。`DCN/ELN/ABCA6/8/9` **单独阳性不构成 FB-S3 判别**（三者共享于 clusters 1/2/14 全部）。
- **vs [[cardiac_activated_fibroblast_fb4_postn]]（POSTN+ 肌成纤维轴）**: 该页以 `POSTN+ TNC+` + TGFβ 受体（`TGFBR1/TGFBR3`）为激活判据，并在 DCM/HCM 与室间隔应激生态位扩增；FB-S3 的判别基因为 `NOX4/IGF1`，**不依赖 POSTN/FAP 轴**——NoX4 读作 **ROS/氧化应激倾向**，与 POSTN 型基质输出是不同的激活维度[r1]。
- **vs [[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]]（同文献 FB-S4）**: FB-S4 以 `ADAMTS4+ VCAN+ AXL+`（各 AUC 0.69）定义且明确 **POSTN/FAP/COMP 阴性**；两页共享泛间质程序但判别基因集**无交集**，且 FB-S4 的 RNA-ISH 定位为**器官-wide 间质**。任何页面不得因二者都带「fibrosis/activation」词而合并为同一 `cell_state`。
- **vs [[pericyte]] / [[smooth_muscle_cell]]**: 本页细胞 `-MYH11/-RGS5` 类 ECM 表型；`ACTA2` 在肌成纤维与壁细胞间共享，不得据以判为壁细胞（见 [[smooth_muscle_cell]] 的 `ACTA2` 三向歧义警告）。
- **谱系纯度门控（非本页专属）**: `-PTPRC`（非免疫）、`-PECAM1`（非内皮）、`-EPCAM`（非上皮）[r1]；三项为泛间充质排除线，单独阳性不构成 FB-S3 依据。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页为 `cell_state`（`parent: fibroblast`）——FB-S3 在 Tucker 2020 的 17 簇 / >20 子簇体系中以**亚簇标记（`NOX4/IGF1`）**而非独立谱系定义；`cl_id: CL:0000057` 借用自父代成纤维细胞本体术语，**不表示**存在独立的 FB-S3 CL 编号。
- **命名去除论文前缀**：`FB-S3` 为本文簇标签，已收入 `aliases`；跨论文通用名为 "cardiac fibroblast (fibrosis-associated state)"。
- **样本量 caveat（作者自陈）**：7 例供体（4 女 / 3 男）、无结构性心脏病；罕见细胞类型对差异表达**功效不足**，且 **AUC 高不代表其他细胞类型中缺如**[r1]——`NOX4`/`IGF1` 在其他簇中亦可能低水平检出。
- **`IGF1` 非 FB-S3 专属**：同一文中心外膜脂肪细胞（[[cardiac_epicardial_adipocyte_cidec_plin5_adipoq]]，AUC 0.76）亦以 `IGF1` 为标记之一；单凭 `IGF1+` 无法在成纤维细胞与脂肪细胞间判别，须联合 `DCN+/ELN+` 与 `PLIN5+/ADIPOQ+`。
- **`NOX4` 的读法**：NOX4 为组成型活性 NADPH 氧化酶，其转录本升高在本页仅读作**纤维化/氧化应激倾向的关联**（作者以 marker 富集做出，无功能实验），不得写成「NOX4 驱动纤维化」的因果陈述。
- **snRNA 偏置**：全部分子是核内 RNA 定量（3' poly-A 捕获），非多聚腺苷酸化转录本被系统性低读；分泌型 `IGF1` 在核内的读数低于胞浆 scRNA-seq，胞浆缺失不应读作阴性。见 [[snrna_seq]] 与 [[cellbender_ambient_background_removal_cardiac_snrna]]。
- **胞质片段伪影**：本文排除 clusters 5/12、CM-S5、EC-S5（成熟 mRNA + mt 基因富集的胞质片段），本页不在其列 —— 见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]。