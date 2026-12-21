---
id: cellphonedb_ligand_receptor_interaction
type: assay
title: CellPhoneDB — Curated Multimeric Ligand–Receptor Interaction Inference with Empirical Permutation Testing
modality: rna
aliases: [CellPhoneDB, CellPhoneDB v1, cellphonedb, ligand-receptor permutation inference, LR interaction inference]
---

# CellPhoneDB — Curated Multimeric Ligand–Receptor Interaction Inference

> 基于**人工策展的配体–受体数据库**＋**细胞类型标签置换（label shuffling）**的细胞–细胞通讯推断框架。与仅取「配体 A × 受体 B」逐一比值的朴素打分不同，它显式编码**多聚体亚基结构**（分泌型与胞膜复合物的异二聚体/异三聚体），仅当**同源亚基在同一细胞类型受限表达**时，才给出细胞类型特异的显著性[r1]。

## Detection Biases

- **必须先把细胞聚成「细胞类型」，再算显著**：显著性来自**在打乱细胞类型标签的零分布上做置换**。类内细胞数少（稀有群）时零分布窄、假阳性风险上升；类内细胞数过多则统计功效虚高。**簇粒度决定结论粒度**[r1]。
- **多聚体亚基的「共同表达」判定**：复合物（如 `IL10RA`/`IL10RB`、`CSF1R` 单体 vs 异聚体）需要所有亚基在同一细胞类型**同时**满足表达阈值，故任一亚基 dropout 会整体压低该复合物得分 → 对 [[scrna_10x_3p]] 这类零膨胀数据有系统性**假阴性**偏向[r1]。
- **阈值敏感**：`counts` 的 per-cell-type 表达阈值、`means` 的比较方式（均值比/对数）都会改变显著条目；**报告必须带上所用数据库版本、阈值与置换次数**[r1]。
- **表达层推断 ≠ 空间邻近**：CellPhoneDB 不含空间坐标，无法区分**旁分泌**与**极近距离/接触依赖**（contact-dependent）交互。要断言「物理接触」，须另有原位证据（见下方 Cross-modal）[r1]。
- **分泌型配体的距离不可知**：`CSF1`、`TGFB1`、`IL10` 等可扩散配体的「来源细胞」与「受体细胞」在空间上可以相隔数层；把推断的交互点读成「相邻细胞对」是常见越权解释[r1]。
- **单细胞分辨率 vs 群体足迹**：结果以「细胞类型对」为单位输出，簇内**若为异质（复合簇）**，则「该类型是来源」很可能只由簇内一亚群支撑。跨文注释时须确认所用簇是否为**单一亚群**（如本图谱的 dNK1/dNK2/dNK3、dS1/dS2/dS3、PV1/PV2 均为细分簇，而非单一 dNK 或单一基质簇）[r1]。

## QC & Artifact Signals

- **背景/ambient 污染抬升假阳性**：高表达分泌基因（`IGKC`、`ALB`、`HB*`）在大液滴中渗漏（见 [[ambient_rna_contamination]]）会使其在多种细胞类型中「受限表达」判定失效，从而产生跨全类型的假显著。
- **相似簇造成「互惠」假象**：同一谱系内高度相似的簇（如 dNK1 vs dNK2 若未细分）会被判为相互通讯，实为同一群体的分裂产物。
- **双细胞（multiplet）**：异型双细胞（见 [[doublet_heterotypic_artifacts]]）可人为制造「配体+受体同细胞」的共表达，触发自分泌样假条目。
- **阳性对照建议**：报告前应核对文献已知的**正对照**（如 EVT `HLA-C`↔dNK `KIR2DL1`、`HLA-G`↔`LILRB1`、`HLA-E`↔`KLRC1/2/3`）是否进入显著条目；正对照不显著通常提示阈值或簇粒度设置有误（见 [[evt_hlag_hla_nonclassical_immune_evasion_profile]]）[r1]。

