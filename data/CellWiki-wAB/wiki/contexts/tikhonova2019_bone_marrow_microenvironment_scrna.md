---
id: tikhonova2019_bone_marrow_microenvironment_scrna
type: context
title: Mouse Bone Marrow Vascular/Perivascular Niche Atlas — Cre-tdTomato Lineage-Sorted scRNA-seq (Tikhonova 2019; VEcad-Cre/Lepr-Cre/Col2.3-Cre; 17,374 cells, steady-state vs 5-FU)
species: Mus musculus
tissue: Bone Marrow
uberon_id: UBERON:0002371
aliases: [Tikhonova 2019 BM niche, BM microenvironment scRNA-seq, VEcad/Lepr/Col2.3-Cre tdTomato BM atlas, Tikhonova2019_bone_marrow]
conditions: [steady_state, 5_fu_chemoablation]
---

# Mouse Bone Marrow Vascular/Perivascular Niche Atlas — Cre-tdTomato Lineage-Sorted scRNA-seq (Tikhonova 2019)

> 小鼠骨髓**血管/血管周围生态位**的单细胞图谱：以三株 Cre 驱动系（`VEcad-Cre` = 血管内皮、`Lepr-Cre` = 血管周围 MSPC、`Col2.3-Cre` = 成骨谱系）分别交 `Rosa26-LSL-tdTomato`，FACS 富集 **CD45⁻ Ter119⁻ tdTomato⁺** 细胞后做 10x scRNA-seq，共 **17,374 细胞**（稳态 **9,622**；5-FU 处理后 **7,752**）。两大产出：① **稳态 11 个生态位簇**（V1/V2 内皮、P1–P4 LepR⁺ 血管周围、O1–O3 成骨谱系 + 一个 `Mki67⁺` 周期簇）；② **5-FU 急性应激下的生态位重编程**（血管 `Ang↑ / Dll4·Dll1·Sele↓`、血管周围 `Il7·Bmp4↑ / Wnt4↓`、成骨 `Wnt5a↑`，并出现**新的 adipogenic-primed P5 态**）[r1]。

## Spatial Compartments

本图谱是**谱系分选而非形态切片**，生态位由「Cre 驱动系 × 簇身份」界定，可映射到 [[bone_marrow_niche_four_compartment_spatial_map]] 的四分区：

- **Arteriolar（V1）**：`Ly6a(Sca-1)-hi` 动脉内皮 [[bm_endothelial_arteriolar_sca1_ly6a]]（`Icam2`、`Podxl`、`Cxcl12`、`Kitl`；流式 `Sca1⁺ CD34⁺ Ly6C⁺`）[r1]
- **Sinusoidal（V2）**：`Stab2-hi` 窦状内皮 [[bm_endothelial_sinusoidal_emcn]]（`Flt4`、`Icam1`），与著名的 `Emcn⁺` 窦状内皮一致[r1]
- **Peri-sinusoidal / arteriolar 血管周围**：LepR⁺ MSPC 的两极 —— 脂肪向 [[adipo_car_cell_perisinusoidal_cxcl12]]（P1 `Mgp-hi`、P2 `Lpl-hi`）与 骨向 [[osteo_car_cell_arteriolar_cxcl12_alpl]]（P3 `Wif1-hi`、P4 `Spp1-hi Ibsp-hi`），沿 **LepR⁺ MSC 伪时序连续谱**相连 → [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]][r1]
- **Endosteal / bone surface**：Col2.3⁺ 成骨谱系三态 O1/O2/O3 → [[osteolineage_bone_marrow_three_state_o1_o2_o3]]；P3/P4 为 `CD200/CD63` 阳性的**骨小梁定位**群[r1]

**层序要点**：动脉内皮与窦状内皮给出两台「血管搭台」，`Lepr-Cre` 标记的血管周围细胞以及 `Col2.3-Cre` 标记的成骨谱系填充其余两格；V1 为 `Cxcl12`/`Kitl` 富集的内皮亚群（但内皮整体仍是配体次要来源）[r1]。

