---
id: droncseq_single_nucleus_dropseq
type: assay
title: DroNc-seq — Massively Parallel Single-Nucleus RNA-seq
modality: rna
aliases: [DroNc-seq, DroNc-Seq, Droplet single-nucleus RNA-seq, Drop-seq nuclei, STAMP snRNA-seq]
---

# DroNc-seq — Massively Parallel Single-Nucleus RNA-seq

> 液滴式单核 RNA 测序：把 **sNuc-seq 的核分离** 与 **Drop-seq 的 STAMP 微流控液滴共封装** 合体，直接对**新鲜冷冻 / 轻度固定**的归档组织分离核做并行条形码化，**全程无酶解解离**。

## Detection Biases

- **核内 RNA 组成偏置**：读段构成以**内含子占比极高**为特征——核库 ~**46.2% exonic / 41.8% intronic**，同源细胞库为 **75.2% exonic / 9.1% intronic**[r1]；nascent（未剪接）转录本是核制备的天然标志，详见 [[nuclear_vs_cellular_read_composition]]。
- **胞浆转录本缺失**：线粒体基因（`Mt-nd1/2/4` 类）在读段层面几乎只出现在细胞库；核库富集 lncRNA **`Malat1`**、**`Meg3`**[r1]。这是**文库类型 QC 判别轴**，不是细胞身份轴——不可据此把非神经核判为低质量。
- **每核检出量低于全细胞**：~160k reads/nucleus 下平均 **3,295 genes / 4,643 transcripts**（3T3）、**2,731 genes / 3,653 transcripts**（小鼠脑）、**1,683 genes / 2,187 transcripts**（人脑）；对照 Drop-seq 全细胞 3T3 为 5,134 genes/cell[r1]。饱和估计在 19,000–26,000 mapped reads/nucleus。
- **脑数据集深度偏低**：小鼠与人脑样本过滤阈值仅 >10,000 reads 与 >200 genes/nucleus，处于**未饱和**区，跨数据集比较必须按深度校正[r1]。
- **共享核/细胞物理化学**：与 [[scrna_10x_3p]] 同属油包水液滴体系，因此**环境中游离 RNA（ambient soup）同样需要校正**；但污染源是核裂解液而非胞浆液。

## QC & Artifact Signals

- **高产率核回收**：高质量核产率 **78%（3T3）/ 89%（小鼠脑）/ 95%（人脑）**，显著高于 Drop-seq 全细胞的 72%[r1] —— 归档组织上核捕获比细胞捕获稳健得多。
- **过滤门**：>10,000 reads、>200 genes/nucleus；低读段核基本携带的是 ambient 而非自我转录本[r1]。
- **极低线粒体比例**：核裂解质量差时 MT 读段升高（胞浆碎片残留），与 [[snrna_seq]] 同一判据。
- **解离应激缺失**：核分离完全不经 37 °C 酶解，[[dissociation_stress_signature]] 的 IEG/HSP 程序被**结构性规避**（见 [[dissociation_stress_signature]]）[r1]；这使核模式成为解离伪影的**参照对照模态**。
- **归档样本质量参差**：尸检冷冻样本（GTEx 归档 **3.5–5.5 年**）在核得率、基因数上个体间波动大；Habib 2017 明确**未评估**年龄/病理带来的个体差异[r1]。

## Cross-modal Alignment

- **核 ↔ 细胞平均表达高度一致**：单核平均值 vs 单细胞平均值 **Pearson r = 0.87**，说明核模式下身份信号整体保留（详见 [[snrna_scrna_identity_concordance_benchmark]]）[r1]。
- **跨模态簇映射**：以 DroNc-seq GABAergic 亚簇训练的 **多类随机森林** 近 1:1 映射到板式 sNuc-Seq 海马簇，并较好地映射到 scRNA-seq 视觉皮层细簇[r1]——即**核模态间**与**核↔细胞模态间**的注释词表都可迁移。
- **不要用胞浆/核糖体/线粒体基因做阴性门控**：与 [[snrna_seq]] 同规则；缺失 `Mt-` 与核糖体蛋白转录本属模态属性。
- **内含子读段未被利用**：Habib 2017 主分析仅用 exonic reads，作者自陈内含子读段是**未开发的高增益方向**（后续 `--include-introns` 类流程才回收）[r1]。
- **与板式 [[snrna_seq]] 的分工**：sNuc-seq 为板式/低通量、逐核分孔；DroNc-seq 为液滴/高通量（本研究共**39,111 核**，含 3T3、小鼠脑、人脑三套）[r1]。

## References

- [r1] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- **定位**：归档冷冻组织、CNS 神经元、脆弱大胞体细胞的**高通量核模态**；与板式 [[snrna_seq]]、全细胞 [[scrna_10x_3p]] 三者构成"胞浆/核 × 板式/液滴"的 2×2 对照。
- **主应用页**：[[archived_postmortem_brain_droncseq_habib2017]]（小鼠 + 人归档脑 14,963 / 13,313 核上下文）。
- **不要当作全细胞 scRNA-seq 复用**：其基因检出下限显著更低，尤其是低 RNA 含量的非神经核（**607–1,077 genes/nucleus**），需按 [[nuclear_low_rna_non_neuronal_recovery]] 的判读规则处理。
- **协议要点**：核分离（含 mild fixation 选项）→ STAMP 液滴共封装（含 barcoded oligo-dT 珠子）→ 逆转录/扩增，全程无需完整细胞。