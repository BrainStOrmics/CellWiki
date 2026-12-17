---
id: crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center
type: cell_identity
granularity: cell_state
title: CXCL13+ Conventional CD4+/CD8+ Activated-Exhausted T Cell — Tumor-Center, Outside TLS (PDCD1+ TOX+ LAG3+ HAVCR2+; MMRd-Enriched)
aliases: [CXCL13+ T cell (Pelka 2021), CXCL13+ activated/exhausted T cell CRC, CXCL13+ conventional CD4/CD8 T cell, CRC tumour-center CXCL13+ T cell, c-TNI CXCL13+ cluster]
cl_id: CL:0002054
parent: cd8_t_cxcl13_exhausted_effector
confused_with: [cd4_t_cxcl13_th1_tfh_mixed, cd8_t_cxcl13_exhausted_effector, crc_pdcd1_gamma_delta_like_t_cell_mmrd, cd4_t_tfh_ifng_th1]
core_signature:
  rna:
    pos: [CXCL13, PDCD1, TOX, LAG3, HAVCR2]
    neg: [FOXP3, CXCR5]
---

# CXCL13+ Conventional CD4+/CD8+ Activated-Exhausted T Cell — Tumor-Center, Outside TLS

> 结直肠癌肿瘤**实质内部**（tumor center）的 `CXCL13+ PDCD1+ TOX+ LAG3+ HAVCR2+` 常规 αβ T 细胞（CD4+ 与 CD8+ 两臂）：由共识 NMF 程序 **pTNI18**（`CXCL13`/`PDCD1`/`TOX`）定义，在 **TCRαβ 中活性最高、在 γδ-like T 细胞中为中等**；**MMRd 富集**，紧邻癌细胞分布，且**明确位于 TLS 之外**——TLS 内的 `CXCL13` 信号来自 `CD3E−` 网状细胞而非 T 细胞[r1]。

## Contexts

