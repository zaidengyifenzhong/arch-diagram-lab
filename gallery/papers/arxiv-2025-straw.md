# STRAW: A Stress-Aware WL-Based Read Reclaim Technique for High-Density NAND Flash-Based SSDs

[返回图集](../README.md) · STRAW · arXiv v1 · 样本外补充

研究对象：NAND 字线级读扰估计与 FTL read reclaim（样本外）。精确来源：arXiv:2501.02517v1, 5 January 2025, 4-page preprint; formal journal edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2501.02517v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2501.02517v1) · [DOI](https://doi.org/10.48550/arXiv.2501.02517)。PDF 1,026,441 字节，SHA-256 `085fa24166188865ea1bd95fa0c137d5ab4b5e40ace62be890fb9b019997cd56`；PDF 不随库发布。

[图号导航：F6 算例](#f6) · [F7 条件回收](#f7) · [F2 设备表征](../../docs/experimental-validation.md#straw-f2)（实验轨）

## F6

**非实验图 · 跨表查值与有效读计数的五步机制示例**

![STRAW F6：REC 计数表、相邻/非相邻读取数计算、RPT 参数表与阈值判断。](../assets/arxiv-2025-straw-F6-626cfb0e6c85ca1a.png)

[原文物理 p3](https://arxiv.org/pdf/2501.02517v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#straw-read-reclaim)

左侧 REC 记录相邻 WL、目标 WL 与块的计数，②算邻接 67K 与非邻接 872K；③从 RPT 的 0.5K PEC / Good 行取 α=7.9、ERCMAX=1521K；④计算 ERC≈1401K，⑤另计下一检查区间可能的读扰，例示 1401K+8K 未超过 1521K。数值是机制中的算例，不是 RBER 分布、真实硬件周期或容量。§III-B 指 REC 可使用近似计数，故不能把示例当每条字线的精确计数。

署名：Myoungjun Chun, Jaeyong Lee, Inhyuk Choi, Jisung Park, Myungsuk Kim, Jihong Kim. STRAW: A Stress-Aware WL-Based Read Reclaim Technique for High-Density NAND Flash-Based SSDs. Version: arXiv:2501.02517v1, 5 January 2025, 4-page preprint; formal journal edition not asserted. DOI: https://doi.org/10.48550/arXiv.2501.02517. Source: https://arxiv.org/pdf/2501.02517v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v1 PDF at 432 dpi; labels, tables, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[47, 665, 302, 736]` PDF点；432 dpi；1530×426；PNG SHA-256 `626cfb0e6c85ca1ad13b9a4fff4a1ec81756fb12cc0c2352c29554bedb161e10`。

## F7

**非实验图 · 字线级回收与块擦除的条件流程**

![STRAW F7：读请求更新计数，达到检查间隔后逐有效字线判断、复制、空块时擦除与重置。](../assets/arxiv-2025-straw-F7-7abe8de6272737a8.png)

[原文物理 p3](https://arxiv.org/pdf/2501.02517v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#straw-read-reclaim)

左侧每次读增加块与目标字线计数；只有达到检查间隔才检查块中的有效字线，在重扰时复制该字线有效页。检查完且块已无有效页才擦除、重置相关计数。正文 §III-B 说明可能在下一间隔前超限也应迁移；图省略若干否分支，不能用箭头数推读延迟或断言每次读必做迁移。颜色区分流程节点，不是实测开销。

署名：Myoungjun Chun, Jaeyong Lee, Inhyuk Choi, Jisung Park, Myungsuk Kim, Jihong Kim. STRAW: A Stress-Aware WL-Based Read Reclaim Technique for High-Density NAND Flash-Based SSDs. Version: arXiv:2501.02517v1, 5 January 2025, 4-page preprint; formal journal edition not asserted. DOI: https://doi.org/10.48550/arXiv.2501.02517. Source: https://arxiv.org/pdf/2501.02517v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v1 PDF at 432 dpi; labels, tables, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[310, 668, 563, 735]` PDF点；432 dpi；1518×402；PNG SHA-256 `7abe8de6272737a889469f79f49f67889f02e601e88b21b4d8b6837563523d90`。
