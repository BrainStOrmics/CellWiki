---
id: whole_embryo_scrna_10x_gastrulation_pijuansala
type: assay
title: Whole-Embryo scRNA-seq (10x droplet; Pijuan-Sala 2019 gastrulation atlas workflow)
modality: rna
aliases: [Mouse gastrulation 10x atlas workflow, Whole-embryo 10x droplet E6.5-E8.5, MouseGastrulation2018 platform, Pijuan-Sala 10x workflow, Ward-linkage merged SNN/Louvain gastrulation atlas]
---

# Whole-Embryo scRNA-seq (10x droplet; Pijuan-Sala 2019 atlas workflow)

> **整枚小鼠胚胎**（E6.5–E8.5）的 10x droplet scRNA-seq 采集与聚类流程：**116,312 个细胞 / >350 枚胚胎 / 9 个 6 h 时间点**，中位 **~3,436 基因/细胞**，一级注释 **37 个主要群体**[r1]。本页记录该平台的**采样结构与聚类阶梯的系统偏差**，供跨图谱复用时对照（对应 context: [[mouse_gastrulation_early_organogenesis_pijuansala]]）。

## Detection Biases

- **整胚酶解 = 组织代表性偏差**：全胚胎解离会系统性低估**大而脆弱或包埋于致密基质**的细胞（例如胚外/卵黄囊壁层结构需额外解剖才能充分采样），此偏置由作者的**分区解剖 + `FLK1+` 流式分选 + 288 个 Smart-seq2 细胞**（E8.25 的 yolk sac / allantois / embryo proper）部分校正[r1]
- **中位深度决定低丰度基因可检出性**：~3,436 基因/细胞对多数转录因子与细胞因子（如 `Csf1r`、`Itga2b`、`Cbfa2t3`）可达，但对**极低丰度配体**须依靠邻域/簇级聚合读出，单细胞层面不得以「未检出」判阴性[r1]
- **`Kdr`（FLK1）高表达 ≠ 单一身份**：`Kdr`-high 内皮簇 EC1–8 同时混合**解剖来源**（YS / allantois / embryo proper）与**状态**（EC3 最早、EC6/EC7 造血内皮）两个变异轴；288 细胞 Smart-seq2 解剖对照证明二者**部分**解释异质性[r1]
- **第一波血细胞缺经典内皮 marker**：E7.5 原始红系相关群体不表达 `Cdh5`/`Pecam1`，故**基于成熟内皮 marker 的门控会系统性漏掉第一波**；见 [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]][r1]
- **稀有群体（各 ~0.1%）**：`Mk`（巨核）与 `My`（早期髓系）在 116,312 细胞中占比极低——**簇大小不可直接读作生物学丰度**，且此类小簇的 marker 富集统计功效受限[r1]
- **时间点是混合样本，不是同批**：9 个时间点各自来自不同批胚胎；聚类前需批次校正（50 个校正 PC），但**跨时间点的簇大小比较**仍受采样差异叠加[r1]

## QC & Artifact Signals

- **Ward-linkage 合并阈值**：SNN（k=10，50 批次校正 PC）→ Louvain → **第二轮亚聚类** → **Ward-linkage 合并（距离 < 1.6）** → graph abstraction。阈值的意义是**把过度分裂的亚簇并回一级群**；因此「一级 37 群」是**合并后**的粒度，不等于 Louvain 的原始簇数[r1]
- **下采样稳定性（比例读数的稳健性判据）**：降至 **~50,000 细胞**时，细胞类型频率的**均值 SD 变化 < 10%** → 支持群体**比例**读数稳健；但该检验**不支持**簇大小的逐时间点比较[r1]
- **双细胞/共包裹不是本流程的显式修正项**：整胚解离下共包裹（尤其大细胞如巨核、胚外细胞）无法完全排除；判读稀有群体时须回看标记的组合性而非单基因[r1]
- **聚类顺序伪影**：轨迹/连通性由 graph abstraction 在**合并后**的图上计算，因此「簇 A → 簇 B」的可达性依赖合并阈值；改阈值可能改变邻接关系——**不得**把图的边读作因果谱系[r1]
- **解剖来源与状态混淆**：`Kdr`-high 簇必须结合 288 细胞解剖分选数据解释，否则会把「解剖位置不同的同一状态」误判为两个细胞类型[r1]

## Cross-modal Alignment

- **与 Smart-seq2 的跨平台验证**：E8.25 的 288 个 `FLK1+` 分选细胞（yolk sac / allantois / embryo proper）作为**全长验证层**，用于检验 10x 簇的解剖与状态解释[r1]
- **与遗传嵌合体平台的对接**：`Tal1-/-` 与 `Tal1+/+` 对照 ESC 嵌合体在 E8.5 分选后**投影到本图谱的簇定义**上（见 [[tal1_ko_chimera_cell_autonomous_block]]）；此处的「缺失」读作**细胞自主性阻断**，不是簇比例差异[r1]
- **与其它小鼠发育图谱的接口**：本图谱的 E7–E9 神经区室（[[neuroepithelial_early_embryo]]、[[early_neuroblast_nhlh]]）与尾侧 NMP（[[neuromesodermal_progenitor]]）为**同窗口独立图谱**，簇定义与平台不同 → 只可做**语义对齐**，不可做簇编号互替[r1]
- **与人胎儿肝图谱的关系**：[[popescu2019_human_fetal_liver_haematopoiesis]] 是**人 6–17 PCW** 的胎肝造血图谱；与本页（鼠 E6.5–E8.5）在「卵黄囊 → 胎肝」接力的不同段落，**物种、窗口、平台均不同**，禁止 marker 互搬[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **规模**: 116,312 细胞；>350 枚胚胎；9 时间点（E6.5 / E6.75 / E7.0 / E7.25 / E7.5 / E7.75 / E8.0 / E8.25 / E8.5）；TS9–TS12；37 个一级群体；中位 ~3,436 基因/细胞[r1]
- **定向再分析子集**: 内胚层/肠聚焦 **5,015 细胞**；造血/内皮聚焦 **15,875 细胞**；E8.25 解剖 `FLK1+` **288 细胞**（Smart-seq2）[r1]
- **数据门户**: `marionilab.cruk.cam.ac.uk/MouseGastrulation2018/`[r1]
- **公式化流程**: 批次校正 PC（50）→ SNN（k=10）→ Louvain → 亚聚类 → Ward-linkage 合并（< 1.6）→ graph abstraction[r1]
- **复用建议**: 凡引用「细胞类型频率」须标注该图谱的下采样检验（<10% SD @ 50k）；凡引用「轨迹/连通性」须标注其为 graph abstraction 在合并图上的边，非克隆谱系证据[r1]
- **Conflict status**: 单篇文献平台卡，无既有 `[rN]` 冲突，未登记 `contradictions.md`