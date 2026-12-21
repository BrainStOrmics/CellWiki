---
id: sc_aggregation_cross_species_human_mouse_liver
type: assay
title: Cross-Species Human–Mouse scRNA Cluster Aggregation (CCA) Validating Conserved Scar Macrophage States
modality: rna
aliases: [CCA cross-species liver aggregation, human-mouse liver MP CCA, cross-species scar macrophage alignment, Seurat CCA liver]
---

# Cross-Species Human–Mouse scRNA Cluster Aggregation (CCA) Validating Conserved Scar Macrophage States

> **跨物种（人 ↔ 鼠）单细胞簇聚合**的用法与偏置卡：以 **canonical correlation analysis（CCA）** 把人类肝硬化肝的单核吞噬细胞（MP）簇与**小鼠 CCl4 纤维化**肝的 MP 簇聚到同一对齐空间，用于**判定细胞状态的翻译守恒性**——本例的输出是 `hSAMΦ` 与小鼠 `mSAMΦ`（**mMP(2)**，`Cd9`⁺`Trem2`⁺`Spp1`⁺`Lgals3`⁺，损伤特异、纤维化中扩张）共聚[r1]。

## Detection Biases

- **CCA 对齐的是「簇的邻域结构」，不是表达量的定量可比性**：聚合能判「哪两个簇是同一状态」，**不能**输出跨物种的倍数变化或比例差异；任何「人比鼠更……」的丰度陈述都不能从 CCA 读出[r1]。
- **基因名映射的覆盖偏置**：跨物种对齐依赖一对一同源映射；**非同源基因与命名差异被丢弃**，故对齐结果偏向**保守的、强信号的**程序。物种特异基因（含多数免疫调控基因）在这一步被系统性排除[r1]。
- **物种大小写与命名约定**：人类用大写（`TREM2`, `CD9`, `SPP1`, `LGALS3`），小鼠用小写首字母（`Trem2`, `Cd9`, `Spp1`, `Lgals3`）；同一页面内混写易被误读为同一基因的两种状态[r1]。
- **比较臂为模型系统而非人类疾病**：小鼠侧为 **CCl4 慢性纤维化模型、末次注射后 24 h**（活动性纤维生成时相），与人类**终末期硬化**（长期沉积的成熟间隔）时相不同；CCA 的一致性支持**细胞状态的守恒**，**不支持**纤维化阶段或动力学等价[r1]。
- **消化/回收谱不同**：小鼠用 `collagenase D` + `collagenase V` + `dispase` + `DNase`；人类用 `pronase` + `collagenase B` + `DNase`（见 [[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]）。酶组合差异会改变**回收的亚群谱**；CCA 只在这些差异之上做**簇结构**对齐[r1]。
- **小鼠臂仅覆盖 MP 区室**：对齐的目标是**单核吞噬细胞**簇（巨噬细胞/单核/DC 侧），**不覆盖**内皮（SAEndo）与间充质（SAMes）的跨物种守恒性；由本 CCA 得出的守恒结论**不可外推**到生态位的另外两元[r1]。
- **`mSAMΦ`（mMP(2)）是损伤特异群体**：该簇是**纤维化中扩张**的，故其在稳态小鼠肝中的对应物**弱或缺失**；不要用「健康鼠没有 mMP(2)」去否证人类 SAMΦ 的存在[r1]。

## QC & Artifact Signals

- **聚合共聚 ≠ 同一细胞**：CCA 把簇放到同一空间；**共聚不构成身份同一性证明**（同类问题在 [[aizarani2019_human_liver_atlas]] 的「新鲜 vs 冻存共聚」caveat 中同构）[r1]。
- **命名别名污染**：小鼠簇标签 `mMP(2)` 与人类簇名 `SAMΦ` 属**不同命名体系**；把 `mMP(2)` 直接当作人类 `SAMΦ` 的同义词会带走簇编号语境（人类 SAMΦ 是从 `MP(4)/MP(5)` 派生，不是 `MP(2)`）[r1]。
- **hSAMΦ 的两个亚簇**：人类 SAMΦ 为 `SAMΦ(1)/SAMΦ(2)` 两簇；CCA 的共聚结果是**群级**对应，未声明亚簇级一一对应——**不要把 `sAMΦ(1)` 与某一鼠簇单配**[r1]。
- **功能层的独立验证才是关键**：`mSAMΦ` 与**静息小鼠 HSC 共培养可提高纤维状胶原**，与人类侧（SAMΦ 条件培养基 → 原代人类 HSC）方向一致。**跨物种的守恒性由这一功能层承担，CCA 只是索引**——只引 CCA 而不引共培养，会把功能结论说成纯计算产物[r1]。
- **统计检出力**：`mMP(2)` 的扩张是小鼠 CCl4 臂的差异丰度结论（模型系统，动物数有限）；跨物种的「守恒」未做物种×处理的双因素检验[r1]。

## Cross-modal Alignment

- **对齐输入（人）**：[[samphi_scar_associated_macrophage_trem2_cd9]] 所属的人类肝硬化 MP 图谱（`MP(4)/MP(5)` → `SAMΦ(1)/SAMΦ(2)`）；上下文见 [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]。
- **对齐输入（鼠）**：小鼠 CCl4 纤维化 MP 簇，其中 `mMP(2)` = `mSAMΦ`（`Cd9`⁺`Trem2`⁺`Spp1`⁺`Lgals3`⁺）。
- **对齐输出**：`hSAMΦ` ↔ `mSAMΦ` 共聚；人类 `SAMΦ` 的判别基因（`TREM2`, `CD9`, `SPP1`, `LGALS3`）在小鼠 `mMP(2)` 中**同向守恒**[r1]。
- **被排除的对齐**：KC（`TIMD4`/`MARCO` 轴）与 SAMΦ 的**轨迹互斥**在人类侧成立（无 `KC→SAMΦ`、无 `SAMΦ→KC`）；**跨物种未做对应验证**——不要用本 CCA 支持「鼠 KC 也选择性丢失」[r1]。
- **与 human-only 模态的衔接**：人类侧的身份与签名真相源在 `cell_identity` 页；本卡只承担**跨物种那一跳**的证据，不重复 marker 表。
- **与其他跨物种方法的分工**：本卡仅记录 CCA 的用法与偏置；整合型（integration）方法的通用偏置不在本文范围内。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **被守恒验证的细胞**：[[samphi_scar_associated_macrophage_trem2_cd9]]（对照小鼠 `mSAMΦ` = mMP(2)）。
- **不被本卡覆盖的生态位成员**：[[saendo1_profibrogenic_plvap_vwa1_scar]]、[[saendo2_immunomodulatory_ackr1_scar]]、[[sames_scar_associated_mesenchymal_pdgfra]]（内皮/间充质未做跨物种对齐）。
- **生态位与轴页**：[[fibrotic_niche_three_cell_scar_core]]、[[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]、[[samphi_profibrogenic_metagene_module1]]。
- **方法学上游**：[[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]（人与鼠两套消化/分选参数）。
- **上下文**：[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。