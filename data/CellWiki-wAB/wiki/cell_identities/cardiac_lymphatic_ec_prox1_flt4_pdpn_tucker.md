---
id: cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker
type: cell_identity
granularity: cell_type
title: Cardiac Lymphatic Endothelial Cell L-EC (PROX1+ FLT4+ PDPN+; subgroup 4)
aliases: [L-EC, LEC, Lymphatic EC (subgroup 4), Cardiac lymphatic endothelial cell, L-EC (Tucker 2020)]
cl_id: CL:0002138
parent: endothelial_cell
confused_with: [endothelial_cell, cardiac_endocardial_ec_bmx_npr3_ecs2, pericyte, cardiac_resident_macrophage_ms1_rbpj_f13a1]
core_signature:
  rna:
    pos: [PROX1, FLT4, PDPN, VWF, PECAM1]
    neg: [PDGFRB, PTPRC, COL1A1]
---

# Cardiac Lymphatic Endothelial Cell L-EC

> 成人人心内皮细胞区室中的**淋巴内皮亚簇（subgroup 4）**，由 **`PROX1`（PPV50 0.95）、`FLT4`（0.91）、`PDPN`（0.94）** 三联门控定义[r1]。在本文体系中，L-EC 是内皮父簇（clusters 9/10，`VWF` 0.88/0.77、`PECAM1` 0.71/0.81）之下的一个**独立亚簇**，与血管内皮亚簇并列而非其子状态。

## Contexts

### Homo sapiens · Heart (adult, normal — chamber-stratified lateral wall biopsy)
- **Assay / atlas frame** (`snRNA`, 10x Genomics 3′ v2): 287,269 nuclei，7 例器官供体（4 女 / 3 男），**四腔室侧壁**（LA/RA/LV/RV）采样；CellRanger 2.1.1 → CellBender v0.1 → scVI → Louvain res 1.0，17 簇 / **9 大细胞类型** / >20 亚簇[r1]
- **RNA** (`snRNA` subcluster markers, lymphatic identity): +PROX1[r1], +FLT4[r1], +PDPN[r1] —— 本文采用**亚簇层级的回退判据（fallback marker：表达率 ≥5% 且 PPV50 >0.90）**报告三者，故以 **PPV50 0.95 / 0.91 / 0.94** 而非 AUC 列出[r1]
- **RNA** (`snRNA`, pan-EC inherited program): +VWF[r1], +PECAM1[r1]（内皮父簇 clusters 9/10）
- **Definition caveat — `LYVE1` 不在本次门控内**: 本文 L-EC 的**定义 panel 为 `PROX1/FLT4/PDPN`，未使用 `LYVE1`**，也未报告 `CCL21`。因此本页与既有以 `LYVE1/PROX1/CCL21` 为入口的淋巴内皮记载是**互补**而非等价关系：缺少 `LYVE1+` 的细胞在本数据集里**仍**可能是 L-EC，不得据 `-LYVE1` 排除[r1]
- **Chamber distribution**: L-EC 被整体记为内皮亚簇之一；本次录入**未给出该亚簇的四腔室占比表**，故不写腔室百分比（见 Notes）
- **Excluded sibling** (`cytoplasmic fragment`): 同父簇的 **EC-S5** 被作者判为胞质碎片伪影（成熟 poly-A mRNA + mt 基因富集）已剔除 → [[cytoplasmic_fragment_artifact_cardiac_snrna]]；L-EC 是保留簇。流程侧见 [[cellbender_ambient_background_removal_cardiac_snrna]] 与 [[snrna_seq]][r1]
- **Spatial / niche**: 本数据集**无空间模态**（无 Visium / smFISH / IHC），故"淋巴管/心外膜侧淋巴丛"等**解剖位置**结论不可由本页支撑；L-EC 在此仅为**核转录组亚簇**
- **Not resolved by this dataset**: 采样取自**四腔室侧壁心肌且不含大血管**[r1]，因此本文**不能**解析大淋巴干、心外膜淋巴丛与大血管伴行淋巴管的差别；亦不能做动脉/静脉/淋巴的三分血管分区

## Distinguishing

