# GPU编译与可靠性：结果比例及离散点

[实验图鉴总览](experimental-figures.md) · [GPU内存分配](experimental-gpu-memalloc.md)

先区分注入结果构成与时间/工作量，再比较具体工作负载和编译选项；不能将图中点估计扩大为真实设备可靠性。

<a id="tasa-gpu-f1"></a>
## 原图卡：TASA-GPU F1：BFS故障注入结果构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每种编译选项的普通代码与随机化代码并列100%堆叠柱](../experimental/assets/parma-ditam-2025-gpu-reliability-F1.png)](../experimental/assets/parma-ditam-2025-gpu-reliability-F1.png)

**F1，物理 p7，PARMA-DITAM 2025，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-reliability.md#tasa-gpu-f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=7)。

**先看图：** 蓝色片段变长是否意味着注入的绝对故障数增加？

<details><summary>核对答案与选图建议</summary>

§3/F1：每组左实色普通代码、右斜线TASA；红SDC、蓝DUE、绿masked，纵轴errors(%)且每柱总和100%。图是给定注入结果的构成而非每秒真实故障率或故障数。§3.6普通代码1000次迭代，TASA为100个随机化版本、各100次迭代；聚合层级不同，未定量给出每柱误差条和随机种子间差异。BFS的DUE占比较GEMM F2大，内存密集解释是作者推测而非控制其他因素的因果证明。

**数据 → 画法：** 互斥且穷尽的结果用100%堆叠，同组并列基线与处理，标分母、样本数及跨种子区间；绝对故障数另列。

</details>

<a id="tasa-gpu-f2"></a>
## 原图卡：TASA-GPU F2：GEMM故障结果构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GEMM相同四编译选项的普通代码与TASA堆叠比例](../experimental/assets/parma-ditam-2025-gpu-reliability-F2.png)](../experimental/assets/parma-ditam-2025-gpu-reliability-F2.png)

**F2，物理 p7，PARMA-DITAM 2025，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-reliability.md#tasa-gpu-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=7)。

**先看图：** F2的红色比F1更大，能否判断GEMM的实际失效时间更短？

<details><summary>核对答案与选图建议</summary>

§4/F2：GEMM的SDC为主、DUE占比少，与F1 BFS构成不同；比较的是注入结果比例，不含运行时间/有效工作量分母。F1/F2均0–100%且图例一致，便于跨工作负载比较；但不能从SDC比例直接推出MWBF或实际GPU运行故障概率。§5称部分随机化结果可能将masked转成DUE，属于可能解释，未测量单故障转换路径。

**数据 → 画法：** 跨任务画相同100%尺度与一致类别颜色，若要讨论可靠性还需独立的时间/工作量指标。

</details>

<a id="tasa-gpu-f3"></a>
## 原图卡：TASA-GPU F3：BFS离散编译配置MWBF点图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四类编译选项下普通和TASA平均MWBF秒](../experimental/assets/parma-ditam-2025-gpu-reliability-F3.png)](../experimental/assets/parma-ditam-2025-gpu-reliability-F3.png)

**F3，物理 p8，PARMA-DITAM 2025，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-reliability.md#tasa-gpu-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=8)。

**先看图：** 能否从四个点推出-O3对BFS最可靠？纵轴零点是否显示？

<details><summary>核对答案与选图建议</summary>

§4/F3：横轴-O0/-O1/-O3/-use_fast_math是离散标签，不是等距数值；纵轴MWBF(s)，局部范围约4.1–4.9，紫色base、蓝色tasa。BFS普通-O0最高，TASA-O3最高，两系列排序不同；-O0随机化值反而较低。摘要称Mean Waiting Before Failure，§1/结论称Mean Work Between Failures，图轴标秒，正文未展开计算公式，因此按原图报告而非推定独立工作量或实测故障间隔；无区间，不能声称统计显著。

**数据 → 画法：** 分类点图避免柱从非零轴造成的长度错觉；同图加区间和明确量纲、定义，保持离散选项不连成连续趋势线。

</details>

<a id="tasa-gpu-f4"></a>
## 原图卡：TASA-GPU F4：GEMM离散MWBF点图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相同编译选项下GEMM普通与TASA点图](../experimental/assets/parma-ditam-2025-gpu-reliability-F4.png)](../experimental/assets/parma-ditam-2025-gpu-reliability-F4.png)

**F4，物理 p8，PARMA-DITAM 2025，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2025-gpu-reliability.md#tasa-gpu-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=8)。

**先看图：** GEMM -O3较高，是否所有编译选项和所有GPU都从TASA获益？

<details><summary>核对答案与选图建议</summary>

§4–7/F4：GEMM两组-O3均最高；-O1和-use_fast_math中TASA点略低于base，不能概括为所有配置都改善。F4纵轴约3.55–4.5秒，与F3截断范围不同；只在同一任务下读点差或核对原值，不能比较跨面板像素距离。与F2同源但指标不同，无从单凭比例图定量推到MWBF。作者明确只有100个随机种子、较少工作负载和编译选项，结果初步。

**数据 → 画法：** 成对点可显示小差异，若跨工作负载拼图则统一刻度；报告种子数、区间和反例，避免只展示最好配置。

</details>
