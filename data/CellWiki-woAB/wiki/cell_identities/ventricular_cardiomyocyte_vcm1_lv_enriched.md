---
id: ventricular_cardiomyocyte_vcm1_lv_enriched
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte vCM1 — LV-Enriched State (MYH7+ MYL2+ IRX3/5/6+ HEY2+ MASP1+ PRDM16+ PCDH7+ SMYD2+; 63.9% LV vs 36.7% RV)
aliases: [vCM1, vCM1 (LV-enriched), Ventricular CM cluster 1, LV-enriched ventricular cardiomyocyte]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6, atrial_cardiomyocyte]
core_signature:
  rna:
    pos: [MYH7, MYL2, IRX3, IRX5, IRX6, HEY2, MASP1, PRDM16, PCDH7, SMYD2, TTN, MYBPC3, TNNT2, RYR2, PLN, SLC8A1]
---

# Ventricular Cardiomyocyte vCM1 — LV-Enriched State

> 心室心肌细胞的**左心室主状态**：完整携带泛心室 patterning TF（`IRX3/IRX5/IRX6+ HEY2+`）与 `MYH7+ MYL2+ MASP1+ PRDM16+ PCDH7+ SMYD2+`，并在区域分布上呈左室优势（63.9% LV vs 36.7% RV）[r1]。作者把该状态与**第一心区（first heart field）**来源相联系[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — LV free wall / apex / septum)
- **RNA** (`snRNA`, 10x 3'): +MYH7[r1], +MYL2[r1], +IRX3[r1], +IRX5[r1], +IRX6[r1], +HEY2[r1], +MASP1[r1], +PRDM16[r1], +PCDH7[r1], +SMYD2[r1]
- **RNA** (`snRNA`, inherited pan-CM sarcomere–calcium program): +TTN[r1], +MYBPC3[r1], +TNNT2[r1], +RYR2[r1], +PLN[r1], +SLC8A1[r1]
- **Regional distribution** (`snRNA`, nuclei-based): **63.9% 来自 LV vs 36.7% 来自 RV**[r1] —— 为 vCM 五状态中 LV 偏好最强者
- **Recovery** (`snRNA` only): 液滴 scRNA-seq 因细胞尺寸（≥40 µm）完全排除 CM，本状态的分子与比例证据**全部来自 nuclear RNA**（见 [[cd45_enrichment_cardiac_scrnaseq_workflow]]）[r1]
- **Developmental-origin inference** (**推断**): 左室优势 + IRX/HEY2 心室 patterning 程序被作者归入第一心区衍生程序[r1]；未做谱系追踪验证
- **Sex difference** (`snRNA`, ventricles, 全 vCM 层面): 女性心室 vCM 占 56±9% vs 男性 47±11%（P=0.03）→ 间接约束本状态在女性心室中的绝对体量（见 [[cardiac_vcm_fb_abundance_anticorrelation_sex_difference]]）[r1]
- **Spatial** (`Visium`): 本状态所在的心室心肌层与 FB/EC 斑点共定位；CM 与 FB 比例负相关（r=−0.8 女性 / −0.4 男性）[r1]

## Distinguishing

- **vs [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]]**: vCM2 为 **RV 富集**（39.9% RV vs 9.1% LV）、`PRELID2^hi`（smFISH 验证）、`MYH6` 最高、`+CDH13`[r1]；vCM1 则以 `MYH7`（而非 `MYH6`）主导且 `-PRELID2/-CDH13`。**腔室比例是最稳健的判别轴**，其次是 `MYH6/PRELID2` 相对量。
- **vs [[ventricular_cardiomyocyte_vcm3_smc_like_stress]]**: vCM3 上调 `MYH9 NEXN CNN1` 与应力基因 `ANKRD1 FHL1 XIRP1/2 DUSP27`[r1]；vCM1 无此应激/SMC-like 程序。
- **vs [[ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload]]**: vCM4 以线粒体氧化磷酸化基因 `NDUFB11 NDUFA4 COX7C COX5B` 与 `CRYAB^hi PLN^hi` 为标志[r1]。
- **vs [[ventricular_cardiomyocyte_vcm5_conduction_like]]**: vCM5（~1%）携带 `EBF2 SOX5 EBF1 KCNAB1` 类传导程序[r1]。
- **vs [[atrial_cardiomyocyte]]**: 心房程序为 `ALDH1A2+ ROR2+ SYNPR+`，与 vCM1 的 `MYL2+ IRX3/5/6+ HEY2+` 互斥[r1]。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **状态级粒度**（`granularity: cell_state`）：vCM1 与 vCM2–vCM5 在泛心室门控（`MYH7 MYL2 IRX3/5/6 HEY2 MASP1 PRDM16`）上**不可分**，其差异是区域偏好 + 相对表达量的**状态**差异（见 [[ventricular_cardiomyocyte]]）。因此仅用泛心室 panel 无法判别 vCM1。
- **63.9% / 36.7% 是核计数的区域占比**，不是 LV:RV 组织体积比校正后的细胞密度；两张供体心脏之间存在 56±9% vs 47±11%（女/男）级别的供体间方差[r1]。引用该数字时必须同时标注分母（LV vs RV 采样区域）。
- 该亚状态未被作者单列为 smFISH 验证靶点（`PRELID2`、`CNN1`、`FHL1`、`LINC001133` 等才是个别 smFISH 验证对象）[r1]，故本页门控仅基于 snRNA-seq。
- 采样 caveat：乳头肌、瓣膜与完整传导系统未被充分采样[r1]，LV 偏好性可能受限于取材区域（LV free wall + apex + septum）。