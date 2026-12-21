---
id: snrna_scrna_identity_concordance_benchmark
type: feature
feature_kind: program
title: snRNA-vs-scRNA Transcriptome Concordance Benchmark (Pearson r = 0.87)
modalities: [rna]
aliases: [Nuclear-cellular concordance, r=0.87 benchmark, random-forest nuclear mapping, nuclear transposability of identity markers]
key_cells: [forebrain_gabaergic_lineage, cortical_excitatory_pseudolineage, astrocyte, microglia, oligodendrocyte]
---

# snRNA-vs-scRNA Transcriptome Concordance Benchmark

> **核模态注释可迁移性**的定量基准：单核平均表达与单细胞平均表达 **Pearson r = 0.87**；以核模态 GABAergic 亚簇训练的**多类随机森林**能**近 1:1** 映射到板式 sNuc-Seq 簇，并较好地映射到 scRNA-seq 皮层细簇。

## Composition / Mapping

- **全局相关性**[r1]：单核 vs 单细胞**基因平均表达**（同源 3T3 细胞系对照体系中测得）**Pearson r = 0.87** —— 即核模态的**身份信号整体保留**，尽管每核基因检出显著更低（3,295 vs 5,134 genes/cell）[r1]。
- **跨模态随机森林映射**[r1]：以 [[droncseq_single_nucleus_dropseq]] 的 **GABAergic 亚簇**为训练集，输出到
  1. 板式 **sNuc-Seq 海马**簇 —— **近 1:1** 对应；
  2. **scRNA-seq 视觉皮层**细簇 ——  satisfactorily（可接受）；
  3. 交叉物种：**人 GABAergic 亚簇** → 小鼠海马（sNuc-Seq）、小鼠视觉皮层（scRNA-seq）、人皮层（snRNA-seq），三方 `PVALB`/`SST`/`VIP` 分配一致[r1]。
- **判别谱**：`PVALB` / `SST` / `VIP` 亚型骨架（见 [[gabaergic_interneuron_subtype_marker_panels]]）在核 ↔ 细胞、鼠 ↔ 人四条轴上均成立 —— 说明**该层级的选择性 marker 是核模态可迁移的**。

## Cross-modal Behavior

- **RNA（核 vs 细胞）**：相关性高但**每基因绝对检出下降**；identity marker 的组合门控（2–3 基因）比单基因阈值更稳健。
- **RNA（液滴核 vs 板式核）**：DroNc-seq ⟷ sNuc-Seq 的近 1:1 映射说明**平台差异（液滴 vs 板式）小于模态差异（核 vs 细胞）**——核模态内部词表可互换[r1]。
- **跨物种（人 ↔ 鼠）**：GABAergic 亚型映射一致，为跨物种注释词表复用提供直接证据[r1]。
- **与全细胞图谱的对照**：本基准支持把新鲜组织 scRNA-seq 图谱（如 [[mouse_nervous_system_cell_atlas_zeisel2018]]）的 marker 词表**受控迁移**到归档冷冻 snRNA 数据，见 [[archived_postmortem_brain_droncseq_habib2017]]。

## Specificity & Pitfalls

- **"r = 0.87" 不是细胞级别的相关性**：它是**基因平均表达**的全局相关（同源 3T3 基准），不是逐细胞配对相关；不可用它论证"每一对核/细胞一一对应"[r1]。
- **随机森林精度 ≠ 单簇准确率**：论文报告的是**近 1:1 的簇级对应**与 "satisfactory" 的皮层映射，**未**给出逐簇 precision/recall 表；不得引用为某一具体亚型的准确率[r1]。
- **映射不对称**：核→细胞方向（训练核、预测细胞细簇）在皮层上弱于同模态（核→板式核）——即**跨模态细簇分辨率会掉档**；判读跨模态映射时审慎对待**细簇**级结论。
- **dropout 不是阴性证据**：核模态缺失胞浆/线粒体/核糖体转录本属模态属性（见 [[nuclear_vs_cellular_read_composition]]），据此做阴性门控会**系统性错判**。
- **低 RNA 群体另当别论**：胶质核仅 607–1,077 genes/nucleus，其"可迁移性"建立在**簇级**而非单核级，见 [[nuclear_low_rna_non_neuronal_recovery]]。
- **深度不对称**：DroNc-seq 脑数据集在 ~10k reads 的未饱和区；r=0.87 是在 3T3 同源对照中得到的，向低深度人尸检脑外推需加限定[r1]。
- **无负向 marker 基准**：Habib 2017 全为正向 marker 门控，本基准**不覆盖**阴性排除基因的可迁移性[r1]。

## References

- [r1] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- **核心用途**：为"能否把 scRNA-seq 注释词表搬到 snRNA-seq 数据上"提供**定量背书**——答案是"簇级可以，细簇级打折，单基因阈值不可靠"。
- **配套页**：[[nuclear_vs_cellular_read_composition]]（为何有差异）、[[nuclear_low_rna_non_neuronal_recovery]]（低 RNA 群体如何仍可分）、[[snrna_seq]]（模态手册）。
- **应用实例**：[[archived_postmortem_brain_droncseq_habib2017]] 的跨物种 GABAergic 映射。
- **待补**：分化方向（核→细胞 vs 细胞→核）的映射精度差、以及按基因素数分层的相关性曲线，本文未做。