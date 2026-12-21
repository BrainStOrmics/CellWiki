---
id: lepr_msc_adipo_osteo_pseudotime_continuum_5fu_p5
type: feature
feature_kind: program
title: LepR+ MSC Adipogenic↔Osteogenic Pseudotime Continuum + 5-FU-Induced Adipo-Primed P5 State
aliases: [LepR MSC pseudotime, P1-P4 adipogenic-osteogenic axis, P5 adipo-primed state, LepR+ MSPC continuum, adipogenic-osteogenic pseudotime]
modalities: [rna]
key_cells: [adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl, osteolineage_bone_marrow_three_state_o1_o2_o3]
---

# LepR+ MSC Adipogenic↔Osteogenic Pseudotime Continuum + 5-FU-Induced Adipo-Primed P5 State

> `Lepr-Cre` 标记的骨髓血管周围间充质干细胞（MSPC）不是彼此独立的离散亚型，而是沿一条**连续伪时序轴**排布：**P1（`Mgp-hi`）/P2（`Lpl-hi`）为 adipogenic 极** ↔ **P3（`Wif1-hi`）/P4（`Spp1-hi Ibsp-hi`）为 osteogenic 极**；5-FU 化疗应激后，**adipogenic-primed 的 P5 态（n=161）**作为一个新态出现，同时 P2 扩张、成骨谱系收缩[r1]。该轴是把 [[adipo_car_cell_perisinusoidal_cxcl12]] 与 [[osteo_car_cell_arteriolar_cxcl12_alpl]] 两支 CAR cell 连起来的状态学骨架。

## Composition / Mapping

| 簇 | 极性 | 关键转录本 | 表面/行为特征 | 对应对照 |
|---|---|---|---|---|
| **P1** | adipogenic | `Mgp-hi` | `Vcam1-hi`、`CD63-lo` | [[adipo_car_cell_perisinusoidal_cxcl12]] |
| **P2** | adipogenic (脂代谢) | `Lpl-hi` | 同上；CFU-F 富集、`Esm1⁺` | [[adipo_car_cell_perisinusoidal_cxcl12]] |
| **P3** | osteogenic（early） | `Wif1-hi` | `CD200/CD63` 阳性、**骨小梁定位** | [[osteo_car_cell_arteriolar_cxcl12_alpl]] |
| **P4** | osteogenic（late） | `Spp1-hi`、`Ibsp-hi` | `CD200/CD63` 阳性、骨小梁定位 | [[osteo_car_cell_arteriolar_cxcl12_alpl]] |
| **P5** | **adipogenic-primed（5-FU 特有）** | adipogenic 侧程序保留 + 应激程序 | 仅 5-FU 后出现，**n=161** | 无稳态对应物 [r1] |

- **连续谱而非树**：P1→P4 之间存在过渡细胞，作者以伪时序（pseudotime）而非离散层次描述；P1/P2 与 P3/P4 是**两极**而非中间态[r1]。
- **人源对应**：adipogenic 极（P1/P2）与人 `CD45⁻ CD271⁺` MSCs 签名**显著相关**，提示该轴可跨物种参考[r1]。
- **功能外显**：P1/P2 侧 CFU-F 富集（基质集落形成），与其「未成熟/自我更新偏置」一致[r1]。

## Cross-modal Behavior

- **RNA**（`10x scRNA-seq`，Cre-tdTomato 谱系分选）：轴由 LepR⁺ 区室内部伪时序给出；**replicate scRNA-seq 相关性 r=0.88**（LepR⁺ 区室），说明该轴不是单次采样的偶然[r1]。
- **流式 / FACS**：`CD200`、`CD63`、`Vcam1` 可作表面代理；P3/P4 的 `CD200/CD63` 阳性与骨小梁定位互为佐证（与 [Baccin 2020] 的 `CD200-hi CD61-hi` Osteo-CAR 表面 bin 同向，但**该 bin 亦与 Ng2⁺ MSC apex 共用**，不可单独门控）[r1]。
- **配体输出侧**：LepR⁺ MSPC 是 `Cxcl12`, `Kitl`, `Il7`, `Il15`, `Il34`, `Csf1`, `Bmp4`, `Ccl19`, `Ccl2` 的主要来源；该输出在 5-FU 后发生方向性改变 → [[bone_marrow_5fu_stress_niche_response_program]] [r1]。
- **空间归属**：adipogenic 极（P1/P2）= 窦周（与 [[bm_endothelial_sinusoidal_emcn]] 配对）；osteogenic 极（P3/P4）= 骨小梁/动脉周边（与 [[bone_marrow_niche_four_compartment_spatial_map]] 的 sinusoidal / endosteal 两格对齐）[r1]。

## Specificity & Pitfalls

- **伪时序 ≠ 分化方向**：伪时序（Monocle 类）本身**无方向性**、也不证明克隆谱系；本文没有做谱系条形码或诱导分化实验，`P1/P2 → P3/P4` 的方向读法属推断[r1]。
- **P5 是应激态，不是新细胞类型**：`n=161` 且仅见于 5-FU day 5，**不得**建为独立 `cell_identity`，也**不得**与稳态 P1/P2 合并（其「adipogenic-primed」属性是在应激语境下定义的）[r1]。
- **P1/P2 与 `Adipo-CAR` 不可等同**：P1/P2 是该数据集内部的簇编号；Baccin 2020 的 Adipo-CAR 以 `Alpl−` 极性为门控。两套体系**共存但不互替**，跨文献引用必须带体系名[r1]。
- **`Lpr`-驱动的富集偏差**：`Lepr-Cre` 并不专一标记 MSC（血管周围与部分内皮亦可被标记），且 tdTomato 阳性富集使簇比例**非定量**[r1]。
- **`Mgp`/`Wif1` 的跨组织复用风险**：`Mgp` 与 `Wif1` 在别处用于完全不同的状态（如 `Wif1⁺` 静息 AT2），本页极性仅限小鼠骨髓 LepR⁺ 区室[r1]。
- **无稳态细胞因子池对比**：本轴的两极未被分别量化 `Cxcl12` 蛋白产出；「主 Cxcl12 蛋白产生者」是免疫荧光层结论，不可读作 scRNA 层 `Cxcl12` 最高[r1]。

## References

- [r1] Tikhonova, A. N., Dolgalev, I., Hu, H., Sivaraj, K. K., Hoxha, E., Cuesta-Domínguez, Á., ... & Aifantis, I. (2019). The bone marrow microenvironment at single-cell resolution. Nature, 569(7755), 222-228. 10.1038/s41586-019-1104-8 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **上下文页**: [[tikhonova2019_bone_marrow_microenvironment_scrna]]（17,374 细胞 = 稳态 9,622 + 5-FU 7,752）[r1]。
- **相关页**: [[bone_marrow_5fu_stress_niche_response_program]]（P5 出现 + P2 扩张 + 成骨收缩的发生情境）、[[bone_marrow_niche_four_compartment_spatial_map]]（两极的空间落位）、[[osteolineage_bone_marrow_three_state_o1_o2_o3]]（承接 osteogenic 极的下游成骨三态）[r1]。
- **与 [Baccin 2020] 关系**: 两者都把血管周围区室读成 adipogenic↔osteogenic 轴（Adipo-CAR vs Osteo-CAR）；本文以**伪时序连续性**给轴，Baccin 以**LCM-seq 空间去卷积**给位置 —— 轴与位置互补，不可互相否证[r1]。