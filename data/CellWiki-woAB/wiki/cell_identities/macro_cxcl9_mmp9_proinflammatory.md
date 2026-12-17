---
id: macro_cxcl9_mmp9_proinflammatory
type: cell_identity
granularity: cell_state
title: Proinflammatory Mφ-MMP9 / Mφ-CCL2 TAM (CXCL9+ CXCL10+ PLA2G2D+ MMP9+)
aliases: [Mφ-MMP9, Mph-MMP9, Mφ-CCL2, Mph-CCL2, TAM-MMP9, TAM-CCL2, CXCL9+ proinflammatory TAM]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_spp1_trem2_suppressive_tnbc, macro_c1qc_phagocytic, spp1_macrophage, macro_cxcl10_tumor_restricted, monocyte]
core_signature:
  rna:
    pos: [CXCL9, CXCL10, PLA2G2D, MMP9, IL2RG, CD68]
    neg: [SPP1, TREM2, CD3E, MS4A1]
  protein:
    pos: [CD68, MMP9]
---

# Proinflammatory Mφ-MMP9 / Mφ-CCL2 TAM (CXCL9+ CXCL10+ PLA2G2D+ MMP9+)

> TNBC 肿瘤浸液中**促炎型**肿瘤相关巨噬细胞：`CXCL9+ CXCL10+ CXCL11+`（Mφ-CCL2）或 `MMP9+ PLA2G2D+`（Mφ-MMP9）。基线丰度预测抗 PD-L1 + 紫杉醇应答；**紫杉醇会选择性耗竭这一群体**，是化疗-免疫联合疗效受损的候选机制。

## Contexts

### Homo sapiens · Breast (TNBC / anti-PD-L1 + paclitaxel)
- **RNA** (`10x 5' scRNA-seq`): +CXCL9[r1], +CXCL10[r1], +PLA2G2D[r1], +MMP9[r1], +IL2RG[r1], +CD68[r1], -SPP1[r1], -TREM2[r1]
- **Sub-pole A — Mφ-MMP9 (`促炎`)**: `PLA2G2D`、`IL2RG`、`CXCL9` 高；与 [[cd8_t_cxcl13_exhausted_effector]] 丰度**相关 R ≈ 0.9**[r1]
- **Sub-pole B — Mφ-CCL2 (`促炎`)**: `CXCL9`、`CXCL10`、`CXCL11` 高；与 [[cd4_t_cxcl13_th1_tfh_mixed]] 丰度相关 **R = 0.78**（对应 `CXCR3–CXCL9/10/11` 回路）[r1]
- **Baseline response association (Pi)**: 基线促炎 TAM 丰度高 → 联合治疗应答良好（正向 Pi）[r1]
- **Response enrichment**: **应答者**肿瘤巨噬细胞以 `CXCL9/MMP9/PLA2G2D` 表达为主[r1]
- **NicheNet 上游推断**: 促炎 TAM 中的 `CXCL9`/`CXCL10` 被链接至 **IFNG** 与 **TNF** 上游 → 该表型是活跃抗肿瘤免疫「塑造」的结果而非固有来源[r1]
- **Peripheral correspondence**: 应答者的血髓系（主要为单核细胞）富集 `CD74` 与 HLA class II，与促炎 TAM 方向一致（对应外周 MHC-II 签名）[r1]
- **Treatment dynamics** (`紫杉醇主导`): 紫杉醇**选择性耗竭**应答者中的促炎 Mφ（`CCL2`、`MMP9` 亚群）；atezolizumab 对巨噬细胞影响甚微 → 提出「紫杉醇可能使 TME 向免疫抑制偏斜」（见 [[paclitaxel_immunosuppressive_tam_shift]]）[r1]
- **Biomarker**: `MMP9` 签名治疗前 **AUC 0.60**；`CXCL9`/`UBD` AUC 0.55；`CXCL11`/`PLA2G2D` AUC 0.50[r1]
- **In situ validation** (`multiplex IF`): 应答者 `CD68+ MMP9+` 细胞升高（**p = 9e-04**）[r1]

## Distinguishing

