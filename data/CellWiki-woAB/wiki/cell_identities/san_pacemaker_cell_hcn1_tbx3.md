---
id: san_pacemaker_cell_hcn1_tbx3
type: cell_identity
granularity: cell_type
title: Sinoatrial Node Pacemaker Cell (SAN_P_cell; HCN1/HCN4/CACNA1D/CACNA1G/GJC1/KCNJ5/TRPM3/CLIC5; FOXP2/TBX3/SHOX2/ISL1; SCN5A-repressed)
aliases: [SAN_P_cell, SAN P cell, Sinoatrial pacemaker cell, Pacemaker cell (SAN), P cell (sinoatrial node), SAN_P]
cl_id: CL:0000746
parent: atrial_cardiomyocyte
confused_with: [av_node_pacemaker_cell_kcnk13, av_bundle_his_cell_gja5_kcnd2, cardiac_purkinje_fiber_cell_gja5_irx3, atrial_cardiomyocyte, cardiac_glial_nc2_nfg_nxn_plp1]
core_signature:
  rna:
    pos: [HCN1, HCN4, CACNA1D, CACNA1G, GJC1, KCNJ5, TRPM3, CLIC5, FOXP2, TBX3, SHOX2, ISL1]
    neg: [SCN5A, GJA1, NPPA]
---

# Sinoatrial Node Pacemaker Cell

> 人类窦房结（SAN）的**起搏细胞（P cell）**：以**相位 4 起搏电流**（`HCN1`/`HCN4`）与**钙钟驱动的 Ca²⁺ 介导去极化上升支**（`CACNA1D`，加 SAN 特异的 `CACNA1G`/Cav3.1）取代肌膜 Na⁺ 快速上升支——因此**`SCN5A` 被 TBX3 抑制而阴性**，同时**`GJA1`(Cx43) 缺失、改用 `GJC1`(Cx45) 慢耦联**。转录调控由 `FOXP2`/`TBX3`/`SHOX2`/`ISL1`（ATAC 开放）承担[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult — sinoatrial node, SAN)
- **RNA** (`10x Multiome snRNA-seq`): +HCN1[r1], +HCN4[r1], +CACNA1D[r1], +CACNA1G[r1], +GJC1[r1], +KCNJ5[r1], +TRPM3[r1], +CLIC5[r1]
- **RNA** (`snRNA`, further ionic/minor apparatus): +KCNN2[r1], +TRPC4[r1], +TRPM7[r1], +PKD2[r1], +MCOLN2[r1], +MCOLN3[r1], +ANO6[r1]
- **RNA** (`snRNA`, suppressed / negative): -SCN5A[r1], -GJA1[r1], -NPPA[r1] —— 三者均被 TBX3 程序压低的**心房工作肌程序**，是 P cell 与 [[atrial_cardiomyocyte]] 的核心分界[r1]
- **RNA** (`snRNA`, ionotropic glutamate machinery): +GRIA3[r1], +GRID2[r1], +SLC1A3[r1], +GLS[r1], +SLC38A1[r1] —— 与 [[cardiac_glial_nc2_nfg_nxn_plp1]] 供应的谷氨酰胺构成 **P→P 谷氨酸能信号轴**（见 [[cs_gating_nodal_glial_glutamatergic_axis]]）[r1]
- **Chromatin** (`snATAC`, differential vs aCM): open:`CACNA1D`[r1], open:`CACNA2D2`[r1], open:`ISL1`[r1], open:`TBX3`[r1], open:`SHOX2`[r1]; motif:FOXP2[r1], motif:TBX3[r1], motif:CREB5[r1], motif:PRDM6[r1]
- **GWAS openness enrichment**: 起搏相关性状（**RR 间期**、心率反应/恢复）的开放染色质富集**只落在 P cells + aCMs**，而心室性状（QRS、收缩功能、QT）在 vCM/aCM/CCS 广泛开放[r1] — 见 [[ccs_gwas_open_chromatin_pacemaker_enrichment]]
- **GPCR / 受体 repertoire**: +ADRB1[r1], +ADRB2[r1], +CHRM2[r1], +AGTR1[r1], +GLP1R[r1], +TRPV1[r1] —— α/β-肾上腺素能、胆碱能、局部肾素–血管紧张素（配体由邻接 glia 供 `AGT`）、GLP-1 与辣椒素受体[r1]
- **Druggability (`drug2cell`)**: `HCN1`/`HCN4`（ivabradine）、`CACNA1D`/`CACNA1G`/`CACNA1C`（含抗癫痫药 perampanel，可作用于 AMPA 受体）、`TRPV1`、`ADRB1`/`ADRB2`、`CHRM2`、`GLP1R`、`AGTR1` 均为 P-cell 评分前列靶点[r1] — 见 [[drug2cell_druggable_target_scoring]]
- **Functional validation** (`hiPSC-CM`): `HCN4`/`HCN1`/`GLP1R` 的 mRNA + 免疫荧光均检出；**liraglutide（GLP-1 类似物）缩短 peak-to-threshold 时间（正性变时）**，**ivabradine 增大 Pk2Pk（负性变时）**——两条非心脏经典变时通路在 P cell 上有直接功能读出[r1]
- **Spatial / niche**: 位于 SAN **中央核心**，与 [[cardiac_activated_fibroblast_fb4_postn]]、[[cardiac_glial_nc2_nfg_nxn_plp1]] 共处核心层，被 `LYVE1+` 巨噬细胞 + 其他成纤维细胞（含 basal FB2）构成的**外周环**绝缘（见 [[san_core_peripheral_source_sink_insulation]]）[r1]
- **Cell–cell wiring** (`CellPhoneDB`, region-restricted on colocalized states): 接收 glia 的 `NRXN1`/`NRXN3` → P-cell `NLGN1`/`ADGRL1`/`ADGRL3`/`DAG1`/`CLSTN1`[r1]；`LAMA2` → `ADGRG6`[r1]；`AGT` → `AGTR1`[r1]；glia 的 `TGFB2` → 邻接 FB4 的 `TGFBR1`/`TGFBR3`[r1]
- **Direct-contact evidence**: 免疫荧光显示 `PLP1+` 胶质突起**贴附 `HCN1+` P cell**（供体 AV14、AH6）[r1]

