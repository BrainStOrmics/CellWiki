---
id: tucker2020_human_heart_chamber_snrna_atlas
type: context
title: Adult Human Heart — Chamber-Stratified snRNA-seq Atlas (Tucker 2020)
species: Homo sapiens
tissue: Heart
uberon_id: UBERON:0000948
aliases: [Tucker 2020 heart atlas, MAGNet human heart snRNA-seq, Tucker heart chamber atlas, Human Heart Chamber snRNA-seq Atlas (Tucker)]
conditions: [normal, healthy donor]
---

# Adult Human Heart — Chamber-Stratified snRNA-seq Atlas (Tucker 2020)

> 首个**四腔室分层**的成人人心 snRNA-seq 图谱（287,269 nuclei / 7 例神经学判定死亡的器官供体 / 4 女 3 男），取材为 **LA、RA、LV、RV 的侧壁（lateral wall）**。本页是该图谱的**先验池 + 注释坑点索引**：分子层唯一的真相源在各自的 `cell_identity` / `feature` / `assay` 页，本页**不抄写 marker 表**。
>
> 技术底座：10x 3' v2（56 库 → 44 过 QC）→ CellRanger 2.1.1 → **CellBender v0.1** 背景去除 → **scVI** 整合 → Louvain（res 1.0）→ **17 簇 / 9 大类 / >20 亚簇**（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）[r1]。它与 [[human_heart]] 的 Litviňuková 2020 图谱互为**同代对照图谱**：后者按解剖区（含 septum/apex）采样、363,213 nuclei / 14 供体；本文按**腔室侧壁**采样、供体更少但腔室对比更整齐 —— 跨图谱整合必须核对采样轴。

## Spatial Compartments

- **Atrial wall (LA / RA lateral wall)**: 心房型心肌（`NPPA`/`MYL7`/`MYH6` 程序）、心内膜样内皮（[[cardiac_endocardial_ec_bmx_npr3_ecs2]]）、RA 腔室印记免疫簇（[[cardiac_macrophage_ms2_col23a1_right_atrial]]）[r1]
- **Ventricular wall (LV / RV lateral wall)**: 心室型心肌（`MYH7`/`HEY2` 程序）、小血管壁细胞生态位（[[pericyte]]、[[smooth_muscle_cell]]）[r1]
- **Interstitium (all 4 chambers)**: [[fibroblast]] 的 DCN+ 间质网络（RNA-ISH 验证 `DCN` 为间质原位信号），含 [[cardiac_fibroblast_fb3_nox4_igf1]] 与 [[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]] [r1]
- **Lymphatic / endocardial lining**: [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]]（PROX1/FLT4/PDPN 淋巴内皮）、[[cardiac_endocardial_ec_bmx_npr3_ecs2]]（与小鼠成体心内膜签名对齐）[r1]
- **Epicardial adipose (spotty)**: [[cardiac_epicardial_adipocyte_cidec_plin5_adipoq]] —— 心肌本身**无脂肪**，仅 RV 的 P1723 供体见肌内脂肪；其余脂肪信号来自心外膜[r1]
- **Intrinsic cardiac autonomic network (all 4 chambers)**: [[cardiac_neuronal_autonomic_cluster_nrxn1_ncam2]] —— 「非神经器官」中的脑样突触转录模块[r1]

## Cell Roster

