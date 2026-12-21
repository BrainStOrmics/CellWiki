---
id: covid_viral_rna_cell_detection
type: feature
feature_kind: program
title: SARS-CoV-2 Viral-RNA+ Cell Detection
aliases: [viral RNA+ cell calling, SARS-CoV-2 RNA detection in scRNA-seq, 3'-enriched viral detection, viral-RNA-positive immune cells]
modalities: [rna, protein, spatial]
key_cells: [neutrophil_cst7, mono_cd14_il1b_cytokine_storm, b_plasma_mzb1_xbp1, t_cd8_naive_lef1]
---

# SARS-CoV-2 Viral-RNA+ Cell Detection

> 在 10x scRNA-seq 数据中判定「单个细胞被 SARS-CoV-2 感染（含病毒 RNA）」的操作性定义与其系统偏置。SC4 图谱 1.46M PBMC/BALF/sputum 细胞中共 **3,085 个 viral-RNA+ 细胞**，**仅出现在 BALF（6/12 样本）与 sputum（2/22 样本）**，PBMC 与 PFMC 从未检出。

## Composition / Mapping

- **载体细胞谱系**（SC4 图谱）: ciliated、secretory、squamous **上皮** 三类；以及 **neutrophil、macrophage、plasma B、T、NK** 等免疫细胞[r1]。
- **免疫细胞携带的病毒 RNA 序列数 > 上皮细胞**，提示免疫细胞可作为病毒 RNA 的主要捕集/储库，而非仅旁观者[r1]。
- **宿主受体表达错配**：`ACE2` 与 `TMPRSS2` 仅在一部分**上皮**细胞表达，**免疫细胞不表达**；但免疫细胞仍为 viral-RNA+ → 提示存在 ACE2 非依赖的进入/摄取机制（候选辅助受体 `BSG/CD147`、`TFRC/CD71`）[r1]。
- **病毒负载正相关分子**: `BSG`（macrophage R=0.522, p=2.51×10⁻²⁵；ciliated R=0.659）与 `TFRC` 与细胞内病毒 RNA 载量正相关；secretory 中 `ACE2` 相关 R=0.803, p=1.24×10⁻¹⁴[r1]。
- **ISG 应答偶联**: viral-RNA+ 免疫与上皮细胞的 IFIT1/3/5、IFITM1/3、ISG15、IFI44、IFI6、IFI16、IFI35 高于 viral-RNA− 对照，且多数细胞类型内病毒载量与 ISG 正相关（如 plasma B `IFIT1` R=0.45）[r1]。

## Cross-modal Behavior

- **RNA (`10x 5′` 与 `10x 3′`)**: 两条平台均呈**沿病毒基因组的 3′ 富集梯度**（N > ORF8/M/ORF3a > ORF1ab/S），证明检出信号来自**亚基因组转录本**且同时存在正链与负链，而非环境游离 RNA 污染[r1]。
- **平台依赖检出率**: 同一细胞内各基因可检出率差异极大，最高仅 ~6%（N）。**阴性判定不能排除感染**，跨平台（5′ vs 3′）比较前必须先按病毒基因各自归一[r1]。
- **Protein / 组织学 (`IHC`)**: 重型患者肺组织中 **SARS-CoV-2 spike 蛋白在 CD3+ T 细胞**内可检出，与 RNA 层面「T 细胞亦可 viral-RNA+」相互印证[r1]。
- **Spatial / 组织限制**: 病毒 RNA 检出严格限于呼吸道（BALF、sputum）。**PBMC 10⁻²–10⁻³ 级别的读数不得判为阳性**；全血系统的炎症改变应通过 ISG/细胞因子程序而非病毒读长推断[r1]。

## Specificity & Pitfalls

- **AT2 假阴性坑**: BALF 中**肺泡 II 型细胞极稀少且未检出任何 SARS-CoV-2 RNA**，本图谱**未能**把 AT2 确认为感染位点；不要用 AT2 作为阳性对照[r1]。
- **上皮类型间 DEG 高度不共享**: 病毒+ vs 病毒− 的比较中，三类上皮共享基因仅 **50** 个（squamous 独有 750、secretory 独有 551、ciliated 独有 197）；ciliated 的 DEG 最少 → 单用 ciliated 会低估病毒应答[r1]。
- **病毒+ squamous 的伪「黏附」信号**: CSOmap 显示 virus+ squamous 自互作增强（中位自距 ~11 vs ~15, p=4.5×10⁻²⁰），并主要通过 `ANXA1–FPR1`（30.69%）、`S100A9–TLR4`（24.45%）、`S100A8–TLR4`（6.41%）向中性粒/巨噬传递信号；这是组织损伤/趋化程序，不应解读为特异性抗病毒互作[r1]。
- **病毒+ ciliated 的「脱落」解释**: 病毒+ ciliated 自互作下降并漂移至伪空间外层（对应气道侧）→ 提示**上皮剥脱（denudation）**，其与免疫细胞无显著互作[r1]。
- **中度 vs 重度通路切换**: virus+ secretory 通过 `SCGB3A1–MARCO` 与中性粒/巨噬互作，该通路在重度因 `MARCO` 下调而减弱[r1]。
- **相关性上偏**: `BSG`/`TFRC` 与载量的 Pearson 回归剔除了 dropout 零点，相关强度可能被高估[r1]。
- **互作潜能与感染率共变**: 与 virus+ squamous 互作潜能最高的免疫细胞本身也更常 viral-RNA+（virus+ 中性粒中位 29 vs virus− 2；macrophage 100 vs 2），提示「互作活跃」与「被感染/摄取」不可解耦，勿当作因果[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913.e19. | year: 2021 | if: 45.5 | weight: 43

## Notes

- **推荐门控写法**: `+N`（或 `+ORF8`/`+M`）且同时满足「样本类型为 BALF/sputum」，并报告所用化学（5′ vs 3′）；单靠 `ORF1ab`/`S` 判定会造成大量漏检。
- 宿主上下文见 [[covid19_sc4_single_cell_atlas_ren2021]]；炎症程序见 [[covid_cytokine_storm_scores]]。
- 病毒载量与 ISG、`BSG`/`TFRC` 的共变关系可用于**间接**推断感染状态，但不构成单细胞阳性判定。