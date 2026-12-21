---
id: regional_glial_identity_retention_human_fetal
type: feature
feature_kind: spatial_niche
title: Regional Identity Retention Across Macroglial / Neuronal Lineages (region-matched neurons, astrocytes, oligodendrocytes)
aliases: [regional identity retention, region-matched glia, positional memory retention, rostrocaudal glial identity]
modalities: [rna, spatial]
key_cells: [radial_glia_neurogenic, pre_astrocyte_human_fetal, opc_regional_patterning_human_fetal, immature_neuron_migrating_human_fetal]
---

# Regional Identity Retention Across Macroglial / Neuronal Lineages

> 人类妊娠后 5–14 周（p.c.w.）脑内，**三大 macroglial/neuronal 谱系均从区域化 radial glia 出发，经中间态保留区域身份**，最终得到与脑区匹配的**神经元、星形胶质细胞与少突胶质细胞**；而 **immune、vascular、mesenchymal 群体缺乏区域特异性**（因其非神经管起源）[r1]。

## Composition / Mapping

- **核心命题**：region-specific RG → 中间态（**保留区域身份**）→ region-matched neurons / astrocytes / oligodendrocytes[r1]。
- **OPC 的区域轴（最完整的标记证据）**：`PRRX1`/`FOXG1`（前脑）、`EN1`（中脑–后脑边界）、`AGMO`（中脑）、`HOXD3`/`ZNF703`（后脑）[r1]。
- **区域身份**在**进入 post-mitotic 状态之前**即已建立——**cycling OPC 簇仍保留前脑/后脑身份**[r1]。
- **Glioblast 异质性**：由**区域**（而非时间）主导，44 个纯 glioblast 簇[r1]。
- **Pre-astrocyte 保留区域身份**：[[pre_astrocyte_human_fetal]]（`AQP4+ GJA1+`）见于间脑/中脑/后脑[r1]。
- **反例（无区域特异性）**：immune（microglia/macrophage）、vascular（endothelial、pericyte）、mesenchymal 群体**不携带区域程序**[r1]。
- **癌生物学推论（假设）**：儿童高级别胶质瘤的**位点特异性**突变（`H3.1 K27M` → 丘脑/脑桥；`H3.3 G34V/R` → 皮质/纹状体）可能对应到**区域特异的胶质程序**[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：区域身份以同源框/区域 TF（`FOXG1`、`EN1`、`HOXD3`、`PRRX1`）+ 区域差异基因体现[r1]。
- **Spatial (`EEL FISH` / Visium)**：矢状切片上的解剖域与簇身份对应，把「转录组相似」变为「解剖位置一致」（见 [[eel_fish_spatial]]）[r1]。
- **Prosomeric 参照**：以 5 p.c.w. 的 prosomeric 图谱作为分区坐标，区域身份判定按 prosomere 归属而非仅按「前/中/后脑」粗分[r1]。
- **跨物种保守性（OPC）**：人–鼠 DEG 共享 67/211（**32%**），共享基因含 `PDGFRA`、`ENPP6`、`MAG`、`BMP4`；人特异 `RIT2`（OPC）、`BMPER`（COP），鼠特异 `Cdo1`、`Cbln2`[r1]。

## Specificity & Pitfalls

- **区域 ≠ 细胞类型**：区域 TF（如 `FOXG1` 亦在端脑 GABAergic 谱系中广泛表达、`PRRX1` 亦见于间充质）**不是**身份门控；本页只主张「身份保留」，不得据此拆出新的 `cell_type`。任何 `Hox`/`FOXG1`/`EN1` 阳性只能作**位置读取**，不得作谱系证据[r1]。
- **`PRRX1` 的功能缠绕**：`PRRX1` 被与**静息化/减弱的增殖-迁移**联系起来，与本页的「位置记忆」语义不同；同一基因不可同时作为「前脑身份」与「功能状态」的单一判据[r1]。
- **细胞周期强弱干扰**：cycling OPC 保留区域身份 → 在按细胞周期分层前，区域差异可能被周期基因掩盖；比较须**在同一 cell-cycle bin 内**进行[r1]。
- **误解剖污染**：粗放解剖跨边界时，区域身份会被**环境污染**伪造——须结合 dissection-provenance 分类器（见 [[braun2023_first_trimester_human_brain_atlas]]）[r1]。
- **非神经管群体的「无特异性」不等于阴性结果**：immune/vascular/mesenchymal 缺区域特征由**来源不同**（非神经管）解释，不得当作检出失败或 dropout[r1]。
- **H3 突变推论是假设**：位点特异性突变与区域胶质程序的对应关系**未经实验验证**，不得写入任何 `cell_identity` 的 core_signature 论证[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页为 **spatial_niche 级** feature：它描述的是「区域身份在谱系中的传递」这一生态位逻辑，而不是某个具体基因集[r1]。
- 与 [[radial_glia_to_glioblast_switch_timing_cascade]] 互为对照：**时间**解释切换时刻，**区域**解释异质性主导轴[r1]。
- 与 [[opc_regional_patterning_human_fetal]] 为身份页 ↔ 程序页的关系。