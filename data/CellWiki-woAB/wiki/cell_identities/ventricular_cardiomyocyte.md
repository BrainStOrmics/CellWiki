---
id: ventricular_cardiomyocyte
type: cell_identity
granularity: cell_type
title: Ventricular Cardiomyocyte
aliases: [Ventricular Cardiomyocyte, vCM, Ventricular CM, Ventricular cardiomyocyte (vCM1-vCM5)]
cl_id: CL:0000746
parent: cardiomyocyte
confused_with: [atrial_cardiomyocyte, smooth_muscle_cell, neuronal_cell]
core_signature:
  rna:
    pos: [MYH7, MYL2, IRX3, IRX5, IRX6, HEY2, MASP1, PRDM16, TTN, MYBPC3, TNNT2, RYR2, PLN, SLC8A1]
---

# Ventricular Cardiomyocyte

> 心室心肌细胞的**腔室身份页**：泛心肌肌节-钙程序（`TTN+ MYBPC3+ TNNT2+ RYR2+ PLN+ SLC8A1+`）之上叠加心室 patterning TF `IRX3/IRX5/IRX6 + HEY2` 与 `MYH7 + MYL2 + MASP1 + PRDM16`[r1]。心室核中 vCM 占 **49.2%**[r1]，并可进一步解析为 vCM1–vCM5 五个状态（各状态各有独立子页）。

## Contexts

### Homo sapiens · Heart (adult, normal — ventricular wall)
- **RNA** (`snRNA`, 10x 3'), pan-ventricular: +MYH7[r1], +MYL2[r1], +IRX3[r1], +IRX5[r1], +IRX6[r1], +HEY2[r1], +MASP1[r1], +PRDM16[r1], +PCDH7[r1], +SMYD2[r1]
- **RNA** (`snRNA`, pan-CM inherited program): +TTN[r1], +MYBPC3[r1], +TNNT2[r1], +RYR2[r1], +PLN[r1], +SLC8A1[r1]
- **Compositional delta** (`snRNA`, per-region): 心室 49.2% vCM；邻近腔室 21.2% mural（PC+SMC）、15.5% FB、7.8% EC、5.3% immune[r1]
- **Sex difference** (`snRNA`, ventricles): 女性心室 56±9% vCM vs 男性 47±11%（P=0.03）；vCM–FB 负相关在女性更强（r=−0.8 vs r=−0.4）→ [[cardiac_vcm_fb_abundance_anticorrelation_sex_difference]][r1]
- **Developmental-origin inference** (**推论，非直接谱系追踪**): 第一心区（first heart field）→ LV，对应 vCM1；第二心区（second heart field）→ RV 与心房，对应携带 aCM2/aCM3/vCM3 共同签名的状态[r1] —— 作者以转录组相似性推断，未做谱系追踪验证
- **Region sampling**: 采样覆盖 LV free wall、RV free wall、LV apex 与 interventricular septum 四个区域，因此所有 vCM 亚状态的左/右比例均为**区域取样内的比例**[r1]

### Homo sapiens · Heart (adult, normal — chamber-regulatory layer)
- **Chromatin** (`sci-ATAC-seq`, 79,515 nuclei / 4 hearts, LV·RV·LA·RA): **ventricle-higher differential-accessibility (DA) cCREs** 属于**池化 atria-vs-ventricles 对比的 16,451 个 DA cCRE**（多数位于 CM，~88% 远端，Cicero 连锁中位距离 88.7 kbp）[r2] —— 见 [[chamber_da_ccre_asymmetry_atrial_ventricular]]
- **Ventricular-CM-higher cCRE → gene links**: 多个 cCRE 与 **`MYL2` 启动子**连锁（心室 `MYL2` 门控的调控层对应），GREAT-GO 富集到**小梁形成（trabecula formation）/ 心室肌细胞分化**；肌纤维组装类 GO 见于心室-特异 cCRE 集[r2]
- **`IRX4`**: 心室**特异 / LV 偏倚**的 patterning TF，与既有 `IRX3/5/6` 模块共同构成心室身份[r1,r2]（`IRX4` 亦与心衰中活性下降 enhancer 共可及，见 [[dcm_hf_enhancer_remodeling_compositional_caveat]]）
- **Motif program** (`chromVAR`, 231 细胞类型依赖 TF 签名 / 870 motifs, Bonferroni P<1e-11): 心室 CM = **`NFAT`、`ERRG`、`HAND1/2`**；其中 **`NFAT5` 在 LV 最高、`TBX20` 在 RV 强烈富集** —— 心室内部仍有左右不对称的 TF motif 轴[r2]；见 [[cardiac_cell_type_tf_motif_dictionary_231]]
- **Pan-CM motif backbone**: `MEF2A/B`、`NKX2.5`、`THR-β`（与 [[atrial_cardiomyocyte]] 共用）[r2]
- **左右心室调控近乎对称**: 尽管 12,962（LA/LV）与 11,159（RA/RV）个腔室 DA cCRE，**RV-vs-LV 仅有 101 个 DA cCRE**（edgeR GLM + sex 协变量，|log2FC|>1, FDR<0.05）—— 这是心室调控近对称的强力阴性证据，与 `NFAT5`/`TBX20` motif 的左右偏倚并不矛盾（后者是 motif 富集强度差，非大量 DA cCRE）[r2]
- **AF heritability enrichment** (`cell-type-stratified LDSC`, cCRE 层面): **ventricular CM Z = 6.80, FDR 2.8×10⁻⁹**，强于 **atrial CM Z = 5.61, FDR 1.9×10⁻⁶**[r2] —— 两者均在 **pseudo-bulk 心脏染色质中不显著**，即细胞类型分层是信号出现的前提；见 [[cell_type_stratified_ldsc_gwas_enrichment]]
- **Fine-mapping layer**: 111 个 AF 位点 → 6,014 credible variants → **38 个 PPA>10% 的 AF 变异落在 CM cCRE 内**（含 `HCN4`、`SCN10A`/`SCN5A`）[r2]
- **`KCNH2` (hERG)**: `KCNH2` 主要在**心房与心室 CM** 表达；其第二内含子 AF enhancer（rs7789146/rs7789585，combined PPA 28%）经 CRISPR 删除后 `KCNH2` 剂量依赖性下降、**APD90 延长**[r2] —— 见 [[kcnh2_intronic_af_enhancer_rs7789146]]
- **心衰重塑的细胞类型偏置（含 caveat）**: 衰竭 LV 的 H3K27ac enhancer 中 **67% 活性下降者为 CM 可及**（与 `IRX4` 启动子共可及）、45% 活性上升者为心脏成纤维细胞可及 —— 但作者明确警示该偏置可部分反映**细胞组成改变**而非纯 enhancer 重塑[r2]；见 [[dcm_hf_enhancer_remodeling_compositional_caveat]]

### Homo sapiens · Heart (adult, normal — vCM substate roster)
- [[ventricular_cardiomyocyte_vcm1_lv_enriched]] — LV 富集（63.9% LV vs 36.7% RV）；第一心区相关
- [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]] — RV 富集（39.9% RV vs 9.1% LV）；`PRELID2^hi`、`MYH6` 最高
- [[ventricular_cardiomyocyte_vcm3_smc_like_stress]] — SMC-like / 视黄酸响应应激态（`CNN1+ ANKRD1+ FHL1+`）
- [[ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload]] — 线粒体/高负荷氧化磷酸化态（`CRYAB^hi PLN^hi`）
- [[ventricular_cardiomyocyte_vcm5_conduction_like]] — 极罕见（~1%）类传导/电生理态（`EBF2+ SOX5+ EBF1+ KCNAB1+`）

