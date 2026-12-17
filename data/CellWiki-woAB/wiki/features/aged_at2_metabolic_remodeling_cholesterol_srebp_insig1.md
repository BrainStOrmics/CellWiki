---
id: aged_at2_metabolic_remodeling_cholesterol_srebp_insig1
type: feature
feature_kind: program
title: Aged AT2 Metabolic Remodeling — cholesterol biosynthesis (SREBP/Srebf2 predicted active, Insig1 reduced, 25 Insig1-repressed targets up) + Scd1 + Nrf2 + mTOR; neutral lipid accumulation (LipidTox, Nile red flow)
modalities: [rna, protein]
aliases: [Aged AT2 cholesterol program, AT2 SREBP-Insig1 axis, Aged AT2 lipid remodeling]
key_cells: [at2_aged_high_cholesterol_lipid_loaded, lipofibroblast_human_lung, airway_club_cell]
---

# Aged AT2 Metabolic Remodeling — Cholesterol / SREBP-Insig1 + Scd1 + Nrf2 + mTOR

> 老年 **AT2** 的代谢中心结论：**胆固醇生物合成是富集最显著的类别**，并伴随 **`Scd1`↑**、**Nrf2 氧化应激程序↑**、**mTOR 信号↑** 与**中性脂质累积**（流式 + 染色二次确认）。论文的**唯一**带**蛋白/表型层**验证的代谢程序[r1]。

## Composition / Mapping

- **胆固醇生物合成（top enriched category）**[r1]：
  - 生信预测 **SREBP / `Srebf2` 激活**；
  - **`Insig1` 表达下降**（Insig1 是 SREBP 的负调控因子，其下降与 SREBP 激活**同向**）；
  - **25 个受 Insig1 抑制的靶基因上调** —— 这是「激活是被推断出来的」的**操作化证据链**（不是直接测 SREBP 蛋白/切割）。
- **`Scd1`↑**：Δ9-去饱和酶 —— 提示**单不饱和脂肪酸合成/应激脂质**轴，与胆固醇分支并行[r1]
- **Nrf2（`Nfe2l2`）氧化应激签名↑**：**与 club 细胞方向相反**（club 中同一签名**下降**）—— 见 [[aged_airway_ciliated_club_ratio_shift]] [r1]
- **mTOR 信号↑**：**AT2 与 club 均↑**，但**纤毛细胞与 goblet 细胞无 mTOR 升高** —— mTOR 激活是「分泌/祖细胞近端」性状，而非气道泛特征[r1]
- **规模**：AT2 共 **121 个 DE 基因**[r1]

## Cross-modal Behavior

- **RNA（Drop-seq）**：以上全部为转录层读出[r1]
- **Protein / 表型层（本特征的核心价值）**[r1]：
  - **LipidTox** 染色在 **proSP-C+ AT2** 中阳性（中性脂质累积）；
  - **Nile-red 流式 MFI 升高**出现在 **`CD45−` FSC-hi 与 FSC-lo** 两个组分中，而 **`CD45+` 组分不升高** —— 即脂质累积是**非免疫（上皮/基质）区室**的现象。
- **流式门控的坑**：Nile-red 的血清/背景与固定方案会影响 MFI 解读；论文以 `CD45+` 组分作**内部阴性对照**，此设计必须保留在引用中[r1]
- **蛋白组侧（整组织 shotgun）**：未给出 SREBP 通路的蛋白层定量；「SREBP 激活」结论停留在 **mRNA + 通路推断**（IPA 上游调控，见 [[dropseq_scrna_whole_lung_angelidis2019]]）[r1]

## Specificity & Pitfalls

- **细胞类型特异性是本特征的定义**：胆固醇生物合成升高**只在 AT2 与脂成纤维细胞**中出现（**仅此两类**）—— 见 [[at2_lipofibroblast_cholesterol_coaging_axis]]。不得把它写成「老年肺普遍脂代谢上调」[r1]
- **Nrf2 双向性（最大混淆点）**：AT2 **↑**、club **↓**。跨页引用时必须标注细胞类型（见 [[aging_transcriptional_noise_increase]] 的 AT2 范例地位与 club 对照）[r1]
- **mTOR 不是 AT2 独有**：AT2 + club ↑，**纤毛与 goblet 不升**；三条气道类型形成干净的**三分区**特异性，不可简化为「老年气道 mTOR↑」[r1]
- **SREBP「激活」是推断**：仅凭 `Insig1`↓ + 25 个受抑靶基因↑ + IPA 预测；**无** SREBP 切割体蛋白/核转位证据[r1]
- **脂质累积的细胞定位要小心**：Nile-red 升高在 `CD45−` 组分（含上皮 + 基质），无法在该面板内区分 AT2 与脂成纤维细胞 —— 需借助 proSP-C 共标（论文用 LipidTox + proSP-C 完成）[r1]
- **勿套用人类 AT2 结论**：本页为小鼠 24-mo；人 AT2 的脂代谢程序以 [[human_lung_cell_atlas_travaglini2020]] 与 [[human_lung_types_mouse_evolution_divergence]] 为参照，不可直接迁移[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **对应 cell_identity**：[[at2_aged_high_cholesterol_lipid_loaded]]（Aged AT2 state，121 DE genes）[r1]
- **上游 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]] [r1]
- **与 ATP 结合盒/表面活性物质的关系**：AT2 身份内核（`Sftpc`/`Sftpa1`/`Etv5`）保持，见 [[at2_quiescent_wif1_hhip]]；本特征是在**身份不变**前提下的**代谢重塑**[r1]
- **待补**：SREBP2 切割体/核转位的蛋白层验证；胆固醇含量直接定量（生化/质谱）；人 AT2 的同一轴线；脂质累积与 mTOR↑ 的因果次序（目前仅为共现）[r1]