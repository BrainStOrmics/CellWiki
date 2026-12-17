---
id: ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte CM-S4 (cluster 15) — ANKRD1+ KCP+ Remodeled/Stress State (73% RV donor P1708)
aliases: [CM-S4, CM S4, Cluster 15, CM-S4 (Tucker 2020), ANKRD1+ KCP+ ventricular cardiomyocyte, Remodeled ventricular cardiomyocyte]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [ventricular_cardiomyocyte, ventricular_cardiomyocyte_vcm3_smc_like_stress, ventricular_cardiomyocyte_stressed_nppb_fb4_partner, atrial_cardiomyocyte]
core_signature:
  rna:
    pos: [ANKRD1, KCP, TTN, MYH7, MYL2]
    neg: [NPPA, MYL4]
---

# Ventricular Cardiomyocyte CM-S4 (cluster 15) — ANKRD1+ KCP+ Remodeled/Stress State

> 心室心肌细胞的一个**重塑/应激状态**（Tucker 2020 **cluster 15**）：判别基因为 `ANKRD1`（AUC 0.82）与 `KCP`（PPV50 0.91）[r1]。**关键限制**：该簇 **73% 来自单一供体 P1708 的 RV**，作者据此判其为**亚临床重塑/病理状态**而非规范腔室身份[r1] —— 故本页的读法是「应激态候选」，不是「第 N 个心室亚型」。

## Contexts

### Homo sapiens · Heart (adult, normal — ventricular wall, four chambers)
- **RNA** (`snRNA`, 10x 3' v2, CellBender + scVI, 287,269 nuclei / 7 donors / LA·RA·LV·RV 侧壁): +ANKRD1[r1], +KCP[r1]（子簇判别：AUC >0.65 且 lnFC >0.50；`KCP` 走回退规则 → ≥5% 表达且 PPV50 >0.90）
- **RNA** (`snRNA`, 泛心室心肌继承程序): +TTN[r1], +MYH7[r1], +MYL2[r1]（心室身份门控；见 [[ventricular_cardiomyocyte]]）
- **Chamber assignment** (`snRNA`, per-chamber): 心室 CM 占据 clusters 4 / 6 / **15** —— 心室被拆成三簇，这使作者**无法在全局层面检出单一泛心室 marker**[r1]
- **Donor composition** (`snRNA`, per-donor): **73% 的 CM-S4 核来自供体 P1708 的 RV**[r1] —— 单供体主导，故该簇的「状态」与「供体个体差异」不可分
- **Absence of atrial program**: `-NPPA`、`-MYL4`（心房 CM 门控：`NPPA` AUC 0.91 / `MYL7` 0.93 / `MYH6` 0.96）[r1]
- **Chamber contrast** (`snRNA`, pairwise): 心室**腔内近对称** —— LV vs RV 仅 **24 DEGs**，而 LA vs LV 2,058、RA vs RV 1,134、LA vs RA 248；CM 心房 vs 心室 2,300 DEGs（心室侧 `HEY2` ES 3.75, P=1.5e-27；`MYH7` 1.83；心房侧 `NPPA` 6.89、`MYL4` 4.23）[r1] —— 见 [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]
- **Exclusion note** (`snRNA`, QC): 胞质片段伪影簇为 **CM-S5**（另一亚簇）与 clusters 5/12 / EC-S5，**CM-S4 不在排除之列**；CM-S5 亦**不等于**本页[r1] —— 见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]

## Distinguishing

