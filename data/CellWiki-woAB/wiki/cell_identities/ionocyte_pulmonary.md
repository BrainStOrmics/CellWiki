---
id: ionocyte_pulmonary
type: cell_identity
granularity: cell_type
title: Pulmonary Ionocyte (Foxi1+ Ascl3+ Cftr+ Atp6v0d2+ Cochlin+; 54.4% of airway Cftr transcripts)
aliases: [Ionocyte, Pulmonary ionocyte, Lung ionocyte, Airway ionocyte, CXCR4+ ionocyte, FOXI1+ ionocyte, Foxi1+ ionocyte, CFTR-rich ionocyte, Ascl3+ ionocyte, Atp6v0d2+ ionocyte]
cl_id: null
parent: epithelial_cell
confused_with: [club_cell, basal_cell_proximal_airway, neuroendocrine_cell, serous_cell_airway, airway_tuft_cell]
core_signature:
  rna:
    pos: [FOXI1, ASCL3, CFTR, ATP6V0D2, ATP6V1C2, COCH, CXCR4, MC1R]
    neg: [KRT5, SCGB1A1, FOXJ1, CHGA, TFF2, CD45]
  protein:
    pos: [FOXI1, ATP6V0D2, CFTR]
---

# Pulmonary Ionocyte (Foxi1+ Ascl3+ Cftr+ Atp6v0d2+ Cochlin+)

> 人类肺中**最稀有的细胞类型（占全部肺细胞 0.01%）**；也是**唯一具有可观趋化因子受体表达（`CXCR4`）的非免疫肺细胞**，并携带黑素皮质素受体 `MC1R`（激素靶向）[r1]。因表面表型几乎无法常规分离，本图谱专门给出了**富集纯度所需的膜蛋白（表面 marker）组合**[r1]。
>
> 小鼠侧的一手证据 [r2] 给出该细胞的**分子定义**：**`Foxi1`（master TF）→ `Ascl3` → `Cftr`** 级联，叠加 **V-ATPase 亚基 `Atp6v1c2`/`Atp6v0d2`** 与分泌型抗菌蛋白 **`Cochlin`**；ionocyte 是气道上皮中 **`Cftr` 转录本的绝对主导来源（54.4%）**，见 [[pulmonary_ionocyte_cftr_dominance_axis]] [r2]。

## Contexts

### Homo sapiens · Lung (normal, airway epithelium)
- **RNA** (`10x 3′ scRNA` + `Smart-seq2`): +CXCR4[r1], +MC1R[r1]
- **稀有度**：**0.01% 全部肺细胞**——本图谱 58 个群体中**丰度最低者**（对照：毛细血管内皮 ~23%，为最丰度）[r1]
- **趋化因子受体独特性**：ionocyte 是**唯一**具有可观趋化因子受体表达（`CXCR4`）的**非免疫**肺细胞；其余气道/肺泡上皮的趋化因子受体信号可忽略[r1]
- **激素靶向**：`MC1R`（黑素皮质素受体）——作者用受体–配体映射把**黑素皮质素 → ionocyte** 作为选择性激素靶向的例子（同批例子：生长抑素→动脉 `SSTR1`、催产素→ciliated `OXTR`、pericyte 广谱激素靶向）[r1]
- **解剖定位**：位于**气道上皮**（近端–远端气道带），与 basal / club / ciliated / goblet / neuroendocrine 同属气道上皮连续谱[r1]

### Homo sapiens · Lung (isolation / targeting)
- **Surface-marker panel（膜蛋白编目）**: 本图谱产出**膜蛋白 compendium 可用于纯化/靶向**；ionocyte 被明确举为**「否则几乎不可能按表面表型分离」**的用例 → 需依该面板做富集[r1]
- **可分离性 caveat**：其稀有度（0.01%）意味着**浅测序/少细胞样本中通常整簇丢失**；未检出 ≠ 不存在[r1]

### Homo sapiens · Lung (disease-gene mapping)
- **未列入 culprit 提名**：本图谱的 27 基因×12 病（确认/支持）与 21 基因×15 病（新候选）提名中，ionocyte 不作 culprit 细胞出现；其价值在**激素靶向与趋化因子受体独特性**[r1]