## Cell Roster

### steady_state (untreated, whole bone marrow, Cre-tdTomato sorted)
- **Endothelial — arterial (V1)**: [[bm_endothelial_arteriolar_sca1_ly6a]] (`Ly6a-hi`, `Icam2`, `Podxl`, `Cxcl12`, `Kitl`)[r1]
- **Endothelial — sinusoidal (V2)**: [[bm_endothelial_sinusoidal_emcn]] (`Stab2-hi`, `Flt4`, `Icam1`)[r1]
- **Perivascular MSPC — adipogenic pole**: [[adipo_car_cell_perisinusoidal_cxcl12]] — P1 (`Mgp-hi`), P2 (`Lpl-hi`); `Vcam1-hi`、`CD63-lo`、CFU-F 富集、`Esm1⁺`；与人 `CD45⁻ CD271⁺` MSC 签名高度相关[r1]
- **Perivascular MSPC — osteogenic pole**: [[osteo_car_cell_arteriolar_cxcl12_alpl]] — P3 (`Wif1-hi`), P4 (`Spp1-hi Ibsp-hi`)；`CD200/CD63` 阳性、骨小梁定位[r1]
- **Osteolineage (Col2.3⁺)**: [[osteolineage_bone_marrow_three_state_o1_o2_o3]] — O1 (`Col16a1-hi Tnn-hi`; `Ostn`, `Angptl2`, `Edil3`, `Wnt5a`; `Mmp14⁺`), O2 (`Fbn1-hi Igf1-hi`; 主要 `Igf1` 来源, `Cd9⁺`, 共表达 `Col10a1`), O3 (`Bglap-hi Car3-hi`; 成熟成骨，`Col1a1` 最高)[r1]
- **Cycling**: `Mki67⁺` 周期簇（稳态占比极低，约 **0.7%**；跨谱系共享的增殖态）[r1]
- **Col2.3-Cre 侧额外簇（Cre 驱动系非细胞类型专属）**: 血管型（C4）、胶质型（C5）、基质样（C6）—— `Col2.3-Cre` 并不专一于成骨细胞，分选即含非骨谱系（含 `Sox10⁺` 胶质样）→ 注释须以簇身份而非 Cre 驱动系为准[r1]

**群体变化 Delta（steady state → 5-FU）**：骨髓细胞总量、LSK、血管与血管周围群体**显著减少**；周期簇由 ~0.7% 升至 **5.4%**；LepR⁺ 区室内 **P2 扩张、成骨谱系收缩**，并出现新态 **P5（n=161，adipogenic-primed）** → [[bone_marrow_5fu_stress_niche_response_program]][r1]

### 5_fu_chemoablation (150 mg/kg i.p., day 5 post-treatment)
- **Expanded**: `Mki67⁺` 周期簇（~0.7% → 5.4%）、[[adipo_car_cell_perisinusoidal_cxcl12]] 的 **P2**、以及新出现的 adipo-primed **P5**（n=161）[r1]
- **Contracted**: [[osteo_car_cell_arteriolar_cxcl12_alpl]] 的骨向极（P3/P4）与 [[osteolineage_bone_marrow_three_state_o1_o2_o3]] 整体；骨髓细胞总量与 LSK 同步崩塌[r1]
- **Program shift**: 血管 `Ang↑`、`Dll4/Dll1/Sele↓`；血管周围 `Il7/Bmp4↑`、`Wnt4↓`；成骨 `Wnt5a↑` → [[bone_marrow_5fu_stress_niche_response_program]] [r1]
- **Vascular Notch ligand loss is causal, not correlative**: 内皮 `Dll4` 缺失（`VEc-Dll4^i3COIN`）复现髓系偏向 → [[endothelial_dll4_notch_hspc_myeloid_bias_axis]] [r1]

## Annotation Pitfalls

