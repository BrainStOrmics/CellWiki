---
id: ductal_apoa2_neuroendocrine_like
type: cell_identity
granularity: cell_state
title: Neuroendocrine-Like Ductal Cell (APOA2+ APOA1+ ALB+, Low EMT)
aliases: [D02_Ductal-APOA2, D02, Ductal-APOA2, APOA2+ ductal cell, Neuroendocrine-like malignant ductal cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [ductal_ceacam6_basal_like, ductal_gabrp_ni_intermediate, epithelial_cell]
core_signature:
  rna:
    pos: [APOA2, APOA1, ALB]
    neg: [CEACAM6, GABRP]
---

# Neuroendocrine-Like Ductal Cell (APOA2+ APOA1+ ALB+, Low EMT)

> Low-EMT malignant ductal state with hepatocyte/lipoprotein-like secretory profile (`APOA2+ APOA1+ ALB+`), abundant eosinophilic cytoplasm and round regular nuclei; **exclusively enriched in low-NI tumors**.

## Contexts

### Homo sapiens · Pancreas (PDAC / low-NI)
- **RNA** (`scRNA-seq + snRNA-seq`): +APOA2[r1], +APOA1[r1], +ALB[r1], -CEACAM6[r1], -GABRP[r1]
- **Intrinsic program**: **EMT 评分低**、**neural-input program 评分低**——与 [[ductal_ceacam6_basal_like]]（最高 EMT）及 [[ductal_gabrp_ni_intermediate]]（最高 NI-gene score）形成对照[r1]
- **Metabolic program**: 富集 **lipoprotein / cholesterol / steroid 代谢**相关基因集，与 `APOA1/APOA2/ALB` 的分泌型表型一致[r1]
- **Histology**: 胞质丰富嗜酸、核圆而规则（与 basal-like 的 pleomorphic/anaplastic 相反）[r1]
- **Spatial** (`Visium + RCTD`, 见 [[rctd_deconvolution]]): 富集于恶性 ductal niche `N10`（low-NI 端），juxta-neural 位置无富集[r1]
- **Cohort association**: **仅在 low-NI 肿瘤中富集**（high-NI 侧几乎缺如）；作为 low-NI "immune-permissive" 表型的一部分与 [[nerve_tls_structure_nts]] 富集区共存（见 [[pdac_neural_invasion_cohort]]）[r1]

### Homo sapiens · Pancreas (PDAC / high-NI)
- **RNA** (`scRNA-seq`): 本状态丰度极低；high-NI 肿瘤的恶性亚型多样性（Shannon index）显著低于 low-NI，恶性程序收敛至 basal-like/GABRP 端[r1]

## Distinguishing

- **vs [[ductal_ceacam6_basal_like]]**: `-CEACAM6`、低 EMT、低 NI 关联；CEACAM6+ 状态为高 EMT、高 WNT、`+CTSA/+CTSB` 且 juxta-neural 1-spot 富集[r1]。
- **vs [[ductal_gabrp_ni_intermediate]]**: `-GABRP/-KCNN4`，且 NI-gene score 低；GABRP+ 中间态为最高 NI-gene score 且 high-NI 富集[r1]。
- **vs 正常胰腺 acinar/endocrine 细胞**: 本状态为恶性 ductal（CNV 推断阳性、位于恶性 ductal niche），`ALB` 表达为异位分泌表型而非 acinar 身份；正常 acinar 以 `PRSS1/CPA1` 为主（acinar-PRSS1 在 high-NI 端富集，方向相反）[r1]。
- **vs 真正的神经内分泌肿瘤（PanNET）**: "neuroendocrine-like" 仅指 **low-EMT 的分泌型形态学表型**，本文未报告突触素/嗜铬粒蛋白等经典 NE 标志物，不能据此判为神经内分泌谱系[r1]。

## Annotation Pitfalls

- **`ALB`/`APOA1`/`APOA2` 高度易受 ambient 污染**：肝脏来源血清蛋白 mRNA 在胰腺样本中常以 ambient 形式出现，必须与恶性 CNV 证据、`EPCAM`/keratin 骨架及形态学共控（见 [[ambient_rna_contamination]]）[r1]。
- **"Neuroendocrine-like" 是命名而非谱系结论**：作者的自陈仅基于形态与代谢程序，不可跨页引用为 neuroendocrine 身份[r1]。
- **簇名带编号**：`D02_Ductal-APOA2` 为单篇编号，已收入 `aliases`，不进入 `id`[r1]。
- **low-NI 富集为组成型关联（Ro/e），非因果**：本状态与 nerve-TLS 结构的共存是空间关联，未做功能扰动[r1]。
- **低 EMT 不代表惰性**：本状态仍位于恶性 ductal niche 内，只是缺乏 neural-facing 的 EMT/蛋白酶程序[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000066`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: epithelial_cell` 挂接。
- 本页定义的"low-NI 端"恶性状态，与 [[ductal_ceacam6_basal_like]] / [[ductal_gabrp_ni_intermediate]] 的 high-NI 端程序构成对立轴（见 [[pdac_neural_invasion_cohort]]）。