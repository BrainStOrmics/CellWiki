---
id: forebrain_gabaergic_lineage
type: cell_identity
granularity: lineage
title: Forebrain GABAergic Neuronal Lineage (Dlx2+ radial-glia precursor; Nhlh1-negative)
aliases: [Forebrain GABAergic lineage, GABAergic forebrain lineage, Dlx2+ GABAergic pseudolineage, Forebrain inhibitory lineage]
cl_id: CL:0000118
parent: neuron
confused_with: [cortical_excitatory_pseudolineage, early_neuroblast_nhlh, cd4_t_cell]
core_signature:
  rna:
    pos: [Dlx2, Gad1, Gad2, Ebf1, Ebf3]
    lo: [Nhlh2]
    neg: [Nhlh1, Emx1, Eomes]
---

# Forebrain GABAergic Neuronal Lineage

> 源自 **`Dlx2`-阳性 radial glia** 的端脑抑制性神经元伪谱系；是**泛神经元神经母细胞程序（pan-neuronal neuroblast program）的显著例外**——**缺 `Nhlh1`**（`Nhlh2` 低），而 `Ebf1–3`/HPF 仍与其他谱系共享。

## Contexts

### Mus musculus · Forebrain (embryonic, E11–E18)
- **RNA** (`10x Chromium 3' scRNA-seq`, E7–E18): +Dlx2[r1], +Gad1[r1], +Gad2[r1], +Ebf1[r1], +Ebf2[r1], +Ebf3[r1], -Nhlh1[r1], lo:Nhlh2[r1], -Emx1[r1], -Eomes[r1]
- **起源**：来自 `Dlx2`-阳性 radial glia（见 [[radial_glia_neurogenic]]）[r1]
- **核心谱系轴**：`Dlx2+` → `Gad1/Gad2+` 中间神经元前体[r1]
- **泛神经元程序的例外**：细胞周期退出时/刚退出后，除胶质谱系外**所有**谱系都上调 `Nhlh1+ Nhlh2+ Ebf1+ Ebf2+ Ebf3+`；`Ebf1–3` 与 HPF 跨谱系共享，但**端脑 GABAergic 谱系缺 `Nhlh1`（且 `Nhlh2` 低）**[r1] —— 属谱系特异例外，非 dropout
- **与端脑兴奋性谱系的分离**：端脑**兴奋性**神经元构成一个**与其他所有神经元转录上分离的支系**（clade），与成人 Zeisel 2018 的分离一致[r1]（见 [[cortical_excitatory_pseudolineage]]）
- **Spatial** (`HybISS` 119-gene in situ, E10.5; `Voxhunt` → Allen Developing Mouse Brain ISH E11/E13): 区域/分区原位验证（见 [[hybiss_in_situ_sequencing]]）[r1]

### Mus musculus & Homo sapiens · Brain (archival frozen adult, hippocampus + PFC)
- **RNA** (`DroNc-seq` snRNA-seq, archival post-mortem, 13,313 mouse nuclei + 14,963 human nuclei; 见 [[droncseq_single_nucleus_dropseq]]): 本谱系在**成年归档核转录组**中同样被回收为 `Gad1/Gad2+` 抑制性群[r2]
- **粒度验证（lineage → 亚型可解析）**：小鼠 GABAergic 神经元在 DroNc-seq 中**拆为 8 个核内亚群**，各带一组互不相同的经典 marker 组合[r2] —— 说明本页的 `granularity: lineage` 是**上游锚定层**，其下存在可被核转录组稳定解析的亚型层（marker 面板见 [[gabaergic_interneuron_subtype_marker_panels]]）
- **人侧 marker 面板**：人海马与 PFC 的 GABAergic 亚群给出经典的 **`PVALB` / `SST` / `VIP`** 归属[r2]，与小鼠 8 亚群共用同一套亚型词汇
- **按细胞类型而非供体分组**：同类 GABAergic 神经元**跨脑区、跨个体聚合**（小鼠 n=4/区；人 7 例归档标本），即核转录组在归档样本上仍按 cell type 而非 donor 分群[r2]
- **跨物种/跨平台映射**：以 DroNc-seq GABAergic 亚群训练的**多类随机森林**将本谱系**近乎 1:1** 映射到既有 plate-based sNuc-Seq 海马簇，并满意映射到 scRNA-seq 视觉皮层细亚群；人 GABAergic 亚群亦与小鼠海马（sNuc-Seq）、小鼠视皮层（scRNA-seq）、人皮层（snRNA-seq）三方一致（`PVALB`/`SST`/`VIP` 归属一致）[r2]（见 [[snrna_scrna_identity_concordance_benchmark]]）
- **亚区解剖分辨率**：小鼠簇可复现已知类型*及解剖亚区*（CA1 vs CA3）[r2]

## Distinguishing

- **vs [[cortical_excitatory_pseudolineage]]**：端脑兴奋性谱系为 `Emx1 → Eomes → Tbr1 → Satb2` 时序级联，`Gad1/2` 阴性；本页为 `Dlx2+ Gad1/2+`，`Emx1/Eomes` 阴性。两者在图上分属**两个转录上分离的支系**[r1]。
- **vs [[early_neuroblast_nhlh]]**：早期神经母细胞（ENbl）以 `Nhlh1+ Nhlh2+` 为门控；本页恰以 **`-Nhlh1`** 与之相反 — 这是本页最重要的鉴别点[r1]。
- **vs [[radial_glia_neurogenic]]**：radial glia 为前体（`Neurog2+ Dlx2+`、富集 ~89% 细胞周期基因）；本页为已退出细胞周期的 `Gad1/2+` 神经元前体[r1]。
- **vs 其他 GABA 能群**：本页为**端脑（forebrain）**来源；不要把 `Dlx2+` 移植到非端脑语境，也不要把 `Gad1/2` 阳性等同本页[r1]。
- **vs 本谱系下的亚型层（`PVALB`/`SST`/`VIP`）**：成人核转录组解析的 8 个小鼠亚群与人 `PVALB`/`SST`/`VIP` 归属[r2]是**本谱系的下游亚型**，不构成与 `Dlx2+` 前体层对立的独立谱系；本页继续锚定上游 `Dlx2 → Gad1/2` 轴，不得用单个 `PVALB`/`SST`/`VIP` 取代谱系门控[r1,r2]。

