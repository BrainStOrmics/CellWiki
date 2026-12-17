---
id: seqfish_sequential_fish_hydrogel_organogenesis
type: assay
title: seqFISH — Sequential Hybridization Single-Cell FISH with Hydrogel Embedding and Oligo-Antibody Cadherin Segmentation
modality: spatial
aliases: [seqFISH, seqFISH+ mouse embryo, Sequential FISH with hydrogel embedding, 16-round barcoded seqFISH, 387-gene seqFISH panel, seqFISH organogenesis panel]
---

# seqFISH (Sequential Hybridization FISH, Hydrogel-Embedded Organogenesis Protocol)

> 在 **E8.5–E8.75 小鼠胚胎矢状切片**上做**多轮顺序杂交的单分子 FISH**：**16 轮条形码杂交（351 基因）+ 36 个非条形码顺序 smFISH 基因 = 387 基因面板**，每基因 **17–48 条探针**；经组织透明化 + 丙烯酰胺（acrydite）水凝胶包埋固定，用**寡核苷酸偶联抗体（pan-cadherin / N-cadherin / E-cadherin / β-catenin）**做细胞边界染色后以 **Ilastik** 分割[r1]。本页记录该平台的**检出偏置、QC 逻辑与跨模态对齐口径**（对应 context: [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]）。

## Detection Biases

- **面板是「低–中表达 marker」的选择性抽样，不是全转录组**：387 基因由 **E8.5 小鼠原肠胚图谱（[[mouse_gastrulation_early_organogenesis_pijuansala2019]]）**中挑选，挑选准则同时要求 ① 足以恢复细胞身份、② **转录本密度低于单分子分辨极限**（拥挤的 mRNA 会造成光学重叠）[r1]。因此**面板外基因一律未测量**，不可读作阴性；面板内基因也**不得**与 scRNA-seq 的检出率直接比较（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）。
- **单细胞产额固定在一个窄区间**：57,536 细胞中每细胞 **196 ± 19.3 个转录本 / 93.2 ± 6.6 个基因**（≈ 387 基因面板的 **26.6%**）[r1]。该产额在全胚范围内**无胚层检测偏置**（见 [[organogenesis_spatial_germ_layer_unbiased_gene_detection]]），但**低丰度 TF 仍会 dropout**，单基因阴性不可独立作为身份排除。
- **探针数不均（17–48 探针/基因）**：探针数差异使各基因的**检测灵敏度不等**；跨基因的绝对计数比较须谨慎，`core_signature` 的 `hi:` 极性宜基于簇级相对比较[r1]。
- **条形码轮次 vs 顺序 smFISH 两种读出**：351 基因走 **16 轮条形码杂交**（每轮多基因并行），36 基因走**非条形码顺序 smFISH**（逐基因成像）。两类基因的**光学拥挤与曝光/循环次数不同**，其检出率不可直接互比[r1]。
- **3′ 端检测的固有偏差**：seqFISH 读的是 mRNA 上的探针结合位点，**不分辨剪接异构体**；同一位点交错基因（如 `Xist` 类性特异/重复序列）需单独处理[r1]。
- **组织深度与透明化**：胚胎切片同时含**视黄酸致密腔壁/心脏/神经管**等不同折射率区域，透明化不完全处信号衰减 → 「某解剖域整体低信号」须先排除透明化/曝光伪影，再读作生物学阴性[r1]。

## QC & Artifact Signals

