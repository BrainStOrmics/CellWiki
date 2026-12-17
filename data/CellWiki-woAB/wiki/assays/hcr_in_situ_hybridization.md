---
id: hcr_in_situ_hybridization
type: assay
title: Hybridization Chain Reaction (HCR) In Situ RNA Detection
modality: spatial
aliases: [HCR, HCR-ISH, HCR RNA-FISH, Hybridization chain reaction in situ hybridization, v3HCR]
---

# Hybridization Chain Reaction (HCR) In Situ RNA Detection

> 无酶的**杂交链式反应**原位 RNA 成像：分裂式 DNA 探针（split-initiator probe pair）与荧光标记发夹（hairpin）自组装成聚合物。相较传统 FISH **信噪比高、无需蛋白酶/酶促放大、可多轮多色复用**，是 scRNA-seq 簇注释的空间验证主力。

## Detection Biases

- **单分子衍射极限点状信号**：每个转录本呈可计数的点，适合**单细胞计数与亚域边界判定**（如判定 striola 内某 marker 的正率），而非仅做「阳/阴」定性[r1]。
- **探针组覆盖窗口有限**：每个基因需 8–20 对 split probe，只能靶向基因**内部 ~1 kb 窗口**；短外显子或无合适窗口的基因无法设计探针，无法用 HCR 验证[r1]。
- **受光学与消光限制**：多色复用范围受通道数与自发荧光限制；厚组织需透明度处理，深/致密组织（如骨迷路内耳）存在穿透不足[r1]。
- **无酶放大 = 更接近真实分子数**：与显色 ISH（酶促放大）相比，HCR 的强度-分子数关系更线性，可做**半定量**跨区域比较[r1]。

## QC & Artifact Signals

- **组织自发荧光**：内耳等高自发荧光组织（含 F-actin 富集的静纤毛束）易产生假阳性斑点；须配 `no-probe` 与 `scrambled-probe` 阴性对照[r1]。
- **探针串扰（probe set cross-talk）**：多基因同轮检测时须按官方 orthogonality 表组合；同轮 channel 间距不足会造成伪共定位[r1]。
- **计数规则不统一**：HCR 定量高度依赖体素阈值与计数半径（常以 DAPI/Hoechst 核分割为 cell 归属），报告中须写明阈值策略；否则跨研究比例不可比[r1]。

## Cross-modal Alignment

- **解决 scRNA-seq 与空间 mRNA 的「定量方向不一致」**：解离 scRNA-seq 丢失组织坐标、且对 zone 比例无偏但**对 zone 内平均表达不敏感**；当两者方向相反时（如本库记录的 `NREP`：scRNA 两区相等、HCR 呈 extrastriolar 偏倚），优先以原位计数为空间判据并保留两种陈述——已登记至工作区 `contradictions.md` 冲突台账[r1]。
- **与免疫染色联合**：HCR 蛋白/RNA 共标（如 `SOX2` 免疫染色 + HCR 计数）可直接判定某 zone 内**是否存在 SOX2 阴性细胞**这一阴性主张[r1]。
- **snRNA 的内含子探针**：HCR 可设计内含子探针以区分核内 vs 胞浆转录本，与 [[snrna_seq]] 的核定位偏倚互补[r1]。

## References

- [r1] Sato, M. P., et al. (2025). Transcriptomic comparison of avian auditory and vestibular sensory epithelia. iScience. 10.1016/j.isci.2025.113780 | year: 2025 | if: 4.6 | weight: 4.1
- [r2] Choi, H. M. T., Chang, J. Y., Trinh, L. A., Padilla, J. E., Fraser, S. E., & Pierce, N. A. (2010). Programmable in situ amplification for multiplexed imaging of mRNA expression. Nature Biotechnology, 28(11), 1208-1212. 10.1038/nbt.1692 | year: 2010 | if: 33.1 | weight: 28.1

## Notes

- 与目录内空间类 assay（[[xenium_spatial]]、[[visium_spatial]]）的差别：HCR 属**靶向原位成像**，基因面板由研究者自行设计、通量 3–10 基因/切片，但无测序、成本低、可做单细胞计数与形态学联合。
- 本库使用时优先把 HCR 视为 scRNA-seq 簇注释的**空间外部验证层**，不单独作为新细胞身份的建页依据。