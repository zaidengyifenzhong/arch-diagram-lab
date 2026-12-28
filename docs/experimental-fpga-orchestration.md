# FPGA部分重配置与运行时调度

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

区分离线设计变体、在线请求排序、资源管理与实际资源调配。先读 [F1 离线设计空间与在线调度机制（原文链接）](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=5)：1A/1B HLS估算与候选生成，1C以部分真实实现数据估计变体，2A–2F运行时选择；图内图标来源未单独核验，不计为图库原图。F2、F3比较同质与异质工作负载下的模拟PR调度，而非物理PR开销测量。

<a id="fpgart-f2"></a>
## 原图卡：FPGART F2：同质工作负载的QoS失败数与延迟分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板对比FIFO/Proposed在M1–M4下的违约数、端到端时间和等待时间箱图及平均超时柱图](../experimental/assets/parma-ditam-2026-fpga-runtime-F2.png)](../experimental/assets/parma-ditam-2026-fpga-runtime-F2.png)

**F2，物理 p10，PARMA-DITAM 2026, OASIcs 141, article 7, pp. 7:1–7:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-fpga-runtime.md#fpgart-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=10)。

**先看图：** M1到M4同时改变了什么？图右的超时柱高低是否和左侧违约次数严格一致？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F2：30个应用请求，同质KNN，使用Vitis/Alveo U200变体数据，PR本身为模拟而非物理部署；到达分布来自集群trace，非原始线上部署。M1固定非Pareto变体单区域，M2 Pareto单区域，M3 Pareto双区域，M4 Pareto四区域；每种又对比FIFO和Proposed调度。左图违约次数，右三面板为ms对数轴，中间两幅箱图展示分布（须核对统计定义），最右均值超时将按时作业记0。Proposed M1=22/M2=18/M3=13/M4=3，FIFO M1=27，故跨组合27→3减少约88.9%，不是正文综合消融所述77%；13→3约76.9%，但不假定作者77%定义。M4减少失败数却可能增加少数失败者的超时严重度，作者归因于将预期违约作业延后。不能用该图直接证明PR物理开销、实际服务吞吐或四区域普遍最优。

**数据 → 画法：** 同一负载同时给失败次数、端到端和排队分布、超时严重度；不同单位/对数坐标分面，消融明确每一步基线，避免只报告成功次数掩盖失败严重度。

</details>

<a id="fpgart-f3"></a>
## 原图卡：FPGART F3：异质工作负载下复用同一多指标布局

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板异质负载，FIFO/Proposed及M1–M4违约数、两类时间分布、平均超时](../experimental/assets/parma-ditam-2026-fpga-runtime-F3.png)](../experimental/assets/parma-ditam-2026-fpga-runtime-F3.png)

**F3，物理 p11，PARMA-DITAM 2026, OASIcs 141, article 7, pp. 7:1–7:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-fpga-runtime.md#fpgart-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=11)。

**先看图：** 同一布局能否直接拿F2与F3的柱高比值量化变化？13.5×是端到端加速还是违约次数减少倍数？

<details><summary>核对答案与选图建议</summary>

§4.2.2/F3：异质混合应用与不同完成时间约束，PR模拟方法相同；Proposed M4=2次违约，FIFO M1=27次，因此原文13.5×是违约数量之比27/2，不是延迟加速。文中该配置平均端到端约1.5分钟、等待57.3秒、平均超时9.8秒；对比基线端到端分别10.6×/3.6×/1.8×是另一指标。F2/F3相同图形语法但右侧时间图的坐标范围和指数不全相同，直接比像素高度无效；子图用ms，正文部分用秒/分钟。箱图中位数不能作为文中平均值，whisker规则未明确，不反推置信区间。PR划分限制为最多4区域，未证明更多区域必有收益。

**数据 → 画法：** 同质与异质场景使用一致的面板语法及尽量一致的尺度，明确变化因素；使用原始数值或同单位比值而非对数图柱高跨图比较。

</details>
