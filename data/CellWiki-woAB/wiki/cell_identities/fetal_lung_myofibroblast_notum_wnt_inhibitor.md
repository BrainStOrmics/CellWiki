---
id: fetal_lung_myofibroblast_notum_wnt_inhibitor
type: cell_identity
granularity: cell_type
title: Fetal Lung Myofibroblast 2 (CXCL14+ KCNK17+ CT45A3+ THBD-HI PDGFRA+ NOTUM+; Wnt-responsive LEF1/NOTUM/NKD1, secreted Wnt inhibitor)
aliases: [Fetal myofibroblast 2, Myofibroblast 2 (fetal lung), MyoF2, THBD-HI myofibroblast, NOTUM+ myofibroblast, CXCL14+ KCNK17+ CT45A3+ myofibroblast, 胎儿肺肌成纤维细胞 2]
cl_id: CL:0000186
parent: fibroblast
confused_with: [fetal_lung_airway_fibroblast_agtr2_s100a4, fetal_lung_alveolar_fibroblast_wnt2_fgfr4, myofibroblast_acta2_subepithelial_pf_lung, pericyte_tbx5_human_lung]
core_signature:
  rna:
    pos: [CXCL14, KCNK17, CT45A3, THBD, PDGFRA, NOTUM, LEF1]
    neg: [AGTR2, S100A4, EPCAM, PTPRC, PECAM1]
---

# Fetal Lung Myofibroblast 2 (THBD-HI NOTUM+)

> He 2022 人类胎儿肺图谱中**肌成纤维细胞三个亚群**之一。共同门控：`CXCL14+ KCNK17+ CT45A3+`（M1/M2）[r1]。本页（**MyoF2**）在其上叠加 **`THBD-HI` + `PDGFRA+` + `NOTUM+`**，且为 **Wnt 响应性**（`LEF1` / `NOTUM` / `NKD1` 开放与表达）——即**分泌型 Wnt 抑制剂**的来源 [r1]。
>
> **三个亚群的层次**（同页记录，不另建兄弟页）：**MyoF1** = `CXCL14+ KCNK17+ CT45A3+` 但 **`THBD-LO`**；**MyoF2** = 本页（**`THBD-HI` + `NOTUM+`**）；**MyoF3** = **`CT45A3− THBD−`** + **`C7+ RSPO2+ BMPER+`**，**15 pcw 起环绕发育中的气腔（air sacs）**，判为**肺泡肌成纤维前体（alveolar myofibroblast precursor）**[r1]。

## Contexts

### Homo sapiens · Lung (fetal, 5–22 pcw)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells): 共同 `+CXCL14[r1]`, `+KCNK17[r1]`, `+CT45A3[r1]`；本亚群 `hi:THBD[r1]`, `+PDGFRA[r1]`, `+NOTUM[r1]`, `+LEF1[r1]`, `+NKD1[r1]`
- **Wnt 响应状态**: `LEF1`（Wnt 效应 TF）、`NOTUM`（分泌型 Wnt 去酰化酶/抑制剂）、`NKD1`（Wnt 靶基因）三者同为本亚群的 **Wnt 响应性**读出 → **本页是 Wnt 信号"接收方"同时又是"抑制输出方"** [r1]
- **谱系排除（RNA）**: -EPCAM、-PTPRC、-PECAM1 → 基质隔室 [r1]
- **与气道成纤维的边界**: `-AGTR2`、`-S100A4`（[[fetal_lung_airway_fibroblast_agtr2_s100a4]] 的门控）[r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; 空间与亚群转换)
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): 本亚群的 **`NOTUM` / `LEF1` / `NKD1` 位点呈 Wnt 响应性开放状态** [r1]
- **亚群时间学**: MyoF1/MyoF2 在孕期跨度上均可回收；**MyoF3 自 15 pcw 起出现，环绕发育中的气腔（air sacs）**，被判定为**肺泡肌成纤维前体** [r1]
- **Spatial** (`Visium` + `HCR` in situ): 本亚群分布于间质，与外围**气腔**（MyoF3 定位处）形成区域分层 [r1]
- **Niche 归属**: 属**肺泡/远端间质**侧的 Wnt 响应隔室；远端间质的 Wnt 配体由 [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]（`WNT2+`）提供 [r1]

### Homo sapiens · Lung (fetal)  <!-- MyoF1 / MyoF3 边界 -->
- **MyoF3 的判型（同页记录，不另建页）**: `-CT45A3`、`-THBD`、`+C7`、`+RSPO2`、`+BMPER`；空间上**环绕气腔**；**15 pcw 起**出现 → **肺泡肌成纤维前体** [r1]
- **MyoF1 的判型**: 与 MyoF2 共享 `CXCL14/KCNK17/CT45A3`，**仅以 `THBD-LO` 与 MyoF2 区分**（无 NOTUM 门控记录）[r1]

## Distinguishing

