---
id: cardiac_purkinje_fiber_cell_gja5_irx3
type: cell_identity
granularity: cell_type
title: Cardiac Purkinje Fiber Conduction Cell (GJA5, IRX3, KCNJ3, MYL4; elevated CACNA1E/CACNA1B; apex-enriched)
aliases: [Purkinje fiber cell, Purkinje cell (cardiac), Purkinje cardiomyocyte, PF cell, Purkinje conduction cell, Purkinje_fiber]
cl_id: CL:0002068
parent: ventricular_cardiomyocyte
confused_with: [av_bundle_his_cell_gja5_kcnd2, av_node_pacemaker_cell_kcnk13, san_pacemaker_cell_hcn1_tbx3, ventricular_cardiomyocyte, neuronal_cell]
core_signature:
  rna:
    pos: [GJA5, IRX3, KCNJ3, MYL4, CACNA1E, CACNA1B]
    neg: [HCN4, GJC1, NPPA]
---

# Cardiac Purkinje Fiber Conduction Cell

> 远端传导系统的**浦肯野纤维细胞**：`GJA5`(Cx40) 高表达的快传导表型之上叠加 **`IRX3`、`KCNJ3`(GIRK1)、`MYL4`**，并**升高 `CACNA1E`/`CACNA1B`**（R 型 / N 型 Ca²⁺ 通道）[r1]。在捕获的两种解剖来源（**AVN 区 + 心尖 AX**）中，**以心尖最丰富**，且**转录组最接近 vCM**（在全部 CCS 状态中）[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult — apex AX, and AVN region)
- **RNA** (`10x Multiome snRNA-seq`): +GJA5[r1], +IRX3[r1], +KCNJ3[r1], +MYL4[r1], +CACNA1E[r1], +CACNA1B[r1]
- **RNA** (`snRNA`, 相对 vCM 的极化): 相较工作肌心室细胞，`CACNA1E`/`CACNA1B`（非典型 Ca²⁺ 通道）**升高**，是 Purkinje 与 [[ventricular_cardiomyocyte]] 的差异轴之一[r1]
- **RNA** (`snRNA`, 起搏程序的缺失): -HCN4[r1], -GJC1[r1] —— 无 P cell 式的相位 4 起搏/慢耦联程序；本细胞为**快传导**而非起搏[r1]
- **Anatomical distribution**: **心尖（AX）最丰富**，AVN 区亦有分布[r1]；cell2location 去卷积 + H&E 手工解剖注释给出该区域定位（见 [[cell2location_spatial_deconvolution_nmf]]）
- **Transcriptomic proximity**: 在 CCS 各状态中**转录组最接近 vCM**[r1] —— 故其「传导身份」是**在心室工作肌程序之上的偏移**，不是工作肌的对立物
- **GWAS openness enrichment**: 心室性状（**QRS**、收缩功能、**QT**）的开放染色质富集覆盖 **vCM / aCM / CCS**；而**起搏性状（RR 间期、HR 效应）只落在 P cells + aCMs**（不含 Purkinje）[r1] — 见 [[ccs_gwas_open_chromatin_pacemaker_enrichment]]
- **Niche**: 在两个采样来源（AVN 区 / 心尖）中均无 SAN 式分层绝缘；邻接 [[cardiac_glial_nc2_nfg_nxn_plp1]] 环境（AVN 侧）[r1]

## Distinguishing

- **vs [[av_bundle_his_cell_gja5_kcnd2]]**: 两者均为 `GJA5+` 快传导，但本页为 `IRX3 + KCNJ3 + MYL4`、**心尖富集**；AV bundle 细胞为 `KCND2 + CRNDE + CNTN5`、**AV bundle 结构内局限**[r1]。`GJA5` 是共享项，**不可**单用。
- **vs [[av_node_pacemaker_cell_kcnk13]] / [[san_pacemaker_cell_hcn1_tbx3]]**: P cell 为 `+HCN1 +HCN4 +CACNA1D +GJC1` 起搏表型；本页 `HCN4`/`GJC1` 低而 `GJA5`/`IRX3` 高[r1]。两者**不得**用 `HCN4` 反向把 Purkinje 归入起搏细胞。
- **vs [[ventricular_cardiomyocyte]]**: 本页 `parent` 挂 ventricular_cardiomyocyte，且转录组最接近 vCM[r1]；差别在于 `GJA5`/`KCNJ3`/`MYL4` 升高与 `CACNA1E`/`CACNA1B` 的偏向。`IRX3` **不是**判别基因（vCM 同样表达 `IRX3`/`IRX5`/`IRX6`）——需组合判读。
- **vs [[neuronal_cell]] / 传导相关神经胶质**: 本页保留心肌肌节/钙程序（`TTN`/`TNNT2`/`RYR2` 类），不含神经胶质 `PLP1`/`NRXN1`；传导系统簇群与 NC 簇（`NRXN1+ NRXN3+ KCNMB4+`）**不得**合并。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`granularity: cell_type`**，`parent: ventricular_cardiomyocyte`；`cl_id: CL:0002068`（Purkinje fiber 本体术语）。
- **「心尖富集」是区域取样内的比例**：8 个采样区（LV/RV/LA/RA/AX/SP/SAN/AVN）中的 AX 与 AVN 两处贡献了本簇[r1]；缺**完整的束支/浦肯野网**采样（作者自陈传导系统采样不足），故心尖丰度不等于全传导网分布。
- **`IRX3` 的判别力有限**：心室工作肌亦表达 `IRX3`；把 `IRX3+` 读作 Purkinje 会系统性误注 vCM。判别须用 `GJA5` + `KCNJ3` + `MYL4` 组合 + AX 定位。
- **`CACNA1E`/`CACNA1B` 升高**目前为相对差异表达（vs vCM），**无蛋白层验证**；Ca²⁺ 通道在 snRNA-seq 中属低丰度转录本。
- **功能性证据缺如**：本文未对 Purkinje 细胞做电生理或 connexin 蛋白定量；「fast-conducting」是**分子表型推断**（`GJA5` 高表达）。
- 与 AV bundle 细胞的 `GJA5` 共享意味着「`GJA5+` 传导细胞」是**伞式**读法；任何下游 GWAS/互作分析若按 `GJA5+` 分组须先按本页与 AV bundle 页分开。
- 髓系 `GJA1` 的跨物种冲突（本文人源 SAN/AVN 髓系无 `GJA1` vs 已发表小鼠 AVN 报道）已登记于 `contradictions.md`。