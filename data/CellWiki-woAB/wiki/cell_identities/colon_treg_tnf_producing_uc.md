---
id: colon_treg_tnf_producing_uc
type: cell_identity
granularity: cell_state
title: TNF+ Activated Colonic Treg (1% -> >14% of Total Colonic TNF in UC; Retains FOXP3/CTLA4/IL10)
aliases: [Treg_activated, TNF+ Treg, TNF+ activated colonic Treg, Treg TNFRSF4+ TNFRSF18+, colonic activated Treg]
cl_id: CL:0000815
parent: cd4_treg
confused_with: [cd4_treg, cd4_t_cell, colon_cd8_il17_t_cell_cd4_coexpressing, cd8_t_cell]
core_signature:
  rna:
    pos: [FOXP3, CTLA4, IL10, TNF, TNFRSF4, TNFRSF18, IL2RA]
    neg: [CD8A, CD8B]
  protein:
    pos: [CD4, CD25, OX40, GITR]
    neg: [CD8]
  chromatin:
    motifs: [FOXP3]
---

# TNF+ Activated Colonic Treg

> 结肠黏膜内**产生 TNF 的活化态调节性 T 细胞**：Treg 在 UC 中**扩增**，且其在结肠总 TNF 中的**贡献份额从健康约 1% 升至炎症 >14%**，成为**仅次于活化 CD4⁺ Foshi T 细胞的第二大 TNF 来源**；尽管产出促炎因子，该群**仍保留 `FOXP3`/`CTLA4`/`IL10`**（未丧失 Treg 身份程序）[r1]。

## Contexts

### Homo sapiens · Colon (Ulcerative Colitis / inflamed)
- **RNA** (`10x 3' droplet scRNA-seq`, EPI/LP 分选、配对活检): Treg 总体比例**升高**[r1]; 活化态由 **`+TNFRSF4(TNFRSF4/OX40)` + `+TNFRSF18(GITR)`** 共表达判别（本图谱唯二由 sub-clustering 得到有信息量分层的轴之一）[r1]
- **TNF 输出份额**: Treg 来源的 `TNF` **从健康 ~1% 升至炎症 >14%** 的结肠总 TNF；排名**第二**，仅次于**活化 CD4⁺ Foshi T 细胞**[r1]
- **身份程序保留**: `+FOXP3`, `+CTLA4`, `+IL10` 与 `+TNF` 共表达 → **功能输出与谱系身份解耦**（不因产 TNF 而转为 Tconv）[r1]
- **In situ validation**: TNF⁺ Treg 的存在与定位经原位杂交（RNAscope 类）验证 [r1]
- **Correlates**: 上皮侧 `IL18` 在炎症中上调，并与 **Treg 比例及 `IL18R1+` Treg** 相关（ρ=0.68）—— 提示上皮 IL-18 → Treg 轴 [r1]（见 [[colonic_receptor_ligand_compartment_rewiring_uc]]）
- **Checkpoint context**: 广谱 T 细胞共刺激/共抑制检查点（含 `TNFRSF4`/`TNFRSF18` 所在家族）在 UC 中整体诱导 [r1]

### Homo sapiens · Colon (Ulcerative Colitis / non-inflamed)
- **Δ vs inflamed**: 差异表达签名在**内镜下正常**的 UC 活检中与炎症活检高度相似 —— 见 [[uc_non_inflamed_inflamed_transcriptional_equivalence]]；因此活化 Treg 签名**不应**以「内镜下正常」判为缺席 [r1]

### Homo sapiens · Colon (healthy / homeostasis)
- **Baseline**: Treg 在稳态结肠 LP 占比低；Treg 对结肠总 `TNF` 的贡献约 **1%**（`TNF` 基线最高者为 CD8⁺ LP T 细胞与活化 CD4⁺ Foshi T 细胞）[r1]

## Distinguishing

