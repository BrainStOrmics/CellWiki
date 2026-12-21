---
id: striatopallidal_msn_striatonigral_reference
type: cell_identity
granularity: cell_type
title: Striatal Medium Spiny Neurons — Striatopallidal (neuron cluster 11-12) vs Striatonigral (cluster 21) Chromatin Reference
aliases: [striatopallidal MSN, striatonigral MSN, MSN-iSPN, MSN-dSPN, neuron cluster 11, neuron cluster 12, neuron cluster 21, Corces 2020 MSN]
cl_id: CL:0000751
parent: neuron
confused_with: [striatal_spn_dspn, striatopallidal_msn, neuron, substantia_nigra_dopaminergic_neuron_scatac]
core_signature:
  chromatin:
    pos: [PPP1R1B, DRD1, DRD2, GAD2, SLC32A1]
---

# Striatal Medium Spiny Neurons — Striatopallidal vs Striatonigral (Chromatin Reference)

> Corces 2020 人脑 scATAC 神经元亚聚类（N = 21,116 → **30 个神经元簇**）在**染色质可及性**层面区分出**纹状体-苍白球（striatopallidal，簇 11–12）**与**纹状体-黑质（striatonigral，簇 21）**两条 MSN 通路[r1]。MSN 是 broad **cluster 2** 的**主体**（`DARPP32`/`PPP1R1B`+），即抑制性神经元大类中的最大群体[r1]。

## Contexts

### Homo sapiens · Brain (cognitively healthy adults, postmortem; striatum CAUD/PTMN)
- **Chromatin** (`10x scATAC-seq`, 70,631 cells → neuronal sub-clustering N = 21,116, 30 neuronal clusters): 抑制性神经元大类 cluster 2 以 **MSN 为主体**，+`PPP1R1B`（DARPP32）[r1]；broad inhibitory 标记 +`GAD2`[r1], +`SLC32A1`[r1]
- **Striatopallidal MSN**: **神经元簇 11–12**（indirect-pathway 侧；`DRD2`/`ADORA2A` 通路相关可及性）[r1]
- **Striatonigral MSN**: **神经元簇 21**（direct-pathway 侧；`DRD1` 通路相关可及性）[r1]
- **取材来源**: striatum 取样为 **CAUD + PTMN**（anterior commissure 层面；PTMN 在 HiChIP 分析中因与 CAUD 重叠被剔除，但保留在 scATAC 层）[r1]
- **阴性结论（本页要点）**: **任何神经元亚类的 peak 集均未通过 AD 或 PD 遗传力富集检验**——包括 MSN 簇；本参考中 AD/PD 的遗传信号是**非神经元**的（微胶质、少突胶质侧）[r1]
- **与微胶质的对照**: 唯一显著 AD 遗传力富集者是 cluster 24 微胶质（< 20% 细胞，见 [[microglia_ad_pd_risk_element_spi1]]）[r1]；少突胶质的证据是元件级而非 peak-set 级（见 [[oligodendrocyte_picalm_regulatory_niche]]）
- **区域特异性**: 13/24 broad cluster 为 region-specific；纹状体神经元亚簇体现区域来源而非疾病状态——参考样本为**认知健康**供体，无 AD/PD 病理[r1]
- **泛神经元程序（对照）**: `NEFL`[r1], `RBFOX3`[r1], `VGF`[r1], `GRIN1`[r1]；`JUN`/`FOS` footprint[r1]
- **兴奋性神经元对照**: 簇 1/3/4 = `SLC17A6`/`SLC17A7`+（非本页）[r1]

## Distinguishing

