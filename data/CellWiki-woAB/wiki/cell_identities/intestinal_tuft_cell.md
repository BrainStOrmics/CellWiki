---
id: intestinal_tuft_cell
type: cell_identity
granularity: cell_type
title: Intestinal Tuft Cell (chemosensory; >10 enriched GPCRs incl. Drd3; Il25+ Il33-; Il4ra/Il13ra1/Il17rb Th2 receptors; TFs Klf3 Klf6; expands under H. polygyrus 1.9%→8.5%)
aliases: [Intestinal tuft cell, Gut tuft cell, Brush cell (gut), Dclk1+ tuft, Tuft-1, Tuft-2, small intestinal tuft cell]
cl_id: CL:0002204
parent: epithelial_cell
confused_with: [airway_tuft_cell, intestinal_tuft2_tslp_cd45_hybrid, intestinal_enteroendocrine_cell, intestinal_microfold_cell]
core_signature:
  rna:
    pos: [Dclk1, Trpm5, Il25, Klf3, Klf6, Drd3]
    neg: [Il33, Chga, Muc2, Lyz1]
  protein:
    pos: [DCLK1]
    neg: [CD45]
---

# Intestinal Tuft Cell

> 小肠上皮的**化学感受（chemosensory）**细胞，亦为 **Type-2 警报素 `Il25`** 的主要上皮来源；携带 **Th2 细胞因子受体（`Il4ra`/`Il13ra1`/`Il17rb`）**，在寄生虫感染中**扩张**并驱动 2 型免疫[r1]。

## Contexts

### Mus musculus · Small Intestine (homeostasis)
- **RNA** (`10x 3′ droplet`, 166 tuft cells / n = 6 小鼠，重聚类): +Dclk1[r1], +Trpm5[r1], +Il25[r1], +Klf3[r1], +Klf6[r1], +Drd3[r1], -Il33[r1], -Chga[r1], -Muc2[r1], -Lyz1[r1]
- **GPCR 化学感受**：**每群富集 >10 个 GPCR**，含 **`Drd3`**（多巴胺受体）[r1]
- **Th2 受体**：+Il4ra[r1], +Il13ra1[r1], +Il17rb[r1]（FDR < 0.05）—— 构成 **Tuft-2 → Th2 前馈环** 的受体臂[r1]
- **细胞因子输出**：**`Il25` 在两个成熟亚型均表达**；**`Il33` 在两者均不表达**[r1]
- **亚型结构**：166 tuft 细胞重聚类为 **early / late 前体 + Tuft-1 + Tuft-2**；**两成熟亚型签名在 droplet 与 CD24a⁺-sorted 全长（102 cells）两数据集中均 FDR < 0.01**[r1]
  - **Tuft-1**：神经发育（neuronal-development）签名
  - **[[intestinal_tuft2_tslp_cd45_hybrid]]**：免疫相关签名，唯一表达 **`Tslp`**（FDR < 0.1）与 **`Ptprc`（CD45）**
- **形态/原位**：`DCLK1` 蛋白 IFA 阳性、顶端簇形态[r1]

### Mus musculus · Small Intestine (*Heligmosomoides polygyrus*)
- **RNA** (`10x 3′ droplet`, d3 = 2,121 cells, d10 = 2,711 cells): 组成扩张 —— **tuft 1.9% → 6.3%（d3, FDR < 1e-5）→ 8.5%（d10, FDR < 1e-10）**[r1]
- **亚型偏斜**：**Tuft-2 占比 17.2% → 43.0%（d10, FDR < 0.05）** —— `Tslp+` 亚型在 2 型免疫中占据主导[r1]

### Mus musculus · Small Intestine (*Salmonella enterica* SL1344, 48 h)
- **共享炎症模块**：tuft 标志出现在 **Salmonella 与 H. polygyrus 共享的 19%（112/571）炎性程序** 中（见 [[pathogen_specific_vs_shared_iec_inflammatory_module]]）[r1]

## Distinguishing

- **vs [[airway_tuft_cell]]（气道 tuft，重要）**：二者同为本体 `CL:0002204` 的 tuft 细胞，但**肠 tuft 为独立谱系**：肠侧以 **`Il25+` / TFs `Klf3`+`Klf6`** 与 `Drd3` 等 GPCR 库定义，缺乏气道侧的 `Rgs13`/`Gnat3` 味觉传导叙述；**禁止跨器官搬运 marker 或谱系（basal 来源）结论**[r1]。
- **vs [[intestinal_tuft2_tslp_cd45_hybrid]]**：Tuft-2 以 `Tslp+` + `Ptprc(CD45)+` 判别；**pan-tuft 标记（`Dclk1/Trpm5/Il25`）在两者均阳，不能分亚型**[r1]。
- **vs [[intestinal_enteroendocrine_cell]]**：EEC 为 `Chga/Chgb+`、`Neurog3` 谱系；tuft 为 `-Chga`、`Dclk1+ Trpm5+`[r1]。
- **vs [[intestinal_microfold_cell]]**：M 细胞为 `Tnfaip2/Gp2+`、FAE 限定、`-Dclk1`[r1]。
- **CD45 陷阱**：**pan-tuft 不应以 CD45 判阴性**——`Ptprc` 表达限于 Tuft-2 亚型（见 [[tuft2_cd45_positive_nonhematopoietic_state]]）[r1]。

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., Burgin, G., Delorey, T. M., Howitt, M. R., Katz, Y., Tirosh, I., Beyaz, S., Dionne, D., Zhang, M., Raychowdhury, R., Garrett, W. S., Rozenblatt-Rosen, O., Shi, H. N., Yilmaz, Ö., Xavier, R. J., & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- **`cl_id` 说明**：`CL:0002204`（tuft cell）为本体借用，**仅表示本体归属、不表示与 [[airway_tuft_cell]] 的分子等价**。
- **跨平台门禁**：两成熟亚型签名须在 **droplet 与 CD24a⁺ 全长 SMART-Seq2 两数据集均 FDR < 0.01**；`Il25`、`Tslp` 的统计见各亚型页[r1]。
- **感染 arm 的检验力限制**：区域与感染分析各仅 **n = 2 小鼠/arm**；tuft 扩张的 FDR 达 1e-10，但亚型偏斜（17.2%→43.0%）仅 FDR < 0.05，需独立队列复核[r1]。
- **检出下限**：采样模型给 **>0.75% 流行率 = 99% 置信可检出**（见 [[negative_binomial_sampling_power_model_iec]]）；tuft 在稳态约 1.9%，处于临界区，故稳态比例估计不稳定[r1]。
- **`Il33` 阴性的意义**：肠 tuft 不贡献 `Il33` 警报素，与气道 tuft 的 `Il25+Tslp+` 表述并列阅读时须注意器官差异[r1]。