- **vs [[endothelial_cell]]（泛内皮门控）**: 泛 EC 为 `PECAM1+ CDH5+ VWF+ CLDN5+ KDR+`[r1]；L-EC 的判别轴是**淋巴三联 `PROX1 + FLT4 + PDPN`**。L-EC 同时保留 `VWF`/`PECAM1`（继承自内皮父簇），所以 **`VWF+` 不能用来把 L-EC 判成血管内皮**，反之 `PROX1+` 才是分水岭。
- **vs [[cardiac_endocardial_ec_bmx_npr3_ecs2]]（EC-S2）**: EC-S2 为 `BMX+ NPR3+` 且 `-PROX1/-PDPN`；两亚簇 marker 集**无交集**。二者同属内皮父簇 clusters 9/10，但**不得合并**，也不得互相当作对方的阴性对照来源。
- **vs [[pericyte]]**: 壁细胞为 `PDGFRB+ RGS5+`；L-EC 为 `-PDGFRB`。注意本数据集 **P-S2 携带 `VWF`（AUC 0.77）** 被作者列为可能的内皮样双细胞/胞质污染[r1] —— **`VWF+` 的 P-S2 不是内皮，更不是 L-EC**。
- **vs [[cardiac_resident_macrophage_ms1_rbpj_f13a1]]（及淋巴管旁巨噬细胞）**: 巨噬侧为 `CD163+ MRC1+ RBPJ+ F13A1+` 且 `+PTPRC`；L-EC 为 `-PTPRC`。注意 `PDPN` 在**巨噬/基质**语境亦可有表达，故 **`PDPN+` 单独阳性不足以判淋巴内皮**，必须联合 `PROX1` + `FLT4`。
- **vs [[cardiac_activated_fibroblast_fb4_postn]]（活化成纤维）**: 成纤维侧为 `DCN+ ELN+ ABCA6/8/9+` 间质程序；L-EC 为 `-COL1A1/-DCN`。本数据集 fibroblast 占 ~32.4%，是内皮（~7–8% 量级）之上的大区室，二者在簇层级分离。
- **PPV50 的正确读法**: PPV50 是**对 marker 阳性核的覆盖率/精确度**类指标（本文回退判据），**不是 AUC**，也**不是特异度**；与 EC-S2 的 AUC 0.65 数值**不可直接比较**，禁止跨亚簇做"marker 强弱"排名。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页定为 `cell_type`（`parent: endothelial_cell`）。淋巴内皮是**谱系层级**的内皮分支（与血管内皮并列），不是刺激诱导的状态；`cl_id: CL:0002138` 是淋巴内皮细胞的 CL 编号。
- **命名去除论文前缀**：`L-EC` / "subgroup 4" 为 Tucker 2020 的簇标签，已收入 `aliases`；跨论文通用名为 "cardiac lymphatic endothelial cell"，但**跨图谱引用时应写全 "Tucker 2020 L-EC"**，因为不同图谱的淋巴 EC 定义 panel 不同（见下条）。
- **与 LYVE1/PROX1/CCL21 入口的关系（关键对账点）**：本页的**定义 panel 是 `PROX1/FLT4/PDPN`，无 `LYVE1`、无 `CCL21`**。既有以 `LYVE1/PROX1/CCL21` 建立的心脏淋巴内皮记载与本页**互补而非冲突**：
  - 同一细胞在两个 panel 下都可能命中（`PROX1` 共有），但**两侧不互为充分条件**；
  - **禁止**在本库任一页面据 `-LYVE1` 把 L-EC 门控下的细胞排除为淋巴内皮，也**禁止**据 `+PROX1` 单独把 LYVE1 侧门控的细胞并入本页；
  - 若要做跨文献合并计数，须以 `PROX1+` 为**共同轴**重新分层，并注明两侧 `FLT4`/`PDPN`/`LYVE1` 判据不重叠。
- **AUC 与 PPV50 是两种统计量**：本文对全局 marker 用 `AUC >0.70 且 avg lnFC >0.60`，对亚簇用 `AUC >0.65 且 lnFC >0.50`，**回退 marker 须 ≥5% 表达且 PPV50 >0.90**。本页三联 marker 属**回退判据**一类，因此数值为 PPV50 而非 AUC —— 不要与 EC-S2 的 AUC 0.65 做数值对比。
- **`FLT4`(=VEGFR3) 的高混杂风险**：`FLT4` 是 VEGFR 家族受体酪氨酸激酶，也是血管/淋巴发育相关基因，本数据集**未做蛋白层验证**（无 CITE-seq / IHC），故 FLT4 只能是**核转录本门控**。要用 FFPE 蛋白验证须另引源。
- **ambient / 胞质溢出陷阱**：本数据集的 ambient 污染会把腔室限制性转录本错配到其他细胞类型（作者举例：*NPPA* 出现在 FB-S2、*VWF* 出现在 P-S2）[r1]。判 L-EC 前须确认 `PROX1/PDPN` 非邻近细胞溢出；这也是本文要求先用 CellBender 去背景的原因（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）。
- **3′ poly-A 偏置**：本文自陈 3′ poly-A 捕获**系统性欠读非 poly(A) 化转录本**[r1]；作为核转录组，L-EC 的**胞浆/短寿命转录本读数偏低**，缺失不得读作阴性（见 [[snrna_seq]]）。
- **采样自由度上限**：L-EC 属**稀有簇**，本文自陈稀有细胞类型的差异表达检验功效不足；因此本页**不写** L-EC 的腔室差异基因、性别差异基因或疾病丰度变化。
- **粒度未外推**：本页**不做** L-EC 亚型细分（例如心外膜侧 vs 大血管伴行）；本文样本量（7 供体、无大血管）不支持。