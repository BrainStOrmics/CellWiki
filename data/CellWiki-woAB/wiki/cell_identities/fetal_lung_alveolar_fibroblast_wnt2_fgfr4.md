---
id: fetal_lung_alveolar_fibroblast_wnt2_fgfr4
type: cell_identity
granularity: cell_type
title: Fetal Alveolar Fibroblast (WNT2+ FGFR4+ VEGFD+; canonical WNT2 ligand; surrounds tips/microvasculature and stalk)
aliases: [Fetal alveolar fibroblast, Fetal lung alveolar fibroblast, Alveolar fibroblast (fetal), WNT2+ alveolar fibroblast, WNT2+ FGFR4+ VEGFD+ fibroblast, Distal lung fibroblast, Tip-associated fibroblast, 胎儿肺泡成纤维细胞]
cl_id: CL:0000057
parent: alveolar_fibroblast_spint2_gpc3
confused_with: [alveolar_fibroblast_spint2_gpc3, fetal_lung_airway_fibroblast_agtr2_s100a4, fetal_lung_myofibroblast_notum_wnt_inhibitor, pericyte_tbx5_human_lung]
core_signature:
  rna:
    pos: [WNT2, FGFR4, VEGFD, COL1A1]
    neg: [AGTR2, S100A4, EPCAM, PTPRC, PECAM1]
---

# Fetal Alveolar Fibroblast (WNT2+ FGFR4+ VEGFD+)

> 人类胎儿肺**远端/肺泡间质**成纤维细胞，是**经典 WNT2 配体的唯一主要来源**——即远端芽尖（`SOX9+` tip）命运维持信号 [r1]。核心门控：`WNT2+ FGFR4+ VEGFD+`；同时携带 **actin / focal adhesion / morphogenesis** 节目 [r1]。
>
> 空间上围绕**芽尖 / 微血管**与**茎部（stalk）**分布，与 [[fetal_lung_airway_fibroblast_agtr2_s100a4]] 的 `WNT5A/FGF` 微域在物理上被隔开：气道侧缺乏 WNT2 → 远端 WNT2 信号**不外溢**到气道 [r1]。见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。

## Contexts

### Homo sapiens · Lung (fetal, 5–22 pcw)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells, 5–22 pcw): +WNT2[r1], +FGFR4[r1], +VEGFD[r1]；actin/focal adhesion/morphogenesis 基因集富集[r1]
- **年龄轴**: 早期成纤维细胞（5–6 pcw）`SFRP2+ WNT2+` → 中期（9–11 pcw）`WNT2+ FGFR4-LO`（**促进 tip 命运**）→ 晚期（15–22 pcw）肺泡成纤维 `WNT2+ FGFR4+ VEGFD+`[r1]
- **空间定位** (`Visium` + `HCR` in situ): 围绕**芽尖与微血管（tips/microvasculature）**及**茎部（stalk）**；**紧贴远端上皮**而非气道上皮 [r1]
- **谱系排除（RNA）**: -EPCAM（上皮）、-PTPRC（CD45）、-PECAM1（CD31）——基质隔室 [r1]
- **区分于气道成纤维**: 全程 `-AGTR2`、`-S100A4`（气道成纤维的门控），见 [[fetal_lung_airway_fibroblast_agtr2_s100a4]][r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; 肺泡 niche 配体侧)
- **Niche 归属** (`CellPhoneDB`, 15–22 pcw): **alveolar niche** = 肺泡成纤维 + [[fetal_lung_aerocyte_ca4_low_s100a3]] + late capillary EC + [[fetal_lung_tip_cell_sox9_multipotent]]（late-tip）+ AT1 + AT2 [r1]
- **配体输出**: `WNT2`（**canonical WNT**，远端 niche 特征）[r1]；`VEGFD` → 内皮 `FLT4`(VEGFR3)/`KDR`(VEGFR2)；肺泡 niche 内 `VEGFA–FLT1/FLT4/KDR` 轴为高，而 `FGF` 信号显著低于气道 niche [r1]
- **与内皮对话**: 肺泡毛细血管侧的 **ALPN–ALPNR** 配对（aerocyte 为 ALPN 配体侧）与 `VEGFA–FLT1/FLT4/KDR` 轴共存于同一 niche [r1]
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): 本型的 `WNT2` 位点与远端 niche 的开放染色质状态对应（Wnt 响应元件 `LEF1/NOTUM/NKD1` 见于 [[fetal_lung_myofibroblast_notum_wnt_inhibitor]]）[r1]

### Homo sapiens · Lung (fetal, functional test — WNT 撤除)
- **Functional test** (`distal tip organoid`): **撤除 canonical WNT 但保留 FGF** → 远端芽尖细胞转为**大量 basal / secretory / ciliated 分化** → 证明 **WNT 是 tip 命运的维持信号**（而非仅增殖信号）[r1]
- **推论**: 本页作为远端 WNT2 源 → 其存在与否直接决定远端 vs 气道命运的分野[r1]

## Distinguishing

