---
id: cortical_interneuron_ganglionic_eminence_arrival_timing
type: feature
feature_kind: program
title: Ganglionic-Eminence Interneuron Arrival Timing (MGE from 6 p.c.w.; CGE from 9 p.c.w.)
aliases: [GE interneuron arrival timing, MGE CGE cortical recruitment timing, interneuron migration schedule 5-14 pcw]
modalities: [rna]
key_cells: [forebrain_gabaergic_radial_glia_dlx2_human_fetal, cortical_interneuron_sst_calb1, cortical_interneuron_pvalb_ca8]
---

# Ganglionic-Eminence Interneuron Arrival Timing

> 人类妊娠后 5–14 周（p.c.w.）端脑内，**MGE 来源**的中间神经元自 **6 p.c.w.** 起进入皮质与海马，**CGE 来源**者自 **9 p.c.w.** 起——支持**先 MGE、后 CGE 的顺序募集**；而**「LGE 来源的皮质中间神经元」被判为误解剖（misdissection）**[r1]。

## Composition / Mapping

- **顺序时间表**：MGE → 皮质/海马 **from 6 p.c.w.**；CGE → 皮质/海马 **from 9 p.c.w.**[r1]。
- **谱系门控**：端脑 GE 谱系为 `FOXG1+` / `EMX1−` 的 `DLX2+` 簇（见 [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]]）[r1]。
- **谱系内分支**：从 radial glia、glioblasts 与**两类 IPC** 出发，进入 GE-marker 定义的与神经元的分支[r1]。
- **NHLH1 阴性**：该谱系**未检出 NHLH1**——与皮质兴奋谱系的 `NHLH1+` neuroblast 形成判别对照（见 [[neuroblast_nhlh1_human_developing]]）[r1]。
- **皮质内早期 GABAergic 的分子标志**：5 p.c.w. 的 mantle-zone 群体以 `NRXN3`、`STMN2` 标记（晚期 GABAergic neuroblast）[r1]。

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**：本特征的证据是**按 p.c.w. 的簇出现顺序**，而非单细胞基因签名；分组依据为 GE 区域 marker[r1]。
- **解剖来源与空间一致性**：EEL FISH / Visium 空间域验证用于复核「异位」群体是否真位于取材边界之外（见 [[eel_fish_spatial]]）[r1]。
- **无蛋白/谱系追踪**：Braun 2023 未提供谱系追踪（lineage tracing）或蛋白层证据，时间为**相关性**推断而非因果[r1]。

## Specificity & Pitfalls

- **`FOXG1−` 排除非端脑的「类中间神经元」（首要坑点）**：间脑/丘脑/下丘脑存在 `DLX2+` 与 `DLX2−` 的中间神经元样细胞——`FOXD1+`（6 p.c.w.）、`CALB2+`（8 p.c.w.）——它们在转录组上「像中间神经元」但为 **`FOXG1−`**，因此**不属于**端脑皮质中间神经元，须按 `FOXG1` 状态逐出[r1]。
- **MGE → 丘脑的反向迁移**：14 p.c.w. 丘脑存在 `MGE-marker+`/`FOXG1+` 的 minor trajectory（`CRABP1+` 神经元），支持**MGE → 丘脑**的迁移；不要把这种「端脑样但位于丘脑」的群体与上面的 `FOXG1−` 群体混为一谈[r1]。
- **LGE→皮质 记录 = 误解剖，不是阴性生物学**：解剖取材跨越边界会把 LGE 细胞带入皮质样本；因此**不得**据此判定`cortical_interneuron`的细胞来源，也不得据此主张「LGE 不产生皮质中间神经元」[r1]。
- **时间 ≠ 因果**：簇「出现于某 p.c.w.」可被**采样密度**掩盖——晚 p.c.w. 覆盖更稀（13–14 p.c.w. 不全），因此「9 p.c.w. 才出现」的下限应保守读取[r1]。
- **14 p.c.w. 丘脑仅 1 个样本**：丘脑相关结论（尤其 MGE→丘脑轨迹）为**单样本证据**，复制性未知[r1]。
- **不正确地把 `DLX2` 当泛中间神经元门控**：`DLX2` 在 GE 前体与部分间脑/下丘脑群体中均可阳性，须联合 `FOXG1+` / `EMX1−` 使用[r1]。
- **`radial glia`→`glioblast` 二分边界为任意切分**（作者自陈）：GE 谱系中的 radial glia/glioblast 分段因此不是离散开关[r1]。

## References

- [r1] Braun, E., et al. (2023). Comprehensive cell atlas of the first-trimester developing human brain. Science. 10.1126/science.adf1226 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- 本页与 [[forebrain_gabaergic_radial_glia_dlx2_human_fetal]] 为「身份页 ↔ 时序程序页」的关系[r1]。
- 与 [[regional_glial_identity_retention_human_fetal]] 的呼应：GE 前体同样保留区域（MGE/CGE/LGE）身份再分化[r1]。
- 皮质中间神经元亚型（[[cortical_interneuron_sst_calb1]]、[[cortical_interneuron_pvalb_ca8]]）在本窗口尚未成熟，不要用成人亚型门控回套。