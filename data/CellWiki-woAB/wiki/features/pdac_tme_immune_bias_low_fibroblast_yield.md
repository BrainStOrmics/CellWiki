---
id: pdac_tme_immune_bias_low_fibroblast_yield
type: feature
feature_kind: program
title: PDAC TME Sampling Bias — Immune-Dominated Viable Fraction (~89% human, ~87% myeloid mouse), Very Low Fibroblast Yield (~2%), Mouse T-Cell Exclusion
aliases: [PDAC dissociation bias, low CAF yield, PDAC fibroblast enrichment sorting, PDAC immune-dominated scRNA fraction]
modalities: [rna, protein]
key_cells: [pdac_caf_mycaf_acta2_tagln_mmp11, pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_apcaf_mhc2_cd74_slpi, pdac_lipofibroblast_fabp4_car3]
---

# PDAC TME Sampling Bias — Immune-Dominated Viable Fraction, Very Low Fibroblast Yield

> PDAC 解离后的**活细胞分数被免疫细胞主导**（人 **~89% 免疫**；小鼠 **~87% 髓系**），而成纤维细胞仅 **~2%**（人 **1.75%**，小鼠 ~2%）→ **不做成纤维富集分选就无法刻画 CAF 亚型**[r1]。小鼠 B/T 淋巴细胞**显著少于**人，与 PDAC 的「T 细胞排斥」免疫抑制表型一致[r1]。

## Composition / Mapping

- **人（21,200 活细胞 / 15 簇）**：~89% 免疫；成纤维细胞 **1.75%**（簇 7，多数为肿瘤来源）；→ 专门成纤维富集分选得 **962 个成纤维细胞** → 2 亚簇（iCAF / myCAF）[r1]
- **小鼠 KPC（11,260 活细胞 / 12 簇）**：~87% 髓系（巨噬细胞 + 中性粒细胞）；成纤维细胞 ~2%；→ 成纤维富集分数（8,443 细胞 / 10 簇）中得 **4,012 个成纤维细胞** → 3 亚簇（iCAF / apCAF / myCAF）[r1]
- **CAF 分选门（富集策略）**：CD45− / CD31− / EpCAM− / E-Cadherin− → **PDPN+** → 其内 **Ly6C+ = iCAF**、**MHCII+ = apCAF**、**MHCII/Ly6C 双阴 = myCAF**[r1]
- **稀有簇**：EMT-like 簇（小鼠簇 12）来自**单只小鼠** → 单样本驱动的簇，不能当稳定亚型[r1]
- **淋巴系跨物种落差**：小鼠 B/T 淋巴细胞比例显著低于人[r1]

## Cross-modal Behavior

- **RNA（10x Chromium v2 scRNA）**：上述比例均为**解离后活细胞（viable-cell）层**的读数，非组织层细胞组成 → 不可作组织学比例引用[r1]
- **蛋白 / FACS（分选层）**：谱系门控依赖表面蛋白（CD45、CD31、EpCAM/E-Cadherin、PDPN、Ly6C、MHC-II）；**MHC-II 与 Ly6C 的表面状态依赖环境**（apCAF 培养后丢 MHC-II，见 [[apcaf_to_mycaf_2d_culture_plasticity]]）[r1]
- **组织层（对照）**：PDPN 在 PanIN 与 PDAC 的 IHC 中为 pan-CAF 标记；IMC 显示 apCAF 为 `Collagen I+CD74+HLA-DR+` 且 CD45−/epithelial− → 组织层确有 CAF，与低捕获产率不矛盾[r1]

## Specificity & Pitfalls

- **「~2% 成纤维」是捕获/存活偏倚，不是生物学丰度**：PDAC 以促结缔组织增生（desmoplastic）著称，成纤维细胞在组织中丰富；其活细胞分数极低反映**酶解耐受差 + 免疫细胞存活优势**[r1]
- **免疫主导分数的下游后果**：如果按总细胞数推断髓系/T 淋巴比例，会把**采样偏倚读成免疫排斥**；小鼠 B/T 淋巴细胞「显著更少」这一比较本身也受同一偏倚影响（两个物种的解离/存活敏感性可能不同）[r1]
- **人侧 CAF 数太少（n=962）**：人 apCAF **不形成独立簇**（混入 iCAF，20.9% CAF 共表达 HLA-DRA + CD74）——低细胞数是最可能的直接原因之一[r1]
- **不许用总细胞比例做跨物种免疫组成对照**，除非两侧使用一致的富集与分选策略[r1]
- **EMT-like 簇（簇 12）的样本依赖性**：单只小鼠来源 → 不得作为独立 CAF/恶性亚型登记[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **样本量**：人 = 6 例未治疗原发 PDAC + 2 例癌旁正常胰腺；鼠 = 4 例 KPC 肿瘤（CAF 频率统计另用 20 例 KPC 肿瘤：apCAF 10.3%、iCAF 44.4%、myCAF 45.3%）[r1]
- **必需方法学前置**：任何引用 PDAC scRNA 免疫组成的研究都应核对是否做 CAF 富集分选（见 [[elyada2019_pdac_cross_species_scrna_atlas]]）[r1]
- **平台参数**：~50,000 reads/细胞；CellRanger v1.3（hg19/mm10）；BH t-SNE 上 DBSCAN 聚类[r1]
- **数据可得性**：鼠 GEO GSE129455；人 dbGaP[r1]
- **本页归属**：单一图谱来源（Elyada 2019）[r1]