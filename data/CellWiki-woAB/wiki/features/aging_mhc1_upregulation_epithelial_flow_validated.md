---
id: aging_mhc1_upregulation_epithelial_flow_validated
type: feature
feature_kind: program
title: Aging MHC Class I Upregulation in AT2 (H2-K1, H2-Q7, H2-D1, B2m) — Flow-Cytometry Validated on Epcam+ Cells
modalities: [rna, protein]
aliases: [Aging MHC-I upregulation, MHC class I aging, H2-K1 H2-Q7 H2-D1 B2m]
key_cells: [at2_aged_high_cholesterol_lipid_loaded]
---

# Aging MHC Class I Upregulation (AT2, flow-validated)

> 老年 AT2 的 **MHC-I 经典基因**（`H2-K1`、`H2-Q7`、`H2-D1`、`B2m`）整体上调，且在 **`Epcam+` 细胞**上由**流式细胞术完成蛋白层验证** —— 本研究中**极少数**拿到蛋白级确认的 age-DE 签名之一[r1]。

## Composition / Mapping

- **上调基因**：`H2-K1`（经典 MHC-Ia 重链）、`H2-Q7`（MHC-Ib / Qa 家族）、`H2-D1`（经典 Ia）、`B2m`（β2-微球蛋白，MHC-I 装配必需）[r1]
- **归属**：属于 [[lung_inflammaging_il6_il1b_tnf_ifng_axis]] 的**上行分支**（MHC-I↑ 与 IFN-γ 签名↑ 一致）；但 MHC-I **本身**是无菌稳态老年肺的基线位移，不是急性炎症[r1]
- **细胞定位**：本特征在 **AT2**（[[at2_aged_high_cholesterol_lipid_loaded]]）中报告；**未**做全细胞类型的 MHC-I 蛋白层定量[r1]

## Cross-modal Behavior

- **RNA（Drop-seq 整肺）**：4 个基因一致上调（AT2 的 121 个 DE 基因之一）[r1]
- **Protein（流式，`Epcam+` 细胞）**：**唯一**的蛋白层确认 —— 门控为 **`Epcam+` 上皮细胞**，故 MHC-I 蛋白升高读作「上皮（AT2 为主）区室」的结论，而非全肺[r1]
- **注意门控层级**：`Epcam+` 是一个**混合上皮群**（AT2、AT1、气道 club/ciliated 等）；论文未在此实验中以 proSP-C 二次门控 —— 「AT2」归属依赖单细胞 mRNA 侧[r1]
- **与蛋白组的对照**：整组织 shotgun MS 的 213 个 regulated proteins 以基质/分泌蛋白为主；MHC-I 的**蛋白层增益**主要来自**流式**而非 MS —— 与 [[collagen_iv_mrna_protein_decoupling_aging]] 的「mRNA↓ / 蛋白↑」形成对照：本条是 **mRNA↑ 且蛋白↑（同向）**[r1]

## Specificity & Pitfalls

- **同向 ≠ 无坑**：MHC-I 蛋白升高部分可能是**组成效应**（如上皮细胞内 AT2 相对占比变化）—— 论文的 `Epcam+` 门控不能排除此可能；对照可用 proSP-C+ 门内定量（未做）[r1]
- **不要与 MHC-II 混淆**：本特征仅限 **MHC-I**（`H2-K1`/`H2-D1`/`B2m`/`H2-Q7`），**不含** MHC-II（`H2-Aa`/`H2-Ab1`）结论；AT2 的 MHC-II 在哺乳动物肺泡上皮先验中存在，但本页不外推[r1]
- **`B2m` 的读法**：`B2m` 属 MHC-I 装配必需且**可被干扰素/炎症广泛诱导**，其升高不可单独作为 MHC-I 复合体整体升高的证据；须与 `H2-K1`/`H2-D1` 同读[r1]
- **不许把「流式验证」外推为「所有年龄签名都有蛋白验证」**：本文 121–125 个 DE 基因中仅**少数**有蛋白层验证（MHC-I 流式、`proSP-C+` LipidTox、`CD45−` Nile-red、`Foxj1`/`CC10` 免疫染色）[r1]
- **物种**：小鼠基因名（`H2-K1`/`H2-D1`）；人类对应为 `HLA-A/B/C`、`B2M` —— 见 [[human_lung_types_mouse_evolution_divergence]]，**勿**直接沿用小鼠符号做人肺注释[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **为何建 feature 页**：MHC-I 是**跨类型、跨器官的衰老主题**（inflammaging 的表面呈现），且本页是全库中**少见的有蛋白层确认**的衰老上皮签名 —— 可作为「mRNA-起、蛋白-证」的范例[r1]
- **上游 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]]；单细胞工作流见 [[dropseq_scrna_whole_lung_angelidis2019]] [r1]
- **待补**：MHC-I 在 AT2 vs AT1 vs 气道上皮的**分门定量**（proSP-C+ 门内流式）；MHC-I 蛋白在 MS 蛋白组中的对应信号；人肺同轴线（`HLA-A/B/C` + `B2M`）[r1]