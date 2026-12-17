---
id: cortical_interneuron_vip_velmeshev_asd
type: cell_identity
granularity: cell_type
title: VIP+ Cortical Interneuron (ASD; TCF25 down, AHI1 and RAB3A down, SFARI-enriched)
aliases: [VIP+ interneuron, VIP interneuron (ASD), VIP cortical interneuron, VIP+ GABAergic interneuron, Vasoactive intestinal peptide interneuron]
cl_id: CL:0000118
parent: forebrain_gabaergic_lineage
confused_with: [cortical_interneuron_in1_reln_vip, cortical_interneuron_sst_velmeshev_asd, cortical_interneuron_pvalb_velmeshev_epilepsy, cortical_excitatory_l23_velmeshev_asd]
core_signature:
  rna:
    lo: [TCF25, AHI1, RAB3A]
    pos: [GAD1, GAD2, VIP]
    neg: [SLC17A7, PVALB, SST]
---

# VIP+ Cortical Interneuron (ASD)

> 人类新皮层 **`VIP+` GABA 能抑制性中间神经元**，在 ASD post-mortem PFC/ACC 核转录组中属 **top 神经元 DEG 群体**，且为**下调主导**（与 [[cortical_excitatory_l23_velmeshev_asd]] 同向，而胶质侧为上调主导）。下调项为 **`TCF25`（转录因子程序）、`AHI1`（TF）与 `RAB3A`（突触）**；在 SFARI 风险基因富集排序中位列**兴奋性 L2/3、L4 之后的第三梯队**（与 SST 中间神经元同级）。

## Contexts

### Homo sapiens · Prefrontal cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`, 15 ASD / 16 control，41 份标本，PFC + ACC，4–22 岁；见 [[asd_cortex_postmortem_snrna_velmeshev2019]]): -TCF25[r1], -AHI1[r1], -RAB3A[r1], +GAD1[r1], +GAD2[r1], +VIP[r1], -SLC17A7[r1], -PVALB[r1], -SST[r1]
- **top 神经元 DEG 群体**：`[r1]` 把 **L2/3 兴奋性神经元（负担第一）与 VIP 中间神经元**列为**下调主导**的 top 神经元 DEG 群体；对应地，**原浆性星形胶质细胞与 microglia** 为**上调主导**的 top 非神经元群体[r1]
- **转录因子程序**：`TCF25` 下调（与 L2/3、L4 共享同一 TF 命中）；**`AHI1`**（转录因子）下调[r1]
- **突触程序**：**`RAB3A`**（小 GTP 酶、突触囊泡释放）下调[r1] —— 与兴奋性神经元的 `STX1A`/`SYN2`/`NRXN1` 形成**同一「突触传递/黏附」GO 主题**在抑制性侧的对应[r1]
- **SFARI 排序**：SFARI 风险基因过表达在 **L2/3 与 L4 兴奋性神经元**最显著，其后为 **VIP 与 SST 中间神经元**[r1]（513 DEG 中 75 个 = 13% 命中 851 基因 SFARI 列表，P = 1.9 × 10⁻¹⁷；见 [[asd_cell_type_specific_degs_513]]）
- **区域特异（PFC vs ACC）**：本页的 PFC-ACC DEG 差异富集于**神经元分化与细胞迁移**程序（与 L2/3、L4 及 SST/PV 中间神经元共享该 GO 主题）[r1]

### Homo sapiens · Anterior cingulate cortex (ASD / snRNA-seq, post-mortem)
- **RNA** (`10x snRNA-seq`): *inherits Prefrontal cortex (ASD / snRNA-seq, post-mortem)* —— `TCF25`/`AHI1`/`RAB3A` 下调轴跨两区共享；**区域特异 DEG**（同上）须按取脑区记录[r1]

### Homo sapiens · Prefrontal cortex (sporadic epilepsy comparator, post-mortem)
- **RNA** (`10x snRNA-seq`, 8 例散发癫痫 PFC + 7 例年龄匹配对照，21,984 nuclei): 惊厥共病相关 DEG 在 ASD 队列内富集于 [[cortical_excitatory_l56_cf_velmeshev_epilepsy]] 与 **[[cortical_interneuron_pvalb_velmeshev_epilepsy]]**，**本页未被列入**[r1] —— VIP 侧的 ASD 信号更可能属**原发致病**而非惊厥后果（见 [[asd_vs_sporadic_epilepsy_deg_dissociation]]）

## Distinguishing