## Distinguishing

- **vs [[atrial_cardiomyocyte]]**: 心房程序为 `ALDH1A2+ ROR2+ SYNPR+`；心室程序为 `MYL2+ IRX3/5/6+ HEY2+ PRDM16+ MASP1+`[r1]。两者**互斥**且共享泛心肌肌节程序，是腔室身份唯一可靠的判别轴。
- **vs [[smooth_muscle_cell]]**: vCM3 可共表达 `CNN1`/`MYH9`/`NEXN`[r1]，但 vCM3 仍为 `+MYH7 +MYL2 +TTN +RYR2` 且 `-MYH11`；SMC 为 `+MYH11 +ACTA2 +TAGLN`[r1]。
- **vs [[neuronal_cell]]/传导系统簇**: 传导系统为独立簇群（NC1–NC6，`NRXN1+ NRXN3+ KCNMB4+`）[r1]；vCM5 是**心肌细胞内的类传导状态**（仍 `+TTN/+MYH7`），不得与 NC 簇合并。
- **vs [[fibroblast]] / [[endothelial_cell]]**: `-DCN/-PECAM1`。
- **vs [[atrial_cardiomyocyte]]（染色质轴）**[r2]: 调控层面同样互斥 —— 心室 CM 侧为 `NFAT`/`ERRG`/`HAND1-2`/`TBX20` motif + 与 `MYL2` 启动子连锁的 DA cCRE；心房 CM 侧为 `TBX5`+`GATA4`+`TGIF1` motif + `PITX2`/`SCN5A`/`HAMP` 连锁 cCRE。转录组与染色质两条轴给出一致的腔室判别，故模糊簇可用任一模态仲裁。
- **vs [[neuronal_cell]]/传导系统簇（染色质轴）**[r2]: 细映射中落入 CM cCRE 的 38 个 AF 变异含 `HCN4`（起搏/传导基因）与 `SCN10A`/`SCN5A` —— **cCRE 归属给的是"心肌细胞可及染色质"，不是"传导系统细胞身份"**；不得因 `HCN4` 变异落在 CM cCRE 就把 vCM 或 [[ventricular_cardiomyocyte_vcm5_conduction_like]] 重新注释为传导系统细胞。
- **左右心室不对称的正确读法**[r2]: `NFAT5`(LV) / `TBX20`(RV) 是 **motif 富集强度**的左右差；`RV-vs-LV 仅 101 个 DA cCRE` 是**峰值水平**的左右差。两者量纲不同，不可互相"驳斥"，也不可用 motif 差推断"左右心室是两种细胞类型"。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r2] Hocker, J. D., Poirion, O. B., Zhu, F., Buchanan, J., Zhang, K., Chiou, J., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. 10.1126/sciadv.abf1444 | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- `core_signature` 罗列**全部**在正文 `## Contexts` 中有引用的泛心室门控（8 个高特异性腔室/patterning 项 + 6 个泛心肌项），未收录正文未出现的外部基因[rule-2]。
- **第一/第二心区归属是作者基于转录组相似性的推断**，不是 Cre 谱系追踪证据；在缺 FHF/SHF 细胞来源标记时不得当作既定事实。
- 亚状态拆分依据规则 6：本页仅留腔室共性门控与索引，5 个 vCM 状态各自独立成页并以 `parent: ventricular_cardiomyocyte` 挂接。
- 全部分子陈述依赖 nuclear RNA（见 [[snrna_seq]]）：细胞质/短寿命转录本读数偏低，`MYH6`/`MYH7` 类高丰度转录本在核内仍稳健，但变异等位/短读长范围外的双基因区分需蛋白或长读长验证。
- 采样 caveat：瓣膜、乳头肌与完整传导系统采样不完整[r1]。
- **两篇文献、两种模态、同一细胞类型**：`[r1]` 提供**核 RNA 分类与 vCM1–vCM5 状态**（snRNA-seq，363,213 nuclei，14 供体）；`[r2]` 提供**染色质调控层**（sci-ATAC-seq，79,515 nuclei，4 颗心脏，287,415 consensus cCRE）。配对模态注释一致性 **93%**[r2]。
- **`core_signature` 未因 `[r2]` 改动**：Hocker 2021 的心室 CM 门控为 `MYH7+ HEY2+ MYL2+ IRX4+`，其中 `IRX4` 为心室特异/LV 偏倚 TF，但 `[r2]` 不重新定义 vCM1–vCM5 状态；本页 `core_signature` 仍锚定 `[r1]` 门控集，未追加正文未引用的外部基因。
- **DA cCRE 对比为池化分组**：16,451 / 12,962 / 11,159 / 2,687 / 101 个 DA cCRE 均来自 **edgeR GLM（sex 协变量，|log2FC|>1，FDR<0.05，每组 ≥50 nuclei、每条件 ≥300 nuclei）**，按腔室分组的**簇水平可及性**统计，无供体配对——"多数位于 CM"是簇归属，不是单核基因型证据[r2]。
- **多倍体前提**：人类 CM 核常为 2–8n，`[r2]` 染色质层依赖 sci-ATAC 流程中**保留多倍体核**（见 [[sci_atac_seq_polyploid_nucleus_workflow]]）；纯二倍体门控的 atlas 会系统性欠采本区室。
- **motif P 值 caveat**[r2]：论文自陈图中 motif 富集 P 值（hypergeometric）**未做多重检验校正**；争议性主张请以 chromVAR 字典统计（870 motifs，Bonferroni P<1e-11）为准。
- **LDSC 富集是位点层面而非细胞因果**[r2]：ventricular CM 的 AF 富集（Z = 6.80）表示遗传度集中在该簇 cCRE 上；论文同时报告**心衰变异在任何心脏细胞类型均无显著富集**（位点过少，功效受限），且 varicose vein 内皮富集是唯一在非心脏组织复现的信号。
- **心衰 enhancer 细胞类型偏置须打折**[r2]：45%/67% 的成纤维细胞 / CM 可及比例来自**bulk H3K27ac 与单细胞 atlas 的交集**设计，组成改变可伪造"重塑"读向 —— 见 [[dcm_hf_enhancer_remodeling_compositional_caveat]]。