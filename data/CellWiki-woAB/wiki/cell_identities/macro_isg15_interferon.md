---
id: macro_isg15_interferon
type: cell_identity
granularity: cell_state
title: ISG15+ Interferon-Inducible Tumor-Associated Macrophage
aliases: [ISG15+ TAM, ISG15 hi TAM, IFN-inducible TAM, Interferon-primed TAM, Isg15+ macrophage, Isg15-centered macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_c1qc_phagocytic, cdc2_isg15_interferon, macro_vcan_angiogenic]
core_signature:
  rna:
    pos: [ISG15, IFIT1, IFITM1, TNFSF10, CASP1, CXCL10]
    neg: [SPP1, VCAN]
  chromatin:
    motifs: [STAT1, IRF7, IRF9]
---

# ISG15+ Interferon-Inducible Tumor-Associated Macrophage

> 由 I 型/II 型干扰素协同诱导的 TAM 状态；`ISG15^hi IFIT1+ IFITM1+ CXCL10+ TNFSF10+ CASP1/4+`，经典 M1 签名高，在泛癌中广泛检出 [r1]。
> 该状态亦是小鼠肿瘤模型（Sun 2026）中 5 个巨噬亚群之一，且在**巨噬细胞 Spp1 条件敲除**后 ISG 程序（Isg15 等）被去抑制、整体 TAM 向 Cxcl9⁺/ISG 高状态偏移 [r2]。

## Contexts

### Human · Pan-cancer (tumor, treatment-naive)
- **RNA** (`10x 5' scRNA-seq`): +ISG15[r1], +IFIT1[r1], +IFITM1[r1], +CXCL10[r1], +TNFSF10[r1], +CASP1[r1], +CASP4[r1], +IFI6[r1]; `SPP1`/`VCAN` 血管生成程序阴性 [r1]
- **Pathway scoring** (`GSVA`): 经典 **M1 签名高**；但与 M2 签名在同一簇内共表达，不可按 M1-only 解读，见 [[m1_m2_coexpression_caveat]] [r1]
- **Chromatin / Regulon** (`SCENIC`): motif:STAT1[r1], motif:IRF7[r1], motif:IRF9[r1] — IRF/STAT1 轴驱动，与 cDC2 的 ISG 簇共享 [r1]
- **Distribution**：多种癌型中可检出（泛癌广泛），比例在癌型间差异显著 [r1]
- **Spatial**：本图谱未对该簇单独原位定位 [r1]

### Human · Pan-cancer (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits Pan-cancer (tumor, treatment-naive)* + 非癌组织中 ISG 程序明显更低；IFN 高状态主要出现于肿瘤微环境 [r1]

### Human · Pan-cancer (transitional / apoptotic state signals)
- **RNA** (`10x 5' scRNA-seq`): `CASP1`/`CASP4` 与 `TNFSF10` (TRAIL) 共表达提示该簇兼具凋亡/焦亡相关转录信号，与 cDC2 的 [[cdc2_isg15_interferon]] 共同构成 IFN 应答模块 [r1]

### Mus musculus · Tumor (MC38 / LLC1 / APC-DSS; Spp1-KO macrophage)
- **RNA** (`10x 5' scRNA-seq`, CD45⁺ sorted; CellRanger v6.12/mm10): +Isg15[r2] — `Isg15⁺` 巨噬细胞是模型内 5 个巨噬亚群之一（C1qc⁺, Cxcl9⁺, Spp1⁺, **Isg15⁺**, Lyve1⁺），与人类 ISG15⁺ TAM 对应 [r2]
- **Genetic perturbation** (`Spp1-flox × Lyz2-Cre`): 巨噬细胞 Spp1 缺失后 ISG 程序整体上调 — +Isg15[r2], +Cxcl9[r2], +Cxcl10[r2], +Nos2[r2], +Stat1[r2], +Irf1[r2]；伴随 M1-like / 肿瘤抑制签名与 inflammatory response、IFN-γ、IFN-α response 通路富集 [r2]
- **Pathway scoring** (`GSVA/AddModuleScore`): prog:interferon_alpha_response+[r2], prog:interferon_gamma_response+[r2], prog:inflammatory_response+[r2]
- **Mechanism** (`iSpp1–TRIM21–SOCS1`): 敲除释放 E3 连接酶 TRIM21 → SOCS1 泛素化降解 → p-STAT1 (S727/Y701) 升高 → ISG 去抑制；蛋白酶体抑制剂 Bortezomib 可消除该差异，自噬抑制剂 Bafilomycin A1 无效，见 [[spp1_tam_socs1_ifng_stat1_brake_axis]] [r2]
- **Δ abundance**: 敲除组 TAM/髓系比例下降、CD4⁺/CD8⁺ T 与 NK 比例上升；Cxcl9⁺ 与 Isg15⁺ 等 IFN 高状态相应扩张，见 [[spp1_ko_tam_isg_reprogramming]] [r2]
- **Tissue context**: 见 [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]

