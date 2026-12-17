---
id: cardiac_resident_macrophage_ms1_rbpj_f13a1
type: cell_identity
granularity: cell_state
title: Cardiac-Resident Macrophage M-S1 (CD163+ MRC1+ RBPJ+ F13A1+; M2-like) — Tucker cluster 8
aliases: [M-S1, M_S1, M-S1 (RBPJ+ F13A1+), Cluster 8 macrophage, Cardiac resident macrophage M-S1]
cl_id: CL:0000235
parent: macrophage
confused_with: [cardiac_macrophage_ms2_col23a1_right_atrial, macrophage, monocyte, dendritic_cell]
core_signature:
  rna:
    pos: [RBPJ, F13A1, CD163, MRC1, COLEC12, SLC11A1]
    neg: [CD3E, MS4A1]
---

# Cardiac-Resident Macrophage M-S1

> 成人人心**常驻表型巨噬细胞（cluster 8）**中的主力亚簇：在心脏常驻门控 `CD163+ MRC1+ COLEC12+ MARCH1+ SLC11A1(NRAMP1)+` 之上，以 **`RBPJ`（AUC 0.85）与 `F13A1`（AUC 0.84）** 定义[r1]。两者均为本数据集**全局簇层级** marker（本文全局判据 AUC >0.70 且 avg lnFC >0.60），其高 AUC 说明该签名在巨噬细胞内区分度强。作者将 M-S1 的读法记为 **M2-like（替代性活化/常驻修复样）**。

## Contexts

### Homo sapiens · Heart (adult, normal — chamber-stratified lateral wall biopsy)
- **Assay / atlas frame** (`snRNA`, 10x Genomics 3′ v2): 287,269 nuclei，7 例神经学判定脑死亡器官供体（4 女 / 3 男），四腔室（LA/RA/LV/RV）侧壁采样；CellRanger 2.1.1 → CellBender v0.1 → scVI → Louvain res 1.0，17 簇 / **9 大细胞类型** / >20 亚簇[r1]
- **RNA** (`snRNA`, cluster 8 / resident macrophage parent gate): +CD163[r1], +MRC1[r1], +COLEC12[r1], +MARCH1[r1], +SLC11A1(NRAMP1)[r1] —— AUC 依次 0.84 / 0.85 / 0.72 / 0.72 / 0.74，共同构成"心脏常驻"分子表型
- **RNA** (`snRNA`, M-S1 subcluster markers): +RBPJ[r1], +F13A1[r1] —— AUC **0.85 / 0.84**，为本文亚簇中较高的区分度数值
- **RNA** (`snRNA`, pan-macrophage inherited program): +CD68[r1]（[[macrophage]] 泛髓系门控，无判别力）
- **Functional reading** (`M2-like`): M-S1 被作者读作 **替代性活化/组织修复样（M2-like）** 常驻心脏巨噬细胞；该读法**基于 marker 组合而非功能实验**（本数据集无刺激/阻断/共培养）
- **Chamber distribution**: M-S1 **不呈腔室偏倚**（与 M-S2 的强 RA 偏倚形成对照，见 [[cardiac_macrophage_ms2_col23a1_right_atrial]]）；本次录入**未给出 M-S1 的四腔室占比表**，故不写腔室百分比
- **Compositional frame**: 巨噬细胞属本文 9 大细胞类型中的 immune 区室；心肌活检四腔室样本的 non-CM 组成以 fibroblast(~32.4%)、 endothelial(~7–8% 量级)、immune 等分区记录，本文自陈 **macrophage 在非心肌细胞中腔室 DEG 数为 320**（低于 fibroblast 765、高于 pericyte 125）→ [[cardiac_chamber_transcriptional_asymmetry_lv_rv_symmetry]][r1]
- **Excluded / artifact neighbours**: 本文的**胞质碎片簇（clusters 5/12、CM-S5、EC-S5）**与**异型双细胞**被单独列出并剔除 → [[cytoplasmic_fragment_artifact_cardiac_snrna]]；M-S1 是保留亚簇。去背景流程见 [[cellbender_ambient_background_removal_cardiac_snrna]]
- **Spatial / niche**: 本数据集**无空间模态**（无 Visium / smFISH / IHC），因此"血管周 / 心外膜 / 淋巴管旁"等解剖定位**不可**由本页支撑

## Distinguishing

