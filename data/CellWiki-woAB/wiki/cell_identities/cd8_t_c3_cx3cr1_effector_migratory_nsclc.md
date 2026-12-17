---
id: cd8_t_c3_cx3cr1_effector_migratory_nsclc
type: cell_identity
granularity: cell_state
title: CD8-C3-CX3CR1 Effector / Effector-Memory T Cell — CX3CR1-hi PRF1/GZMA/GZMB-hi PDCD1/CTLA4/HAVCR2-lo (blood/adjacent-normal enriched; highest clonal fraction, inter-tissue clonal sharing)
aliases:
- CD8-C3-CX3CR1
- CD8-C3
- C3-CX3CR1
- CD8_C03-CX3CR1
- CX3CR1+ effector CD8 T
- migratory effector CD8
cl_id: CL:0000908
parent: cd8_t_emra_cx3cr1_blood_restricted
confused_with:
- cd8_t_temra_cx3cr1
- cd8_t_emra_cx3cr1_blood_restricted
- cd8_t_exhausted_layn
- nk_cell
core_signature:
  rna:
    pos:
    - CX3CR1
    - PRF1
    - GZMA
    - GZMB
    - CD8A
    lo:
    - PDCD1
    - CTLA4
    - HAVCR2
    neg:
    - CD4
---

# CD8-C3-CX3CR1 Effector / Effector-Memory T Cell (NSCLC, Guo 2018)

> NSCLC 治疗初治队列中**血/癌旁富集**的细胞毒性效应/效应记忆 CD8⁺ 状态：`CX3CR1`-high 且 `PRF1/GZMA/GZMB`-high，但抑制性受体 `PDCD1/CTLA4/HAVCR2`-low。它是 CD8 耗竭分支的**起始节点**之一（与 C1 naive 共同位于耗竭轨迹的一端），也是**克隆扩增比例最高、跨组织克隆共享最强**的 CD8 簇 —— 指向**外周补充**而非纯局部扩增。

## Contexts

### Homo sapiens · Lung (NSCLC / treatment-naive; tumor, adjacent normal, peripheral blood)
- **RNA** (`plate-based full-length scRNA-seq`, 12,346 T cells / 14 treatment-naive patients — 11 LUAD, 3 SqCC; tumor / adjacent normal lung / peripheral blood): +CX3CR1[r1], +PRF1[r1], +GZMA[r1], +GZMB[r1], -CD4[r1]
- **Cluster label**: `CD8-C3-CX3CR1`（CD8 区室 7 簇之一，densityClust 聚类；原标签收入 `aliases`）[r1]
- **组织分布**: **外周血与癌旁正常肺富集**（observed/expected 比 R_O/E > 1），肿瘤内占比相对低 → 判为**游走性/效应记忆**（migratory effector/EM）[r1]
- **耗竭极性**: 细胞毒程序高而**抑制性受体低**（`PDCD1`、`CTLA4`、`HAVCR2` low）—— 与 [[cd8_t_c6_layn_exhausted_terminal_nsclc]] 的 `PDCD1/CTLA4/HAVCR2/LAG3/TIGIT`-high 相反极[r1]
- **轨迹位置**: 在 Monocle v2 分支轨迹上与本簇同侧的是 [[t_cd8_naive_lef1]]（naive），对侧端点为 [[cd8_t_c6_layn_exhausted_terminal_nsclc]]（耗竭 terminus）；C2/C4/C5 居中（见 [[monocle2_branched_exhaustion_trajectory_nsclc]]）[r1]
- **克隆学**: 该簇是 **CD8 区室中克隆扩增细胞占比最高**的簇，且**跨组织（血↔肿瘤/癌旁）克隆共享最强** —— 与 [[cd4_t_c3_gnly_cytotoxic_effector_nsclc]] 构成一对（见 [[nsclc_clonal_sharing_migratory_effector_axis_cx3cr1_gnly]]）[r1]
- **TCR 状态迁移证据**: **9%（158/1,669）的 CD8 克隆跨越 ≥2 个簇** —— 克隆跨簇共享是状态转换的间接证据（见 [[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]）[r1]
- **通路程序**: `leukocyte transendothelial migration` KEGG 通路基因在该簇富集，与"游走/跨内皮迁移"状态一致[r1]
- **蛋白层验证**: FACS 显示 **CX3CR1⁺ CD8⁺ 在外周血显著高于肿瘤**（P = 0.019）—— 与本簇的血富集一致[r1]
- **与 CD8-C2-CD28 的关系**: C2 与本簇存在显著 TCR 共享（P < 2.2e-16），C2 为介于 naive 与 C3 之间的中间态[r1]

### Homo sapiens · Lung (NSCLC / tumor-infiltrated subset of the same cohort)
- **RNA** (`full-length scRNA-seq`): 肿瘤内仍可检出但占比低；肿瘤内的 C3 细胞携带 `PRF1/GZMA/GZMB` 细胞毒程序且不进入 `PDCD1`-high 耗竭程序[r1]
- **解读（作者口径）**: 肿瘤内效应性 CD8 的补充更依赖**外周来源的克隆**（跨组织共享），而不是纯肿瘤内局部扩增；耗竭轨迹的另一支（C4/C5/C6）才是肿瘤内主导[r1]

## Distinguishing

- **vs [[cd8_t_temra_cx3cr1]] / [[cd8_t_emra_cx3cr1_blood_restricted]]**: 三者共享 `CX3CR1`-high 细胞毒效应记忆语义（同一 CL 编号 CL:0000908），但本页是 **NSCLC 队列的 C3 簇**：以 `PRF1/GZMA/GZMB`-high + `PDCD1/CTLA4/HAVCR2`-low 定义，并额外携带**跨组织克隆共享**与 `leukocyte transendothelial migration` 程序；既有页面的 `CD45RA`(PTPRC 异构体) / `KLRG1` / `FGFBP2` / STARTRAC-migr 口径在本队列**未报告** —— 不得把 `CD45RA` 或 `KLRG1` 当作本簇门控[r1]。
- **vs [[cd8_t_c6_layn_exhausted_terminal_nsclc]]**: 同一队列的另一极。C6 为 `LAYN+ ITGAE-hi PDCD1/CTLA4/HAVCR2/LAG3/TIGIT`-high 且**近乎肿瘤限制**（terminus of exhaustion trajectory）；本簇为细胞毒高、抑制性受体低、血/癌旁富集[r1]。
- **vs [[cd8_t_c4_gzmk_pre_exhausted_trm_like]] / [[cd8_t_c5_znf683_pre_exhausted_trm_like]]**: 两个「pre-exhausted Trm-like」状态分别为 `ITGAE-lo PDCD1-hi` 与 `ITGAE-hi PDCD1-lo`，耗竭评分**介于 C1/C3 与 C6 之间**；本簇的耗竭评分最低一档（与 C1 同侧）[r1]。
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]**: C7 为 `SLC4A10+` 的 MAIT-like 群体，带**独立 TCR 谱系**并被**排除于耗竭轨迹**之外；本簇是常规 αβ CD8、参与轨迹[r1]。
- **vs [[nk_cell]]**: 同为 `CX3CR1+ PRF1+ GZMB+` 细胞毒；NK 为 `-CD3D/-CD3E/-TRAC`，本簇为分选的 CD3⁺CD8⁺ T 细胞且携带重建的 αβ TCR[r1]。

