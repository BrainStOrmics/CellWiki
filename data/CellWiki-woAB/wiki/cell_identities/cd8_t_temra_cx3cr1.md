---
id: cd8_t_temra_cx3cr1
type: cell_identity
granularity: cell_state
title: CX3CR1+ Terminally Differentiated Effector Memory CD8+ T Cell (CD8-Temra-CX3CR1)
aliases:
- CD8-Temra-CX3CR1
- CX3CR1+ Temra
- CD45RA+ CX3CR1+ CD8 T cell
- cytotoxic Temra
cl_id: CL:0000908
parent: cd8_t_cell
confused_with:
- cd8_t_tem_ifng
- cd8_t_tm_gpr183
- cd8_nk_like_tyrobp
core_signature:
  rna:
    pos:
    - CX3CR1
    - CD8A
    - KLRG1
    - GZMB
    - FGFBP2
    - ZEB2
    lo:
    - CCR7
    - SELL
    - TCF7
    - IL7R
    neg:
    - CD4
    - FOXP3
  protein:
    pos:
    - CD8
    - CD45RA
    - CX3CR1
    neg:
    - CCR7
---

# CX3CR1+ Terminally Differentiated Effector Memory CD8+ T Cell (CD8-Temra-CX3CR1)

> `CX3CR1`+ terminally differentiated, cytolytic effector-memory CD8+ T cell that is **blood-resident** in the LARC cohort and acts as the TCR-sharing recruitment partner of intratumoral [[cd8_t_tem_ifng]].

## Contexts

### Homo sapiens · Peripheral Blood (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 44 blood samples, paired pre/post): +CX3CR1[r1], +CD8A[r1], +KLRG1[r1], +GZMB[r1], +FGFBP2[r1], +ZEB2[r1], lo:CCR7[r1], lo:SELL[r1], lo:TCF7[r1], lo:IL7R[r1], -CD4[r1], -FOXP3[r1]
- **Compartment**: peripheral blood (PBL/PBMC) rather than tumor-infiltrating[r1]
- **TCR sharing with tumor**: shares clones with intratumoral [[cd8_t_tem_ifng]]; **shared clone number and clone size ↓ post-nRT** and **↑ post-TNT**[r1]
- **Interpretation**: one of the three blood pools (with [[cd8_t_tm_gpr183]] and [[cd8_nk_like_tyrobp]]) feeding the effector rebound — the radiation arm lymphodepletes the shared repertoire while TNT restores it[r1]
- **Recruitment framing**: post-TNT recovery of tumor effectors is attributed to recruitment/retention, since proliferation signatures fell across cell types post-treatment[r1]

### Homo sapiens · Colorectum (CRC / treatment-naive; blood, normal mucosa, tumour)
- **RNA** (`plate-based full-length scRNA-seq + paired TCRαβ`, 10,805 post-TCR-QC T cells, 12 patients: 4 MSI-H / 8 MSS): +PRF1[r2], +GZMB[r2], +GZMH[r2], +S1PR1[r2], +S1PR5[r2], +ITGB7[r2]; **-PDCD1**[r2], **-HAVCR2**[r2] — 即该队列 TEMRA 明确不进入耗竭轴
- **Compartment**: **blood-enriched**；与 TN/TCM 同属血侧簇，描述为**近期活化的效应细胞（recently-activated effector）**[r2]
- **STARTRAC-migr**: **全队列最高**的迁移指数 —— 在 blood / normal mucosa / tumour 三处均有克隆分布，是 8 个 CD8 簇中最「游走」的状态（见 [[startrac_lineage_indices]]）[r2]
- **Fate bifurcation**: `Monocle2` + `STARTRAC-tran` 将肿瘤内 **CD8 TEM** 置于分叉点，一支向本簇（血/正常粘膜倾向、迁移性），另一支向 **TEX**（肿瘤限制、耗竭）。**连接 TEM→TEMRA 与 TEM→TEX 的 TCR clonotype 集合互斥** → 提示 TCR 内在的命运决定（见 [[cd8_tem_fate_bifurcation_tcr_mutual_exclusivity]]）[r2]
- **TCR sharing (quantitative)**: **44.35%** 的 TEMRA 扩增克隆型经 **TEM** 与 **肿瘤** 相连，而仅 **5.65%** 连向**血** TEM —— 即 TEMRA 的克隆史几乎全部经由肿瘤侧的 TEM 中转[r2]
- **Mutual exclusivity vs TEX**: 尽管与 TEM 关系密切，**本簇与 [[cd8_t_cxcl13_exhausted_effector]]（TEX）之间无共享克隆型**；二者为同一前体的两条互斥终点[r2]
- **Cross-cancer contrast**: CRC 的肿瘤表型为 TEX-rich（与 HCC 同），NSCLC 为 TRM(ZNF683)-rich；TEMRA 在三者的**血液**组成中相对保守[r2]

## Distinguishing

