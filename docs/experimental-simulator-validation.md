# LLM推理仿真与多层验证

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

把目标硬件与业务性能、算子与通信模型的验证误差、以及仿真器宿主成本分开，再判断哪些结论有实机对照。

<a id="tokensimv3-f7"></a>
## 原图卡：TokenSimV3 · 单节点、多节点和条件分层验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![单节点B200/B300吞吐和尾延迟、多节点吞吐与TTFT/E2E延迟、分层条件TTFT p50四组子图](../experimental/assets/arxiv-2026-tokensim-v3-F7.png)](../experimental/assets/arxiv-2026-tokensim-v3-F7.png)

**F7，物理 p6，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f7) · [原文](https://arxiv.org/pdf/2611.35704v1#page=6)。

**先看图：** (a) 与 (d) 都用了对数轴，是否在比较同一种延迟指标？(b) 线条越高是否一定越准确？

<details><summary>核对答案与选图建议</summary>

§4.1：单节点(a)的吞吐 tok/s、TTFT p90 秒、ITL p90 毫秒是三种不同单位/统计量，同图对数轴不表示可相加；(d)是按上下文区间和Agent行为分层的条件TTFT p50，并非整体p90。(b)(c)比较16×GB200 (8P:8D) 与24×GB300 (8P:16D)不同配置的硬件和模拟结果，吞吐接近程度才是准确性依据；32–256 GB200 lanes及384 GB300 lanes的误差7.1%–9.9%，正文另报七配置MAPE 13.1%，不能理解为所有点都在9.9%以内。B200各条件分层TTFT p50误差0.20%–7.47%，B300范围不同。数据为作者报告的实机/模拟对照，不是复现实验。

**数据 → 画法：** 把总体吞吐、尾延迟与条件分层验证分成子图，实际值和预测值并列而不混合量纲；跨平台同时标配置和分位数。 对读同源 [F1 目标工作负载](../gallery/papers/arxiv-2026-tokensim-v3.md#f1)、[F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3)、[F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f8"></a>
## 原图卡：TokenSimV3 · 宿主仿真时间、峰值内存与规模增长

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同LLM模拟器在单CPU核的执行时间及峰值RSS，256 GPU目标规模的固定请求与按GPU增长请求曲线](../experimental/assets/arxiv-2026-tokensim-v3-F8.png)](../experimental/assets/arxiv-2026-tokensim-v3-F8.png)

**F8，物理 p6，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f8) · [原文](https://arxiv.org/pdf/2611.35704v1#page=6)。

**先看图：** 57×加速指GPU生成token更快还是模拟器在CPU上更快？两条扩展曲线请求数量是否相同？

<details><summary>核对答案与选图建议</summary>

§4.1：左图Llama-3.1-70B、目标4×H100 TP4，不同输入提示词长度与请求到达速率、不同模拟器，测一颗绑定宿主CPU核的wall time和峰值RSS；7.9×–57.3×相对LLMServingSim 2.0，是仿真时间，不是生成速度；Vidur峰值RSS 1637 MiB对本模型182 MiB约9倍。右图是另一模型Qwen3-30B-A3B TP4 replicas：固定512请求 vs每GPU64请求（256 GPU时16384请求）；前者宿主1.94–3.94秒并非传统加速程序的吞吐强扩展，后者45.61秒、1.01 GiB RSS。目标GPU数量增加不意味着宿主用了256核。

**数据 → 画法：** 明确宿主核数、目标资源与固定/变化的工作量；峰值RSS写清单位和对应配置，不把仿真速度写成目标性能。 对读同源 [F1 目标工作负载](../gallery/papers/arxiv-2026-tokensim-v3.md#f1)、[F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3)、[F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f9"></a>
## 原图卡：TokenSimV3 · 稀疏算子采样下的预测误差与查询成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六类算子中位绝对百分误差、采样比例曲线与长上下文外推](../experimental/assets/arxiv-2026-tokensim-v3-F9.png)](../experimental/assets/arxiv-2026-tokensim-v3-F9.png)

**F9，物理 p7，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f9) · [原文](https://arxiv.org/pdf/2611.35704v1#page=7)。

**先看图：** 25%预算表示只运行四分之一工作负载吗？(a)(b)与(c)的误差统计是否一样？

<details><summary>核对答案与选图建议</summary>

§4.2：预算是保留候选算子测量训练形状比例，不是删去四分之三目标推理请求。六类算子跨B200/B300共12 strata，25%时TokenSimV3 mean median error 14.87%，不是总体逐请求MAPE；(b)误差随采样比例在25%附近出现转折，38.6μs vs 7.70ms是单次算子预测查询代价而非整次模拟或训练成本；(c)用≤8K或≤16K局部测量外推32K–128K decode-attention，报告MAPE 12.83%/9.92%，与前两图样本/聚合不同，也不直接证明完整1M上下文服务的预测误差。

**数据 → 画法：** 预算扫描要说清被采样的对象、训练/留出边界、统计聚合和查询单位；外推图明确训练长度上界与未见形状范围。 对读同源 [F1 目标工作负载](../gallery/papers/arxiv-2026-tokensim-v3.md#f1)、[F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3)、[F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f10"></a>
## 原图卡：TokenSimV3 · 集合通信拓扑拐点与模拟器扩展成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左侧rank扩展和每节点NIC注入带宽敏感性，右侧64次AllReduce的宿主耗时及峰值RSS](../experimental/assets/arxiv-2026-tokensim-v3-F10.png)](../experimental/assets/arxiv-2026-tokensim-v3-F10.png)

**F10，物理 p8，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f10) · [原文](https://arxiv.org/pdf/2611.35704v1#page=8)。

**先看图：** 左图的通信延迟和右图的CPU时间是否同一个时间？553×对所有ASTRA-sim配置都成立吗？

<details><summary>核对答案与选图建议</summary>

§4.2：左两图考查144种拓扑配置的目标通信延迟，8–256 ranks、1–32 nodes与12.5–200 GB/s每节点NIC注入；1N→2N的拐点约0.4→2.6ms，静态表未表达节点注入竞争。此处左图是不同模拟方法对照，实测厂商NCCL留出点的误差另在Table 2（83点，非左图所有点实机）。右两图是64个顺序1MiB AllReduce从8到1024 ranks的单CPU核实际模拟成本：1024 ranks时0.264秒，对ASTRA-sim flat Ring 146.10秒约553×，对hierarchical Ring 22.90秒约86.7×；44.1 MiB对391 MiB峰值RSS。不能把所有拓扑等同或把553×当目标通信快了553倍。

**数据 → 画法：** 配图并列目标时延与宿主成本并标不同分量；图注明确基线拓扑，真实测量验证与模型之间对照分别标识。 对读同源 [F1 目标工作负载](../gallery/papers/arxiv-2026-tokensim-v3.md#f1)、[F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3)、[F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>
