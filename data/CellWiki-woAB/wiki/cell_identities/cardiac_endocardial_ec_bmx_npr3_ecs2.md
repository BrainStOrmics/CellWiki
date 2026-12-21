---
id: cardiac_endocardial_ec_bmx_npr3_ecs2
type: cell_identity
granularity: cell_type
title: Cardiac Endocardial-Like Endothelial Subcluster EC-S2 (BMX+ NPR3+; mouse endocardium-matched)
aliases: [EC-S2, EC_S2, EC-S2 (BMX+ NPR3+), Cardiac endocardial-like EC, Endocardium-like endothelial cell (human heart)]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_cell, cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker, pericyte, cardiac_activated_fibroblast_fb4_postn]
core_signature:
  rna:
    pos: [BMX, NPR3, VWF, PECAM1]
    neg: [PROX1, PDPN, PDGFRB, PTPRC]
---

# Cardiac Endocardial-Like Endothelial Subcluster EC-S2

> 成人人心内皮细胞（clusters 9/10）内部的一个亚簇，门控为 **`+BMX`（AUC 0.65）与 `+NPR3`（AUC 0.65）**，其 `NPR3` 签名与**小鼠成体心内膜（endocardium）**匹配，被作者读作**心内膜样（endocardial-like）**内皮亚群[r1]。泛内皮门控（`VWF` 0.88/0.77、`PECAM1` 0.71/0.81）由父代 [[endothelial_cell]] 继承。

## Contexts

### Homo sapiens · Heart (adult, normal — chamber-stratified lateral wall biopsy)
- **Assay / atlas frame** (`snRNA`, 10x Genomics 3′ v2): 287,269 nuclei，7 例神经学判定脑死亡器官供体（4 女 / 3 男），**四腔室侧壁**（LA/RA/LV/RV）采样，MAGNet 方案冷停搏并 4 h 内冻存；CellRanger 2.1.1 → CellBender v0.1 → scVI 整合 → Louvain res 1.0，得到 17 簇 / **9 大细胞类型** / >20 亚簇[r1]
- **RNA** (`snRNA` subcluster markers): +BMX[r1], +NPR3[r1] —— 两者 **AUC 均为 0.65**，恰落在本文**亚簇层级阈值**上（亚簇判据 AUC >0.65 且 lnFC >0.50）[r1]
- **RNA** (`snRNA`, pan-EC inherited program): +VWF[r1], +PECAM1[r1]（内皮父簇 clusters 9/10，VWF AUC 0.88 / 0.77，PECAM1 0.71 / 0.81）
- **Cross-species anchor** (`mouse adult endocardium signature`): EC-S2 的 `NPR3` 程序与**小鼠成体心内膜**签名一致；人是本次分析的数据主体，小鼠侧仅作**签名匹配**而非共嵌入[r1]
- **Chamber distribution**: 本亚簇被记为腔室分辨的 EC 亚簇之一；但本数据集的**完整腔室亚簇占比表未在本次录入中给出**，故不写具体腔室百分比（见 Notes）
- **Excluded sibling** (`cytoplasmic fragment`): EC-S5 被作者判定为**胞质碎片伪影**（成熟 mRNA + mt 基因富集）并剔除 → [[cytoplasmic_fragment_artifact_cardiac_snrna]]；EC-S2 是保留簇，不是伪影簇（判读流程见 [[cellbender_ambient_background_removal_cardiac_snrna]]）[r1]
- **Spatial / niche**: 本次录入未获得 EC-S2 的 RNA-ISH 或原位定位结论；内皮下（endocardial lining）位置是**基于小鼠签名匹配的推断**，非本文原位验证[r1]

## Distinguishing

