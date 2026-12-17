---
id: mouse_gastrulation_early_organogenesis_pijuansala2019
type: context
title: Mouse Gastrulation & Early Organogenesis Atlas (Pijuan-Sala 2019)
species: Mus musculus
tissue: Whole embryo
uberon_id: UBERON:0000922
aliases: [Mouse Gastrulation Atlas, Pijuan-Sala 2019 atlas, E6.5-E8.5 embryo atlas, MouseGastrulation2018, gastrulation and early organogenesis atlas]
conditions: [gastrulation, early_organogenesis, E6.5, E6.75, E7.0, E7.25, E7.5, E7.75, E8.0, E8.25, E8.5, TS9, TS10, TS11, TS12]
---

# Mouse Gastrulation & Early Organogenesis Atlas (Pijuan-Sala 2019)

> 小鼠**原肠运动 → 早期器官发生**（E6.5–E8.5，Theiler 期 **TS9–TS12**）的胚胎全域单细胞先验池：**116,312 个 scRNA-seq 细胞**，来自 **>350 枚完整胚胎**，**9 个时间点（6 h 间隔）**，一级注释得到 **37 个主要细胞群体**，中位 **~3,436 基因/细胞**[r1]。该窗口是「胚层（epiblast → primitive streak → 三胚层）→ 器官原基」的过渡，覆盖本库成人偏置图谱所缺的发育锚点[r1]。

## Spatial Compartments

- **Epiblast / egg cylinder（胚内，E6.5–E7.5）**: 初始多能群体的来源，比例随时间**单调下降**；`Pou5f1+`/`Nanog+` 核心态在 E6.5 主导，E8.0 后退居为神经/神经中胚层方向的上游[r1]
- **Primitive streak（原条，E6.75–E8.5）**: 胚层分化枢纽——转录近邻拓扑上 **epiblast ↔ neuroectoderm ↔ primitive streak** 一侧，**primitive streak ↔ mesoderm ↔ endoderm** 另一侧；中胚层与 **definitive endoderm（DE）自 E6.75 起即出现**[r1]。早期原条/尾侧段见 [[mu_gastrulation_primitive_streak_early]]
- **Visceral endoderm / extra-embryonic（胚外壁层）**: `Ttr+` 的原始胚外内胚层构成肠内胚层的两个来源之一，并在 E8.25–E8.5 与 `Mixl1+` DE 汇合（见 [[dual_gut_endoderm_origin_ve_de_convergence]]）[r1]；对应细胞页 [[visceral_endoderm_ttr_primitive]]
- **Yolk sac / 血管区（E7.5–E8.5）**: 两波造血的空间舞台——原始红系波（~E7.5）与 **E8.25 起**由 `Kdr`-high 造血内皮发起的第二波；EC1–8 内皮簇在 **E8.25–E8.5** 最丰富[r1]。见 [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]
- **Gut tube / 肠原基（E8.25–E8.5）**: A–P 轴 7 个簇（pharyngeal / foregut / midgut / hindgut）；DPT 伪时序重建 A–P 次序；`Ttr::Cre-ROSA26-YFP` 谱系追踪显示 YFP+ 细胞**富集于 E8.5 后部（hindgut）区域**[r1]
- **Anatomical heterogeneity（E8.25 解剖取样）**: 对 E8.25 的 **yolk sac、allantois、embryo proper** 分别解剖、`FLK1(Kdr)+` 流式分选并做 **288 个 Smart-seq2 细胞**，证明 `Kdr`-high 内皮的异质性部分由**解剖来源**解释[r1]

## Cell Roster

### gastrulation (E6.5–E7.5, TS9–TS10)
- **Epiblast / founder**: epiblast（比例随 E6.5→E8.5 单调下降）[r1]
- **Primitive streak / NMP**: [[mu_gastrulation_primitive_streak_early]]；既有的 [[neuromesodermal_progenitor]]（`Cdx1+ Cdx4+` 尾侧 Hox 码，E8.25–E8.5 桥接神经与中胚层区室）与本图谱尾侧神经-脊髓方向一致[r1]
- **Endoderm founders**: [[visceral_endoderm_ttr_primitive]]（`Ttr+` VE）、[[definitive_endoderm_mixl1_primitive_streak]]（`Mixl1+` APS 来源 DE，E6.75 起可检出）[r1]
- **Mesoderm / ectoderm emergence**: 中胚层与 DE 于 **E6.75** 出现；**ectodermal lineages 与显著的胚层多样化在器官发生起点（E8.0–E8.5）**才明显[r1]

### early organogenesis (E8.0–E8.5, TS11–TS12)
- **Gut / endoderm**: [[gut_cluster_hindgut_cdx2_legacy]]（`Cdx2+`；Hindgut 1 vs Hindgut 2）、[[gut_cluster_foregut_hepatic_lung_split]]（`Nkx2-5` pharyngeal / `Pyy` foregut / foregut 1 hepatic `Hhex Sfrp5 Ttr` vs foregut 2 lung `Ripply3 Irx1` / midgut `Nepn`）[r1]
- **Blood / endothelial**: [[haemogenic_endothelium_kdr_spi1_itga2b]]（EC6/EC7，`Kdr`-high `Spi1` `Itga2b` `Cbfa2t3`）、[[yolk_sac_primitive_erythroid_wave]]、[[yolk_sac_definitive_erythroid_wave]]、[[yolk_sac_early_myeloid_emp]]（`Ptprc+ Kit+ Csf1r+ Fcgr3+`）[r1]
- **Neural / ectodermal**: [[neuroepithelial_early_embryo]] 与 [[early_neuroblast_nhlh]] 的 E7–E9 窗口与本图谱神经谱系重叠[r1]
- **Rare populations（各 ~0.1%）**: 巨核（`Mk`）与早期髓系（`My`）——`My` 为 `Ptprc/CD45+ Kit+ Csf1r+ Fcgr3(CD16/32)+` 的 EMP 样细胞[r1]