- **vs [[cd8_t_cxcl13_exhausted_effector]]**: 二者同出肿瘤内 CD8 TEM 分叉点，但 TCR 克隆型互斥；TEX 为 `+PDCD1/+HAVCR2/+TOX/+BHLHE40` 且 STARTRAC-migr 低（tumour-exclusive），本簇为 `-PDCD1/-HAVCR2`、`+PRF1/+GZMB/+GZMH` 且 migr 最高[r2]。
- **vs [[cd8_t_trm_znf683]]（CRC 的 TRM/IEL）**: CRC 的 `CD8_C05-CD6`（CD69+ ITGAE+ 固有层 TRM）与 `CD8_C06-CD160`（CD69+ ITGAE+ NK-marker+ SLC4A10+ IEL）均为组织驻留；本簇为血侧游走型，`-CD69/-ITGAE` 类驻留程序[r2]。
- **vs [[cd8_t_tem_ifng]]**: the tumor effector is `hi:IFNG`/`+CD69`/`+HLA-DRA` with AP-1 regulon activity; this Temra is `CX3CR1+`, `KLRG1+` and blood-resident with `lo:CCR7/SELL/TCF7`[r1].
- **vs [[cd8_t_tm_gpr183]]**: `GPR183`+ memory CD8+ cells retain `CCR7`/memory features and a different recruitment route; both are blood partners of CD8-Tem-IFNG but are distinct clusters[r1].
- **vs [[cd8_nk_like_tyrobp]]**: the NK-like subset is `TYROBP`+/NK-receptor-high; Temra uses `CX3CR1/KLRG1/FGFBP2`[r1].
- **vs naive CD8+ T**: Temra can re-express `CD45RA`, so naive gating on `CD45RA` alone is wrong — require `lo:CCR7/SELL/TCF7` plus `+CX3CR1/+GZMB`[r1].

## Annotation Pitfalls

- **`CD45RA+` is ambiguous**: effector cells re-acquire CD45RA; do not call this population naive on CD45RA alone[r1].
- **Blood-resident ≠ tumor-excluded**: assignment is by cluster origin, and the same clone can appear in both compartments; blood abundance therefore underestimates the tumor pool[r1].
- **TCR-sharing is capture-limited**: scTCR-seq recovery caps how many circulating cells can be matched to a tumor clone, so shared-clone counts are lower bounds[r1].
- **Treatment-arm timing is confounded**: nRT and TNT differ by the added FOLFOXIRI cycles and the treatment gap, so arm differences cannot be attributed to radiation alone[r1].
- **Cluster labels are cohort-internal**; the identity id must remain marker-based[r1].
- **「Recently-activated」与「terminally differentiated」并不矛盾**: `[r2]` 以 `PRF1/GZMB/GZMH` + 最高 migr 将本簇描述为近期活化的效应细胞，而 `[r1]`/`[r2]` 均以 `S1PR1/S1PR5` 及 `-CCR7/-SELL/-TCF7` 支持其终末分化；两个描述分别锚定**激活史**与**分化阶段**，引用须注明是哪一轴[r2]。
- **`44.35%` 与 `5.65%` 不是「TEMRA 来自肿瘤」的因果证据**: 这两个比例是扩增 clonotype 的连接占比，经 TEM 中转的共享克隆；`STARTRAC` 全部为**相关性**推断，作者自陈非直接 lineage tracing，且未做抗原特异性验证[r2]。
- **互斥性是克隆层面的，不是表型层面的**: 「TEM→TEMRA 与 TEM→TEX 互斥」指**共享克隆型集合不重叠**；不能据此断言单个细胞不可在同一时点共表达两侧 marker，亦不能反推不可逆的单一命运[r2]。
- **STARTRAC-migr 依赖克隆被采样**: migr 由跨解剖位置的克隆共享计算，低采样深度会系统性低估；同时小克隆被排除的阈值设置会改变排名，跨队列比 migr 值须回溯到阈值[r2]。
- **全长板式与非 UMI 定量**: `[r2]` 为 plate-based 全长 scRNA-seq（非 10x UMI 计数），`CD45RA` 异构体（`PTPRC`）层面信息在该平台仍有 3′ 截断问题；判 naive/TEMRA 须以 `CCR7/SELL/TCF7` 组合而非单一 CD45RA（见 [[cd45_isoforms]]）[r2]。

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] Zhang, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- Child state of [[cd8_t_cell]]; blood-side TCR-sharing partner of [[cd8_t_tem_ifng]].
- Sibling blood partners: [[cd8_t_tm_gpr183]], [[cd8_nk_like_tyrobp]].
- Cohort frame: [[larc_total_neoadjuvant_therapy_gao2025]]（`[r1]`）、[[crc_t_cell_lineage_tracking_zhang2018]]（`[r2]`）。
- `[r2]` 侧关联页：[[startrac_lineage_indices]]（migr/tran 口径）、[[cd8_tem_fate_bifurcation_tcr_mutual_exclusivity]]（与 TEX 互斥分叉）、[[cd8_t_cxcl13_exhausted_effector]]（另一终点）、[[cd45_isoforms]]（CD45RA 判读陷阱）。