- **vs [[cardiac_macrophage_ms2_col23a1_right_atrial]]（M-S2）**: M-S2 为 **`COL23A1+`（AUC 0.65）且 94.0% 来自右心房**；M-S1 为 `RBPJ+ F13A1+`（0.85 / 0.84）且**无腔室偏倚**。二者共享 cluster 8 常驻门控，但**判别 marker 不交叠**，且功能读法不同（M-S1 = M2-like 常驻；M-S2 = 腔室印记亚簇）。**禁止**因同为 cluster 8 亚簇而合并。
- **vs [[macrophage]]（泛巨噬门控）**: 泛巨噬为 `CD68+ C1QA/B/C+ APOE+ MRC1+`[r1]；M-S1 的判别轴是 **`RBPJ` + `F13A1`** 而非泛髓系基因。`CD163`/`MRC1` 是 cluster 8 **父簇**门控，**不是 M-S1 专属**（M-S2 亦带）。
- **vs [[monocyte]]**: 单核侧为 `S100A8/A9+ FCN1+ VCAN+` 且 `CD163/MRC1` 低；M-S1 为 `+CD163 +MRC1 +COLEC12` 的常驻表型。注意 `VCAN` 在本库心脏语境下另有归属（FB-S4 的 `ADAMTS4/VCAN/AXL` 成纤维激活态）—— **`VCAN+` 不是单核专属**，跨页判断须限定细胞区室。
- **vs [[dendritic_cell]]**: 本数据集未把 cDC（`CLEC9A/XCR1`、`CD1C/FCER1A`）或 mregDC（`LAMP3/CCR7`）归入 cluster 8；M-S1 无上述程序。作者未就 DC 与 M-S1 的边界做专门讨论，故本页**不主张** DC 混淆已排除，仅记录其 marker 不重叠。
- **`F13A1` 的跨组织陷阱**: `F13A1`（凝血因子 XIII A 亚基）在**组织常驻巨噬**语境是经典 M2/常驻 marker，但在别的组织亦可为基质/纤维细胞样来源，**不可单基因跨器官搬运**；本页的判型必须与 **`RBPJ` + cluster 8 常驻门控**同时使用。
- **AUC 0.85 / 0.84 的读法**: 与 EC-S2 的 AUC 0.65 不同量级，说明本页两 marker 属**高区分度**；但作者自陈 **AUC 不蕴含"其他细胞类型完全不表达"**，故 `RBPJ+`/`F13A1+` 仍不能单独作为充分判据。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页定为 `cell_state`（`parent: macrophage`），因为 M-S1 是**cluster 8 常驻巨噬父簇之下的一个亚簇**，其命名锚点是 marker 组合（`RBPJ/F13A1`）+ "M2-like" 的**状态读法**，而非独立谱系或独立 CL 术语；`cl_id: CL:0000235` 借用自父代巨噬细胞本体术语。
- **命名去除论文前缀**：`M-S1` / `cluster 8` 为 Tucker 2020 的簇标签，已收入 `aliases`；跨论文通用名写作 "cardiac resident macrophage"，但**跨图谱引用应写全 "Tucker 2020 M-S1"**（各图谱对常驻心脏巨噬的亚簇拆分不一致）。
- **"M2-like" 是 marker 读法，不是功能证明**：本数据集**无体外极化、无细胞因子刺激、无功能阻断实验**；M2 语义来自 `CD163`/`MRC1`（CD206）等清道夫/甘露糖受体组合的常规注释习惯。本页**不主张** M-S1 具抗炎或促纤维化功能。
- **M1/M2 二分法的适用性限制**：本文用"resident vs 腔室印记亚簇"的框架拆 M-S1/M-S2，**未采用**经典 M1/M2 极化实验体系；引用时不要把本页写成"心脏 M2 巨噬"的正统代表。
- **`F13A1` 与 `RBPJ` 的 AUC 高但非充分**：AUC 0.85 / 0.84 属本数据集的**高区分度**档位，但作者自陈 AUC ≠ 其他细胞类型不表达；且 `RBPJ` 是 **Notch 通路转录因子**，为广泛表达的核内 TF，`RBPJ` 的核内 readout 不具组织特异性。
- **3′ poly-A 偏置 & 核 RNA 偏置**：本文为 3′ 端核转录组，**系统性欠读非 poly(A) 化转录本**；核内读数对胞浆/短寿命转录本偏低，缺失不得读作阴性（见 [[snrna_seq]]）。
- **ambient 与错配**：本数据集 ambient 污染可把腔室限制性转录本错配到其他细胞类型（作者举例：*NPPA* 出现在 FB-S2、*VWF* 出现在 P-S2）[r1]；判 M-S1 marker 前须确认非邻近 CM/EC 溢出 —— 这也是本文先用 CellBender 去背景的原因（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）。
- **稀有亚簇的功效上限**：本文自陈**稀有细胞类型差异表达功效不足**；故本页**不写** M-S1 的疾病丰度变化、性别差异基因（本文 macrophage 仅 3 个性别相关 DEG，含 chrX/Y）或 chamber DEG 明细。
- **性别主效应仅在供体层级**：本文性别分析为 **4 女 / 3 男，功效不足**（作者自陈）；因此不得据本页主张任何心脏巨噬的性别偏倚。相关全局读法见 [[cardiac_sex_specific_expression_neb_znf827_crispld2]]。
- **粒度不发生态细分**：本文未把 M-S1 进一步切成"修复/焦亡/炎性"等子态；本页**不做**该类外推。