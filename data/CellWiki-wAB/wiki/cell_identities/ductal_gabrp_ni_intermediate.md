---
id: ductal_gabrp_ni_intermediate
type: cell_identity
granularity: cell_state
title: Intermediate Neural-Invasive Malignant Ductal Cell (GABRP+ KCNN4+)
aliases: [D04_Ductal-GABRP, D04, Ductal-GABRP, GABRP+ ductal cell, Intermediate ductal cell, NI-intermediate malignant ductal cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [ductal_ceacam6_basal_like, ductal_apoa2_neuroendocrine_like, epithelial_cell]
core_signature:
  rna:
    pos: [GABRP, KCNN4]
    neg: [APOA2, APOA1, ALB]
  protein:
    pos: [GABRP, KCNN4]
---

# Intermediate Neural-Invasive Malignant Ductal Cell (GABRP+ KCNN4+)

> Malignant ductal state of intermediate differentiation with the **highest curated neural-invasion (NI)-related gene score** of all malignant ductal subsets; defined by `GABRP` and validated for `GABRP`/`KCNN4` co-expression at the protein level.

## Contexts

### Homo sapiens · Pancreas (PDAC / high-NI)
- **RNA** (`scRNA-seq + snRNA-seq`): +GABRP[r1], +KCNN4[r1], -APOA2[r1], -APOA1[r1], -ALB[r1]
- **NI signature**: 计算 curation 的 NI-related gene score 后，本簇在**全部恶性 ductal 亚群中得分最高**（高于 [[ductal_ceacam6_basal_like]]）[r1]
- **Protein** (`mIHC`): `GABRP` 与 `KCNN4` 在肿瘤上皮中显式 **共表达**，构成该状态的蛋白级门控组合[r1]
- **Histology**: ill-defined glands、anaplastic、nuclear atypia 的中度分化形态（介于 classical 腺管与 basal-like sheet 之间）[r1]
- **Cohort association**: 在 high-NI 肿瘤中富集；与 [[ductal_ceacam6_basal_like]] 一同构成 high-NI 肿瘤收敛的受限恶性程序[r1]
- **Spatial** (`Visium + RCTD`, 见 [[rctd_deconvolution]]): 在恶性 ductal niche（`N07–N10 malignant ductal`）中定位，与受侵神经的邻近层次相关（见 [[pdac_neural_invasion_cohort]]）[r1]

### Homo sapiens · Pancreas (PDAC / low-NI)
- **RNA** (`scRNA-seq`): 丰度低；low-NI 肿瘤保留更高的恶性亚型多样性，其中 [[ductal_apoa2_neuroendocrine_like]] 占优[r1]

## Distinguishing

- **vs [[ductal_ceacam6_basal_like]]**: 本状态为 `+GABRP/+KCNN4` 且 NI-gene score 最高；CEACAM6+ 状态则为 `+CEACAM6/+CTSA/+CTSB` 且 EMT/WNT 评分最高，juxta-neural 1-spot 富集最强[r1]。
- **vs [[ductal_apoa2_neuroendocrine_like]]**: APOA2+ 状态 `+APOA2/+APOA1/+ALB`、低 EMT、仅 low-NI 富集；本状态`-APOA2` 并在 high-NI 富集[r1]。
- **vs [[gabrp_positive_epithelial_cell]] 类正常/反应性 GABRP+ 上皮**（如幽门腺样化生）：正常胰腺组织中 GABRP 表达极低，本状态须与 CNV 推断的恶性身份联合判定[r1]。

## Annotation Pitfalls

- **"GABA 能机制"陷阱（关键）**：本文数据集中**未检出 GAD65+ 的 GABA 能神经元**，因此不能把 `GABRP` 直接解读为"神经元来源 GABA 的经典旁分泌驱动"；作者提出的是 **GABA-independent、KCNN4 协同（K<sup>+</sup> 通道）机制**的假说，尚未经功能验证[r1]。
- **`GABRP` 的 ambient 与谱系混淆**：`GABRP` 在正常导管/化生性上皮与部分免疫细胞中亦可检出，须以恶性 CNV、`-APOA2` 与 ill-defined gland 形态共控[r1]。
- **簇名带编号**：`D04_Ductal-GABRP` 为单篇编号，已收入 `aliases`，不进入 `id`[r1]。
- **NI-gene score 为 curated 基因集打分**：其"最高"是相对排序而非绝对阈值，换用不同 curated 列表会改变排序，跨研究比较须复用同一基因集[r1]。
- **mIHC 共表达 ≠ 谱系证明**：`GABRP`/`KCNN4` 共染支持共表达，但两者在腺上皮中的定位不能独立证明其来源为恶性细胞（需结合形态学与 CNV 注释）[r1]。

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor for the parental lineage: `CL:0000066`[r2]；本页为 PDAC 组织特异的 `cell_state`，经 `parent: epithelial_cell` 挂接。
- 本页仅整合 Chen 2025 单篇证据；GABRP 的下游离子通道机制（KCNN4）在正文 Distinguishing/Pitfalls 中保留，待功能实验后再决定是否收紧 `core_signature`。