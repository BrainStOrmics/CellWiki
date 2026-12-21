---
id: cortical_excitatory_pseudolineage
type: cell_identity
granularity: lineage
title: Cortical Excitatory Neuron Pseudolineage (Emx1 -> Eomes -> Tbr1 -> Satb2; E11-E18 ordered program)
aliases: [Cortical excitatory pseudolineage, Forebrain excitatory neuron lineage, Emx1-Eomes-Tbr1-Satb2 cascade, Neocortical projection neuron lineage]
cl_id: CL:0002609
parent: neuron
confused_with: [forebrain_gabaergic_lineage, early_neuroblast_nhlh, neuroblast_postnatal, radial_glia_neurogenic]
core_signature:
  rna:
    pos: [Emx1, Eomes, Tbr1, Satb2]
    neg: [Dlx2, Gad1, Gad2]
---

# Cortical Excitatory Neuron Pseudolineage

> 端脑（新皮层）兴奋性投射神经元的**时序转录因子级联**：`Emx1` → `Eomes`(Tbr2) → `Tbr1` → `Satb2`，占据 E11–E18 的有序程序；时相由 Allen Developing Mouse Brain ISH 正交验证。

## Contexts

### Mus musculus · Telencephalon (cortex, embryonic, E11–E18)
- **RNA** (`10x Chromium 3' scRNA-seq`, E7–E18): +Emx1[r1] → +Eomes[r1] → +Tbr1[r1] → +Satb2[r1], -Dlx2[r1], -Gad1[r1], -Gad2[r1]
- **有序程序（ordered program）**：`Emx1` → `Eomes` → `Tbr1` → `Satb2`，沿 E11–E18 的时间轴推进[r1]
- **时相独立验证**：该时序经 **Allen Developing Mouse Brain ISH**（Voxhunt 映射，E11/E13）正交校验[r1]
- **支系地位**：端脑**兴奋性**神经元构成一个**与其他所有神经元转录上分离的 clade**[r1] —— 与成人 Zeisel 2018 图谱中 forebrain excitatory 的分离一致，提示这一分离是**早期即确立、跨发育保守**的转录分界[r1]
- **与抑制性谱系的对照**：端脑 GABAergic 谱系来自 `Dlx2+` radial glia、`-Nhlh1`（见 [[forebrain_gabaergic_lineage]]）；本页 `-Dlx2/-Gad1/-Gad2`[r1]
- **神经母细胞共享程序**：细胞周期退出时/刚退出后，除胶质谱系外所有谱系共上调 `Nhlh1+ Nhlh2+ Ebf1+ Ebf2+ Ebf3+`；本页属该泛神经元程序**正常执行**的一支（对照：GABAergic 谱系缺 `Nhlh1`）[r1]
- **Spatial** (`HybISS` 119-gene in situ, E10.5; `Voxhunt` → Allen ISH): 空间锚定见 [[hybiss_in_situ_sequencing]][r1]

### Homo sapiens · Prefrontal cortex (archival frozen adult, DroNc-seq snRNA-seq)
- **RNA** (`DroNc-seq` snRNA-seq, 归档 post-mortem 冰冻标本；14,963 人核留存 / 19,550 上机，7 例海马 + PFC；见 [[droncseq_single_nucleus_dropseq]]): 兴奋性/谷氨酸能神经元自每例归档标本均被回收[r2]
- **层特异性（laminar）亚型**：人 PFC 谷氨酸能亚群携带**皮层分层 marker**，含 **`RORB`（layers 4–5）**[r2] —— 与本页 [r1] 的**胚胎时序级联**（`Emx1 → Eomes → Tbr1 → Satb2`）互补：**`Rorb`/`RORB` 提供成年期层定位的读出轴**，时序级联提供发育期时相轴[r1,r2]
- **海马侧对应**：人海马 `CA` 锥体亚型与**海马内解剖结构（CA1 vs CA3）一致**[r2]
- **成年核数据的跨平台可迁移性**：人谷氨酸能层标记亚群与小鼠海马（sNuc-Seq）、小鼠视皮层（scRNA-seq）参考的映射一致（gabaergic 亚群以随机森林做到近乎 1:1；谷氨酸能侧为「满意」水平）[r2]（见 [[snrna_scrna_identity_concordance_benchmark]]）
- **depth 背景**：人脑核均 **1,238 基因/核**（神经元）；小鼠脑 1,810 基因/核（神经元），~160k reads/核[r2]

## Distinguishing

