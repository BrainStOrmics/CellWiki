---
id: baccin2020_bone_marrow_niche_sc_lcm
type: context
title: Mouse Femur Bone Marrow Niche — Combined scRNA-seq + LCM-seq (Baccin 2020)
species: Mus musculus
tissue: Bone Marrow
uberon_id: UBERON:0002371
aliases: [Baccin 2020 BM niche, Mouse BM mesenchymal niche map, BM niche scRNA+LCM-seq, Baccin2020_bone_marrow]
conditions: [normal, steady_state]
---

# Mouse Femur Bone Marrow Niche — Combined scRNA-seq + LCM-seq (Baccin 2020)

> 小鼠股骨骨髓（**femur**, 8–12 周雌性 C57BL/6J）的**间充质定义（mesenchyme-defined）生态位**图谱：7,497 个细胞、32 个簇、中位 1,999 基因/细胞，配合物理切取的 **LCM-seq 生态位转录组**（endosteal / arteriolar / sinusoidal / non-vascular）与 **CIBERSORT 去卷积 + 免疫荧光** 做空间归属。核心贡献是把骨髓间充质拆成 **Adipo-CAR（Alpl−, 窦周）/ Osteo-CAR（Alpl+, 小动脉旁）** 两支，并给出「血管生态位 vs 非血管生态位」的**细胞因子产出不对称**[r1]。

## Spatial Compartments

四个**间充质定义**的生态位（LCM-seq 物理切取 + CIBERSORT + IF 验证）→ 详见 [[bone_marrow_niche_four_compartment_spatial_map]]：

- **Endosteal / sub-endosteal**：osteoblasts（`Bglap/Osteocalcin+ Col1a1-hi Pdpn−`）、chondrocytes（`Acan+ Sox9+`）、[[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]（`Pdpn+ Pdgfra+ Col1a1-low`，位于 osteoblast 深层）[r1]
- **Arteriolar**：[[bm_endothelial_arteriolar_sca1_ly6a]]（`Sca-1/Ly6a+ Cdh5+ Pecam1+ Pdpn− CD31+ Alpl+ Cxcl12-low`）、[[smooth_muscle_cell]]（`Tagln(SM22)+ Acta2+ Pdpn−`，tunica media，位于成纤维细胞内侧）、[[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]（tunica externa 胶原来源）、[[osteo_car_cell_arteriolar_cxcl12_alpl]]（贴附/覆盖 `Sca1+` 小动脉）[r1]
- **Sinusoidal**：[[bm_endothelial_sinusoidal_emcn]]（`Emcn+`，分布广泛，含 (sub)endosteal 区）、[[adipo_car_cell_perisinusoidal_cxcl12]]（包绕 `Emcn+` 窦壁）[r1]
- **Non-vascular**：**仅** [[osteo_car_cell_arteriolar_cxcl12_alpl]]，无血管成分；净细胞因子/生长因子产出**显著更低**（p<0.001）→ [[vascular_vs_nonvascular_niche_cytokine_output]][r1]

**间质空间层级**（IF 重建）：arteriolar EC → SMC → arteriolar fibroblast 由内向外逐层包绕（RNA-Magnet 亦复现该层序）[r1]。

## Cell Roster

### normal (8–12 wk, steady state, femur)
- **Mesenchymal / stromal**（本文核心）: [[ng2_msc_bone_marrow_pseudotime_apex]]（伪时序 apex，无单一生态位归属）、[[adipo_car_cell_perisinusoidal_cxcl12]]、[[osteo_car_cell_arteriolar_cxcl12_alpl]]、[[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]、[[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]，以及第三个未定生态位的 fibroblast 亚群 [r1]
- **Osteochondral**: osteoblasts（endosteal-only）、chondrocytes（endosteal-only，`Acan+ Sox9+`）[r1]
- **Mural**: [[smooth_muscle_cell]]（arteriolar tunica media，`Tagln+ Acta2+ Pdpn−`）；pericyte 未被单独作为生态位成分报告 [r1]
- **Endothelial**: [[bm_endothelial_arteriolar_sca1_ly6a]]、[[bm_endothelial_sinusoidal_emcn]] [r1]
- **Hematopoietic / immune**: dendritic、neutrophil、monocyte、T、NK、B（small/large pre-B）、erythroid（`CD45-low CD71+`）、eosinophil/basophil progenitor，以及 `Lin− Kit+` **HSPC 连续谱**（HSC 位于 LMPP / megakaryocyte-progenitor **交界**）→ [[hspc_continuum_broadly_distributed_no_niche_enrichment]] [r1]
- **Artefact-restricted (crushed-bone only)**: myofibroblast、Schwann cell —— **仅在压碎骨样本中出现**，不得建为稳态类型 [r1]

**群体变化 Delta（无疾病臂）**：本数据集仅稳态，无疾病/年龄对照；作者明确 **cluster 频率非定量**（不同解离条件 + 压碎样本导致成纤维细胞/stem 细胞富集被放大）[r1]。

## Annotation Pitfalls

- **未回收的细胞类型**：**osteoclast、neuron、成熟 megakaryocyte 缺失**（体积过大，液滴/酶解丢失）；不能据此判为「骨髓中不存在」[r1]。
- **`Alpl` 在 endosteum 普遍检出**，导致该区域的 **CAR score 无法归一化** —— 不能用 `Alpl` 单独做「endosteal-only」门控；`Alpl` 的可用判据是 **Adipo-CAR(Alpl−) vs Osteo-CAR(Alpl+)** 的转录组级二分 [r1]。
- **`Nes+` 不是 MSC 专有**：`Nes` 亦见于内皮与 `Tagln+` SMC，需联合 `Cspg4(Ng2)/Alpl/Cxcl12-low` 与 `Pecam1` 排除 [r1]。
- **`Cxcl12+` 双读**：两支 CAR 均 `Cxcl12+`，`Cxcl12` 单基因不可分型 [r1]。
- **压碎骨样本偏差**：crushed-only 的 myofibroblast/Schwann 与 fibroblast 丰度膨胀应作技术伪影处理 [r1]。
- **细胞数 ≠ 丰度**：本文 7,497 cells / 32 clusters 不用于定量组成比较 [r1]。

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schläfli, K., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- **Assays**: [[scrna_10x_3p]]（7,497 cells, 中位 1,999 genes/cell）、[[lcm_seq_laser_capture_microdissection_rnaseq]]（物理切取 4 个生态位）、[[cibersort_deconvolution_of_lcmseq_niches]]（以 scRNA-seq 为 reference 的空间归属）、[[rna_magnet_niche_attraction_prediction]]（吸引/目的地预测）、免疫荧光正交验证 [r1]。
- **相关 feature 页**: [[bone_marrow_niche_four_compartment_spatial_map]]、[[car_cells_professional_cytokine_producers]]、[[vascular_vs_nonvascular_niche_cytokine_output]]、[[hspc_continuum_broadly_distributed_no_niche_enrichment]]、[[osteoblast_sensed_signals_from_endosteal_fibroblasts]] [r1]。
- **物种/组织粒度**: 仅 **femur**（未取 tibia/sternum）；仅 C57BL/6J 雌性 8–12 周，无老年/照射/移植模型 [r1]。
- **未做**：跨数据集整合、谱系追踪（`LepR-Cre` 仅用于转录组相似性比较）、蛋白层定量验证 CIBERSORT 比例 [r1]。