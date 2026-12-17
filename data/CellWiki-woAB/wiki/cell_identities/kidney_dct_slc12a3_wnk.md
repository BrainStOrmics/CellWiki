---
id: kidney_dct_slc12a3_wnk
type: cell_identity
granularity: cell_type
title: Distal Convoluted Tubule Cell (Slc12a3+ Wnk4+ Wnk1+ Klhl3+; Mendelian BP genes)
aliases: [Distal convoluted tubule cell, DCT, Thiazide-sensitive NaCl cotransporter cell, Cluster DCT (Park 2018), Slc12a3+ DCT]
cl_id: CL:0002305
parent: kidney_tubule_epithelial_cell
confused_with: [kidney_loop_of_henle_slc12a1, kidney_principal_cell_aqp2, kidney_proximal_tubule_s1_s2_s3]
core_signature:
  rna:
    pos: [Slc12a3, Wnk4, Wnk1, Klhl3]
    neg: [Slc12a1, Aqp2, Slc34a1, Atp6v1b1]
---

# Distal Convoluted Tubule Cell (Slc12a3+ Wnk4+ Wnk1+ Klhl3+)

> 远曲小管细胞：门控为**噻嗪敏感 Na-Cl 共转运体** `Slc12a3`(NCC) 与一套**孟德尔血压基因** —— `Wnk4`、`Wnk1`、`Klhl3`[r1]。本文的结论之一是：**血压的单基因致病基因按细胞类型分层** —— DCT 特异的这一组（`Slc12a3`/`Wnk1`/`Wnk4`/`Klhl3`）与 PC 特异的另一组（`Nr3c2`/`Scnn1b`/`Scnn1g`/`Hsd11b2`，见 [[kidney_principal_cell_aqp2]]）分别落在两个不同细胞类型[r1]。这组基因正是 **Gordon 综合征（PHA2）** 与 **PHA1** 这一谱系的致病位点（本文以细胞类型特异性方式呈现，未逐基因重复命名综合征）。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 43,745 post-QC cells): +Slc12a3[r1], +Wnk4[r1], +Wnk1[r1], +Klhl3[r1]
- **Disease-gene specificity** (`Mendelian`, Fig. 2): **血压**致病基因分两组落入集合管谱系/小管谱系 —— **DCT 特异**者为 `Slc12a3`/`Wnk1`/`Wnk4`/`Klhl3`；**PC 特异**者为 `Nr3c2`/`Scnn1b`/`Scnn1g`/`Hsd11b2`[r1] —— 见 [[monogenic_kidney_disease_celltype_specificity]]
- **Complex traits** (`GWAS`): 复杂性状的**血压**信号富集于**集合管**一侧；**CKD / 血浆代谢物 / 肾结石**则富集于 [[kidney_proximal_tubule_s1_s2_s3]][r1] —— 单基因与复杂性状的归属细胞**不必相同**，本文明确分列两者
- **Lineage origin**: 属**后肾间充质来源**的小管上皮簇群（clusters 2–5），由 `Cdh16Cre-mTmG` 谱系报告验证（本文 fig. S10）[r1] —— 见 [[kidney_tubule_epithelial_cell]]、[[park2018_mouse_kidney_scrna_atlas]]
- **Cross-species anchor** (`rat bulk segment RNA-seq`, fig. S8): 以**大鼠分段 bulk 转录组**外部对照验证簇的节段身份[r1]
- **Not in the plasticity axis**: 本文的 IC↔PC 可塑性（clusters 6–8）、Notch 轴与 CKD 偏移均发生在**集合管**簇内，DCT **不参与**该连续谱[r1]

## Distinguishing

- **vs [[kidney_loop_of_henle_slc12a1]]**: 髓袢升支以 `Slc12a1`（Na/K/2Cl 共转运体）定义；本页 `-Slc12a1`[r1]。二者是**相邻节段、不同细胞类型**：`Slc12a1+`（髓袢）vs `Slc12a3+`（远曲小管），不得因同属「髓袢/DCT 系统」而混用。
- **vs [[kidney_principal_cell_aqp2]]**: PC 属**输尿管芽来源**集合管，门控 `Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+ Scnn1b/g+`；本页 `-Aqp2`、`-Scnn1b/g`[r1]。二者都可承载孟德尔血压基因，但**分属两套谱系与两套 marker**，不得写「血压细胞」这类笼统归属。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: 近端小管以 `Slc17a3`/`Slc51a`/`Slc16a9`/`Slc34a1` 定义；本页 `-Slc34a1`[r1]。
- **vs [[kidney_intercalated_cell_atp6v1b1]]**: IC 以 `Atp6v1g3`/`Atp6v1b1`/`Adgrf5`/`Jag1` 定义；本页 `-Atp6v1b1`[r1]。
- **WNK 模块的共享陷阱**: `Wnk1`/`Wnk4`/`Klhl3` 是**同一通路**（WNK-SPAK/OSR1-NCC）的组分，其在 DCT 的富集是**通路共定位**而非四个独立 marker；本文以「这组基因在 DCT 表达」的方式陈述，**不宜**把四个基因当作相互独立的验证[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **粒度与亚群**：本文**未**对 DCT 做节段亚聚类（与近端小管的 S1/S2/S3、集合管的 A-IC/B-IC 不同）—— 故本页不拆子页。
- **忠实度声明**：`core_signature` 的 4 项全部来自本文正文与 Fig. 2；`neg` 项来自本图集的簇间分离与节段 marker 互斥。
- **综合征命名未写入本页正文的理由**：本文的组织方式是**「细胞类型限制性表达」的性状映射**（Fig. 2），正文以「血压/DCT」而非逐综合征名陈述；Gordon/PHA2 (WNK) 与 PHA1 (NR3C2) 的综合征对应关系属**文献常识外推**，本页只在标题与 `aliases` 中以「Mendelian BP genes」措辞保留，未据此扩写 `core_signature`。
- **GWAS 归属的读法提醒**：本文报告的是**单基因**信号（DCT/PC）与**复杂性状**信号（BP → 集合管；CKD/代谢物/肾结石 → 近端小管）的**两组不同归属**；引用时须写明是哪一类遗传学证据，不得互相覆盖[r1]。
- **技术 caveat**：7 只雄性小鼠稳态图谱；血压基因的细胞类型特异性为**表达层**结论（RNA），本文未做蛋白层定量验证该分层[r1]。