- **vs [[cortical_interneuron_in1_reln_vip]]**：后者为成人 snDrop-seq 图（BA17 + BA6/9/10）的 `In1d = VIP+ CALB2+ TAC3+`（浅层）与 `In1a = RELN+ CCK+ CNR1+`（第 1 层）合页[r2]；本页为 ASD 队列的 **VIP+ 层组级注释**，`[r1]` **未报告** `CALB2`/`TAC3`/`RELN`/`CCK`/`CNR1` 极性 —— **不得**用 [r2] 的 `In1d` 亚型分解回填本页。
- **vs [[cortical_interneuron_sst_velmeshev_asd]]**：SST 中间神经元与本页在 **SFARI 富集第三梯队**同级，且**共享 PFC/ACC 区域特异 DEG 主题**；判别靠 `SST` vs `VIP` 的互斥极性（本页 `-SST`, `+VIP`）[r1]。
- **vs [[cortical_interneuron_pvalb_velmeshev_epilepsy]]**：PV 中间神经元是**惊厥共病富集**侧（与 L5/6-CF 并列），本页不在该列[r1]。**判别轴是「共病轴」而非仅 marker**。
- **vs [[cortical_excitatory_l23_velmeshev_asd]] / [[cortical_excitatory_l4_velmeshev_asd]]**：后两者下调轴上为 `STX1A`/`SYN2`/`NRXN1` + `TCF25`/`SOX5`/`RBFOX3` 且 `-GAD1/-GAD2`；本页为 `+GAD1/+GAD2`、`-SLC17A7`，并携带 `AHI1`/`RAB3A`（而非 `SOX5`/`RBFOX3`）—— `TCF25` 是**跨胞型共享**的命中[r1]。

## Annotation Pitfalls

- **`GAD1/GAD2` 是泛抑制性门控，不是 VIP 门控**：`GAD1+` 覆盖全部抑制性亚型[r1] —— 必须与 `VIP`/`SST`/`PVALB` 的互斥极性同读才能落到本页。
- **VIP 的核内检出脆弱**：`[r1]` 采用 snRNA-seq 且核捕获下 DEG 效应量**系统性小于 bulk**（作者归因于 dropout）[r1]（见 [[nuclear_cytoplasmic_asd_deg_concordance]]）—— `VIP` 等低丰度/短寿命转录本在单核层面容易 dropout，**核内 `-VIP` 不得直接判为非 VIP**，须簇级聚合判读。
- **`TCF25` 不是本页专属命中**：`TCF25` 下调同时出现在 L2/3 与 L4 兴奋性神经元[r1] —— 引用时必须说明它是**跨胞型共享 TF 命中**，不可写成「VIP 特异标志」。
- **下调主导 ≠ 抑制性功能下降**：本页的 `RAB3A`/`AHI1` 下调属**突触囊泡释放与发育 TF 程序**的偏移，不能直接读成「抑制性突触减弱」；`[r1]` 的 GO 收敛结论（**化学突触传递、axon guidance、神经元迁移、GABA 信号**）是**神经元 DEG 合并层面的通路富集**，不是 VIP 单一群体的通路结论。
- **17% 法则**：仅 **17% 的 DEG 是经典细胞类型 marker**[r1] —— `AHI1`/`RAB3A`/`TCF25` 属泛表达基因的疾病态扰动，不可当作 VIP 身份门控（本页 `core_signature` 因此记为 `lo:` 而非 `neg:`）。
- **DEG 数 ≠ 深度**：DEG 数与每类细胞表达基因数无相关（r = 0.27, P = 0.3），且 ASD 与对照的 per-cell-type 表达基因数一致[r1]。
- **严重度预测不在本页**：ADI-R 严重度最预测群体是 L2/3 兴奋性神经元与 microglia（P < 0.05）[r1] —— 不得据「top 神经元 DEG 群体」推断 VIP 亦预测临床严重度。
- **细胞数/比例不随本结论变化**：`[r1]` 的组成学显著项只有原浆性星形胶质细胞密度升高（ISH 验证）[r1]。
- **层内 marker 体系未对接**：`[r1]` 未报告 `CALB2`/`TAC3`/`RELN`/`CCK`/`CNR1`/`LAMP5` 等亚型标记 —— 不得把 [r2] 的 In1 亚型轴回填到本页。

## References

- [r1] Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., ... & Kriegstein, A. R. (2019). Single-cell genomics identifies cell type–specific molecular changes in autism. Science, 364(6441), 685-689. 10.1126/science.aav8130 | year: 2019 | if: 44.7 | weight: 41.2
- [r2] BB, L., et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. Nature Biotechnology. 10.1038/nbt.4038 | year: 2018 | if: 33.1 | weight: 29.1

## Notes

- 主 context 页：[[asd_cortex_postmortem_snrna_velmeshev2019]]；`parent = forebrain_gabaergic_lineage`（谱系层级借用；见 [[forebrain_gabaergic_lineage]]）。
- **本体借用**：`cl_id = CL:0000118`（GABAergic neuron）仅作本体层级锚定，不表示与 [r2] 的 `In1d` 亚型分子等价。
- **命名约定**：`[r1]` 为 `VIP+` 层组级注释（17 类分类之一），无亚型细分；`id` 以「胞型 + 队列」组织，非单篇聚类编号。
- **粒度**：本页与 [[cortical_interneuron_sst_velmeshev_asd]]（`SST+`）在 SFARI 排序与区域 DEG 主题上同级且共享证据，但仍按 `VIP`/`SST` 互斥极性分页；若未来文献给出 VIP 内亚型（如 `VIP+ RELN+` vs `VIP+ TAC3+`），应以 `parent = cortical_interneuron_vip_velmeshev_asd` 拆 `cell_state` 子页。
- 待补：`AHI1`/`RAB3A` 下调的原位/蛋白层验证；VIP 与 SST 中间神经元 DEG 名单的重叠度（`[r1]` 仅给出 79% 单胞型特异的总比例，Data S4 可复算）；SFARI 富集在 VIP/SST 层的具体 P 值未在正文给出。