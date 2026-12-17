---
id: cross_tissue_human_fibroblast_atlas_gao2024
type: context
title: Cross-Tissue Human Fibroblast Atlas (Gao 2024)
species: Homo sapiens
tissue: Pan-tissue
uberon_id: null
aliases: [Gao2024 fibroblast atlas, Cross-tissue fibroblast atlas, 517-sample fibroblast atlas]
conditions: [healthy, normal, non_inflamed, inflamed, fetal, tumor, metastasis]
---

# Cross-Tissue Human Fibroblast Atlas (Gao 2024)

> 统一的人类**跨组织成纤维细胞**参考图谱：**517 个样本 / 11 种组织 / 269,899 个成纤维细胞**，含 38 例新测序患者（4 种癌种）。BBKNN 整合解析出 **20 个转录组学成纤维细胞簇（c01–c20，FCs）**，并以 Visium 空间转录组、多重免疫组化（mIHC）及体外细胞因子刺激实验验证。本页是 [[fibroblast]] 谱系下 Gao 2024 全部 FC 细胞身份页的**父级上下文**。

## Spatial Compartments

- **Perivascular / 血管周壁龛**（c05-PI16, c08-RGS5, c01-MYH11）：[[fibroblast_pi16_progenitor]], pericytes, SMC-like 成纤维细胞；CM1 生态位所在[r1]
- **Peri-epithelial / 基底膜侧**（c03-COL15A1, c15-SOX6）：[[fibroblast_col15a1_progenitor]] 紧贴上皮基底膜（`LAMA2`, `COL18A1`）；CM2 生态位所在[r1]
- **Lamina propria / 黏膜固有层**（c02-ADAMDEC1）：[[fibroblast_adamdec1_lamina_propria]] 主导结肠/胃黏膜免疫细胞招募[r1]
- **Tumor core / 促纤维增生区**（c04-LRRC15, c16-SFRP2, c17-STMN1）：[[mycaf_lrrc15_terminal]], [[mycaf_sfrp2_intermediate]], [[fibroblast_stmn1_proliferative]]；CM6 生态位（与 [[spp1_macrophage]] 紧邻）[r1]
- **Tertiary lymphoid structure (TLS)**（c20-CD74）：[[fibroblast_cd74_antigen_presenting]] 定位结肠癌 TLS（CM4）[r1]
- **Synovial lining**（c10-PRG4）：滑膜专属衬里层，本页无独立 cell_identity 页[r1]

## Cell Roster

> 20 个 FC 中「普遍型（universal，9 个 FC 分布于 >8 种组织）」、「共享型（shared）」与「组织特异型（tissue-specific）」三类。本页仅列出已建 cell_identity 页的 FC 及关键未建页 FC 名称。

### Universal progenitor / homeostatic compartments (healthy & adjacent normal)
- [[fibroblast_pi16_progenitor]] (c05-PI16) — 血管周祖细胞；正常组织 ~25% → 肿瘤 ~5%[r1]
- [[fibroblast_col15a1_progenitor]] (c03-COL15A1) — 上皮周祖细胞；CM2[r1]
- [[mycaf_sfrp2_intermediate]] (c16-SFRP2) — 祖细胞来源的中间态 myCAF[r1]
- `c06-ADH1B` (alveolar-like, 肺富集), `c14-HSPA6` (stress, 普遍但罕见)[r1]

### Universal myofibroblast / inflammatory compartments (tumor-expanded)
- [[mycaf_lrrc15_terminal]] (c04-LRRC15) — 终末 myCAF；正常 2% → 肿瘤 15%[r1]
- [[mycaf_hopx_pericyte_derived]] (c11-HOPX) — 周细胞来源中间态；肾 nephrosclerosis / 胰腺肿瘤高[r1]
- [[icaf_mmp1_inflammatory_myof]] (c19-MMP1) — 炎性-肌纤维母细胞杂合；CM7[r1]
- [[fibroblast_cd74_antigen_presenting]] (c20-CD74) — 抗原呈递/TLS 相关；CM4[r1]
- [[fibroblast_stmn1_proliferative]] (c17-STMN1) — 增殖型；CM6 成员[r1]

