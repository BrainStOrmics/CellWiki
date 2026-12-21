---
id: ductal_ceacam6_basal_like
type: cell_identity
granularity: cell_state
title: Basal-Like Malignant Ductal Cell (CEACAM6+, D09_Ductal-CEACAM6)
aliases: [D09_Ductal-CEACAM6, D09_Ductal-CEACAM6, D09, Ductal-CEACAM6, CEACAM6+ basal-like ductal cell, Basal-like malignant ductal cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [ductal_gabrp_ni_intermediate, ductal_apoa2_neuroendocrine_like, epithelial_cell]
core_signature:
  rna:
    pos: [CEACAM6, CTSA, CTSB, LAMC2, S100A4, VIM]
    neg: [APOA2, APOA1, ALB]
---

# Basal-Like Malignant Ductal Cell (CEACAM6+, D09_Ductal-CEACAM6)

> Basal-like malignant ductal state (`CEACAM6+ CTSA+ CTSB+`) carrying the highest EMT and WNT program among malignant ductal subsets and the strongest **juxta-neural positional enrichment** around invaded nerves in pancreatic cancer.

## Contexts

### Homo sapiens · Pancreas (PDAC / high-NI)
- **RNA** (`scRNA-seq + snRNA-seq`): +CEACAM6[r1], +CTSA[r1], +CTSB[r1], +LAMC2[r1], +S100A4[r1], +VIM[r1], -APOA2[r1], -APOA1[r1], -ALB[r1]
- **Intrinsic program**: 全部恶性 ductal 亚群中 **EMT 评分最高**，并伴 **WNT 信号高活**；富集 integrin 介导的 **ameboidal migration**（变形虫样迁移）而非经典集体迁移[r1]
- **ECM proteases**: 同时高表达溶酶体半胱氨酸蛋白酶 `CTSA` 与 `CTSB`，构成 nerve-facing 的 ECM 降解能力[r1]
- **Histology** (`mIHC/IF`): sheet-like / non-glandular 排列，large pleomorphic–anaplastic 核，与 high-NI 区域的侵袭性 morphotype 对应[r1]
- **Spatial** (`Visium + RCTD`): 在**受侵神经周围 1-spot 的 juxta-neural 位置**显著富集（见 [[rctd_deconvolution]]）[r1]
- **Niche**: 对应恶性 ductal niche `N07–N10 malignant ductal` 中的 high-NI 端（见 [[pdac_neural_invasion_cohort]]）[r1]
- **Cohort association**: 在 high-NI 肿瘤中富集；high-NI 肿瘤的恶性亚型多样性（Shannon index）低于 low-NI，即以本状态与 [[ductal_gabrp_ni_intermediate]] 为代表的受限程序富集[r1]

### Homo sapiens · Pancreas (PDAC / low-NI)
- **RNA** (`scRNA-seq`): 本状态丰度低；low-NI 肿瘤中占优的是低 EMT 的 [[ductal_apoa2_neuroendocrine_like]]，而非 CEACAM6+ basal-like 状态[r1]

## Distinguishing

- **vs [[ductal_gabrp_ni_intermediate]]**: 两者均具 NI 倾向，但 GABRP+ 中间态以**最高的 curated NI-related gene score** 与 `+GABRP/+KCNN4` 为标志，本状态则以 `+CEACAM6/+CTSA/+CTSB` 与最高 EMT/WNT 评分区分；二者为并列亚型而非分化关系[r1]。
- **vs [[ductal_apoa2_neuroendocrine_like]]**: APOA2+ 状态为 `+APOA2/+APOA1/+ALB`、**低 EMT**、仅富集于 low-NI；本状态为相反方向（高 EMT、`-APOA2`）[r1]。
- **vs [[ductal_ceacam5_classical]]**（CEACAM5+ classical）: classical 状态以 `+CEACAM5`、高 EGFR(PROGENy) 与 tubular/elongated 腺管形态为主，juxta-neural 富集程度低；本状态为 `+CEACAM6` 且 sheet-like 非腺管[r1]。
- **vs [[epithelial_cell]]（泛上皮门控）**: 仍保留泛上皮 keratins/`EPCAM` 骨架，但 EMT 高活，`CDH1`/`EPCAM` 可下调；不得因上皮标志减弱而误排为间质[r1]。

## Annotation Pitfalls

- **`CEACAM6` 非恶性特异**：CEACAM 家族在正常胰腺导管与粒细胞中亦可检出，须与 CNV 推断的恶性身份、`+CTSA/+CTSB` 及 sheet-like 形态联合门控，不能单基因判定[r1]。
- **簇名带编号**：原论文标签 `D09_Ductal-CEACAM6` 的前缀属单篇编号，已收入 `aliases`，不进入 `id`[r1]。
- **juxta-neural 富集依赖于 spot 层定义**：本文用"juxta-neural 1–2 层（~200 µm）vs peri-neural 3–5 层"的距离分箱；换用其他距离阈值会改变富集判定，跨数据集比较须先对齐分箱[r1]。
- **神经元转录组不可检出**：数据集中神经元 soma 位于胰外神经节、轴突 RNA 含量低，故"神经邻近"完全由 mIHC/IF 与空间邻近 spot 定义，不能以转录组神经元信号作为阳性对照[r1]。
- **EMT/迁移为 pathway 评分推断**：ameboidal migration 与 WNT/EMT 结论来自评分与基因集富集，缺少本状态的体外扰动实验[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000066`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: epithelial_cell` 挂接。
- 与 [[ductal_gabrp_ni_intermediate]] 共同构成 high-NI 肿瘤中收敛的 basal-like / NI 程序（见 [[pdac_neural_invasion_cohort]]）。