---
id: lam_lipid_driven_induction_acetylated_ldl
type: feature
feature_kind: program
title: LAM Lipid-Driven Induction (acetylated LDL + CSF1 → LAM genes in BM monocytes; no conserved LAM-specific ligand-receptor pairs)
aliases:
  - LAM induction by ac-LDL
  - lipid-associated macrophage induction
  - ac-LDL CSF1 LAM program
  - LAM lipid-driven program
modalities: [rna, spatial]
key_cells: [lam_bile_duct_gpnmb_trem2_spp1, monocyte]
---

# LAM 的脂质驱动诱导（ac-LDL + CSF1）

> 对「LAM 是如何被诱导的」这一问题的**负向 + 正向**双结论[r1]：
> **(负)** Differential NicheNet **未找到任何保守的 LAM 特异配体–受体对** ⇒ LAM 不是由某种 niche 细胞接触 / 特定配体信号诱导的；
> **(正)** 体外 **乙酰化 LDL（ac-LDL）+ CSF1** 即可在小鼠**骨髓（BM）单核细胞**中诱导出 LAM 基因程序 ⇒ 诱导是**脂质驱动**的[r1]。

## Composition / Mapping

- **诱导配方（in vitro，小鼠）**: **ac-LDL（acetylated LDL）+ CSF1** 作用于 **BM monocytes** → 诱导 [[lam_bile_duct_gpnmb_trem2_spp1]] 的核心基因程序[`Gpnmb`, `Trem2`, `Spp1`][r1]
- **LAM 核心签名**: `GPNMB+ TREM2+ SPP1+`，**`CD207−`**（区别于 [[capsule_central_vein_macrophage_cd207]]）[r1]
- **负结果的具体含义**: Differential NicheNet 在**跨物种比较**中**找不到保守的 LAM 特异 LR 对** ⇒ 无法给出一个「LAM 版 ALK1」式的专属 niche 受体轴。对比：KC 有 [[alk1_bmp9_bmp10_kc_maintenance_axis]]，LAM 无对应物[r1]
- **替代机制定位**: 因此机制定位在**代谢底物（脂质）**而非**细胞接触 / 特异配体**；这正是与 Kupffer cell 的根本差别[r1]

## Cross-modal Behavior

- **RNA（小鼠）**: 体外 ac-LDL 诱导实验 + 体内 WD-NASH LAM 签名；WD 下 LAM **更成熟**（↓monocyte genes、↑mac 标记）且 ↓*Il1b*、↓*Tnf*、↓*Il10*[r1]
- **RNA / 蛋白（人）**: 人 LAM 存在**未成熟与成熟两种形态**；`GPNMB/TREM2/SPP1` 程序在**所有患者**中检出（**非纤维化特异**）[r1]
- **空间（Visium / MICS）**: 人 LAM 位置随脂肪变性改变 —— **lean 时在 bile-duct / portal 区，statotic 时转向 peri-central**；>10% steatosis 的患者中 LAM 有上升趋势[r1]
- **超微结构风险提示**: 未成熟 LAM 与单核细胞在转录上接近，人 LAM 的「未成熟/成熟」二分是基于转录的，未做谱系追踪[r1]

## Specificity & Pitfalls

- **不要把 LAM 当「纤维化特异」**: 人 LAM 在**所有**患者中都有，`GPNMB/TREM2/SPP1` **不是** NASH/fibrosis 专属；>10% steatosis 只是**趋势性**上升，不是开关[r1]
- **不要拿 KC 的 niche 模型套 LAM**: KC 需要**强制性 stromal 配体**（ALK1–BMP9/10）；LAM **没有**保守的 LAM 特异 LR 对 —— 这是本页最重要的对照，勿混用[[alk1_bmp9_bmp10_kc_maintenance_axis]][r1]
- **ac-LDL 是「充分」不是「必需」**: 体外 ac-LDL 能诱导 LAM 基因 ⇒ **充分性**证据；**必需性**（体内阻断脂质摄取是否消去 LAM）本文未做，勿写成因果封闭[r1]
- **`TREM2`/`SPP1` 不是 LAM 专属**: 二者是多种 TAM / scar-associated macrophage 的共享程序（如 [[samphi_scar_associated_macrophage_trem2_cd9]]、[[spp1_macrophage]]）；判断 LAM 须加**空间位置**（bile duct / peri-central 迁移）与 `CD207−`[r1]
- **`Il1b` 的悖论用法**: 稳态下 LAM 的 *Il1b* 比 KC **更高**，但体内**对 LPS/TLR4 低响应**（LPS 后其促炎与抗炎细胞因子均更低）⇒ 不要把「静态 `Il1b` 高」读成「炎症性强」；这是**可能的耐受程序**，机制未定[r1]
- **不要按「fibrosis 特异」筛选人样本**: 若以 fibrosis/NASH 为纳入标准寻找 LAM，会与「所有患者均有」的观测冲突[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **方法**：Differential NicheNet 做配体–受体–靶基因预测；in vitro 用小鼠 BM 单核细胞 + ac-LDL + CSF1 做诱导验证[r1]
- 相关细胞页：[[lam_bile_duct_gpnmb_trem2_spp1]]（小鼠 cluster 8 / 人 LAM）；候选募集微环境为 NASH 中 periportal 富集的 `Ccl2+ Cd44+ Vcam1+` fibroblast[[hepatic_bileduct_fibroblast_clic5_reln]][r1]
- 相关 context：[[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **未解**：bile-duct LAM 的功能角色仍待定义；人 LAM 两种形态的谱系关系未验证[r1]
- **对比页**：[[alk1_bmp9_bmp10_kc_maintenance_axis]]（niche 配体驱动）vs 本页（脂质驱动）—— 同一个肝内巨噬细胞区室的两条不同诱导逻辑[r1]