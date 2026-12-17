---
id: cd4_t_c3_gnly_cytotoxic_effector_nsclc
type: cell_identity
granularity: cell_state
title: CD4-C3-GNLY Effector/EM Th1-Like Cytotoxic CD4+ T Cell — TBX21-hi PRF1/GZMA/GZMB-hi, exhaustion-low
aliases: [CD4-C3-GNLY, CD4-C3, C3_CD4-GNLY, GNLY+ CD4 effector T cell (NSCLC)]
cl_id: CL:0000624
parent: cd4_t_temra_gnly
confused_with: [cd4_t_cxcl13_th1_tfh_mixed, cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc, cd8_t_c3_cx3cr1_effector_migratory_nsclc, cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal]
core_signature:
  rna:
    pos: [GNLY, PRF1, GZMA, GZMB, TBX21]
    lo: [PDCD1, CTLA4, HAVCR2, TIGIT]
    neg: [FOXP3, CD8A, CD8B]
---

# CD4-C3-GNLY Effector/EM Th1-Like Cytotoxic CD4+ T Cell — TBX21-hi PRF1/GZMA/GZMB-hi, exhaustion-low

> Guo 2018 NSCLC CD4 区室的 **CD4-C3-GNLY**：`TBX21`(T-bet)-high 的 **Th1-like 效应/效应记忆**细胞，细胞毒颗粒基因（`PRF1/GZMA/GZMB/GNLY`）高而**耗竭分子低**；在 **12 个 CD4 簇中克隆扩增最高**，且**血 ↔ 组织（癌旁/肿瘤）TCR 共享最强** —— 与 [[cd8_t_c3_cx3cr1_effector_migratory_nsclc]] 一起构成「**外周可补充的细胞毒/炎症轴**」[r1]。

## Contexts

### Homo sapiens · Lung (NSCLC / treatment-naive; tumor, adjacent normal, peripheral blood)
- **RNA** (`plate-based deep full-length scRNA-seq` + paired αβ TCR, 12,346 T cells / 14 treatment-naive patients — 11 LUAD + 3 SqCC; 16 clusters): +GNLY[r1], +PRF1[r1], +GZMA[r1], +GZMB[r1], +TBX21[r1], lo:PDCD1[r1], lo:CTLA4[r1], lo:HAVCR2[r1], lo:TIGIT[r1], -FOXP3[r1], -CD8A[r1], -CD8B[r1]
- **Cluster label**: `CD4-C3-GNLY` —— 9 个 CD4 簇（含 2 个 Treg 簇）之一；原簇字符串收入 `aliases`，`id` 去前缀[r1]
- **Th1 极化**: **`TBX21`-high** —— 该队列把 C3 定义为 **Th1-like effector/effector-memory**，而非 Tfh、Treg 或 naive[r1]
- **细胞毒程序 + 低耗竭**: `PRF1/GZMA/GZMB/GNLY` 高表达，**耗竭分子（`PDCD1/CTLA4/HAVCR2/TIGIT`）低** —— 与 [[cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc]] 互为 CD4 区的两极[r1]
- **组织偏倚**: **血与癌旁正常肺富集**（observed/expected > 1 的方向，与 C8-FOXP3 血源 Treg 的富集逻辑一致），**肿瘤内相对减少** —— 即「循环/癌旁侧」的效应臂，而非肿瘤驻留臂[r1]
- **克隆性**: **CD4 区室中克隆扩增最高**的簇（超过 CD4 naive、C2-ANXA1、C4-CD69、C5-EOMES、C6-GZMA 与两个 Treg 簇）[r1]
- **跨组织克隆共享**: 该簇的 clonotype 在**血 / 癌旁肺 / 肿瘤**之间共享量最大 —— 直接支持「外周池补充组织效应臂」的读法（见 [[nsclc_clonal_sharing_migratory_effector_axis_cx3cr1_gnly]]）[r1]
- **迁移程序**: 基因程序层面与**白细胞跨内皮迁移（leukocyte transendothelial migration）**通路同向，与 C3-CX3CR1 共享这一特征 → 二者被并列为「迁移型效应状态」[r1]
- **不参与 CD4 耗竭主轴**: CD4 区室的分支轨迹把 C3 置于效应臂末端，而非 [[cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc]]（耗竭/TFH-like）的上游节点[r1]
- **Caveat（队列级）**: `CD8A/CD8B` 阴性是该簇归属的前提；细胞毒转录本在 CD8 群体中丰度极高，存在 ambient 风险（见 Annotation Pitfalls）[r1]

### Homo sapiens · Lung (NSCLC / treatment-naive)
- **跨簇 TCR 关系**: 与本队列肿瘤 Treg（[[cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal|CD4-C9-CTLA4]]）及耗竭 CD4（[[cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc|CD4-C7-CXCL13]]）的克隆共享**有限**；CD4 区室的主要克隆流是「效应/EM ↔ 癌旁–血」而非「效应 → 耗竭」[r1]

## Distinguishing

