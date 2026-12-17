---
id: thymic_pre_t_cell_proliferating_post_vdj
type: cell_identity
granularity: cell_state
title: Proliferating Thymic Pre-T Cell (Post-V(D)J Expansion; Tabula Muris T-cell cluster 4)
aliases: [Tabula Muris T-cell cluster 4, cluster 4 proliferating thymic pre-T, Proliferating thymic pre-T cell, Post-V(D)J expansion thymocyte]
cl_id: CL:0000893
parent: t_cell
confused_with: [thymic_double_positive_rag_dntt_t_cell, thymic_cd5_high_positive_selection_t_cell]
core_signature:
  rna:
    pos: [Mki67, Top2a, Stmn1, Dntt, Cd3e]
    neg: [Cd5]
---

# Proliferating Thymic Pre-T Cell (Post-V(D)J Expansion)

> 胸腺内处于 **V(D)J 重排完成后增殖爆发期**的 pre-T 细胞；Tabula Muris 集体 T 细胞分析（FACS）5 簇中的 **cluster 4**，判别轴是 cell-cycle program 而非 lineage 重新定义[r1]。

## Contexts

### Mus musculus · Thymus (normal, 10–15 weeks; perfused)
- **RNA** (`Smart-seq2` FACS, plate-based full-length): `prog:`[[cell_cycle_program]] —— 增殖程序为该簇与其他 FACS T 簇的区分轴（`Mki67`/`Top2a`/`Stmn1` 类 S–G2/M 表达）[r1]；仍落在 T 细胞门控内：+Cd3e[r1], -Ms4a1[r1], -Ptprc-neg（leukocyte 阳性）[r1]
- **RNA** (`10x 3'` droplet, 3′ counting): 同一组织的互补平台，覆盖广度；TC 分析主体基于 plate-based FACS 数据[r1]
- **组织定位**: 胸腺（thymus）；集群级（cluster-level）注释，非 per-cell 注释[r1]
- **注意**: Tabula Muris 未逐一列出 cluster 4 的完整 marker 表，本页只记录其**细胞周期程序**判别轴与在 5 簇轴上的相对位置，其余项一律留白待补

## Distinguishing

- **vs [[thymic_double_positive_rag_dntt_t_cell]]（cluster 0）**: cluster 0 以 `Rag1`/`Rag2`/`Dntt`(TdT) 高分与 `Cd4`+`Cd8a`+ 双阳为特征，读作**尚在 V(D)J 重排的未定向 double-positive**；cluster 4 位于其**下游**（重排后扩张），判别轴从 recombination machinery 转为 cell-cycle 程序[r1]。
- **vs [[thymic_cd5_high_positive_selection_t_cell]]（cluster 3）**: cluster 3 以 `Cd5` 高为特征、一致于 positive selection；cluster 4 为**选择之前**的扩张池，`Cd5` 尚非其定义性读数（不能仅凭 `Cd5` 划分 proliferating 与 selecting 状态）[r1]。
- **vs 全身其他 cycling 簇**: `prog:`[[cell_cycle_program]] 是**正交状态轴**，增殖簇会跨谱系混合；本簇谱系归属由 `Cd3e` 等 T 门控而非增殖程序本身决定[r1]。

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **轴位置（5 簇集体 T 细胞分析）**: cluster 0（Rag1/Rag2/Dntt+ DP） → **cluster 4（增殖 pre-T）** → cluster 3（Cd5-high，positive-selection-like） → clusters 1/2（成熟 / 活化）[r1]。
- **granularity 语义**: 本页为 **cell_state**（增殖状态）而非独立 `cell_type`；`parent: t_cell` 仅作谱系锚定，`cl_id: CL:0000893` 只作本体层级借用，**不表示**与既有 thymocyte 术语分子等价。
- **命名铁律**: 任何引用必须写全 `Tabula Muris T-cell cluster 4`；不得与 cluster 0 或 cluster 3 混称。
- **方法学 caveat**: 集群级注释 → 单细胞层面的边界不可知；<30 cell 的亚状态在本文设计下不可见；FACS 与 droplet 的 genes/cell 差异（多器官约 2×）属平台×器官混杂、不得读作生物学差异[r1]。