- **vs [[macro_spp1_trem2_suppressive_tnbc]]**: 对立极 —— 本簇 `+CXCL9/+MMP9/+PLA2G2D`、基线**高 = 应答**；抑制极 `+SPP1/+TREM2/+FN1/+C3`、基线**高 = 不应答**（负向 Pi）[r1]。
- **vs [[spp1_macrophage]]**: 该页为 CRC 语境的 `SPP1/MMP9`-high TAM（含 `MMP9` 但以 `SPP1/APOC1/VEGFA` 定义、NMF4 负荷、负向疗效方向）；本簇以 `CXCL9/CXCL10` 促炎轴定义、`SPP1`-low，且疗效方向相反 → **同名 `MMP9` 不等于同一状态**，须按 `CXCL9` 与 `SPP1` 拆分[r1]。
- **vs [[macro_c1qc_phagocytic]]**: CRC 的 `c53_Mph-C1QC` 同为 `+CXCL9/+CXCL10` 促炎极但以 `C1Q` 吞噬程序标记；本簇为 TNBC 语境、以 `MMP9/PLA2G2D/IL2RG` 叠加，且同队列中未见 `C1QC` 主导定义[r1]。
- **vs [[macro_cxcl10_tumor_restricted]]**: 该页为**患者限制性**、囊性病变相关的 `CXCL10+` 巨噬细胞（胰腺）；本簇为患者间共享的促炎 TAM 池，也不是囊性区域特异[r1]。
- **vs [[monocyte]]**: 单核细胞 `+CD14/+LYZ/+S100A8`；本簇以 `CD68` 与成熟巨噬程序为主[r1]。
- **M1/M2 二分不适用**: 队列明确观察到肿瘤内巨噬细胞**同时共表达 M1 与 M2 标志**；判读本簇应使用具体基因程序而非 M1/M2 标签[r1]。

## Annotation Pitfalls

- **`MMP9` 在肿瘤/成纤维细胞中亦高表达**（ambient 与真实表达混杂，见 [[ambient_rna_contamination]]），须以 `+CD68` 共控[r1]。
- **`Mφ-CCL2` 的命名误导**: 该亚群以 `CXCL9/CXCL10/CXCL11` 为标志、非以 `CCL2` 为主；不要以 CCL2 单基因做门控[r1]。
- **AUC 0.50–0.60 仅属弱判别**: `CXCL11/PLA2G2D` 的 AUC 0.50 等同随机；不得当作单一生物标志物使用；`CXCL13`（AUC 0.80）的判别力不可外推到本簇[r1]。
- **IF 的 `CD68+MMP9+` 双标非本簇专属**: 该双标亦可能捕获其他含 `MMP9` 的巨噬状态；p=9e-04 为应答者富集检验[r1]。
- **`CD68+MMP9+` 与 `CXCL9+CXCL10+` 为不同亚群**: 论文将 `Mφ-MMP9` 与 `Mφ-CCL2` 分为两簇并挂到不同 CD4/CD8 相关轴上；合称「促炎 TAM」时须注明是哪一亚极[r1]。
- **NicheNet/TNF-IFNG 链接是配体-靶基因推断**: 无 IFN-γ 阻断或体外刺激实验，不能反向读作本簇「由 IFN-γ/h TNF 派生」的因果结论[r1]。
- **「紫杉醇使 TME 免疫抑制」是假设级推论**: 基于巨噬比例方向改变，与 IMpassion130 vs IMpassion131 临床差异的关联仅为机制假说，作者未做因果验证（见 [[paclitaxel_immunosuppressive_tam_shift]]）[r1]。
- **时间点与疗效判定**: 单一 4 周 on-treatment 时间点、8 周判定疗效、类固醇预处理混杂[r1]。
- **`MMP9`/`CXCL9` 签名 AUC 来自 bulk 层面**，与单细胞簇比例不是同一统计量[r1]。

## References

- [r1] Zhang, Y., et al. (2021). Single-cell analyses reveal key immune cell subsets associated with response to PD-L1 blockade in triple-negative breast cancer. Cancer Cell. 10.1016/j.ccell.2021.09.010 | year: 2021 | if: 48.8 | weight: 46.3

## Notes

- 谱系挂接：[[macrophage]]；队列语境 [[tnbc_pd_l1_paclitaxel_zhang2021]]。
- 关联特征页：[[cxcl13_t_bcell_tam_tls_circuit]]、[[pi_ti_response_index_axis]]、[[paclitaxel_immunosuppressive_tam_shift]]。
- 对立极：[[macro_spp1_trem2_suppressive_tnbc]]（抑制性 TAM，非应答者富集）。