- **vs [[forebrain_gabaergic_lineage]]**：本页 `+Emx1/+Eomes/+Tbr1/+Satb2`、`-Dlx2/-Gad1/-Gad2`；GABAergic 谱系为 `+Dlx2/+Gad1/+Gad2` 且 `-Nhlh1`。两者在图上属**转录上分离的两个支系**[r1]。
- **vs [[early_neuroblast_nhlh]]**：ENbl（E8–E10）为 `Nhlh1/2+`，富集**中脑/后脑**签名、**端脑基因低**（即最早出生的神经元出现在**后方**）[r1]；本页为**端脑** E11 起的兴奋性程序，时间上更晚、空间上更前[r1]。
- **vs [[neuroblast_postnatal]]**（Zeisel 2018，P12–30）：出生后神经母细胞以 `Igfbpl1` / `Eomes+Slc17a7+` 两程序划分；本页是**胚胎期**的时序 TF 级联，不可与出生后簇名互套[r1]。
- **vs [[radial_glia_neurogenic]]**：radial glia 为分裂态前体（`Neurog2+ Dlx2+`、富集 ~89% 细胞周期基因）；本页为退出细胞周期后的有序神经元程序[r1]。
- **vs 成年皮层分层亚型（`RORB` layers 4–5 等）**：成人 PFC 的 `RORB+` layers 4–5 谷氨酸能亚型[r2]是本页胚胎时序级联在**成年期的层定位对应物**，不是新的谱系，也不得替代 `Emx1 → Eomes → Tbr1 → Satb2` 时相门控；两轴（层轴 vs 时相轴）必须分列[r1,r2]。
- **vs [[forebrain_gabaergic_lineage]]（成人与胚胎两轴一致）**：本页仍为 `-Dlx2/-Gad1/-Gad2`；GABAergic 侧在成人归档核中被拆为 `PVALB`/`SST`/`VIP` 亚群[r2]，与本页的层标记亚群构成两条互斥的抑制/兴奋轴[r1,r2]。

## Annotation Pitfalls

- **时序级联 ≠ 四个亚型**：`Emx1 → Eomes → Tbr1 → Satb2` 是**同一谱系上的时间程序**；把每个 TF 当成一个独立 `cell_type` 会制造 4 个伪亚型（本页因此定为 `granularity: lineage`）[r1]。
- **`Eomes`(Tbr2) 的跨页陷阱**：`Eomes` 亦出现在出生后神经母细胞（`Eomes+/Slc17a7+`，[[neuroblast_postnatal]]）；在胚胎端脑语境它读作**中间祖细胞/兴奋性程序阶**，不能跨发育期搬用[r1]。
- **伪谱系 ≠ 谱系追踪**：本页 pseudolineage 源于 **RNN geodesic tree**（root = 早期 neuroepithelium）的转录邻近有向重建，非遗传谱系追踪、非 RNA velocity[r1]。
- **ISH 验证只覆盖部分时相**：Allen Developing Mouse Brain ISH 校验点为 **E11** 与 **E13**（Voxhunt 映射）[r1]；E14–E18 段的级联时相为转录组推断，不可当作原位验证结论。
- **「与成人分离一致」是定性呼应**：与 Zeisel 2018 的一致性为跨图谱定性对照，非同一数据集的定量验证[r1]。
- **深度偏置**：每细胞 RNA 含量随发育龄下降（最成熟神经元簇除外），且**分裂后细胞未剪接 RNA 比例升高**[r1] — 比较 E11 vs E18 的 `Satb2` 等成熟标志时须先校正深度。
- **自动注释下限**：图谱注释为 Cytograph trinarization 规则驱动（每簇 2–3 marker 的 +/-），无人工亚聚类[r1]。
- **层标记 ≠ 时相程序（跨龄陷阱）**：`RORB` 只在**成年** PFC 核数据中读作 layers 4–5 层定位[r2]；[r1] 的胚胎 E11–E18 图谱**未做**层特异性解析（其分层由出生顺序的 TF 时序间接推断）。不得把成年 `RORB` 层标记回填到胚胎时相，也不得用胚胎 `Eomes/Satb2` 时相替代成年层标记[r1,r2]。
- **核捕获深度下限**：人名录核 **1,238 基因/核**、小鼠脑核 1,810 基因/核（神经元），~10k reads/核**未饱和**[r2] —— 低表达层标记在核数据中会 dropout；`-RORB` 不得直接判为「非 layers 4–5」，须结合跨样本聚合与 `PVALB`/`SST`/`VIP` 等面板同层判读[r2]。
- **核内未剪接读段**：DroNc-seq 核文库约 **41.8% 内含子读段**（细胞 9.1%）[r2]（见 [[nuclear_vs_cellular_read_composition]]）；跨 snRNA（含 intron）与胚胎 scRNA（外显子口径）比较丰度（如 `Satb2`）时须先统一口径。
- **跨物种/跨平台映射的证据等级**：人谷氨酸能亚群对小鼠参考的映射仅为「满意」级（GABAergic 侧才达近乎 1:1 随机森林映射）[r2]；这是分类一致性证据，非同源亚型的遗传/空间验证[r2]。
- **归档质量与个体差异未评估**：[r2] 作者明确未评估衰老/病理带来的个体间差异，标本质量参差[r2] —— 不得据其作老化/疾病下的层亚型比例变化结论。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48
- [r2] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., Choudhury, S. R., Aguet, F., Gelfand, E., Ardlie, K., Weitz, D. A., Rozenblatt-Rosen, O., Zhang, F., & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- 主图谱页：[[mouse_embryonic_brain_development_lamanno2021]]；`parent = neuron`。
- **本体借用**：`cl_id = CL:0002609`（cortical projection neuron）仅作本体层级锚定，不表示与成人皮层投射神经元亚型分子等价。
- 层次顺序：`Emx1`（cortical hem/背侧端脑 TF）→ `Eomes` → `Tbr1`（深层/早期出生）→ `Satb2`（浅层/晚期出生）。
- 待补：亚型分层（层特异性 Cux2/Rorb/Fezf2 等）与跨物种（人）对应；本文未做层特异性解析。