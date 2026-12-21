---
id: cd4_t_treg_ctla4_tumor_enriched
type: cell_identity
granularity: cell_state
title: Tumor Treg (C8_CD4-CTLA4; FOXP3+ CTLA4-high TNFRSF9/18/4+ TIGIT+ CCR8+ LAYN+ RGS1+ STAT3+ PTPN22+)
aliases: [C8_CD4-CTLA4, C8_CD4_CTLA4, TTR, tumor Treg, tumour-resident Treg, intratumoral Treg, CTLA4-high tumor Treg]
cl_id: CL:0000815
parent: cd4_treg
confused_with: [cd4_treg, cd4_t_peripheral_treg_ccr7_foxp3, cd4_treg_tnfrsf9, cd4_t_ccr8_treg, cd8_t_exhausted_layn]
core_signature:
  rna:
    pos: [CTLA4, FOXP3, TNFRSF9, TNFRSF18, TNFRSF4, TIGIT, CCR8, LAYN]
    lo: [IL7R]
    neg: [CD8A, CD8B]
---

# Tumor Treg (C8_CD4-CTLA4; FOXP3+ CTLA4-high TNFRSF9/18/4+ TIGIT+ CCR8+ LAYN+ RGS1+ STAT3+ PTPN22+)

> 肝细胞癌（HCC）肿瘤内的 `FOXP3+ CTLA4hi TNFRSF9 TNFRSF18 TNFRSF4 TIGIT CCR8 LAYN RGS1 STAT3 PTPN22` Treg：**肿瘤富集、克隆富集、并在肿瘤核心被保留**；其 401 基因肿瘤 Treg 签名与已发表 melanoma/breast/colon/lung Treg 签名高度重叠（p<2×10⁻⁸⁵），且与耗竭 CD8 签名共享 22 个基因[r1]。

## Contexts

### Homo sapiens · Liver (HCC / treatment-naive; tumor, adjacent normal liver, peripheral blood)
- **RNA** (`plate-based full-length Smart-Seq2 scRNA + paired TCRαβ`, TraCeR; 4,128 post-QC cells / 6 patients; 4,032 cells with assembled TCRs): +CTLA4[r1], +FOXP3[r1], +TNFRSF9[r1], +TNFRSF18[r1], +TNFRSF4[r1], +TIGIT[r1], +CCR8[r1], +LAYN[r1], +RGS1[r1], +STAT3[r1], +PTPN22[r1], lo:IL7R[r1], -CD8A[r1], -CD8B[r1]
- **Cluster label**: `C8_CD4-CTLA4`（6 个 CD4 簇之一）；原文简称 **TTR（tumor Treg）**，与血源 `C7_CD4-FOXP3` 即 [[cd4_t_peripheral_treg_ccr7_foxp3]]（PTR）成对[r1]
- **组织偏好**: **肿瘤富集**；肿瘤内 `CD25hi CD4+` 比例升高，且 FOXP3⁺ Treg 在**肿瘤核心被保留**（Opal 多重 IHC，tumor core vs outer cortex）→ 免疫抑制性核心[r1]
- **肿瘤 Treg 签名（401 基因）**: `C8` 对比非 Treg 的差异表达（`limma` moderated t, **adj p<0.01, FC≥2**）；代表基因 `FOXP3`、`CTLA4`、`TNFRSF18`、`TNFRSF4`、`CCR8`[r1]
- **跨癌种签名的外部复现**: 与已发表的 melanoma / breast / colon / lung Treg 签名重叠 **p < 2×10⁻⁸⁵**；在 33 个共享基因中复现了 31 个；另报告 **146 个本数据集独有基因**（`RGS1`、`STAT3`、`PTPN22` 等）[r1]
- **与耗竭 CD8 的共享模块**: 82 基因耗竭签名（exhausted vs non-exhausted tumor-infiltrating T cells）中 **22 个**在肿瘤 Treg 亦高，含 `CTLA4`、`TIGIT`、`LAYN`、`TNFRSF9` → 见 [[tumor_treg_exhausted_cd8_shared_gene_program]][r1]
- **Clonality** (`scTCR-seq`): **克隆富集**（TTR clonal enrichment > PTR）；**71/87（82%）的肿瘤特异 Treg 克隆型为唯一克隆** → 肿瘤内 Treg 多为局部克隆扩增而非共享外周克隆[r1]
- **TCR 关系（谱系推断）**: 与 `C10_CD4-CXCL13`（[[cd4_t_cxcl13_th1_tfh_mixed]]）的克隆共享**有限**；少量共享克隆提示「耗竭 CD4 → iTreg」的次要转化，主体仍为**独立发育**路径[r1]
- **`LAYN`（Layilin）**: 在本簇与 `C4_CD8-LAYN`（[[cd8_t_exhausted_layn]]）**同为高表达** —— 罕见的「肿瘤 Treg + 耗竭 CD8 双共享基因」；见 [[layn_layilin_immunosuppressive_axis_hcc]][r1]
- **`LAYN` 蛋白动态**（健康供者 PBMC）: 静息态于 `CD14+` 髓系、B、CD4⁺、Treg、CD8⁺ 均**不表达**；anti-CD3/CD28 活化 2 天后 **>30% 的 Treg 与 CD8⁺** 诱导表达（CD8 侧第 1–6 天），常规 CD4⁺ 则**极低**；优先出现在 `FOXP3+Helios+`（稳定、抑制型）Treg，而非 `FOXP3+Helios⁻`；蛋白见于 `PD-1+` 与 `PD-1⁻` 细胞，但**仅见于 LAG-3⁻ 细胞**（与 LAG3 互斥）[r1]
- **`CCR8` 在本队列不预后**: TCGA-LIHC 中 `LAYN` 高 → DFS 更短（**p=0.002 log-rank；HR 1.62, 95% CI 1.19–2.21**，CD3 归一化后），而 **`CCR8` 在 HCC 无预后意义**；`PHLDA1`、`SNAP47` 高亦预后差[r1]
- **`CD25hi` 分选不纯 → Treg 需转录组定义**: 作者明确 Treg 是**事后按签名**定义（分选门 top 4% CD25hi 并不纯净），故 `C8` 是 signature 定义的肿瘤 Treg 簇[r1]

