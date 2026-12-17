---
id: apcaf_antigen_presentation_without_costimulation
type: feature
feature_kind: program
title: apCAF Antigen Presentation Without Costimulation — Antigen-Specific CD25/CD69 Induction in OTII CD4+ T Cells; CD80/CD86/CD40 Absent
aliases: [apCAF TCR ligation without costimulation, MHC-II+ costimulation-negative CAF, decoy antigen presentation]
modalities: [rna, protein]
key_cells: [pdac_caf_apcaf_mhc2_cd74_slpi, cd4_t_cell, pdac_caf_icaf_il6_cxcl12_has1_agtr1, pdac_caf_mycaf_acta2_tagln_mmp11]
---

# apCAF Antigen Presentation Without Costimulation

> apCAF（抗原呈递型 CAF）表达 **MHC-II + CD74**，但**缺乏 CD80/CD86/CD40 共刺激**；可在 OTII CD4+ T 细胞中引发**抗原特异性 TCR 连接（CD25+ CD69+）**而不提供第二信号 → 假说为**诱饵受体（decoy），驱动 T 细胞无反应/耗竭或 Treg 分化**[r1]。
> 本页刻画「MHC-II 存在 vs 共刺激缺失」这一解耦组合，与经典专业 APC 区别（见 [[elyada2019_pdac_cross_species_scrna_atlas]]）。

## Composition / Mapping

- **MHC-II 端（apCAF 阳性）**：小鼠 `H2-Aa`, `H2-Ab1`, `Cd74`；人 `HLA-DRA`, `HLA-DPA1`, `HLA-DQA1`, `CD74`[r1]
- **共刺激端（apCAF 缺失）**：`CD80`, `CD86`, `CD40` 在**全部 CAF 亚型**中均为低表达；与 CD45+ 细胞（专业 APC）相比差异显著低，且 apCAF 相对其他 CAF 亚型无差异富集[r1]
- **apCAF 其他标志**：`SLPI`（人鼠共有），小鼠另见 `Saa3`；小鼠 apCAF 还表达 `Msln`, `Clu`, `Krt19`（与导管癌基因共享）[r1]
- **Master regulators**（ARACNe 200 bootstraps → VIPER/msVIPER）：`H2-Ab1`, `Cd74`, `Bcam`(CD239), `F11r`(CD321), `Irf5`, `Stat1`（IFNγ → MHC-II）, `Nfe2l2`/`Nfe2l3`（抗氧化）[r1]
- **Pathway（apCAF 特异上调）**：抗原呈递/加工、脂肪酸代谢、MYC targets、MTORC1[r1]
- **频率**：小鼠 PDPN+ CAF 中 apCAF 约 **10.3%**（20 例 KPC 汇总，独立簇）；人侧 **20.9% 的 CAF** 共表达 `HLA-DRA` + `CD74`（**非独立簇**，混入 iCAF）[r1]

## Cross-modal Behavior

- **RNA（10x Chromium v2 scRNA）**：识别 apCAF 依赖 MHC-II 结构基因 + 共刺激基因的**同时读取**；单看 `HLA-DRA/CD74` 会把 iCAF 中的 MHC-II-lo 尾巴一并纳入[r1]
- **Protein（IHC / Imaging Mass Cytometry）**：小鼠 `CD74+PDPN`；人 `PDGFRβ+HLA-DR/DP/DQ`；IMC 为 `Collagen I+CD74+HLA-DR+` 且 `CD45−/epithelial−` → 证实呈递分子在**成纤维细胞（非免疫细胞）**上[r1]
- **RNA ISH（原位）**：小鼠 `H2-Ab1+Col1a1`；人 `CD74+COL1A1` → 排除双细胞/ambient 污染[r1]
- **Functional assay（抗原共培养）**：原位 MHCII-EGFP（H2-Ab1^tm1Hpl）KPC 类器官肿瘤 → FACS 分选 **GFP+ CAF** vs **GFP+ 专业 APC**，脉冲 **OVA323-339**，与 **OTII CD4+ T 细胞共培养 17 h**：**apCAF 诱导 CD25 与 CD69（TCR 连接读数）且为抗原特异**；**myCAF 与 iCAF 均不诱导**；专业 APC 诱导（阳性对照）[r1]

## Specificity & Pitfalls

- **阴性判定不能被「MHC-II lo」吸收**：iCAF/myCAF 在这套 assay 中**完全无 T 细胞活化**，故 MHC-II 的存在是必要条件；但 MHC-II 低表达不能当作「非 apCAF」的排除门 (dropout 在 10x 3' 数据中常见)[r1]
- **costimulation 说明的边界**：`CD80/CD86/CD40` 的缺失是**转录本层的低表达**；本页假说（anergy/Treg 诱导）由**表型推断**给出，未做抗原特异性无反应或 Treg 分化的功能验证[r1]
- **OTII 细胞是 TCR 转基因 CD4+ T 细胞**：17 h 短时共培养只测 CD25/CD69 **活化**，不等于持续性无反应/Anergy 的定义性读数[r1]
- **物种口径**：小鼠 apCAF 为独立簇（GFP+ 分选可行）；人 apCAF 无独立簇，需以 `HLA-DRA+HLA-DPA1+HLA-DQA1+CD74+` 共表达 + master regulator 推断，不可直接以簇名检索[r1]
- **共享的导管癌基因不是 EMT 证据**：apCAF 的 `Msln/Clu/Krt19` 表达与 Kras^G12D/Trp53^R172H 基因分型阴性并存 → 间充质来源（见 [[caf_mesenchymal_not_emt_origin_genotyping]]）[r1]

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **与专业 APC 的判别要点**：apCAF 有 MHC-II + CD74，**无 CD80/CD86/CD40**；CD45−/EpCAM−/Collagen I+ 的成纤维身份可排除髓系 APC[r1]
- **状态易失**：apCAF 在 2D 培养中迅速丢失 MHC-II 与 `Cd74/H2-Ab1/Slpi/Saa3`，故功能实验须用 MHCII-EGFP 报告鼠以在培养前保留 MHC-II（见 [[apcaf_to_mycaf_2d_culture_plasticity]]）[r1]
- **上游诱导**：MHC-II 程序受 `Stat1`（IFNγ）驱动，与 iCAF 的 STAT3 轴、myCAF 的 SMAD2/3 轴并列（见 [[icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23]]）[r1]
- **未知/待验证**：apCAF 是否在体内与 CD4+ T 细胞形成稳定突触、其「诱饵」假说是否在 PDAC 患者中产生 Treg 富集，均未在本篇检验[r1]