## Annotation Pitfalls

- **`-Nhlh1` 是本谱系的判别信号而非质量问题**：若把 `Nhlh1` 当作「泛神经元神经母细胞」的必需门控，端脑 GABAergic 谱系会被**系统性误判为胶质或非神经**。判读必须放宽为「`Ebf1–3` 阳性 + `Dlx2`/`Gad1/2` 阳性」[r1]。
- **`Nhlh1` 低 ≠ 无 Nhlh**：本页 `Nhlh2` 亦为**低而非零**；不要按「全阴」处理[r1]。
- **共享程序不能当谱系标志**：`Ebf1–3` 与 HPF 在**所有**神经母细胞谱系共享，不可用于区分 GABAergic vs 兴奋性 vs 其他脑区神经母细胞[r1]。
- **伪谱系 ≠ 发育轨迹**：本页的 pseudolineage 来自 **RNN geodesic tree**（以早期 NEpit 为根的有向图），是**转录邻近度的有向重建**，非谱系追踪或 RNA velocity 证据[r1]。
- **端脑兴奋性支系「早期即分离」的边界**：作者指出其与成人 Zeisel 2018 的分离一致，但**这是跨图谱的定性呼应，不是同数据集的定量验证**[r1]。
- **年龄/深度偏置**：每细胞 RNA 含量随发育龄下降（最成熟神经元簇除外）；跨 E7–E18 比较时须先按龄校正[r1]。
- **核捕获下的深度下限（跨平台）**：归档成人脑 DroNc-seq 每核仅 **1,238 基因（人神经元）/1,810（鼠神经元）**，且 ~10k reads/核**未达饱和度**[r2]；因此 `Dlx2` 等发育 TF 与部分 `Gad1/2` 转录本在核内可能 dropout —— 成人核数据中**阴性不可直接作排除**，须以 `PVALB`/`SST`/`VIP` 面板 + 跨样本聚合补足[r2]。
- **核内未剪接 RNA 干扰**：核文库约 **41.8% 为内含子读段**（细胞仅 9.1%）[r2]（见 [[nuclear_vs_cellular_read_composition]]）；`Gad1/Gad2` 等长内含子基因的核内定量口径须注明是否含 intron，避免与发育期 scRNA-seq 的丰度直接比较。
- **跨物种映射不等价于同源亚型确认**：人 GABAergic 亚群与小鼠 sNuc-Seq/scRNA-seq 的「近乎 1:1」映射由多类随机森林给出（分类一致性证据），**不是**同源亚型的遗传学或空间验证[r2]。
- **归档质量与个体差异未评估**：人标本跨个体质量不均，且**衰老/病理造成的个体间差异作者明确未评估**[r2] —— 本页不得据 [r2] 对成人「老化/疾病状态下 GABAergic 谱系收缩」作结论。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48
- [r2] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., Choudhury, S. R., Aguet, F., Gelfand, E., Ardlie, K., Weitz, D. A., Rozenblatt-Rosen, O., Zhang, F., & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- 主图谱页：[[mouse_embryonic_brain_development_lamanno2021]]；`parent = neuron`（谱系层级借用）。
- **本体借用**：`cl_id = CL:0000118`（GABAergic neuron）仅作本体层级锚定，不表示本页与成人 GABA 能神经元类型分子等价。
- **命名约定**：原图谱以 region + TF 组合标注簇（如 `Dlx2`-阳性 radial glia 到 `Gad1/2+` 前体），单篇簇 ID 不入 `id`，应记入 `aliases`。
- 待补：`Nhlh1` 缺失的机制解释（为何独端脑 GABAergic 谱系缺 `Nhlh1`）；MGE/LGE/CGE 亚区来源的亚型解析（本文未按亚区拆分）。
- **成人归档核验证来源（[r2]）**：主 context 页 [[archived_postmortem_brain_droncseq_habib2017]]；跨模态一致性基准见 [[snrna_scrna_identity_concordance_benchmark]]，核/胞质读段组成见 [[nuclear_vs_cellular_read_composition]]。
- **[r2] 对本页的补充范围**：为**成人**（小鼠 + 人，海马 + PFC，归档冰冻）语境，与 [r1] 的**胚胎期 E7–E18 发育伪谱系**互补而非重叠 —— [r2] 未做发育轨迹/伪谱系重建，也未验证 `-Nhlh1` 这一胚胎期判别点；页面 `core_signature` 保持不变（仍以 [r1] 的 `Dlx2/Gad1/Gad2` + `-Nhlh1` 为依据），[r2] 只作为**亚型粒度与跨物种映射的可解析性证据**。
- **粒度约定**：[r2] 的 8 个小鼠亚群与人 `PVALB`/`SST`/`VIP` 亚型在本库仍归属 `granularity: lineage` 的下游；若未来按 `PVALB`/`SST`/`VIP` 建独立 `cell_type` 页，须以 `parent = forebrain_gabaergic_lineage` 挂接，不得新建平行谱系页。