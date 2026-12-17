---
id: lung_inflammaging_il6_il1b_tnf_ifng_axis
type: feature
feature_kind: program
title: Lung Inflammaging Program — II6/Il1b/Tnf/Ifng up, MHC-I up, Ig genes up, Pparg/Il10 down, mitochondrial OXPHOS down
modalities: [rna, protein]
aliases: [Inflammaging, Lung inflammaging, Age-associated inflammation program, II6/Il1b/Tnf/Ifng axis]
key_cells: [alveolar_macrophage_aged_gpnmb_spp1, at2_aged_high_cholesterol_lipid_loaded, nonclassical_monocyte_cx3cr1_homing]
---

# Lung Inflammaging Program (Il6 / Il1b / Tnf / Ifng axis)

> 小鼠肺衰老的**泛组织炎性签名**：`Il6`、`Il1b`、`Tnf`、`Ifng` 及其靶基因在**多数细胞类型**中一致上调，同时**MHC-I 上调**、**免疫球蛋白基因上调**，而 **`Pparg`/`Il10` 下调**、**线粒体 OXPHOS 下调** —— 「炎症↑ + 代谢↓ + 抗炎/脂质调控↓」的三向位移[r1]。

## Composition / Mapping

- **上行分支（up）**[r1]：
  - **细胞因子**：`Il6`, `Il1b`, `Tnf`, `Ifng`（与 **IFN-γ 签名**整体上升）；
  - **MHC-I**：见 [[aging_mhc1_upregulation_epithelial_flow_validated]]（AT2 上有流式蛋白验证）；
  - **Ig genes**：免疫球蛋白基因家族上调（B/浆细胞区室扩张的组成贡献需另行扣除，见 [[bulk_deconvolution_dirichlet_mds]]）。
- **下行分支（down）**[r1]：
  - `Pparg`（脂质/抗炎转录调控）、`Il10`（抗炎细胞因子）；
  - **线粒体 OXPHOS** 基因程序下降。
- **细胞类型分布（关键限制，勿泛化）**[r1]：
  - **`Il1b` 签名只在**毛细血管内皮、间皮、平滑肌***三类**中上升 —— **不是**泛间充质效应；
  - **`Stat1` 靶基因只在经典单核（`Ly6c2+`）上升**，非经典单核（`Ly6c2−`，见 [[nonclassical_monocyte_cx3cr1_homing]]）**不升**；
  - **IFN-γ 签名↑ + `Il10`↓** 则是更广的跨类型趋势。

## Cross-modal Behavior

- **RNA（Drop-seq 整肺，主模态）**：程序层面由差异表达基因集/通路打分得出，非单基因判据 —— 见 [[dropseq_scrna_whole_lung_angelidis2019]] [r1]
- **Protein**：仅在 **AT2 的 MHC-I** 一支得到流式验证（`Epcam+` 细胞，[[aging_mhc1_upregulation_epithelial_flow_validated]]）；**细胞因子本身未做蛋白定量**（无血清 IL-6/TNF 测量）[r1]
- **Bulk 去卷积混杂**：免疫细胞（T、嗜酸性粒细胞、经典单核）比例随年龄上升，故 bulk 层的「炎症基因↑」有相当部分来自**组成位移**而非细胞内诱导 —— [[bulk_deconvolution_dirichlet_mds]] [r1]
- **蛋白组侧**：整组织 shotgun MS 显示 213 个蛋白改变（FDR<10%），其中一部分为炎症/基质蛋白，但**未**构成独立的「炎症蛋白签名」主结论；ECM 侧的解读见 [[aged_lung_matrisome_remodeling_32_proteins]] [r1]
- **与转录噪声的关系**：见 [[aging_transcriptional_noise_increase]]（噪声↑ 与均值位移是**两条独立轴**，不可互推）[r1]

## Specificity & Pitfalls

- **禁止写成「全肺普遍上调」**：`Il1b` 限于毛细血管内皮 / 间皮 / 平滑肌；`Stat1` 靶基因限于 `Ly6c2+` 经典单核。任何页面引用本程序必须带这两条限定[r1]
- **「MHC-I↑」是支线，不是本程序的定义**：MHC-I 另有独立蛋白验证的 feature 页（[[aging_mhc1_upregulation_epithelial_flow_validated]]）[r1]
- **`Il10`↓ 与 `Il6`↑ 的方向对立不是矛盾**：抗炎与促炎分支同时退行/上行，属同一「去约束」图景；不要当成互相否证[r1]
- **OXPHOS↓ 不能直接读作「线粒体数量↓」**：仅为 mRNA 层面基因程序；线粒体拷贝数与形态未测[r1]
- **勿与感染/急性炎症混淆**：这是**稳态老年肺**的基线位移（无感染、无 LPS 刺激），强度远低于急性炎症[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **上游 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]] [r1]
- **关联 aged substates**：[[alveolar_macrophage_aged_gpnmb_spp1]]（`Cebpb`↑、`Spp1`/`Gpnmb`/`Mfge8`↑，同时失去 `Ear1`/`Ear2` 抗病毒核糖核酸酶）、[[at2_aged_high_cholesterol_lipid_loaded]]（MHC-I↑、Nrf2↑、mTOR↑）[r1]
- **上游调控推断**：IPA 分析（`|z|>2`）用于给出候选上游 TF；见 [[dropseq_scrna_whole_lung_angelidis2019]] [r1]
- **待补**：人肺同类 program 的可比打分；血清/灌洗液细胞因子蛋白定量；老年肺对 LPS/病毒二次刺激的反应性（当前无二次刺激实验）[r1]