## Distinguishing

- **vs [[cd4_t_peripheral_treg_ccr7_foxp3]]（`C7_CD4-FOXP3` / PTR）**: 同队列的两极。本页**肿瘤富集 + 克隆富集 + 激活模块（`TNFRSF9/18/4`、`CCR8`、`LAYN`、`TIGIT`、`CTLA4`-high）**；PTR 为**血富集 + 克隆静息 + 激活模块低**，且主要来自 `CD3+CD4+CD25hi` 分选门[r1]。
- **vs [[cd4_treg]]（谱系基线）**: 谱系基线是 `FOXP3/IL2RA(CD25)/CTLA4/TIGIT/IKZF2` + `lo:IL7R`；本页的判别增量是**激活/共刺激模块（`TNFRSF9/18/4`、`CCR8`、`LAYN`、`RGS1`）与肿瘤富集**，而非新的谱系 marker[r1]。
- **vs [[cd4_treg_tnfrsf9]]（CRC/LARC `TNFRSF9`-anchored）**: 二者同为「激活肿瘤 Treg 极」，但锚定基因不同 —— 本页以 `CTLA4`-high 命名并同时呈 `CCR8`/`LAYN`/`RGS1`/`STAT3`/`PTPN22`；CRC 页以 `TNFRSF9`(4-1BB) 命名。**合并于 marker 面板，不可互换簇名**[r1]。
- **vs [[cd4_t_ccr8_treg]]（NSCLC `CCR8+` 激活 Treg）**: 同属激活肿瘤 Treg 极，但该队列的判别轴是 `CCR8` 与 `TNFRSF4/18`-high（并含 `MKI67`-high 的增殖 Treg 分支如 [[cd4_t_treg_proliferating]]）；本页的核心判别是 `CTLA4`-high，且在该队列 `CCR8` **不具预后性**[r1]。
- **vs [[cd8_t_exhausted_layn]]（`C4_CD8-LAYN`）**: 共享 `CTLA4/TIGIT/LAYN/TNFRSF9` 与「肿瘤富集 + 克隆扩增」；以 `+FOXP3/+CD4` 与 `+CD8A/+CD8B/+CXCL13` 分开 —— 22 个共享基因即由此而来[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（`C10_CD4-CXCL13`）**: 二者共享 `CTLA4/TIGIT` 且克隆共享**有限**（少数共享克隆），本页 `FOXP3+`、`C10` 为 `FOXP3⁻` 常规 CD4[r1]。
- **「TTR 优于 PTR」的克隆学含义**: 「肿瘤特异克隆 82% 唯一」支持**局部扩增**，但作者同时指出 HBV⁺ 癌旁肝中的相似克隆**并未富集**（反对 HBV 抗原驱动），并**未排除**外周/淋巴结扩增后迁移[r1]。

## Annotation Pitfalls

- **`CD25hi` 分选门不等于 Treg**: 本队列分选为 `CD3+CD4+CD25hi`（top 4%），作者自陈门**不纯净**、Treg 只能**事后按转录组签名**定义；以 `CD25` 为 Treg 门控会同时纳入活化常规 CD4[r1]。
- **401 基因签名 ≠ 通用 Treg 门控**: 该签名是 **`C8` vs 非 Treg** 的差异表达（adj p<0.01, FC≥2），用其反向注释血源 `C7` 会漏检（`C7` 不表达激活模块）；反之，用通用 Treg 门控（`FOXP3/IL2RA`）会把 `C7`、`C8` 合并、丢失肿瘤极性[r1]。
- **p<2×10⁻⁸⁵ 是「签名重叠」检验**: 该 p 值来自与已发表 Treg 签名的基因集重叠/超几何式比较，衡量的是**基因集层面的一致性**，不是细胞或患者层面的因果证据；且「33 个共享基因复现 31 个」的分母取决于被比较的已发表签名集合[r1]。
- **146 个「数据集独有」基因可能是平台/队列效应**: `RGS1`/`STAT3`/`PTPN22` 的「独有」是基于**已发表签名基因列表**，而非在原始数据中重新检验；Smart-Seq2 全长测序（~1.29×10⁶ read pairs/cell）对低丰度转录本灵敏度高于 10x，跨平台结论需校正[r1]。
- **22/82 共享 exhaustion 基因的口径**: 共享基因来自两个**分别定义**的签名交集（exhausted vs non-exhausted TTC；`C8` vs 非 Treg），交集本身不做共调控检验；把 `CTLA4`/`TIGIT`/`LAYN`/`TNFRSF9` 写成「同一程序」是**共表达观察**而非机制[r1]。
- **`LAYN` 蛋白证据来自活化 PBMC，不是肿瘤 Treg**: 蛋白动态、`FOXP3+Helios+` 偏好、与 `LAG-3` 互斥等均由**健康供者 PBMC 活化**体系获得（2–4 例/组）；肿瘤内 `LAYN` 仅转录组水平，未做 `LAYN` IHC 共染[r1]。
- **`LAYN` 预后为 TCGA-LIHC bulk 关联**: CD3 归一化后的 DFS 关联（HR 1.62）是**bulk 表达–生存**回归，不建立单细胞层面的因果；且 `CCR8` 在 HCC 无预后，提示「激活 Treg 的某一 marker 有预后」不可跨癌种外推[r1]。
- **`LAYN` 与 `LAG3` 互斥仅限蛋白层（活化 PBMC）**: 「`LAYN+` 细胞为 `LAG-3⁻`」是 FACS 蛋白读数，与 10x 的 `LAG3` 转录本检出不等价[r1]。
- **克隆富集的定义依赖捕获深度**: 扩增定义 = 同一 TCRα–β 对在某一群体中 ≥3 个细胞；TraCeR 组装在 **4,032/4,128** 细胞上成功、**3,792** 细胞有 ≥1 个配对生产性 α–β —— 「82% 唯一克隆」随 TCR 回收率变化[r1]。
- **细胞周期亚簇被排除**: `C4`、`C8`、`C10` 的 cell-cycle 亚簇（共 62 个细胞）被剔除于 t-SNE / DEG 分析之外；本页 `401` 基因签名未包含循环 Treg[r1]。
- **空间保留 ≠ 迁移**: 「Treg 在肿瘤核心被保留」是 Opal IHC 的**静态空间读数**，不能推断外周向核心的迁移方向；本文对外周迁移/chip 的排除仅到「未正式排除」的地步[r1]。
- **小样本与患者构成**: 6 例 treatment-naive（4M/2F; I=3, II=1, IVB=2；5/6 HBV⁺），功能实验每组 2–4 例；P1202 为 Tang2010 方案（3′ bias、无 TCR 组装、无 bulk 外显子/RNA）[r1]。
- **不要把簇名当跨队列标识**: `C8_CD4-CTLA4` 是 Zheng 2017 内部标签；其他队列有 `c27_CD4_Treg-CTLA4`、`CD4.c20`、`CD4-Treg-TNFRSF9` 等各自独立的簇名，须回到 `FOXP3/CTLA4/TNFRSF9/TIGIT/CCR8/LAYN` 面板比对[r1]。

## References

- [r1] Zheng, C., Zhang, X., Guo, X., Wu, J., Ren, L., Zhang, Y., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 谱系挂接：[[cd4_treg]]；同队列血源对照：[[cd4_t_peripheral_treg_ccr7_foxp3]]（PTR）。
- 队列语境：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]（血–肿瘤–癌旁三部位；Smart-Seq2；paired TCR；4,128 post-QC cells）。
- 关联特征页：[[tumor_treg_exhausted_cd8_shared_gene_program]]（22/82 共享基因）、[[layn_layilin_immunosuppressive_axis_hcc]]（`LAYN` 共享 + TCGA-LIHC 预后）。
- CD4 区室伙伴：[[cd4_t_naive_ccr7_se11_tcf7]]、[[cd4_t_gzma_th1_like_helper]]、[[cd4_t_cxcl13_th1_tfh_mixed]]、[[cd4_t_temra_gnly]]。
- 跨队列同极 Treg 状态（合并于 marker 面板而非簇名）：[[cd4_treg_tnfrsf9]]、[[cd4_t_ccr8_treg]]、[[cd4_t_treg_tnfrsf9_activated_hivep1]]。
- 本队列 web 资源：http://hcc.cancer-pku.cn（原文提供）。