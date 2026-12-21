---
id: cortical_interneuron_sst_velmeshev_asd
type: cell_identity
granularity: cell_type
title: SST+ Cortical Interneuron (ASD snRNA-seq)
aliases: [SST+ interneuron, SST interneuron (ASD atlas), IN-SST, L2/3 SST+ GABAergic neuron]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_interneuron_vip_velmeshev_asd, cortical_interneuron_pvalb_velmeshev_epilepsy, cortical_excitatory_l23_velmeshev_asd]
core_signature:
  rna:
    pos: [SST, GAD1, GAD2, LHX6, RELN]
    neg: [VIP, PVALB, SLC17A7]
---

# SST+ Cortical Interneuron (ASD snRNA-seq)

> 皮层表达 `SST`（somatostatin）的 GABA 能中间神经元；在 Velmeshev 2019 ASD 皮层 snRNA 图谱的 17 类型分类中为**三类中间神经元之一**（`VIP+` / `SST+` / `PVALB+`）。核心门控：`GAD1+ GAD2+ SST+ -VIP -PVALB -SLC17A7`。

## Contexts

### Homo sapiens · Prefrontal + Anterior Cingulate Cortex (ASD / snRNA-seq post-mortem)
- **RNA** (`10x Genomics droplet snRNA-seq`, 104,559 nuclei; 15 ASD without intellectual disability / 16 control; ages 4–22 y): 17 细胞内型分类中的抑制性神经元群之一[r1]
- **SFARI 富集（次要但显著）**：513 个 ASD DEG 中有 75 个（13%）落在 851 基因 SFARI 列表内（P = 1.9 × 10⁻¹⁷）；SFARI 风险基因的**过表达顺序为 L2/3 → L4 → VIP → SST**，即本页在中间神经元中排于 [[cortical_interneuron_vip_velmeshev_asd]] 之后，仍属**显著过富集亚型**[r1]
- **ASD DEG 负担不在神经元前列**：DEG 负担最大的神经元群为 [[cortical_excitatory_l23_velmeshev_asd]]（最大）与 [[cortical_excitatory_l4_velmeshev_asd]]（次之），其后为非神经元的 [[microglia_asd_activated_velmeshev]]；本页不属 top DEG 群[r1]
- **区域特异性（PFC vs ACC）**：PFC 与 ACC 的 DEG 存在差异，且在 **L2/3、L4 与中间神经元**中富集于**神经元分化与迁移**相关程序[r1] —— 即本页的差异表达基因带**脑区轴**，跨区合并会稀释信号
- **不作共病归因**：癫痫共病相关 DEG 的富集位置为 **L5/6 皮质下投射神经元 + PV 中间神经元**，不含本页[r1]（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]、[[cortical_excitatory_l56_cf_velmeshev_epilepsy]]、[[cortical_interneuron_pvalb_velmeshev_epilepsy]]）
- **患者间可复现性**：跨患者**反复受累**的群体是 [[cortical_excitatory_l23_velmeshev_asd]] 与 [[cortical_excitatory_l56_cc_velmeshev_asd]]（皮质–皮质投射神经元）；本页未被列为 recurrently affected[r1]
- **谱系归组（发育推断）**：ASD-vs-control 倍数变化的层次聚类**按发育谱系**聚合细胞类型，提示胚胎期基因调控扰动沿谱系级联为成熟期的细胞类型特异病理[r1]（见 [[asd_developmental_lineage_cascade_model]]）

### Homo sapiens · Prefrontal + Anterior Cingulate Cortex (epilepsy comparator / 共病对照)
- **总体共享度**：ASD 与**散发癫痫**（8 PFC + 7 年龄匹配对照，21,984 nuclei）仅共享 **10%** 的细胞类型特异 DEG[r1]
- **20% 的数值口径**：这一「20%」是在 **L2/3 兴奋性神经元**的 ASD DEG 上给出的（20% of L2/3 neuronal DEGs）[r1]；**本页（SST+）并未被单独给出共享比例** —— 不得把 20% 当成本页的共享度引用
- **方向**：ASD-only DEG 富集于化学突触传递、轴突导向、脑发育；共病归因信号集中于 L5/6-CF 与 PV 群[r1] —— 支持「ASD 分子改变以**原发性发病机制**为主、非癫痫活动次生效应」的总体结论

## Distinguishing