### delta / temporal dynamics
- **Declining**: epiblast 比例单调下降[r1]
- **Emergent**: mesoderm 与 DE 自 **E6.75**；ectodermal lineages 与胚层多样化在 **E8.0–E8.5**[r1]
- **Endothelium**: EC1–8 簇在 **E8.25–E8.5 最丰富**；EC3 为最早出现的内皮亚簇[r1]
- **Second-wave blood**: **E8.25 起**由 YS 造血内皮产生 EMP → 播种**胎肝**（下游接收体见 [[fetal_liver_hsc_mpp_central_node]]，祖细胞层类比 [[memp_megakaryocyte_erythroid_mast_progenitor]]）[r1]

## Annotation Pitfalls

- **两波红系的轨迹拓扑不同**：**primitive 波轨迹（Haem1–2 → BP1–2 → Ery1–4）不经过内皮簇**；只有第二波经由 EC6/EC7 造血内皮。因此「轨迹上必过内皮」的常识判据**不能**用于原始红系[r1]（见 [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]）
- **第一波缺乏经典成熟内皮 marker**：第一波血细胞/早期结构不表达 `Cdh5`/`Pecam1`；用 `Cdh5+ Pecam1+` 作内皮门控会漏掉 E7.5 的第一波群体[r1]
- **`Kdr`-high ≠ 单一内皮身份**：`Kdr`(FLK1) 高的 EC1–8 混合了**解剖来源**（YS / allantois / embryo proper）与状态（EC3 最早、EC6/EC7 造血内皮）两个变异轴，须以 288 细胞 Smart-seq2 的解剖分选结果校准[r1]
- **早期髓系 ≠ 小胶质细胞**：`My` 簇**不表达**成熟小胶质 marker `Cx3cr1`、`Adgre1`(F4/80)、`Tmem119`；不得据「胚胎脑内髓系」把 `My` 读作 [[microglia]] 前体并跨页搬运小胶质 marker[r1]
- **VE 来源的 hindgut 保留胚外记忆**：Hindgut 1 的 `Trap1a`、`Rhox5`（X 连锁基因）显著偏高，且在 ExE 内胚层/外胚层亦检出；它们是**谱系记忆**而非 hindgut 特异性 marker，不得用于判「内胚层身份」[r1]
- **gut 簇的时相关系不是分化方向**：DPT A–P 排序与「>20% TF、66% homeodomain 顺序激活」的 temporal collinearity 是**转录相似度/时序相关**，不是克隆层面的因果链（见 [[hindgut_specification_temporal_collinearity_homeodomain]]）[r1]
- **簇编号不可裸用**：本图谱使用 `EC1–8`、`Haem1–2`、`BP1–2`、`Ery1–4`、`Hindgut 1/2`、`Foregut 1/2`、`Mk`/`My` 等**内部编号**，跨论文必须写全「体系限定名」[r1]
- **比例比较的稳健性**：该图谱的下采样检验（降至 ~50,000 细胞时细胞类型频率均值 SD 变化 **<10%**）支持**群体比例**读数的稳健性；但**簇大小不可跨时间点直接比较**（采样与捕获效率随分期变化）[r1]（方法见 [[whole_embryo_scrna_10x_gastrulation_pijuansala]]）
- **遗传扰动不是本图谱的一部分**：`Tal1-/-` 嵌合体验证是**独立的下游验证平台**，其细胞投影按 WT 图谱簇定义；Tal1−/− 的「缺失与错位」需读作**细胞自主性阻断**，不能读作簇比例的生物学差异[r1]（平台见 [[tal1_ko_chimera_cell_autonomous_block]]）

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **数据门户**: `marionilab.cruk.cam.ac.uk/MouseGastrulation2018/`[r1]
- **方法学要点**: 10x droplet 全胚胎；SNN 图（k=10，50 个批次校正 PC）→ Louvain → 第二轮亚聚类 → **Ward-linkage 合并（距离 < 1.6）** → graph abstraction 做连通性/轨迹；详见 [[whole_embryo_scrna_10x_gastrulation_pijuansala]][r1]
- **定向再分析规模**: 内胚层/肠聚焦再分析 **5,015 细胞**；造血/内皮聚焦再分析 **15,875 细胞**[r1]
- **Theiler 期 ↔ 采样**: TS9–TS12 对应 Pre-Streak/Early Streak → Mid/Late-streak → Neural Plate → Headfold/Somitogenesis[r1]
- **与外源参考的接口**: 本页只提供**优先级池与群体 delta**，不含单细胞 marker 表；marker 门控一律以对应 `cell_identity` 页为准
- **Conflict status**: 本批为单篇文献入库（无既有 `[r1]..[rK]` 与本页交叉），未在 `contradictions.md` 登记新条目。但**跨页张力需注意**：本图谱的**鼠 E6.5–E8.5** 时序与 [[popescu2019_human_fetal_liver_haematopoiesis]]（人 6–17 PCW）在「卵黄囊 → 胎肝」接力上互补而非等价——物种、发育窗口与平台均不同，**不得**互作 marker 搬运[r1]
- Related: [[whole_embryo_scrna_10x_gastrulation_pijuansala]], [[tal1_ko_chimera_cell_autonomous_block]], [[dual_gut_endoderm_origin_ve_de_convergence]], [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]], [[hindgut_specification_temporal_collinearity_homeodomain]]