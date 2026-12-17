---
id: caf_mesenchymal_not_emt_origin_genotyping
type: feature
feature_kind: program
title: CAF Mesenchymal (Not EMT) Origin — KrasG12D/Trp53R172H Genotype Negative in All CAF Subtypes; Positive in EpCAM+ Malignant Cells
aliases: [CAF origin genotyping, CAF are not EMT-derived, KrasG12D negative CAF, CAF lineage proof PDAC]
modalities: [rna]
key_cells: [pdac_caf_apcaf_mhc2_cd74_slpi, pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_mycaf_acta2_tagln_mmp11, pdac_lipofibroblast_fabp4_car3]
---

# CAF Mesenchymal (Not EMT) Origin — Genotyping Proof

> KPC 小鼠（Kras^LSL-G12D; Trp53^LSL-R172H; Pdx1-Cre）肿瘤中，**全部 CAF 亚型（iCAF / apCAF / myCAF，及 lipofibroblast 簇）对 Kras^G12D 与 Trp53^R172H 基因分型阴性**，而 **EpCAM+ 恶性上皮细胞阳性** → CAF 不是由癌细胞经 EMT 转化而来，而是**间充质来源**[r1]。
> 该结论推翻了「apCAF 因表达 `Msln`/`Clu`/`Krt19`（与导管癌基因共享）而源自癌上皮」的替代解释[r1]。

## Composition / Mapping

- **基因分型读数**：突变型 `Kras^G12D`、`Trp53^R172H` 转录本在 CAF 各亚型中**不检出**；`EpCAM+` 恶性细胞中**检出**（阳性内部对照）[r1]
- **易被误读为 EMT 的共享基因**（小鼠 apCAF）：`Msln`, `Clu`, `Krt19`[r1]
- **pan-CAF 骨架（支持间充质身份）**：`Col1a1`, `Col1a2`, `Fap`, `Vim`, `Pdpn`, `Dcn`（人 `COL1A1`, `COL1A2`, `FAP`, `VIM`, `PDPN`, `DCN`）[r1]
- **分选前提**：CD45− / CD31− / EpCAM− / E-Cadherin− → **PDPN+**（即排除上皮与免疫/内皮身份之后）[r1]
- **PDPN 的谱系属性**：在 PanIN 与 PDAC 中经 IHC 验证为 pan-CAF 表面标记（KPC + 原位类器官模型）[r1]

## Cross-modal Behavior

- **RNA（10x Chromium v2 scRNA）**：基因分型基于**转录本层的突变等位读出**；本篇未做 DNA 层（单细胞基因组/微卫星）验证[r1]
- **原位 / 蛋白**：PDPN 蛋白层验证了「PDPN+ 而非 EpCAM+」的细胞身份；IMC 中 apCAF 为 `Collagen I+CD74+HLA-DR+` 且 **CD45−/epithelial−**[r1]
- **epithelial 排除的边界**：分选门为 **EpCAM−/E-Cadherin−**，若恶性细胞发生完整 EMT 而**同时下调 EpCAM 与 E-Cadherin**，则该排除门本身可能漏纳上皮来源细胞 → 因此基因分型（而非表面门）才是本篇的决定性证据[r1]

## Specificity & Pitfalls

- **「共享基因 → 上皮来源」的推断无效**：`Msln`/`Clu`/`Krt19` 在成纤维/间皮系亦有表达，不能作为 EMT 起源证据；判别须靠**驱动突变基因分型**[r1]
- **不能反推其他肿瘤/CAF 来源**：本结论限于 KPC 模型的可基因分型驱动突变（Kras/Trp53）；人类 PDAC 无同等基因型读出，不能直接外推「人 CAF 全部间充质来源」[r1]
- **阴性结果的灵敏度**：转录本层基因分型阴性受**测序深度（~50,000 reads/细胞）**与 dropout 限制；对**低比例污染**或**稀有 EMT 中间态**的排除力未定量 → 不可读作「绝对不存在 EMT 来源的 CAF」[r1]
- **「Kras 阴性」不等于「非恶性」**：其他恶性标记（如拷贝数/上皮 program）未在此检验；本页只覆盖驱动点突变的等位检出[r1]
- **分选策略导致的偏倚**：EpCAM−/E-Cadherin− 门本身把部分 EMT 上皮排除在外，故该结论在**以 PDPN+ 成纤维为对象**的层面上成立[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **为何重要**：apCAF 的 `Msln/Clu/Krt19` 表达是本篇最易被误读为「癌细胞 EMT 产物」的观察；基因分型阴性是该误读的**直接反驳**（见 [[apcaf_antigen_presentation_without_costimulation]]）[r1]
- **与 apCAF 可塑性并置**：apCAF 可在 2D 培养中转变为 myCAF（见 [[apcaf_to_mycaf_2d_culture_plasticity]]），但**状态可塑 ≠ 谱系可变**——谱系由基因分型锁定为间充质[r1]
- **相关**：成纤维亚型比例与分选流程见 [[elyada2019_pdac_cross_species_scrna_atlas]]、[[pdac_tme_immune_bias_low_fibroblast_yield]]；诱导轴见 [[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]][r1]