- **vs [[cd4_t_temra_gnly]]（父页，CRC `CD4_C03-GNLY`）**: 同一 `GNLY+` 细胞毒 CD4 语义、同为「CD4 区室克隆扩增最高」；但本页（NSCLC treatment-naive）额外以 **`TBX21`(T-bet) 高 + `GZMA`** 定义 Th1-like，且**跨组织共享最强**是肿瘤/癌旁/血三部位设计下的读数。父页（CRC）以 `STARTRAC-expa/migr` 与 `NKG7/GNLY/GZMH` 定义；**两页标记面板不重合的部分不可互替**，簇名不可互认[r1]。
- **vs [[cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc]]（C7）**: C7 为 `CXCL13+ BCL6+ IL21+ ICOS-hi` 且**耗竭分子高**、**肿瘤富集**；本页 `CXCL13`-low、耗竭分子低、**血/癌旁富集** —— CD4 区室的两极[r1]。
- **vs [[cd8_t_c3_cx3cr1_effector_migratory_nsclc]]（CD8-C3-CX3CR1）**: 二者共享「迁移程序 + 最高克隆共享 + 血/癌旁富集」的行为特征，是本队列**并行的一对迁移型效应状态**；判别用 `+CD4/-CD8A/-CD8B`（本页）与 `+CD8A/+CD8B/+CX3CR1`（该页）[r1]。
- **vs [[cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal]]（C9）**: Treg 为 `FOXP3+ CTLA4-hi TNFRSF9`，本页 `-FOXP3`、且 `CTLA4` 低[r1]。
- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（HCC `C10_CD4-CXCL13` / TNBC CD4-CXCL13）**: 该页为 `CXCL13+ TIGIT CTLA4 ICOS PDCD1` 混 Th1/Tfh 耗竭状态；本页不以 CXCL13/抑制性受体定义，而是以细胞毒颗粒 + `TBX21` 定义[r1]。
- **vs [[cd4_t_gzma_th1_like_helper]]（HCC `C9_CD4-GZMA`）**: 同属 `GZMA+ TBX21+` Th1-like 辅助 CD4，但该页为 HCC 的 CD4 拟时序主干上游状态且与耗竭 CD4 共享克隆；本页在 NSCLC 中位于**效应/迁移臂**、耗竭低[r1]。

## Annotation Pitfalls

- **细胞毒功能未被功能学验证**: 本队列只有转录组层证据（`PRF1/GZMA/GZMB/GNLY`），**未做杀伤实验** —— 不得写成「具备杀伤功能的 CD4 CTL」；同理见父页 [[cd4_t_temra_gnly]] 的作者自陈 caveat[r1]。
- **`GNLY/PRF1/GZMB` 的 ambient 风险在 CD4 上尤其大**: 同一样本中 CD8 区室的细胞毒转录本丰度极高；判定本簇必须叠加 **`-CD8A/-CD8B`** 与簇级克隆一致性，不能只看颗粒基因[r1]。
- **`CD4` 本身 dropout**: `CD4` 转录本在效应态易丢失；以 `+CD3D/+CD3E` + `-CD8A/-CD8B` 反向门控确认 CD4 身份，不可仅凭 `CD4` 阳性[r1]。
- **「CD4 最高克隆扩增」限于 CD4 簇间比较**: 与 CD8 区室（如 C6-LAYN）比较时不可沿用「最高」的说法[r1]。
- **「血/癌旁富集」是 observed/expected 比例陈述**: R_O/E 建立在 14 例患者的配对取样上；**癌旁肺不是健康肺**（来自肺癌患者的邻近组织，存在场效应/吸烟背景），不得读作「正常肺基线」[r1]。
- **跨组织 TCR 共享是相关性证据**: 血 ↔ 组织克隆共享支持「外周补充」假说，但**不能定向**（无法区分外周补充 vs 肿瘤后回流），也不能替代谱系追踪[r1]。
- **「迁移」是基因程序推断**: 白细胞跨内皮迁移通路来自通路富集（KEGG 类），非运动实验（无 Transwell/活体成像）[r1]。
- **排除了 MAIT 的 CD8 轨迹与本簇无关**: 轨迹推断只在 CD8 区室执行（见 [[monocle2_branched_exhaustion_trajectory_nsclc]]），CD4 侧的分支描述是独立的 r1 读数，不可把 CD8 轨迹的 pseudotime 分量套到本簇[r1]。
- **簇名不可跨队列搬运**: `CD4-C3-GNLY` 是 Guo 2018 内部标签；HCC 有 `C11_CD4-GNLY`、CRC 有 `CD4_C03-GNLY`，三者是**不同队列的独立记录**，须回到标记面板比对（见 [[cd4_t_temra_gnly]]）[r1]。
- **plate-based 全长测序 ≠ 10x UMI**: 检出灵敏度差异大（本队列 ~1.04M read pairs/细胞）；跨平台比较 `GNLY/PRF1` 阳性率须做平台校正[r1]。

## References

- [r1] Guo, X., et al. (2018). Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing. Nature Medicine. 10.1038/s41591-018-0045-3 | year: 2018 | if: 58.7 | weight: 54.7

## Notes

- 队列语境：[[guo2018_nsclc_t_cell_scrnaseq_atlas]]；克隆共享方法学见 [[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]。
- 关联特征页：[[nsclc_clonal_sharing_migratory_effector_axis_cx3cr1_gnly]]（本页与 CD8-C3-CX3CR1 共同构成的「外周补充」轴）。
- CD4 区室伙伴：[[cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc]]（耗竭极）、[[cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal]]（肿瘤 Treg）。
- 与父页 [[cd4_t_temra_gnly]] 为**不同队列、不同队列门控体系**的 `GNLY+` CD4 记录，均保留。