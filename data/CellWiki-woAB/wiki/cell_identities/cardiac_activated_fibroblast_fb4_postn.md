---
id: cardiac_activated_fibroblast_fb4_postn
type: cell_identity
granularity: cell_state
title: Activated Cardiac Fibroblast FB4 (POSTN+ TNC+ COL1A1/COL1A2/COL3A1/FN1; TGFβ-responsive; SAN-core + septal stress niche; DCM/HCM-expanded)
aliases: [FB4_activated, FB4, Activated fibroblast FB4, POSTN+ activated cardiac fibroblast, TNC+ cardiac myofibroblast, FB4 (activated)]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, cardiac_mesothelial_epicardial_immune_barrier, smooth_muscle_cell, pericyte]
core_signature:
  rna:
    pos: [POSTN, TNC, COL1A1, COL1A2, COL3A1, FN1, TGFBR1, TGFBR3]
    neg: [PTPRC, PECAM1, EPCAM]
---

# Activated Cardiac Fibroblast FB4 (FB4_activated)

> 心脏成纤维细胞中的**活化/基质沉积状态**：`POSTN+ TNC+` 叠加经典纤维化 ECM 模块 `COL1A1+ COL1A2+ COL3A1+ FN1+`，并携带 **TGFβ 响应表型**（`TGFBR1`、`TGFBR3`）[r1]。在本文的 75 个精细状态体系里，FB4_activated 是 **SAN 中央核心** 与 **室间隔（septum, SP）心肌应激生态位** 的共享成员，并在 **DCM / HCM** 中扩增[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — septum SP / ventricular myocardium)
- **RNA** (`snRNA`, 10x Multiome + 3' snRNA-seq 整合图谱): +POSTN[r1], +TNC[r1], +COL1A1[r1], +COL1A2[r1], +COL3A1[r1], +FN1[r1], +TGFBR1[r1], +TGFBR3[r1]
- **RNA** (`snRNA`, pan-fibroblast inherited program): +DCN[r1], +LUM[r1]（泛 [[fibroblast]] 基质程序；与 FB1/2/3/5/6 共享，无判别力）
- **Protein / RNA in situ** (`multiplex smFISH`, DCM 标本): `COL1A1` 信号与 `NPPB`（[[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]]）在同一心肌间质区**空间共定位**，支持 FB4_activated ↔ vCM3_stressed 的成对定位[r1]
- **Spatial** (`10x Visium` + `cell2location` v0.1 → spot-by-cell → **NMF niched factors**): 属 septal myocardial-stress 因子与 SAN 中央核心因子的主要成纤维细胞成分[r1]（见 [[cell2location_spatial_deconvolution_nmf]]）
- **Niched signalling** (`CellPhoneDB`, **仅在空间共定位状态间、且限定区域内**运行): 接收 **TGFβ 超家族** 输入（NC2 glia 的 `TGFB2`[r1]；SMC2_art 的 TGFβ 配体 + `IL6`/`TNFSF10`/`TNFSF12`[r1]），以 `TGFBR1`/`TGFBR3` 为受体；同生态位内另有 LYVE1+IGF1+ MP 来源的 `CCL2`/`CXCL12`/`TGFB1`[r1]
- **Niche partners** (`SP`, 空间共定位): [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]]、`EC2_cap`/`EC3_cap`、`EC4_immune`、`SMC2_art`、LYVE1+IGF1+ MP、MoMP、`NK_CD16hi`、`PC3_str`[r1]

### Homo sapiens · Heart (adult, normal — sinoatrial node, SAN)
- **RNA** (`snRNA` + Visium deconvolution): FB4_activated 是 **SAN 中央核心**（P cells + FB4_activated + [[cardiac_glial_nc2_nfg_nxn_plp1]]）的三元组分之一，被 **外周环**（LYVE1+ 巨噬细胞 + 其他成纤维细胞含 basal FB2）包绕[r1] —— 见 [[san_core_peripheral_source_sink_insulation]]
- **Niched signalling**: 核心内由 NC2 glia 的 `TGFB2` → FB4 的 `TGFBR1`/`TGFBR3` 轴驱动（见 [[cs_gating_nodal_glial_glutamatergic_axis]] 同区的配体–受体清册）[r1]
- **Contrast (AVN)**: 与 SAN 不同，**房室结 AVN 与 AV bundle 内 FB4_activated 稀疏**、且无核心–环分层[r1]

