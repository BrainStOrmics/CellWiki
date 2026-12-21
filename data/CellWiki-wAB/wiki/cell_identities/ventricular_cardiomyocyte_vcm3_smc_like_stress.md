---
id: ventricular_cardiomyocyte_vcm3_smc_like_stress
type: cell_identity
granularity: cell_state
title: Ventricular Cardiomyocyte vCM3 — SMC-Like / Retinoic-Acid-Responsive Stress State (MYH9+ NEXN+ CNN1+; ANKRD1+ FHL1+ XIRP1/2+ DUSP27+)
aliases: [vCM3, vCM3 (SMC-like), Ventricular CM cluster 3, SMC-like ventricular cardiomyocyte, retinoic-acid-responsive vCM]
cl_id: CL:0000746
parent: ventricular_cardiomyocyte
confused_with: [smooth_muscle_cell, ventricular_cardiomyocyte_vcm1_lv_enriched, atrial_cardiomyocyte_acm3_cnn1_second_heart_field]
core_signature:
  rna:
    pos: [CNN1, MYH9, NEXN, ANKRD1, FHL1, XIRP1, XIRP2, DUSP27, MYH7, MYL2, TTN, MYBPC3, TNNT2]
---

# Ventricular Cardiomyocyte vCM3 — SMC-Like / Retinoic-Acid-Responsive Stress State

> 心室心肌细胞中的**平滑肌样/应激状态**：共表达 SMC 相关收缩基因 `MYH9+ NEXN+ CNN1+` 与应激/机械转导基因 `ANKRD1+ FHL1+ XIRP1+ XIRP2+ DUSP27+`[r1]。其转录谱与心房 [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]]（`CNN1^hi`）高度相似，同属第二心区相关签名[r1]。`FHL1` 经 smFISH 验证[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — ventricular wall)
- **RNA** (`snRNA`, 10x 3'): +CNN1[r1], +MYH9[r1], +NEXN[r1], +ANKRD1[r1], +FHL1[r1], +XIRP1[r1], +XIRP2[r1], +DUSP27[r1]
- **RNA** (`snRNA`, inherited pan-ventricular/pan-CM program): +MYH7[r1], +MYL2[r1], +TTN[r1], +MYBPC3[r1], +TNNT2[r1]
- **Protein/RNA in situ** (`multiplex smFISH`, RNAscope v2, FFPE): `FHL1` 信号确认该状态存在[r1]
- **Programme note** (`snRNA`): SMC-like 收缩器基因与**视黄酸（retinoic acid）响应**程序共表达；同一签名亦见于心房 aCM3，被作者读作**第二心区（second heart field）**来源的跨腔室共享程序[r1]
- **Genetic association** (`MAGMA`, GWAS cell-type enrichment, FDR < 10%): **心房颤动（atrial fibrillation）** 富集定位于 vCM3，风险基因 `CAV1`、`CAV2`、`PRRX1`；**PR 间期** 富集定位于 **vCM3 + aCM5**，基因含 `SCN5A`、`CAV1`、`ARHGAP24`、`MEIS1`、`TBX5`、`TTN`[r1]
- **Recovery** (`snRNA` only): 液滴 scRNA-seq 完全不含 CM（见 [[cd45_enrichment_cardiac_scrnaseq_workflow]]）[r1]
- **Spatial** (`Visium`): 心肌层斑点定位；用于配体–受体共现验证，不用于亚状态判别[r1]

## Distinguishing

- **vs [[smooth_muscle_cell]]（最重要的陷阱）**: SMC 为 `+MYH11 +ACTA2 +TAGLN^hi +CNN1`（SMC2_art）/ `+LGR6 +RGS5`（SMC1_basic）[r1]；vCM3 保留心肌身份（`+MYH7 +MYL2 +TTN +MYBPC3 +TNNT2`）且 **`-MYH11`**[r1]。**`CNN1+` 单独阳性不可判为 SMC**。
- **vs [[ventricular_cardiomyocyte_vcm1_lv_enriched]]**: vCM1 为 LV 优势（63.9%/36.7%）且不携带 `CNN1/ANKRD1/FHL1` 应激程序[r1]。
- **vs [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]]**: vCM2 以 `PRELID2^hi + MYH6^hi` 与 RV 优势为特征[r1]。
- **vs [[ventricular_cardiomyocyte_vcm4_mitochondrial_high_workload]]**: vCM4 为线粒体氧化磷酸化态（`NDUFB11 NDUFA4 COX7C COX5B` + `CRYAB^hi`）[r1]。
- **vs [[atrial_cardiomyocyte_acm3_cnn1_second_heart_field]]**: 两者共享 `CNN1`/SMC-like/视黄酸程序（"镜像"状态），**只能靠腔室程序区分**：心房侧 `ALDH1A2+ ROR2+ SYNPR+`，心室侧 `MYL2+ IRX3/5/6+ HEY2+`[r1]。
- **vs 传导系统簇**: NC 簇为 `NRXN1+ NRXN3+ KCNMB4+`[r1]，与 vCM3 无交集。

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **「SMC-like」是转录相似性，不是谱系**：`CNN1`/`MYH9`/`NEXN` 共表达不构成平滑肌身份；本状态仍属 [[ventricular_cardiomyocyte]] 下的 `cell_state`。文献中常把此类共表达读作心肌–平滑肌共程序或机械应激反应，本页不作机制外推。
- **GWAS 富集是「细胞类型富集」而非因果**：MAGMA 把心房颤动与 PR 间期风险基因定位于 vCM3 的转录谱，不证明 vCM3 是致病变异的作用位点[r1]；`SCN5A` 亦出现在传导系统与 CM 相关轴上。
- **应激态 vs 采样损伤未解耦**：`ANKRD1`/`FHL1`/`XIRP1/2` 属机械/应激基因，供体心脏的取材与解离过程本身可诱导类似程序；本图谱未做 dissociation 对照，故不能排除部分应激签名来自离体处理。
- 状态级粒度：与 vCM1/vCM2/vCM4/vCM5 共享泛心室门控，靠 `CNN1/FHL1/ANKRD1` 相对量区分（见 [[ventricular_cardiomyocyte]]）。