### normal（健康供体，44 库 / 287,269 nuclei）
- **Cardiomyocyte（~35.9%）**: [[cardiomyocyte]]；心房侧基线 [[atrial_cardiomyocyte]]（`NPPA`/`MYL7`/`MYH6` 程序，AUC 0.91/0.93/0.96 区分心房-心室）；心室侧基线 [[ventricular_cardiomyocyte]]，并被拆为簇 4 / 6 / 15 —— 该拆分使**泛心室 marker 未能在全局层级检出**[r1]；簇 15 = [[ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled]] [r1]
- **Fibroblast（~32.4%）**: [[fibroblast]]（簇 1 / 2 / 14，`DCN`+`ELN`+`ABCA6/8/9`）；[[cardiac_fibroblast_fb3_nox4_igf1]]（FB-S3）、[[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]]（FB-S4 = 簇 14）[r1]。**FB-S2 被作者判为 ambiguous/污染（NPPA 富集），未建独立身份页，不得当作心房成纤维细胞亚型** [r1]
- **Pericyte（簇 7）**: [[pericyte]]（小血管生态位；`PDGFRB` AUC 0.75）；亚簇 P-S2 携带 `VWF`（AUC 0.77）—— 作者自陈**可能为双细胞或胞浆污染**，未建页[r1]
- **Vascular smooth muscle（簇 13）**: [[smooth_muscle_cell]]（`MYH11` AUC 0.89；`LMOD1` 标记本群）[r1]
- **Endothelial（簇 9 / 10）**: [[endothelial_cell]]（`VWF` 0.88/0.77、`PECAM1` 0.71/0.81）；[[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]]（子簇 4，`PROX1` PPV50 0.95）；[[cardiac_endocardial_ec_bmx_npr3_ecs2]]（EC-S2）；EC-3 亚簇 **88.2% 来自右心房**[r1]
- **Macrophage（簇 8）**: [[macrophage]]（`CD163` 0.84 / `MRC1` 0.85 / `COLEC12` 0.72 / `MARCH1` 0.72 / `SLC11A1`/`NRAMP1` 0.74，心脏驻留表型）；[[cardiac_resident_macrophage_ms1_rbpj_f13a1]]（M-S1，M2-like）、[[cardiac_macrophage_ms2_col23a1_right_atrial]]（M-S2，94.0% 右心房）[r1]
- **Lymphocyte / T / mast（簇 17）**: [[lymphocyte]] 大类（`CD2` PPV50 0.99、`CD69` 0.99、`TRAT1` 0.98、`PTPRC` 0.77、`SKAP1` 0.77、`CD53` 0.91）；**LC-S2 = 肥大细胞**（`TPSB2`/`TPSAB1`/`MS4A2`/`KIT`）→ [[mast_cell]]，并见 [[cardiac_kit_restriction_to_mast_cells_negative_control]] [r1]
- **Adipocyte（簇 11）**: [[cardiac_epicardial_adipocyte_cidec_plin5_adipoq]]（`CIDEC` 0.72、`PLIN5` 0.78、`ADIPOQ` AUC 0.82、`TRHDE` 0.76、`IGF1` 0.76；意外的 T/NK 标记 `CD96` 0.73）[r1]
- **Neuronal（簇 16）**: [[neuron]] 谱系下的 [[cardiac_neuronal_autonomic_cluster_nrxn1_ncam2]]（`NRXN1` AUC 0.91、`NRXN3` 0.87）[r1]
- **Excluded / artefact**: 簇 5 与簇 12、亚簇 **CM-S5** 与 **EC-S5** —— 胞浆碎片伪影，**必须剔除而非合并**，见 [[cytoplasmic_fragment_artifact_cardiac_snrna]] [r1]

### normal（腔室对比层，非细胞类型层）
- **腔室转录不对称**: LA vs LV 2,058 DEGs，而 **LV vs RV 仅 24** —— 见 [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]] [r1]
- **腔室限制性心肌基因**: `PITX2`（LA 2.3%）、`HCN4`（RA 4.3%）、`HAMP`（RA 18.3%）、`SLC5A12`（RA 5.8%）—— 见 [[cardiac_chamber_restricted_cm_genes_pitx2_hcn4_hamp]] [r1]
- **性别偏向表达**: LV 男性偏向 `NEB`、RA 女性偏向 `ZNF827` —— 见 [[cardiac_sex_specific_expression_neb_znf827_crispld2]] [r1]
- **细胞类型遗传度富集（LDSC）**: 心肌细胞 → PR/QT/AF；**周细胞 → 心肌梗死**；**脂肪细胞 → LDL** —— 见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]] [r1]

### 变异 / 遗传学层（仅索引）
- **孟德尔病基因富集**: 心律失常 17/75、心肌病 27/106 落在心肌细胞（AUC > 0.70，P < 0.0001）；非心肌例外 `ABCC9` → 周细胞、`LAMA4` → 脂肪细胞（AUC 0.79）—— 见 [[cardiac_celltype_heritability_enrichment_ldsc_pericyte_mi_adipocyte_ldl]] [r1]
- **eQTL 细胞类型映射**: `PDZRN3` → LV 心肌（0.88）但 → LA 脂肪细胞（0.76）等 —— 同上页[r1]
- **可药用基因组**: 1,420 个 tier-1 可药用基因中 53 个具细胞类型选择性（脂肪 17 / 心肌 14 / 成纤维 9；`CACNA1C`、`PDE3A` 为心肌选择性）—— 同上页[r1]

## Annotation Pitfalls