### Homo sapiens · Heart (DCM / HCM — diseased)
- **Abundance delta** (`snRNA`, 公共 DCM/HCM 数据集 + 本文 deconvolution): FB4_activated 与 vCM3_stressed **在扩张型心肌病（DCM）与肥厚型心肌病（HCM）中同时扩增**，构成**共享的 adverse-remodelling 程序**（见 [[myocardial_stress_niche_tgf_il6_axis]]）[r1]
- **In situ** (`smFISH`, DCM): `COL1A1`+ 活化成纤维区与 `NPPB`+ 应激心肌细胞共定位得到直接验证[r1]
- **Druggability** (`drug2cell`, ChEMBL drug–target → 状态打分): 本状态的受体/基质靶点仍以 TGFβ 通路为主，本文重点药靶结论落在 P cells（见 [[drug2cell_druggable_target_scoring]]）[r1]

## Distinguishing

- **vs [[fibroblast]]（泛成纤维细胞门控）**: 泛 FB 以 `DCN/LUM/PDGFRA` 定义；FB4_activated 的判别轴是 **`POSTN+ TNC+` 叠加 `COL1A1/COL1A2/COL3A1/FN1` 高基质输出**与 TGFβ 受体表达，而非泛基质基因本身[r1]。`COL1A1` 单独阳性**不足以**判 FB4_activated（FB1/2/3/5/6 亦表达基质基因）。
- **vs [[smooth_muscle_cell]] / [[pericyte]]（mural 状态）**: 同一 septal 生态位含 `SMC2_art` 与 `PC3_str`[r1]；本页细胞为 `-MYH11/-RGS5` 类 ECM 表型，不得按 `ACTA2`（共享）判为肌成纤维样壁细胞（参见 [[smooth_muscle_cell]] 的 `ACTA2` 三向歧义警告）。
- **vs [[cardiac_mesothelial_epicardial_immune_barrier]]**: 间皮细胞是**心外膜单层**细胞（`CCL2/CXCL12/SLPI/RARRES2` 免疫屏障表型），与心肌内 `POSTN+ TNC+` 活化 FB 在位置与功能上均不重叠[r1]。
- **谱系纯度门控（非本页专属）**: 与 [[fibroblast]] 共享排除线 `-PTPRC`（非免疫）、`-PECAM1`（非内皮）、`-EPCAM`（非上皮）[r1]；`EPCAM-` 亦用于把间皮/上皮与其下成纤维细胞分开。上述三项为**泛间充质排除门控**，单独阳性不构成 FB4_activated 的判别依据。
- **vs basal FB2（SAN 外周环）**: SAN 内 FB4_activated 属**核心**、FB2（basal）属**环**；两者的分层是 [[san_core_peripheral_source_sink_insulation]] 的判据本身[r1]。
- **vs [[ventricular_cardiomyocyte_stressed_nppb_fb4_partner]]**: 两者在同一生态位共定位但谱系不同 —— `COL1A1+` 间质 vs `TTN+/MYH7+` 心肌；`NPPB` 是心肌侧 marker，不可用于成纤维细胞判型[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49.5

## Notes

- **粒度选择**：本页为 `cell_state`（`parent: fibroblast`），因为 FB4_activated 是在 12 粗谱系 / 75 精细状态体系内、**以生态位归属（SAN 核心 + septal stress niche）与疾病扩增**定义的状态，而不是独立谱系；`cl_id: CL:0000057` 借用自父代成纤维细胞本体术语，**不表示**存在独立的活化 FB 型 CL 编号。
- **命名去除论文前缀**：`FB4_activated` 为本文（Kanemaru 2023）的簇标签，已收入 `aliases`；跨论文通用名为 "activated cardiac fibroblast"。
- **`POSTN`/`TNC` 并非心脏专属**：同一基因对在骨、牙周、肿瘤基质中亦为活化/肌成纤维标记，因此本页的判别必须**同时**使用解剖区室（SAN 核心 / 室间隔）+ 共定位伙伴（vCM3_stressed）语境，禁止把 `POSTN+` 单基因跨器官搬运。
- **snRNA 偏置**：本图谱基因表达以核内 RNA 为主（211,060 新增 multiome 核）[r1]，分泌型基质转录本 `POSTN`/`TNC` 在核内读数低于胞浆 scRNA-seq；胞浆短寿命转录本缺失不应读作阴性。见 [[snrna_seq]]。
- **空间分辨率的物理下限**：Visium 斑点平均约 **7 个核**，spot-by-cell 输出与 NMF 因子是**反卷积推断**而非单细胞定位；FB4_activated 与 vCM3_stressed 的「共定位」在 Visium 层面是斑块级证据，直接证据来自 **smFISH `COL1A1`/`NPPB`**[r1]。
- **解剖采样限制**：8 个区域（LV、RV、LA、RA、apex、septum、SAN、AVN）取自 25 例无心脏病/无心律失常移植供体（20–75 岁）；瓣膜与传导系统未被完整采样[r1]。
- **通讯推断的方向性**：CellPhoneDB 仅对**空间共定位的状态**、且**限定区域内**运行以规避假区域边，但配体–受体对仍是**表达相关性 + 数据库注释**，不是功能验证[r1]。