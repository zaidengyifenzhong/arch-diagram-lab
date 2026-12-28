# Adjacent LSTM-Based Page Scheduling for Hybrid DRAM/NVM Memory Systems

[返回图集](../README.md) · Adjacent LSTM

研究对象：异构DRAM/NVM页面放置与冷热预测（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.7)。12页，651,468 字节，SHA-256 `90c75143f0879d55808e6b3a87bc7477216c65030c5cbc5ac11a5efe65718ea1`；PDF不随库发布。

[F1](#f1)。

出版PDF物理p1明确CC BY 4.0，©五位作者。F1为作者调度机制图，没有第三方图署名。F2–F5为独立实验图。§4明确实际Xeon+DDR4用于Pintool trace采集，目标DRAM/NVM为轻量级仿真器模型；没有从F1推断真实NVM控制器部署。

## F1

**非实验图 · 访问历史与分支预测的页面放置流程**

![历史epoch矩阵，Critical Page Selector分到LSTM/history两预测器，预测值汇聚、冷热分组与DRAM/NVM放置](../assets/parma-ditam-2023-adjacent-lstm-F1-5ad3070bed0e94e5.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-adjacent-lstm)。

§3/F1：横向历史N个调度epoch（两次放置决策之间），纵向M页；颜色代表访问冷热，选择器用过去误放置损失（写0.75、读0.25加权）及阈值区分预测成本值得投入的critical页与non-critical。前者使用按页LSTM（k=8相似页、历史长度20），后者轻量history；两支输出均为下一epoch访问预测，合并排序后按目标比例t分为hot/cold，决定保留或迁移至DRAM/NVM。关键性和冷热是两种不同判断；“adjacent”表示行为相似的邻居，不保证物理地址相邻。矩形大小与箭头不表示容量、带宽或实测迁移耗时；§3.4假设迁移与计算重叠、开销可忽略，需警惕迁移成本变化。

署名：Manolis Katsaragakis、Konstantinos Stavrakakis、Dimosthenis Masouros、Lazaros Papadopoulos、Dimitrios Soudris. Adjacent LSTM-Based Page Scheduling for Hybrid DRAM/NVM Memory Systems. PARMA-DITAM 2023, OASIcs 107, article 7, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.7. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.7/OASIcs.PARMA-DITAM.2023.7.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