### Mus musculus · Trachea (normal, airway epithelium)
- **RNA** (`10x 3′ droplet` + 全长 plate): +Foxi1[r2], +Ascl3[r2]（FDR<0.0001 LRT）, +Cftr[r2]（FDR=0.00103；Pulse-Seq FDR=0.000361）, +Atp6v1c2[r2], +Atp6v0d2[r2], +Cochlin[r2], +Sox2[r2], +Ttf1(Nkx2-1)[r2], +Tff1[r2]
- **阴性门控**: -Trp63[r2], -Scgb1a1[r2], -Foxj1[r2], -Gnat3[r2], -Chga[r2], -Tff2[r2]
- **丰度**：**0.42%** 的所测小鼠细胞、**0.39%** 的全部上皮细胞；绝对计数约 **1,038 ± 501 个 / 气管**[r2]
- **形态/分布**：稀疏分布，具**侧向胞质突起（lateral cytoplasmic appendages）**；`Foxi1-GFP` 报告基因阳性[r2]
- **解剖定位（同源抽查）**：除气管外，亦检出小鼠**黏膜下腺（SMG）**、**鼻呼吸上皮**与**嗅神经上皮**[r2]
- **Protein** (`IF`): **anti-ATP6v0d2 免疫反应阳性**（与 Cftr / Chga / Krt13 / Trp63 / Scgb1a1 / EdU 共染 panel 之一）[r2]
- **Transcript 占比**：ionocyte 携带 **全部检出 `Cftr` 转录本的 54.4%**（对照：ciliated 仅 1.5%）；qRT-PCR **相对 ciliated 富集 191.6 倍**、相对 bulk EpCAM+ **158.1 倍**（`Foxj1-GFP` 分选；n=3 / n=6）[r2] —— 见 [[pulmonary_ionocyte_cftr_dominance_axis]]

### Mus musculus · Trachea (lineage / Pulse-Seq)
- **直接母细胞 = [[basal_cell_proximal_airway]]**：`Krt5-CreER` 谱系追踪显示 basal 是 ionocyte 的**直接来源**（与 club/tuft/NE 速率相当）[r2]
- **club 贡献极小**：`Scgb1a1-CreER` 追踪 ionocyte 仅 **2.9%**（day 30）—— 不得因少量 club 来源改判 ionocyte 为 club 衍生[r2]
- **Feature**: 见 [[basal_direct_multipotency_rare_airway_lineages]]

### Mus musculus · Trachea (Foxi1-KO / Ascl3-KO perturbation)
- **Foxi1-KO**：`Ascl3` **−96.3%**、`Cftr` **−87.6%** —— 证明 **Foxi1 是 Ascl3/Cftr 的上游 master TF**[r2]
- **Ascl3-KO**：中等幅度下降（`Cftr` −0.82、`Foxi1` −0.75、`Ascl3` −10.28 ΔΔCT）；`Trp63`/`Scgb1a1`/`Foxj1` 不变 —— 说明 Ascl3 作用于 Cftr 而非谱系命运[r2]
- **Foxi1-KO 生理（μOCT）**：**黏液粘度↑、反射强度↑、CBF↑**（被解释为代偿性机械负荷）；Ussing 记录见**增高的 ΔIeq**（forskolin + `CFTRinh-172` 敏感）—— 作者自陈此为**代偿性电流**，与 *Cftr* 突变小鼠表型类似[r2]
- **阴性结果的读法**：Foxi1-KO 中 **ASL 深度与 pH 未见改变**，故不得把 ionocyte 缺失直接读作「ASL 稳态崩溃」[r2]

### Homo sapiens · Bronchus (normal, cross-species counterpart)
- **RNA** (`human bronchial scRNA-seq`, 78,217 cells, n=1): **`FOXI1+ ASCL3+ CFTR+`** 细胞（**FDR<10⁻¹⁰ LRT**）占导电气道上皮 **0.5–1.5%**[r2]
- **Spatial** (`RNA FISH`, RNAscope): 在 **3 例人支气管**中共检出 `FOXI1` 与 `CFTR` —— 确认**人类 pulmonary ionocyte 是 CFTR 的主要来源**；低水平 `CFTR` 亦见于散在 basal / secretory 细胞[r2]
- **富集/扰动对照**：`FOXI1` 转录激活（TA）可提高 ionocyte 基因表达（引 Plasschaert 等）[r2]

