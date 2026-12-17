---
id: cytoplasmic_fragment_artifact_cardiac_snrna
type: feature
feature_kind: program
title: Cytoplasmic-Fragment Artifact in Cardiac snRNA-seq (clusters 5/12, CM-S5, EC-S5; mature-mRNA + mt-gene enriched)
aliases: [Cytoplasmic fragment artefact, Cytoplasmic debris cluster, CM-S5, EC-S5, Cluster 5, Cluster 12, Cytoplasmic-fragment cluster]
modalities: [rna]
key_cells: [cardiomyocyte, endothelial_cell]
---

# Cytoplasmic-Fragment Artifact in Cardiac snRNA-seq

> 心脏 **snRNA-seq 专属**的一类技术伪影：簇 **5** 与 **12**，以及心肌与内皮亚簇 **CM-S5**、**EC-S5**，被判定为**胞浆碎片（cytoplasmic fragments）**而非细胞，因而在 Tucker 2020 四腔室图谱中被**整体剔除**[r1]。
>
> 判别签名是**成熟 poly-A mRNA 与线粒体基因富集、nascent/intronic 读段匮乏** —— 即一个核分离过程中**破损肌细胞释放出的胞浆**带来的信号；作者明确把它与**异型双细胞**区分开，并把根源归到**心肌核分离的破损**上[r1]。

## Composition / Mapping

- **受影响簇（Tucker 2020，Louvain res 1.0 → 17 簇）**: 全局簇 **5** 与 **12**；亚簇级 **CM-S5**（心肌侧）、**EC-S5**（内皮侧）[r1]
- **组成偏移**: 相对真核，表现为 ① 成熟（已剪接、poly-A）转录本占比升高；② 线粒体基因读数升高；③ nascent/pre-mRNA（intronic）读段占比下降[r1]
- **与正常 snRNA 读出的方向相反**: 完整核的预期是**核内 pre-mRNA / 长内含子基因富集**、线粒体占比**极低**（见 [[snrna_seq]]）；胞浆碎片恰好把这条轴翻转，故其基线判据可用「intronic 占比 vs MT 占比」双向偏移来设门
- **细胞类型来源**: 以心肌为主（CM-S5，与其体积大、机械脆弱、核分离时易破损一致），内皮侧亦有对应（EC-S5）；**其余大类未报告同等亚簇**[r1]
- **排除而非合并（规则性结论）**: 作者**剔除簇**而**没有**把它们与同谱系的正常簇合并，也没有把它们命名为「应激态」或「去分化态」——排除后剩余 9 大类 / >20 亚簇用于下游 DEG、LDSC 与可药用基因组分析[r1]

## Cross-modal Behavior

- **RNA (`10x 3' v2 snRNA`)**: 本伪影的判别完全依赖**读段结构**（成熟 vs 内含子占比）与**MT 占比**；单看 UMI 深度或单看某个 marker 会把它误读为「高转录活性的心肌/内皮」[r1]
- **RNA (`scRNA` 对照)**: 胞浆碎片在做**全细胞** scRNA-seq 时并不表现为独立簇（全细胞本就以胞浆成熟 mRNA 为主，无非特权信号）；因此该伪影是 **snRNA-seq 特有**，跨模态搬运簇身份时不可假设两个模态有对应的「第 5/12 簇」
- **Protein / Spatial**: 本图谱无蛋白/空间模态；因此该伪影在蛋白层无可对应的验证通道，只能依赖核内读段构成判断[r1]
- **去背景的边界**: 该伪影**不是环境 RNA（soup）**，所以**CellBender 类背景去除无法消除它**（背景去除处理的是跨液滴的低水平 ambient），必须靠**簇级剔除**来处理（见 [[cellbender_ambient_background_removal_cardiac_snrna]]）[r1]

## Specificity & Pitfalls

