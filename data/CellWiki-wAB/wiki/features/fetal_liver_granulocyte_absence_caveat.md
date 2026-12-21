---
id: fetal_liver_granulocyte_absence_caveat
type: feature
feature_kind: spatial_niche
title: Absence of Mature Granulocyte Lineages in Fetal Liver scRNA-seq (neutrophils/basophils/eosinophils emerge later in fetal BM) — plus hepatocyte under-representation caveat
aliases: [fetal liver granulocyte absence, fetal liver hepatocyte under-representation, fetal liver sampling caveats, granulocyte absence vs hepatocyte deficit]
modalities: [rna, spatial, protein]
key_cells: [hepatocyte, fetal_neutrophil_myeloid_progenitor]
---

# Fetal Liver Sampling Caveats — Granulocyte Absence vs Hepatocyte Deficit

> 胎肝图谱有**两个承重（load-bearing）的取样式 caveat**，方向**相反**、必须分开记账：① **成熟粒细胞系（中性粒 / 嗜碱 / 嗜酸）缺席**——**生物学真**，与粒细胞生成在骨髓更晚发生一致；② **肝细胞在 droplet scRNA-seq 中系统性低估**——**技术假**（脆弱、MT 高），由 **scRNA 与 Hyperion IMC 的不一致**直接证实[r1]。

## Composition / Mapping

- **Caveat A — 粒细胞缺席（biological）**:
  - 胎肝只解析到**前体** [[fetal_neutrophil_myeloid_progenitor]]（`CD34+ SPINK2+ AZU1+ PRTN3+ ELANE+ MPO+ LYZ+`），**没有**相对应的成熟中性粒/嗜碱/嗜酸簇[r1]
  - 与骨髓粒细胞生成时序一致（骨髓定植 ~11 PCW；成熟粒细胞生成更晚；肝造血占主导 ~3–4 PCW → ~20 PCW 前）[r1]
  - 三系 myeloid 中间体（**neutrophil-myeloid / monocyte / DC 前体**）皆从 HSC/MPP 分出 —— 前体存在、终末缺失[r1]
- **Caveat B — 肝细胞低估（technical）**:
  - [[hepatocyte]] 体大、易碎、**MT 基因占比高**；droplet 数据中其占比远低于组织学真实比例[r1]
  - **直接证据**: **Hyperion IMC（8 与 15 PCW）显示肝细胞构成组织主体**，而 scRNA 簇比例无法复现该组成 —— 即 documented **scRNA-vs-IMC mismatch**[r1]
  - 结论口径: 胎肝 **「非免疫/非造血区室」的组成不可由 droplet 簇比例读取**[r1]
- **两个 caveat 的判别规则**:
  - 缺失的群体若**有成熟对应物存在但无前体** ⇒ 疑为技术；
  - 若**有前体、无终末**且与已知发育时序一致 ⇒ 判为生物学[r1]

## Cross-modal Behavior

- **RNA (`10x 3' v2`)**: 粒细胞簇缺席；肝细胞簇占比低[r1]
- **Protein / 空间 (`Hyperion IMC`)**: 肝细胞区室显性；`CD68+` 窦内巨噬细胞被 `GYPA+` 红系环绕；胆管被标出 —— 见 [[hyperion_imaging_mass_cytometry_fetal_liver]][r1]
- **IHC**: `CD34`（血管）、`GYPA`（红系）、`VCAM1`、`ITGA4/CD49d`、`CD68` —— 用于空间验证，**非**用于粒细胞检测（无 MPO/ELANE 蛋白 panel）[r1]
- **scRNA vs IMC 组成不一致的处理**: 文中不作「合并修正」，而是显式声明 mismatch；因此**跨模态比例不得互相校准**[r1]
- **cluster 比例置信区间**: 本文用 negative binomial regression + bootstrap 校正 FACS 分选门组成，肝组成按 `CD45+`/`CD45−` 分选比例校正（p<0.05–0.0001）[r1]

## Specificity & Pitfalls

- **不要把「粒细胞缺席」读成「胎肝无髓系」**: 髓系前体、单核、巨噬细胞、DC1、DC2 自 **7 PCW** 起在肝与 NLT 均存在[r1]
- **不要把「肝细胞低估」读成「胎肝无肝细胞」**: 这是**技术性欠采样**，且有原位成像反证[r1]
- **肝脏的 `CD45−` 分选校正不等于无偏**: 即使做了 CD45 分选比例校正，**脆弱大细胞**（肝细胞）的回收偏置仍无法由分选比例校正修复[r1]
- **双细胞（doublet）混淆**: 单细胞与双细胞的细胞类型比例显著不同（**p=0.0194**），直接冲击**巨噬细胞–红系细胞共识别**（红系岛双联体）；判红系岛互作时须先排除这类双体（另见 [[doublet_heterotypic_artifacts]]）[r1]
- **不用免疫缺陷推断粒细胞缺失的机制**: 本文未做粒细胞生成的扰动实验；「骨髓更晚发生」是**时序一致性论证**，不是因果证明[r1]
- **NLT 侧不适用同一 caveat**: 皮肤/肾/卵黄囊为 10x 同平台，但**无 IMC 空间对照**，故其组成低估程度**未被评估**[r1]
- **跨数据集不可比**: 与成人肝图谱（[[aizarani2019_human_liver_atlas]]，mCEL-Seq2，plate-based 全转录本、hepatocyte 主导且无需富集分选）相比，**肝细胞可回收性完全相反** —— 切勿互证组成比例[r1]

## References

- [r1] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- 相关 context: [[popescu2019_human_fetal_liver_haematopoiesis]]
- 相关细胞页: [[hepatocyte]]、[[fetal_neutrophil_myeloid_progenitor]]
- 相关 assay: [[hyperion_imaging_mass_cytometry_fetal_liver]]、[[scrna_10x_3p]]
- **与成人肝图谱的对照**（[[aizarani2019_human_liver_atlas]]）: 成人非患病肝中 [[hepatocyte]] 由**无偏分选**直接回收（内皮与 EPCAM⁺ 才需富集分选）；胎肝相反 —— 大而脆弱的胎儿肝细胞在 droplet 中大量丢失[r1]
- **采集窗口**: 6–17 PCW；肝 14 例、皮肤 7 例、肾 3 例、卵黄囊 3 例（2–3 PCW）、蜕膜/胎盘 11/5 例[r1]