---
id: neutrophil_tan_ccl4_chemokine
type: cell_identity
granularity: cell_state
title: CCL4+ (CCL3+) Chemokine TAN (Neu_11_CCL4)
aliases: [Neu_11_CCL4, CCL4+ TAN, CCL3+ TAN, Chemokine TAN, Neu_11]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil_tan_ifit1_pdl1, neutrophil_tan_spp1, neutrophil, mono_cd14_il1b_cytokine_storm]
core_signature:
  rna:
    pos: [CCL4, CCL3, CCL4L2, CXCL8]
    neg: [CD3E, HLA-DRA]
  protein:
    pos: [CCL4, CD66B]
  chromatin:
    open: [CCL4]
---

# CCL4+ (CCL3+) Chemokine TAN (Neu_11_CCL4)

> 肝肿瘤中趋化功能最强的中性粒细胞状态：`CCL3/CCL4` 高表达并实际分泌 CCL4 蛋白，预测经 CCL4–CCR5 招募巨噬细胞/单核细胞，是 TIME-ISM TAN 三联的趋化臂。

## Contexts

### Homo sapiens · Liver (PLC / TIME-ISM)
- **RNA** (`10x 3' v3.1 scRNA`): +CCL4[r1], +CCL3[r1], +CCL4L2[r1], +CXCL8[r1], -CD3E[r1], -HLA-DRA[r1]；簇标签 `Neu_11_CCL4`，属 **TAN 富集**簇，与 Neu_09_IFIT1、Neu_10_SPP1 组成三联（平均占 TAN 86.8%）[r1]
- **Chromatin** (`ATAC-seq, 分选患者中性粒细胞`): `CCL4` 位点可及性在 TAN 中升高[r1]
- **Protein** (`ELISA`): TAN 培养上清中分泌型 CCL4 蛋白高于非 TAN[r1]
- **L–R prediction**: `CCL4–CCR5` 预测巨噬细胞招募；加入 TAN 后自体单核细胞趋化（chemotaxis）增强[r1]
- **Functional**: 体外 TAN 诱导中，人 PBN 与 HCC 细胞系（HepG2 / HCCLM3 / MHCC97H）共培养后以本簇**上调幅度最大**，PBN/ALN 簇同时下调[r1]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO)
- **RNA** (`10x 3' scRNA`): 人 `Neu_09/10/11` ↔ 鼠 `mNeu_10/11/12` 对应保守[r1]

### Human · Functional readout (in vitro chemotaxis assay)
- **Functional**: 自体单核细胞趋化实验——加入 TAN 后迁移增强，与 `CCL4–CCR5` 预测一致[r1]

## Distinguishing

- **vs [[neutrophil_tan_ifit1_pdl1]]**：同属三联但本簇以 `+CCL3/+CCL4` 趋化程序锚定；检查点臂（`CD274` 开放 + 最高 PD-L1 蛋白）归前者[r1]。
- **vs [[neutrophil_tan_spp1]]**：`SPP1` 为基质/髓系互作程序；本簇 `CCL4` 高且 CCL4 蛋白分泌可测[r1]。
- **vs [[mono_cd14_il1b_cytokine_storm]]**：单核细胞亦表达 `CCL3/CCL4`，需 `+FCGR3B/+CSF3R/+CD66B`、`-CD14`、`-HLA-DRA` 与中性粒细胞核形态确认[r1]。
- **vs [[neutrophil]]**：保留泛中性粒细胞门控与低转录本特征[r1]。

## Annotation Pitfalls

- **CCL4/CCL3 的趋化因子混杂**：`CCL3/CCL4/CCL4L2` 亦为 NK、CD8、单核/巨噬的经典转录本（如 [[nk_nfkbia_inflammatory]]、[[cdc2_il1b_proinflammatory]]），易受 ambient RNA 污染；本簇归属须先过中性粒细胞门控（`CSF3R/FCGR3B(CD16B)/CEACAM8(CD66B)`）再判 `CCL4`[r1]。
- **簇水平表达 ≠ 分泌**：本页区分了「RNA 高」「染色质可及」「ELISA 蛋白分泌」「趋化功能」四个层级，只有后者支持功能结论；不要以 RNA 单独断言招募[r1]。
- **低转录本聚类**：中性粒细胞须用 100–6,000 基因阈值、Res 0.8 on 500 HVGs，并剔除 1,514 个技术基因（线粒体/HSP/核糖体/解离基因）[r1]（见 [[low_transcript_immune_cell_clustering_parameters]]）。
- **CCR5 受体表达主要在髓系**：`CCL4–CCR5` 为**计算预测**的配受体对，非直接阻断实验；`Ccr5` 敲除或抗体阻断数据缺失[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- 谱系共性门控见 [[neutrophil]]；TIME-ISM 背景见 [[time_subtype_cellular_modules_cm1_cm5]]、[[liver_cancer_time_timelaser_xue2022]]。
- 与 [[neutrophil_tan_ifit1_pdl1]]、[[neutrophil_tan_spp1]] 共同构成 [[tan_triad_ifit1_spp1_ccl4_prognostic]]；三联组合高比例 → 预后更差。
- 轨迹位置：PBN → ALN → TAN 终端（见 [[neutrophil_pbn_aln_tan_trajectory]]）。
- 作者将其列为与 PD-L1+ / SPP1+ TAN 并列的**候选免疫治疗靶点**（单用或联合检查点阻断）。