### Mustela putorius furo · Airway basal-cell ALI (Foxi1 activation)
- **CRISPR activation** (`dCas9-VP64/p65` + `Foxi1-TA`，n=4): 诱导 `Cftr`（−1.39 ΔΔCT）、`Foxi1`（−5.37）、`Ascl3`、`Atp6v0d2`、`Atp6v1e1`[r2]
- **电生理**：产生 **CFTR 抑制剂敏感的 ΔIsc**（n=6 vs mock n=5）—— 即单靠 `Foxi1` 激活即可在基底细胞来源的培养物中造出有功能的 CFTR 传导[r2]
- **推论**：作者提出 ionocyte 可作为 CF 基因治疗的**长寿细胞靶点**[r2]

## Distinguishing

- **vs [[club_cell]] / [[basal_cell_proximal_airway]]**: club 为 `SCGB1A1+` 分泌细胞、basal 为 `KRT5+ TP63+` 静息储备；ionocyte 以 `CXCR4+ MC1R+` 且**缺少**二者的核心程序区分[r1]。
- **vs [[serous_cell_airway]]**: serous 为 `LTF+ LYZ+ BPIFB1+` 抗菌酶分泌型并产出 `CCL28`；ionocyte 为 `CXCR4+ MC1R+` 的稀有离子细胞，不属抗菌酶谱[r1]。
- **vs neuroendocrine cell**: neuroendocrine 与 ciliated 共享 `CDHR3`（鼻病毒 C 受体）；ionocyte 的判别轴是 `CXCR4`/`MC1R` —— 见 [[lung_respiratory_virus_receptor_mapping]] [r1]。
- **vs 免疫细胞（`CXCR4+` 陷阱）**: `CXCR4` 在免疫细胞中广泛表达；**ionocyte 的「唯一非免疫 + 趋化因子受体」表述只在「排除免疫群体后」成立**，不得据 `CXCR4+` 单独判型[r1]。
- **vs [[airway_tuft_cell]]**: tuft 为 `Trpm5+ Gnat3+ Il25+ Tslp+`（化学感受 / Type-2 警报素）；ionocyte **明确 `-Gnat3`**[r2] 且不携带味觉受体库。两者同为 basal 直接产出的稀有群，但判型轴完全不重叠[r1,r2]。
- **vs neuroendocrine（小鼠侧 `-Chga` 门控）**: ionocyte **`-Chga`**[r2]；NE 为 `Ascl1+ Chga+`。经 CD81 分选或 `Chga` 抗体富集的组分不含 ionocyte[r2]。
- **vs [[airway_hillock_krt13_squamous]]**: hillock 为 `Krt4+ Krt13+` 鳞状模块；ionocyte **`-Trp63`**[r2] 且不表达 `Krt13`[r2]。
- **vs [[airway_goblet1_tff2_muc5b]]**: goblet-1 以 `Tff2+` 判别；ionocyte 为 **`-Tff2`**（但可 `+Tff1`，故 **`Tff1` 不可作 ionocyte 特异 marker**）[r2]。
- **两个「Cftr 低/高」陷阱**: ① `Cftr` 在 ciliated 仅占 1.5% 转录本 —— **`Cftr+` 不等于 ionocyte**；② 人支气管中散在 basal/secretory 亦有低水平 `CFTR`[r2]。判型须以 `FOXI1`/`ASCL3` 共表达 + `ATP6V0D2` 蛋白为准。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r2] Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., Yuan, F., Chen, S., Leung, H. M., Villoria, J., Rogel, N., Burgin, G., Tsankov, A. M., Waghray, A., Slyper, M., Waldman, J., Nguyen, L., Dionne, D., Rozenblatt-Rosen, O., ... & Rajagopal, J. (2018). A revised airway epithelial hierarchy includes CFTR-expressing ionocytes. Nature, 560(7718), 319-324. 10.1038/s41586-018-0393-7 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **丰度口径的两说（并非矛盾）**：`0.01%`（人**全部肺细胞**，Travaglini 2020）[r1] 与 `0.39–0.42%`（小鼠**气道上皮**内）[r2] 分母不同；跨文献比较时**必须先对齐分母**（all lung cells vs airway epithelium），不得互相引用为「同一群体的丰度」。
- **分子定义的层级（[r2] 补充）**：`Foxi1`（master TF）→ `Ascl3` → `Cftr`；`Foxi1-KO` 使 `Ascl3` −96.3%、`Cftr` −87.6%，而 `Ascl3-KO` 为中等幅度效应 —— 即 **Foxi1 在上游，Ascl3 影响 Cftr 但不决定谱系命运**（`Trp63`/`Scgb1a1`/`Foxj1` 不变）[r2]。
- **V-ATPase 轴**：`Atp6v1c2` 与 `Atp6v0d2` 为质子泵亚基，后者**蛋白层面免疫反应性**是本文提供的少数 ionocyte 蛋白判据之一（`anti-ATP6v0d2`）[r2]。
- **`Cochlin` 的功能注释级别**：本文记为分泌型抗菌蛋白，**证据为表达富集**，未做 ionocyte 来源 Cochlin 的抗菌功能实验[r2]。
- **`Sox2` / `Ttf1(Nkx2-1)` 为 pan-airway 标记**，**不具 ionocyte 判别力**（basal/club/ciliated 亦表达），只可用于确认气道上皮身份[r2]。
- **生理表型的解读边界**：Foxi1-KO 小鼠的 **ASL 深度与 pH 未见改变**，而黏液粘度/反射强度/CBF 升高、ΔIeq 增大；作者明确将 ΔIeq 归为**代偿性**（类似 *Cftr* 突变小鼠的 forskolin 代偿电流），且自陈 **`CFTRinh-172` 敏感 ΔIeq 可能低估真实抑制剂敏感电流**（平台未达稳态）[r2]。**CF 患者真实的 `CFTR` 转录本模式仍未定**[r2]。
- **人–鼠丰度不等的解释（待解）**：人 `FOXI1+ASCL3+CFTR+` 占导电气道上皮 **0.5–1.5%**（FDR<10⁻¹⁰）[r2]，高于小鼠的 0.39–0.42%[r2]；可能反映平台/取样差异或真实物种差异，当前两值并行记录，勿取其一。
- **基因治疗相关的推论**：作者基于 ferret ALI 中 `Foxi1-TA` 即可造出 CFTR 抑制剂敏感 ΔIsc，提出 ionocyte 作为 CF **长寿细胞靶点** —— 属**提议性推论**，本文未提供长期谱系稳定性或体内持久性数据[r2]。
- **人肺图谱侧的证据状况（[r1]）**：ionocyte 在 Travaglini 2020 中以 `CXCR4+ MC1R+` 定义、未列入 27×12 或 21×15 疾病 culprit 提名；`CXCR4`/`MC1R` 与小鼠 `Foxi1`/`Ascl3` 两套 marker **互补而非替代**（前者提供表面可及性/激素靶向，后者提供谱系定义与 CFTR 定量）[r1,r2]。

