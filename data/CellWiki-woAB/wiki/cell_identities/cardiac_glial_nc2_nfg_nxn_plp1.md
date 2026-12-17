---
id: cardiac_glial_nc2_nfg_nxn_plp1
type: cell_identity
granularity: cell_type
title: Cardiac Node Glial Cell NC2 (PLP1+ NRXN1/NRXN3+ NGF+ LAMA2+ AGT+ SLC1A2/GLUL glutamine-cycle; SAN/AVN core)
aliases: [NC2_glial_NGF+, NC2 glial, NC2, Nodal glial cell NC2, Cardiac node glia (NC2), NC2_glial]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_cell, san_pacemaker_cell_hcn1_tbx3, cardiac_activated_fibroblast_fb4_postn, cardiac_mesothelial_epicardial_immune_barrier]
core_signature:
  rna:
    pos: [PLP1, NRXN1, NRXN3, NGF, LAMA2, AGT, SLC1A2, GLUL]
    neg: [MPZ, PTPRC, PECAM1]
---

# Cardiac Node Glial Cell NC2

> 窦房结/房室结**核心层的神经嵴来源胶质细胞**（`NC2_glial_NGF+`）：`PLP1+` 突起直接接触 `HCN1+` 起搏细胞，并以 **neurexin（`NRXN1`/`NRXN3`）→ P-cell neuroligin**、**`LAMA2` → `ADGRG6`**、**`AGT` → `AGTR1`**、**`NGF` → `NGFR`/`NTRK1`** 四类配体–受体对，把起搏细胞、自主神经元与 `FB4_activated` 成纤维细胞连成结区生态位[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult — sinoatrial node / atrioventricular node core)
- **RNA** (`10x Multiome snRNA-seq`): +PLP1[r1], +NRXN1[r1], +NRXN3[r1], +NGF[r1], +LAMA2[r1], +AGT[r1]
- **RNA** (`snRNA`, glutamine cycle): +SLC1A2(EAAT2)[r1], +GLUL[r1], +SLC38A9[r1] —— 谷氨酰胺–谷氨酸循环机器；glia 供谷氨酰胺，P cell 侧以 `SLC38A1`/`GLS` 转为谷氨酸（见 [[cs_gating_nodal_glial_glutamatergic_axis]]）[r1]
- **Localization**: **SAN 与 AVN 的中央核心**；`NC1_glial` 则为另一亚群，定位于**神经束**（nerve bundles）[r1] —— 二者不可互换
- **Direct-contact evidence** (IF): `PLP1+` 胶质突起与 `HCN1+` P cell **直接贴附**（供体 AV14、AH6）[r1]
- **Trans-synaptic wiring** (`CellPhoneDB`, region-restricted on colocalized states): `NRXN1`/`NRXN3` → P-cell `NLGN1`[r1], `ADGRL1`[r1], `ADGRL3`[r1], `DAG1`[r1], `CLSTN1`[r1]
- **ECM / paracrine wiring**: `LAMA2` → `ADGRG6`[r1]；`AGT` → `AGTR1`（两结均有局部肾素–血管紧张素信号）[r1]；`NGF` → `NGFR`/`NTRK1` on **RAGP 自主神经元**[r1]；`TGFB2` → `FB4_activated` 的 `TGFBR1`/`TGFBR3`[r1]
- **Niche membership**: 构成 SAN **中央核心三层**之一（P cells + [[cardiac_activated_fibroblast_fb4_postn]] + NC2_glial），被 `LYVE1+` 巨噬细胞 + 其他成纤维细胞（含 basal FB2）的外周环绝缘（见 [[san_core_peripheral_source_sink_insulation]]）[r1]
- **Innervation context**: 右心房神经节丛（**RAGP**，心外膜下脂肪）以 6 张 Visium 切片/3 供体标记自主神经支配，`NGF→NGFR/NTRK1` 是该轴的分子入口[r1]

## Distinguishing

- **vs [[schwann_cell]]**（泛外周胶质）: 本页 `parent` 借用 `schwann_cell` 谱系（`CL:0002573`），但**结区胶质不表达经典髓鞘程序**（`MPZ`/`MBP` 类阴性）[r1]，且携带结区特异的 `NRXN1`/`NRXN3` + `NGF` + `AGT` + `LAMA2` 配体模块；**不得**据 `PLP1+` 单向判为髓鞘化 Schwann cell。
- **vs [[san_pacemaker_cell_hcn1_tbx3]]**: P cell 是 `HCN1+`/`CACNA1D+` 心肌侧细胞，glia 为 `PLP1+` 神经嵴胶质、`-`肌节/`-HCN` 程序；`NRXN1/3` 的**配体**在 glia、**受体**（`NLGN1` 等）在 P cell 一侧[r1]。
- **vs [[cardiac_activated_fibroblast_fb4_postn]]**: 同处 SAN 核心，但 FB4 以 `POSTN`/`TNC`/`COL1A1` 为特征；glia 无 fibrillar collagen 程序。`TGFB2`(glia) → `TGFBR1/3`(FB4) 是两者**跨细胞**的连线，不是同一细胞共表达[r1]。
- **vs [[cardiac_mesothelial_epicardial_immune_barrier]]**: 间皮细胞为心外膜单层、`CCL2`/`CXCL12`/`SLPI` 化学趋化模块，**无** `PLP1`/`NRXN` 神经程序。
- **NC1 vs NC2**: `NC1_glial` 位于**神经束**，`NC2_glial_NGF+` 位于**结区核心**；本页只指 NC2[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`granularity: cell_type`**；`parent: schwann_cell` 属**谱系借用**（`CL:0002573` peripheral glia 占位），不表示髓鞘化 Schwann cell 的分子等价。
- **`PLP1+` 突起–`HCN1+` P cell 的接触是本页最硬的证据**（免疫荧光，2 例供体 AV14/AH6）；其余配体–受体对（`NRXN1/3→NLGN1`、`LAMA2→ADGRG6`、`AGT→AGTR1`、`TGFB2→TGFBR1/3`）均为 **CellPhoneDB 计算预测**，且仅纳入**空间共定位的 state 对**并做区域限制，**非**功能验证。
- **自主神经元自身未在 snRNA-seq 中捕获**（丰度极低，作者自陈 `ICNS` 自主神经元缺失），故 `NGF → NGFR/NTRK1` 的神经元一侧仅有 RAGP Visium spots 的泛神经元评分（`PRPH`/`NEFL`/`NEFM`/`NEFH`）间接支持[r1]，属**推断**。
- **空间分辨率限制**：Visium 每 spot ~7 核，结区 triple（P cell / FB4 / glia）的「共定位」来自 cell2location 去卷积 + NMF niched factor（见 [[cell2location_spatial_deconvolution_nmf]]），并非单核级原位；IF 的 `PLP1`/`HCN1` 是唯一单细胞级支撑。
- **`AGT` 的解剖来源**：glia 是结区局部 `AGT` 的来源之一，`AGTR1` 在 P cell 上表达[r1]；不得据此声称该轴在心肌/血管侧的机制贡献。
- `SLC1A2`/`GLUL` 的谷氨酰胺循环读数是**基因表达**，未测谷氨酰胺/谷氨酸的代谢流；「glia 供 glutamine → P cell 转为 glutamate」为**酶联通路推断**。