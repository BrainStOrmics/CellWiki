---
id: nk_cd56dim_cd16hi_cytotoxic
type: cell_identity
granularity: cell_type
title: CD56dim CD16hi Cytotoxic NK Cell Compartment
aliases: [CD56dim CD16+, CD56dim CD16hi NK, c1-IL-32, c2-CX3CR1, c4-NFKBIA, c5-MKI67, c6-DNAJB1, c7-NR4A3, c8-KLRC2, FCGR3Ahi NK]
cl_id: CL:0000623
parent: nk_cell
confused_with: [nk_cd56bright_cd16low, nk_cd56bright_cd16hi_transitional, nk_tank_dnajb1_hsp40, nk_klrc2_adaptive_mhc2, cd8_temra]
core_signature:
  rna:
    pos: [FCGR3A, PRF1, GZMB, GZMA, GZMH, B3GAT1]
    lo: [NCAM1, GZMK]
    neg: [CD3D, CD3E, TRAC]
  protein:
    pos: [CD56, CD16]
    neg: [CD3]
---

# CD56dim CD16hi Cytotoxic NK Cell Compartment

> 成熟细胞毒性 NK 隔室：`FCGR3A(CD16)hi`、`NCAM1(CD56)dim`，以 `PRF1`/`GZMB`/`GZMA`/`GZMH` 高表达与 KIR 家族、`B3GAT1`(CD57) 获得为特征，是 pan-cancer 浸润 NK 的主体。

## Contexts

### Homo sapiens · Pan-cancer (multi-tissue, Tang 2023 atlas)
- **RNA** (`10x 5' scRNA-seq`, 160,011 NK cells / 716 patients / 24 cancer types): +FCGR3A[r1], hi:PRF1[r1], hi:GZMB[r1], +GZMA[r1], +GZMH[r1], lo:NCAM1[r1], -CD3D[r1], -CD3G[r1], -CD3E[r1]
- **成熟标志**：成熟亚群表达 KIR 家族、`FCGR3A` 与 `B3GAT1`(CD57)[r1]。
- **隔室相对式**：`GZMK` 属 CD56bright CD16lo 隔室独占，本隔室以 `GZMA`/`GZMB`/`GZMH`/`PRF1` 主导[r1]。
- **互作能力**：CellPhoneDB 置换检验显示，髓系细胞（除肥大细胞外**全部**髓系）是本隔室最强的互作伙伴，强度超过 T 细胞[r1]。见 [[lamp3_dc_il15_nectin2_nk_support_axis]]。

### Homo sapiens · Tumor / Adjacent non-tumor / Blood (pan-cancer)
- **RNA** (`scRNA`): *inherits Pan-cancer (multi-tissue, Tang 2023 atlas)*
- **癌种偏好**：CD56dim CD16hi 富集的癌种为肾癌与肺癌[r1]。
- **肿瘤 vs 癌旁方向（成对样本）**：肺与肾中 dim 群体在肿瘤内**减少**；乳腺与食管呈**优势反转**；结直肠呈**镜像对称**组成[r1]。
- **外周血偏离**：患者血 NK 相对健康供者偏离显著，且 CD56dim CD16hi **比 CD56bright CD16lo 偏离更大**，存在癌种特异的组成位移（如 `c3-CCL3` 在结直肠/HNSCC/肾/HCC 扩张）[r1]。
- **发育轴**：`KIT`hi `IL7R`hi 前体（CD56bright 端）→ `CD160` 获得 → KIR/`FCGR3A`/CD57 获得；肿瘤内可**同时**存在多个发育态，说明迁移与成熟解耦[r1]。
- **迁移 vs 驻留**：本隔室内 `RGS1`+ 者即组织浸润 NK，`RGS1` 与 `KLF2`/`SELL` 负相关[r1]。见 [[rgs1_tissue_infiltrating_nk_marker]]。

## Subset Index（本隔室 9 个亚群，Tang 2023）

已单独建页的分化状态（`parent` 均指向本页）：

