---
id: endothelial_neuron_vascular_ad_pfc
type: cell_identity
granularity: cell_type
title: Endothelial Cell — AD Prefrontal Cortex (FLT1+; Mathys 2019)
aliases: [End (Mathys 2019), FLT1+ brain endothelial cell, AD PFC endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [pericyte, endothelial_lymphatic, fibroblast, endothelial_cxcl12_perivascular]
core_signature:
  rna:
    pos: [FLT1]
---

# Endothelial Cell — AD Prefrontal Cortex (FLT1+)

> 阿尔茨海默病（AD）**背外侧前额叶（BA10）** 核转录组中的**血管内皮区室**：本文以 **`FLT1`** 界定内皮（`End`），以 **`ITI`** 界定周细胞（`Per`）。这两个血管群体在本研究的 **40 个亚群**分类体系里充当**大类参照**（major-type reference），而非 AD 病理关联亚群 —— 即内皮在本研究中**不是**被报告为 AD 富集或差异表达中心的细胞类型。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / snRNA-seq, post-mortem BA10)
- **RNA** (`10x Chromium 3' v2 snRNA-seq`, ROSMAP; 48 例，24 有病理 / 24 无病理，男女各半，年龄匹配 ~86–87 岁；见 [[mathys2019_ad_pfc_snrna_rosmap]]): +FLT1[r1]
- **分群位置**：本文 ~6 个**大类**（Ex / In / Ast / Oli / Mic / Opc）之外，`End` 与 `Per` 作为**血管大类**参与分类；40 个亚群的分布为 13 Ex / 12 In / 4 Ast / 5 Oli / 3 Opc / 4 Mic **+ End + Per**[r1]
- **血管区室的双标记划分**：内皮 = **`FLT1`**；周细胞 = **`ITI`**（两个血管群体互为参照，不可互相替代）[r1]
- **AD 关联方向（未报告）**：本文的 AD 富集亚群集合（`Ex4` / `Oli0` / `Ast1` / `In0` / `Opc1` / `Mic1`）**不含**任何内皮或周细胞亚群；本文亦**未**为 `End` 单独立 AD-vs-对照 DEG 目录[r1]
- **与本队列血管相关临床关联（作为背景，非内皮转录结论）**：女性**白质高信号（WMH）体积**（MRI，n=505）与较低认知显著相关，而**男性无此关联** —— 属影像-认知层面的观察，**不是**内皮细胞转录组结论[r1]。见 [[ad_sex_dimorphic_transcriptional_response]]
- **阴性对照**：PMI 与死亡年龄基因集与 AD 病理模块**正交**[r1]

### Homo sapiens · Prefrontal cortex (validation modality / same cohort)
- **正交验证链**：分选 `NeuN+` 核 RT-qPCR（5/6 基因确认）、ROSMAP bulk 队列（n=484）、RNA 原位杂交（RNAscope）、免疫组化（`CRYAB`/`QDPR`，白质少突胶质侧）[r1]
- **本页未获覆盖**：`FLT1` 与 `ITI` **未**进入上述任何蛋白层/原位验证 —— 内皮/周细胞的判别在本研究中为**核转录本层面**结论[r1]

## Distinguishing

- **vs [[pericyte]]**：本文周细胞以 **`ITI`** 界定；内皮以 **`FLT1`** 界定。跨数据集时须注意 `ITI`（inter-alpha-trypsin inhibitor）为本文周细胞门控，与其它图谱常用的 `RGS5`/`PDGFRB`/`MCAM`/`CSPG4`/`NOTCH3`/`ABCC9` 面板**未在本文对齐**[r1]。
- **vs [[endothelial_cell]]（泛内皮 lineage 锚点）**：本页的 `FLT1` 为**脑/AD 前额叶语境**下的内皮门控；`FLT1`(VEGFR1) 亦见于非内皮细胞，故在其它数据集中须与 `PECAM1`/`CDH5`/`CLDN5`/`VWF` 类泛内皮程序组合使用[r1]。
- **vs 淋巴管内皮**：本文的 40 亚群体系中**未**解析淋巴管内皮亚群；`-PROX1`/`-LYVE1`/`-PDPN` 等淋巴门控**未被本文报告**（详见 [[endothelial_cell]]）[r1]。
- **vs [[endothelial_cxcl12_perivascular]] / 其它肿瘤内皮状态**：后者的亚群划分来自**肿瘤/TME** 语境的 marker 轴（`CXCL12`、`ACKR1`、`LYVE1`）；与本页的 AD 脑 **大类参照**层级**不同源、不同轴**，不可互推[r1]。
- **vs [[fibroblast]]（含脑成纤维/VLMC 类）**：本文未解析成纤维/VLMC 区室；不要把 `FLT1+` 内皮与间质细胞混为一区室[r1]。