- **`cl_id` 说明**：本页 `cl_id` 记为 `null` —— 本图谱未对该群给出 Cell Ontology 编号；`parent` 仍挂 `epithelial_cell`（`CL:0000066`）以表示上皮谱系归属。若后续本体（如 pulmonary ionocyte）稳定发布，应回填 `cl_id` 而非新建兄弟页[r1]。
- **只用 2 个 marker 的原因**：0.01% 的细胞数使统计学上稳定的特异 marker 极少；本图谱的**约 200 个最优 marker 面板**与**膜蛋白编目**是补充判据（后者是纯化/靶向的唯一可行路径）[r1]。
- **不可用「未检出」作阴性**：稀有类型在 10x 通道中整簇丢失是常态；比对不同数据集时须先确认细胞数与测序深度 —— 见 [[scrna_10x_3p]] [r1]。
- **平台**：10x Chromium 3′（通量）+ Smart-seq2（深度）；本图谱**不做批次校正**，解离诱导基因、核糖体/线粒体与 ambient RNA 在簇分辨率中被屏蔽 —— 见 [[human_lung_cell_atlas_travaglini2020]] [r1]。
- **未捕获的同稀有类型**：tuft cell（疾病相关）、神经元与胶质、eosinophil 在本图谱**未回收**；ionocyte 是**唯一**被成功回收的 0.01% 级稀有群体[r1]。