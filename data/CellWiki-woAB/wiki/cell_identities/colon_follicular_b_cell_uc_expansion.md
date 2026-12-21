---
id: colon_follicular_b_cell_uc_expansion
type: cell_identity
granularity: cell_state
title: Colonic Follicular (FO) B Cell — UC-Expanded While Plasma Cells Contract (IgG Class-Switching Induction)
aliases: [B GC, B follicle, follicular B cell, colon follicular B cell, LP B cell (follicular), B_BGC]
cl_id: CL:0000787
parent: b_cell
confused_with: [b_cell_bfoc_germinal_center_like, germinal_center_b_cell, b_memory_classical_txnip, plasma_cell, b_plasma_cell_ighg_mature, iga_plasma_cell]
core_signature:
  rna:
    pos: [MS4A1, CD79A, CXCR5, FAS, BCL6]
    lo: [SDC1, MZB1]
    neg: [IGHA1, CD3E]
---

# Colonic Follicular (FO) B Cell — UC-Expanded

> 结肠黏膜内**滤泡（follicular, FO）B 细胞**状态。在溃疡性结肠炎（UC）中，B 谱系内部发生**浆细胞 → 滤泡 B 细胞**的再分配：FO B 细胞**扩增**、浆细胞**收缩**，并在原位（in situ）验证；同时伴随 **IgA⁺/IgG⁺ 浆细胞比值下降**，提示**免疫球蛋白类转换（class-switch recombination）**方向性改变，以及 IgG 类转换/亲和力成熟相关基因上调 [r1]。

## Contexts

### Homo sapiens · Colon (Ulcerative Colitis / inflamed)
- **RNA** (`10x 3' droplet scRNA-seq`, EPI/LP 分选、配对非炎症/炎症活检): FO B 细胞比例**上升**，浆细胞比例**下降**（构成性比例检验 + 单变量比例检验均支持）[r1]
- **B 谱系内部结构**: 结肠 LP 的 B 谱系被解析为 **4 个亚群**；其中仅 **IgA⁺ vs IgG⁺ 浆细胞** 的二次聚类（sub-clustering）给出有信息量的分层 —— 作者自陈其余 B 系 sub-clustering 基本不可解释 [r1]
- **Isotype shift**: `IGHG1/IGHG2` 类转录本占比升高、`IGHA1/IGHA2` 相应下降 → **IgA⁺/IgG⁺ 浆细胞比值下降**，指示**向 IgG 的类转换**[r1]
- **Affinity maturation / CSR program**: IgG 类转换与亲和力成熟相关基因（如 `AICDA`、`IGHG1`、`MKI67`-linked GC 程序）在炎症状态上调 [r1]
- **In situ validation**: B 谱系由浆细胞向滤泡 B 细胞转移的变化经原位杂交（RNAscope 类）验证 [r1]
- **Network position**: 炎症组织的细胞–细胞互作网络（Ramilowski receptor–ligand）中 **B–T 细胞**互作模块在**炎症**状态显著富集（p<10⁻⁴），与炎症位点的淋巴聚集体形成一致 [r1]
- **Ligand–receptor link**: `CXCL12 → CXCR4(B 细胞侧)` 相关性成立（对应 B 细胞区室趋化招募）[r1]

### Homo sapiens · Colon (Ulcerative Colitis / non-inflamed)
- **Δ vs inflamed**: 差异表达签名在**非炎症**（内镜下正常）活检中与炎症活检高度相似 —— 见 [[uc_non_inflamed_inflamed_transcriptional_equivalence]][r1]
- **Interpretation**: B 系的重塑可能**先于或持续超出**内镜下可见的炎症，不应以「内镜下正常」判为 B 系未受累 [r1]

### Homo sapiens · Colon (healthy / homeostasis)
- **Baseline**: 稳态结肠 B 谱系以**浆细胞为主**（尤其 IgA⁺），FO B 细胞占比低；IgA⁺/IgG⁺ 比值高 [r1]

## Distinguishing

