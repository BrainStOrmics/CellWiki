---
id: mono_cd14_vcan
type: cell_identity
granularity: cell_state
title: VCAN+ CD14+ Monocyte
aliases: [Mono_c3-CD14-VCAN, Mono_c3, CD14-VCAN monocyte, VCANhi monocyte, Mono-CD14, CD14+ monocyte compartment]
cl_id: CL:0000576
parent: monocyte
confused_with: [mono_cd14_il1b_cytokine_storm, mono_cd14_hladpb1, monocyte]
core_signature:
  rna:
    pos: [VCAN, CD14, IL1R2, IL10]
    neg: [CCL3, HLA-DPB1, CD3E]
  protein:
    pos: [CD14]
    neg: [CD3]
---

# VCAN+ CD14+ Monocyte

> `VCAN` 高表达的 CD14+ 单核细胞状态；在 COVID-19 **进展期重度与恢复期重度均升高**，并以高 `IL1R2` 相互作用评分与肺泡巨噬细胞耦联。
> 在泛癌单核/巨噬细胞图谱（12 癌型、135 供体、n=182,158 细胞）中，单核细胞区分**恰好 2 个隔室**（Mono-CD14、Mono-CD16），本页即其中的 **Mono-CD14** 隔室 [r2]。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe progression)
- **RNA** (`scRNA`): hi:VCAN[r1], +CD14[r1], +IL1R2[r1], +IL10[r1], -CCL3[r1], -HLA-DPB1[r1]
- **Module score** (`Seurat AddModuleScore`): prog:cytokine_score+[r1], prog:inflammatory_score+[r1]（双阳性，p < 0.0001；见 [[covid_cytokine_storm_scores]]）[r1]
- **Δ abundance**: 进展期重度与恢复期重度**均富集**（高）；为本页状态与 `Mono_c1` 的主要差别之一[r1]

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **Δ abundance**: 恢复期重度仍为高富集[r1]
- **Age association**: 恢复期该簇比例随年龄升高（p < 0.0002）[r1]
- **Interaction** (`CSOmap` 2D 伪空间): 与 BALF `Macro_c2`（`IL1R2+`）配体–受体相互作用评分 **> 45**（全数据集最高区间之一）[r1]

### Homo sapiens · BALF (COVID-19 / severe)
- **RNA** (`scRNA`): *inherits PBMC (COVID-19 / severe progression)* + hi:VCAN[r1], +IL1R2[r1]
- **Module score**: 肺部 5 个双阳性亚型之一（双 score 均 p < 0.0001）[r1]

### Homo sapiens · Pan-cancer (tumor / adjacent normal / PBMC; Mono-CD14)
- **Nomenclature** (`Seurat v5.0.1 + Harmony`, KNN res 0.4): 该图谱将单核/巨噬谱系分为 8 个亚群 = **2 个单核隔室**（Mono-CD16、**Mono-CD14**）+ 6 个巨噬谱系状态（CXCL10⁺、SPP1⁺、C1QC⁺、MACRO、LYVE1⁺、MKI67⁺）；本页对应 **Mono-CD14** [r2]
- **RNA** (`scRNA`, Wilcoxon DEG: >25% 表达、adj p<0.05、log2FC>0.5): 单核隔室以经典单核门控识别（`CD14` 高、`FCGR3A/CD16` 低），与 `Mono-CD16` 构成 CD14/CD16 二分 [r2]
- **Tissue preference** (`Ro/e`, vs 癌旁正常与 PBMC): 单核隔室（Mono-CD14 / Mono-CD16）**非肿瘤富集**；肿瘤富集者为巨噬谱系中的 CXCL10⁺、SPP1⁺、C1QC⁺、MKI67⁺ [r2]
- **Context**: 见 [[pan_cancer_spp1_socs1_ifn_tam_atlas_sun2026]]

## Distinguishing

