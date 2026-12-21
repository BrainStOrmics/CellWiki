---
id: bone_marrow_5fu_stress_niche_response_program
type: feature
feature_kind: program
title: Bone Marrow 5-FU Acute Stress Response Program (Ang/Il7/Bmp4/Wnt5a up; Dll4/Dll1/Sele/Wnt4 down; cycling 0.7%→5.4%; P5 emergence)
aliases: [5-FU niche stress program, Chemoablation BM niche response, 5-FU BM microenvironment reprogramming, Acute 5-FU vascular-perivascular response]
modalities: [rna]
key_cells: [bm_endothelial_arteriolar_sca1_ly6a, bm_endothelial_sinusoidal_emcn, adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl, osteolineage_bone_marrow_three_state_o1_o2_o3]
---

# Bone Marrow 5-FU Acute Stress Response Program

> 单次 **5-FU 150 mg/kg i.p.、day 5** 的骨髓化疗消融后，血管/血管周围生态位出现**分区室、方向相反的协调重编程**：血管内皮 `Ang↑` 但 `Dll4/Dll1/Sele↓`；血管周围（LepR⁺ MSPC）`Il7/Bmp4↑` 但 `Wnt4↓`；成骨谱系 `Wnt5a↑`。同时骨髓细胞总量、LSK、血管与血管周围群体显著减少，`Mki67⁺` 周期簇由 **~0.7% 升至 5.4%**，并出现新的 adipogenic-primed **P5** LepR⁺ 态[r1]。

## Composition / Mapping

| 区室（来源细胞） | 上调 | 下调 | 读法 |
|---|---|---|---|
| **血管内皮**（[[bm_endothelial_arteriolar_sca1_ly6a]] / [[bm_endothelial_sinusoidal_emcn]]） | `Ang` | `Dll4`, `Dll1`, `Sele` | 血管 Notch 配体与黏附分子**同时撤下**；`Dll4↓` 与髓系偏向直接相关 → [[endothelial_dll4_notch_hspc_myeloid_bias_axis]] [r1] |
| **血管周围 LepR⁺ MSPC**（[[adipo_car_cell_perisinusoidal_cxcl12]]） | `Il7`, `Bmp4` | `Wnt4` | 促淋巴维持 + 促骨信号上抬，同时撤下 Wnt 生存/静息信号[r1] |
| **成骨谱系**（[[osteolineage_bone_marrow_three_state_o1_o2_o3]]） | `Wnt5a` | — | 非经典 Wnt 上调；谱系整体**收缩**[r1] |

**细胞层级 Delta**：
- **总量崩塌**：BM cellularity ↓、LSK ↓、血管与血管周围群体 ↓[r1]
- **增殖反弹**：`Mki67⁺` 周期簇 **~0.7% → 5.4%**（约 8 倍）[r1]
- **构成重排**：LepR⁺ 区室 **P2（`Lpl-hi` adipogenic）扩张 + 成骨谱系收缩 + 新态 P5（n=161）出现** → [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]] [r1]

## Cross-modal Behavior

- **RNA**（`10x scRNA-seq`，Cre-tdTomato 谱系分选）：主读出；`MAST` 差异表达在（处理 × 区室）上分别计算[r1]。
- **独立重复的实验相关性**：replicate scRNA-seq 中 **血管区室 r=0.63、LepR⁺ 区室 r=0.88** —— 血管侧的重复一致性明显更低，凡引用血管侧基因的幅度须打折[r1]。
- **功能层（旁证）**：`VEc-Dll4^i3COIN` 删除内皮 `Dll4` 可**部分复现** 5-FU 的髓系偏向表型（↓CLP、↑GMP gate、↑`Gr1⁺CD11b⁺`），说明 5-FU 的 `Dll4↓` 分支具有因果地位，而不是纯相关[r1]。
- **流式**：BM cellularity、LSK 计数下降与 scRNA 的细胞比例下降方向一致[r1]。

## Specificity & Pitfalls

- **单时间点**：只有 **day 5**。无法区分「急性应激瞬态」与「再生中间态」，也不能给出 `Ang`/`Bmp4` 的峰值与回落曲线[r1]。
- **5-FU 的骨髓消融**会把**造血细胞整体去除**（LSK ↓）：所以毛细血管/血管周围转录本的部分变化可能来自**邻近细胞消失后的组成改变**（cell-intrinsic vs composition 效应未分离）[r1]。
- **下调 ≠ 表达被抑制**：`Dll4/Dll1/Sele` 的"down"是在 CD45⁻/tdT⁺ 分选袋的区内比较，残存内皮数量锐减时的均值下降必须区分「每细胞表达下降」与「阳性细胞比例下降」[r1]。
- **`Ang`（Angiogenin/Ang1 类）命名歧义**：本页 `Ang` 指数据集中的血管侧上调转录本，不要与 `Angpt` 家族（血管周围/成骨簇报告了 `Angptl2`）混读[r1]。
- **不可当通用化疗结论**：单一药物（5-FU，150 mg/kg，i.p.）、单一品系、单一性别；向门形、阿霉素、照射模型外推需要独立证据[r1]。
- **与稳态配体经济学并读**：稳态下血管周围细胞才是 `Cxcl12/Kitl/Il7` 的主要来源；5-FU 后 `Il7↑` 的**绝对值**仍远低于稳态水平的情形也可能发生（比例与绝对量须分开记账）[r1]。

## References

- [r1] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **上下文页**: [[tikhonova2019_bone_marrow_microenvironment_scrna]]（5-FU 臂 **7,752 细胞**，稳态臂 9,622）[r1]。
- **相关 feature**: [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]]（P5 出现与 P2 扩张）、[[endothelial_dll4_notch_hspc_myeloid_bias_axis]]（`Dll4↓` 的因果臂）、[[bone_marrow_niche_four_compartment_spatial_map]]（区室归属）[r1]。
- **分析方法**: Seurat **CCA** 批次校正（稳态 + 5-FU 合并），**MAST** 做差异表达；`Mki67⁺` 周期簇百分比为处理前后同分选袋的簇占比比较[r1]。