- **vs [[plasma_cell]] / [[b_plasma_cell_ighg_mature]]**: 浆细胞为 `+SDC1(CD138)/+MZB1/+XBP1/+PRDM1`、`-MS4A1`；本页 FO B 细胞保留 `+MS4A1(CD20)/+CD79A/+CXCR5`，`lo:SDC1`、`lo:MZB1`，且**不进入**终末分泌程序 [r1]。
- **vs [[germinal_center_b_cell]]**: 经典 GC B 细胞为 `MKI67+`、增殖主导；FO B 细胞以 `+CXCR5/+BCL6/+FAS` 滤泡程序定义，**不依赖 `MKI67`** 判型。本页在 UC 中被报告为**比例上升**，但其是否等同于 GC 反应仍需原位组织学确认（见 Annotation Pitfalls）。
- **vs [[b_cell_bfoc_germinal_center_like]] (Bfoc)**: Bfoc 页由 `MEF2B+ BCL6+ RGS13+ NEIL1+ CXCR5-hi` 定义于**乳腺肿瘤**语境；`RGS13/NEIL1` 为该队列特异性标记，**不得跨队列搬运**到结肠 [r1 本页]。
- **vs [[iga_plasma_cell]]**: IgA⁺ ASC 在稳态结肠占优、CCR10-high 黏膜归巢；UC 中其占比相对 IgG 侧**下降** —— 与本页「浆细胞收缩」是同一方向的两个读数。
- **vs [[b_memory_classical_txnip]]**: Bmem 以 `CD27` 定义、缺乏滤泡/GC 程序；本页以 `CXCR5/BCL6` 滤泡定位定义。

## Annotation Pitfalls

- **「FO B 扩增」是相对组成变化，不是绝对细胞数**: 结论来自 LP 组分的**比例/组成**比较（含 compositional 与单变量两种检验），未做组织体积归一化的绝对计数；不得读作「结肠 B 细胞总数增加」[r1]。
- **「浆细胞收缩」与 IgA⁺/IgG⁺ 比值下降是两个独立读数**: 前者为**比例方向**（FO B 升 / PC 降），后者为**同位比重排**（IgA 侧相对下降）。二者不可互相替代，也不可由其中一个推出另一个的绝对量 [r1]。
- **类转换（CSR）方向由转录/克隆推断**: 类转换证据为 Ig 转录本 isotype 占比 + 类转换/亲和力成熟基因表达；论文未做 BCR 克隆树重建以直接观察转换事件，`IgG3→IgG1` 式方向性属推断 [r1]。
- **Ig 转录本 ambient RNA**: `IGHG1`/`IGHA1` 丰度极高，ambient RNA 污染会使单细胞 isotype 判定偏向高分泌亚群；作者在差异表达建模中做了 ambient RNA 校正，但 **isotype 打分**本身仍易受污染影响 [r1]（参见 [[colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019]]）。
- **二次聚类只在一个轴上有信息量**: 「IgA⁺ vs IgG⁺ 血浆细胞」与「Treg 的 TNFRSF4/TNFRSF18 激活态」是本图谱中**唯二**由 sub-clustering 得到有意义分层的轴；FO B 细胞簇本身**未**经 sub-clustering 细分，勿虚构其亚层 [r1]。
- **EPI/LP 分选引入组成偏置**: 上皮（EPI）与固有层（LP）分别酶解分选，FO B 的回收率受 LP 分选效率影响；跨研究比较需先确认分选方案一致 [r1]。
- **原位验证的探针层面**: 原位验证为 RNAscope 类杂交信号，不是谱系示踪；不能据此判定 FO B 的来源或分化路径 [r1]。
- **缺失细胞类型**: 本图谱**未回收**浆细胞样 DC、中性粒细胞与黏膜下肠神经元；B/浆细胞区室结论不受此直接影响，但「B–T 互作模块」可能遗漏 pDC 侧的配体贡献 [r1]。

## References

- [r1] Smillie, C. S., Biton, M., Ordovas-Montanes, J., Sullivan, K. M., Burgin, G., Graham, D. B., Yu, V., Herbst, R., Herman, J. S., Loader, J., ... & Regev, A. (2019). Intra- and Inter-cellular Rewiring of the Human Colon during Ulcerative Colitis. Cell, 178(3), 714-730. 10.1016/j.cell.2019.06.029 | year: 2019 | if: 45.5 | weight: 42

## Notes

- 谱系挂接：[[b_cell]]（`CL:0000236`）；本体借用 `CL:0000787`（memory B cell 锚点）仅作层级参考，本页为**结肠黏膜滤泡 B 细胞状态**而非记忆 B 细胞。
- 语境页：[[smillie2019_ulcerative_colitis_colon_atlas]]；检测方案：[[colon_biopsy_epi_lp_fractionated_10x_scrna_smillie2019]]。
- 相关特征页：[[colonic_receptor_ligand_compartment_rewiring_uc]]（炎症态 B–T 模块）、[[uc_non_inflamed_inflamed_transcriptional_equivalence]]。
- **`granularity: cell_state` 的理由**：本页记录的是**疾病驱动**的 B 谱系再分配状态（UC 中扩增），而非一个独立的谱系层细胞类型；稳态下同一实体仅在结肠 LP 少量存在 [r1]。