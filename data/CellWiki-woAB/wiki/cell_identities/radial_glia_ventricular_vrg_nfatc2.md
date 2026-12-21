---
id: radial_glia_ventricular_vrg_nfatc2
type: cell_identity
granularity: cell_state
title: Ventricular Radial Glia (vRG) — DAB1+ NFATC2+ pS6-low, Ventricle-Contacting Bipolar
aliases: [vRG, Ventricular radial glia, Ventricular zone radial glia, VZ radial glia, Apical radial glia]
cl_id: CL:0000681
parent: radial_glia_neurogenic
confused_with: [radial_glia_outer_org_ps6_mtor, radial_glia_truncated_trg_dab1_neg, radial_glia_neurogenic, neuronal_ipc_human_developing]
core_signature:
  rna:
    pos: [DAB1, NFATC2, SOX2, PAX6, VIM]
    neg: [GLI2]
---

# Ventricular Radial Glia (vRG) — DAB1+ NFATC2+ pS6-low, Ventricle-Contacting Bipolar

> 人类胎儿新皮层的**脑室接触型双极 radial glia**：胞体位于 **VZ**，纤维**从脑室面跨越至软膜（pia-spanning）**。核心门控：`DAB1+ NFATC2+ pS6-low`[r1]。vRG 是 oRG/tRG 的解剖学参照基线 —— 与 oRG 共享 `DAB1+`（软膜纤维），但**胞体未脱离脑室面**且 **pS6 低**[r1]。

## Contexts

### Homo sapiens · Telencephalon, PFC/V1 neocortex (fetal ~7–24 p.c.w., peak neurogenesis)
- **RNA** (`plate-based scRNA-seq`, microdissected VZ+OSVZ germinal zone and cortical plate; 4,261 cells, 13 paired PFC–V1 specimens + MGE): +DAB1[r1], +NFATC2[r1], +SOX2[r1], +PAX6[r1], +VIM[r1]
- **解剖判别**：**双极（bipolar）**、**脑室接触（ventricle-contacting）**、**跨全层的 pia-spanning 纤维**，胞体在 VZ —— 与 OSVZ 内 delaminated 的 oRG、以及纤维截断的 tRG 互斥[r1]
- **`NFATC2+`**：vRG 的判别标志，指向**缝隙连接（gap-junction）/ 钙信号**模块[r1]
- **`DAB1+`**：与 oRG 共享（两者纤维均抵达软膜）；`DAB1−` 仅见于 tRG[r1]
- **pS6 极性**：**pS6-low**，与 oRG 的 pS6-high 构成操作性的二分（见 [[ps6_mtor_readout_org_selective_vulnerability]]）[r1]
- **早期亚态（early vRG）**[r1]：
  - **Wnt 信号网络富集**：早期 radial glia 携带显著富集的 **Wnt 通路模块**
  - **胶质发生基因低、随后升高**：gliogenic 基因组在早期为 low，随 pseudoage 上升
  - **proneural-TF 富集亚群**：`NEUROG2+`、`NEUROD6+`、`NEUROD1+` —— 其中 **NEUROD1 由 IHC 确认**（本图谱少数蛋白层验证点之一）
- **时间轴**：vRG 位于 WGCNA 网络的 pseudoage / pseudolamina 坐标（见 [[pseudoage_pseudolamina_pseudodifferentiation_axes]]）；PFC radial glia 的 pseudoage 领先 V1 约 3 周（见 [[pfc_radial_glia_accelerated_maturation_pseudoage_lead]]）[r1]
- **区域**：PFC 与 V1 的背侧 radial glia 在表达空间**完全混叠**，vRG 簇不承载区域身份（见 [[protomap_cascade_area_deg_amplification_along_differentiation]]）[r1]
- **谱系**：`EMX1+ NKX2-1−` 背侧端脑；上游 [[radial_glia_neurogenic]]

## Distinguishing

