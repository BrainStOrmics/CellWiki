---
id: kupffer_timd4_marco_selective_fibrotic_loss
type: feature
feature_kind: program
title: Selective Loss of TIMD4− MARCO+ Kupffer Cells (KC(2)) in Human Cirrhosis
aliases: [KC(2) fibrotic attrition, TIMD4-negative Kupffer cell loss, MARCO+ KC depletion in cirrhosis, Kupffer cell subset-selective fibrosis loss]
modalities: [rna]
key_cells: [kupffer_cell_cd163_vsig4, kupffer_cell_timd4_marco_fibrosis_loss, samphi_scar_associated_macrophage_trem2_cd9]
---

# Selective Loss of TIMD4− MARCO+ Kupffer Cells (KC(2)) in Human Cirrhosis

> 肝硬化中肝巨噬细胞区室的**分区选择性丢失**：`TIMD4`⁺ 的稳态 Kupffer cell 数目在健康与肝硬化肝之间**相等**，而 **`MARCO`⁺ `TIMD4`⁻ 的 KC(2)** 在纤维化中被**选择性耗竭**——把「KC 整体丢失」这一笼统说法拆成「稳态保留」与「纤维化相关耗竭」两条轴[r1]。

## Composition / Mapping

- **两分 KC 区室**（Ramachandran 2019 簇 MP(6)/MP(7)）[r1]：

| 亚群 | 原簇 | 门控 | 肝硬化中的变化 |
|---|---|---|---|
| **KC(1)** | MP(6) | `CD163`⁺ `MARCO`⁺ **`TIMD4`⁺** | **数目与健康肝相等（保留）** [r1] |
| **KC(2)** | MP(7) | `CD163`⁺ `MARCO`⁺ **`TIMD4`⁻** | **选择性丢失/耗竭** [r1] |

- **KC 特征签名为 TFM metagene C**；KC 在组织拓扑上与 [[samphi_scar_associated_macrophage_trem2_cd9]]（SAMΦ，metagene A/B）**分布明显不同**——SAMΦ 限于胶原阳性间隔，KC 不在该间隔[r1]。
- **与轨迹推断的一致性**：PBMC/TMo → SAMΦ 轨迹中**无 KC→SAMΦ、也无 SAMΦ→KC**；且 TMo 进入 SAMΦ 的转变概率高于 KC → 肝硬化中扩张的 SAMΦ 是**单核细胞来源**，并非 KC 的去分化产物。因此「KC 丢失」与「SAMΦ 扩张」是两个**独立**变化，不可互为因果叙写[r1]。
- **与既有 KC 页的挂接**：本页是 [[kupffer_cell_cd163_vsig4]]（CD163⁺ VSIG4⁺ 的泛 KC 身份页）在 **TIMD4/MARCO 轴**上的细化；具体亚状态页为 [[kupffer_cell_timd4_marco_fibrosis_loss]]（KC(2) 侧）与 [[samphi_scar_associated_macrophage_trem2_cd9]]（对照：肝硬化中扩张的另一群）[r1]。
- **NAFLD/NASH 侧的旁证**：全肝微阵列去卷积显示 **SAMΦ 在 NASH 中扩张**，随 **NAS 与纤维化评分**升高（两个独立 NAFLD 队列，且与其他人人口学变量无关）[r1]——提供「纤维化相关巨噬细胞重塑」广度上的支持，但**该 NAFLD 臂不含 KC(2) 亚群级分层**（芯片不能区分 KC(1)/KC(2)）。

## Cross-modal Behavior

- **RNA（`10x 3' scRNA`，唯一证据层）**：`TIMD4` 与 `MARCO` 的**簇水平共表达结构**把 KC 拆为 KC(1)/KC(2)；「相等 vs 丢失」是**每肝细胞数 / 簇比例**的组间比较（健康 n=5，肝硬化 n=5）[r1]。
- **无蛋白层验证**：本文**未**给出 TIMD4 或 MARCO 的蛋白/免疫染色定量来独立确认 KC(1) 与 KC(2) 的差异丢失；该结论目前**只有 scRNA 层**（及 metagene C 的签名归属）[r1]。
- **血流/定位轴**：因 KC 与 SAMΦ 拓扑分离（smFISH/IF 层面 SAMΦ 限于胶原间隔），KC(2) 的丢失不能从「SAMΦ 挤占间隔」直接推出；需考虑**实质区微环境改变**（其他可能的替代轴见下）[r1]。
- **跨物种**：小鼠 CCl4 纤维化臂的 MP 通过 CCA 与人类 MP 聚类对齐（[[sc_aggregation_cross_species_human_mouse_liver]]），但该对齐的**验证目标是 `mSAMΦ`（mMP(2)）的存在与守恒**，**不是** KC(2) 的差异丢失；KC 侧无对应跨物种定量[r1]。
- **与其他肝 context 的关系**：非患病肝的巨噬细胞区室见 [[aizarani2019_human_liver_atlas]]（该图谱无纤维化臂）；本页提供「非患病 → 肝硬化」这一段的巨噬细胞变化。