- **vs [[ventricular_cardiomyocyte]]（腔室身份页）**: 该页门控为 `MYH7+ MYL2+ IRX3/5/6+ HEY2+ PRDM16+ MASP1+`；CM-S4 是**在其之上的状态增量**（`ANKRD1+ KCP+`），不得把 `ANKRD1/KCP` 当作心室身份判据，也不得因两页共享 `MYH7/MYL2` 而合并[r1]。
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]（`ANKRD1` 共享的跨文献陷阱，必须显式声明）**: 该页源自 **Litviňuková 2020** 的 `vCM3`（SMC-like / 视黄酸响应），门控为 `CNN1+ MYH9+ NEXN+ ANKRD1+ FHL1+ XIRP1/2+ DUSP27+`，并与心房 `aCM3`（第二心区）镜像[r2]。**两页共享 `ANKRD1` 但这不构成同一状态**：CM-S4 的判别对为 `ANKRD1 + KCP`（且无 `CNN1/MYH9/NEXN` 报告）；`vCM3` 的判别轴是 SMC-like/视黄酸程序。**禁止**互相搬运 marker，亦不得据 `ANKRD1+` 合并。
- **vs [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]]（Kanemaru 2023 `vCM3_stressed`）**: 该状态的判据是 `NPPB`(BNP) + `IL6R/TNFRSF12A/IL1R1` 促炎受体 + 室间隔应激生态位（与 FB4_activated 成对）；本页判别基因为 `ANKRD1/KCP`，**无 `NPPB` 与促炎受体报告**。三者（Tucker CM-S4 / Litviňuková vCM3 / Kanemaru vCM3_stressed）为**同名异簇**，本库凡引用必须写全体系限定名。
- **vs [[atrial_cardiomyocyte]]**: `-NPPA/-MYL4` 排除心房身份[r1]。
- **vs [[fibroblast]] / [[endothelial_cell]]**: 本簇 `+TTN/+MYH7` 为心肌谱系；`KCP`（kielin/chordin-like，BMP 拮抗剂）在核内检出不得读作成纤维基质信号。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5
- [r2] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **粒度选择**：本页为 `cell_state`（`parent: ventricular_cardiomyocyte`）——cluster 15 是心室 CM 内部以 `ANKRD1/KCP` 定义的**状态簇**，非独立细胞类型；`cl_id: CL:0000746` 借用自父代心肌细胞术语。
- **命名去冲突**：`CM-S4` / `Cluster 15` 为本文标签（已收入 `aliases`）。本库中「vCM3 / CM-S4_stress 类」标签在三篇文献里指向三种不同状态，须一律写**体系限定名**，并在工作区根 `contradictions.md`（条目 28）登记同名异簇。
- **最重要的使用限制（疾病态代理的红线）**：**73% 单供体（P1708 RV）主导**意味着本簇极可能是**该供体的亚临床重塑/病理**而非人群层面的稳态亚型[r1]。因此：① 不得把 CM-S4 的丰度变化当作**疾病分期的标志**；② 不得用 `ANKRD1/KCP` 在带病心脏中「寻找 CM-S4」并直接与本文比较；③ 任何 CM-S4 与 DCM/HCM/心衰状态的关联都需在**供体分层**后重算。作者的措辞是「subclinical remodeling」，非「disease state」。
- **`ANKRD1` 的多重身份**：ANKRD1（CARP）是机械应激/牵张响应与肌节 Z 盘相关蛋白，在多种心脏应激模型中被诱导；但这属于文献常识层面，本页**不据此外推**其在本簇中的功能（本文只有 AUC/PPV50 的 marker 富集）[r1]。
- **AUC/PPV50 caveat**：`KCP` 未达全局 AUC 门限而走**回退规则**（≥5% 表达 + PPV50 >0.90），即其判别力依赖**阳性预测值**而非表达广度；作者亦自陈 **AUC 高不代表其他细胞类型中缺如**[r1]。
- **样本量 caveat**：7 例供体（4 女 / 3 男）；心室被拆成 3 簇导致**无单一泛心室 marker**检出，属本数据的聚类结构副产品，不可读作「心室无统一身份」。
- **snRNA 偏置**：3' poly-A 核内定量（见 [[snrna_seq]]）；本文以 CellBender v0.1 + scVI 去除背景/环境 RNA（见 [[cellbender_ambient_background_removal_cardiac_snrna]]），但**环境/胞质溢出仍产生错配腔室转录本**（如 FB-S2 中 `NPPA`、P-S2 中 `VWF`）[r1] —— 故 CM-S4 的腔室归属须结合 `MYL2/HEY2` 与 `NPPA/MYL4` 双向门控，不能只靠 `ANKRD1`。