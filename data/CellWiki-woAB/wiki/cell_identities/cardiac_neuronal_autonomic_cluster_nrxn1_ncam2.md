---
id: cardiac_neuronal_autonomic_cluster_nrxn1_ncam2
type: cell_identity
granularity: cell_type
title: Intrinsic Cardiac Autonomic Neuronal Cell (NRXN1+ NRXN3+ NCAM2+ SCN7A+ ADGRB3+ SHISA9+; all four chambers)
aliases: [Cluster 16, Cardiac neuronal cell, Intrinsic cardiac autonomic neuron, Cardiac autonomic neuron (Tucker 2020), ICA neuron]
cl_id: CL:0000540
parent: neuron
confused_with: [neuron, cardiac_glial_nc2_nfg_nxn_plp1, schwann_cell, ventricular_cardiomyocyte_vcm5_conduction_like]
core_signature:
  rna:
    pos: [NRXN1, NRXN3, NCAM2, SCN7A, ADGRB3, SHISA9]
    neg: [PTPRC, PECAM1]
---

# Intrinsic Cardiac Autonomic Neuronal Cell

> 成人心脏内的**固有心脏自主神经元**（Tucker 2020 **cluster 16**）：突触黏附与神经元黏附分子模块 `NRXN1`（AUC 0.91）、`NRXN3`（0.87）、`NCAM2`（0.73），钠通道 `SCN7A`（0.74），黏附 GPCR `ADGRB3`（BAI3，0.72），以及 AMPA 受体辅助亚基 `SHISA9`（0.72）[r1]。这是一个位于心肌内、**类脑突触转录模块**的独立谱系簇。

## Contexts

### Homo sapiens · Heart (adult, normal — four chambers, lateral wall)
- **RNA** (`snRNA`, 10x 3' v2, CellBender + scVI, 287,269 nuclei / 7 donors): +NRXN1[r1], +NRXN3[r1], +NCAM2[r1], +SCN7A[r1], +ADGRB3[r1], +SHISA9[r1]（全局簇判别阈值：AUC >0.70 且 lnFC >0.60；缺省时回退 ≥5% 表达且 PPV50 >0.90）
- **Distribution** (`snRNA`, per-chamber): **四个腔室（LA·RA·LV·RV）均检出** —— 作者据此读作「心脏固有自主神经网络的组成部分」，而非某一腔室专属群[r1]
- **Annotation note** (`snRNA`, 17 clusters → 9 major cell types): 神经元为 9 大细胞类型之一（对应 cluster 16），规模远小于 CM（~35.9%）与 FB（~32.4%）[r1]
- **eQTL cell-type mapping** (`LV` eQTL × 本图谱): `SLC35F1` 的 LV eQTL 归因于**神经元**（AUC 0.71）—— 本簇是心血管 GWAS 邻近基因在心肌内、非心肌细胞的落点之一[r1] —— 见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]]
- **Chamber contrast** (`snRNA`): 该簇在腔室间不构成显著差异表达的主要驱动（腔室 DEG 主体为心肌 2,300 与非心肌成纤维 765 / 内皮 354 / 巨噬 320 / 周细胞 125）[r1]

## Distinguishing

- **vs [[neuron]]（泛神经元门控）**: 泛神经元以 `SNAP25/SYT1/SYP/RBFOX3/TUBB3/STMN2` 定义；本簇的特异性在于**突触黏附模块 `NRXN1/NRXN3/NCAM2` + `ADGRB3` + `SHISA9`** 与 `SCN7A`（可判别的钠通道样基因）[r1]。凡涉心肌内神经结构，优先以本簇 marker 面板而非泛神经元 program 判型。
- **vs [[cardiac_glial_nc2_nfg_nxn_plp1]]（心脏 NC2 胶质）**: 胶质侧为 `NFG/NXN/PLP1` 髓鞘-胶质程序（Kanemaru 2023，SAN 核心三元组之一）；本簇为 `NRXN1/NRXN3/NCAM2` 的神经元侧程序，**两者不得合并**；`NRXN1` 同时见于传导系统簇（NC1–NC6，`NRXN1+ NRXN3+ KCNMB4+`）[r2]，故 `NRXN1+` **不是**本簇与传导系统细胞间的判据。
- **vs [[schwann_cell]]**: 胶质谱系 `+SOX10/+S100B/+MPZ/+PLP1`，本簇为神经元黏附/通道程序[r1,r2]。
- **vs [[ventricular_cardiomyocyte_vcm5_conduction_like]]**: vCM5 是**心肌细胞内部的类传导状态**（仍 `+TTN/+MYH7`），本簇为 `-TTN/-MYH7` 的独立神经谱系簇；不得因两者都带「传导/神经」语义而合并[r1,r2]。
- **谱系纯度门控（非本页专属）**: `-PTPRC`（非免疫）、`-PECAM1`（非内皮）；神经元亦应 `-DCN`（非成纤维）[r1]。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5
- [r2] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **粒度选择**：本页为 `cell_type`（`parent: neuron`）——cluster 16 是 17 簇体系中一个独立的**细胞类型**层级簇（非子簇状态），但本库不为其单列 CL 术语，故 `cl_id: CL:0000540` 借用自 [[neuron]]。
- **命名去除论文前缀**：`Cluster 16` 为本文簇编号（已收入 `aliases`）；跨论文通用名为 "intrinsic cardiac autonomic neuron"。
- **「类脑突触模块」的读法**：作者以 `NRXN1/NRXN3/SHISA9` 等突触黏附/支架基因的富集，读作**类脑转录程序出现在「非神经」器官内**；这是**转录层面的相似性**，本文未做蛋白定位、突触形态或电生理验证，不得写成「心肌内存在功能性突触」的既成事实[r1]。
- **与传导系统的边界（跨文献警示）**：`NRXN1`/`NRXN3` 在 Litviňuková 2020 的传导系统簇群（NC1–NC6）中亦为标记[r2]，故本页 marker 面板**不可**用于区分「固有自主神经元」与「传导系统细胞」；判别须联合 `KCNMB4`（传导侧）与 `ADGRB3/SHISA9/NCAM2`（本簇侧），或依赖采样区（本文为四腔侧壁，未完整采样传导系统[r1]）。
- **样本量 caveat（作者自陈）**：7 例供体（4 女 / 3 男）；**罕见细胞类型对差异表达功效不足**，且 **AUC 高不代表其他细胞类型中缺如**[r1]——`NRXN1` 在其他簇中的低水平检出不可读作本簇身份。
- **采样 caveat**：取材为四腔**侧壁**，神经节（ganglionated plexi）与心外膜脂肪垫未被针对性采样，故本簇的绝对丰度与神经节内神经元亚型不可由本数据推断[r1]。
- **snRNA 偏置**：3' poly-A 核内定量；本文同时排除 clusters 5/12、CM-S5、EC-S5 的**胞质片段伪影**（见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]），本簇不在排除之列。环境/胞质溢出可致错配转录本（如 FB-S2 中 `NPPA`、P-S2 中 `VWF`）[r1]。