## Distinguishing

- **vs [[av_node_pacemaker_cell_kcnk13]]**: 两者共享 `HCN1/HCN4`、`CACNA1D`、`GJC1`、`KCNJ5`、`SCN5A` 低表达这一整套**房室结/窦房结共享的起搏子程序**[r1]；鉴别靠 **`CACNA1G`（SAN 阳性、AVN 阴性）** 与 **`KCNK13`（AVN 特异）**[r1]。仅凭 `HCN4+` 无法区分两者。
- **vs [[atrial_cardiomyocyte]]**: aCM 为 `+ALDH1A2 +ROR2 +SYNPR` 并保留 `SCN5A`/`GJA1`/`NPPA` 的工作肌程序；P cell 为 **`-SCN5A -GJA1 -NPPA`** + `+HCN1 +CACNA1D +GJC1`[r1]。注意 P cell 是从 aCM/vCM 簇**亚聚类而来**，两者在泛心肌肌节程序上仍共享。
- **vs [[av_bundle_his_cell_gja5_kcnd2]]**: 房室束细胞以 `GJA5`(Cx40) 高速传导 + `KCND2` 为特征，**不是**起搏表型[r1]；见其页。
- **vs [[cardiac_glial_nc2_nfg_nxn_plp1]]**: glia 虽在 SAN 核心共定位，但为 `PLP1+` 神经嵴胶质、无肌节/HCN 程序；P cell 一侧的 `NRXN1/3` 配对受体（`NLGN1` 等）是**受体侧**而非配体侧[r1]。
- **通道组合 ≠ 单一标记**：`HCN4+` 是常用起搏标记，但在本图谱的判别力来自组合 `+HCN1 +CACNA1D +CACNA1G +GJC1 -SCN5A -GJA1`；单用 `HCN4` 会同时捕获 AVN P cell 乃至部分 CCR 细胞[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`granularity: cell_type`**，`parent: atrial_cardiomyocyte`（P cell 由 aCM 簇亚聚类得到[r1]）。`cl_id: CL:0000746` 借用 cardiomyocyte 本体占位，**不**断言存在 SAN-specific CL 术语。
- **本页属 `cells_a` 批次的 SAN 主细胞页**；AVN P cell、AV_bundle、Purkinje 各自成页，SAN 与 AVN 的 **P cell 共享子程序**不得跨页互相删除。
- **组织学局限**：本图谱的 SAN 采样来自传导功能正常（正常 ECG）的移植供体，**无心律失常/病态窦房结病变**对照；因此 `TBX3`/`HCN1` 程序在病变中的变化不可从本文读出[r1]。
- **`ICNS` 自主神经元在 snRNA-seq 中缺失**（丰度极低）[r1]，故 P cell 的自主神经**输入**侧（RAGP 的 `NGFR`/`NTRK1` 神经元、`SLC18A3`/`SLC5A7`）只能由 Visium RAGP spots 的泛神经元评分（`PRPH`/`NEFL`/`NEFM`/`NEFH`）推断，图上的 `ADRB1`/`CHRM2` 受体侧证据不等同于「已见神经元接触」。
- **Visium 空间分辨率限制**：spots 平均含 **~7 个核**，P cell 与 glia/FB4 的「共定位」依赖 cell2location 去卷积 + NMF niched factor，而非单核级原位（见 [[cell2location_spatial_deconvolution_nmf]]）。
- **GWAS 读法是开放染色质富集，非因果**：RR/HR 性状在 P cell + aCM 的开放区富集为基因集信号，不等于该位点在 P cell 中功能验证。
- `drug2cell` 评分为**靶点–表达–药物三元组打分**（ChEMBL drug–target + ATC class + trial phase），非活性验证；liraglutide/perampanel 的变时效应仅由 hiPSC-CM 层面（非同源 SAN 细胞）的 Pk2Pk/peak-to-threshold 读出支持[r1]。