## Distinguishing

- **vs [[cdc2_isg15_interferon]]**：二者共享同一 IFN 诱导程序（ISG15/IFIT1/IFITM1/CXCL10/TNFSF10/CASP1-4），但谱系不同 — cDC2 侧保留 `CD1C/CD1E/FCER1A`，本簇以 `C1QA/B/C` 缺失、`CD68` 巨噬谱系为主 [r1]。
- **vs [[macro_c1qc_phagocytic]]**：C1QC⁺ TAM 以 `C1QC^hi APOE^hi` 与高吞噬签名为特征、ISG 低；本簇由 IFN 程序定义 [r1]。
- **vs [[macro_vcan_angiogenic]]**：血管生成型 TAM 为 `VCAN/SPP1^hi`、angiogenesis-high/phagocytosis-low；本簇为 IFN/M1-high 且血管生成基因低 [r1]。
- **vs [[spp1_macrophage]]**：SPP1⁺ TAM 通过胞内 iSpp1 隔离 TRIM21 维持 SOCS1 稳定、压制 STAT1/ISG；本簇即为其**去抑制**方向上的对立状态。小鼠 Spp1-KO 中 Spp1⁺ 簇收缩而 Isg15⁺/Cxcl9⁺ 程序升高 [r2]。
- **注释陷阱**：`ISG15` 亦可在多类细胞中作为通用 IFN 反应读出，需联合 `CXCL10 + CASP1/4 + TNFSF10` 与巨噬谱系门控（`CD68/C1QA`）共同判定 [r1]。
- **物种拼写**：小鼠中写 `Isg15`，人类中写 `ISG15`；小鼠 `Stat1`/`Irf1`/`Nos2` 为敲除后读取 ISG 去抑制的伴随标志 [r2]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43
- [r2] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **IFN 协同**：该 M1 偏向状态被解读为 I 型（IFNA/IFNB）+ II 型（IFNG）干扰素协同诱导的结果 [r1]。
- **跨谱系同程序**：与 cDC2 的 C05_cDC2_ISG15 共享 IFN 程序，是"同一通路程序横跨 DC 与巨噬谱系"的典型案例 — 见 [[tam_angiogenesis_vs_phagocytosis_axis]] 中 ISG15⁺ TAM = M1-high 的三分框架 [r1]。
- **关联性边界**：人类泛癌图谱中的 IFN 来源与因果方向为计算推断，无功能扰动实验 [r1]；小鼠侧由 `Spp1-flox × Lyz2-Cre` 提供了**因果证据**——SPP1 经 iSpp1/TRIM21/SOCS1 轴主动压制 ISG/STAT1，敲除后 ISG 程序（含 Isg15）去抑制 [r2]。
- **跨物种对齐**：人类 ISG15⁺ TAM（Cheng 2021 泛癌）与小鼠 Isg15⁺ 巨噬（Sun 2026 Spp1-KO 模型）为同一 IFN 诱导程序，但两者注释轴不同（人类侧以 IFN 模块聚类，小鼠侧以 5 亚群 + 敲除诱导读出）[r1,r2]。
- **上游语境**：见 [[pan_cancer_myeloid_atlas_cheng2021]]；小鼠因果模型见 [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]，ISG 重编程细节见 [[spp1_ko_tam_isg_reprogramming]]。