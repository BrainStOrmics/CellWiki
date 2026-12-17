---
id: skin_fetal_epidermis_simple_keratin
type: cell_identity
granularity: cell_state
title: First-Trimester Fetal Epidermal Keratinocyte (KRT8/18/19+ simple-epithelium keratins)
aliases: [Fetal Epidermal Keratinocyte, First-trimester fetal keratinocyte, Fetal keratinocyte, KRT8+ fetal keratinocyte, Fetal simple-epithelium keratinocyte]
cl_id: CL:0002187
parent: epithelial_cell
confused_with: [skin_keratinocyte_basal_undifferentiated, skin_keratinocyte_differentiated_inflammatory_kc_star]
core_signature:
  rna:
    pos: [KRT8, KRT18, KRT19]
    neg: [LOR, FLG, IVL, KRT1, KRT10]
  protein:
    pos: [CK8, CK18, CK19]
    neg: [KRT1, KRT10]
---

# First-Trimester Fetal Epidermal Keratinocyte

> 7–10 PCW 人类胎儿表皮角质形成细胞：以**简单上皮角蛋白 `KRT8/KRT18/KRT19`** 为主，**缺乏**成人鳞状终末分化基因（`LOR/FLG/IVL`）与先天性鱼鳞病相关基因 —— 作者据此推断该分化程序的**分子起始点仅在 ~10 PCW 之后**。

## Contexts

### Homo sapiens · Skin (fetal, 7–10 PCW)
- **RNA** (`scRNA 10x 3′`): +KRT8[r1], +KRT18[r1], +KRT19[r1]; `-LOR`[r1], `-FLG`[r1], `-IVL`[r1]（可检出水平）
- **Absent congenital-ichthyosis program**: 先天性鱼鳞病相关基因（如板层小体/脂质转运与交联相关基因集）在第一孕期表皮无表达[r1]
- **Contrast with adult**: 成人表皮四态（[[skin_keratinocyte_basal_undifferentiated]]、增殖态、分化态、[[skin_keratinocyte_differentiated_inflammatory_kc_star]]）所依赖的鳞状分化轴在该窗口尚未建立[r1]
- **Fetal-immune context**: 该窗口的淋巴区室以先天淋巴样细胞（`CD161+ CD3−`）为主，树突状细胞/朗格汉斯细胞已可检出[r1]

## Distinguishing

- **vs [[skin_keratinocyte_basal_undifferentiated]]**: 成人基底为 `KRT5+ KRT14+ TP63+ ITGA6+ CAV1/2+`；胎儿表皮以 `KRT8/18/19` 简单上皮角蛋白为主，`TP63/ITGA6` 基底层程序未主导[r1]。
- **vs [[skin_keratinocyte_differentiated_inflammatory_kc_star]]**: KC\\* 具成人分化层背景 + 炎症面板（`ICAM1/CCL20/NIPAL4/SPINK5`）；胎儿表皮无该炎症面板，且无成人分化层基因[r1]。
- **vs [[epithelial_cell]]（泛上皮）**: `KRT8/18/19 + EPCAM/CDH1` 是泛上皮门控，**不能**据此把胎儿表皮细胞判为成人基底/分化态 —— 需按发育窗口单独命名[r1]。

## Annotation Pitfalls

- **「简单上皮角蛋白阳性」不是去分化/恶性证据**：在 7–10 PCW 皮肤中属正常发育态；把 `KRT8/18/19+` 读作 EMT 或癌变会误判[r1]。
- **`LOR/FLG/IVL` 阴性不可作为排除表皮依据**：该窗口生理性缺失，是发育时间而非细胞身份问题[r1]。
- **窗口仅 7–10 PCW**：作者自陈胎儿比较窗口狭窄，`~10 PCW` 之后的分子起始点结论属**推断**（推断而非直接观测到转变瞬间）[r1]。
- **鱼鳞病基因集阴性 ≠ 疾病机制无关**：作者以「这些基因在胎儿期尚未开启」来论证**该病分子起始需在 ~10 PCW 之后**——引用时须保留这层「时间窗口」语义，勿写成「疾病基因不在表皮表达」[r1]。

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- 与成人表皮对照页：[[skin_keratinocyte_basal_undifferentiated]]、[[skin_keratinocyte_differentiated_inflammatory_kc_star]]。
- 同图谱背景见 [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]]。