| 簇标签 | cell_identity | 关键特征 |
|---|---|---|
| c2-CX3CR1 | [[nk_cx3cr1_tissue_enriched]] | 胰腺/乳腺/黑色素瘤富集[r1] |
| c4-NFKBIA | [[nk_nfkbia_inflammatory]] | 炎症评分最高，`CCL3`/`CCL4`/`CCL4L2`hi[r1] |
| c5-MKI67 | [[nk_proliferative_mki67]] | 增殖态（`MKI67`, `STMN1`）[r1] |
| c6-DNAJB1 | [[nk_tank_dnajb1_hsp40]] | 应激高/细胞毒低的肿瘤相关 NK（TaNK）[r1] |
| c7-NR4A3 | [[nk_nr4a3_adjacent_cytotoxic]] | 癌旁富集、细胞毒最高、`NR4A2`/`NR4A3`hi[r1] |
| c8-KLRC2 | [[nk_klrc2_adaptive_mhc2]] | `KLRC2`(NKG2C)hi 适应性 NK，`LAG3`/`TIGIT`、MHC-II+[r1] |

其余簇（`c1-IL-32` 及其余未命名簇）目前仅收入本页 `aliases` 与 [[pan_cancer_nk_atlas_tang2023]] 的 roster，尚无独立页。

## Distinguishing

- **vs [[nk_cd56bright_cd16low]]**: 判据为 `FCGR3A`hi + KIR/`B3GAT1` + `PRF1`/`GZMB` 高，且**不表达** `GZMK`；后者 `NCAM1`hi、`KIT`/`IL7R`/`KLRC1` 高[r1]。
- **vs [[nk_cd56bright_cd16hi_transitional]]**: 过渡态虽已 `FCGR3A`hi，但激活/抑制性受体评分**最低**且转录组居中，需按受体评分与成熟标志综合排除[r1]。
- **vs [[nk_tank_dnajb1_hsp40]]**: TaNK 是本隔室内部（`c6-DNAJB1`）的**终末**状态，`GZMB`/perforin 低、`DNAJB1`/`HSPA1A` 高；不可把低细胞毒直接判为「非本隔室」[r1]。
- **vs [[cd8_temra]]**: 共享 `PRF1`/`GZMB`/`B3GAT1`(CD57) 与 `FCGR3A`，须以 `-CD3D/-CD3E/-TRAC`（蛋白 `-CD3`）严格排除 T 谱系[r1]。

## Annotation Pitfalls

- **计算门控而非分选**：NK 定义为 `CD3-` 且 `NCAM1+` **或** `KLRF1+`；作者优先用 `KLRF1`(NKp80) 而非 `EOMES`（与 T 共享）与 `ILC1` 区分[r1]。详见 [[computational_cell_gating_scrna]]。
- **`NCAM1` 低 ≠ 非 NK**：本隔室常规为 `NCAM1`dim，若仅以 `NCAM1` 阳性率排序会系统性漏掉 dim 隔室，须以 `KLRF1`/`FCGR3A` 补足[r1]。
- **隔室标签在肿瘤内的可解释性**：肿瘤内部同时存在多种发育态，因此「肿瘤中 dim 减少」这一群体 Delta 不等价于「肿瘤中成熟停滞」；两者须分开引用[r1]。
- **`GZMK` 与 5' 化学**：`GZMK` 的隔室独占性基于 10x 5' v3 数据，跨平台（3' 或 Smart-seq）比较时先核对检测灵敏度[r1]。
- **数据整合偏置**：BBKNN 以 `patient` 为 batch_key（40 PCs）整合后再做两轮 Leiden（res 1.0 → 0.6），亚群边界受此分辨率选择影响（见 [[bbknn_batch_integration]]）[r1]。

## References

- [r1] Tang, F., Li, J., Qi, L., Liu, C., Wang, Y., Chen, Y., ... & Zhang, Z. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell, 186(19), 4235-4251. | year: 2023 | if: 45.5 | weight: 44

## Notes

- 本页为**隔室级** cell_identity；隔室内状态差异显著（炎症/增殖/应激/细胞毒/适应性），按 schema 规则拆为独立 `cell_state` 子页并以 `parent` 挂接（见上表）。
- 参考上下文：[[pan_cancer_nk_atlas_tang2023]]。
- **作者自陈 caveat**：所述髓系互作结论来自 CellPhoneDB 的**预测性** LR 置换检验，非功能验证；仅 LAMP3⁺ DC 轴有 mIF/flow 佐证[r1]。