### Homo sapiens · Colorectum (CRC / treatment-naive; MMRd-enriched)
- **RNA** (`10x 3′ droplet scRNA-seq`, 371,223 high-quality cells; 34 MMRd + 28 MMRp patients, fresh untreated primary CRC + adjacent normal): +CXCL13[r1], +PDCD1[r1], +TOX[r1], +LAG3[r1], +HAVCR2[r1]
- **Program definition** (`consensus NMF`): **pTNI18** = `CXCL13` + `PDCD1` + `TOX`；程序活性在 **TCRαβ 中 high、在 TCRγδ-like 中 moderate** —— 即 pTNI18 是跨两臂共享的程序，不是单一簇专属标记[r1]
- **Enrichment direction**: **MMRd-enriched** cluster（与 [[crc_pdcd1_gamma_delta_like_t_cell_mmrd]] 同为 MMRd 侧富集；相反方向的 MMRp 富集群为 [[crc_il17_t_cell_mmrp_enriched]]）[r1]
- **Cytolytic / exhaustion acquisition**: MMRd 侧 T/NK 获得细胞毒（`GNLY`, `GZMB`, `PRF1`）与耗竭（`PDCD1`, `TOX`, `LAG3`, `HAVCR2`）基因，本簇是后者的主要载体[r1]
- **Compartment / abundance**: 在 **MMRd 肿瘤实质中广泛丰富（abundant throughout）**，紧邻癌细胞（in close proximity to carcinoma cells）[r1]
- **Spatial — outside TLS**: **scRNA-seq 未取到侵袭边界**（invasiveness-限定的取样安全/纯度考虑）与 `CD3E` 的区分使 TLS 判定必须靠成像：TLS 位于**侵袭边界**，其 `CXCL13` 主要来自 **`CD3E−` 网状细胞**（stromal/FDC-like）；本簇是**肿瘤中心、无生发中心**的 `CXCL13+` T 细胞群[r1]
- **Nearest-neighbour evidence** (`RNA ISH for CXCL13 / CD3E`; IF): 成像验证 `CXCL13+` 与 `CD3E+` 共定位的 T 细胞分布于肿瘤实质而非边界 TLS[r1]
- **Hub participation**: 本簇的 pTNI18 与 **Hub 6** 的 ISG/MHCII 恶性–髓系程序共变（见 [[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]）[r1]

## Distinguishing

- **vs [[cd8_t_cxcl13_exhausted_effector]]（TNBC 队列的同名状态）**: 二者共享 `CXCL13/PDCD1/TOX/LAG3/HAVCR2` 核心，但该页为**乳腺癌 + 抗 PD-L1/紫杉醇**队列的 **CD8 单一臂**、可解耗竭的 effect 极；本页为 **CRC 队列的 CD4/CD8 混合常规 T 细胞**（程序级定义），且本页不含治疗扰动。**不得互认簇名**：比较须回到 marker 与程序活性[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（TNBC 的 CXCL13+ CD4）**: 该页为 `CXCR5+ BHLHE40+ TOX2+` 的 **Th1/Tfh 混合** CD4 状态，并参与 TLS 样环路；本页的 CXCL13+ T 细胞**明确在 TLS 之外**、以 `PDCD1/TOX/LAG3/HAVCR2` 耗竭程序与 pTNI18 定义，**未**以 `CXCR5` 作门控[r1]。
- **vs TLS 内 CXCL13 来源（`CD3E−` 网状细胞）**: 判 TLS 内的 `CXCL13` 不能算作本簇 —— 须以 `+CD3E` 确认 T 细胞身份；阴性 `CD3E` 的 `CXCL13+` 网状细胞属 stromal/FDC 侧[r1]。
- **vs [[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]**: 两者共享 pTNI18/pTNI16 与 MMRd 富集方向，但 γδ-like 臂的 pTNI18 活性为**中等**，且需以 TCRγδ 样特征与 `CD4/CD8` 常规臂区分；本页是**常规 αβ CD4+/CD8+** 臂[r1]。
- **vs [[crc_il17_t_cell_mmrp_enriched]]**: 后者为 **MMRp 富集**、参与 Hub 3（炎症–髓系–嗜中性粒细胞招募）、`IL17+`；本页为 MMRd 富集、参与 Hub 6（IFNγ–CXCR3 正反馈）[r1]。

## Annotation Pitfalls

- **TLS 内 `CXCL13` ≠ 本簇**: TLS 的 `CXCL13` 主体是 `CD3E−` 网状细胞；以 `CXCL13` 单基因判「TLS 内 T 细胞」会系统性误纳 stromal 信号。必须 `+CD3E` 复合门控[r1]。
- **`CXCL13` 低丰度转录本易 dropout**: 单细胞阴性不足以排除本簇；应以 pTNI18（`CXCL13`+`PDCD1`+`TOX`）**程序活性**而非单基因 call 作判据[r1]。
- **程序 ≠ 簇**: pTNI18 是 **consensus NMF 程序**，跨 TCRαβ（high）与 γδ-like（moderate）两臂共享；把「pTNI18-high」直接等同于本簇会把 γδ-like 臂一并算入[r1]。
- **CD4/CD8 两臂不可用同一基因门控**: 本页是 CD4+ 与 CD8+ **常规 T 细胞的合并程序定义**；分臂须以 `CD4`/`CD8A`/`CD8B` 与 TCR 类型判定，而 10x 3′ 中 `CD4` dropout 高[r1]。
- **scRNA-seq 未取侵袭边界**: 边界/TLS 的位置结论来自**成像**而非 scRNA-capture；把 scRNA 的「肿瘤中心富集」读作「边界缺失」是取样伪影（见 [[geomx_dsp_segmented_roi_program_correlation]] 的 ROI 层证据）[r1]。
- **程序相关性 ≠ 细胞互作因果**: Hub 6 的 `ISG ↔ CXCL13` 空间相关由 GeoMx ROI 层面给出，属相关性；正反馈机制为论文**提出的模型**，非直接扰动验证[r1]。
- **「exhausted」的判读边界**: 本页的耗竭称谓基于 `PDCD1/TOX/LAG3/HAVCR2` 表达；论文未做离体功能（细胞因子释放/杀伤）验证，转录本高不等于功能完好或已完全耗竭[r1]。
- **MMRd vs MMRp 为对照轴**: MMRd/MMRp 是**比例方向与程序活性**的对照轴（10 个 pEpi 程序高、6 个低），不是量级断言；跨队列复用须标注该对照轴[r1]。

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Brais, L. K., Exner, T., Fong, J., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **谱系挂接**：`parent: cd8_t_cxcl13_exhausted_effector`（CXCL13+ 耗竭-效应 T 状态的既有锚点页）；本页记录该状态在 **CRC MMRd 肿瘤中心、TLS 之外**这一组织/疾病特化语境。
- **队列语境**：[[pelka2021_crc_spatial_immune_hubs_atlas]]（371,223 cells / 34 MMRd + 28 MMRp；88 subsets，204 consensus-NMF programs）。
- **程序锚点**：pTNI18（`CXCL13`/`PDCD1`/`TOX`）；同页程序对照 pTNI06（MHCII/`IFNG`/`LAG3`）与 pTNI16（细胞毒，跨 CD8+/γδ-like/PLZF+ T/NK 共享）。
- **Hub 归属**：Hub 6（MMRd 富集，[[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]）；Hub 6 空间上为**肿瘤中心、无生发中心**，与侵袭边界 TLS 拓扑上不同。
- **相关页面**：[[crc_pdcd1_gamma_delta_like_t_cell_mmrd]]（γδ-like 臂）、[[crc_il17_t_cell_mmrp_enriched]]（MMRp 镜像富集群，Hub 3）、[[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]（减少的 pTNI08 固有 T 程序）、[[geomx_dsp_segmented_roi_program_correlation]]（ROI 层空间验证）。