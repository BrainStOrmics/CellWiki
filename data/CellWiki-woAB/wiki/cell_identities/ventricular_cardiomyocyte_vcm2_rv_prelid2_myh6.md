---
id: ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte vCM2 — RV-Enriched PRELID2hi MYH6-high State (CDH13+; 39.9% RV vs 9.1% LV)
aliases: [vCM2, vCM2 (RV-enriched), Ventricular CM cluster 2, PRELID2hi ventricular cardiomyocyte, RV-enriched ventricular cardiomyocyte]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [ventricular_cardiomyocyte_vcm1_lv_enriched, atrial_cardiomyocyte]
core_signature:
  rna:
    pos: [PRELID2, MYH6, CDH13, MYH7, MYL2, IRX3, IRX5, IRX6, HEY2, TTN, MYBPC3, TNNT2, RYR2, PLN, SLC8A1]
---

# Ventricular Cardiomyocyte vCM2 — RV-Enriched PRELID2hi MYH6-high State

> 心室心肌细胞的**右心室偏好状态**：`PRELID2^hi`（**smFISH 验证**）[r1]、vCM 各簇中 `MYH6` 表达最高[r1]、`+CDH13`[r1]，同时在核计数上呈右室优势（**39.9% RV vs 9.1% LV**）[r1]。被作者与**第二心区（second heart field）**来源的腔室不对称性相联系[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — RV free wall, with LV comparison)
- **RNA** (`snRNA`, 10x 3'): hi:PRELID2[r1], hi:MYH6[r1], +CDH13[r1], +MYH7[r1], +MYL2[r1], +IRX3[r1], +IRX5[r1], +IRX6[r1], +HEY2[r1]
- **RNA** (`snRNA`, inherited pan-CM sarcomere–calcium program): +TTN[r1], +MYBPC3[r1], +TNNT2[r1], +RYR2[r1], +PLN[r1], +SLC8A1[r1]
- **Protein/RNA in situ** (`multiplex smFISH`, RNAscope v2, FFPE): `PRELID2` mRNA 信号确认该状态存在（本图谱 40+ 靶标验证面板之一）[r1]
- **Regional distribution** (`snRNA`, nuclei-based): **39.9% 来自 RV vs 9.1% 来自 LV**[r1] —— 与 vCM1 的方向正好相反（vCM1: 63.9% LV vs 36.7% RV，见 [[ventricular_cardiomyocyte_vcm1_lv_enriched]]）
- **Recovery** (`snRNA` only): 液滴 scRNA-seq 不含 CM（见 [[cd45_enrichment_cardiac_scrnaseq_workflow]]）[r1]
- **Developmental-origin inference** (**推断**): 右室优势 + 与心房 aCM2/aCM3 共享的 second-heart-field 签名被作者归入第二心区衍生程序[r1]；未做谱系追踪验证
- **Spatial** (`Visium`): 心室壁斑点共现用于验证配体–受体对，但不用于区分 vCM 亚状态[r1]

## Distinguishing

- **vs [[ventricular_cardiomyocyte_vcm1_lv_enriched]]**: vCM1 = LV 优势（63.9% LV / 36.7% RV）+ `MYH7` 主导；vCM2 = RV 优势（39.9% RV / 9.1% LV）+ `MYH6` 最高 + `PRELID2^hi` + `CDH13+`[r1]。**判别顺序**：① 区域比例（最稳健）；② `PRELID2`（smFISH 可独立验证）；③ `MYH6` 相对量。
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: vCM3 为 `CNN1+ MYH9+ NEXN+` + 应力 `ANKRD1 FHL1 XIRP1/2 DUSP27`[r1]，无 RV 优势描述。
- **vs [[ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload]]**: vCM4 为线粒体氧化磷酸化态（`NDUFB11 NDUFA4 COX7C COX5B`；`CRYAB^hi PLN^hi`）[r1]。
- **vs [[ventricular_cardiomyocyte_vcm5_conduction_like]]**: vCM5（~1%）为 `EBF2 SOX5 EBF1 KCNAB1` 类传导程序[r1]。
- **vs [[atrial_cardiomyocyte]]**: 心房程序 `ALDH1A2+ ROR2+ SYNPR+` 与心室 `MYL2+ IRX3/5/6+ HEY2+` 互斥[r1]；**注意 RV 富集不等于心房**，两者不可互推。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **`PRELID2` 是本图谱中少数经 smFISH 独立验证的心室亚状态 marker**[r1] —— 当 snRNA 与蛋白/原位证据需要交叉确认时优先用它，而不是 `MYH6`。
- **`MYH6`/`MYH7` 的「最高」是簇间相对量**（snRNA 核内读数），非绝对拷贝数；3' 短读长对高丰度肌节转录本易饱和，跨簇比较须按同一归一化口径。
- **39.9% / 9.1% 是区域取样占比**：采样覆盖 RV free wall 与 LV free wall/apex/septum，且每腔室取样面积不等；引用时必须标注分母。
- 状态级粒度（`granularity: cell_state`）：与 vCM1/vCM3/vCM4/vCM5 共享泛心室门控，仅靠区域偏好与相对表达量区分（见 [[ventricular_cardiomyocyte]]）。
- 采样 caveat（作者自陈）：完整传导系统、乳头肌与瓣膜未被充分采样[r1]。