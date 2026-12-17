---
id: archived_postmortem_brain_droncseq_habib2017
type: context
title: Archived Frozen Adult Mouse & Human Brain (post-mortem snRNA-seq, Habib 2017)
species: Homo sapiens; Mus musculus
tissue: Brain
uberon_id: UBERON:0000955
aliases: [Habib 2017 archival brain, DroNc-seq brain, GTEx archival hippocampus + PFC, frozen post-mortem brain snRNA-seq]
conditions: [normal, archival_frozen, postmortem]
---

# Archived Frozen Adult Mouse & Human Brain (post-mortem snRNA-seq, Habib 2017)

> 首个**归档冷冻成人脑**液滴单核图谱：7 份冷冻**海马 + 前额叶皮层（PFC）**尸检标本（**5 名成人，40–65 岁**，GTEx 归档 **3.5–5.5 年**），以 [[droncseq_single_nucleus_dropseq]] 采集 **19,550 核 / 保留 14,963 人核**；并配 **小鼠成人脑 13,313 核**（海马 n=4 只、PFC n=4 只）作为同平台跨物种对照。本页只记录分区、先验细胞池与群体结构逻辑；marker 表归各 `cell_identity` 页。

## Spatial Compartments

### 取材与样本架构
- **人**：7 份冷冻尸检标本的**海马（hippocampus）+ PFC**；5 名成人 40–65 岁；GTEx 归档冻存 3.5–5.5 年[r1]。
- **鼠**：成人脑，**海马（n=4 只）+ 前额叶皮层（n=4 只）**，共 13,313 核[r1]。
- **无解离**：核直接自冷冻组织分离，不经 37 °C 酶解（[[dissociation_stress_signature]] 缺失）[r1]。
- **3T3 细胞系**：5,636 核，作为核 vs 细胞（Drop-seq）的**同源基准对照**[r1]。

### 分区轴
- **海马内部分层**：CA 区**锥体细胞亚型**对应海马内解剖结构（CA1 vs CA3 分离）[r1]。
- **新皮层层序**：PFC **谷氨酸能亚型携带皮层分层 marker（`RORB`，层 4–5）**[r1]。
- **海马 vs PFC 双区对照**使"区域限制 vs 区域共享"可直接读出：**同类别 GABAergic 神经元跨脑区、跨动物聚在一起**（按细胞类型而非供体分组）[r1]。

## Cell Roster

### normal / 人 · 归档冷冻海马 + PFC（5 成人 40–65 岁）
- **Neuronal · 谷氨酸能**: 海马 CA 锥体亚型（CA1/CA3 结构对应）、PFC 层特异性谷氨酸能（`RORB` → 层 4–5），见 [[cortical_excitatory_pseudolineage]] 的成人核模态补充[r1]
- **Neuronal · GABA 能**: 具 **`PVALB` / `SST` / `VIP`** 经典分配的抑制性亚型，见 [[forebrain_gabaergic_lineage]]；marker 面板详见 [[gabaergic_interneuron_subtype_marker_panels]][r1]
- **Glial**: [[astrocyte]]、[[microglia]]、[[oligodendrocyte]]（+ OPC）——**低核 RNA 含量下仍干净分区**（均值仅 **607–1,077 genes/nucleus**），见 [[nuclear_low_rna_non_neuronal_recovery]][r1]
- **Rare / 候选**: 海马**限制性簇 14**——marker 层面推断为**稀有神经干细胞样**群体，**作者明确标注为 tentative**，见 [[neural_stem_cell_cluster14_hippocampal]][r1]

### normal / 鼠 · 成人海马 + PFC（n=4 each）
- **Neuronal · GABA 能**: 拆分出 **8 个亚群**，各带独特经典 marker 组合（`Pvalb`/`Sst`/`Vip` 骨架），见 [[gabaergic_interneuron_subtype_marker_panels]]、[[forebrain_gabaergic_lineage]][r1]
- **Neuronal · 谷氨酸能**: 海马 CA1 / CA3 解剖对应；皮层分层对应[r1]
- **Glial**: [[astrocyte]]、[[microglia]]、[[oligodendrocyte]]、OPC — 均值 **1,810 genes/nucleus**（神经元）vs **1,077**（非神经元）[r1]

