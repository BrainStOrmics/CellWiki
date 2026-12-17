---
id: nk_cd56bright_cd16hi_transitional
type: cell_identity
granularity: cell_state
title: CD56bright CD16hi Hypomature / Transitional NK Cell
aliases: [CD56bright CD16+, CD56bright CD16hi NK, transitional NK, hypomature NK, NCAM1hi FCGR3Ahi NK]
cl_id: CL:0000623
parent: nk_cell
confused_with: [nk_cd56bright_cd16low, nk_cd56dim_cd16hi_cytotoxic, nk_proliferative_mki67]
core_signature:
  rna:
    pos: [NCAM1, FCGR3A]
    lo: [KLRC1, KLRD1, NCAM1]
    neg: [CD3D, CD3E, TRAC]
  protein:
    pos: [CD56, CD16]
    neg: [CD3]
---

# CD56bright CD16hi Hypomature / Transitional NK Cell

> pan-cancer 中**罕见**的中间态：同时 `NCAM1(CD56)hi` 与 `FCGR3A(CD16)hi`，转录组介于 CD56bright CD16lo 与 CD56dim CD16hi 之间，激活/抑制性受体评分在所有 NK 亚群中**最低**，被解释为「低成熟（hypomature）/过渡」状态。

## Contexts

### Homo sapiens · Pan-cancer (multi-tissue, Tang 2023 atlas)
- **RNA** (`10x 5' scRNA-seq`, 160,011 NK cells / 716 patients / 24 cancer types): +NCAM1[r1], +FCGR3A[r1], -CD3D[r1], -CD3G[r1], -CD3E[r1], -TRAC[r1]
- **受体评分为全图谱最低**：抑制性与激活性受体（`KLRC1`/`KLRD1` 等）综合评分在两轴上都处于 NK 亚群**最低**水平——低于 [[nk_cd56bright_cd16low]]（`KLRC1` 高）与 [[nk_cd56dim_cd16hi_cytotoxic]]（KIR 家族高）[r1]。
- **转录组居中**：整体表达谱坐落于 CD56bright CD16lo 与 CD56dim CD16hi 之间，未被归入任一主隔室[r1]。
- **跨物种类比（假说）**：作者提出其可能对应小鼠 `CD27+CD11b+` NK 细胞（小鼠 NK 成熟的中间阶段）[r1]。

### Homo sapiens · Tumor (melanoma, leukemia)
- **RNA** (`scRNA`): *inherits Pan-cancer (multi-tissue, Tang 2023 atlas)*
- **肿瘤类型富集**：在**黑色素瘤**与**白血病（尤其 AML）**中富集[r1]。
- **临床关联**：在白血病（尤其 AML）中，该 hypomature 状态与**更差生存**相关[r1]。

## Distinguishing

- **vs [[nk_cd56bright_cd16low]]**: 后者 `FCGR3A`(CD16)lo，本页 `FCGR3A`hi；但本页不表达 CD56dim 隔室特征的成熟标志（KIR 家族、`B3GAT1`(CD57)）[r1]。
- **vs [[nk_cd56dim_cd16hi_cytotoxic]]**: 二者都 `FCGR3A`hi，判据须用**受体评分最低** + 转录组居中 + 缺乏 KIR/`B3GAT1` 成熟组合；单看 `FCGR3A` 无法区分[r1]。
- **vs [[nk_proliferative_mki67]]**: 增殖态以 `MKI67`/`STMN1` 定义，本页的「低成熟」不是周期状态；两者可独立出现[r1]。

## Annotation Pitfalls

- **作者明确警告其可检出性极低**：该状态**很少能被 scRNA-seq 检出**，因此各研究间的比例差异极可能反映采样/门控噪声而非真实生物学丰度[r1]。任何「某癌种该亚群比例高」的陈述都必须同时标注该 caveat。
- **不是 CD56/CD16 双阳性的简单归纳**：`NCAM1`hi 与 `FCGR3A`hi 在常规 flow 上会被判为「CD56bright CD16+」，与 CD56dim CD16hi 的经典命名体系冲突；本文用**受体评分**而非表型强度界定[r1]。
- **hypomature 的判据是相对量**（最低受体评分），而非某个阳性 marker，属于**定义负向依赖**的细胞类型，注释稳健性弱[r1]。
- **计算门控偏置**：NK 由 `CD3-` 且 `NCAM1+` 或 `KLRF1+` 计算门控定义；作者自陈跨组织/跨发育态的偏置未评估（见 [[computational_cell_gating_scrna]]）[r1]。
- **生存关联的因果性**：白血病中的生存关联为观察性，未排除其他免疫群体的贡献[r1]。

## References

- [r1] Tang, F., Li, J., Qi, L., Liu, C., Wang, Y., Chen, Y., ... & Zhang, Z. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell, 186(19), 4235-4251. | year: 2023 | if: 45.5 | weight: 44

## Notes

- 本页为 `granularity: cell_state`（过渡/低成熟状态），`parent` 挂接于 [[nk_cell]] 谱系（该状态横跨两个主隔室的边界，故不挂在任一隔室页下）。
- 参考上下文：[[pan_cancer_nk_atlas_tang2023]]；整合方法见 [[bbknn_batch_integration]]。
- **待办**：小鼠 `CD27+CD11b+` NK 的对应性目前仅为作者假说，无跨物种映射实验（如 ortholog signature 共嵌入）支持[r1]。