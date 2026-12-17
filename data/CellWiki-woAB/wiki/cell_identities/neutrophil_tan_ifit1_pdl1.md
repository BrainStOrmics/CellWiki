---
id: neutrophil_tan_ifit1_pdl1
type: cell_identity
granularity: cell_state
title: IFIT1+ PD-L1 (CD274+) TAN (Neu_09_IFIT1)
aliases: [Neu_09_IFIT1, IFIT1+ TAN, PD-L1+ TAN, CD274+ TAN, IFIT1+ neutrophil, Neu_09]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil_pbn_s100a12_isg15_txnip, neutrophil_tan_spp1, neutrophil_tan_ccl4_chemokine, neutrophil]
core_signature:
  rna:
    pos: [CD274, IFIT1, IFIT2, IFIT3, ISG15]
    neg: [CD3E, HLA-DRA]
  protein:
    pos: [PD-L1, CD66B]
  chromatin:
    open: [CD274]
---

# IFIT1+ PD-L1 (CD274+) TAN (Neu_09_IFIT1)

> 肝肿瘤微环境中 PD-L1 蛋白最高的中性粒细胞状态：`IFIT1+`、`CD274(PD-L1)+`，受 IFNγ–IFNGR 信号驱动，可在体外直接抑制 CD8+ T 细胞并被抗 PD-L1 逆转。

## Contexts

### Homo sapiens · Liver (PLC / TIME-ISM)
- **RNA** (`10x 3' v3.1 scRNA`): +IFIT1[r1], +CD274[r1], +IFIT2[r1], +IFIT3[r1], +ISG15[r1], -CD3E[r1], -HLA-DRA[r1]；簇标签 `Neu_09_IFIT1`，属 **TAN 富集**簇（连同 Neu_10_SPP1、Neu_11_CCL4 构成 TAN 三联，平均占 TAN 的 86.8%）[r1]
- **Chromatin** (`ATAC-seq, 分选患者中性粒细胞`): 开放的 `CD274` 位点；TAN 中 `CD274` 可及性高于非 TAN[r1]（另见 [[tan_tf_regulon_reprogramming]]）
- **Protein** (`flow/ELISA`): `PD-L1` 蛋白（`+PD-L1`）在 TAN 中高于非 TAN，本簇为所有中性粒细胞簇中最高；体外诱导分化的 TAN 随时间依赖性上调 CD274[r1]
- **Spatial** (`mIHC`): `PD-L1+CD66b+` 中性粒细胞与 `PD-1+CD8+` T 细胞物理邻近[r1]

### Homo sapiens · Liver (PLC / in vitro TAN induction)
- **RNA** (`10x 3' v3.1 scRNA`): 人外周血中性粒细胞（PBN）与 HCC 细胞系（HepG2 / HCCLM3 / MHCC97H，对照 HEK293T）共培养后，多数 TAN 簇上调，同时 PBN/ALN 簇下调[r1]
- **L–R prediction**: `Neu_09_IFIT1` 预测与 `IFNG+` 淋巴细胞（`CD8T_13_PDCD1_IFNG`、`NK_03_FCGR3A_IFNG`）经 **IFNγ–IFNGR** 互作——作者推测这是 PD-L1 上调的驱动信号[r1]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO)
- **RNA** (`10x 3' scRNA`): 人 `Neu_09/10/11` ↔ 鼠 `mNeu_10/11/12` 对应；鼠 TAN 中 `Cd274` 亦升高，跨物种保守[r1]

### Human · Functional readout (in vitro suppression assay)
- **Functional**: TAN 与 CD8+ T 细胞共培养后，CD8+ T 的 `IFNG`、`CD25`、`CD69`、`CFSE`（增殖）、`GZMB`、`PRF1` 均下降；**抗 PD-L1 抗体可逆转**[r1]
- **Frequency / prognosis**: 三联（Neu_09/10/11）平均占 TAN 86.8%；该三联组合高比例与更差预后相关[r1]（见 [[tan_triad_ifit1_spp1_ccl4_prognostic]]）

