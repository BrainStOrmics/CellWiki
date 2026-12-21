---
id: lam_bile_duct_gpnmb_trem2_spp1
type: cell_identity
granularity: cell_type
title: Bile-Duct Lipid-Associated Macrophage (LAM; GPNMB+ TREM2+ SPP1+ CD207−; Il1b-high at steady state but LPS-hyporesponsive)
aliases: [LAM, lipid-associated macrophage, bile-duct LAM, cluster 8, murine cluster 8, GPNMB+ macrophage, TREM2+ SPP1+ macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [kupffer_cell_vsig4_folr2_cd5l_clec4f, samphi_scar_associated_macrophage_trem2_cd9, capsule_central_vein_macrophage_cd207, macro_spp1_trem2_suppressive_tnbc]
core_signature:
  rna:
    pos: [GPNMB, TREM2, SPP1, IL1B]
    neg: [CD207, VSIG4, FOLR2]
  protein:
    pos: [GPNMB, TREM2]
---

# Bile-Duct Lipid-Associated Macrophage (LAM)

> 胆管周围（门管区）的 **lipid-associated macrophage**，门控 `GPNMB+ TREM2+ SPP1+ CD207−`。小鼠为 **cluster 8**[r1]。其最反直觉的功能特征是：**稳态下比 KC 表达更多 `Il1b`，却在体内对 LPS/TLR4 低反应（hypo-responsive）**，提示一个**耐受（tolerance）程序**——促炎与抗炎细胞因子**同时**下调[r1]。诱导机制是**脂质驱动**（乙酰化 LDL 即可在体外诱导 LAM 基因），而非 niche 细胞接触（[[lam_lipid_driven_induction_acetylated_ldl]]）[r1]。

## Contexts

### Mus musculus · Liver (steady state)
- **RNA** (`scRNA/snRNA`): +GPNMB[r1], +TREM2[r1], +SPP1[r1], -CD207[r1], -VSIG4[r1], -FOLR2[r1]
- **Cluster**: 鼠髓系 11 个簇中的 **cluster 8**[r1]
- **Topography** (`Visium`, `MICS`, `Molecular Cartography`): 定位于**胆管周围（portal vein）**，与血窦内 [[kupffer_cell_vsig4_folr2_cd5l_clec4f]] 空间分离[r1]
- **Functional enrichment**: GO **immune response** 类目富集[r1]
- **Steady-state `Il1b`**: 稳态下 **`Il1b` 表达高于 KC**（不需外源刺激）[r1]
- **LPS responsiveness**: 尽管 `Il1b`-high，体内对 **LPS/TLR4 刺激呈 hypo-responsive**；促炎与抗炎细胞因子**双双降低** ⇒ 判读为可能的**耐受状态**而非单纯"低炎症"[r1]

### Mus musculus · Liver (NASH; Western diet 24–36 wk)
- **RNA** (`scRNA/snRNA`): WD LAM **更成熟**——**↓单核细胞基因、↑巨噬细胞基因**[r1]
- **Cytokines**: **↓`Il1b`**、**↓`Tnf`**、**↓`Il10`** —— 作者提出可能为**保护性（protective）**[r1]

### Homo sapiens · Liver (biopsy series; lean + steatotic)
- **RNA** (`scRNA/snRNA`, 19 biopsies): +GPNMB[r1], +TREM2[r1], +SPP1[r1]
- **Abundance**: **存在于所有患者**——**不是纤维化特异**的群体[r1]
- **Steatosis coupling**: 在 >10% 脂肪变的样本中**趋增**；**未见**纤维化/NASH（本活检队列无此病理）[r1]
- **Maturity spectrum**: 人 LAM 同时存在**未成熟与成熟**两种形态[r1]
- **Topography shift**: 人 LAM 由**胆管/门管区（lean 肝）→ peri-central 区（脂肪变区域）**迁移/偏移[r1]
- **Induction (in vitro)**: **乙酰化 LDL（ac-LDL）+ CSF1** 可在小鼠 BM 单核细胞中诱导出 LAM 基因 ⇒ **脂质驱动**[r1]
- **No niche LR pairs**: Differential NicheNet **未找到保守的 LAM 特异 ligand–receptor 对** ⇒ 与 KC 的 ALK1–BMP9/10 轴形成对照（后者是明确的 niche 依赖）[r1]

## Distinguishing

- **vs [[kupffer_cell_vsig4_folr2_cd5l_clec4f]]**: KC 为 `+VSIG4 +FOLR2 +CD5L`、血窦 periportal–mid；LAM 为 `+GPNMB +TREM2 +SPP1`、**胆管周围**。`VSIG4/FOLR2` 阴性是本页最有判别力的判别项[r1]
- **vs [[samphi_scar_associated_macrophage_trem2_cd9]]**: 二者**都是 `+TREM2 +SPP1`**，极易混注。判别轴：SAMΦ 为**肝硬化瘢痕间隔**定位 + `+CD9 +IL1B`（且为人肝硬化语境）；LAM 为**胆管周围（鼠）/ 门管→peri-central（人脂肪变）** 定位 + `-CD207` + `-CD9`（本图谱语境）。`TREM2/SPP1` 共同阳性**不具判别力**，必须用地址 + 完整 panel[r1]
- **vs [[capsule_central_vein_macrophage_cd207]]**: 后者 `+Cd207 +Cx3cr1`，位于**被膜与中央静脉**；LAM 是 `-CD207`，位于胆管/门管[r1]
- **vs [[macro_spp1_trem2_suppressive_tnbc]]**: 那是在 TNBC 肿瘤中的 `SPP1+ TREM2+` 抑制性 TAM；两者共享 `SPP1/TREM2` 程序但在**器官（肝 vs 乳腺肿瘤）与组织地址**上不同，不得视为同一实体[r1]
- **`Il1b`-high ≠ 激活/促炎**: 本页的 `Il1b` 高是**稳态**读数，而功能性 LPS 反应是**低**。用 `Il1b` 单基因判"促炎状态"会在本群上系统性读反[r1]

## Annotation Pitfalls

- **不要把 LAM 读作"纤维化/NASH 特异"**: 人 LAM **在所有患者中都存在**；把它当作纤维化标志会误判 lean 样本[r1]
- **`TREM2 + SPP1` 不足以定 LAM**: 与 SAMΦ、肿瘤 TAM 共享该程序；须加 `+GPNMB`、`-CD207`、以及**空间地址**（胆管周围 vs 瘢痕 vs peri-central）[r1]
- **`Il1b` 的双向解读**：稳态高表达 + LPS 低反应属同一事实的两面；页面记录的是**作者提出的耐受假说**，尚无机制验证[r1]
- **人 LAM 的定位随脂肪变移动**: 在 steatotic 样本中由门管区偏移至 peri-central（与脂肪变本身为 peri-central：`CYP2E1+`）；跨样本比较 LAM 比例前须先按脂肪变分层[r1]
- **LAM 功能未定义**: 作者在 caveats 中明言胆管 LAM 的**功能角色仍待确定**[r1]
- **诱导机制是脂质而非 niche**: 不要套用 KC 的 ALK1–BMP9/10 范式；Differential NicheNet 未给出保守 LAM 特异 LR 对[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **Assay**: `scRNA`（ex vivo + in vivo 酶解双流程）、`snRNA`（蔗糖梯度核提取）、`CITE-seq`、`Visium`（100-oligo CITE-seq 抗体 panel）、`MICS`（60-plex 鼠 / 100-plex 人）、`Molecular Cartography`（100-plex mRNA）、`RNAScope + 表面蛋白`共检、confocal、21 色流式；配 **Differential NicheNet** 预测配体–受体轴[r1]
- **命名说明**: 本页 `id` 使用 `lam_bile_duct_gpnmb_trem2_spp1`；文献中该群以 "LAM" 通称、小鼠为 cluster 8；人侧未给出稳定编号（人 LAM 分 immature/mature 两形）[r1]
- **Conflict status**: 与既有 `[r1]` 无 marker 极性冲突（本批为首次入库）。需注意与肝硬化 SAMΦ 的 `TREM2+ SPP1+` 表面重叠已在 `Distinguishing` 显式标注；该重叠登记于 `contradictions.md` 的 "肝 `TREM2+ SPP1+` 巨噬细胞身份：LAM vs SAMΦ" 条目。
- Related: [[lam_lipid_driven_induction_acetylated_ldl]], [[hepatic_bileduct_fibroblast_clic5_reln]]（鼠 NASH 中 `Ccl2+ Cd44+ Vcam1+` peri-portal 成纤维细胞 = 候选 LAM 招募 niche）, [[kupffer_cell_vsig4_folr2_cd5l_clec4f]], [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]