- **vs [[striatal_spn_dspn]]（小鼠 Drop-seq 转录本层）**: 该页为小鼠 `Drd1`+ direct-pathway SPN（Saunders 2018 cluster 10，`Drd1/Ppp1r1b/Tac1/Tshz1/Necab1`, `-Adora2a/-Penk`）；本页为**人 scATAC 染色质层**的直接/间接通路二分。**跨物种且跨模态**——不得把 `Drd1`/`Adora2a` 的 RNA 门控直接套为人 scATAC 的峰集判据，也不得把 cluster 21 与小鼠 cluster 10 视作同一实体的等价编号[r1]。
- **vs [[substantia_nigra_dopaminergic_neuron_scatac]]**: 同属 Corces 2020 神经元亚聚类产物，但为 SUNI 特异的 TH+ 多巴胺能簇 7；二者解剖与递质表型正交（GABA 能 MSN vs 多巴胺能）[r1]。
- **vs [[neuron]] (lineage)**: 本页经 `parent: neuron` 挂接；`RBFOX3`/`NEFL`/`VGF` 是泛神经元程序，只能作「神经元归属」门控，**不能**分辨 MSN 亚型[r1]。
- **striatopallidal vs striatonigral（本页内部）**: 判别轴是通路归属（`DRD2`-侧 vs `DRD1`-侧），**不是**两个新细胞类型；本页把两者并置为一个 MSN 参考条目，因为该数据集的分辨率与证据层级不支持更远的分裂[r1]。

## Annotation Pitfalls

- **「MSN 主体」是比例陈述，不是纯度陈述**: cluster 2 以 MSN 为主但仍含其他抑制性神经元；把 cluster 2 全体读作 MSN 会纳入非 MSN 细胞[r1]。
- **簇编号不可跨数据集搬运**: 11–12 / 21 是 Corces 2020 **神经元亚聚类**编号；与小鼠图谱簇号、broad cluster 编号（0–23）均不同体系，须连同体系一起引用[r1]。
- **神经元亚聚类需先做 broad 层降噪**: 亚聚类仅在神经元大类（N = 21,116）内执行；直接对全 70,631 细胞跑亚聚类不可复现该 30 簇结构[r1]。
- **`DARPP32`/`PPP1R1B` 是泛 SPN 门控**: 与小鼠图谱同理，它不能分 direct/indirect 通路，只作 SPN 归属[r1]。
- **阴性遗传力结论的效力边界**: 「神经元亚类无 AD/PD 遗传力富集」是**该参考**的结论（健康脑、7 脑区、有限供体数）；作者自陈多数提名是**预测**且样本量限制性别分层——不得把阴性读作「神经元与 AD/PD 无关」的生物学断言[r1]。
- **Gene-activity 而非表达量**: 本页所有 marker 均可及性（MAGIC 插补的 gene-activity score），见 [[scatac_seq_archr_harmony]]；与 RNA 层基因数不可直接比较[r1]。
- **双细胞簇**: cluster 18（推定双细胞 / 低质量）已排除；把其信号并入神经元类会污染 MSN 峰集[r1]。

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Greenleaf, W. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. 10.1038/s41588-020-00721-x | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000751`（striatal medium spiny neuron / striatal projection neuron）；`parent: neuron`。
- **配套页面**: [[striatal_spn_dspn]]（小鼠 direct-pathway SPN 转录本参考，本页的跨物种/跨模态对照）；[[substantia_nigra_dopaminergic_neuron_scatac]]（同批次神经元亚聚类产物）；[[microglia_ad_pd_risk_element_spi1]]、[[oligodendrocyte_picalm_regulatory_niche]]（本参考中真正的 AD/PD 遗传信号落点）。
- **参照框架**: [[postmortem_human_brain_scatac_ad_pd_corces2020]]；平台见 [[scatac_seq_archr_harmony]]。
- **开放问题**: striatopallidal（簇 11–12）与 striatonigral（簇 21）在染色质层的分离强度（差异 peak 数与 DEG 等价物）未在本参考中量化；该二分与小鼠 `Drd1`/`Adora2a` 二分的跨物种一致性、以及 patch/matrix 区室在 scATAC 层的可分辨性，均无证据。