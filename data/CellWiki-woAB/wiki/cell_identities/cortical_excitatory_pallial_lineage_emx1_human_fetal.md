---
id: cortical_excitatory_pallial_lineage_emx1_human_fetal
type: cell_identity
granularity: lineage
title: Human Fetal Pallial Excitatory Lineage (EMX1+; radial glia → IPC → neuroblast → neuron; cell-cycle loops with inside-out maturation gradient; minor RELN+ Cajal–Retzius branch)
aliases: [EMX1+ pallial excitatory lineage, Human fetal neocortical excitatory lineage, Human cortical excitatory pseudolineage, EMX1 lineage]
cl_id: null
parent: cortical_excitatory_pseudolineage
confused_with: [forebrain_gabaergic_radial_glia_dlx2_human_fetal, forebrain_gabaergic_lineage, neuroblast_nhlh1_human_developing, neuronal_ipc_human_developing]
core_signature:
  rna:
    pos: [EMX1, EOMES, NHLH1, NEUROD4, INA]
    lo: [GADD45B, TTR]
    neg: [DLX2, GAD1, GAD2, FOXG1]
---

# Human Fetal Pallial Excitatory Lineage (EMX1+)

> 人类胎儿背侧端脑（pallium）兴奋性神经元谱系：`EMX1+`、`DLX2−`；由 `radial glia → IPC → neuroblast → neuron` 组成，**每一层都形成细胞周期环（cell-cycle loop）**，环上带有**由内向外（inside-out）的成熟梯度**（老细胞在环的周边）。含一条**次要的 RELN+ Cajal–Retzius 分支**。

## Contexts

### Homo sapiens · Telencephalon (pallium, fetal 5.5–14 p.c.w.)
- **RNA** (`10x Chromium 3' scRNA-seq`, 26 embryos / 1.67M cells): +EMX1[r1], +EOMES[r1], +NHLH1[r1], +NEUROD4[r1], +INA[r1], -DLX2[r1], -GAD1[r1], -GAD2[r1], -FOXG1[r1]
- **集成策略**：**Scanorama 按 p.c.w. 分别校正** + **scVI 跨年龄校正**（作者自陈该谱系**批次效应最强**，须双策略处理）[r1]
- **四级流水线**：`radial glia → intermediate progenitor (IPC) → neuroblast → neuron`，四级各自形成**细胞周期环**——即每一级的簇都沿 cell-cycle 弧线排列而**不是**离散类型[r1]
- **环上的成熟梯度（inside-out maturation gradient）**：**更老的细胞位于 cell-cycle loop 的周边（periphery）**，新生的细胞位于 loop 内侧 ——「within-loop 位置」可读出成熟度[r1]
- **IPC 的 S 期更长**：兴奋性谱系 IPC 的 **S phase 比 radial glia 更长**[r1]
- **RNA velocity 量级**：**晚期 radial glia / glioblasts 的 velocity 幅值更高**（外周推进更快）[r1]
- **保守的时间程序（early vs late）**[r1]：
  - **late（晚期）**：+FABP7, +POU3F2, +HTRA1
  - **early（早期）**：+GADD45B, +TTR, +DDIT4, +LEF1
  - **`POU3F2`/`POU3F3`** 促进 **`SATB2+` 上层（upper-layer）神经元**的产生（见 [[radial_glia_late_early_human_fetal_program]]）
- **72 基因分化程序**：`INA`, `STMN2`, `SNAP25`, `BCL11B` 等在 late-G1/early-S 的命运决定点被激活，用于区分 neuron-like vs radial-glia-like IPC（见 [[g1_to_s_ipc_fate_decision_umi_and_72_gene_program]]）
- **次要分支：`RELN+` Cajal–Retzius 谱系** —— 独立小簇，位于 pallium 边缘（边缘区来源），与主流水线分叉[r1]
- **最上游**：[[radial_glia_neurogenic]] 型区域化 radial glia；放射性胶质→胶质母细胞的时间波见 [[radial_glia_to_glioblast_switch_timing_cascade]]
- **Spatial** (`EEL FISH` 440-gene; `10x Visium` 8 sections): 层状/inside-out 分布于解剖层片中可复现[r1]（见 [[eel_fish_spatial]]）

## Distinguishing