### 群体结构 Delta
- **按细胞类型分组、而非按供体**：同类别 GABAergic 神经元**跨脑区、跨动物**聚合 —— 归档/多供体样本的**跨样本整合稳健性**的早期证据[r1]。
- **跨物种映射**：以 DroNc-seq GABAergic 亚簇训练的**多类随机森林** ⟶ 板式 sNuc-Seq 海马簇**近 1:1**；⟶ scRNA-seq 视觉皮层细簇可接受；人 GABAergic 亚簇映射到小鼠海马 / 小鼠视觉皮层 / 人皮层，`PVALB`/`SST`/`VIP` 分配一致，见 [[snrna_scrna_identity_concordance_benchmark]][r1]。
- **归档样本可及性**：**每一份归档标本都回收了神经元与胶质** —— 归档冷冻并非可用性的限制因素[r1]。

## Annotation Pitfalls

- **深度不足导致的不饱和**：脑数据集过滤门仅 >10,000 reads / >200 genes per nucleus（作者自陈饱和需 19,000–26,000 reads）[r1] —— 簇间基因数差异部分是**深度差异**，不可直接读作细胞类型差异。
- **低 RNA 非神经核易被误删**：[[astrocyte]]/[[microglia]]/[[oligodendrocyte]]/OPC 平均仅 607–1,077 genes/nucleus；按全细胞 scRNA-seq 阈值（如 >500–1,000 genes）粗暴过滤会**系统性丢失胶质**，见 [[nuclear_low_rna_non_neuronal_recovery]][r1]。
- **线粒体/胞浆基因不可做阴性门控**：核库 intronic 41.8% / exonic 46.2%，`Mt-` 基因几乎缺席；缺失属模态属性，见 [[nuclear_vs_cellular_read_composition]][r1]。
- **个体差异未评估**：年龄（40–65 岁）与病理带来的个体间变异在本研究被**明确留作 future work**[r1] —— 任何"成人脑 X 基因随龄变化"的跨研究引用，不得回溯至本数据。
- **无负向 marker 定义**：论文的簇门控全为**正向 marker 组合**，未给阴性排除基因；跨数据集套用时须自行补阴性门控[r1]。
- **谱系/生态位关系未显式推断**：仅有解剖/区域分组，**无 trajectory、RNA velocity 或邻域互作**分析[r1]。
- **簇 14 是候选而非确证**：稀有神经干细胞样身份**仅由 marker 推断**、作者标注 tentative；不得作为"成人海马存在 NSC"的确证引用，见 [[neural_stem_cell_cluster14_hippocampal]][r1]。
- **内含子读段未利用**：主分析仅 exonic；内含子读段的增益是未开发方向[r1]。
- **与新鲜组织图谱不可直接等同**：本页为**归档冷冻 + 核模态**；与新鲜 Drop-seq（如 [[mouse_nervous_system_cell_atlas_zeisel2018]]）比较时须同时叠加"归档/核"两重偏移。

## References

- [r1] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- **本页定位**：本库中第一个**归档冷冻成人（人 + 鼠）死后脑** snRNA-seq 上下文；与 [[mouse_nervous_system_cell_atlas_zeisel2018]]（新鲜 Drop-seq 全神经系）与胚胎期图谱（La Manno 等背景页）互补而非重叠。
- **重用方向**：所有在本页出现的细胞类型均已存在既有 `cell_identity` 页，本文**不新建 identity**；其贡献是这些类型的**核模态可迁移性（nuclear transposability）**证据。
- **供体信息**：5 名成人 40–65 岁；GTEx 归档 3.5–5.5 年；具体供体元数据（性别/死因/PMI）不在本页固化，需回原论文表。
- **数据规模备忘**：人 19,550 采集 / 14,963 保留；鼠 13,313；3T3 5,636；合计 **39,111 核**[r1]。