## Distinguishing

- **vs [[neutrophil_pbn_s100a12_isg15_txnip]]（Neu_03_ISG15）**：两者同为 `IFIT1+`，但 `Neu_03_ISG15` 为**外周血**富集、`PD-L1` 低/无、`SPI1` regulon 高；本簇为**肿瘤内**富集、`CD274` 染色质开放 + PD-L1 蛋白最高[r1]。判别用「PD-L1 + 组织来源（PBN vs TAN）」组合，**不可仅凭 `IFIT1`**。
- **vs [[neutrophil_tan_spp1]] / [[neutrophil_tan_ccl4_chemokine]]**：三者同属 TIME-ISM TAN 三联，但核心程序分别为 `CD274` 检查点轴、`SPP1` 基质/髓系轴与 `CCL3/CCL4` 趋化轴；本簇以 `CD274` 开放 + 最高 PD-L1 蛋白锚定[r1]。
- **TF regulon 层**：ALN + TAN 共享 `NFE2L2`/`CREM` 活性，TAN 进一步激活 `MAFG`/`BHLHE40`/`HES4`（见 [[tan_tf_regulon_reprogramming]]）[r1]。
- **vs [[neutrophil]]**：保留泛中性粒细胞门控 `+CSF3R/+FCGR3B/+CXCR2/+CD66B`、`-CD3E/-HLA-DRA`[r1]。
- **vs PD-L1+ 巨噬细胞/DC**：mIHC 中以 `CD66B` 共染确认粒细胞归属，避免把 `PD-L1+CD68+` 髓系信号误计入本簇[r1]。

## Annotation Pitfalls

- **IFIT1 不是簇身份**：`IFIT1` 是干扰素刺激基因，`ISG15+` 单核细胞（[[macro_isg15_interferon]]）、`ISG15+` cDC2（[[cdc2_isg15_interferon]]）与 `ISG15+` CD8（[[cd8_t_isg15]]）同样阳性；本簇必须用 `CD274` 可及性/蛋白 + 肿瘤内富集联合判定[r1]。
- **PD-L1 的 RNA-蛋白解耦**：`CD274` 转录本在 10x 3' 中检出稀疏，鉴定依赖 ATAC 可及性与抗体/流式蛋白层；仅凭 scRNA `CD274` 阴性不得排除该状态[r1]。
- **低转录本中性粒细胞聚类偏置**：中性粒细胞基因检出数低，须放宽阈值（100–6,000 基因）、Res 0.8 on 500 HVGs，并剔除 1,514 个技术基因后再细分[r1]（见 [[low_transcript_immune_cell_clustering_parameters]]）。
- **未做抗体富集**：作者刻意不做抗体富集以避免中性粒细胞丢失与偏倚；这也意味着TAN占比不能与富集型实验直接比较[r1]。
- **功能证据为体外系统**：CD8 抑制与抗 PD-L1 逆转来自体外共培养，非体内；体内因果以 anti-Ly6G 间接支持（见 [[anti_ly6g_neutrophil_depletion_mouse]]）[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- 谱系共性门控见 [[neutrophil]]；TIME 分型背景见 [[liver_cancer_time_timelaser_xue2022]] 与 [[time_subtype_cellular_modules_cm1_cm5]]。
- 轨迹位置：PBN → ALN → TAN 的终端之一（见 [[neutrophil_pbn_aln_tan_trajectory]]）。
- 机制定位：IFNγ（来自 IFNG+ CD8/NK）→ IFNGR → `CD274` 转录/可及性 → PD-1+ CD8 抑制，构成「适应性免疫抗性」型的 TAN 检查点轴；作者据此提出 TAN 定向 + 检查点阻断的联合治疗假设。
- 与 [[neutrophil_pbn_s100a12_isg15_txnip]] 共享 `IFIT1` 的区分已在 contradictions.md 登记为需持续追踪的注释陷阱。