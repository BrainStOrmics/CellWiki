---
id: kupffer_cell_vsig4_folr2_cd5l_clec4f
type: cell_identity
granularity: cell_type
title: Kupffer Cell (VSIG4+ FOLR2+ CD5L+ CXCL13+; single bona fide hepatic macrophage population; periportal-mid zonal in mouse, mid-zonal in human)
aliases: [KC, Kupffer cell, KC cluster, VSIG4+ KC, FOLR2+ KC, CD5L+ KC, hepatic resident macrophage, kupffer_cell_cd163_vsig4]
cl_id: CL:0000863
parent: kupffer_cell_cd163_vsig4
confused_with: [lssec_clec4g_lyve1, kupffer_cell_monocyte_derived_timd4_neg, lam_bile_duct_gpnmb_trem2_spp1, samphi_scar_associated_macrophage_trem2_cd9]
core_signature:
  rna:
    pos: [VSIG4, FOLR2, CD5L, CXCL13, ACVRL1]
    neg: [PECAM1, ESAM, CLEC4G, TIMD4]
  protein:
    pos: [VSIG4, FOLR2, CD163, CD169]
---

# Kupffer Cell (VSIG4+ FOLR2+ CD5L+ CXCL13+)

> 肝血窦 resident macrophage，门控 `VSIG4+ FOLR2+ CD5L+ CXCL13+`。Guilliams 2022 的跨物种空间蛋白基因组图谱给出一个核心结论：**肝脏只有 ONE bona fide Kupffer cell population** —— 既往报道的 **"KC2" / "B cell2" 簇是 LSEC 双细胞（doublet）伪影**（见 [[kc2_lsec_doublet_artifact_b_cell2]]）[r1]。KC 的发育与终身维持依赖一条 **stellate-cell BMP9/BMP10 → KC ALK1 (ACVRL1) → SMAD4** 的基质–巨噬细胞互作轴（[[alk1_bmp9_bmp10_kc_maintenance_axis]]），在 7 个物种中保守[r1]。

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA/snRNA`): +VSIG4[r1], +FOLR2[r1], +CD5L[r1], hi:CXCL13[r1], +ACVRL1[r1], -PECAM1[r1], -ESAM[r1]
- **Protein** (`CITE-seq`, 107–161-antibody panel): +VSIG4[r1], +FOLR2[r1], +CD163[r1], +CD169[r1]
- **Spatial** (`Visium`, `MICS` 60-plex, `Molecular Cartography`): KC 占据 **periportal + mid zone**（门管区–中带），不进入中央静脉区[r1]
- **Zonation**: 小鼠 KC 为 **periportal–mid** 带状分布；与 [[lssec_clec4g_lyve1]] 共同构成血窦的清除（scavenger）极[r1]
- **Niche dependency**: `Fcgr1-Cre × Acvrl1fl/fl`（CD64+ 巨噬细胞）与 `Clec4f-Cre × Acvrl1fl/fl`（已分化 KC）**均导致 VSIG4+ KC 近乎完全丢失**；配体 `Gdf2 (BMP9)`/`Bmp10` 来自 [[hepatic_stellate_cell]]；ALK1-Fc trap 阻断发育而 TGFβRII-Fc 仅微弱作用 ⇒ 驱动轴是 **BMP9/10 → ALK1 → SMAD4**，非 TGF-β[r1]
- **Maintenance vs ontogeny**: BM 嵌合 + `Clec4f-Dtr` + DT KC 清消（肝屏蔽）显示 **ALK1-KO BM 在第 7 天即于 KC 池中被竞争掉**，但在单核细胞中被淘汰不明显、VSIG4− 巨噬细胞仅边缘 ⇒ ALK1 同时是**早期 KC 发育**与**成年维持**的必需信号[r1]
- **Homeostatic crosstalk**: LSEC–KC 的 **DLL–NOTCH** 通讯保守且在稳态即存在，**非肿瘤/纤维化特异**（[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]）[r1]
- **Conservation**: ALK1 轴预测在 **7 个物种**（小鼠、人、猕猴、猪、仓鼠、鸡、斑马鱼）中诱导保守 KC 基因[r1]

### Homo sapiens · Liver (non-diseased / steatotic biopsy series)
- **RNA** (`scRNA/snRNA`, 19 biopsies): murine top-25 KC 签名可跨物种锚定人 KC[r1]; +VSIG4[r1], +FOLR2[r1], +CD5L[r1], +CXCL13[r1]
- **Protein** (`CITE-seq` 198-plex; `MICS` 100-plex; flow; confocal, 冰冻与石蜡切片): **VSIG4 是最佳表面标记**，与 [[lssec_clec4g_lyve1]] 不重叠[r1]
- **Zonation**: 人 KC **偏 mid-zonal**（中带），与小鼠的 periportal–mid 分布不同[r1]
- **Localization axis (predicted)**: 人 KC 的定位由 LSEC 来源 **CCL23/CCL14** + hepatocyte 来源 **CCL16** → KC **CCR1** 介导（[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]]）；CCR1 在此语境为**人特异受体**，小鼠使用其他趋化因子[r1]
- **Pool composition**: 人的 KC 池是**胚胎来源与单核细胞来源的混合体**；`TIMD4−` 的第 9 簇判为**近期招募的 moKC**（[[kupffer_cell_monocyte_derived_timd4_neg]]）[r1]
- **Steatosis**: 除髓系比例外，整体细胞分布基本不受脂肪变影响[r1]

### Mus musculus · Liver (NASH; Western diet 24–36 wk)
- **RNA** (`scRNA/snRNA`): KC 池中出现 **Timd4− 单核细胞来源 KC**（moKC，[[kupffer_cell_monocyte_derived_timd4_neg]]）[r1]
- **Remodeling**: WD-NASH 中 CTL 上升（人脂肪变活检中未见）[r1]

## Distinguishing

- **vs [[lssec_clec4g_lyve1]]**: LSEC 为 `+CLEC4G +LYVE1 +FCN3 +PECAM1 +ESAM`；KC 为 `+VSIG4 +FOLR2 +CD5L` 且 `-PECAM1 -ESAM`。**关键陷阱**：`CD206/ESAM/CD26/CD31/CD38` 全部是 **LSEC 标记**，共表达即为双细胞，不得读作"第二群 KC"（见 [[kc2_lsec_doublet_artifact_b_cell2]]）[r1]
- **vs [[kupffer_cell_monocyte_derived_timd4_neg]]**: moKC 是 `TIMD4−`，KC 稳态池主体为 `TIMD4+`；二者是同一 `VSIG4+` 门控下的**来源（ontogeny）层**区分，而非两种细胞类型[r1]
- **vs [[lam_bile_duct_gpnmb_trem2_spp1]]**: LAM 为 `+GPNMB +TREM2 +SPP1`、`-CD207`，定位**胆管周围（门管区）**；KC 为 `+VSIG4 +FOLR2 +CD5L`，定位血窦 periportal–mid[r1]
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]**: SAMΦ 为 `+TREM2 +CD9 +SPP1`，位于纤维化间隔；KC 位于血窦/实质[r1]
- **vs [[capsule_central_vein_macrophage_cd207]]**: 后者 `+Cd207 +Cx3cr1`，位于**被膜与中央静脉**，不占肝实质血窦[r1]
- **vs [[macrophage]] (generic)**: `+VSIG4` + 肝 resident 定位 + `ACVRL1` 依赖共为锚点；单核来源炎性巨噬细胞缺 `VSIG4`[r1]
- **⚠️ `FOLR2` 不是肿瘤特异标记**: 既往被当作 tamo/TAM 特异；本图谱明确 **FOLR2 只是 KC（及 resident 巨噬）程序的一部分**，不构成肿瘤特异性（[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]）[r1]

## Annotation Pitfalls

- **"KC2" 是伪影不是第二种 KC**: 既往两篇文献报道的 KC2 / B cell2 簇**无 unique DEG**，仅表现为 `CD206/ESAM/CD26/CD31/CD38`（全是 LSEC marker）共表达 ⇒ LSEC doublet[r1]。任何新数据的 myeloid 聚类若出现"第二群 KC"，先做此项阴性对照。
- **消化 vs 核提取**: snRNA-seq 在**复原真实 in vivo 细胞频率**上优于酶解 scRNA-seq；酶解系统性偏置髓系组分并诱导 dissociation-stress 签名[r1]。判读 KC 比例须标明平台。
- **CD5L 的 mRNA 特异、蛋白面仍未定**: CD5L **mRNA 为 KC 特异**；表面蛋白替代仍以 **VSIG4** 为首选[r1]。
- **跨物种带状分布差异**: 小鼠 periportal–mid vs 人 mid-zonal；不得把小鼠 zonation 比例直接搬运到人切片[r1]。
- **cDC 与巨噬细胞在 mRNA 斑点水平无法单细胞分辨**: 需 `RNAScope + 表面蛋白`共检（CD103 表面标记不足）[r1]。

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **建页说明**: 本库既有 [[kupffer_cell_cd163_vsig4]] 已收录该细胞（Aizarani 2019，非患病肝，mCEL-Seq2，`CD163+ VSIG4+` 门控，报告为"异质、无命名亚群"）。本页作为其子页，以 Guilliams 2022 的空间蛋白基因组证据补齐：① 单一 bona fide KC 群体（否定 KC2）、② VSIG4/FOLR2/CD5L/CXCL13 四联门控、③ periportal–mid（鼠）/ mid-zonal（人）带状定位、④ ALK1–BMP9/10 基质依赖轴。
- **Conflict status**: 与父页及其他已入库文献**无 marker 极性方向冲突**——父页的"异质、未命名子类"与本文的"单一群体 + TIMD4 来源分层"是**数据集与粒度差异**，且本文的 heterogeneity 已被重新归因为（i）来源分层（TIMD4±）、（ii）LSEC doublet（KC2）。因此方括号内按 append-only 追加 [r1]；详见 `contradictions.md` 中 "Kupffer cell 异质性：Aizarani 2019 vs Guilliams 2022" 条目。
- **Assay 覆盖**: `scRNA`（ex vivo 与 in vivo 酶解双流程对照）、`snRNA`（蔗糖梯度核提取）、`CITE-seq`（鼠 107–161-plex / 人 198-plex）、`Visium`（含被膜包埋切片，100-oligo CITE-seq 抗体 panel）、`MICS`（60-plex 鼠 / 100-plex 人）、`Molecular Cartography`（100-plex mRNA）、`RNAScope`、21 色流式、confocal[r1]
- **Scale**: 鼠 185,894 cells/nuclei（17 cell types）；人 167,598 cells/nuclei（19 biopsies，4 Visium 切片，15 显微镜标本）[r1]
- Related: [[alk1_bmp9_bmp10_kc_maintenance_axis]], [[kc2_lsec_doublet_artifact_b_cell2]], [[human_kc_localization_ccr1_ccl23_ccl14_ccl16]], [[hepatic_lsec_kc_notch_crosstalk_homeostatic]], [[kupffer_cell_timd4_marco_fibrosis_loss]], [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]