- **vs [[alveolar_fibroblast_spint2_gpc3]]（成人肺泡成纤维）**: 成人型以 `SPINT2+ FGFR4+ GPC3+`（+ `SCN7A+ GRIA1+`、补体节目）定义，**未**以 `WNT2` 为门控；本页是**胎儿**对应物，以 `WNT2`（canonical 远端配体）+ `VEGFD` 为判别。`parent` 挂在成人肺泡成纤维页仅表示**谱系归属**，**不表示分子等价**，两套 marker 不可互套 [r1]。
- **vs [[fetal_lung_airway_fibroblast_agtr2_s100a4]]**: 气道成纤维 `AGTR2+ S100A4+`、**紧贴气道平滑肌（ASM）**、向**气道上皮**输送 `TGFβ3/BMP4/FGF7/18/WNT5A`，并且**物理上将上皮与 WNT2 隔开**；本页 `WNT2+ FGFR4+ VEGFD+` 且位于**芽尖/微血管/茎部**[r1]。
- **vs [[fetal_lung_myofibroblast_notum_wnt_inhibitor]]**: 后者 `CXCL14+ KCNK17+ CT45A3+ THBD-HI PDGFRA+ NOTUM+`，并**分泌 Wnt 抑制剂 `NOTUM`**（Wnt 响应性）；本页是 **Wnt 配体（`WNT2`）来源**，二者在 Wnt 通路上处于**相反的供给侧**[r1]。
- **vs [[pericyte_tbx5_human_lung]]**: 壁细胞以 `RGS5/PDGFRB/MCAM` + 毛细血管周定位；本页为 `EPCAM− CD31− CD45−` 基质且以 `WNT2`/`VEGFD` 门控，不含收缩机器[r1]。
- **vs 气道平滑肌（vSMC）**: 平滑肌为 `MYH11/CNN1/TAGLN+` 壁层结构；本页不为其一[r1]。

## Annotation Pitfalls

- **"WNT2 通用"是错的**：在人类胎儿肺里，`WNT2` 是**远端/肺泡间质**（本页）的特征；**气道成纤维不表达 WNT2**（这正是气道–远端 WNT2 微域被物理隔开的机制）[r1]。任何跨区域注释不得把 `WNT2+` 读作"泛肺成纤维"。
- **`WNT2` 是配体，不是身份的唯一充分条件**：`WNT2` 也被记录在**早期成纤维（5–6 pcw，SFRP2+ WNT2+）**与**中期成纤维（9–11 pcw）**中；本页的判别需叠加 `FGFR4+ VEGFD+` + 空间定位（tip/microvasculature/stalk）[r1]。
- **同基因在两种语境下的角色相反**：`NOTUM`（本页远端 niche 的下游 Wnt 响应元件之一）在 [[fetal_lung_myofibroblast_notum_wnt_inhibitor]] 中是**分泌型 Wnt 抑制**；不要把 `NOTUM+` 读作"无 Wnt 信号"[r1]。
- **`FGFR4` 的年龄依赖**：中期（9–11 pcw）成纤维被记为 `WNT2+ FGFR4-LO`，"促进 tip 命运"的表述属**配体侧 correlate**，未见蛋白层或扰动验证[r1]。
- **`VEGFD` 只作配体侧记录**：`VEGFD → FLT4` 属 CellPhoneDB 预测（15–22 pcw），非阻断实验；且肺泡 niche 的 `VEGFA–FLT1/FLT4/KDR` 为 niche 层面的配对汇总，**不指定到单个细胞** [r1]。
- **脂肪成纤维细胞不在本图谱**：人类胎儿肺**未检出 lipofibroblast**（作者称为显著阴性发现）→ 不得据本页 `WNT2+` 推论其与 [[lipofibroblast_human_lung]] 的对应关系 [r1]。
- **无胎儿 vs 成人对齐的 WNT2 空间定量**：本页的"围绕 tips/microvasculature"为 HCR/Visium 层面的定位描述，未经与成人肺泡成纤维的直接原位共标比对[r1]。
- **`cl_id` 借用**：`CL:0000057`（fibroblast）为宽带锚点，非本型特异；`parent` = [[alveolar_fibroblast_spint2_gpc3]] 仅表谱系借用。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **命名层级**：本页为 He 2022 图谱中的**胎儿肺泡成纤维细胞**簇（论文聚类标签收于 `aliases` 的 "Alveolar fibroblast (fetal)"），`parent` 指向成人 counterpart [[alveolar_fibroblast_spint2_gpc3]] 作**谱系锚点**，不表示转录组等价——两者是否同一细胞类型需跨发育期整合验证。
- **WNT2 的定位角色**：本页是 He 2022 提出的**"空间反映时间"**轴（[[fetal_lung_proximodistal_space_reflects_time_axis]]）的**远端信号源**：远端 `WNT2`（高）/气道 `WNT5A + FGF7/18`（高）、`FGF` 在远端较低。
- **待补**：`WNT2` 蛋白层（IHC/RNAscope 共标 `COL1A1`/`PDGFRA`）；组织原位 `WNT2` 空间边界定量（与 `AGTR2` 互斥边界）；`FGFR4` 在晚期胎儿肺的蛋白层确认；本页与 [[alveolar_fibroblast_spint2_gpc3]] 的跨发育期 CCA/标签迁移。