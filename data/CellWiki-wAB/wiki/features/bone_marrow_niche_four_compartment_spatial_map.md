---
id: bone_marrow_niche_four_compartment_spatial_map
type: feature
feature_kind: spatial_niche
title: Bone Marrow Four-Niche Spatial Map (Endosteal / Arteriolar / Sinusoidal / Non-Vascular)
aliases: [BM four-niche map, Four BM niches, Endosteal-arteriolar-sinusoidal-nonvascular, Mesenchyme-defined BM niches]
modalities: [rna, spatial, protein]
key_cells: [osteo_car_cell_arteriolar_cxcl12_alpl, adipo_car_cell_perisinusoidal_cxcl12, endosteal_fibroblast_pdpn_pdgfra_col1a1_low, arteriolar_fibroblast_pdpn_pdgfra_tunica_externa, bm_endothelial_arteriolar_sca1_ly6a, bm_endothelial_sinusoidal_emcn]
---

# Bone Marrow Four-Niche Spatial Map (Endosteal / Arteriolar / Sinusoidal / Non-Vascular)

> 小鼠股骨骨髓的**间充质定义（mesenchyme-defined）四分区**：以 **LCM-seq 物理切取的生态位转录组** 为锚、**CIBERSORT 去卷积**把 scRNA-seq 定义的群体落位、并用**免疫荧光**做正交验证。关键结论：**"非血管"生态位里只有 Osteo-CAR，且其净细胞因子产出显著低于血管生态位（p<0.001）**[r1]。

## Composition / Mapping

| 生态位 | 组成（由 LCM-seq + CIBERSORT + IF 判定） |
|---|---|
| **Endosteal / sub-endosteal** | osteoblasts（`Bglap+ Col1a1-hi Pdpn−`）、chondrocytes（`Acan+ Sox9+`）、[[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]（`Pdpn+ Pdgfra+ Col1a1-low`，骨面侧、位于 osteoblast 深层）[r1] |
| **Arteriolar** | [[bm_endothelial_arteriolar_sca1_ly6a]]（`Sca1/Ly6a+ Cdh5+ Pecam1+ Pdpn− CD31+ Alpl+ Cxcl12-low`）、[[smooth_muscle_cell]]（`Tagln+ Acta2+ Pdpn−`，tunica media）、[[arteriolar_fibroblast_pdpn_pdgfra_tunica_externa]]、[[osteo_car_cell_arteriolar_cxcl12_alpl]] [r1] |
| **Sinusoidal** | [[bm_endothelial_sinusoidal_emcn]]（`Emcn+`）、[[adipo_car_cell_perisinusoidal_cxcl12]]（`Cxcl12+ Alpl− Lepr-hi`，包绕窦壁）[r1] |
| **Non-vascular** | **仅** [[osteo_car_cell_arteriolar_cxcl12_alpl]]；无内皮/壁细胞成分；净细胞因子+生长因子产出**显著更低**（p<0.001）[r1] |

**层序（由内向外）**：arteriolar EC → SMC（tunica media）→ arteriolar fibroblast（tunica externa）→ Osteo-CAR（贴附/覆盖 `Sca1+` 小动脉）[r1]。

## Cross-modal Behavior

- **LCM-seq**（物理切取）：给出四个生态位各自的**整体转录组**（endosteal, arteriolar, sinusoidal, non-vascular），是空间归属的唯一物理锚 → [[lcm_seq_laser_capture_microdissection_rnaseq]] [r1]
- **CIBERSORT**（以 scRNA-seq 为 reference 去卷积 LCM-seq）：把 32 个 scRNA 簇映射为生态位的**相对贡献** → [[cibersort_deconvolution_of_lcmseq_niches]] [r1]
- **RNA-Magnet**（独立预测路径）：由 curated 黏附受体–配体 + 配体–受体对评分预测细胞**趋化目的地**；**复现** CIBERSORT 的生态位归属（Adipo-CAR→sinusoidal、Osteo-CAR→arteriolar；SMC→arterial EC；fibroblast→SMC）→ [[rna_magnet_niche_attraction_prediction]] [r1]
- **免疫荧光**：验证层序（EC/SMC/fibroblast 三层包绕）与 `Emcn+` 窦壁分布（含 (sub)endosteal 窦）[r1]
- **HSPC 空间分布**：`Lin− Kit+` 连续谱**跨四个生态位广泛分布，无生态位富集**；HSC 位于 LMPP / megakaryocyte-progenitor 交界 → [[hspc_continuum_broadly_distributed_no_niche_enrichment]] [r1]

## Specificity & Pitfalls

- **生态位归属 ≠ 细胞类型**：同一类型可跨生态位（[[osteo_car_cell_arteriolar_cxcl12_alpl]] 同时见于 arteriolar 与 non-vascular）；[[ng2_msc_bone_marrow_pseudotime_apex]] **无单一生态位归属** [r1]。
- **`Alpl` 不可用作 endosteal 门控**：Alpl 在 endosteum 普遍检出，导致该处 CAR score 无法归一化 [r1]。
- **未被采样的细胞**：osteoclast、neuron、成熟 megakaryocyte 缺失（体积），因此**这些细胞不参与本四分区图** [r1]。
- **crushed-only 成分**：myofibroblast / Schwann cell 仅在压碎骨样本出现，不属于任何稳态生态位 [r1]。
- **频率非定量**：生态位内细胞比例来自 CIBERSORT 相对估读 + 混合解离协议，**不可跨生态位作绝对丰度比较** [r1]。
- **"Non-vascular" 的语义**：指切取区域内**无血管结构**，不等于"无细胞"——其内仍有 Osteo-CAR [r1]。

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schläfli, K., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- 上下文页：[[baccin2020_bone_marrow_niche_sc_lcm]]。
- 相关 feature：[[vascular_vs_nonvascular_niche_cytokine_output]]（血管 vs 非血管产出不对称）、[[car_cells_professional_cytokine_producers]]、[[osteoblast_sensed_signals_from_endosteal_fibroblasts]] [r1]。
- 仅 **femur**、8–12 周 C57BL/6J 雌性；无疾病/年龄臂 [r1]。