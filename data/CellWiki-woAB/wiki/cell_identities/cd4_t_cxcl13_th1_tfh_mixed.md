---
id: cd4_t_cxcl13_th1_tfh_mixed
type: cell_identity
granularity: cell_state
title: CXCL13+ CD4+ T Cell (mixed Th1/Tfh, TOX2+ BHLHE40+ CXCR5+)
aliases: [CD4-CXCL13, CD4_T_CXCL13, t_CD4-CXCL13, CXCL13+ CD4 mixed Th1/Tfh, TFH-like CXCL13+ CD4]
cl_id: CL:0000545
parent: cd4_t_cell
confused_with: [cd4_t_th1_cxcl13, cd4_tfh_il6st, cd4_treg, cd8_t_cxcl13_exhausted_effector]
core_signature:
  rna:
    pos: [CXCL13, TIGIT, ICOS, CTLA4, TOX2, BHLHE40, CXCR5, PDCD1]
    neg: [CD8A, CD8B]
---

# CXCL13+ CD4+ T Cell (mixed Th1/Tfh, TOX2+ BHLHE40+ CXCR5+)

> 肿瘤浸液中的 `CXCL13hi TIGIT ICOS CTLA4 TOX2 BHLHE40 CXCR5 PDCD1` CD4+ T 细胞：兼具 **Th1 与 Tfh** 双程序并带耗竭特征，克隆扩增；在 TCGA BRCA 中与 [[cdc1_cross_presenting_tnbc]] 强相关，是 TLS 样环路中的 CD4 中枢节点。

## Contexts

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel)
- **RNA** (`10x 5' scRNA-seq + scTCR-seq`): +CXCL13[r1], +TIGIT[r1], +ICOS[r1], +CTLA4[r1], +TOX2[r1], +BHLHE40[r1], +CXCR5[r1], +PDCD1[r1], -CD8A[r1], -CD8B[r1]
- **Identity reading**: 混合 **Th1 + Tfh** 特征（`CXCR5`+ 提示滤泡倾向、`BHLHE40`/`TOX2` 提示 Th1 与耗竭轴）叠加耗竭分子，非纯 Th1 亦非纯 Tfh[r1]
- **Clonality** (`scTCR-seq`): 与 [[cd8_t_cxcl13_exhausted_effector]]、Treg 一同呈**克隆扩增**；TCR tracing 显示既有克隆与治疗后新浸润克隆并存[r1]
- **Baseline response association (Pi)**: 基线丰度高 → 联合治疗（atezolizumab + paclitaxel）应答良好[r1]
- **Bulk structural correlation** (`TCGA BRCA`, bulk deconvolution): 与 [[cdc1_cross_presenting_tnbc]] **r = 0.82**（PCC ≈ 0.95）、与 mDC（[[lamp3_dendritic_cell]]）**r = 0.67** —— 是 T 侧最强的一对相关[r1]
- **Ligand–receptor axes** (same bulk correlation network): `CD40LG–CD40`、`PDCD1–CD274`、`TNFSF4–TNFRSF4`、`CD28–CD80`、`CXCR3–CXCL9/CXCL10/CXCL11`[r1]
- **CXCR3 chemokine axis**: 与 [[macro_cxcl9_mmp9_proinflammatory]]（CXCL9/CXCL10/CXCL11 来源）构成 `CXCR3–CXCL9/10/11` 招募回路[r1]
- **Treatment dynamics**: 联合治疗应答者中 **CD4-CXCL13 上升**（高于单药紫杉醇组）；紫杉醇单药应答者中**下降** → 正向 Ti[r1]
- **Co-expansion**: 与 [[b_cell_bfoc_germinal_center_like]]（Bfoc）和 [[ilc3_il7r_lti_like]]（LTi）在联合治疗后**协同扩增**，构成 [[cxcl13_t_bcell_tam_tls_circuit]] 的 CD4 臂[r1]
- **Tissue distribution**: 肿瘤浸液（`t_` 前缀）为主；血液对应簇仅占次要比例[r1]