- **双探针 `Eef2` 共定位校验 RNA 完整性**：以**两组独立 `Eef2` 探针**在同一细胞内的共定位率评估 RNA 保留程度与成像配准；透明化/水凝胶包埋后 RNA 降解会表现为双探针不共定位[r1]。
- **末轮回做第 1 轮**：测序/成像流程结束时**重复第 1 个杂交轮次**，用于检测 RNA 损失、探针洗脱不足与图像配准漂移；两轮的信号一致性即该批次的稳定性读数[r1]。
- **细胞分割依赖寡核苷酸抗体 + Ilastik**：cadherin/β-catenin 抗体给出细胞膜/黏附连接边界，**三级 acrydite 探针**将其共价接入水凝胶；随后 **Ilastik** 做像素级（膜信号）→ 对象级（细胞）分类[r1]。胚胎组织**细胞边界不清（无成熟上皮、间充质 ECM 弥散）**，分割误差最大处正是 **mixed mesenchymal mesoderm**（见 [[mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal]]）——该处细胞弥散、边界弱，转录本被误指派会人为制造「共表达」。
- **分割溢出可伪造共表达**：邻细胞 mRNA 落入同一分割掩模会造出假 `+` 极性；判断空间上紧邻的异种群体（如肺/食管内胚层与其相邻的脏壁中胚层，见 [[gut_tube_lung_vs_esophageal_dorsoventral_fate_split_early]]）时必须回到成像层的边界证据。
- **切片几何伪影**：矢状切片近似中线但**左右平面可变**；**胚胎 2 尾端倾斜**导致中胚层/尾部群体被系统性抽掉（详见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）。三枚胚胎**不是同批解剖**，跨胚胎簇大小比较须带该偏差。
- **假阳性解码**：条形码轮的错配/串码以阴性对照与重复轮的一致性界定；面板内**被标为 poorly imputed 的 9 个基因**（低/稀有或重复间可变）在空间层面亦不可靠[r1]。

## Cross-modal Alignment

- **细胞类型映射 = 与本库所依 scRNA 图谱的 MNN 校正**：seqFISH 细胞经**批次感知降维 + MNN 校正**投影到 E8.5 原肠胚图谱（Pijuan-Sala 2019），再用**解剖与联合聚类**人工精修；方法与陷阱见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]][r1]。
- **RNA 面板 → 全转录组的「10,000-plex」插补是跨平台推断**：不是测量值，必须显式标注来源与性能（中位归一化得分 **0.73**，IQR 0.32–1.09；9 个基因插补差；性特异 `Xist` 被排除）[r1]。
- **正交原位验证**：插补预测以**36 个基因的独立 smFISH** 与 **HCR 整胚原位**（E8.75，N = 2 枚胚胎，split-initiator **V3.0** 探针，60 pmol hairpin / 0.5 ml，12–14 h 室温）验证；HCR 与 seqFISH **不是同一平台**，探针体系与成像层均不同，只做**空间模式一致性**比对[r1]。
- **与 padlock-ISS 家族（[[xenium_spatial]] / [[hybiss_in_situ_sequencing]]）**：seqFISH 用**顺序杂交 + 探针洗脱**、ISS 用**滚环扩增信号**；两者都属靶向面板，但**面板规模/分割策略不同**，敏感性结论不可互搬。
- **与 Stereo-seq（[[mosta_mouse_organogenesis_stereoseq_chen2022]]）**：MOSTA 为**无偏全转录组 bin50 空间域**、seqFISH 为**单细胞级靶向面板**；时相也不重叠（MOSTA 自 E9.5 起），二者互补而非等价。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **规模**: 3 枚胚胎（8–12 somite stage，E8.5–E8.75）矢状切片；**57,536 细胞 / 11,004,298 个 mRNA 分子**；387 基因（351 条形码 + 36 顺序）；17–48 探针/基因[r1]
- **每细胞产额**: 196 ± 19.3 转录本、93.2 ± 6.6 基因（≈ 面板的 26.6%）[r1]
- **平台复用建议**: 引用本图谱的 `+gene` 极性时须写明「**seqFISH 靶向面板、单细胞级**」；引用面板外基因时须写明「**未经测量，来自 MNN 邻近插补**」[r1]
- **配套页**: [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]（映射/插补）、[[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]（插补性能）、[[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]（切片几何）、[[organogenesis_spatial_germ_layer_unbiased_gene_detection]]（无胚层偏置）
- **Conflict status**: 单篇文献平台卡，无既有 `[rN]` 冲突，未登记 `contradictions.md`