- **vs 异型双细胞（heterotypic doublets）**: 双细胞是**两套独立转录组叠加**（同时携带两个谱系的完整核内程序，且 intronic 占比正常）；胞浆碎片只有**一套（胞浆）转录组**、且特征是**成熟 mRNA + MT 富集 / intronic 匮乏**。二者**须分别记账**，不可用同一个去除工具或同一条阈值处理[r1]
- **vs 环境 RNA 污染（ambient / soup）**: 环境 RNA 的特征是**跨簇均匀、低水平**的他人转录本，表现为「污染但不改变自身构成」；胞浆碎片的特征是**组成整体倾斜**（MT up、intronic down）[r1]
- **vs 真正的应激 / 去分化心肌状态**: 若把 CM-S5 读成应激态，会与真实的应激程序混淆（对照 [[ventricular_cardiomyocyte_cms4_ankrd1_kcp_remodeled]] 等以**特异 marker** 定义的状态）。判别要点：真状态的 marker 是**核内可稳定检出**的基因程序；胞浆碎片的「marker」实际上是**成熟转录本 + MT** 这类非特异性构成标记[r1]
- **vs 「低质量核」的一般 QC 阈值**: 只看 nUMI/nFeature 或单看 MT% 常会漏掉或误删；本伪影要求**同时**满足「intronic 占比下降 + MT 上升 + 成熟 mRNA 占比上升」才成立。作者报告的谱系里，该簇在标准核 QC 之后**仍然存在**，说明它在常规 QC 门之后仍需专门剔除[r1]
- **跨界定的反向错误**: 把该伪影错误**保留**并合并进心肌簇会**稀释**真心肌的 DEG 结果（尤其是线粒体与代谢基因的腔室/性别差异）；反之，把**真核**误判为胞浆碎片（例如本来就高 MT 的受损核）会系统性丢掉脆弱的 CM 亚群 —— 两种错误方向需分别以簇级供体分布与 intronic 占比复核[r1]
- **与「脆弱细胞缺失」互补**: [[snrna_seq]] 的核内偏置会让体积大的心肌被**更好**回收（相对全细胞）[r1]，但同一脆弱性也提高了**破损与胞浆碎片**率 —— 同一物理属性同时产生「回收优势」与「伪影风险」，不可只看一侧

## References

- [r1] Tucker, N. R., Chaffin, M., Bedi, K. C., Papangeli, I., Akkad, A.-D., Arduini, A., ... & Ellinor, P. T. (2020). Transcriptional and Cellular Diversity of the Human Heart. Circulation, 142(5), 466-482. 10.1161/CIRCULATIONAHA.119.045401 | year: 2020 | if: 35.5 | weight: 32.5

## Notes

- **命名**: 簇号（5 / 12）与亚簇号（CM-S5 / EC-S5）均为 Tucker 2020 的簇标签，已收入 `aliases`；跨论文通用描述为 "cytoplasmic fragment artefact (nuclear isolation of damaged myocytes)"。
- **为什么单独建页**：它不是某个普通单基因 marker，而是**一类需要专门判别与剔除的伪影程序**（读段构成层面的多特征 signature），属于 `feature_kind: program` 的正当用途（并可与 [[dissociation_stress_signature]]、ambient-RNA 类特征并列被引用）。
- **可迁移的判据（需重新标定）**：在**任一**肌肉/富含巨型细胞的组织的 snRNA-seq 中，都应主动检查是否存在「MT↑ + intronic↓ + 成熟 mRNA↑」的簇；但阈值**不能跨数据集直接搬**，因为 MT 阈值与测序深度/比对设置（是否 include-introns）高度相关。
- **图谱层面的影响**: 本图谱下游所有比例（CM ~35.9%、FB ~32.4%）与 DEG/LDSC 结论都是在**剔除了这 4 个簇之后**得到的；与未剔除胞浆碎片的图谱做比例比较时必须先核对口径（见 [[tucker2020_human_heart_chamber_snrna_atlas]]）。
- **未做的验证**: 作者未对这些簇做蛋白或原位验证（无对应模态）；「来源于破损肌细胞」是基于构成特征与心肌脆弱性的**归因**，非直接示踪证据。
- **与细胞类型页的挂接**：本页为跨谱系伪影，故**不**设 `parent`；受影响谱系见 [[cardiomyocyte]] 与 [[endothelial_cell]]。