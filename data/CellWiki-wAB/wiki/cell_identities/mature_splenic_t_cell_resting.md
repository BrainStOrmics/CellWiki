---
id: mature_splenic_t_cell_resting
type: cell_identity
granularity: cell_state
title: Mature Splenic T Cell (Resting/Non-Activated; Tabula Muris T-cell cluster 1)
aliases: [Tabula Muris T-cell cluster 1, cluster 1 mature splenic T cell, resting mature T cell, naive/mature homeostatic T cell]
cl_id: CL:0000898
parent: t_cell
confused_with: [activated_t_cell_mhc_class_ii_expression, thymic_cd5_high_positive_selection_t_cell]
core_signature:
  rna:
    pos: [Cd3e, Cd4, Cd8a]
    neg: [Il2ra, Il2rb, H2-Aa, H2-Ab1, Rag1]
---

# Mature Splenic T Cell (Resting / Non-Activated)

> Tabula Muris 集体 T 细胞分析（FACS）5 簇中的 **cluster 1**：成熟、**主要源自脾**的 T 细胞，以单阳性（Cd4+ 或 Cd8a+）为主，且**非活化**；在 5 簇 T 轴上充当稳态/成熟锚点[r1]。

## Contexts

### Mus musculus · Spleen (normal, 10–15 weeks; perfused)
- **RNA** (`Smart-seq2` FACS, plate-based full-length): +Cd3e[r1], +Cd4[r1] 或 +Cd8a[r1]（clusters 1–3 以单阳性 Cd4+ / Cd8a+ 为主）[r1]；`-Il2ra`、`-H2-Aa`（与 cluster 2 的对照轴）[r1]
- **组织定位**: 以**脾**为主的成熟 T 细胞；跨器官 T 分析中的稳态主体[r1]
- **与 cluster 2 的对照**: 本簇为「静息/未活化」参照，cluster 2 为「活化 + MHC-II」；两簇构成活化轴的两极，**不是**同一群体的两次采样[r1]

## Distinguishing

- **vs [[activated_t_cell_mhc_class_ii_expression]]（cluster 2）**: cluster 2 高表达 `Il2ra`/`Il2rb`（高亲和力 IL-2 受体）与 MHC-II（`H2-Aa`/`H2-Ab1`）；cluster 1 无此活化-MHC-II 程序[r1]。
- **vs [[thymic_cd5_high_positive_selection_t_cell]]（cluster 3）**: cluster 3 属胸腺、`Cd5` 高（选择中）；cluster 1 为胸腺外、成熟、以稳态程序为锚[r1]。
- **vs [[thymic_pre_t_cell_proliferating_post_vdj]]（cluster 4）**: cluster 4 为增殖状态（cell-cycle program 为判别轴）；cluster 1 无增殖程序[r1]。
- **caution（naive vs memory 未分辨）**: Tabula Muris 的 5 簇 T 轴只到「成熟 / 非活化」层级，**未**把 naive 与 memory 分簇；不要把 cluster 1 直接写成「naive T 细胞」——本文的粒度不支持这一区分（该轴见 [[cd4_t_cell]]/[[cd8_t_cell]] 的 naive-memory 下游页）[r1]。

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **轴位置（5 簇）**: cluster 0（重排中 DP） → cluster 4（增殖 pre-T） → cluster 3（Cd5-high） → **cluster 1（成熟静息）** / cluster 2（活化 MHC-II+）[r1]。
- **granularity 语义**: `cell_state` —— 沿**活化轴**定义的稳态读数；`parent: t_cell` 为谱系锚定；`cl_id: CL:0000898`（mature T cell）作本体层级借用。
- **命名铁律**: 引用须写全 `Tabula Muris T-cell cluster 1`；不得与其他 T 簇混称。
- **方法学 caveat**: 集群级注释 → 无 per-cell 判别；灌注设计使循环血源性成熟 T 代表性不足（组织原位/驻留 T 相对富集）；脾与肾的 cell-type 比例在两平台间一致性 r = 0.99，无需 marker 预分选[r1]。