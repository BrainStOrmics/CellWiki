---
id: av_bundle_his_cell_gja5_kcnd2
type: cell_identity
granularity: cell_type
title: AV Bundle / His-Bundle Conduction Cell (GJA5/Cx40, KCND2, CRNDE, CNTN5, CACNA1D, KCNN2)
aliases: [AV_bundle_cell, AV bundle cell, His bundle cell, His-bundle conduction cell, AVB cell, AV bundle / His-bundle cardiomyocyte]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [av_node_pacemaker_cell_kcnk13, cardiac_purkinje_fiber_cell_gja5_irx3, san_pacemaker_cell_hcn1_tbx3, ventricular_cardiomyocyte]
core_signature:
  rna:
    pos: [GJA5, KCND2, CRNDE, CNTN5, CACNA1D, KCNN2]
    neg: [SCN5A, GJC1, HCN4]
---

# AV Bundle / His-Bundle Conduction Cell

> 房室束（AV bundle / His bundle）的**高速传导心肌细胞**：表型从「慢传导 + 起搏」切换到 **`GJA5`(Cx40) 高表达、`KCND2`(Kv4.2)、`CRNDE`、`CNTN5`** 的快传导程序，同时保留 `CACNA1D`(Ca²⁺ 通道) 与 `KCNN2`(SK2 小电导钾通道)[r1]。在房室结区的亚聚类中，它是与 P cells 并列的**独立簇**，并**定位于 AV bundle 解剖结构**内[r1]。

## Contexts

### Homo sapiens · Heart (normal, adult — atrioventricular junction / AV bundle)
- **RNA** (`10x Multiome snRNA-seq`): +GJA5[r1], +KCND2[r1], +CRNDE[r1], +CNTN5[r1], +CACNA1D[r1], +KCNN2[r1]
- **RNA** (`snRNA`, 起搏子程序的丢失): -GJC1[r1], -HCN4[r1]（以及 `HCN1` 的缺失）—— 与邻接 [[av_node_pacemaker_cell_kcnk13]] 的**慢耦联 + 相位 4 起搏**程序相反；该表型**属于传导而非起搏**[r1]
- **Chromatin** (`snATAC`): 与 P cells/aCM 的差异可及性同时回收 `CACNA1D`/`CACNA2D2`/`ISL1`/`TBX3`/`SHOX2`（CCS 共享的 nodal/传导开放程序）[r1]
- **Anatomical localization**: 局限于 **AV bundle 结构**；cell2location 去卷积显示 AVN 区室内的 AV bundle 细胞与 P cells、glia、FBs 与 `LYVE1+` 巨噬细胞混居，**无 SAN 式的分层区室化**[r1] — 见 [[cell2location_spatial_deconvolution_nmf]] 与 [[san_core_peripheral_source_sink_insulation]]
- **Niche**: 与 `FB4_activated` 的接触稀疏（与 SAN 核心不同）；邻接 [[cardiac_glial_nc2_nfg_nxn_plp1]] 的 `PLP1+` 突起[r1]
- **GWAS openness enrichment**: 心室性状（**QRS**、收缩功能、**QT**）的开放染色质富集覆盖 **vCM / aCM / CCS**（含本细胞所在的传导系统区室）；而**起搏性状（RR 间期、HR 反应/恢复）只落在 P cells + aCMs**，不含 AV bundle 细胞[r1] — 见 [[ccs_gwas_open_chromatin_pacemaker_enrichment]]

## Distinguishing

- **vs [[av_node_pacemaker_cell_kcnk13]]**: P cell 侧为 `+HCN1 +HCN4 +GJC1 +KCNK13 -CACNA1G` 的**起搏 + 慢耦联**；本页为 `+GJA5 +KCND2 +CRNDE +CNTN5 -HCN4 -GJC1` 的**快传导**[r1]。二者由 AVN 亚聚类分离为不同簇，**不得**把「HCN4+」当作房室结区的统一标记。
- **vs [[cardiac_purkinje_fiber_cell_gja5_irx3]]**: 两者同为 `GJA5+` 快传导，但 Purkinje 为 **`IRX3 + KCNJ3 + MYL4`**、转录组最接近 vCM、且**以心尖（AX）最丰富**；本页为 `KCND2 + CRNDE + CNTN5` 且定位于 AV bundle[r1]。`GJA5` 是两者**共享**的传导连接蛋白——单用 `GJA5` 无法区分 AV bundle 与 Purkinje。
- **vs [[ventricular_cardiomyocyte]]**: 本页 `parent` 挂 ventricular_cardiomyocyte（CCS 簇由 vCM 簇亚聚类得到[r1]），但工作肌程序（`MYL2`/`IRX3`/`HEY2`、`SCN5A`、`NPPA`）被显著下调；**不要**依据泛心室 patterning 基因保留判其为 vCM。
- **vs [[san_pacemaker_cell_hcn1_tbx3]]**: SAN P cell 为 `CACNA1G+`、`GJC1+`、`HCN1+`；本页 `GJA5` 高、`HCN4`/`GJC1` 低[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **`granularity: cell_type`**，`parent: ventricular_cardiomyocyte`（按 manifest 指定；CCS 簇由 vCM/aCM 亚聚类产生[r1]），**non-disease normal adult heart only**；无疾病对照。
- **希氏束 vs 束支的解剖细分未做**：本文的 `AV_bundle` 簇合并了 AV bundle 结构内的细胞，**未**单独解析希氏束与左/右束支；因此「His-bundle」在 `aliases` 中作为同义名使用属**解剖结构近似**，不是已分辨的独立亚型。
- **传导速度本身未测**：`GJA5`/`KCND2` 只是「快传导表型」的分子代理，本文未做电生理或 connexin 蛋白定量；写「fast-conducting」时须注明这是**分子表型推断**。
- **`CRNDE` 是 lncRNA**：在 snRNA-seq 中属核内富集转录本，按 [[snrna_seq]] 的核内偏置其读数相对稳定，但**不宜**作跨平台（scRNA-seq/Visium）判据。
- **CCS 完整采样局限**（作者自陈）：传导系统采样不充分，`AV_bundle` 簇的丰度**不代表**真实解剖占比；空间定位依赖 cell2location 去卷积（Visium 每 spot ~7 核）。
- 髓系 `GJA1` 的跨物种冲突（本文人源 SAN/AVN 髓系无 `GJA1` vs 已发表小鼠 AVN 报道）已登记于 `contradictions.md`，本页不据此下结论。