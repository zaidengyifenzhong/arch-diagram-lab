# BRACE: Distortion-Budgeted KV-Cache Communication and Repair for Efficient Multi-Agent LLM Serving

[返回图集](../README.md) · BRACE

研究对象：多Agent推理服务中发送端预测、接收端选择性KV重算与通信成本（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.17590v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.17590v1) · [DOI](https://doi.org/10.48550/arXiv.2612.17590)。34页，805,574 字节，SHA-256 `f27997922afe638e37ee01603878e6b978e809d565586d553978265f03959eae`；PDF不随库发布。

[F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-brace.md)。

精确版本11张编号图；F3为非实验设计总图，其余10张为实验或分析图。F3为示意流程，不是测量。F7策略回放、F9模型化网络敏感性与F2 A100服务测量不可混同。样本外预印本，未复现。

## F3

**非实验图 · 发送端规划与接收端KV修复的在线／离线数据流**

![发送端消息/特征、token scorer、distortion predictor、plan selector、KV/TEXT路径以及接收端selective prefill；下为离线profiling](../assets/arxiv-2026-brace-F3-36584e7f22806306.png)

[原文物理 p4](https://arxiv.org/pdf/2612.17590v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-brace)。

§2.1–2.4：蓝格是需在reader重算的token-layer cells，灰色复用；sender按context signature、token prioritization与cost预测在传输前选计划。TEXT只发token IDs，cache方案发sender KV；无cache的外部工具结果走TEXT。receiver按选定集合执行，不再次选择。离线模型和repair profile加载并不属于每次消息的传输成本。示意小柱只是priority不是实验数据。

署名：Xiangchen Li、Falong Fan、Saeid Ghafouri、Farhana Amin、Mona Moghadampanah、Harpreet Dhillon、Dimitrios S. Nikolopoulos. BRACE: Distortion-Budgeted KV-Cache Communication and Repair for Efficient Multi-Agent LLM Serving. arXiv 2612.17590v1. DOI: https://doi.org/10.48550/arXiv.2612.17590. Source: https://arxiv.org/pdf/2612.17590v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.17590v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