## Annotation Pitfalls

- **`CX3CR1` 单基因不可作门控**：受体为低拷贝转录本，血/组织皆可能 dropout；须与 `PRF1/GZMA/GZMB` + `lo:PDCD1/CTLA4/HAVCR2` 联合判定[r1]
- **血富集 ≠ 肿瘤缺失**：本簇在肿瘤内亦可检出，只是占比低；跨组织克隆共享说明同一克隆可在两处出现 —— 不能用血液占比推定肿瘤内不存在[r1]
- **FACS 的 P = 0.019 是蛋白层、队列级的比较**：`CX3CR1` 转录本与 CX3CR1 蛋白、以及 scRNA 簇占比与 FACS 比例不是同一口径，二者只能作方向性互证[r1]
- **克隆共享为相关性**：跨组织克隆共享由重建的 αβ TCR（identical paired α/β）定义，**不是**谱系追踪或迁移的实时证据；共享也可能来自相同的初始命运而非同一克隆的往返（见 [[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]）[r1]
- **谱系/扩增指标受 TCR 回收率限制**：仅 **8,038/12,346** 细胞获得重建 αβ TCR（5,015 unique TCRs，3,023 expanded，clone size 2–75）→ 克隆学结论仅在该子集内成立[r1]
- **「游走」来自 KEGG 通路富集与组织占比**：`leukocyte transendothelial migration` 是转录本层富集，非跨内皮迁移的直接测量[r1]
- **不同平台不可直接比**：本队列为 plate-based 全长（约 1.04M read pairs/细胞），与 10x 3′ UMI 数据的阴性/阳性判定不完全等价 —— 与 [[cd8_t_temra_cx3cr1]] 的 `-PDCD1/-HAVCR2` 口径方向一致但灵敏度不同[r1]
- **簇名不可跨队列搬运**：`CD8-C3-CX3CR1` 是本队列内部标签，跨队列请以 marker panel 比对[r1]

## References

- [r1] Guo, X., Zhang, Y., Zheng, L., Zheng, C., Song, J., Zhang, Q., ... & Zhang, Z. (2018). Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing. Nature Medicine, 24(7), 978-985. 10.1038/s41591-018-0045-3 | year: 2018 | if: 58.7 | weight: 54.7

## Notes

- 父页：[[cd8_t_emra_cx3cr1_blood_restricted]]（同 CL 编号的跨队列母状态）；本页是 **NSCLC 队列口径下的 C3 簇**，与之合并于 marker 面板而非簇名。
- 队列语境：[[guo2018_nsclc_t_cell_scrnaseq_atlas]]；克隆学方法：[[paired_tcr_clonotype_sharing_inter_tissue_nsclc]]；轨迹：[[monocle2_branched_exhaustion_trajectory_nsclc]]。
- 关联特征页：[[nsclc_clonal_sharing_migratory_effector_axis_cx3cr1_gnly]]（与 [[cd4_t_c3_gnly_cytotoxic_effector_nsclc]] 共享外周补充轴）。
- 同队列 CD8 兄弟状态：[[cd8_t_c4_gzmk_pre_exhausted_trm_like]]、[[cd8_t_c5_znf683_pre_exhausted_trm_like]]、[[cd8_t_c6_layn_exhausted_terminal_nsclc]]、[[mait_cell_trav1_2_slc4a10_gzmk]]、[[t_cd8_naive_lef1]]。