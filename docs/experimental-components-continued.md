# 分解、消融与内部指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-components.md) · [分解缩略图](experimental-browse-analysis.md#browse-components-cards)

<a id="vtc-f10"></a>
## 原图卡：绝对时间堆叠柱怎样同时说明构成百分比与总量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F10：A100五组件、两种batch的计算与数据移动算子毫秒堆叠柱，柱内为各自占比。](../experimental/assets/osdi2026-vtc-F10.png)](../experimental/assets/osdi2026-vtc-F10.png)

**F10，物理 p13，arXiv:2604.09558v2 PDF，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#vtc-f10) · [原文](https://arxiv.org/pdf/2604.09558v2#page=13)。

**先看图：** Gemma batch 16 的VTC计算占97%，TensorRT仅28%，这能证明计算算子绝对耗时增加了97/28倍吗？

<details><summary>核对答案与选图建议</summary>

不能。F10纵轴为绝对ms，百分比在每根柱内部计算，分母是该方法的总耗时；Gemma batch 16中VTC的计算段绝对高度反而略高于TensorRT的计算段，但并非97/28倍。§7.4只比较A100上的两种实现，十组中七组消除了单独的数据移动算子，仍有计算核内的读写；100%计算不代表零访存或零搬运代价。正文解释计算核可能因非连续访问、Triton与TensorRT核库差异而变慢。对读F9总时间与表2峰值显存（不同指标），区分总体收益和分项退化。

**数据 → 画法：** 当需要展示总量和分项贡献时，用绝对量堆叠柱加每柱占比标签；保持同一组纵轴与单位，跨组注明范围，避免用100%堆叠隐藏总耗时。 对读 [VTC F9](experimental-cost-continued.md#vtc-f9) 与 [候选映射、冲突和策略原图](design-organization.md#vtc-candidate-points-to)。

</details>