- **vs [[endothelial_cell]]（泛内皮门控）**: 泛 EC 用 `PECAM1/CDH5/VWF/CLDN5/KDR`[r1]；EC-S2 的判别轴是 **`BMX` + `NPR3` 双阳性**。二者都是 **亚簇层级（AUC 0.65）** 的 marker，即使单独阳性也不足以判 EC-S2，必须同时排除下面几类。
- **vs [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]]（淋巴内皮 L-EC，subgroup 4）**: 淋巴侧为 `PROX1+ FLT4+ PDPN+`（PPV50 0.95 / 0.91 / 0.94）；EC-S2 为 `-PROX1/-PDPN` 的血管内皮侧。两者虽同属 clusters 9/10 内皮父簇，但 marker 集**无交集**，禁止合并。
- **vs [[pericyte]]**: 壁细胞为 `PDGFRB+ RGS5+`（本题数据中 PDGFRB AUC 0.75）；EC-S2 为 `-PDGFRB`。注意本数据集 **P-S2 携带 `VWF`（AUC 0.77）**，被作者标记为可能的内皮样双细胞/胞质污染 —— **不得**因 `VWF+` 就把 P-S2 归入 EC-S2[r1]。
- **vs 动脉 / 静脉内皮（不可用本数据集判定）**: **Tucker 采样取自四腔室侧壁心肌，不含大血管**，因此该图谱**无法解析动脉与静脉内皮**（作者自陈限制，后由 Litviňuková / Hocker 类大血管含入的设计补足）[r1]。因此**`BMX` 的"动脉"语义在本数据集中不可用于判型**：本页把 BMX 读作 **EC-S2 门控**，不读作"动脉内皮身份"。任何"动脉 EC / 静脉 EC"的论点须引别的数据源，不得引本页。
- **vs [[cardiac_activated_fibroblast_fb4_postn]] / stromal**: 成纤维侧为 `DCN+ ELN+ ABCA6/8/9+` 间质程序（本数据集 fibroblast 占 ~32.4%）；EC-S2 为 `-DCN`。两类在本图谱的簇层级完全分离。

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **粒度选择**：本页定为 `cell_type`（`parent: endothelial_cell`），因为 EC-S2 在本文体系内是一个**内皮亚簇**（subcluster），其身份锚点是与**小鼠成体心内膜签名匹配**，而非某个疾病/刺激下的临时状态；`cl_id: CL:0000115` 借用自父代内皮本体术语，**不表示**存在独立的"心内膜样内皮"CL 编号。
- **命名去除论文前缀**：`EC-S2` 为 Tucker 2020 的簇标签，已收入 `aliases`；跨论文通用名暂定为 "cardiac endocardial-like endothelial cell"，但**该通用名尚未在其他图谱中获得独立验证**，跨文献引用时应写全 "Tucker 2020 EC-S2"。
- **AUC 口径警告（关键）**：`BMX` 与 `NPR3` 的 AUC 均为 **0.65**，即**刚好等于**本文亚簇 marker 阈值。该数值在 AUC 语义下是"可区分但非高特异"，**不等于阴性细胞完全不表达**（作者自陈 AUC 不蕴含其他细胞类型中不存在）。因此 `BMX+`/`NPR3+` **不可**当作单基因充分判据。
- **"endocardial-like" 是签名匹配推断，未做原位验证**：本数据集为 **snRNA-seq 悬浮核**，无空间模态（无 Visium / 无 smFISH / 无 IHC），因此"心内膜"这一**解剖位置**结论完全依赖与小鼠签名的相似性。要落实位置，需要在人心室壁内膜面做 NLRP3/`NPR3`/`BMX` 原位共染。
- **采样限制 → 血管分区未解析**：四腔室侧壁心肌活检**不含大血管**（作者自陈）。因此本页**禁止**被用于：(a) 支持"BMX 标记人心脏动脉内皮"；(b) 论证人心脏存在/不存在动脉-静脉分区。这类论断应引 [[endothelial_cell]] 或其他含大血管的心脏图谱。
- **胞质碎片伪影的判别**：与 EC-S2 同父簇的 **EC-S5** 被作者剔除为胞质碎片簇（成熟 poly-A mRNA 与 mt 基因富集，非 nascent/intronic 富集）—— 那是**另一类**失败模式，既非异型双细胞也非 ambient 污染，见 [[cytoplasmic_fragment_artifact_cardiac_snrna]]。**不得**把 EC-S5 与 EC-S2 合并或互相替代。
- **ambient / 胞质溢出陷阱**：本数据集的 ambient 污染会把腔室限制性转录本错误分配到其他细胞类型（作者举例：*NPPA* 出现在 FB-S2、*VWF* 出现在 P-S2）[r1]。因此对 EC-S2 判型前须确认 `VWF`/`NPR3` 并非来自邻近 CM/EC 溢出 —— 这也是本文要求先做 CellBender 去背景的原因（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）。
- **非伪影候选但不能当双细胞**：双细胞在本文中被单列为一类失败模式；EC-S2 是被保留并命名的亚簇，故**不属于**双细胞剔除集。