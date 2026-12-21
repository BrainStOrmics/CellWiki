---
id: t_cd8_tnf_ifng
type: cell_identity
granularity: cell_state
title: TNF+ IFNG+ CD8+ T Cell
aliases:
- T_CD8_c06-TNF
- TNF-high CD8 T cell
- IFNG+ CD8 T cell
cl_id: CL:0000625
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- t_cd8_proliferative_mki67_gzmk
- mait_cell_trav1_2_slc4a10_gzmk
core_signature:
  rna:
    pos:
    - TNF
    - IFNG
    - CCL4
    - CD8A
    - CD3D
    neg:
    - CD4
    - MKI67
    - MS4A1
---

# TNF+ IFNG+ CD8+ T Cell

> PBMC 中**唯一**特异性富集 `IFNG` 的 CD8 亚群（`T_CD8_c06-TNF`）；`TNF^hi CCL4^hi IFNG^hi`，属双阳性高炎症亚型，重症进展期升高。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe progression)
- **RNA** (`10x 5' scRNA`): +TNF[r1], +CCL4[r1], +IFNG[r1]；簇标签 `T_CD8_c06-TNF`[r1]
- **Hyper-inflammatory calling**: 双阳性——cytokine score 与 `HALLMARK_INFLAMMATORY_RESPONSE` 在本簇 vs 其余细胞单尾 Mann-Whitney **均 p<0.0001**[r1]（口径见 [[covid_cytokine_storm_scores]]）
- **IFNG specificity**: 全 PBMC 亚型扫描中，本簇是**唯一**呈现特异性 `IFNG` 富集者；其余 8 个 cytokine-score-only 亚型的共性模块为 `IGF1/TXLNA/SCYL1/IL16/VEGFB/MIF/CCL5/IL32`，不含 `IFNG`[r1]
- **Frequency**: 重症进展期升高（progression-severe 高富集组：`Mono_c1`、`T_CD8_c09`、`T_CD8_c06`、`Mono_c3`）[r1]
- **Age association**: 进展期患者中本簇 `IFNG` 表达量随年龄升高（p<0.05）；流感对照数据（Lee 2020，Scanpy `ingest` 投影）无同类年龄依赖细胞因子表达[r1]
- **Plasma validation** (`19 配对患者`): 血浆 IFNG 随病情加重阶梯上升 20 → 32 → 52 → 55 pg/mL（p=6.4×10⁻⁵ / 0.017 / 0.00057，对应不同对照比较），与转录组方向一致[r1]
- **Tissue restriction**: BALF 内 CD4/CD8 T 细胞与上皮细胞**均不显示**炎症评分升高——作者据此认为该 T 细胞细胞因子程序是**血液受限**的[r1]

## Distinguishing

- **vs [[cd8_t_cell]]（基线）**: 保留 `CD8A/CD3D` 门控，叠加 `TNF^hi/CCL4^hi/IFNG^hi`；`MKI67-`[r1]。
- **vs [[t_cd8_proliferative_mki67_gzmk]]**: 后者为 `+MKI67/+STMN1/+HMGB2/+GZMK` 增殖态，本簇不表达增殖模块[r1]。
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]**: MAIT 样簇 `+SLC4A10/+CD40LG/+LTB`，与本簇的 `TNF/CCL4/IFNG` 效应模块互斥[r1]。

## Annotation Pitfalls

- **cytokine score ≠ IFNG**: 8 个仅 cytokine-score 阳性的亚型共享泛细胞因子模块却不表达 `IFNG`，不可把通用 cytokine score 当作 Th1/IFNG 活性代理[r1]。
- **血浆与转录组的一致性仅限四项**: 血浆 IL1B/TNF/IL-6/CCL3 与 scRNA-seq 一致升高；其余细胞因子未有一致性验证[r1]。
- **年龄效应是条件性的**: `IFNG`–年龄相关仅在「进展期」患者中显著（p<0.05），不是全队列普遍现象[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 谱系共性门控见 [[cd8_t_cell]]；同论文 hyper-inflammatory 判定口径见 [[covid_cytokine_storm_scores]]。
- 论文同时提及流感患者亦见 IFNG 升高，提示该程序并非 SARS-CoV-2 特有，但年龄依赖性未见对应模式。