---
id: fetal_lung_stalk_cell_sox9_low_pdpn
type: cell_identity
granularity: cell_type
title: Fetal Lung Stalk Cell (SOX9-LO/− PDPN-LO HOPX-LO; loses FOXP2/SOX9, gains PDPN and AGER, later AQP5)
aliases: [Stalk cell, Lung stalk cell, Mid stalk, Late stalk, Stalk (mid), Stalk (late), SOX9-low stalk]
cl_id: null
parent: epithelial_cell
confused_with: [fetal_lung_tip_cell_sox9_multipotent, fetal_lung_airway_progenitor_cytl1_pcp4, fetal_alveolar_type1_spock2_transitional]
core_signature:
  rna:
    pos: [PDPN, AGER, HOPX, AQP5]
    lo: [SOX9, FOXP2, PDPN]
    neg: [SFTPC, SCGB1A1, FOXJ1]
  chromatin:
    motifs: [TEAD]
  spatial:
    niche: developing_airway_stalk
---

# Fetal Lung Stalk Cell (SOX9-LO/− PDPN-LO HOPX-LO)

> 位于 **tip 与 airway/alveolar 命运之间**的**过渡态上皮**：`SOX9-LO/−`、`PDPN-LO`、`HOPX-LO`；相对 tip **丢失 `FOXP2`/`SOX9`**，逐步**获得 `PDPN` 与 `AGER`**，后期再 `+AQP5`[r1]。是「space reflects time」梯度（[[fetal_lung_proximodistal_space_reflects_time_axis]]）的第二段。

## Contexts

### Homo sapiens · Lung (fetal / mid 9–11 pcw)  <!-- Substate: mid stalk -->
- **RNA** (`10x 3′ scRNA-seq`, intact whole lung): lo:SOX9[r1], lo:PDPN[r1], lo:HOPX[r1], -FOXP2[r1]（相对 tip 丢失）
- **Chromatin** (`scATAC-seq`): **motif:TEAD（Yap）在 mid-stalk 富集** —— 是 stalk 段最具辨识力的调控特征（tip 段为 HNF1B，early tip/stalk/ap 共享 ZBTB7A）[r1]
- **谱系走向（推断轨迹）**：mid-stalk → **mid-airway progenitor**（→ secretory 或 NE）；即 mid-stalk 是走向近端气道上皮的中继[r1]

### Homo sapiens · Lung (fetal / late 15–22 pcw)  <!-- Substate: late stalk -->
- **RNA** (`10x 3′ scRNA-seq`, deep-dissected proximal vs distal): *inherits Lung (fetal / mid 9–11 pcw)* + 逐步 `+PDPN`、`+AGER`，后期 `+AQP5`[r1]
- **谱系走向（推断轨迹）**：late-stalk → **AT1 / AT2**；模型为「late-tip 退出 tip → late-stalk（**关闭 AT2 marker、获得 PDPN/AGER**）→ 由局部信号决定 AT1 或 AT2」[r1]
- **Spatial** (`10x Visium` / `HCR`): 位于 developing air sacs 的 stalk 段；与 [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] 的远端生态位相邻[r1]

## Distinguishing

- **vs [[fetal_lung_tip_cell_sox9_multipotent]]**: tip 为 `SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+`；本页 **`lo/-SOX9`** 且 tip 程序（`ID2/TESC/TPPP3/STC1`）熄灭、`FOXP2` 丢失[r1]。
- **vs [[fetal_lung_airway_progenitor_cytl1_pcp4]]**: airway progenitor 为 `CYTL1-LO/+`、`PCP4+`、`CLDN4+`、`SCGB3A+/LO`（近端极性）；本页以 `PDPN/AGER` 的**获得**与 `AQP5`（后期）为主，且不表达 `PCP4`/`SCGB3A`[r1]。
- **vs [[fetal_alveolar_type1_spock2_transitional]]**: AT1 为 `SPOCK2+ SFTPC−`、已明确进入 AT1 程序并于 18–20 pcw 起分化、21–22 pcw 突出；本页是**其前体段**——`HOPX-LO`、`AGER` 仅低水平/渐进出现，且尚未 `+SPOCK2`[r1]。
- **与 AT2 的时序陷阱**: AT2 定义为 `SFTPC+ SFTPA+ NASPA+ ETV5+ SOX9−`（自 15 pcw 出现）；late-stalk 是在**关闭 AT2 marker** 之后才获得 `PDPN/AGER`，故 **`-SFTPC` 不能用于把 stalk 排除在肺泡谱系之外**[r1]。

## Annotation Pitfalls

- **「低表达」而不是「阴性」**：本页三个门控（`SOX9-LO`、`PDPN-LO`、`HOPX-LO`）是**丰度梯度**而非二值排除；在 10x 3′ 上 `SOX9` 的 dropout 会让 stalk 落到 tip 判据之外，也会让 tip 落到 stalk 判据之内 → 须以**同一时间窗内**的相对排序（SOX9 在 tip 的分布 vs stalk 的分布）而非硬阈值判型[r1]。
- **`HOPX` 不可作人 AT1 判据**：人类 `HOPX` 在 AT1 与 AT2 均表达（小鼠为 AT1 限制，见 [[at2_quiescent_wif1_hhip]] 记录）；故本页只用 `lo:HOPX` 作**过渡段**描述，不得用作成熟 AT1 门控[r1]。
- **跨物种坑点**：小鼠模型中 AT2/AT1 的分化**不如此贴 tip**；本文的「late-tip → late-stalk → AT1/AT2」在 tip 邻近完成，属人侧图谱特征，禁止用小鼠 stalk 的解剖位置与 marker 组合直接对标[r1]。
- **TEAD/Yap 只是 motif 富集**：`motif:TEAD` 是 scATAC 层面的**转录因子 motif 可及性富集**，不等于蛋白层 YAP 活性证据；注释中不得写为「YAP 激活态」[r1]。
- **年龄是主导驱动**：mid vs late 的差异**首先由周龄决定**（9–11 vs 15–22 pcw），故 mid-stalk 与 late-stalk 的 marker 比较应作为**时间序列**处理，不可读作两个并列细胞类型[r1]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Jeng, Q., Polanski, K., Dong, Z., Bolt, L., Richardson, L., Mamanova, L., Madissoon, E., Dwaraka, N. E., Williams, S., Lawrence, J. E. G., Wendisch, D., Du, P., Huang, N., Zhou, J., Rawlins, E. L., ... & Meyer, K. B. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主干 context**：[[human_fetal_lung_multiomic_atlas_he2022]]；梯度原则见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。
- **页面定位**：本页是「过渡段」而非终末类型；`granularity: cell_type` 记录其与 tip / airway progenitor 的**并列梯度位置**，mid/late 两个 substate 以时间轴记入同一页（未拆分，避免与 [[fetal_lung_airway_progenitor_cytl1_pcp4]] 的 S2 子集重复建页）[r1]。
- **`parent` 语义**：`epithelial_cell`（谱系祖先）；本文未做 stalk 的直接谱系追踪，故不指定更上级特异祖细胞[r1]。
- **`cl_id: null`**：胎肺 stalk 无 Cell Ontology 锚点；`EPCAM+` 上皮门控沿用 [[epithelial_cell]]。
- **待补**：`PDPN`/`AGER` 的**蛋白层**时序定量（HCR 已做部分验证），以及 TEAD/YAP 的扰动实验以检验 mid-stalk 命运的因果性；`AQP5` 出现的准确周龄窗口需更密集采样。