- **vs [[mono_cd14_il1b_cytokine_storm]]**：后者 `hi:CCL3/hi:TNF/hi:IL1RN/CXCL8`、富集峰在进展期；本状态以 `hi:VCAN` 定义，且在恢复期仍高[r1]。
- **vs [[mono_cd14_hladpb1]]**：后者以 `hi:HLA-DPB1`（MHC-II）为定义特征、在年长恢复期患者更高；本状态 `-HLA-DPB1`（相对低）[r1]。
- **vs [[monocyte]] 线基底**：`VCAN` 本身是经典单核细胞通用门控之一，**不可单凭 `VCAN+` 就判为本状态**——须以 `VCAN` 相对高表达 + 重症/恢复期富集 + `IL1R2+` 组合判读[r1]。
- **`IL1R2` 是受体不是配体**：本状态高 `IL1R2` 意味着接收 [[megakaryocyte]] 与 `Mono_c1` 来源的 `IL1B` 信号，属信号接收侧[r1]。
- **vs Mono-CD16（`FCGR3A`/CD16⁺ 非经典单核）**：泛癌图谱中单核隔室仅此二分；本页为 `CD14` 高 `FCGR3A` 低侧，Mono-CD16 为 `FCGR3A/CD16` 高侧 [r2]。注意 COVID-19 语境下的 `IL1R2+`/`IL10+` 富集特征为疾病特异，泛癌稳态语境不以此判别 [r1,r2]。
- **vs 6 个巨噬谱系状态**：`Mono-CD14` 属单核隔室而非巨噬状态；`CXCL10⁺/SPP1⁺/C1QC⁺/MACRO/LYVE1⁺/MKI67⁺` 六者才是巨噬谱系状态，且肿瘤富集者为其中四个（CXCL10⁺、SPP1⁺、C1QC⁺、MKI67⁺）[r2]。

## Annotation Pitfalls

- **与经典单核细胞门控混淆**：`VCAN`/`FCN1`/`S100A8-A9` 为 CD14+ 单核细胞通用阳标志，本状态的判别依赖**簇级相对表达与富集方向**，不是额外阳性标志[r1]。
- **年龄混杂**：恢复期年龄相关性 p < 0.0002，跨组比例比较需年龄匹配或协变量校正[r1]。
- **冷冻处理效应**：冷冻 PBMC 基线簇比例高于新鲜（~8.2 vs ~5.8），富集方向须在同批内比较[r1]。
- **隔室 vs 状态的层级混淆**：泛癌图谱中 `Mono-CD14` 是**单核隔室**（2 个之一），与 6 个巨噬谱系状态并列于同一 8 亚群层级；不要把 `Mono-CD14` 当作巨噬状态一并做肿瘤富集比较 [r2]。
- **`Mono-CD14` 命名不带 `VCAN`**：该图谱以 CD14/CD16 轴命名单核隔室，并未用 `VCAN` 定义；跨论文对齐时按 `CD14+ 经典单核` 等价处理，勿因未列 `VCAN` 而判为不同细胞 [r2]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43
- [r2] Sun, L., et al. (2026). An SPP1-SOCS1 pathway constrains interferon responses in tumor-associated macrophages and shapes an immunosuppressive tumor microenvironment. Immunity. 10.1016/j.immuni.2026.04.001 | year: 2026 | if: 25.5 | weight: 25.5

## Notes

- **肺–血串扰**：BALF 侧最高评分相互作用为 `Macro_c2` 的 `CCL7/CCL13/CCL2` → 本状态及 `Mono_c1` 的 `CCR5/CCR2`（34–45）[r1]。
- **`IL10` 供体**：与 [[mono_cd14_hladpb1]] 并列为重症新获 `IL10–IL10RA/RB` 相互作用来源[r1]。
- **患者分层**：以 `Mono_c1` 与 Mega 富集分层时，本状态不参与该二元分组（neither 42.1% / Mono 34.2% / both 15.8% / Mega 7.9%）[r1]。
- `granularity` 记为 `cell_state`：同 `CL:0000576`，以疾病/恢复期富集与相对表达定义。