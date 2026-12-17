---
id: kupffer_cell_monocyte_derived_timd4_neg
type: cell_identity
granularity: cell_state
title: Monocyte-Derived Kupffer Cell (moKC; TIMD4−; recruited during NASH/steatosis; human cluster 9)
aliases: [moKC, monocyte-derived KC, TIMD4− KC, TIMD4-negative Kupffer cell, human cluster 9, cluster 9]
cl_id: CL:0000863
parent: kupffer_cell_cd163_vsig4
confused_with: [kupffer_cell_cd163_vsig4, samphi_scar_associated_macrophage_trem2_cd9, hepatic_transitioning_monocyte_ccr2_chil3]
core_signature:
  rna:
    pos: [VSIG4, FOLR2, CD5L, CLEC4F]
    neg: [TIMD4]
  protein:
    pos: [VSIG4, FOLR2, CD163]
---

# Monocyte-Derived Kupffer Cell (moKC; TIMD4−)

> 由**单核细胞 → KC 连续体**产生的 Kupffer cell 状态，门控核心是 `VSIG4+ FOLR2+ CD5L+` 而 **`TIMD4−`**。成年肝脏的 KC 池并非单一胚胎起源：**人 KC 池是胚胎来源与单核细胞来源的混合体**，其近端补充细胞即本页人群[r1]。小鼠中该程序在 **Western diet NASH（24–36 周）**期间被激活[r1]。

## Contexts

### Homo sapiens · Liver (non-diseased / steatotic biopsy series, cluster 9)
- **RNA** (`scRNA/snRNA`, 19 biopsies): +VSIG4[r1], +FOLR2[r1], +CD5L[r1], -TIMD4[r1]
- **Identity**: **human cluster 9** = 一批 **`TIMD4−`** 的 KC 样细胞，判读为**近期招募的单核细胞来源 KC（recently recruited moKC）**[r1]
- **Interpretation**: 人 KC 池的 `TIMD4` 双极（`+`/`−`）不是两个细胞类型，而是 **KC 池的来源构成**（embryonic vs monocyte-derived）[r1]
- **Protein** (`CITE-seq` 198-plex / `MICS` 100-plex): +VSIG4[r1], +FOLR2[r1], +CD163[r1]
- **Candidate precursor**: 极低丰度的 **Mac1（`IGSF21+`）** 群体转录组"像" moKC，被提出为候选 moKC 前体但**未获功能确认**（本批未建页，见该文献人髓系注记）[r1]

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA/snRNA`): 稳态 KC 池以 `Timd4+` 为主；`Timd4−` 成分低[r1]
- **Developmental requirement**: `Fcgr1-Cre × Acvrl1fl/fl`（CD64+ 巨噬细胞）与 `Clec4f-Cre × Acvrl1fl/fl` 均致 VSIG4+ KC 近乎完全丢失；BM 嵌合 + `Clec4f-Dtr`/DT KC 清消后 **ALK1-KO BM 在第 7 天被 KC 池淘汰**，而单核细胞池未受影响 ⇒ **ALK1 也是早期 KC 发育（含单核来源路径）的必需信号**（[[alk1_bmp9_bmp10_kc_maintenance_axis]]）[r1]

### Mus musculus · Liver (NASH / steatosis; Western diet 24–36 wk)
- **RNA** (`scRNA/snRNA`): **Timd4− KC 由单核细胞 → KC 连续体产生**，在 WD 24–36 周期间被招募进入 KC 池[r1]
- **Path of entry**: 该路径经 [[hepatic_transitioning_monocyte_ccr2_chil3]]（`Ccr2+ Chil3+` 过渡态单核细胞，cluster 11）这一中间节点[r1]
- **Disease coupling**: NASH 中 KC 池的 `Timd4−` 成分扩张；与人 steatosis 活检中"近期招募 moKC"的读出一致[r1]

## Distinguishing

- **vs [[kupffer_cell_cd163_vsig4]]（父页/正文 KC 类型页）**: 二者共享全套 KC 门控（`VSIG4+ FOLR2+ CD5L+`）；**唯一系统分层是 `TIMD4`**。本页是 `TIMD4−` 的**来源状态**，不是第二种细胞类型[r1]
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]**: SAMΦ 同为 `TIMD4−`，故 `TIMD4−` 单独**不能**判 moKC；moKC 需 `+VSIG4 +FOLR2 +CD5L` 且 `-TREM2 -CD9 -SPP1`，SAMΦ 需 `+TREM2 +CD9 +SPP1` + 纤维化间隔定位[r1]
- **vs [[hepatic_transitioning_monocyte_ccr2_chil3]]**: 过渡态单核细胞 `+Ccr2 +Chil3`，尚不携带 KC 的 `VSIG4/FOLR2/CD5L` 门控；moKC 已完成该门控获取[r1]
- **vs Mac1（`IGSF21+` 低丰度人群，本批未建页）**: Mac1 是**候选前体**（`CL:0000576` 层级，丰度极低、未功能确认）；moKC 是**已进入 KC 池**的终态[r1]
- **vs [[kupffer_cell_timd4_marco_fibrosis_loss]]**: 肝硬化语境下 `KC(1)`=`TIMD4+` 保留、`KC(2)`=`TIMD4− MARCO+` 选择性丢失（Ramachandran 2019）。本页描述的是**稳态/脂肪变中的来源分层与招募**，与肝硬化中的"选择性丢失方向"是不同对照轴，**不可互相覆盖**（见 `contradictions.md`）[r1]

## Annotation Pitfalls

- **`TIMD4` 是低丰度转录本**：在 3′ 液滴数据中阴性判定需与 `-TREM2 -CD9` 面板合用，有条件时加蛋白佐证；单基因零值不足为阴性依据[r1]
- **不得把 `TIMD4−` 直接读作"非 KC"**：`TIMD4` 标记的是*胚胎来源/长期驻留*成分，而非 KC 身份本身[r1]
- **来源分层的读出依赖平台**：酶解 scRNA-seq 会扭曲髓系比例并引入 dissociation-stress 签名，**snRNA-seq 更接近真实 in vivo 频率**；报告 moKC 占比须注明平台[r1]
- **人 n 有限**：19 例 sc/snRNA-seq 活检、4 张 Visium、15 份显微标本，患者间异质性大；cluster 9 的"近期招募"判读属**间接推断**（转录组相似 + `TIMD4−`），非克隆/脉冲追踪证据[r1]
- **人基质细胞仅由 snRNA-seq 回收**，无 CITE-seq 表面标记 —— 该限制同样影响对 moKC 前体（Mac1）的表面验证[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **granularity 说明**: 记为 `cell_state`（而非新 `cell_type`），因为 moKC 与 KC 共享 `VSIG4/FOLR2/CD5L` 门控，差异在**来源（ontogeny）与 `TIMD4` 极性**；`parent` 挂 [[kupffer_cell_cd163_vsig4]]。
- **两种"TIMD4− KC"的读法并存（已登记）**: (i) 本页 = 稳态/脂肪变中**近期单核来源招募**的 `TIMD4−` KC（Guilliams 2022）；(ii) [[kupffer_cell_timd4_marco_fibrosis_loss]] = 肝硬化中**选择性丢失**的 `TIMD4− MARCO+` KC(2)（Ramachandran 2019）。两者对照轴（稳态 vs 肝硬化；招募 vs 丢失）不同，均保留原文陈述，见 `contradictions.md`。
- Related: [[kupffer_cell_vsig4_folr2_cd5l_clec4f]], [[hepatic_transitioning_monocyte_ccr2_chil3]], [[alk1_bmp9_bmp10_kc_maintenance_axis]], [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]