---
id: isc_mhcii_antigen_presentation_th_activation
type: feature
feature_kind: program
title: Epithelial MHCII Antigen Presentation on Lgr5+ ISCs Mediates Th-Cell Activation
aliases:
- ISC APC program
- Lgr5+ ISC antigen presentation
- epithelial MHCII–Th activation axis
- non-conventional ISC APC
modalities:
- rna
- protein
- spatial
key_cells:
- intestinal_stem_cell_lgr5
- cd4_t_cell
- dendritic_cell
---

# Epithelial MHCII Antigen Presentation on Lgr5+ ISCs Mediates Th-Cell Activation

> **Lgr5+ ISC 是非传统抗原呈递细胞**：MHCII+ 的 ISC-II/ISC-III 表达经典 MHCII 机器（`Cd74`, `H2-Ab1`, `H2-Aa`）+ 非经典共刺激配体 `Sectm1a`/`Sectm1b`，**加工抗原（DQ-Ova+）**，并在 **MHCII 依赖**的方式下激活**初始 OTII CD4+ T 细胞**（IL-2 分泌 + 增殖）[r1]。

## Composition / Mapping

- **MHCII 机器**：`Cd74`（Ii）、`H2-Ab1`、`H2-Aa` —— 富集在 pseudotime 后段的 MHCII+ ISC（[[intestinal_stem_cell_lgr5]]），MHCII-lo 的 [[isc_mhcii_neg_quiescent_isc1]] 缺如[r1]。
- **共刺激臂**：**无经典 B7（`Cd80`/`Cd86`）叙述**，代之以 **`Sectm1a`/`Sectm1b`**（WT ISC 的 FACS/IFA 阳性，constitutive MHCII-KO 中消失）——见 [[isc_sectm1a_sectm1b_noncanonical_costimulation]][r1]。
- **抗原加工读数**：`EPCAM+` 上皮中 **约 10% 为 DQ-Ova+**（对照 DC 约 **40%**）；**DQ-Ova+ 上皮细胞富集 stem 签名** —— 见 [[epithelial_dq_ova_antigen_processing_flow]][r1]。
- **功能读出**：Lgr5-GFP+ ISC + Ova peptide + 初始 OTII Th 细胞共培养 → **IL-2 约 3 倍于 `EPCAM+GFP−` 上皮**（DC 约 21 倍）；**T 细胞增殖 65.8%（ISC） vs 89.5%（DC） vs 32.6%（`EPCAM+GFP−`）** —— 见 [[otii_th_coculture_il2_proliferation]][r1]。

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`, `EPCAM+` sorted IECs)**：MHCII 程序在 ISC 内部**分状态**——ISC-II/III 为 MHCII+，ISC-I 为 MHCII-lo/−；即「上皮 MHCII」不是均一背景而是**沿 stem→differentiation 伪时序递增**（[[isc_pseudotime_isc1_isc2_isc3_diffusion_map]]）[r1]。
- **Protein (`FACS`)**：ISC 表面 MHCII 可用流式直接读出；**MHCIIΔISC 中该信号消失**，同时 LP `CD11c+` 细胞仍保留 MHCII（上皮特异性内对照）[r1]。
- **Spatial (`IFA` / RNA in situ)**：`Lgr5`/`Olfm4` 与 MHCII 在隐窝基底部共定位；`Ki67` 联合用于区分 ISC 三态的增殖性[r1]。
- **In vivo 依赖**：共培养中的 OTII 激活**在 MHCIIΔISC 来源的 ISC 中被废除**，即激活不是「组织损伤/分泌物」的非特异效应，而依赖上皮自身 MHCII[r1]。

## Specificity & Pitfalls

- **DQ-Ova 与 Lgr5-GFP 通道冲突**：DQ-Ova 流式只能做在 `EPCAM+` 总上皮（GFP 与 DQ-Ova 荧光重叠），因此「**DQ-Ova+ = Lgr5+ ISC**」是**富集推断**（stem 签名富集），不是单细胞共标证明[r1]。
- **Lgr5-GFP 报告嵌合**：FACS 门 GFP-high 与 scRNA 簇（ISC-I/II/III）不等价，ISC 三态的界定依赖 MHCII 极性 + 伪时序，而非 GFP 亮度[r1]。
- **共培养的 Th 极化不完美**：ex vivo 极化 Th2 中 `IL-4`/`IL-13` 阳性 **<20%**，共培养臂的阴性结果效力弱；阳性结论应以重组细胞因子臂为锚[r1]。
- **抗体阻断的推断间隙**：`α-MHCII` 抗体（体内）不能排除**间接 APC 效应**（DC、或 ISC 状态改变后的级联），所以「ISC 直接呈递驱动表型」的因果链需要 MHCIIΔISC 的遗传递交来补强[r1]。
- **ISC vs DC 不等价**：ISC 的 IL-2 诱导约为 DC 的 1/7（~3× vs ~21×），增殖 65.8% vs 89.5% —— 上皮 APC 是**弱但可测量**的 APC，不应写成「与 DC 等效」[r1]。
- **不适用「MHCII+ = 免疫细胞」门控**：本程序出现在 `EPCAM+` 上皮内，按造血系门控剔除会把 ISC-II/III 整群误删[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]（paired `EPCAM+` IEC / `CD45+` LP scRNA-seq，OTII 共培养，DQ-Ova，MHCIIΔgut / MHCIIΔISC）。
- **体内后果**：该呈递臂是 [[isc_mhcii_axis_hpolygyrus_tuft_remodeling_clearance]] 的起始步骤；上皮 MHCII 缺失 → tuft 扩张失败 + 虫荷上升[r1]。
- **证据分级**：DQ-Ova 加工 = 流式（间接，`EPCAM+`）；OTII 激活 = 体外共培养 + MHCIIΔISC 遗传验证（直接）；体内「ISC 呈递抗原给 Th」**未被直接成像证明**，作者亦在 caveats 中列为待办[r1]。
- **反向效应**：Th1 共培养**上调** IEC MHCII（前馈），而低剂量 IFNγ（0.5 U/mL）单独不足以诱导 —— 见 [[th_cytokine_isc_differentiation_lineage_skew]][r1]。