- **vs [[radial_glia_outer_org_ps6_mtor]]**（oRG）：两者皆 `DAB1+`（软膜纤维保留），但 oRG **胞体 delaminated 于 OSVZ**、`GLI2+`、**pS6-high**；vRG 胞体在 **VZ、接触脑室**、`NFATC2+`、**pS6-low**[r1]。
- **vs [[radial_glia_truncated_trg_dab1_neg]]**（tRG）：tRG 亦在 VZ，但**失去 pia-spanning 纤维**（`DAB1−`）；vRG 保留跨全层纤维（`DAB1+`）[r1]。
- **vs [[neuronal_ipc_human_developing]]**（IPC）：IPC 无 radial-glia 纤维解剖、不接触脑室、pS6 低于 oRG；vRG 为脑室接触双极纤维细胞[r1]。
- **vs [[radial_glia_neurogenic]]**（parent，小鼠 E12–E16）：本页为**人胎儿**状态；小鼠页以 `Neurog2+ Dlx2+` 区域化 RG 为核心，未做 vRG/oRG/tRG 的解剖三分。
- **vRG 与早期 proneural 亚群的定性**：`NEUROG2+/NEUROD6+/NEUROD1+` 亚群在**同一 vRG 簇内**富集，作者视其为 vRG 的早期（proneural）面向而非独立 cell_type[r1]。

## Annotation Pitfalls

- **`DAB1` 不能区分 vRG 与 oRG**：两者均为 `DAB1+`。区分器是**胞体位置**（VZ 且脑室接触 vs OSVZ delaminated）与 **pS6 极性**[r1]。
- **`pS6` 只能由蛋白层读出**：scRNA-seq 无法读 pS6 磷酸化表位；纯转录组数据须以解剖定位 + `NFATC2`/`GLI2` 极性替代，并标注该限制[r1]。
- **`NFATC2+` 的生物学含义为提示性**：作者将其读作缝隙连接/钙信号相关，属共表达网络推断，未做功能验证[r1]。
- **`NEUROD1` IHC 阳性 ≠ 泛 vRG 阳性**：仅早期 proneural 亚群被 IHC 确认；用 `NEUROD1` 作全 vRG 门控会漏掉后期 vRG[r1]。
- **Wnt 富集与「胶质基因低→高」的方向易读反**：早期 vRG 的 **gliogenic 基因是 low**（不是高），随 pseudoage 上升 —— 不要把 `GFAP`/`AQP4` 低表达当作该簇的失败或污染[r1]。
- **scRNA dropout 严重**：作者以 WGCNA 网络而非单基因证据定义状态与轨迹[r1]。
- **轨迹非谱系追踪**：pseudoage/pseudolamina/pseudodifferentiation 为计算推断[r1]。

## References

- [r1] Nowakowski, T. J., Bhaduri, A., Pollen, A. A., Alvarado, B., Mostajo-Radji, M. A., Di Lullo, E., Haeussler, M., Sandoval-Espinosa, C., Liu, S. J., Velasco, S., Özemek, B., Wang, Y., Shuga, J., Kriegstein, A. R. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. Science, 358(6368), 1318-1323. 10.1126/science.aap8809 | year: 2017 | if: na | weight: 1

## Notes

- 主 context 页：[[human_fetal_cortex_pfc_v1_mge_scrna_nowakowski2017]]。
- **三元组**：本页与 [[radial_glia_outer_org_ps6_mtor]]（oRG）、[[radial_glia_truncated_trg_dab1_neg]]（tRG）组成 Nowakowski 2017 的 vRG/tRG/oRG 三分；区分依据**亚细胞/位置解剖**而非经典 marker[r1]。
- **`cl_id = CL:0000681`**（radial glia 类目借用），三页共用上位类锚定，**不表示分子等价**。
- **`granularity: cell_state`**：vRG 是 radial-glia 谱系内的**状态**（脑室接触型），非独立 cell_type。
- **vRG 是 oRG/tRG 的参照基线**：`DAB1+`（纤维抵达软膜）与 `pS6-low` 两项极性均以 vRG 为基线定义。
- 待补：vRG→IPC 分裂速率的定量；Wnt 通路在 vRG 中的扰动实验；`NEUROD1+` 早期 vRG 亚群的输出命运。