- **Cre 驱动系 ≠ 细胞身份**：`Col2.3-Cre` 标记的细胞里同时回收血管型（C4）、胶质型（C5）、基质样（C6）簇；`Lepr-Cre` 也不是纯 MSC 标记（血管周围/部分内皮亦被标记）。任何"Cre 阳性即某细胞类型"的注释在本数据集上都站不住，须以**簇转录组身份**为准[r1]。
- **谱系分选 + tdTomato 富集 ⇒ 非定量组成**：CD45⁻/Ter119⁻/tdT⁺ 分选使本图谱**不含**造血细胞（HSPC 由独立实验的 21,116 细胞 scRNA-seq 承担），且**簇比例不能当作骨髓真实丰度**；比较比例时必须同分选袋（Cre 系）内互比[r1]。
- **血管内皮不是 `Cxcl12`/`Kitl` 主要来源**：内皮（尤其 V1）可测到 `Cxcl12`/`Kitl`，但主要细胞因子池来自 `Lepr-Cre` 标记的血管周围 MSPC（`Cxcl12`, `Kitl`, `Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2`）[r1]。**与 [Baccin 2020] 的转录本层口径一致**，但有矛盾记录待核（见 `contradictions.md`）。
- **`Stab2`/`Ly6a` 分型不能跨排序模态照搬**：V1/V2 的 `Ly6a-hi` / `Stab2-hi` 判别来自 Cre 富集后的 10x 数据；在整体骨髓或 snRNA-seq 数据中，`Ly6a` 亦见于非内皮群体（如 `Pdpn⁺` 成纤维、T 细胞），须与 `Cdh5/Pecam1` 联合[r1]。
- **5-FU 时间点单一**：仅 **day 5**（150 mg/kg i.p.）一个时间点，无法区分「应激瞬时态」与「再生中间态」；P5 的出现时机与延续性未定[r1]。
- **Steady state 与 5-FU 合并分析的批次效应**：Seurat CCA 批次校正后仍须以（处理 × Cre 系）交叉查看，避免把处理效应读成簇身份改变[r1]。

## References

- [r1] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assays**: [[scrna_10x_3p]]（Cre-tdTomato 谱系分选后 10x scRNA-seq，**17,374 细胞**：稳态 9,622 + 5-FU 7,752）；Seurat **CCA** 批次校正；**MAST** 差异表达；**replicate scRNA-seq 相关性**（r=0.63 血管区室、r=0.88 LepR⁺ 区室）作为正交验证[r1]。
- **流式口径**（V1 动脉内皮）: `Sca1⁺ CD34⁺ Ly6C⁺`；5-FU 后 LSK、BM 细胞量与血管/血管周围群体同步下降[r1]。
- **功能臂（非单细胞臂）**: `VEc-Dll4^i3COIN`（`Cdh5-CreERT2`）与 `VEc-Dll1^fl/fl`，配 **21,116 细胞** HSPC scRNA-seq + 流式（CLP、GMP gate、`B220⁺`、`CD3⁺`、`Gr1⁺CD11b⁺`、胸腺 cellularity/ETP）→ [[endothelial_dll4_notch_hspc_myeloid_bias_axis]]；`Dll1` 敲除**无**造血表型[r1]。
- **相关 feature 页**: [[lepR_msc_adipo_osteo_pseudotime_continuum_5fu_p5]]（全篇拼写为 [[lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5]]）、[[bone_marrow_niche_four_compartment_spatial_map]]、[[bone_marrow_5fu_stress_niche_response_program]]、[[endothelial_dll4_notch_hspc_myeloid_bias_axis]] [r1]。
- **对照上下文**：[[baccin2020_bone_marrow_niche_sc_lcm]]（LCM-seq + CIBERSORT 的间充质定义四分区；与本页的 Cre 谱系分选式分区互补而非互替）[r1]。
- **未做**: 无 in-situ 空间捕获（空间归属靠知识与顺式/旁分泌配受体推断 + 流式定位）；无老年、照射、移植模型；仅 **day 5** 单时间点应激臂[r1]。