- **vs [[cortical_interneuron_vip_velmeshev_asd]]**：`+VIP`（Vasoactive intestinal peptide）为本页的**排除门控**；两群同为 17 类型分类中的抑制性神经元，但 SFARI 过富集顺位上 VIP 略先于 SST[r1]。除 `SST`/`VIP` 外，二者在本文中未给出独立的差异表达 marker 面板。
- **vs [[cortical_interneuron_pvalb_velmeshev_epilepsy]]**：`+PVALB` 为排除门控。**关键差异不在 marker 极性而在共病归因**：PV 群承担癫痫共病依赖的 DEG 富集，SST 群不承担[r1]。
- **vs [[cortical_excitatory_l23_velmeshev_asd]]**：兴奋性（谷氨酸能）投射神经元为 `SLC17A7+`、`GAD1/GAD2` 阴性；本页为 `GAD1/GAD2+`、`SLC17A7` 阴性。两者共享「PFC vs ACC 区域 DEG 富集于神经元分化/迁移」这一性质[r1]。
- **谱系归属**：本页以 `parent: forebrain_gabaergic_lineage` 挂接（`Dlx2 → Gad1/Gad2` 上游谱系），`cl_id = CL:0000118` 仅作本体层级借用[r1]，**不表示**与成年皮层 PV/SST/VIP 亚型在分子上等同。

## Annotation Pitfalls

- **SFARI 富集 ≠ DEG 负担**：本页是「风险基因过富集」亚型，却不是「DEG 数量最多」亚型；把两者混为一谈会把 SST 群误当作 ASD 分子病理的主要负荷者[r1]。
- **DEG 计数与表达基因数无关**：DEG 数目与各细胞类型表达的基因数**不相关**（r = 0.27, P = 0.3），因此 DEG 负担差异不可归因于测序深度或 dropout[r1]（见 [[asd_cell_type_specific_degs_513]]）。
- **效应量偏小是 snRNA-seq 偏置而非生物学弱**：本文 DEG 效应量普遍小于 bulk RNA-seq，作者归因于 **snRNA-seq dropout**[r1]；核内转录本读段以新生/内含子为主（见 [[snrna_seq]]、[[nuclear_cytoplasmic_asd_deg_concordance]]），低表达度抑制性 marker 的单核阴性不可直接判为排除。
- **17% 的 DEG 才是经典细胞类型 marker**：513 个 DEG 中仅 17% 属经典 cell-type marker，故 ASD 的差异表达**主要落在广泛表达的基因**上[r1] —— 不要期待在 `SST` 式谱系基因上看到大量 DEG。
- **不按 marker 表反推「ASD 特异 marker」**：本文的 `SST+` 类别由**典型 marker（canonical markers）**定义，不是由 ASD DEG 定义；因此本页 `core_signature` 只记录分型门控，ASD 差异程序须查特征页与 [[asd_cell_type_specific_degs_513]]。
- **`SST` 在核内的 dropout**：snRNA-seq 下 `SST` 等短分泌肽基因检出偏低；注释须依赖簇水平（cluster-level）而非单核阴性[r1]。
- **共病混淆已被设计缓解但未消除**：约 50% ASD 患者有癫痫史；作者以散发癫痫对照队列缓解该混淆，并据此把共病信号定位到 L5/6-CF 与 PV 群[r1]。任何对「ASD DEG」的解读都须标注是否已扣除该共病成分。
- **区域效应需显式标注**：L4 兴奋性神经元的**比例本身就随皮层区域不同**[r1]，任何跨区合并的细胞类型比例比较都须先标注区域轴（本页尚未给出 SST 群的比例-区域定量）。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., Bhaduri, A., Goyal, N., Rowitch, D. H., Kriegstein, A. R., & Nowakowski, T. J. (2019). Single-cell genomics identifies cell type-specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2

## Notes

- **主 context 页**：[[asd_cortex_postmortem_snrna_velmeshev2019]]（PFC + ACC 尸检 snRNA 队列，104,559 nuclei；散发癫痫对照 21,984 nuclei）。公开交互浏览器：autism.cells.ucsc.edu。
- **粒度约定**：本页为 `granularity: cell_type`（ASD 图谱的 17 类型之一），非 `cell_state`；ASD 相关差异表达在本文中是**群体水平 DEG 结果**，不足以把本页改写为状态页。
- **命名约定**：原论文簇标签以 marker 命名（`SST+`），单篇聚类编号不入 `id`，收入 `aliases`。
- **与既有 GABA 能谱系页的分工**：[[forebrain_gabaergic_lineage]] 保留 `Dlx2 → Gad1/Gad2` 上游谱系门控（`-Nhlh1` 例外轴）；本页**不**复制该谱系门控，只记录 ASD 语境下的类型归属与差异表达证据。按本库约定，`PVALB`/`SST`/`VIP` 亚型页一律以 `parent = forebrain_gabaergic_lineage` 挂接，不得新建平行谱系页。
- **待补**：SST 群自身的共享癫痫 DEG 比例（本文未报告）；SST 群的比例变化（本文仅报告**原浆性星形胶质细胞密度增加**被 ISH 验证）；MGE/CGE 亚区来源归属（本文未按亚区拆分）。