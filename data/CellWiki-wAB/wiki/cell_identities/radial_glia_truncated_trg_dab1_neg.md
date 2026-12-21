---
id: radial_glia_truncated_trg_dab1_neg
type: cell_identity
granularity: cell_state
title: Truncated Radial Glia (tRG) — VZ-Restricted, Truncated Basal Fiber, DAB1-negative, pS6-low
aliases: [tRG, Truncated radial glia, Truncated RG, VZ-restricted truncated radial glia]
cl_id: CL:0000681
parent: radial_glia_neurogenic
confused_with: [radial_glia_ventricular_vrg_nfatc2, radial_glia_outer_org_ps6_mtor, radial_glia_neurogenic, neuronal_ipc_human_developing]
core_signature:
  rna:
    pos: [SOX2, PAX6, VIM]
    neg: [DAB1, GLI2, NFATC2]
---

# Truncated Radial Glia (tRG) — VZ-Restricted, Truncated Basal Fiber, DAB1-negative, pS6-low

> 人类胎儿新皮层的 **VZ 限制型 radial glia**：胞体仍在 VZ，但**基底纤维截断**（不再抵达软膜）。核心判别：`DAB1−`（纤维截断）+ **VZ 保留** + **pS6-low**[r1]。tRG 补全 Nowakowski 2017 的 **vRG / tRG / oRG** radial glia 三元组，是三者中唯一 `DAB1−` 的状态[r1]。

## Contexts

### Homo sapiens · Telencephalon, PFC/V1 neocortex (fetal ~7–24 p.c.w., peak neurogenesis)
- **RNA** (`plate-based scRNA-seq`, microdissected VZ+OSVZ germinal zone and cortical plate; 4,261 cells, 13 paired PFC–V1 specimens + MGE): +SOX2[r1], +PAX6[r1], +VIM[r1], -DAB1[r1], -GLI2[r1], -NFATC2[r1]
- **解剖判别（本页定义性特征）**[r1]：
  - **胞体定位于 VZ**（与 vRG 一致，未脱离脑室面）
  - **基底纤维截断** —— 失去 pia-spanning 过程 → **`DAB1−`**
  - 与 oRG 的差别：**未 delaminate**（不在 OSVZ）且 **pS6-low**
- **pS6 极性**：**pS6-low**；oRG 是三者中唯一的 pS6-high 状态（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]
- **`DAB1−` 是纤维状态读出，不是阴性排除**：作者据 `DAB1` 判定纤维是否抵达软膜；`-DAB1` 在本页是**阳性特征（截断）**，不得按 misses-proof 视为低质量细胞[r1]
- **区域**：PFC 与 V1 的背侧 radial glia 在表达空间**完全混叠**，tRG 簇不承载区域身份（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **时间轴**：tRG 落在 WGCNA 网络的 pseudoage / pseudolamina 坐标内（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）；pseudolamina 一轴刻画 VZ→OSVZ 的深度 —— tRG 是该深度轴上「VZ but fiber-short」的取值[r1]
- **谱系**：`EMX1+ NKX2-1−` 背侧端脑；上游 [[radial_glia_neurogenic]]

## Distinguishing

- **vs [[radial_glia_ventricular_vrg_nfatc2]]**（vRG）：两者胞体皆在 VZ，但 **vRG 保留 pia-spanning 纤维（`DAB1+`）**、`NFATC2+`；**tRG 纤维截断（`DAB1−`）**[r1]。
- **vs [[radial_glia_outer_org_ps6_mtor]]**（oRG）：`DAB1` 与位置双差 —— oRG `DAB1+` 且胞体 **delaminated 于 OSVZ**、pS6-high；tRG `DAB1−`、胞体 **VZ**、pS6-low[r1]。
- **vs [[neuronal_ipc_human_developing]]**（IPC）：IPC 为 germinal-zone 非纤维细胞并失去 radial-glia 极性；tRG 保留 VZ radial glia 身份（`SOX2+ PAX6+ VIM+`）—— 差异在**纤维解剖**而非 marker 表达[r1]。
- **vs [[radial_glia_neurogenic]]**（parent）：小鼠页未按解剖拆 vRG/tRG/oRG；不得以 `Neurog2+ Dlx2+` 区划替代本页的纤维解剖判别。
- **判别优先级**：`DAB1` → 分「纤维抵达软膜（vRG/oRG）」 vs 「纤维截断（tRG）」；再以**胞体位置**分 vRG（VZ）与 oRG（OSVZ）；pS6 提供正交的蛋白层确认[r1]。

## Annotation Pitfalls

- **`-DAB1` 不做排除门控**：本页 `DAB1−` 是定义性阳性特征；若把 `DAB1` 当作通用「radial glia 必须有」的门控，会把 tRG 整体判为低质量/非纤维细胞[r1]。
- **`pS6` 只能由蛋白层读出**：scRNA-seq 无法读磷酸化表位；纯转录组数据判 tRG 须依赖**解剖（纤维截断）+ VZ 定位**，并显式标注限制[r1]。
- **tRG ≠ Dropout 型 vRG**：两者同在 VZ、表达相近；必须借助**纤维解剖**（IF 可视化或 `DAB1` 极性）而非表达谱区分 —— 仅凭簇标记易把 tRG 与 vRG 合并[r1]。
- **scRNA dropout 严重**：作者以 WGCNA 网络而非单基因证据定义状态与轨迹[r1]。
- **轨迹非谱系追踪**：pseudoage/pseudolamina/pseudodifferentiation 属计算推断，tRG 的「过渡位置」不是实测谱系[r1]。
- **「截断」是形态学定义**：其命名来自纤维解剖，不是基因表达端的截断；勿按「转录本截短」读解。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasco, S., Özemek, B., Wang, Y., Shuga, J., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- **三元组补全**：本页与 [[radial_glia_ventricular_vrg_nfatc2]]（vRG）、[[radial_glia_outer_org_ps6_mtor]]（oRG）构成 Nowakowski 2017 的 **vRG / tRG / oRG** 三分；本页是三元组中唯一的 `DAB1−` 状态。
- **`cl_id = CL:0000681`**（radial glia 类目借用）—— 三页共用上位类锚定，**不表示分子等价**。
- **`granularity: cell_state`**：tRG 是 radial-glia 谱系内的**状态**（纤维截断型），非独立 cell_type。
- 待补：tRG 是否代表 neurogenic-to-gliogenic 转换期的「纤维撤回」阶段；tRG 与 glioblast 的边界；tRG 的定量比例随 p.c.w. 的变化。