---
id: epcam_trop2_gradient_bifurcation_fateid
type: feature
feature_kind: program
title: TROP2 Gradient → Bipotent Bifurcation (TROP2low hepatocyte-biased / TROP2int bipotent / TROP2high cholangiocyte)
aliases: [TROP2 gradient, TACSTD2 gradient, EPCAM+ progenitor continuum, bipotent bifurcation]
modalities: [rna, protein]
key_cells: [epcam_trop2low_hepatocyte_biased, epcam_trop2int_bipotent_progenitor, cholangiocyte_epcam_krt19_high, cholangiocyte_cxcl8_mmp7_subset]
---

# TROP2 Gradient → Bipotent Bifurcation

> 人肝 EPCAM⁺ 区室沿 **TROP2 (TACSTD2) 强度**形成一条连续体：`TROP2^low/−` → `TROP2^int` → `TROP2^high`。**FateID** 在 `TROP2^int`（clusters 1,2,5,6,7）给出**近似相等的 hepatocyte vs cholangiocyte 概率**，**StemID2 + diffusion map** 支持该点为分叉 [r1]。TROP2 强度与 hepatocyte fate bias **反相关** [r1]。

## Composition / Mapping

| 梯度层 | 伴随标记 | 命运 / 读出 |
|---|---|---|
| **TROP2^low/−** ([[epcam_trop2low_hepatocyte_biased]]) | `ALB`, `HP`, `HNF4A`, `ASGR1` | hepatocyte-biased；**无 organoid 形成能力** [r1] |
| **TROP2^int** ([[epcam_trop2int_bipotent_progenitor]]) | `HES1`, `PROX1`, `SFRP5`, `FGFR2`, `FGFR3`；`KRT19`/`CFTR` 较低；c7 为 `MUC6^high` | **putative bipotent progenitor**；organoid 形成能力最高 [r1] |
| **TROP2^high** ([[cholangiocyte_epcam_krt19_high]] / [[cholangiocyte_cxcl8_mmp7_subset]]) | `KRT19^high`, `CFTR^high`, `CD24`；`CXCL8`⁺(c8)、`MMP7`⁺(c4,c13) | cholangiocyte-biased（终末极）[r1] |

- **IHC 验证的区室标记**：`TACSTD2`(TROP2)、`FGFR2`、`TM4SF4`、`CLDN1`、`ANXA4`、`WWTR1` [r1]。IHC 将 TROP2 限制于**胆管/管道**结构 [r1]。
- **阴性/随机项**：`MKI67`/`PCNA` 仅在 `TROP2^int` **随机出现（stochastic）**，非稳定增殖态；**AFP 阴性** → 不支持 hepatoblast 样状态 [r1]。

## Cross-modal Behavior

- **RNA（mCEL-Seq2）**：梯度由 `TACSTD2` 转录本丰度 + FateID 概率定义 [r1]。
- **Protein（IHC）**：TROP2 蛋白局限于胆管/管道；`TROP2^int` 群在组织学上对应**管道界面**而非大血管/实质内 [r1]。
- **排序工具语义**：FateID bias 是**概率性倾向**，非方向性证据；StemID2/diffusion map 提供拓扑支持，但**体内谱系潜能未被证实**（in vivo lineage potential remains undemonstrated）[r1]。
- **Organoid 单细胞验证**：`TROP2^int` 单细胞培养证实**克隆性双潜能**；organoid 复现 `TROP2^low/int/high` 轴，并出现 `SERPINA1^high`（hepatocyte-biased）与 `KRT19^high`（cholangiocyte-biased）子群 [r1]。

## Specificity & Pitfalls

- **Organoid 保真度 caveat**：organoid 细胞**下调** `ALB`, `AQP1`, `SFRP5`，**上调** `MKI67`, `AGR2`, `MUC5AC`, `MUC5B` 与 WNT 信号 → 呈**类增殖/类肠化**状态，**不可当作患者源细胞的忠实替代** [r1]。
- **分离偏置**：成熟胆管细胞需剧烈消化，本文分离**富集 TROP2^int KRT19^low/−**；真实 `KRT19^high` 组织占比应更高 — 勿用簇比例反推组织组成 [r1]。
- **`AFP⁻` 不是「无祖细胞」**：AFP 阴性仅排除 hepatoblast 样状态，不排除 bipotent progenitor [r1]。
- **TROP2 不等于「祖细胞 marker」**：TROP2 **高**在成熟胆管细胞，**低/无**于 hepatocyte-biased 细胞；把 `TROP2+` 直接读作「干/祖」是极性反转错误 [r1]。
- **疾病/模型共同收敛**：[[hepatocellular_carcinoma_cell_akr1b10_il32]] 与 FRG 人源化小鼠肝细胞均获 WNT+Hedgehog 并上移 AKR1B10，**收敛到该 progenitor 程序**；因此 organoid/PDX 中的「祖细胞特征」可能部分是模型适应而非肿瘤固有 [r1]。

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., Pessaux, P., Baumert, T. F., & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. | year: 2019 | if: 50.5 | weight: 47

## Notes

- 相关 context：[[aizarani2019_human_liver_atlas]]；相关轴：[[hepatocyte_lsec_cozonation_scavenger_module]]。
- **判读顺序建议**：先定 `TACSTD2` 强度层 → 再用 `KRT19/CFTR` vs `ALB/HP/HNF4A/ASGR1` 定极性 → 最后才用 FateID/StemID2 概率作**倾向性**描述。