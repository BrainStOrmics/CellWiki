---
id: neutrophil_tan_apoa2_lipid
type: cell_identity
granularity: cell_state
title: APOA2+ Lipid-Associated TAN (Neu_07_APOA2)
aliases: [Neu_07_APOA2, APOA2+ TAN, lipid-associated neutrophil, LAM-like neutrophil, mNeu_09_Apoa2]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil_tan_ifit1_pdl1, neutrophil_tan_spp1, neutrophil_tan_ccl4_chemokine, neutrophil, macro_lyve1_resident]
core_signature:
  rna:
    pos: [APOA2, APOA1, APOC1, FABP1]
    neg: [CD3E, HLA-DRA]
  protein:
    pos: [CD66B]
    neg: [CD3]
  chromatin:
    motifs: [NFE2L2, CREM]
---

# APOA2+ Lipid-Associated TAN (Neu_07_APOA2)

> 肝肿瘤中带**肝型脂代谢程序**的 TAN 状态；与其他 TAN 不同，其高比例与**较好预后**相关，并在 anti-Ly6G 体内清除后**被保留/扩张**（小鼠对应 mNeu_09_Apoa2）。

## Contexts

### Homo sapiens · Liver (PLC / TAN-enriched)
- **RNA** (`10x 3' v3.1 scRNA`): +APOA2[r1]；簇标签 `Neu_07_APOA2`，属 **TAN 富集**簇（非 PBN/ALN 富集）[r1]
- **Program**: 独特**脂质代谢签名**，与肝脏 lipid-associated macrophages 的脂代谢程序相似——作者据此提出「lipid-associated neutrophil」概念[r1]
- **Prognosis**: 高比例与**较好预后**（PFS log-rank）相关，方向与其他 TAN 相反[r1]
- **In vivo sparing**: 小鼠 anti-Ly6G 治疗后大多数 TAN 被清除，但 `mNeu_09_Apoa2` **扩张**，与人类 `Neu_07_APOA2` 对应[r1]（见 [[anti_ly6g_neutrophil_depletion_mouse]]）
- **Frequency note**: 未进入 TAN 三联（Neu_09/10/11）的高比例预后组合；其预后极性须与该三联分开解读[r1]

### Mus musculus · Liver (pTMC / pTMK, Trp53-cKO)
- **RNA** (`10x 3' scRNA`): `mNeu_09_Apoa2` 为 anti-Ly6G 后**保留并扩张**的簇；跨物种整合显示与人 `Neu_07_APOA2` 对应[r1]

## Distinguishing

- **vs [[neutrophil_tan_ifit1_pdl1]] / [[neutrophil_tan_spp1]] / [[neutrophil_tan_ccl4_chemokine]]**：三联（TIME-ISM 特征臂，占 TAN 平均 86.8%）高比例 → 预后更差；本簇以 `+APOA2` 脂代谢程序与**较好预后**区分，且不被 anti-Ly6G 清除[r1]。
- **vs [[neutrophil]]**：保留泛中性粒细胞门控与低转录本特征[r1]。
- **vs 肝细胞/肝脂代谢细胞**：`APOA2/APOA1` 是肝细胞高丰度分泌型 apolipoprotein，肝实质污染（ambient）极易造成假阳性；须以 `+CSF3R/+FCGR3B(CD16B)` + `-ALB` 确认粒细胞归属[r1]。
- **vs 脂质相关巨噬细胞（LAM）**：共享脂代谢签名但谱系不同（巨噬细胞 `+CD68/+C1QA/+MARCO`，本簇 `+CD66B/+FCGR3B`）[r1]。

## Annotation Pitfalls

- **`APOA2` 的 ambient 污染风险高**：肝脏样本无抗体富集、无 enrichment，肝细胞释放的 `APOA2/APOA1/APOC1` mRNA 可污染中性粒细胞簇；作者以聚类一致性与小鼠对应簇支持其真实性，但**尚缺蛋白层验证**（无 APOA2 蛋白/mIHC 共染记录）[r1]。
- **不要用「TAN = 促癌」一刀切**：本簇是「TAN 内部存在预后极性相反亚群」的内部对照，任何汇总「TAN 比例 → 生存」的 reanalysis 若不拆分亚群会互相抵消[r1]。
- **低转录本聚类**：中性粒细胞需放宽基因阈值（100–6,000 基因）、Res 0.8 on 500 HVGs、剔除 1,514 技术基因[r1]（见 [[low_transcript_immune_cell_clustering_parameters]]）。
- **anti-Ly6G 的代理性**：anti-Ly6G 降低多数 TAN（约 70% 清除）但扩增本簇，故其疗效不能等同于「选择性清除 Neu_09/10/11」的疗效外推[r1]。
- **预后为观察性**：人类队列为观察性研究（无随机/盲法），bulk 验证仅 453 例（TCGA-LIHC/CHOL + CHC 队列）[r1]。

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- 谱系共性门控见 [[neutrophil]]；队列背景见 [[liver_cancer_time_timelaser_xue2022]]。
- 轨迹位置：TAN 终端但独立于三联（见 [[neutrophil_pbn_aln_tan_trajectory]]）；TF 程序见 [[tan_tf_regulon_reprogramming]]。
- 概念待定：与脂质相关巨噬细胞（LAM）的程序相似性是共享代谢通路还是共同上游（如肝脂质环境）尚不明确。