### Homo sapiens · Liver (HCC / treatment-naive; tumor, adjacent normal liver, peripheral blood)
- **RNA** (`plate-based full-length Smart-Seq2 scRNA + paired TCRαβ`, TraCeR; 4,128 post-QC cells / 6 patients): +CXCL13[r2], +PDCD1[r2], +CTLA4[r2], +TIGIT[r2], -CD8A[r2], -CD8B[r2], -FOXP3[r2]
- **Cluster label**: `C10_CD4-CXCL13`（6 个 CD4 簇之一）；来自 `CD3+CD4+CD25⁻`（helper，非 Treg）分选门[r2]
- **耗竭型 CD4 的判读**: 该队列把 `C10` 作为 **exhausted CD4⁺** 簇定义 —— 锚点是 `CXCL13` + 抑制性受体 `PDCD1/CTLA4/TIGIT`（**本页 `core_signature` 中的 `TOX2/BHLHE40/CXCR5` 属于 `[r1]` 队列，未在 `[r2]` 报告**）[r2]
- **TCR 关系（与 Th1-like 上游）**: 与 `C9_CD4-GZMA`（[[cd4_t_gzma_th1_like_helper]]）**共享克隆型** → `C9` 为 CD4 伪时序骨架上该支的上游候选[r2]
- **TCR 关系（与肿瘤 Treg）**: 与 `C8_CD4-CTLA4`（[[cd4_t_treg_ctla4_tumor_enriched]]）**仅少量共享克隆**；因 82%（71/87）的肿瘤特异 Treg 克隆为唯一克隆，作者据此认为肿瘤 Treg 主体为**独立发育**，少数共享克隆提示「耗竭 CD4 → iTreg」的次要转化[r2]
- **TCR 关系（与细胞毒 CD4）**: 与 `C11_CD4-GNLY`（[[cd4_t_temra_gnly]]）**几无共享 TCR** → `C10` 与 `C11` 为**互斥命运**（自 `C9` 分歧后各自独立）[r2]
- **Clonality**: 克隆扩增主要集中于肿瘤 CD8 与 Treg（TTR > PTR）；`CD25⁻` helper 群体整体**未显示可比的克隆富集** → `C10` 的克隆性弱于 `C8`/耗竭 CD8[r2]
- **对比既往 `CXCL13+` CD4 定义的差异**: `[r1]`（TNBC）以 `CXCR5`+ 与 Tfh 混合 + `TOX2/BHLHE40` 定义；`[r2]`（HCC）只以 `CXCL13/PDCD1/CTLA4/TIGIT` 定义「耗竭 CD4」，**未报告 `CXCR5`/`TOX2`/`BHLHE40`** —— 两队列的「混合 Th1/Tfh」标签不可互认[r1,r2]

## Distinguishing

- **vs [[cd4_t_th1_cxcl13]]（NSCLC 的 Th1-like CXCL13+ CD4）**: 该页是**小鼠/肺**队列的 `IFNG/TBX21`-定义纯 Th1-like 状态；本页明确带 `CXCR5`+ 与 Tfh 混合特征、并额外以 `TOX2/BHLHE40` 与耗竭分子定义。两页为**不同队列、不同定义深度**的 `CXCL13+` CD4 状态，不得互认簇名[r1]。
- **vs [[cd4_tfh_il6st]]（经典 Tfh）**: 经典 Tfh 以 `IL6ST(CD130)`+、`BCL6` 主导、无耗竭程序；本簇为 `CXCR5+` 但叠加 `CTLA4/TIGIT/PDCD1/TOX2` 耗竭程序且 `CXCL13` 极高[r1]。
- **vs [[cd4_treg]]**: Treg 为 `+FOXP3/+IL2RA`，本簇为 `FOXP3` 阴性常规 CD4；尽管二者共享 `CTLA4/TIGIT/ICOS`[r1]。
- **vs [[cd8_t_cxcl13_exhausted_effector]]**: 共享 `CXCL13/PDCD1/TIGIT/ICOS` 程序且同为克隆扩增；以 `+CD4/-CD8A/-CD8B` 与 `+CD8A/+CD8B` 分开[r1]。
- **「混合」是共表达而非双细胞**: 论文以 cluster 级共表达与 `CXCR5` 转录本定义混合性，未做 Th1/Tfh 的单细胞功能验证[r1]。

## Annotation Pitfalls

- **`CD4` 转录本 dropout（10x 5′）**: 必须以 `+CD3D/+CD3E` + `-CD8A/-CD8B` 反向门控确认 CD4 身份，不可仅凭 `CD4` 阳性[r1]。
- **`CXCL13` 为低丰度转录本**: 易 dropout；单细胞阴性不足以排除本簇[r1]。
- **bulk 相关系数不是细胞互作的因果**: TCGA BRCA 的 r=0.82（cDC1）/0.67（mDC）来自 **去卷积后的结构相关性**（summarized at cluster level across patients），非空间共定位亦非共培养证据[r1]。
- **r 与 PCC 混用**: 论文同时给出 r 值与 PCC≈0.95，两指标口径不同（Pearson 与偏相关/其它形式），引用须注明[r1]。
- **「mDC」标签**: 论文中 mDC = `LAMP3+ CCR7+ CCL19+ IDO1+` 成熟 DC；页内链至 [[lamp3_dendritic_cell]]，但其在本队列的簇名与定义与既有页面的队列不同[r1]。
- **克隆扩增 ≠ 抗原特异性**: 无体外或 tetramer 验证[r1]。
- **疗效判定与时间点限制**: 单一 4 周时间点、8 周疗效判定、类固醇混杂[r1]。
- **紫杉醇共给药**: 联合组扩张不能单独归因于 PD-L1 阻断[r1]。
- **`CXCR5` 的 NPC 高 dropout**: 结内/结外 TLS 位置判定需辅以空间或蛋白读出；本队列未做 CXCR5 蛋白共染[r1]。

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3
- [r2] Zheng, C., Zheng, L., Yoo, J.-K., Guo, H., Zhang, Y., Guo, X., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell, 169(7), 1342-1356. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 谱系挂接：[[cd4_t_cell]]；队列语境 [[tnbc_pd_l1_paclitaxel_zhang2021]]。
- 关联特征页：[[cxcl13_t_bcell_tam_tls_circuit]]、[[pi_ti_response_index_axis]]、[[epigenetic_effector_resolution_tcr_tracing]]。
- 与既有 [[cd4_t_th1_cxcl13]] 为**不同队列的独立 CD4-CXCL13 状态**；判读 `CXCL13+` CD4 时须同时核对组织/物种/定义深度。