- **vs [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]**：本页 `+EMX1`、`-DLX2/-GAD1/-GAD2`、`-FOXG1`；DLX2+ 谱系恰为其镜像（`+DLX2`、`+FOXG1`、`-EMX1`）[r1]。这是端脑内最硬的一条分界。
- **vs [[forebrain_gabaergic_lineage]]（小鼠胚胎）**：人 DLX2+ 谱系在本图谱中**未检出 `NHLH1`**；本页属正常执行 `NHLH1` 泛神经母细胞程序的一支（见 [[neuroblast_nhlh1_human_developing]]）[r1]。
- **vs [[cortical_excitatory_pseudolineage]]（小鼠 E11–E18）**：小鼠为 `Emx1 → Eomes → Tbr1 → Satb2` 的**单向时序级联**；人侧为**带细胞周期环的四级流水线 + inside-out 成熟梯度**，并额外解析出 `POU3F2/3` 与 `SATB2+` 上层程序的耦合[r1]。
- **vs [[neuronal_ipc_human_developing]] / [[neuroblast_nhlh1_human_developing]]**：这些是本谱系中的**中间级**（IPC、neuroblast），本页为其上游谱系页；IPC 的 fate decision 与 neuroblast 的 SVZ 定位分别见各自页面[r1]。
- **vs 小鼠 `basal radial glia`（bRG）**：作者以 **728 DEG 的 late RG/glioblast 程序**（`TNC`/`HOPX`/`FAM107A`）**重新解释** 经典 bRG marker —— 即 bRG 的「独立类型」定位在本数据中不成立[r1]（见 [[radial_glia_late_early_human_fetal_program]]）。

## Annotation Pitfalls

- **细胞周期环 ≠ 亚型**：四级流水线的簇沿 cell cycle 弧排布；若按簇号切分会造出伪亚型。判读须沿**环上位置**（成熟度）而非簇号[r1]。
- **`EMX1+` 不等于「新皮层」**：`EMX1` 是背侧端脑（pallium）程序；`RELN+` Cajal–Retzius 分支亦为 pallial 来源但**不属主流水线**，不得合并入上层/深层神经元计数[r1]。
- **强批次效应会伪造时间梯度**：作者明确该谱系批次效应最强；**未做 Scanorama（per-p.c.w.）+ scVI（跨龄）双校正**的比较会混淆 batch 与 maturation[r1]。
- **早期 marker 的方向易读反**：`GADD45B`, `TTR`, `DDIT4`, `LEF1` 为 **early**（不是 late）；把 `TTR` 当作脉络丛污染是常见错误（脉络丛为 `TTR/FOLR1`，需联合 `FOLR1` 排除）[r1]。
- **`POU3F2/3` 与分层**：作者以体外/相关性证据称其**促进** `SATB2+` 上层神经元；属功能假说线索，非本图谱的因果实验[r1]。
- **`HOPX/FAM107A/TNC` 不是 bRG 专属**：本图谱将其解释为更宽的 **late RG/glioblast 程序**；以 `HOPX+` 单标挑 bRG 会误收大量晚期 radial glia/胶质母细胞[r1]。
- **采样与解剖 caveat**：[r1] 自陈时间取样不均、13–14 p.c.w. 覆盖不全、粗解剖跨神经解剖边界 —— 跨 p.c.w. 比较须分层。
- **RNA velocity 幅值 ≠ 速率定量**：late RG/glioblast 的 velocity 幅值更高，为相对量，不可跨级别直接比较速率数值[r1]。

## References

- [r1] Braun, E., Schmitz-Abe, K., Hanchard, R., Cha, E. H., Lee, E., Kang, H., ... & Walsh, C. A. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science, 382(6667), eadf1226. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 41.7

## Notes

- 主 context 页：[[braun2023_first_trimester_human_brain_atlas]]。
- **`parent = cortical_excitatory_pseudolineage`**：跨物种（人↔小鼠）谱系层借用；小鼠级联的 `Emx1 → Eomes → Tbr1 → Satb2` 与本页的人四级流水线**不分子等价**，仅为同名谱系锚定。
- **`cl_id` 置 null**：本页为**谱系级**页面（人胎儿 pallial 兴奋性谱系），`CL:0002609` 在 bundled Cell Ontology 表中不可解析（L1 `unknown_cl_id`），故不借用；本体锚定改由 `parent = cortical_excitatory_pseudolineage`（该页 `cl_id: CL:0002609`）承担。
- **粒度**：本页 `granularity: lineage`，其下另有 [[neuroblast_nhlh1_human_developing]]、[[neuronal_ipc_human_developing]]、[[immature_neuron_migrating_human_fetal]] 三个状态级单页；`RELN+` Cajal–Retzius 分支暂未单建页。
- 待补：`RELN+` Cajal–Retzius 分支的独立 marker 面板与层定位；inside-out 梯度的定量（loop 位置 vs 出生时间）；`POU3F2/3` 的功能验证。