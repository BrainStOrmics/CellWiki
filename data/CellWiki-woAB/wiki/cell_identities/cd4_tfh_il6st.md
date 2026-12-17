---
id: cd4_tfh_il6st
type: cell_identity
granularity: cell_type
title: T Follicular Helper T Cell (Tfh, IL6ST+)
aliases: [Tfh, c08_CD4_Tfh_IL6ST, c08_CD4_Th_ILEST, Follicular helper T cell, IL6ST+ Tfh]
cl_id: CL:0002038
parent: cd4_t_cell
confused_with: [cd4_t_cell, cd4_treg, cd4_th17_cell]
core_signature:
  rna:
    pos: [IL6ST, CXCL13, PDCD1, TIGIT, ICOS, TOX2, IL21]
    neg: [FOXP3, CD8A]
  protein:
    pos: [CD4, CD3, PD1]
    neg: [CD8A]
  chromatin:
    motifs: [BCL6, ASCL2]
---

# T Follicular Helper T Cell (Tfh, IL6ST+)

> CXCL13/PD-1-high CD4+ helper population that seeds and maintains tertiary lymphoid structure (TLS) B cell follicles; the CD4 anchor of the TLS-like co-variation program `NMF2`.

## Contexts

### Homo sapiens · Colon (CRC / neoadjuvant anti-PD-1)
- **RNA** (`10x 3' scRNA`): +IL6ST[r1], +CXCL13[r1], +PDCD1[r1], +TIGIT[r1], +ICOS[r1], +TOX2[r1], -FOXP3[r1], -CD8A[r1]
- **Spatial** (`mIF`): TLS 结构为 dense `CD20+` B cell follicle + **perifollicular CD8+ T cells** + **sparse intrafollicular CD4+** — i.e. Tfh 在滤泡内丰度低、需靠 `CD4` 稀疏信号与 `CXCL13` 定位判读[r1]
- **Program coupling** (`NMF2`, TLS-like): c08_CD4_Tfh_IL6ST 为该程序的核心 loading cluster，与 [[germinal_center_b_cell]], c16_CD8_Tn_SELL, c40_NaiveB_IGHD 共变[r1]
- **Dynamics** (`NMF2` load): 治疗后在应答者中升高（CR vs SD P=0.018；PR vs SD P=0.05）[r1]

### Homo sapiens · Tumor, pan-cancer (external re-analysis)
- **RNA** (`scRNA` 再分析): 该 TLS-like 程序与 CXCL13+ CD4 群体在 NSCLC / HNSCC 中亦可识别，但与肿瘤反应性 CD8 状态并非一一对应[r1]

## Distinguishing

- **vs [[cd4_treg]]**: Tfh 为 `-FOXP3`、`-IL2RA(CD25)hi`，而共表达 `+CXCL13/+PDCD1/+ICOS/+IL21`；TLS 内 Treg 常紧邻 Tfh，须用 `FOXP3` 明确拆开[r1]。
- **vs [[cd4_th17_cell]]**: Th17 (`c07_CD4_Th17_CTSH`) 以 `RORC/CTSH/IL17A` 为主、缺乏滤泡归巢与 `CXCL13`；Th17 属于肿瘤富集程序 [[tme_program_tumor_enriched_nmf4]]，Tfh 属于 [[tls_program_nmf2]]，二者在 NMF 负荷上方向相反[r1]。
- **vs 循环 Tfh (cTfh)**: 无淋巴结与血液配对样本可验证，本页仅描述组织内 TLS 相关 Tfh；作者明确提示缺少淋巴结取样，两阶段 priming 模型无法检验[r1]。

## Annotation Pitfalls

- **`IL6ST` 命名歧义**：原论文聚类标签写作 `c08_CD4_Th_ILEST`（typo），与 `c08_CD4_Tfh_IL6ST` 为同一簇，注释时须归一[r1]。
- **稀疏滤泡内 CD4**：mIF 下滤泡内 CD4+ 极稀疏，仅凭 `CD4` 阳性率会严重低估 Tfh 丰度；应以 `CXCL13+CD3+CD4+` 共染或 scRNA `+CXCL13` 为准[r1]。
- **`CD4` dropout**（见 [[scrna_10x_3p]]）：3' 化学在 Tfh 中 `CD4` 检出偏低，应联合 `-CD8A/-CD8B` 与 `+IL6ST/+CXCL13` 门控[r1]。

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0002038`[r2]。
- 本页仅整合 Chen 2024 单篇证据；Tfh 的 BCL6/IL-21 经典门控在 3' scRNA 中不稳，暂不写入 `core_signature` 的 pos 列表（仅保留于正文 Distinguishing 上下文）。