- **vs 同页 MyoF1**: 唯一判别轴是 **`THBD` 表达量（HI vs LO）**；两者共享 `CXCL14+ KCNK17+ CT45A3+`[r1]。不要用 `NOTUM` 单基因切分（未在 MyoF1 侧给出一致阴性表述）[r1]。
- **vs 同页 MyoF3**: MyoF3 为 **`CT45A3− THBD−`** 且 `+C7 +RSPO2 +BMPER`，**环绕气腔**、15 pcw 起；本页为 `CT45A3+ THBD-HI NOTUM+` [r1]。二者**不是同一细胞类型**（MyoF3 被作者判为前体）。
- **vs [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]**: 后者是 **Wnt 配体（`WNT2`）来源**，本页是 **Wnt 抑制剂（`NOTUM`）输出 + Wnt 响应**方；同一 niche 内的**相反供给极性** [r1]。
- **vs [[fetal_lung_airway_fibroblast_agtr2_s100a4]]**: 气道成纤维 `AGTR2+ S100A4+`、紧贴 ASM、输出 `TGFβ3/BMP4/FGF7/18/WNT5A`；本页无 `AGTR2/S100A4`、以 `THBD-HI/NOTUM+` 判别 [r1]。
- **vs [[myofibroblast_acta2_subepithelial_pf_lung]]（疾病型肌成纤维）**: 后者为**纤维化/疾病**语境（`ACTA2+ LUM+ COL1A1+`，气道邻近与囊性重塑），与本页的**发育**语境不可混用；`ACTA2` 在两页都不是判别轴[r1]。
- **vs [[pericyte_tbx5_human_lung]]**: 壁细胞 `RGS5/PDGFRB/MCAM+`；本页以 `THBD-HI/NOTUM+` 判别，`PDGFRA+` 属成纤维侧（壁细胞以 `PDGFRB` 为主）[r1]。

## Annotation Pitfalls

- **`THBD` 极性是亚群判别轴，不是"激活"判据**：`THBD-HI` 只在 MyoF1 vs MyoF2 的分界上有意义；不得把 `THBD` 高读作"活化肌成纤维" [r1]。
- **`CT45A3` 是癌–睾丸抗原家族基因**：在本图谱中作为 MyoF1/M2 的**共有门控**出现，**不是**恶性/生殖细胞来源证据；判型必须明写"胎儿肺图谱语境" [r1]。
- **`NOTUM` 的语义陷阱**：`NOTUM` 同时是 **Wnt 靶基因**（响应读出）与**分泌型 Wnt 抑制剂**（功能输出）；本页同时记录这两层，不可只取其一 [r1]。Wnt 响应性 vs 功能抑制是**两类不同证据**（转录层 vs 分泌活性未验证）。
- **`NOTUM` 不等于"无 Wnt 信号"**：Wnt 响应（`LEF1`/`NKD1`）与 `NOTUM` 共存 → 这是**负反馈**构型，不是信号缺失 [r1]。
- **MyoF3 的空间轴不可外推**：其"环绕气腔 + 15 pcw 起"是**空间/时间**证据，**不是**谱系追踪证据（无 lineage tracing，Fig 层面为轨迹/邻接推断）[r1]。
- **"肌成纤维"命名不等同于收缩型身份**：本页判型不依赖 `ACTA2/MYH11`（与 [[myofibroblast_acta2_subepithelial_pf_lung]] 的疾病型命名体系不同）→ 两页不可互套 marker。
- **脂肪成纤维细胞缺失**：本图谱**未检出 lipofibroblast**，故本页不得作为 lipofibroblast 的替代注释位 [r1]。
- **`cl_id` 借用**：`CL:0000186`（myofibroblast）为宽带锚点；`parent` = [[fibroblast]]（`CL:0000057`）表**谱系归属**，非分子等价。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **本页定位**：He 2022 的 **MyoF2** 簇。三个肌成纤维亚群**均记在本页**（MyoF1/MyoF2/MyoF3 的差异与时间学见于 `Distinguishing`）——按"同页状态轴优先于建兄弟页"的原则处理；若后续文献给出独立谱系证据，MyoF3 可按 `cell_state` 拆分并 `parent: fetal_lung_myofibroblast_notum_wnt_inhibitor`。
- **Wnt 生态位双极性**：同一远端间质内，[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] 供 `WNT2`，本页供 `NOTUM` → 提示远端 niche 存在**配体–抑制剂并置**的 Wnt 剂量控制；此为 He 2022 niche 分析的直接产物，**未做功能扰动**。
- **待补**：`NOTUM` 的**蛋白层/分泌活性**（仅转录 + 染色质开放）；`THBD` 蛋白（CD141）共染以固定 MyoF1/MyoF2 分界；MyoF3 → 成熟肺泡肌成纤维的**谱系追踪**（当前为轨迹推断）；`RSPO2`/`BMPER` 的蛋白层验证与功能（BMP 拮抗/R-spondin 的 Wnt 增强）在胎儿肺中的意义。