### Tissue-specific / mural-adjacent
- [[fibroblast_adamdec1_lamina_propria]] (c02-ADAMDEC1) — 结肠（高）/胃（中）[r1]
- `c01-MYH11` (SMC-like), `c08-RGS5` (pericyte, → c04), `c09-CTNNB1` (myofibroblast-like), `c13-HGF` (kidney/liver; 肾硬化/肝硬化扩张), `c18-HHIP` (colon SMC, IBD 扩张), `c10-PRG4` (synovium lining), `c07-IL6` / `c12-MSLN` / `c14-HSPA6` (NFKB1-hi 炎性三联)[r1]
- `c15-SOX6` (colon/stomach crypt–villus 上皮分化)[r1]

### 群体变化 Delta（tumor vs normal）
- **Expanded**: [[mycaf_lrrc15_terminal]]（2%→15%, ****）、c16/c09/c11/c19 等 myofibroblast-like 与普遍型 myofibroblast[r1]
- **Depleted**: [[fibroblast_pi16_progenitor]]（25%→5%, ****）；c03-COL15A1 祖细胞群同步减少[r1]
- **Inflamed（中介态）**: 组织特异型 FC 大体保留；仅 `c18-HHIP`（IBD）、`c13-HGF`（nephrosclerosis/cirrhosis）例外扩张[r1]

## Annotation Pitfalls

- **组织/疾病组织学语境必须分离**：本图谱将 inflammation 与 fibrosis 合并为同一个 `inflamed` 伞状标签（见 `conditions` 字段），跨研究复用时须注意该伞状定义会混淆「炎症」与「纤维化」两种状态[r1]
- **匹配的 inflamed/tumor 对照仅存在于同时具备两态的组织**，跨组织 FC 比例比较因此不完全对称[r1]
- **公共数据集贡献异质**：本图谱为二次整合（517 samples），自测样本贡献比例因组织而异，簇比例绝对值不可直接跨组织比较[r1]
- **BBKNN 批次校正的代价**：BBKNN 采用邻域配对而非共享嵌入，簇间距离不具严格几何意义，禁止用 cluster distance 直接做谱系推断[r1]
- **c13-HGF 与 c20-CD74 命名在不同图版间不一致**（原文自述），跨图复现注释时应以 marker 而非簇编号为准[r1]
- **谱系推断为纯计算证据**：RNA velocity / PAGA / CellRank 支持「双前体流汇聚」模型，但**无体内谱系示踪**；详见 [[myofibroblast_terminal_differentiation_convergence]][r1]
- **c01-MYH11 与 c08-RGS5 是 mural 细胞（SMC/pericyte）主导的簇**，作为「成纤维细胞」的注释存在壁细胞混杂偏置，注释时须联合 `-MYH11/-RGS5` 排除[r1]
- **体内验证有限**：mIHC 与 Visium 仅覆盖少数组织，成纤维细胞–肿瘤细胞互作未被系统解剖[r1]

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- **建页锚点**：本页作为 Gao 2024 全部 FC cell_identity 页的父级上下文；各 FC 页 `parent` 均指向 [[fibroblast]]（`CL:0000057`），而非本 context 页。
- **数据规模**：269,899 成纤维细胞 / 517 样本 / 11 组织（HNSC, lung 21.4k, liver 6.0k, pancreas 16.2k, kidney 31.2k, stomach 11.6k, colon 47.6k, breast 78.0k, ovary 15.3k, synovium 29.0k, skin 13.1k）；38 例新测序患者覆盖 4 种癌种[r1]。
- **方法学层级**：BBKNN 整合（并与 scVI / Harmony / Seurat 交叉验证）→ ROGUE / SCCAF 簇纯度与真实性检验 → 激活评分 / Ro/e 组织偏好 / SCENIC TF regulon → RNA velocity / PAGA / CellRank → NicheNet 配体–靶基因推断 → TCGA Cox 生存分析[r1]。
- **相关特征页**：[[myofibroblast_terminal_differentiation_convergence]], [[progenitor_vs_myofibroblast_proportion_prognosis]], [[fibroblast_activation_score_gradient]], [[fibroblast_tnf_rto_ifng_cytokine_switch]], [[fibroblast_cellular_module_cm1_antitumor]], [[fibroblast_cellular_module_cm6_immune_excluded]], [[fibroblast_cellular_module_cm7_immunosuppressive]]
- **CAF 命名跨研究对照**：本图谱的「普遍型 myofibroblast」概念与既有 [[mycaf_mmp11_tgfb_source]]（F01_myCAF-MMP11，PDAC 神经侵犯语境）共享 `MMP11/FAP/COL1A1` 核心，属同源 myCAF 状态的不同图谱切分。