## Annotation Pitfalls

- **「大类参照」不是「AD 结论」**：`End`/`Per` 在本研究中用于**锚定大类**（让 40 个亚群的分类可辨），**不是** AD 病理关联的声明。不得把本页写成「AD 中内皮扩张/激活」——本文未报告[r1]
- **单基因门控脆弱**：本文对血管区室只做了**单标记**划分（`FLT1` / `ITI`），没有多层 marker 面板；`FLT1` 在核模态下 dropout 风险高，**单核阴性不得作排除**，须簇级判读[r1]
- **核读出口径**：本文为**核**转录组（10x 3' v2 snRNA-seq，hg38，200-UMI 阈值）；核内转录本组成与全细胞不同，与 scRNA 定量不可直接比[r1]。见 [[snrna_10x_3p_v2_postmortem_pfc]]
- **低丰度功效**：内皮/周细胞核数少 → DEG 检验功效低；「内皮无显著 DEG」是**功效不足**的结果，不等于「内皮不受病理影响」[r1]
- **状态 vs 丰度不可辨识（本文自陈）**：snRNA-seq 无法区分细胞状态变化与差异亚群丰度/易损性；对血管区室同理 —— 不得据比例读作血管重塑[r1]。见 [[cell_state_vs_subtype_abundance_confound]]
- **WMH–认知关联不是内皮转录证据**：女性 WMH 与低认知的关联（MRI n=505）是**影像-临床**层面观察，不得回填为内皮细胞的高/低表达结论[r1]
- **血管区室未做性别分层分析**：本文的性别方向性分析集中在神经元（女性下调）与少突胶质（男性激活）；**未**给出内皮侧的性别分层 DEG[r1]

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **主 context 页**：[[mathys2019_ad_pfc_snrna_rosmap]]；`parent = endothelial_cell`（谱系锚点，见 [[endothelial_cell]]）。
- **粒度**：`cell_type` —— 本页是**大类型层级**的血管参照，不是细胞状态。
- **命名**：`id` 采用「cohort + 区室 + 语境」组织；`aliases` 收录原论文聚类标签 `End`。
- **配套（未单立页）**：按同一体例，本文周细胞区室（`ITI+`，聚类标签 `Per`）可另建 `pericyte` 子页并挂 `parent: pericyte`；当前仅在本页与 [[pericyte]] 判别节中登记其门控与角色。
- **同批相关页**：[[ad_sex_dimorphic_transcriptional_response]]（女性 WMH–认知关联的影像层背景）、[[cell_state_vs_subtype_abundance_confound]]、[[snrna_10x_3p_v2_postmortem_pfc]]（本文 assay 卡）。
- **核心签名口径（如实留白）**：本文对 `End` 仅给出 `FLT1` 单标记，故 `core_signature.rna.pos` **只写 `FLT1`**；不据泛内皮常识外推补全 `PECAM1`/`CDH5`/`CLDN5`/`VWF`（该面板见 [[endothelial_cell]]，本页未引用则不得写入签名）。
- 待补：`FLT1`/`ITI` 的蛋白层或原位验证（RNAscope/IHC）；内皮侧 AD-vs-对照逐基因 DEG 目录；周细胞侧的独立建页。