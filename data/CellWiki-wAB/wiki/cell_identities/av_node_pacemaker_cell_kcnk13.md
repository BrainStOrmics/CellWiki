---
id: av_node_pacemaker_cell_kcnk13
type: cell_identity
granularity: cell_type
title: Atrioventricular Node Pacemaker Cell (AVN_P_cell; HCN1/HCN4/CACNA1D + AVN-specific KCNK13; CACNA1G-negative)
aliases: [AVN_P_cell, AVN P cell, Atrioventricular node pacemaker cell, P cell (AV node), AVN_P]
cl_id: CL:0000746
parent: atrial_cardiomyocyte
confused_with: [san_pacemaker_cell_hcn1_tbx3, av_bundle_his_cell_gja5_kcnd2, cardiac_purkinje_fiber_cell_gja5_irx3, atrial_cardiomyocyte]
core_signature:
  rna:
    pos: [HCN1, HCN4, CACNA1D, KCNK13, GJC1, KCNJ5, TRPM3, FOXP2, TBX3, SHOX2, ISL1]
    neg: [CACNA1G, SCN5A, GJA5]
---

# Atrioventricular Node Pacemaker Cell

> 房室结（AVN）的**起搏细胞（P cell）**：与 [[san_pacemaker_cell_hcn1_tbx3]] 共享几乎同一套起搏/慢传导子程序（`HCN1`/`HCN4`、`CACNA1D`、`GJC1`、`KCNJ5`、`TRPM3`、`FOXP2`/`TBX3`/`SHOX2`/`ISL1`，`SCN5A` 低），但**缺少 SAN 特异的 `CACNA1G`(Cav3.1)** 并**特有 `KCNK13`**[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult — atrioventricular node, AVN)
- **RNA** (`10x Multiome snRNA-seq`): +HCN1[r1], +HCN4[r1], +CACNA1D[r1], +KCNK13[r1], +GJC1[r1], +KCNJ5[r1], +TRPM3[r1]
- **RNA** (`snRNA`, shared nodal TF program): +FOXP2[r1], +TBX3[r1], +SHOX2[r1], +ISL1[r1] —— 与 SAN P cell 共同的 nodal 转录调控（ATAC-open）[r1]
- **RNA** (`snRNA`, negative): **-CACNA1G**[r1] —— 与 SAN P cell 的关键分界；-SCN5A[r1], -GJA5[r1] —— 无工作肌快速上升支、无高速传导连接蛋白
- **Chromatin** (`snATAC`): motif:TBX3[r1], motif:SHOX2[r1], open:`ISL1`[r1] —— 与 SAN 同源的 nodal 开放区；P vs aCM 差异可及性同时回收 `CACNA1D`/`CACNA2D2`/`ISL1`/`TBX3`/`SHOX2`[r1]
- **GPCR repertoire** (`snRNA`): +AGTR1[r1] 等共享 nodal GPCR —— 与 SAN 共享的局部受体谱（**AGTR1** 由邻接 glia 的 `AGT` 供配体）[r1]
- **Ionotropic glutamate axis**: +GRIA3[r1], +GRIK1[r1], +GRIK2[r1], +GLS[r1] —— 与 SAN 中央核心同源的 **P→P 谷氨酸能信号**（见 [[cs_gating_nodal_glial_glutamatergic_axis]]）[r1]
- **Niche architecture** (作者自陈的差异): AVN + AV bundle 区室内 **P cells、AV_bundle cells、glia、FBs 与 `LYVE1+` 巨噬细胞混居，但无分层区室化**（`FB4_activated` 稀疏），与 SAN 的「核心–外周环」绝缘结构不同[r1] — 见 [[san_core_peripheral_source_sink_insulation]]
- **Glia contact**: 邻接 [[cardiac_glial_nc2_nfg_nxn_plp1]]（`PLP1+`、`AGTX`/`AGT`、`LAMA2`）；`PLP1+` 突起接触 `HCN1+` P cells 由免疫荧光确认（AV14、AH6）[r1]
- **Myeloid note**: 本文未在 SAN/AVN 的髓系细胞中检出 `GJA1`（connexin）表达，**与已发表小鼠 AVN 报道相反**[r1] — 见 [[contradictions]] 日志

## Distinguishing

- **vs [[san_pacemaker_cell_hcn1_tbx3]]**: **`CACNA1G`（SAN + / AVN −）** 与 **`KCNK13`（AVN + / SAN −）** 是双向箭头[r1]。两者共享 `HCN1/HCN4/CACNA1D/GJC1/KCNJ5` 与 `FOXP2/TBX3/SHOX2/ISL1`，故**不得**用起搏通道组合区分两个结，只能靠上述两个差异基因 + 结区解剖定位。
- **vs [[av_bundle_his_cell_gja5_kcnd2]]**: 房室束/希氏束细胞为 **`GJA5`(Cx40) 高表达 + `KCND2` + `CRNDE` + `CNTN5`** 的**高速传导**表型，与本页起搏表型相反[r1]；二者在 AVN 亚聚类中属**不同簇**，不可合并。
- **vs [[atrial_cardiomyocyte]]**: aCM 保留 `SCN5A`/`GJA1`/`NPPA` 与 `ALDH1A2`/`ROR2`/`SYNPR` 心房程序，P cell 三项缺失[r1]。
- **vs [[cardiac_purkinje_fiber_cell_gja5_irx3]]**: Purkinje 为 `GJA5`/`IRX3`/`KCNJ3`/`MYL4` 远端传导表型，转录组最接近 vCM，**无**起搏通道 `HCN1`/`CACNA1D` 组合[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`granularity: cell_type`**，`parent: atrial_cardiomyocyte`（AVN P cell 同样来自 aCM/vCM 簇的亚聚类[r1]）。`cl_id: CL:0000746` 为 cardiomyocyte 本体占位。
- **`CACNA1G` 阴性是本页与 SAN 的判别核心**，但它属**相对**阴性（差异表达），不是 SAN 侧的绝对开关；若未来在 AVN 检出低 `CACNA1G` 表达，应记为 dropout/深度问题而非否证。
- **AVN 无分层绝缘**：与 SAN 的「核心–外周环」相反，AVN + AV bundle 无区室化（`FB4_activated` 稀疏）[r1]；因此任何 SAN 侧的 source–sink 绝缘机制**不得**直接外推到 AVN。
- **髓系 `GJA1` 的跨物种冲突**：本图（人）SN 未在 SAN/AVN 髓系检到 `GJA1`，与既有小鼠 AVN 报道相反，已在 `contradictions.md` 登记，两说并存。
- **snRNA 偏置**：AVN 采样由 10x Multiome snRNA + snATAC 获得，`CACNA1G` 类钙通道为低表达转录本，须按 [[snrna_seq]] 的胞浆/低丰度检出偏置判读；`natriuretic peptide` 类程序在核内本就低。
- `KCNK13` 作 AVN 特异标记目前仅为本图谱的差异表达证据，**未有**蛋白层（IF/IHC）共染确认。