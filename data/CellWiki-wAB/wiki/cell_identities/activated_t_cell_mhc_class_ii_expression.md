---
id: activated_t_cell_mhc_class_ii_expression
type: cell_identity
granularity: cell_state
title: Activated Non-Thymic T Cell Expressing MHC Class II (H2-Aa+ H2-Ab1+ IL2RA/b-high; Tabula Muris T-cell cluster 2)
aliases: [Tabula Muris T-cell cluster 2, cluster 2 activated T cell, MHC-II+ activated mouse T cell, H2-Aa+ H2-Ab1+ T cell]
cl_id: CL:0000899
parent: t_cell
confused_with: [mature_splenic_t_cell_resting, thymic_cd5_high_positive_selection_t_cell, professional_antigen_presenting_cell]
core_signature:
  rna:
    pos: [Il2ra, Il2rb, H2-Aa, H2-Ab1, Cd3e]
    neg: [Rag1, Dntt]
---

# Activated Non-Thymic T Cell Expressing MHC Class II

> Tabula Muris 集体 T 细胞分析（FACS）5 簇中的 **cluster 2**：以**非胸腺来源为主**的活化 T 细胞，兼具 **高亲和力 IL-2 受体（Il2ra、Il2rb）** 与 **MHC class II（H2-Aa、H2-Ab1）** 表达[r1]。

## Contexts

### Mus musculus · Multi-organ (normal, 10–15 weeks; **perfused** organs)
- **RNA** (`Smart-seq2` FACS, plate-based full-length): +Il2ra[r1], +Il2rb[r1], +H2-Aa[r1], +H2-Ab1[r1], +Cd3e[r1]；亦有少量胸腺来源细胞落入该簇（作者记为「mostly non-thymic」）[r1]
- **组织定位**: 多器官取样、**器官在解离前已灌注** → 该群读作**组织原位/组织邻近的活化 T 细胞**，而非血流携带污染[r1]
- **跨模态**: 本簇 MHC-II 信号来自 plate-based 全长数据（FACS 通道），**非**仅 droplet 单一通道[r1]

## Distinguishing

- **vs [[mature_splenic_t_cell_resting]]（cluster 1）**: cluster 1 为成熟、主要源自脾的**非活化** T 细胞（无 Il2ra/Il2rb 高、无 MHC-II）；cluster 2 的判别轴正是活化 + MHC-II[r1]。
- **vs [[thymic_cd5_high_positive_selection_t_cell]]（cluster 3）**: cluster 3 属胸腺、Cd5 高；cluster 2 多数非胸腺、以活化程序定义[r1]。
- **vs 专职抗原呈递细胞（APC）**: `H2-Aa`/`H2-Ab1` 在小鼠此前被认为**限于专业 APC**；本簇说明成年小鼠 T 细胞亦可表达 MHC-II，因此 **`H2-Aa+` 不足以判定 APC 身份**，须以 `Cd3e`/`Cd3d` 等 T 门控先定谱系[r1]。
- **机制 caution**: 存在 **ambient / APC–T 双联体（doublet）** 的替代解释；本文的组织为灌注后、plate-based 数据，作者将其作为发现报告，但下游引用应保留该 caveat（详见 [[mhc_class_ii_expression_activated_mouse_t_cell]]）。

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **头号发现**: 「成年小鼠 T 细胞表达 MHC class II」为 Tabula Muris 2018 的四项显式新生物学之一（人 T 细胞已有记载，小鼠此前认为缺失）[r1]。
- **轴位置**: cluster 0（重排中 DP） → cluster 4（增殖 pre-T） → cluster 3（Cd5-high） → **cluster 2（活化 + MHC-II）** / cluster 1（成熟静息）[r1]。
- **granularity 语义**: `cell_state`（活化状态）；`parent: t_cell`；`cl_id: CL:0000899`（activated T cell）作本体层级借用。
- **命名铁律**: 引用须写全 `Tabula Muris T-cell cluster 2`；不得把 MHC-II 表达写成泛 T 细胞属性。
- **方法学 caveat**: 集群级注释；灌注去除了循环血源性谱系，故循环 T 状态在本文中代表性不足；FACS/droplet genes-per-cell 的平台×器官差异不得读作生物学差异[r1]。