## Specificity & Pitfalls

- **「KC 丢失」≠「所有 KC 丢失」**：最常见的误引。本文的结论是 **`TIMD4`⁺ KC 数目在健康与肝硬化肝相等**，被耗竭的是 **`MARCO`⁺ `TIMD4`⁻ 的 KC(2)**[r1]。写作时必须带亚群限定；不得写成「肝硬化中 Kupffer cell 大量减少」。
- **样本量小（每臂 n=5 肝）**：组间「相等/不等」的判据是每肝细胞数比较，**未做协变量校正**（病因混杂：病毒性、酒精性等混合）；「相等」可能受检出力限制，不等于严格的等价检验结论[r1]。
- **`TIMD4` 的两种互相竞争的解读必须并存**：
  - 读法 A（本文的表述方向）：`TIMD4`⁺ KC(1) 是**被保留**的稳态亚群，`TIMD4`⁻ KC(2) 是**对纤维化易损**的亚群。
  - 读法 B（发育/示踪文献的常见预期，非本文数据）：`TIMD4` 常被用于标记**胚胎来源、自我维持的常驻**巨噬细胞，`TIMD4`⁻ 常对应**单核细胞再补充**而来的细胞。
  本文未做谱系示踪或 fate mapping，**无法区分**「KC(2) 是先天存在但在纤维化中死亡」与「KC(2) 是纤维化中单核细胞新补充来的、但该补充在肝硬化肝中未完成」。两种读法在本页**并行保留**；在给出示踪数据前，不得把 KC(2) 的丢失写成「常驻巨噬细胞丢失」也不得写成「补充失败」。
- **`MARCO` 不是 KC 亚群专一标记**：`MARCO` 在 KC(1) 与 KC(2) **同为阳性**，不能用于区分二者；区分**只能靠 `TIMD4`**（KC(1)⁺ / KC(2)⁻）[r1]。把 `MARCO`⁺ 当作 KC(2) 门控会同时纳入 KC(1)。
- **`CD163` 亦非判别**：KC(1)、KC(2) 与 SAMΦ **均为 `CD163`⁺**（SAMΦ 的「混合表型」即 TMo + KC 特征合并）——`CD163`⁺ 不能用来把 SAMΦ 从 KC 里排除[r1]。区分 SAMΦ vs KC 需 `TREM2`/`CD9`（SAMΦ⁺）+ `TIMD4`（SAMΦ⁻、KC(1)⁺）+ 组织拓扑。
- **去卷积 ≠ 亚群分辨**：NAFLD 侧的 SAMΦ 扩张由**全肝微阵列去卷积**得出，**不能**反推 KC(2) 在同队列中是否也丢失；不要把 SAMΦ 的 NASH 证据写成 KC(2) 的 NASH 证据[r1]。
- **不要与肿瘤 TAM 页混用**：本文的纤维化相关巨噬细胞变化属**非肿瘤**语境；`SPP1`⁺/`TREM2`⁺ TAM 页（如 [[macro_spp1_trem2_suppressive_tnbc]]、[[spp1_macrophage]]）的标记重叠**不表示**同一细胞身份或同一机制。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **页面定位**：本页是 **program/亚群选择性丢失轴**页（非单基因 marker 页）；细胞身份的唯一真相源在 [[kupffer_cell_cd163_vsig4]] 与 [[kupffer_cell_timd4_marco_fibrosis_loss]]。
- **对照群**：[[samphi_scar_associated_macrophage_trem2_cd9]]（肝硬化中扩张，单核细胞来源，`TIMD4`⁻）。
- **生态位页**：[[fibrotic_niche_three_cell_scar_core]]（KC 不在该生态位内）。
- **上下文 / 方法**：[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]、[[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]。
- **待补**：KC(2) 丢失的**蛋白层确认**（TIMD4/MARCO 双染定量）与谱系示踪，用于在上述读法 A/B 之间裁决。
- **冲突状态**：本页涉及的「TIMD4 读法 A vs B」为**解读层张力**而非既有页面间的 marker 极性冲突（既有 `kupffer_cell_cd163_vsig4` 未记录 TIMD4/MARCO 分层，故无对立陈述），已在正文**双保留**处理，未在 `contradictions.md` 登记新条目。