- **胞浆碎片 ≠ 双细胞 ≠ 环境 RNA**: 簇 5/12、CM-S5、EC-S5 富集**成熟 poly-A mRNA 与线粒体基因、匮乏 nascent/intronic 读段**，与异型双细胞（两套基因型）和环境 RNA（跨簇均匀低水平）都不同；剔除后**不得**回填为「应激心肌细胞」或「去分化」状态（见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]）[r1]
- **环境/胞浆溢出会伪造腔室限制性转录本**: `NPPA` 出现在 FB-S2、`VWF` 出现在 P-S2 属**溢出**而非真表达；因此本图谱的腔室限制性 claims 必须在**去背景（CellBender）**之后读，且跨腔室的低丰度「腔室特异」信号不做注释依据[r1]
- **心室簇被拆散 ⇒ 泛心室 marker 缺失**: 心室心肌占簇 4/6/15 三簇，全局层级**未检出单一泛心室 marker**；需要用心室-pattern（`HEY2`/`MYH7`）组合而非单基因[r1]
- **簇 15（CM-S4）是单供体主导**: 73% 来自单个供体（P1708）的 RV —— 该状态**不能**当作腔室身份，也不宜直接用作疾病态代理（见 [[ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled]]）[r1]
- **「活化成纤维细胞」在本图谱不落 POSTN/FAP**: FB-S4 为 `ADAMTS4`/`VCAN`/`AXL` 阳性但**无** `POSTN`/`MYH11`/`FAP`/`CHAD`/`COMP` 富集 —— 与 [[cardiac_activated_fibroblast_fb4_postn]] 的 POSTN+ 轴**不是同一状态**，两者不可互替（已登记矛盾台账）[r1]
- **KIT 阴性对照**: `KIT` 在本图谱**仅限肥大细胞**，无任何祖细胞 / 心肌前体共表达；仅 0.4% 内皮核在 >1 transcript 水平出现 `KIT` —— 反证 KIT+ 心脏祖细胞主张（见 [[cardiac_kit_restriction_to_mast_cells_negative_control]]）[r1]
- **采样无法解析动/静脉内皮**: 活检组织取自**侧壁心肌、不含大血管**，故本图谱**不能**区分动脉/静脉内皮 —— 需由 Litviňuková/Hocker 侧补足[r1]
- **腔室印记 ≠ 细胞类型**: EC-3（88.2% RA）与 M-S2（94.0% RA）是**腔室比例偏倚**，不是新的细胞类型；注释应保留主类型 id 并记录腔室偏倚[r1]
- **3′ poly-A 捕获偏置**: 10x 3' v2 系统性欠读**非 polyA 转录本**；核内读数下膜/分泌型 marker 偏低，套用 scRNA 注释会误判阴性（见 [[snrna_seq]]）[r1]
- **AUC 不等于排他**: 作者明确声明 AUC 高值**不蕴含**「在其他细胞类型中不存在」；`CD96` 在脂肪细胞 0.73 即为反例[r1]
- **统计功效边界**: 性别差异（4 女 / 3 男）与罕见细胞类型的 DE **欠功效**；LV vs RV 仅 24 DEGs 应读作「近对称」，而非「已证明无差异」[r1]
- **方向翻转基因**: 同一基因在**心房-心室**对比中与在另一对对比中**符号相反**（成纤维 `CILP`/`ITGBL1`、内皮 `ZNF385D`），任何假设符号稳定性的腔室 DE 分析都会出错（见 [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]]）[r1]

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **本页职责**：只做 priors（空间分区 + 细胞先验池）与坑点索引；每类细胞的分子门控在其 `cell_identity` 页、腔室/性别/遗传学程序在其 `feature` 页、建库与去背景在其 `assay` 页。
- **`context` 命名去论文前缀**：本 id 保留 `tucker2020_` 前缀，因为它是**单篇图表图谱的 context**，而非跨文献整合的 `{species}_{tissue}` 稳态页；稳态整合页应落在 [[human_heart]]，跨文献腔室比对与矛盾见 `contradictions.md`。
- **动物/人源性 caveat**：供体为 7 例**神经学判定死亡**器官供体、无结构性心脏病；心肌在冰淋心停搏后 4 h 内冷冻（MAGNet 方案）。该窗口限制了对超急性期缺血的解读，也意味着「应激」状态（如 CM-S4）可能夹带**围死期/取材期**成分。
- **样本量与功效**：287,269 nuclei 来自 44 库 / 7 供体；每腔室的供体-库不平衡会在腔室 DEG 与 LDSC 假设检验中传递，任何亚簇级比较需回查簇来源供体分布。
- **与 Litviňuková 2020 / Hocker 2021 的镜像关系**：本文提供**腔室分层的转录本层**（心房 2,300 DEGs 对心室的对比等）；[r1] 侧无染色质模态，腔室调控层需另检 Hocker 2021。两图谱的**细胞类型命名不可直接等同**（如本文「簇 15 / CM-S4」与 [[ventricular_cardiomyocyte]] 的 vCM1–vCM5 体系无对应）。