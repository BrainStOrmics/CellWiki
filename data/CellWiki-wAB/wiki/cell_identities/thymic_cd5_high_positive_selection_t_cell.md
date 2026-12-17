---
id: thymic_cd5_high_positive_selection_t_cell
type: cell_identity
granularity: cell_state
title: Cd5-high Thymic T Cell — Positive-Selection-Like State (Tabula Muris T-cell cluster 3)
aliases: [Tabula Muris T-cell cluster 3, cluster 3 Cd5-high thymic T, Cd5hi thymocyte, positive-selection-like thymic T cell]
cl_id: CL:0000809
parent: t_cell
confused_with: [thymic_pre_t_cell_proliferating_post_vdj, mature_splenic_t_cell_resting]
core_signature:
  rna:
    pos: [Cd5, Cd3e, Cd4, Cd8a]
    neg: [Rag1, Dntt]
---

# Cd5-high Thymic T Cell — Positive-Selection-Like State

> Tabula Muris 集体 T 细胞分析（FACS）5 簇中的 **cluster 3**：以 **Cd5 高表达**定义、被作者判读为「一致于 positive selection」的胸腺 T 状态；以**单阳性（Cd4+ 或 Cd8a+）**成熟分化中胸腺细胞为主[r1]。

## Contexts

### Mus musculus · Thymus (normal, 10–15 weeks; perfused)
- **RNA** (`Smart-seq2` FACS, plate-based full-length): hi:Cd5[r1], +Cd3e[r1], +Cd4[r1] 或 +Cd8a[r1]（cluster 1–3 以单阳性 Cd4+ / Cd8a+ 为主）[r1]
- **组织定位**: 胸腺；集群级注释[r1]
- **生物学读法**: 作者以 `Cd5` 高表达与 TCR 信号强度偶联，判为**与阳性选择一致的**分化状态（非终末成熟）[r1]

## Distinguishing

- **vs [[thymic_pre_t_cell_proliferating_post_vdj]]（cluster 4）**: cluster 4 为选择前的增殖扩张池，判别轴是 cell-cycle program；cluster 3 已在选择轴上，判别轴是 `Cd5` 剂量[r1]。
- **vs [[mature_splenic_t_cell_resting]]（cluster 1）/ [[activated_t_cell_mhc_class_ii_expression]]（cluster 2）**: 后两者为**胸腺外**成熟/活化 T；cluster 3 仍属胸腺、以 Cd5 高与正向选择状态为标记[r1]。
- **机制 caution**: `Cd5` 是 **TCR 信号强度的剂量计**（信号越强、Cd5 表达越高），因此 `Cd5`-high 读作「选择中/近选择」而非某个独立谱系；不要把 `Cd5hi` 当作 lineage marker 或功能状态（如活化）的同义语[r1]。
- **vs [[thymic_double_positive_rag_dntt_t_cell]]（cluster 0）**: cluster 0 为 `Cd4`+`Cd8a`+ 双阳 + `Rag1`/`Rag2`/`Dntt` 高（重排进行中）；cluster 3 已多为单阳性、recombination machinery 不再是定义项[r1]。

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **轴位置**: cluster 0（重排中 DP） → cluster 4（增殖 pre-T） → **cluster 3（Cd5-high，positive-selection-like）** → clusters 1/2（成熟 / 活化）[r1]。
- **granularity 语义**: `cell_state` —— 一个沿选择轴定义的状态读数，`parent: t_cell` 为谱系锚定；`cl_id: CL:0000809`（double-positive thymocyte 术语）仅作本体层级借用，**不表示**本状态的分子等价物。
- **命名铁律**: 引用须写全 `Tabula Muris T-cell cluster 3`；不得与其他 T 簇混称。
- **方法学 caveat**: 集群级注释、无 per-cell 判别；单阳性 Cd4/Cd8a 归属在 10x 3′ 短读长下 `Cd4` dropout 高，须以 `Cd8a` 阴性 + 泛 T 门控交叉确认；FACS vs droplet 的 genes/cell 差异属平台混杂[r1]。