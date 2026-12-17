---
id: b_cell_bfoc_germinal_center_like
type: cell_identity
granularity: cell_state
title: Follicular / Germinal-Center-Like B Cell (Bfoc; MEF2B+ BCL6+ RGS13+ NEIL1+ CXCR5-hi)
aliases: [Bfoc, t_Bfoc, Bfoc-B, follicular B cell, germinal-center-like B cell, CD19+ Bfoc]
cl_id: CL:0000844
parent: b_cell
confused_with: [germinal_center_b_cell, b_memory_classical_txnip, plasma_cell, b_plasmablast_mki67]
core_signature:
  rna:
    pos: [MEF2B, BCL6, RGS13, NEIL1, CXCR5, CD19, MS4A1]
    neg: [SDC1, CD3E]
---

# Follicular / Germinal-Center-Like B Cell (Bfoc; MEF2B+ BCL6+ RGS13+ NEIL1+ CXCR5-hi)

> 滤泡/生发中心样 B 细胞（`Bfoc`）：`MEF2B+ BCL6+ RGS13+ NEIL1+ CXCR5-hi` 的 `CD19+` B 细胞状态，是 TCGA BRCA 中**与良好生存关联最强的 B 细胞亚型**，并在抗 PD-L1 + 紫杉醇联合治疗应答者中扩增、与 CXCL13+ T 细胞在 TLS 样聚集体中共定位。

## Contexts

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel)
- **RNA** (`10x 5' scRNA-seq`): +MEF2B[r1], +BCL6[r1], +RGS13[r1], +NEIL1[r1], +CXCR5[r1], +CD19[r1], +MS4A1[r1], -SDC1[r1], -CD3E[r1]
- **B 细胞亚群结构**: `CD19+` B 细胞分为 `Bn`（naive，`TCL1A`）、`Bmem`（`CD27`）、**`Bfoc`**（滤泡/GC 样），以及增殖性 Bmem 与增殖性 Bfoc；`Bfoc` 拥有**最高的 `CXCR5`** 表达[r1]
- **Baseline response association (Pi)**: 基线 `Bfoc` 在两个治疗臂的应答者中均更高[r1]
- **Treatment dynamics**: 抗 PD-L1 + 化疗后 `Bfoc` **上升**；**紫杉醇单药应答者中反而下降** —— 这是 B 系最重要的臂间反差[r1]
- **Response state**: `Bn`/`Bmem`/`Bfoc` 仅在**联合治疗应答者**的肿瘤中富集[r1]
- **Prognosis in bulk** (`TCGA BRCA`, Cox): `Bfoc` 是**生存关联最显著的 B 细胞亚型** —— HR 约 0.65–0.8，多因素 Cox DFI `p = 0.043`[r1]
- **TLS-like aggregate**: `CD19+` B 细胞与 [[cd8_t_cxcl13_exhausted_effector]] / [[cd4_t_cxcl13_th1_tfh_mixed]] 在**应答者肿瘤中共定位**，形成 TLS 样淋巴细胞聚集体[r1]
- **Ligand–receptor links**: `CD40LG–CD40`、`IL21–IL21R`、`IL6ST–EBI3`、`CXCL13–CXCR5`（B 侧为 CXCR5 受体端）[r1]
- **Co-expansion**: 与 [[ilc3_il7r_lti_like]]（LTi-like ILC3）在联合治疗后协同扩增（见 [[cxcl13_t_bcell_tam_tls_circuit]]）[r1]
- **Functional programs** (`responder vs nonresponder`): 应答者 B 细胞表达**抗原加工/呈递、IFN-γ 响应、T 细胞活化**相关程序；非应答者为 B 细胞活化、免疫球蛋白产生与体液免疫程序[r1]
- **Tissue distribution**: 无明显组织偏好（tumor 与 blood 均检出；命名带 `b_`/`t_` 前缀记录解剖来源）[r1]

## Distinguishing

- **vs [[germinal_center_b_cell]]（MKI67+ GCB）**: 本簇为 `Bfoc`，**不依赖 `MKI67` 细胞周期程序**定义，而以 `MEF2B/BCL6/RGS13/NEIL1` + `CXCR5-hi` 定义（增殖性 Bfoc 另计）；经典 GCB 的增殖标志与本簇部分重叠但门控不同[r1]。
- **vs [[b_memory_classical_txnip]]（Bmem）**: Bmem 以 `CD27` 定义，缺乏 `BCL6/RGS13/NEIL1` 的 GC 程序；本簇 `CXCR5` 更高[r1]。
- **vs [[plasma_cell]]**: 浆细胞 `+SDC1(CD138)/MZB1/XBP1/PRDM1`、体液产 Ig；本簇保留 `+MS4A1(CD20)/+CD19`、`-SDC1`[r1]。
- **vs [[b_plasmablast_mki67]]**: 增殖性浆母细胞以 `MKI67` 与分泌程序定义；本簇为 GC 样 BCR 程序[r1]。
- **「germinal-center-like」是表型而非解剖定位**: 本簇由转录程序命名（`MEF2B/BCL6/RGS13/NEIL1`），论文未做真正的生发中心组织学确认[r1]。

## Annotation Pitfalls

- **cluster 前缀语义**: 簇名带 `b_`（blood）与 `t_`（tumor）前缀记录**取样区室**，不是两个生物学类型；跨区室比较时不要当作独立簇统计[r1]。
- **`CXCR5-hi` 是相对量**: 「最高 `CXCR5`」为 B 亚群之间的**相对**比较；5′ scRNA 中 `CXCR5` 表达量低，绝对值不可用作门控阈值[r1]。
- **TCGA HR 为 bulk 去卷积**: HR 0.65–0.8、`p = 0.043`（多因素 Cox DFI）来自 TCGA BRCA **bulk 去卷积**而非单细胞生存模型；去卷积误差与 subtype 混杂无法排除[r1]。
- **预后方向与疗效方向不可互换**: 「良好预后」与「对联合治疗应答」两者虽同为正向，但队列与指标不同，不能互相替代推断[r1]。
- **TLS 样共定位是空间/结构层面的观察**: 论文表述为 TLS 样**淋巴细胞聚集**，未提供成熟 TLS 的组织学判据（如 FDC 网络、HEV）[r1]。
- **`IL21–IL21R` 等配受体推断来自 CellChat/NicheNet 类方法**，非实验验证[r1]。
- **`Bfoc` 上升/下降的臂间差异依赖应答者分组**（紫杉醇单药应答者 n 较小），且疗效为 8 周判定、单一 4 周 on-treatment 时间点[r1]。
- **`RGS13`/`NEIL1` 属队列特异性标记**: 这两者为本篇文献定义 Bfoc 的核心标记，在其他队列（如 `germinal_center_b_lz_dz` 页的 LZ/DZ 定义）中未必一致，禁止跨队列直接套用[r1]。

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3

## Notes

- 谱系挂接：[[b_cell]]；队列语境 [[tnbc_pd_l1_paclitaxel_zhang2021]]。
- 关联特征页：[[cxcl13_t_bcell_tam_tls_circuit]]（TLS 样环路）、[[pi_ti_response_index_axis]]（Pi/Ti 框架）。
- 与 [[ilc3_il7r_lti_like]] 构成「髓系非依赖的淋巴组织构建轴」；二者的共扩增仅在联合治疗（非紫杉醇单药）应答者中出现。