- **vs [[cd4_treg]]（通用 Treg 锚点）**: 共享 `+FOXP3/+IL2RA(CD25)/+CTLA4/-CD8A`；本页的**新增判据**是 `+TNFRSF4/+TNFRSF18` 活化态 + `+TNF` 输出 + 疾病语境（UC 炎症）[r1]。
- **vs [[cd4_t_cell]]（活化常规 CD4 T / Foshi）**: 活化 CD4⁺ T 亦可短暂表达 `FOXP3` 与 `IL2RA`；此处以**持续 `+FOXP3` + `+CTLA4` + `+IL10`** 与 `-CD8A` 维持 Treg 身份，并注意 Foshi T 是**第一大** TNF 来源、不是本页 [r1]。
- **vs [[colon_cd8_il17_t_cell_cd4_coexpressing]]**: 后者为 `+CD8A/+IL17A` 且 **66% 共表达 CD4**；本页为 `-CD8A/-CD8B` 的 CD4⁺ Treg 谱系。注意 IL-17 与 TNF 可在同一病灶共存，但**不可**据 CD4 单阳性判为 Treg [r1]。
- **vs 其他 CD4⁺ TNF⁺ 群**: TNF⁺ 在活化的 CD4⁺ Foshi T 细胞中亦高；区分靠 `TNFRSF4/TNFRSF18` + `FOXP3` + `IL10`，不能单凭 `+TNF` 判型 [r1]。

## Annotation Pitfalls

- **「产 TNF」≠「促炎身份转换」**: 论文明确 TNF⁺ Treg **仍保留** `FOXP3/CTLA4/IL10`；不得把该群写成「Treg 转变为效应 T 细胞」或「Treg 失稳（fragility）」的直接证据 [r1]。
- **「1% → >14%」是份额统计，不是细胞频率**: 该数值是**Treg 来源 TNF 占结肠总 TNF 的比例**（转录本份额），不是 Treg 占 LP 细胞的比例，也不是 TNF⁺ 细胞在 Treg 中的百分比；两种口径混用会系统性夸大效应量 [r1]。
- **份额对总 TNF 分母敏感**: 炎症态总 TNF 由**活化 CD4⁺ Foshi T 细胞**主导；分母膨胀/收缩会改变 Treg 份额，须与「Treg 比例升高」这一独立读数分开记账 [r1]。
- **活化态判据依赖 sub-clustering 轴**: `TNFRSF4/TNFRSF18` 是本图谱**唯一**被报告为有信息量的 Treg 分层轴；`IL2RA` 在 10x 3′ 中虽稳健但不足以分辨 resting vs activated [r1]。
- **`TNF` 在 10x 3′ 上的检出受限**: `TNF` 转录本短寿命、易 dropout；纯转录本份额可能低估快速分泌型细胞的贡献，反之 ambient RNA 可致高估。作者 DE 模型做了 ambient RNA 校正，但**份额归因**本身仍为转录本级推断 [r1]。
- **原位验证是杂交而非蛋白共标**: 原位证据为 RNAscope 类信号，未提供 FOXP3/TNF 蛋白双标共定位定量 [r1]。
- **未回收细胞类型的连带限制**: 本图谱缺 pDC、中性粒细胞与黏膜下肠神经元；「第二大 TNF 来源」的排名**限于已回收的 51 个亚群**，不得外推为结肠全组织排名 [r1]。
- **无 `FOXP3_CNS2` 类表观证据**: 本图谱为纯转录组，无 scATAC；判断「真 Treg vs 瞬时 IL2RA⁺ 活化 T」时缺少染色质层判据，需按 [[cd4_treg]] 页的表观门控另行确认。

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, V., Herbst, R., Herman, J. S., Loader, J., ... & Regev, A. (2019). Intra- and Inter-cellular Rewiring of the Human Colon during Ulcerative Colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 谱系挂接：[[cd4_treg]]（`CL:0000815`）；上位锚点 [[cd4_t_cell]]。
- 语境页：[[smillie2019_ulcerative_colitis_colon_atlas]]；检测方案：[[colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019]]。
- 相关特征页：[[colonic_receptor_ligand_compartment_rewiring_uc]]（上皮 IL-18 → Treg 轴）、[[uc_non_inflamed_inflamed_transcriptional_equivalence]]。
- **`granularity: cell_state` 的理由**：本页是 [[cd4_treg]] 在 UC 炎症语境下的**活化状态**（`TNFRSF4+ TNFRSF18+ TNF+`），不是新谱系；稳态结肠 Treg 不具备该活化签名 [r1]。