## Cross-modal Alignment

- **计算预测必须正交验证**：CellPhoneDB 的条目是**统计学预测**，不是结合证据。本图谱采用三条正交线：① **IHC**（如 EVT `PD-L1`/`CD274` 在 decidua basalis 原位阳性）；② **多重 smFISH（连续切片）**（判定来源细胞与受体细胞的原位归属）；③ **流式（6 例蜕膜）**（如 `CD49a` 与 `CD39`/`ITGB2`/`CD103`/`KIR2DL1` 共染）[r1]。
- **「细胞类型对」可升级为「形态学接触」的唯一途径是原位成像**：本图谱以 smFISH/IHC 报告 `KIR2DL1+` dNK1 与 `HLA-G+` EVT 在组织内**物理接触** —— 这是从 CellPhoneDB 预测 + 原位成像两层的联合结论，缺一不可[r1]。
- **与 KIR 基因组学的对齐**：KIR–HLA 这一组由本平台推断的交互**不能**只靠 3′ droplet 数据支撑：KIR 位点同源且多态，须用全长 Smart-seq2 ＋ **KIRid**（供体特异等位参考）映射后再进 CellPhoneDB[r1]。
- **跨平台可搬运性有限**：用 [[scrna_10x_3p]] 谱推出的条目在以质谱/CTA 平台（[[cite_seq]] 等）定量时，可能因检测灵敏度不同而失去显著性；反过来，[[snrna_seq]] 中 `HLA-G` 等胞浆丰富的免疫逃逸分子检出偏低，可引起 EVT 与 dNK 交互的系统性漏检[r1]。
- **分泌–受体轴的 ectoenzyme 旁路**：如 [[dnk_cd39_cd73_adenosine_atp_axis]] 的 `ATP→adenosine→ADORA3` 链路是**两级酶促代谢轴**（`ENTPD1` 在 dNK1、`NT5E` 在腺体上皮与 EVT），中间代谢物本身不是转录本，CellPhoneDB **无法**直接编码这种跨三方的代谢传递；此类轴须以**受体端**（`ADORA3` on macrophage）作代理并注明局限[r1]。

## References

- [r1] Vento-Tormo, R., Efremova, M., Botting, R. A., Turco, M. Y., Vento-Tormo, M., Meyer, K. B., ... & Teichmann, S. A. (2018). Single-cell reconstruction of the early maternal–fetal interface in humans. Nature, 563(7731), 347-353. 10.1038/s41586-018-0698-6 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **在本图谱中的语境**：CellPhoneDB 用于构建母–胎界面的配体–受体交互网络；关键输出包括 `CSF1`(dNK1)→`CSF1R`(EVT/macrophage)、`XCL1`(dNK2/dNK3)→`XCR1`(EVT 与 cDC1)、`CCL5`(dNK3)→`CCR1`(EVT)、`TIGIT`→`PVR`、`KLRB1`→`CLEC2D`、`LGALS9`→`HAVCR2(TIM3)`、`PD-L1`→`PD-1`、`HLA-C→KIR2DL1/2DL3`、`HLA-G→LILRB1`、`HLA-E→KLRC1/2/3`[r1]。
- **数据库设计要点**：条目为**复合物单元**（多亚基共同表达才计）＋显式的**异聚体配对关系**；这是与「逐基因乘积」类方法的核心区别[r1]。
- **报告规范建议**：引用本平台结果时须写明 ① 数据库版本、② 表达阈值、③ 置换次数、（若适用）④ 上游簇粒度与 ⑤ 正交验证方式。**禁止**把显著条目直接写作「某细胞激活某细胞」。
- **术语**：本库以 `cellphonedb_ligand_receptor_interaction` 作为该类**计算推断平台**的规范 `assay` 页 id；若后续纳入其他 LR 推断框架（如 NicheNet、CellChat），应按平台各自建页而非并入本页。