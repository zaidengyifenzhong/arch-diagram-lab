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

<a id="tokensimv3-f11"></a>
## 原图卡：TokenSimV3 · 缓存保留策略与L2容量反转

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同KV策略吞吐及TTFT p50双轴，以及3档L2容量下APC与Quota分组柱](../experimental/assets/arxiv-2026-tokensim-v3-F11.png)](../experimental/assets/arxiv-2026-tokensim-v3-F11.png)

**F11，物理 p9，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f11) · [原文](https://arxiv.org/pdf/2611.35704v1#page=9)。

**先看图：** 为什么(a)中减少抢占的策略有收益，而(b)中零抢占策略并不是所有容量下都更快？

<details><summary>核对答案与选图建议</summary>

§4.3：两子图都是8×B200上的模拟DeepSeek-V4-Pro，但不同工作负载：(a)为64棵fan-out agent树，262K共享前缀、4子分支、131K私有token、120s工具暂停；Q-Win使抢占32→1、吞吐34.14→41.07 tok/s、TTFT p50 745.1→494.2s。(b)为32棵deep-research树，每树8个786K子分支；16GiB/rank L2时Quota消除294次抢占，6.31→8.91 tok/s；64–256GiB时较快恢复使APC可更高并行，反而胜保守配额。两个子图不同负载，不能把吞吐绝对值直接相减；(a)吞吐轴从25开始且红线是另一单位，(b)从零开始。

**数据 → 画法：** 策略演进并列性能与副作用，再以分组柱展示资源变化下排序是否反转；注意截断轴及任务规模，并报告抢占次数等机制证据。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f12"></a>
## 原图卡：TokenSimV3 · 缓存控制开关消融与跨层写回

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Q/W/R三位组合对吞吐和重计算，以及L3 DRAM/SSD写策略吞吐与写流量](../experimental/assets/arxiv-2026-tokensim-v3-F12.png)](../experimental/assets/arxiv-2026-tokensim-v3-F12.png)

**F12，物理 p9，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f12) · [原文](https://arxiv.org/pdf/2611.35704v1#page=9)。

**先看图：** 为什么跳过L1→L2写入反而有害，而选择性L2→L3写回能够降低写流量？

<details><summary>核对答案与选图建议</summary>

§4.3：(a)按Q/W/R的三位组合展示8种设置，W=1表示跳过L1→L2恢复备份，四组吞吐均下降；重算254→329,214 token约1296倍，41.07→31.99 tok/s。图橙轴单位千token (ktok)，不能将图读数329当成329 token。(b)在L2→L3持久化边界比较四种策略及两种介质的吞吐；保留活跃L2备份而选择性过滤一次性后缀，写流量581.4→87.7 GiB、−85%，不同层的恢复/持久化用途不同。红线并未分别标两介质写流量，不能擅自分配两条对应数值。都是模拟结果，不能泛化为真实设备的耐久收益。

**数据 → 画法：** 消融时展示完整开关组合而非只按开启数量比较；跨层机制应展示各边界及其独立的后果指标，双轴明确标千token或GiB。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f13"></a>
## 原图卡：TokenSimV3 · P/D资源配比与AF解耦的条件性收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![P/D算力与KV传输带宽比例的2D最优配置矩阵及相对goodput，AF上下文扫描和6轮Agent结果](../experimental/assets/arxiv-2026-tokensim-v3-F13.png)](../experimental/assets/arxiv-2026-tokensim-v3-F13.png)

**F13，物理 p10，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f13) · [原文](https://arxiv.org/pdf/2611.35704v1#page=10)。

**先看图：** (a)(b)的1.70×增益是不是所有设备上的通用倍数？(c)(d)还能直接沿用这一分母吗？

<details><summary>核对答案与选图建议</summary>

§4.4：(a)(b)Qwen3-30B-A3B、8 worker同资源预算，横轴P/D KV传输比例r_B、纵轴算力比例r_C。每格标最优P:D及对固定4P:4D的合格goodput比值，0.5/0.5选6P:2D得1.70×；4P:4D只在3/9格最优。注意2.0/2.0格原图标3P:5D(1.13×)，正文写1.18×，保留差异不自行更改。(c)是另一模型DeepSeek-V4-Pro、16×B200，实线吞吐与虚线MFU用不同轴，192K约8569→10204 tok/s，256K接近；(d)六轮Agent goodput/JCT p90又包含异构8GB200+8GB300。后两图的基线是colocated方案，不是固定4P:4D；原图量化是模拟设计探索，不是全部实机测量。

**数据 → 画法：** 二维最优选择用配置文字加相对基线色阶；折线扫参数保留同一参照。不同模型与硬件应单独标明，不能把所有面板当一套分母。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f14"></a>
## 原图卡：TokenSimV3 · AF阶段分解、尾延迟、合格吞吐与重叠占比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种AF配置的step分解，以及不同并发的ITL p99、40ms合格goodput、256并发重叠/忙碌/JCT指标](../experimental/assets/arxiv-2026-tokensim-v3-F14.png)](../experimental/assets/arxiv-2026-tokensim-v3-F14.png)

**F14，物理 p10，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f14) · [原文](https://arxiv.org/pdf/2611.35704v1#page=10)。

**先看图：** (a)的2.97×步骤加速、(c)的29.4×合格goodput和(d)的JCT p95降低是同一个指标吗？

<details><summary>核对答案与选图建议</summary>

§4.4：(a)8×B200 6A:2F，步骤时间43.1ms不因仅重叠而降，聚合加重叠成为14.5ms（2.97×），非整个Agent加速。(b–d)为另一12×B200 (4P+4A+4F)，TP抖动CV=0.25、1% fabric重试；(b) ITL p99对40ms SLO，(c)合格token goodput而非总吞吐，256并发异步9334 tok/s对有序317，约29.4×；384并发有序0，不能用零作分母。正文报告ready-first+batch使重叠31.5%→82.7%，JCT p95由2.15到1.65s（时间下降23.6%，与图中约31% speedup分别是减幅和反比增幅，不是矛盾）。(d)横轴三种不同百分比不是可加组成项，F6时间线重复引用82.7%也不是独立实验证据。

**数据 → 画法：** 用堆叠绝对时长解释瓶颈，用尾延迟和门限合格吞吐验证服务目标；零基线显示绝对值，不宣称无穷倍，区分耗时减幅与加速比。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f15"></a>
## 原图卡：TokenSimV3 · SRAM加速器验证、时延分解及布局可行性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Groq LP30实测参照与模拟速度，三种步骤分解，布局/批量扩展和算力效率扫描](../experimental/assets/arxiv-2026-tokensim-v3-F15.png)](../experimental/assets/arxiv-2026-tokensim-v3-F15.png)

**F15，物理 p11，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f15) · [原文](https://arxiv.org/pdf/2611.35704v1#page=11)。

**先看图：** 图(a)拟合10K后在100K的预测误差与(c)(d)模拟布局搜索是否是同一类证据？

<details><summary>核对答案与选图建议</summary>

§4.5：256-chip Gemma-4-31B，(a)参照Artificial Analysis在10K/100K外部测量；仅10K拟合一个operator-launch参数0.200→0.184μs，再留出100K误差4.66%，不等于所有配置的实测验证。(b)原始模型10K步骤311.8μs中边界205.2μs（65.8%）+集合启动61.0μs（19.6%），不是实机直接分项测量。(c)每chip 500MB容量约束筛36布局，10K 7组、100K 1组可行；缺曲线点未必是0性能。TP16×PP16在B=8的模拟吞吐增加，但MFU仍低于0.6%（右轴）。(d)才改变模型compute效率参数观察敏感性；不代表实际硬件改造。

**数据 → 画法：** 将外部测量/拟合点/留出点与纯仿真搜索分面板；可行性过滤明确数量和容量约束，缺点不要填0，阶段分解注明模型来源。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="tokensimv3-f16"></a>
## 原图卡：TokenSimV3 · HBF存储组织与预取预算的多指标取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SSD/HBF不同调度的吞吐和JCT、对数暴露读等待和L1命中、NAND写流量及预取效用与预算结果](../experimental/assets/arxiv-2026-tokensim-v3-F16.png)](../experimental/assets/arxiv-2026-tokensim-v3-F16.png)

**F16，物理 p11，arXiv:2611.35704v1，样本外Agentic LLM服务仿真预印本。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tokensim-v3.md#tokensimv3-f16) · [原文](https://arxiv.org/pdf/2611.35704v1#page=11)。

**先看图：** 更大的预取预算会不会总是提高命中效用？图中双轴线分别对应什么单位？

<details><summary>核对答案与选图建议</summary>

§4.5：8×B200、128并发32轮Qwen3-30B-A3B、128K上下文的模拟探索；SSD-24为192GB近HBM，HBF-1/2为96GB近HBM且远端容量/带宽也变，不能把差异全部归因于介质。调度组合包括读优先、限写16GB/s、复用准入及工具暂停预取；HBF-1暴露读等待527→5.8s（约91倍），但(a)吞吐与JCT p50不同轴，(b)等待为对数秒、L1命中为百分比。(c)写流量图用TiB（14.5→1.7），正文用十进制TB（15.93→1.87），约相符，不宜混读；预取效用在0.25–1GiB约27%峰值、4–16GiB约16%，不是L1 hit；(d)不同预取/调度的吞吐和JCT曲线为预算扫描，不能直接与(a)单点绝对值混算（正文无相同配置的充分证明）。未报告真实HBF耐久性实测。

**数据 → 画法：** 资源取舍多图分别标单位及调度基线，区分读等待、命中率、预取效用与写流量；对数量级差异使用对数轴，容量扫描展示收益回落。 对读同源 [F3 仿真框架](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) 与 [F4 缓存状态](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)。

</details>

<a id="gem5-cimd-f4"></a>
## 原图卡：gem5-CIMD · 不同位宽及操作数规模的目标吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![11种CIM工作负载在INT8、INT16和INT32下的8K、40K、500K元素规模分组对数吞吐柱](../experimental/assets/arxiv-2026-gem5-cimd-F4.png)](../experimental/assets/arxiv-2026-gem5-cimd-F4.png)

**F4，物理 p7，arXiv:2610.08186v1，样本外基于 gem5 的 DRAM 子阵列内计算模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-gem5-cimd.md#gem5-cimd-f4) · [原文](https://arxiv.org/pdf/2610.08186v1#page=7)。

**先看图：** 三组柱能否证明 gem5-CIMD 模拟得更快，也能否证明目标 CIM 系统超过 CPU/GPU？

<details><summary>核对答案与选图建议</summary>

§IV-C：11种 microworkloads，8K/40K/500K 元素及 INT8/16/32，纵轴 GOps/s 是模拟目标端运算吞吐（对数轴），不是运行模拟器的宿主时间或每秒模拟周期。计时含 CIM 操作前脏缓存行回写，40K 元素可放入 L2，影响比较；结果只来自单 bank（§V），没有 CPU/GPU 性能对照。§IV-B 的周期准确性另以分析模型/MIMDRAM 和表 IV 比较，0.2–12% 是特定命令工作负载偏差，不是由本柱图得到的准确率。KNN 是另一个端到端案例，本 F4 不是 KNN 总延迟。

**数据 → 画法：** 位宽改变时分面、数据规模按同一图例分组，量级差距用对数轴；目标吞吐、宿主仿真速度、与参考值的配对误差分图呈现。 同源对读 [F2 指令、地址与控制器流程](../gallery/papers/arxiv-2026-gem5-cimd.md#f2)：模拟目标端吞吐与软件/硬件接口不是同一指标。

</details>

<a id="naviq-f1"></a>
## 原图卡：Naviq · Vivado 模拟宿主成本与传输规模

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BRAM端点不同hop count及RTL/SystemC模式下总传输KB与仿真分钟数](../experimental/assets/arxiv-2026-naviq-F1.png)](../experimental/assets/arxiv-2026-naviq-F1.png)

**F1，物理 p3，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f1) · [原文](https://arxiv.org/pdf/2611.02023v1#page=3)。

**先看图：** 红色32-hop RTL曲线的45分钟，是被模拟的BRAM访问耗时吗？

<details><summary>核对答案与选图建议</summary>

§3：Vivado 2025.1 在24-core Xeon 8168、64GB宿主上运行，AXI4-MM traffic generator 与 BRAM endpoint 之间改变 hop 数、数据总量和模型。32 hop、1MB 用 RTL 约45分钟、SystemC约15分钟，是宿主仿真成本而非目标延迟；较快 SystemC 模型不能自动提供相同准确性。F1 还没有 Naviq 数据，因此不能从这里计算其81–182倍加速；该结果在表1的另一组验证。

**数据 → 画法：** 动机图可按传输总量扫描，模型及距离分色/线型；宿主计时单位和目标端计量独立标明，不跨实验重算倍数。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="naviq-f5"></a>
## 原图卡：Naviq · 对照 RTL 参照的平均事务延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![固定两跳下Naviq和Vivado的读写平均NoC周期随事务payload变化](../experimental/assets/arxiv-2026-naviq-F5.png)](../experimental/assets/arxiv-2026-naviq-F5.png)

**F5，物理 p5，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f5) · [原文](https://arxiv.org/pdf/2611.02023v1#page=5)。

**先看图：** 四条线接近，是否意味着真实硬件的每笔事务都预测准确？

<details><summary>核对答案与选图建议</summary>

§5.1：固定两跳，2B–1KB，每个尺寸200读和200写，绘制平均 NoC cycles；两类平均差1.03/1.04周期，最大延迟未画。参照是 Vivado RTL NoC 模型，不是实测实物。随后20个更复杂配置为冻结参数后的独立评估，表1按式(1)以 max(Naviq,Vivado) 为相对差分母，类别平均延迟准确率至少97.6%、带宽99.9%，宿主仿真加速81–182倍，不是F5各点或通用实测误差。

**数据 → 画法：** 参考与预测在同一负载、同单位、同统计量配对，读写独立图例；另列最大/尾部误差、真实硬件验证和运行速度。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="foldsim-f9"></a>
## 原图卡：FoldSim · FPGA容量、宿主频率、每目标周期代价与模拟速率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Mid/Full GPU、4/8 SM及64/1024节点的LUT%、clock MHz、 host cycles/target cycle和rate kHz](../experimental/assets/arxiv-2026-foldsim-F9.png)](../experimental/assets/arxiv-2026-foldsim-F9.png)

**F9，物理 p9，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f9) · [原文](https://arxiv.org/pdf/2611.26472v1#page=9)。

**先看图：** 同一对数轴上的四种颜色柱能否直接比较高低来判断综合性能？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2：分别是一个 V80的LUT百分比、宿主FPGA时钟MHz、每目标周期所需宿主周期 H、目标模拟速率 kHz；H与时钟共同决定耗时 H/f，四种量纲不宜横比柱高。虚线100%为一FPGA LUT容量；未折叠大型设计超额是资源估算，并没有实际在一张V80跑完。4/8-SM 和 datacenter FoldSim在FPGA实施，small/mid GPU及token baseline结合Verilator测H及routed FPGA clock估算；FireSim datacenter为引用[17]已出版结果，不同FPGA数，不是本实验重新实测。

**数据 → 画法：** 容量、频率、周期代价和吞吐优先分面，明确估算/实测/引用以及未能fit的项，不把未运行设计填0或伪造速度。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f10"></a>
## 原图卡：FoldSim · 已布线内核的多类 FPGA 资源分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个routed design的LUT、flip-flop、BRAM、UltraRAM及DSP堆叠占单V80各资源百分比](../experimental/assets/arxiv-2026-foldsim-F10.png)](../experimental/assets/arxiv-2026-foldsim-F10.png)

**F10，物理 p9，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f10) · [原文](https://arxiv.org/pdf/2611.26472v1#page=9)。

**先看图：** 柱顶不是100%，可以把堆叠理解为每个设计内部组成比例吗？

<details><summary>核对答案与选图建议</summary>

§5.2、表4：每类资源的分母分别是一张V80该资源的可用总量，柱顶表示已使用量而非100%内部组成。颜色区分共享逻辑、独立状态、link memories、调度控制、虚拟化及目标内存模型；class shell轮廓是子集。不同资源百分比不能相加成FPGA整体使用率；柱顶数字是资源绝对数量（如LUT/flip-flop的k单位、RAM/DSP个数），纵轴才是占该资源的比例，不证明设计可仅凭单资源容量完成布线。

**数据 → 画法：** 多类型资源用共享容量分母、分别分面和柱顶合计，局部组件边界单独画；缺少时钟/布线证据不宣称所有设计可部署。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f11"></a>
## 原图卡：FoldSim · 已布线的8-SM FPGA宿主放置结果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Alveo V80供8-SM模拟的物理布局输出、三SLR和按折叠部件着色](../experimental/assets/arxiv-2026-foldsim-F11.png)](../experimental/assets/arxiv-2026-foldsim-F11.png)

**F11，物理 p10，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f11) · [原文](https://arxiv.org/pdf/2611.26472v1#page=10)。

**先看图：** 这张布局图是目标GPU的真实芯片显微照片吗？

<details><summary>核对答案与选图建议</summary>

§5.2：这是8-SM目标折叠后在宿主V80上的已布线路由设计显示，着色指不同折叠部件；缓存/内存接口接近HBM，跨SLR复制体通过link state storage相接。作者说明跨三个SLR的布线可在计划II=256不增加的条件下实现；这不是目标GPU实际芯片照片、真实目标SM物理放置或目标周期加速证明。与F10资源分配、表4 routed resource和时钟一起读。

**数据 → 画法：** 布局图注明工具输出、宿主器件和颜色含义，别当目标芯片图；把资源及时间结果另图和版本说明。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f12"></a>
## 原图卡：FoldSim · 层级折叠前后的 LUT 对数资源比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4/8 SM GPU类和64/1024节点datacenter类的unfolded与folded LUT分组柱、各类缩减倍数](../experimental/assets/arxiv-2026-foldsim-F12.png)](../experimental/assets/arxiv-2026-foldsim-F12.png)

**F12，物理 p10，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f12) · [原文](https://arxiv.org/pdf/2611.26472v1#page=10)。

**先看图：** 所有类的9.5×、18×倍数能否相加成整个折叠系统的节省比例？

<details><summary>核对答案与选图建议</summary>

§5.2：4 SMs→8 SMs 的未折叠逻辑估计7.26M→15.1M LUT，折叠类级 footprint 764k→853k，all classes约9.5×→18×；64→1024节点约15×→193×。该图类级统计不同于包含模拟 shell/内存等的整内核 F9/表4（8SM约16×）；每类节省为本组未折叠/折叠面积比，不能相加或无权求平均。纵轴LUT log，读取实际数量或明确倍率，不由柱高线性差推倍数。

**数据 → 画法：** 用对数绝对资源并标明配对和各倍数分母；将类级统计与整体已布线资源区分，并注明未折叠是估算。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f13"></a>
## 原图卡：FoldSim · 编译实例复用、计划 II 与实测 H

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个规模的编译结果、每副本服务实例数、各class副本数、II/H、SLR跨链路、状态及估算/布线频率](../experimental/assets/arxiv-2026-foldsim-F13.png)](../experimental/assets/arxiv-2026-foldsim-F13.png)

**F13，物理 p11，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f13) · [原文](https://arxiv.org/pdf/2611.26472v1#page=11)。

**先看图：** 每副本服务实例的最大值是否等于整系统实际每目标周期的宿主周期数 H？

<details><summary>核对答案与选图建议</summary>

§5.6：横条长度为每副本服务实例个数（对数），橙色标注例如 512→4 是目标实例总数→配方给定的物理副本数，而非512个物理单元。4SM/8SM lane每副本128/256，II=128/256，H=128.1/256.0；64节点最大37实例/副本但依赖令 II=45，H=81.6；1024节点状态分页令 II=5119，H=5198。下方 SLR groups、跨链路及 state 记录编译结果，Beacon 预计频率150、150、81 MHz对应建成200、172、85 MHz（a/b/d）；预测并非保证可布线。工程时间和设计吞吐不同。

**数据 → 画法：** 配方输入（实例→副本）、编译结果、计划II、真实H与频率预估/实现分别用独立标记；数量跨度大用对数，不把计划排程等同实际性能。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f14"></a>
## 原图卡：FoldSim · 静态调度相对token调度的资源与周期差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Mid GPU和Full GPU两面板的Static/token比值（LUT、FF、wire delay、clock、host cycles）](../experimental/assets/arxiv-2026-foldsim-F14.png)](../experimental/assets/arxiv-2026-foldsim-F14.png)

**F14，物理 p11，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f14) · [原文](https://arxiv.org/pdf/2611.26472v1#page=11)。

**先看图：** 每条蓝柱都越小越好吗？Full GPU 的 -31% 是否是严格同类配置的消融？

<details><summary>核对答案与选图建议</summary>

§5.3：横轴 Static/token，1为token基线；LUT、FF、wire delay、host cycles较低通常有利，但 clock MHz 提高有利，+14%/+21% 不是成本变差。Mid GPU的同类匹配静态II=19、token H=20；Full GPU H=32.1→22.2，正文同时指出两者class配置不同，虽段首称相同class/copy，不能把-31%全归因于排程机制。图中的比值和原始数值不是实测目标CPU速度；H与clock共同决定模拟速率。

**数据 → 画法：** 归一化柱画出共同1参考线、标指标方向、原始值与配对基线；配置不匹配时显式降格为方案比较，不写成控制变量消融。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f15"></a>
## 原图卡：FoldSim · FireSim 相对吞吐与每 FPGA 归一化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Small/Mid GPU应用逐项FireSim/FoldSim每目标周期时间比，以及1024节点FPGA数、目标周期/s、每FPGA周期/s](../experimental/assets/arxiv-2026-foldsim-F15.png)](../experimental/assets/arxiv-2026-foldsim-F15.png)

**F15，物理 p11，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f15) · [原文](https://arxiv.org/pdf/2611.26472v1#page=11)。

**先看图：** 每FPGA吞吐超过FireSim约1.22×，是否表示1024节点的全系统仿真更快？

<details><summary>核对答案与选图建议</summary>

§5.1/§5.3：F15(a)纵轴 FireSim 时间/ FoldSim 时间（等价吞吐比），11应用 small 1.12–1.26×、mid 1.06–1.22×，小/中GPU由Verilator H与routed FPGA clock组合；full GPU的FireSim无法fit单V80，虚线无对比值，FoldSim 93.7ns/target cycle单列。F15(b) FireSim引用[17] 256 FPGA、3.42M目标cycles/s vs FoldSim 1 V80、16.3k；每FPGA约13.4k vs16.3k，1.22×是归一化效率，整系统FoldSim吞吐约为FireSim的0.48%。不同设备/节点配置和网络工作负载，非受控同硬件测量；并非目标CPU执行加速。

**数据 → 画法：** 相对图注明比值方向、固定负载与缺失基线；总吞吐、设备数量及单位设备成本分面，归一化指标不替代绝对指标。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="foldsim-f16"></a>
## 原图卡：FoldSim · 状态虚拟化的宿主存储与目标周期代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4/8 SM on-chip对HBM、64/1024节点HBM情况下的state MB、UltraRAM个数、II与H对数柱](../experimental/assets/arxiv-2026-foldsim-F16.png)](../experimental/assets/arxiv-2026-foldsim-F16.png)

**F16，物理 p11，arXiv:2611.26472v1，样本外单 FPGA 层次折叠的 cycle-exact RTL 模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-foldsim.md#foldsim-f16) · [原文](https://arxiv.org/pdf/2611.26472v1#page=11)。

**先看图：** 把状态从片内迁往HBM，节省UltraRAM是否自动意味着更快模拟？

<details><summary>核对答案与选图建议</summary>

§5.4：4SM将大部分状态5.0MB放入HBM节170 UltraRAM，但H 128→195（仅L2数组存HBM的实际routed image H=128.1）；8SM的9.7MB外移节179，H 256→261，较长调度较好隐藏宿主等待。64/1024节点HBM状态119MB/1.9GB，超过V80片内BRAM/URAM共86MB；64节点II45/H81.6，1024节点II5119/H5198。蓝/绿/紫组合是不同量纲（MB、数量、周期），同一log轴不能直接按高度比较；H不是目标DRAM速度，仍需宿主时钟f。

**数据 → 画法：** 多资源/延迟权衡优先用分面、明确绝对值、存储位置与对照；用II/H对比展示等待开销，避免把计划间隔和实际速率混同。 同源对读 [F3 映射方案](../gallery/papers/arxiv-2026-foldsim.md#f3)、[F4 目标与宿主周期](../gallery/papers/arxiv-2026-foldsim.md#f4)、[F5 层级折叠](../gallery/papers/arxiv-2026-foldsim.md#f5)、[F6 状态搬运](../gallery/papers/arxiv-2026-foldsim.md#f6)、[F7 目标内存计时](../gallery/papers/arxiv-2026-foldsim.md#f7)。

</details>

<a id="gpu-locality-f3"></a>
## 原图卡：GPU-Locality：数据布局×CTA分配的绝对远程流量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![12种GEMM五配置的两面板分组柱图，纵轴远程HBM流量GB](../experimental/assets/arxiv-2026-gpu-locality-F3.png)](../experimental/assets/arxiv-2026-gpu-locality-F3.png)

**F3，物理 p2，arXiv 2606.11716v1，样本外，功能级仿真流量，不是实机测量。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-gpu-locality.md#gpu-locality-f3) · [原文](https://arxiv.org/pdf/2606.11716v1#page=2)。

**先看图：** 橙色在 Up_X 比 RR 小很多，为什么 Down_X 就不再同样占优？能否从柱高推断端到端加速？

<details><summary>核对答案与选图建议</summary>

F3 两面板分别 Qwen3-30B MoE 与 Llama3.1-70B MLP，每个六种 FFN GEMM（Up/Down 的 X、dX、dW）。同一形状固定 row-major traversal，比较 4 KB RR 及 row/col data × row/col CTA 四组合；纵轴是绝对远程 HBM GB，不是远程占比、带宽或执行时间。§III 固定 BF16 与 (128,128,32) tile，L2 同时缓存近端与远端访问；作者报告最大约90×减少，非全部工作负载的共同倍数。图中低柱也不能直接取为零；不同 GEMM 形状涉及不同总流量。

**数据 → 画法：** 多工作负载、多个离散策略用分组柱与共享绝对单位；保留共同参考，切勿把字节减少直接改称加速比。 对读 [F1/F2 目标硬件与数据映射](../gallery/papers/arxiv-2026-gpu-locality.md)。

</details>

<a id="gpu-locality-f4"></a>
## 原图卡：GPU-Locality：固定放置后的遍历顺序相对流量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型的 row-major、col-major、2D block-swizzle 归一化远程流量对数柱图](../experimental/assets/arxiv-2026-gpu-locality-F4.png)](../experimental/assets/arxiv-2026-gpu-locality-F4.png)

**F4，物理 p2，arXiv 2606.11716v1，样本外，功能级仿真流量，不是实机测量。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-gpu-locality.md#gpu-locality-f4) · [原文](https://arxiv.org/pdf/2606.11716v1#page=2)。

**先看图：** 为什么所有蓝柱都是1？绿色低于1是否证明它比每一种1D遍历都优？

<details><summary>核对答案与选图建议</summary>

F4 只改变 CTA traversal，固定4 KB RR，分母是各自 GEMM 的 row-major 远程流量，纵轴 log scale；蓝柱为1，绿柱低表示相对该基准流量下降，1以下不是负值。Qwen Up_dW 绿柱高于1而 Llama Up_dW 明显高于1；须和同组橙柱比较才能判断是否胜过最佳1D。右端 geomean 汇总相对比值；§III 报告对最佳1D最高5.1×、几何均值改善27.5%，并非每根绿柱直接以最佳1D归一。图不证明真实 GPU 延迟/功耗提升；§IV 说明模型功能级、wave lockstep 且无绝对性能预测。

**数据 → 画法：** 跨尺度归一化用对数轴、显式1参考及逐组分母；若论点是最佳策略比较，要另说明 best-1D 的分母与汇总口径。 对读 [F1/F2 目标硬件与数据映射](../gallery/papers/arxiv-2026-gpu-locality.md)。

</details>

<a id="dram-cache-f4"></a>
## 原图卡：DRAM-Cache：受控流量验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![全hit、全miss-clean、全miss-dirty在三种读写比例下的有效流量GB/s](../experimental/assets/arxiv-2023-dram-cache-F4.png)](../experimental/assets/arxiv-2023-dram-cache-F4.png)

**F4，物理 p5，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f4) · [原文](https://arxiv.org/pdf/2303.13029v1#page=5)。

**先看图：** 两个miss柱几乎一样高，是否证明dirty写回不增加内存访问？

<details><summary>核对答案与选图建议</summary>

§III-C 使用 traffic generator 替代 LLC/CPU，控制读写比例、miss ratio 和 dirty/clean eviction；运行10 ms 模拟时间至饱和。纵轴是 LLC 侧有效流量，非近/远两接口总流量。纯读全hit 29.94 GB/s 接近单 HBM2 通道有效带宽（理论32）；写命中多一次 DRAM cache 访问，全miss 有额外访问。dirty 写回仍发生，只是该配置远侧 DDR4 可承担额外写，而 cache pipeline 已饱和；相似柱高不等于没有写回。无硬件实测对比，验证为受控行为合理性。

**数据 → 画法：** 离散流量类型与极端条件用分组柱，写清测点、饱和条件与理论峰值的不同。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f5"></a>
## 原图卡：DRAM-Cache：保留绝对性能与无缓存归一化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一组workload上HBM2 cache与DDR4 only的BIPS，以及相对无缓存speedup](../experimental/assets/arxiv-2023-dram-cache-F5.png)](../experimental/assets/arxiv-2023-dram-cache-F5.png)

**F5，物理 p5，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f5) · [原文](https://arxiv.org/pdf/2303.13029v1#page=5)。

**先看图：** 为什么32 GB/s的HBM2 cache比19.2 GB/s的DDR4-only慢？下面蓝柱分母是什么？

<details><summary>核对答案与选图建议</summary>

§IV 比较相同1/8目标系统，HBM2 作 cache + DDR4 backing vs DDR4 only；无额外 far link 延迟。上图是 BIPS（giga instructions/s），下图每 workload 的 HBM2-cache BIPS / DDR4-only BIPS，均低于1；bt 因进入不同程序阶段在该比较剔除。F6–9 用 miss、hit类型与接口带宽解释额外访问争用。这里仅为给定 baseline、容量与工作集，不是所有 DRAM cache 架构都变慢。

**数据 → 画法：** 成对展示绝对值和明确基准的归一化比；保持 workload 次序与剔除规则，帮助读者反查。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f6"></a>
## 原图卡：DRAM-Cache：miss比例与BIPS配对

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GAPBS和NPB各workload的DRAM cache miss ratio百分比](../experimental/assets/arxiv-2023-dram-cache-F6.png)](../experimental/assets/arxiv-2023-dram-cache-F6.png)

**F6，物理 p5，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f6) · [原文](https://arxiv.org/pdf/2303.13029v1#page=5)。

**先看图：** miss ratio的分母是指令数还是cache请求数？为什么F6出现F5没有的bt？

<details><summary>核对答案与选图建议</summary>

§IV 定义 miss ratio = miss accesses/(miss+hit accesses)。GAPBS 多在20–50%，NPB 的 cg 接近100%、is 约80%，bt 约50%；F6 保留 bt 的访问特征但 F5 剔除不同程序阶段的性能比较。相同 miss ratio 不代表相同 miss per kilo-instruction，更不推出相同 BIPS；F7 需换分母。20% 是这组观察，不是普适阈值。

**数据 → 画法：** 比例图显式写分母；和跨图对照时注明样本是否一一对应。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f7"></a>
## 原图卡：DRAM-Cache：MPKI分解四类miss

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每千指令的Read/Clean、Read/Dirty、Write/Clean、Write/Dirty堆叠柱](../experimental/assets/arxiv-2023-dram-cache-F7.png)](../experimental/assets/arxiv-2023-dram-cache-F7.png)

**F7，物理 p6，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f7) · [原文](https://arxiv.org/pdf/2303.13029v1#page=6)。

**先看图：** 四种颜色比例是不是四类请求在全部请求中的百分比？能否与F8合并？

<details><summary>核对答案与选图建议</summary>

F7 堆叠总量是 miss per thousand instructions（MPKI），四种组合按 demand read/write 与被替换 cache line clean/dirty 分类。分段表示每千指令对应数量，总高不是100%；F8 的 HPKI 分母也为千指令，才可在同 workload、同配置条件下对读 miss/hit 的频率。dirty miss 可能增加远端写回；段高不是 DRAM 周期。

**数据 → 画法：** 对有共同分母的类别用绝对堆叠柱，区分每千指令频率与访问内占比。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f8"></a>
## 原图卡：DRAM-Cache：HPKI与写命中优化机会

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每千指令的read-hit与write-hit堆叠柱](../experimental/assets/arxiv-2023-dram-cache-F8.png)](../experimental/assets/arxiv-2023-dram-cache-F8.png)

**F8，物理 p6，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f8) · [原文](https://arxiv.org/pdf/2303.13029v1#page=6)。

**先看图：** 高write-hit频率是不是一定意味着BEAR-Wr-Opt获得高加速？

<details><summary>核对答案与选图建议</summary>

F8 是 hit per thousand instructions（HPKI），绿为 write hit、蓝为 read hit；bc 绿段明显、pr 绿段很小，§V 说明 tc 即便 write hit 多，dirty miss 造成 WB buffer backpressure 仍会限制收益，不能只按 write hit 频率排序 F10。BEAR-Wr-Opt 去掉写命中为 tag check 的 DRAM read，Oracle 再优化 clean miss。

**数据 → 画法：** 把机制机会的发生频率与实际性能分开画，用反例说明瓶颈可能转移。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f9"></a>
## 原图卡：DRAM-Cache：近远内存分别拆解利用带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每workload左右两个堆叠柱分别local read/write和far read/write GB/s](../experimental/assets/arxiv-2023-dram-cache-F9.png)](../experimental/assets/arxiv-2023-dram-cache-F9.png)

**F9，物理 p6，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f9) · [原文](https://arxiv.org/pdf/2303.13029v1#page=6)。

**先看图：** 为何每个workload画两根堆叠柱而不是一根合并？是否以各自峰值归一？

<details><summary>核对答案与选图建议</summary>

F9 用GB/s表示 cache 接口 local read/write 与 backing store far read/write 的传输带宽；不同接口的读写可以分别相加，但不可当成一个接口的利用百分比。§IV 给 HBM2 local 理论峰值32 GB/s、DDR4 far 19.2 GB/s；两者分别比较峰值。额外访问可能造成序列化和两边均不饱和，瓶颈不能从低利用单独推定。

**数据 → 画法：** 每资源独立堆叠，轴保留绝对单位和各自峰值参考，勿跨资源混用分母。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f10"></a>
## 原图卡：DRAM-Cache：两种协议优化相对原始缓存

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BEAR-Wr-Opt/Oracle相对baseline DRAM cache的speedup](../experimental/assets/arxiv-2023-dram-cache-F10.png)](../experimental/assets/arxiv-2023-dram-cache-F10.png)

**F10，物理 p7，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f10) · [原文](https://arxiv.org/pdf/2303.13029v1#page=7)。

**先看图：** 绿柱超过蓝柱，能否证明它超过没有DRAM cache的机器？

<details><summary>核对答案与选图建议</summary>

§V 中 BEAR-Wr-Opt 去掉write hit tag-check read，Oracle 使用假设零延迟的更大 SRAM tag/metadata 同时避免 clean miss 的无用读；F10 分母为 baseline DRAM cache 的 BIPS。大于1意味着对原始缓存改进；bt 因 Oracle 进入不同执行阶段而剔除。F11 才换为 no-cache baseline。Oracle 是探索上界的假设，不是已实现的物理成本。

**数据 → 画法：** 优化对比需写明分母，理想化配置另标假设，不能跨参考直接搬运speedup。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f11"></a>
## 原图卡：DRAM-Cache：相同优化改用无缓存参考

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BEAR-Wr-Opt和Oracle相对DDR4 only的speedup](../experimental/assets/arxiv-2023-dram-cache-F11.png)](../experimental/assets/arxiv-2023-dram-cache-F11.png)

**F11，物理 p8，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f11) · [原文](https://arxiv.org/pdf/2303.13029v1#page=8)。

**先看图：** 为什么同样两个优化，F10柱高大于1、F11却仍低于1？

<details><summary>核对答案与选图建议</summary>

F11 分母换成相同系统无 DRAM cache 的 DDR4-only BIPS，非 baseline cache；所以同一句“speedup”表示不同问题。两种优化仍不超过无缓存对照；Oracle 即便采用零延迟 tag/metadata，也仅在该配置下评价。bt 因不同执行阶段排除。后续高链路延迟改变条件，不能把这个结果外推。

**数据 → 画法：** 同一系列面板改变对照时把参考写在图题和纵轴定义；保留1参考线。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f12"></a>
## 原图卡：DRAM-Cache：远端链路时延三档扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DDR4和NVM backing两面板，各workload 100/500/1000ns的BIPS](../experimental/assets/arxiv-2023-dram-cache-F12.png)](../experimental/assets/arxiv-2023-dram-cache-F12.png)

**F12，物理 p9，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f12) · [原文](https://arxiv.org/pdf/2303.13029v1#page=9)。

**先看图：** 哪三档是图里的实际链路设定？为什么不能将下图全归因于链接延迟？

<details><summary>核对答案与选图建议</summary>

F12 图例是100/500/1000 ns，§VI 明确为 round-trip link latency；原图注第三档误重复100 ns，此处按图例与正文核对，不改原图。上/下分别 DDR4/NVM far memory，均为每workload的目标模拟 BIPS；两者理论带宽均19.2 GB/s但器件读/写时延不同。高延迟整体下降，NVM 部分 workload 相对差距缩小；bt/sp 在高延迟下受 dirty miss/WB buffer 限制。不要把器件变化当成仅扫描链路参数。

**数据 → 画法：** 固定系统用多档分组柱，改变器件另分面，原图注冲突时记录正文与图例证据。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="dram-cache-f13"></a>
## 原图卡：DRAM-Cache：固定链路档位的无缓存对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DDR4与NVM backing两面板，GAPBS/NPB的几何均值speedup](../experimental/assets/arxiv-2023-dram-cache-F13.png)](../experimental/assets/arxiv-2023-dram-cache-F13.png)

**F13，物理 p9，arXiv 2303.13029v1，样本外，gem5 目标系统模拟结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dram-cache.md#dram-cache-f13) · [原文](https://arxiv.org/pdf/2303.13029v1#page=9)。

**先看图：** F13的每根柱是某单个workload还是整个benchmark组的汇总？

<details><summary>核对答案与选图建议</summary>

原图注明 speedup 使用 workloads throughput 的几何均值，§VI 比较相同 far memory 与相同链路延迟下的有/无 DRAM cache；绿GAPBS、紫NPB，DDR4/NVM 面板不是共同跨器件基准。GAPBS 在远端延迟提高时趋于受益，NVM下三档均超过1；NPB未超过1。几何均值不能证明组内每个workload 都受益，也不是对 F12 不同器件 BIPS 的直接比值。

**数据 → 画法：** 分组汇总应写清组内统计、各自对照与1线；保留上一图的逐workload数据避免汇总遮蔽反例。 对读 [F1–3 模型、目标系统与统一 checkpoint](../gallery/papers/arxiv-2023-dram-cache.md)。

</details>

<a id="vc-hbm-f2"></a>
## 原图卡：VC-HBM：物理距离与fabric hop热消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左右两面板分别bank-to-TSV长度／堆叠高度、per-hop fabric energy／hop数的峰值DRAM温度](../experimental/assets/arxiv-2026-verti-channel-hbm-F2.png)](../experimental/assets/arxiv-2026-verti-channel-hbm-F2.png)

**F2，物理 p3，arXiv 2612.32492v1，样本外，热仿真/能量模型结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-verti-channel-hbm.md#vc-hbm-f2) · [原文](https://arxiv.org/pdf/2612.32492v1#page=3)。

**先看图：** 左图 VC-HBM、distributed TSV、planar HBM 的位置表示什么；右图的零hop曲线为何水平？

<details><summary>核对答案与选图建议</summary>

§IV-C 消融条件120 W logic、40 W原始 planar movement、15.7 Tb/s。F2(a) 横轴 bank-to-TSV route μm，曲线为4H/8H/12H；8H 下1850→200 μm 对应140.8→118.4°C，925 μm 为中间方案。F2(b) 横轴每hop能量 pJ/bit/hop、曲线0–3 hops；纵轴两面板均为模型峰值 DRAM温度。零hop不发生额外inter-CU hop热量，非能耗或访问时延为零。F3 系统评价的基准 load 和数据率不同，不能把这里的绝对温度直接相减。

**数据 → 画法：** 不同机制扫描用并列分面各保留单位，共享因变量；标设计点与受控条件；模型温度不可标为实测。 对读 [F1 垂直通道与局部数据路径](../gallery/papers/arxiv-2026-verti-channel-hbm.md#f1)。

</details>

<a id="vc-hbm-f3"></a>
## 原图卡：VC-HBM：负载-堆叠高度-温度约束

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FLAME-MoE、Llama-3.1-8B两组，3种height和2种拓扑在5档load上的分组柱与105°C线](../experimental/assets/arxiv-2026-verti-channel-hbm-F3.png)](../experimental/assets/arxiv-2026-verti-channel-hbm-F3.png)

**F3，物理 p4，arXiv 2612.32492v1，样本外，热仿真/能量模型结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-verti-channel-hbm.md#vc-hbm-f3) · [原文](https://arxiv.org/pdf/2612.32492v1#page=4)。

**先看图：** 105°C虚线是模型误差线还是保留阈值？normalized load=1.0有何物理条件？

<details><summary>核对答案与选图建议</summary>

§IV-C 系统评价以120 W逻辑、8.8 Tb/s 为 normalized load 1.0（消融15.7 Tb/s，不能混用）。F3 按4H/8H/12H 和 centralized planar/VC-HBM 比较峰值DRAM温度，橙色虚线105°C retention cap。§IV-D 报告 VC 在该 cap 支持 centralized planar 的1.28× normalized load，distributed planar 的1.07×；后者不在本图两套柱里。柱顶越过线仅说明该配置的峰值超出热约束，不是所有通道都超限或芯片失效。

**数据 → 画法：** 阈值型多配置扫描须标水平约束、归一化基准及所有图例；不能将离散点无条件插值为通用容量界限。 对读 [F1 垂直通道与局部数据路径](../gallery/papers/arxiv-2026-verti-channel-hbm.md#f1)。

</details>

<a id="vc-hbm-f4"></a>
## 原图卡：VC-HBM：峰值温度和符合阈值的通道数量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种映射/拓扑各在两个workload中的峰值温度柱，柱顶标低于105°C的通道数](../experimental/assets/arxiv-2026-verti-channel-hbm-F4.png)](../experimental/assets/arxiv-2026-verti-channel-hbm-F4.png)

**F4，物理 p4，arXiv 2612.32492v1，样本外，热仿真/能量模型结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-verti-channel-hbm.md#vc-hbm-f4) · [原文](https://arxiv.org/pdf/2612.32492v1#page=4)。

**先看图：** 为何FLAME-MoE natural VC-HBM仍高于105°C，但顶上写28/32？32/32又代表什么？

<details><summary>核对答案与选图建议</summary>

F4 在8H、1.0 normalized load 评价 centralized TSV、distributed natural/joint、VC-HBM natural/joint。柱是全系统峰值温度，标注是低于105°C的通道计数，以32为分母。FLAME-MoE natural VC-HBM峰值114.2°C但28/32低于阈值；joint 101.3°C且32/32。Llama uniform demand 下 natural/joint均104°C、32/32。FLAME-MoE 的 distributed natural→joint 峰值下降，却从23/32变成20/32，说明降低最大值不一定增加满足阈值的通道数。distributed joint 的任务移动未保证本地数据返回，VC联合映射同时移动数据归属。不是双轴叠加，也不是所有通道的平均温度；峰值压在阈值下才与全计数一致。

**数据 → 画法：** 对温度极值类指标同时给满足阈值的资源数量，以文字标注第二指标和分母；避免将计数与温度共用数值轴。 对读 [F1 垂直通道与局部数据路径](../gallery/papers/arxiv-2026-verti-channel-hbm.md#f1)。

</details>

<a id="duet-f2"></a>
## 原图卡：Duet：算子类别、batch与两种资源实测利用率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Linear projection和Attention QKᵀ两面板，PE/BW利用率随batch变化](../experimental/assets/arxiv-2026-duet-F2.png)](../experimental/assets/arxiv-2026-duet-F2.png)

**F2，物理 p3，arXiv 2612.35933v1，样本外，F2实机profiling、F8模拟器搜参。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f2) · [原文](https://arxiv.org/pdf/2612.35933v1#page=3)。

**先看图：** 绿色与蓝色加起来是不是100%？左图PE利用率是否真的达到100%？

<details><summary>核对答案与选图建议</summary>

F2 是 NVIDIA H100 NVL PyTorch CUDA kernels 实机 profiling，按各自峰值835 FP16 TFLOPS、3.9 TB/s 归一化；PE与BW分母不同，不是资源构成，不能相加。batch横轴按1、8、64、512、4096非等差排列；linear projection高batch计算利用率图中约65%，图内 Saturated 虚线约70%物理峰值，正文称趋向饱和而非确实100%；attention 带宽曲线约67%物理峰值而PE <1%。这是动机测量，不是 Duet 硬件实测或速度比。

**数据 → 画法：** 两个资源利用率共用百分比轴时显式注明各自峰值，保持相同batch轴，避免把曲线补成100%。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f8"></a>
## 原图卡：Duet：FC–KV边界设计搜索与布局对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个LLM的归一化速度比、FC region起始row、SAGAR和Duet-U/128参考线及Duet-O点](../experimental/assets/arxiv-2026-duet-F8.png)](../experimental/assets/arxiv-2026-duet-F8.png)

**F8，物理 p9，arXiv 2612.35933v1，样本外，F2实机profiling、F8模拟器搜参。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f8) · [原文](https://arxiv.org/pdf/2612.35933v1#page=9)。

**先看图：** 横轴右移是给FC更多行还是给KV更多？四幅子图峰值是否同样的row、同样的纵轴尺度？

<details><summary>核对答案与选图建议</summary>

§VI-A 每个点固定FC–KV boundary row、按§V alignment约束搜索FC partition，batch=256；向右意味着给KV更多rows。曲线先升后降是瓶颈从KV转向FC；MHA、GQA-2/4形状改变，四个子图不同横轴范围、纵轴上限。分母都是各模型SAGAR速度（1），平线Duet-U与Duet-128分别均匀和全灵活对照；Duet-O绿色高亮点是优化布局。作者列四模型1.86/2.11/1.69/1.67×及相对Duet-128的保持率，不能把曲线每点误作该最终方案或硬件实测。

**数据 → 画法：** 用small multiples固定指标与基线，显式标可选设计点、约束和轴范围；搜索图不能代替成本与最终端到端性能图。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f9"></a>
## 原图卡：Duet：速度、能量、面积和功率的多面板

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)五设计解码速度比与geo mean，(b)Compute/SRAM/DRAM归一化能量堆叠，(c)Duet-O面积/功率饼图](../experimental/assets/arxiv-2026-duet-F9.png)](../experimental/assets/arxiv-2026-duet-F9.png)

**F9，物理 p10，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f9) · [原文](https://arxiv.org/pdf/2612.35933v1#page=10)。

**先看图：** (a)1.73×与13.29×是同一分母吗？(b)堆叠和(c)饼图是否都是能量百分比？

<details><summary>核对答案与选图建议</summary>

§VI-B/C，batch128、各模型及输入输出长度固定比较；(a)柱以各workload SA速度为1，虚线注值1.73×是Duet-O相对SAGAR的跨组汇总，13.29×则相对SA。(b)能量各自SA归一为1，Compute/SRAM/DRAM堆叠为相对能量而非100%份额；Duet-O比Duet-U总能量多2.04%（额外weight reload）但快1.30×。(c)仅Duet-O的绝对面积11.57 mm²和功率38.83 W分解，DRAM power20.38 W计入功率，面积边界不等同。RTL综合28nm、CACTI、DRAMSim3与性能模拟共同产生估计，不是流片实测。

**数据 → 画法：** 多面板同一workload用相同次序，单独标每个指标分母和量纲；面积、功率、能量是三类指标，不能互换。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f10"></a>
## 原图卡：Duet：阵列布局与流水线的交互消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两模型和Average，SAGAR、Duet-U、Duet-O的w/o P与w/ P分组柱](../experimental/assets/arxiv-2026-duet-F10.png)](../experimental/assets/arxiv-2026-duet-F10.png)

**F10，物理 p10，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f10) · [原文](https://arxiv.org/pdf/2612.35933v1#page=10)。

**先看图：** 为什么添加流水线在Duet-U无明显提升，但在Duet-O有？1.87×的分母是Duet-O关闭流水线吗？

<details><summary>核对答案与选图建议</summary>

§VI-B，batch256、512 output tokens，Llama-2-7B context3050、Llama-3.1-8B context8K；六配置共用各模型SAGAR无流水线基准。Average中Duet-O从1.45×到1.87×，同配置打开流水线相对关闭约1.29×，不是1.87×；SAGAR和Duet-U近乎不变。均匀片段无法把空闲资源重新分给另一算子，布局和流水线为耦合改动。纵轴自约0.8起，不应用柱视觉长度替代比值。

**数据 → 画法：** 两因素交互用成对消融、同基准和明确纹理，必要时直接给同方案开关的比值；不把独立收益相加。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f11"></a>
## 原图卡：Duet：动态trace上的整段完成时间速度比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种trace每种四LLM的五设计分组柱，箭头相对SAGAR](../experimental/assets/arxiv-2026-duet-F11.png)](../experimental/assets/arxiv-2026-duet-F11.png)

**F11，物理 p11，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f11) · [原文](https://arxiv.org/pdf/2612.35933v1#page=11)。

**先看图：** 柱轴基准是SA，箭头为何不是对应绿柱高度？Arxiv和Mooncake都是原始时间戳吗？

<details><summary>核对答案与选图建议</summary>

§VI-D 三trace×四模型；Mooncake ToolAgent/Conversation保留真实arrival timestamps与input/output lengths，Arxiv没有timestamps，用Poisson到达、速率按Mooncake调节。柱是整段serve time相对SA速度比；虚线箭头Duet-O相对SAGAR，geo mean1.67×（相对SA14.85×）；不同请求序列不等同独立统一基线。Mixtral假设均衡专家激活，偏斜会削弱收益。不是线上部署的TPOT测量。

**数据 → 画法：** 分面trace组并区分真实输入/合成到达；箭头如用另一个基准，必须标明，后接单请求/单token体验图。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f12"></a>
## 原图卡：Duet：trace完成时间、动态batch与token TPOT分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGAR与Duet-O同横轴时间尺度的batch线/完成请求长度散点和TPOT分布](../experimental/assets/arxiv-2026-duet-F12.png)](../experimental/assets/arxiv-2026-duet-F12.png)

**F12，物理 p11，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f12) · [原文](https://arxiv.org/pdf/2612.35933v1#page=11)。

**先看图：** 上下图的batch纵轴是否同尺度？1.79×和12.5×是同一个性能指标吗？

<details><summary>核对答案与选图建议</summary>

Llama-3.1-8B Mooncake Conversation trace replay。F12(a/b)共用wall-time尺度，左轴active batch上限分别1000/200，绿点为在其完成时刻的请求output length（右轴0–2000），不是到达事件。SAGAR 12,717s、Duet-O 7,119s，总trace完成1.79×；(c) token share分布，平均TPOT 1.83 vs 0.15s（作者报告12.5×，显示值为四舍五入）、P99 2.03 vs0.28s。token粒度不同于请求延迟或trace整体完成比；不能从线高度直接比较batch。作者报告平均batch592 vs84、每迭代1.36 vs0.11s。

**数据 → 画法：** 同一时间尺度显示何时结束，明确双纵轴与各面板尺度；分布另画单位、均值/P99及样本粒度。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>


<details><summary>跨论文练习：只给 Duet 的 token 直方图，能读出 DistServe 的请求达标率吗？</summary>

先自己判断：即使已知每个 token 间隔与请求数，但不知道它们属于哪些请求，仍能否确定 90% 请求的 TTFT 与 TPOT 联合达标点？

对照：Duet [§II-A，物理 p2–3](https://arxiv.org/pdf/2612.35933v1#page=2) 以 prefill/decode 解耦为背景，[参考文献 [76]，p16](https://arxiv.org/pdf/2612.35933v1#page=16) 引用 DistServe；这不表示 Duet 是 DistServe 的实现或二者使用同一实验栈。[Duet F12(c)，p11](https://arxiv.org/pdf/2612.35933v1#page=11) 的频率分母是 token；[DistServe 定义，arXiv:2401.09670v3 物理 p2](https://arxiv.org/pdf/2401.09670v3#page=2) 对每个请求计算首 token 之后的平均生成间隔，而 [F8，p10](https://arxiv.org/pdf/2401.09670v3#page=10) 的纵轴是 TTFT 与该请求 TPOT 同时满足门槛的请求比例。

反例（教学假设，并非两篇论文的数据）：10 个请求，每个请求有 10 个首 token 之后的间隔，TTFT 均达标；合并后都是 90 个 0.10 s、10 个 1.00 s。若长间隔全属于一个请求，9 个请求均值为 0.10 s、1 个为 1.00 s；若每个请求分到一个长间隔，10 个均为 0.19 s。TPOT 门槛 0.15 s 时，联合达标率分别为 90% 与 0%，却拥有完全相同的 token 直方图和输出长度。

**画法检查：** 若要回答每 GPU 能承载多少达标请求，应记录请求 ID、每请求的到达时刻、首 token 返回时刻与后续间隔，固定 TTFT/TPOT 两个阈值及输入请求率的每 GPU 分母，画联合达标率随输入率的曲线。不能将 Duet 的 token 级加速比直接转为 DistServe 的达标率；这也不意味着 Duet 在请求级指标表现差，只是原图未回答该问题。DistServe 此处仅原文链接，不新增原图。

</details>

<a id="duet-f13"></a>
## 原图卡：Duet：四种设计灵敏度和跨模型布局矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三LLM batch吞吐曲线、context速度比、tuned/run-on热图、fission-line预算消融](../experimental/assets/arxiv-2026-duet-F13.png)](../experimental/assets/arxiv-2026-duet-F13.png)

**F13，物理 p12，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f13) · [原文](https://arxiv.org/pdf/2612.35933v1#page=12)。

**先看图：** 四幅图都能用同一个纵轴吗？(c)每列100代表什么？(d)是否直接扫了DRAM GB/s？

<details><summary>核对答案与选图建议</summary>

§VI-E：(a)吞吐相对各模型峰值，batch<32不开流水线，约48后超90%；(b)batch128/1K output，context以K tokens为轴，纵轴相对SAGAR；(c)每列实际运行模型，以本模型专门tuned placement为100，L2-7B布局跑Q3/L3仅68.9/63.1%，Duet-O为92.8/94.2/98.9%；不可按行归一；(d)Mooncake ToolAgent按物理fission-line budget（uniform U16/32/64/128 vs O24）做代理带宽约束，不是实际GB/s直接扫描，w/与w/o统一参照SAGAR。

**数据 → 画法：** 连续参数用折线、两类别交叉用标行列语义和百分比分母的矩阵、离散开关用分组柱；代理变量与物理量不能混称。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="duet-f14"></a>
## 原图卡：Duet：与等资源异构引擎的对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三LLM和geo mean的异构无/有流水线与Duet-O速度比，箭头相对有流水线异构](../experimental/assets/arxiv-2026-duet-F14.png)](../experimental/assets/arxiv-2026-duet-F14.png)

**F14，物理 p12，arXiv 2612.35933v1，样本外，模拟/综合及trace replay结果。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-duet.md#duet-f14) · [原文](https://arxiv.org/pdf/2612.35933v1#page=12)。

**先看图：** 三组柱的统一基准是什么，箭头1.34×为何不等于绿色1.73×？等资源是否包含两芯片互连成本？

<details><summary>核对答案与选图建议</summary>

§VI-F 与Table II：两个独立engine KV32×128+768 GiB/s、FC96×128+256 GiB/s，总128×128与1 TiB/s，Duet-O共享相同总资源。柱归一化到Hetero w/o P，geo mean Hetero w/P1.29×、Duet-O1.73×；箭头Duet-O相对Hetero w/P1.34×。对照没有计独立芯片间互连、封装和重复控制成本，为保守比较，不等同系统总成本完全相同。

**数据 → 画法：** 明确资源等价表和参考箭头分母，区分同一硬件流水线开关与结构变更造成的收益。 对读 [F3–7 内块流水线与阵列布局](../gallery/papers/arxiv-2026-duet.md)。

</details>

<a id="fedsim-f3"></a>
## 原图卡：FedSim F3｜同虚拟时间／同更新量的排序反转

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同客户端分配下准确率随虚拟时间变化，标明等工作量与等时间](../experimental/assets/arxiv-2026-fedsim-F3.png)](../experimental/assets/arxiv-2026-fedsim-F3.png)

**F3，物理 p7，arXiv:2612.37848v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-fedsim.md#fedsim-f3) · [原文](https://arxiv.org/pdf/2612.37848v1#page=7)。

**先看图：** 下方绿色虚线连到520 s，能否解释为中间每个时间点都测过？

<details><summary>核对答案与选图建议</summary>

§VII-A/B与表III：受控200客户端、seeds54–58，异步曲线为四区域模型等权平均，图均值与SD；集中140/20/20/20时，在300虚拟秒wave-relative比HierFL高4.75±0.83个百分点；HierFL需520虚拟秒才完成同样每客户端367次更新（总73,400），此时HierFL反高3.48±0.54个百分点。绿色虚线只连接两个评价点，不是每时刻实测；两面板的时间范围不同。作者在§VII-B指出独立限速模型未处理并发竞争：300秒中140客户端服务器上传量隐含约3.40与1.96 Gbps，均超过共享100 Mbps能力。结论是模型中的排序反转，而非真实广域网速度证明。另见表IX（[物理p11](https://arxiv.org/pdf/2612.37848v1#page=11)）宿主CPU/T4耗时，单seed且两引擎分别比较，排除下载等开销，不能用F3虚拟秒算宿主加速比。

**数据 → 画法：** 对算法同时报告固定目标时间与固定工作量，若仅测两个点应使用特殊线型并标注等量条件；宿主耗时及目标时间分开。 对读 [FedSim 模拟器与目标地域拓扑](design-simulators.md#case-fedsim)。

</details>

<a id="fedsim-f4"></a>
## 原图卡：FedSim F4｜相同区域结果的不同聚合分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四地区及两种聚合的三seed配对精度差点图](../experimental/assets/arxiv-2026-fedsim-F4.png)](../experimental/assets/arxiv-2026-fedsim-F4.png)

**F4，物理 p8，arXiv:2612.37848v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-fedsim.md#fedsim-f4) · [原文](https://arxiv.org/pdf/2612.37848v1#page=8)。

**先看图：** 为什么加权总体增益5.45点而等权只0.39点，是否存在统计矛盾？

<details><summary>核对答案与选图建议</summary>

§VII-C，Geo-4R集中100客户端、每客户端3类，180虚拟秒，seeds42–44，wave-relative下将服务器学习率0.6降到0.1。每个点为同一seed的成对差（百分点）；香港+8.83、巴黎−2.14、加州−3.56、悉尼−1.57，是右侧跨seed均值；等权均值约(+8.83−2.14−3.56−1.57)/4=0.39，按客户端数量70%/10%/10%/10%加权约5.45。两行阴影是相同四模型的不同聚合，不是新增独立实验；所有区域模型在共同测试集上评价，不能推断各地本地分布的用户准确率。

**数据 → 画法：** 区域/群体效应保留配对散点和零参考线，紧接两种汇总并写出权重；百分点与相对百分比明确区分。 对读 [FedSim 模拟器与目标地域拓扑](design-simulators.md#case-fedsim)。

</details>

<details><summary>延伸练习：同一批实验的总体改善方向也会翻转吗？</summary>

[原文 Table V（物理 p9）](https://arxiv.org/pdf/2612.37848v1#page=9) 中，同样三组配对 seed 在 60 虚拟秒处：四服务器等权变化为 −1.54 个百分点，按客户端数加权为 +0.84 个百分点。相比 180 秒处 +0.39 与 +5.45，相同运行和相同检查点的权重选择就足以改变结论方向。30–180 秒六次评价是同一三对运行的重复观测，不是 18 个独立重复；共同测试集也不等于本地客户端准确率。写实验结果时应明确目标权重，保留组级效应和配对时间轨迹，而不能选择最有利的汇总点代替完整结论。

</details>

<a id="fedsim-f5"></a>
## 原图卡：FedSim F5｜参数扫描及机制触发比例的不同统计口径

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![反馈强度ρ与准确率点标记误差棒，下方最低学习率触发率](../experimental/assets/arxiv-2026-fedsim-F5.png)](../experimental/assets/arxiv-2026-fedsim-F5.png)

**F5，物理 p11，arXiv:2612.37848v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-fedsim.md#fedsim-f5) · [原文](https://arxiv.org/pdf/2612.37848v1#page=11)。

**先看图：** 上方误差棒与下方Clipped比例是否来自相同seed集合？

<details><summary>核对答案与选图建议</summary>

图注及§VI-D：集中Geo-4R的IID数据，在120虚拟秒以ρ=β/η0扫未缩放反馈；上方点/棒为seeds42–44准确率均值/一倍SD，下方只记录seed42触发最低客户端学习率比例。ρ从0到5准确率57.03%降到35.70%，ρ=5时该seed clipped 78.6%，其余0%；横轴显示离散等距类别，并非实际数值间距线性，也不能由单seed下行推断跨seed的clipping误差。该试验不等同F4的服务器学习率扫描。

**数据 → 画法：** 少量不等距超参可用分类刻度的点与误差棒，并对齐机制诊断行；分别标清样本数、聚合方式及误差定义。 对读 [FedSim 模拟器与目标地域拓扑](design-simulators.md#case-fedsim)。

</details>

<a id="amisim-f6"></a>
## 原图卡：AMISim F6：精度与仿真耗时四面板

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六边形计数一致性图、误差热图、单因素热图、仿真用时折线](../experimental/assets/arxiv-2026-amisim-F6.png)](../experimental/assets/arxiv-2026-amisim-F6.png)

**F6，物理 p5，arXiv:2612.22502v1，样本外预印本，未经本项目复现实验；非商业、相同许可共享。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-amisim.md#amisim-f6) · [原文](https://arxiv.org/pdf/2612.22502v1#page=5)。

**先看图：** 左上点的颜色与右上热图颜色测量的是同一个量吗？

<details><summary>核对答案与选图建议</summary>

§V-A 的 1300 个稳态算例包括 600 个尺寸–条件数、500 个单因素及 200 个联合随机算例；(a) 颜色为匹配电压对的计数，(b/c) 为相对 L2 误差分位统计，不能互换；(d) 纵轴对数刻度、横轴矩阵大小，线为中位墙钟仿真时间、带为 P10–P90，不是目标电路延迟或均值置信区间。参考是 LTspice DC 解，并非芯片实测。

**数据 → 画法：** 模型校验用 parity、扫参热图、仿真速度图分别回答一致性、误差覆盖与运行成本；注明每面板颜色、样本和统计量。 对读 [F1–F5 电路与建模结构](design-simulators.md#case-amisim)。

</details>

<a id="amisim-f7"></a>
## 原图卡：AMISim F7：闭环收敛校验与误差分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPICE建立时间与预测时间散点以及AMISim蒙特卡洛相对误差直方图](../experimental/assets/arxiv-2026-amisim-F7.png)](../experimental/assets/arxiv-2026-amisim-F7.png)

**F7，物理 p6，arXiv:2612.22502v1，样本外预印本，未经本项目复现实验；非商业、相同许可共享。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-amisim.md#amisim-f7) · [原文](https://arxiv.org/pdf/2612.22502v1#page=6)。

**先看图：** 两张图都是和 SPICE 的误差一致性实验吗？

<details><summary>核对答案与选图建议</summary>

§V-A：(a) 360 个 N×κ 网格瞬态案例，在相同误差阈值比较 AMISim 与 LTspice 收敛时间；OPA 参数取 OPA690；图示同阈值 MAPE 为28.3%，R²为0.933，不可将相关性解读成零误差。(b) 500 个 4×4、κ(A)=1.6 矩阵的 AMISim 相对理想解误差分布；正文与先前硬件结果比较的是分布，不是这500次物理测量。能量由分析模型估计，未由此验证。

**数据 → 画法：** 将连续时间 parity 与误差概率直方图分面，明确参考解、阈值和样本条件。 对读 [F1–F5 电路与建模结构](design-simulators.md#case-amisim)。

</details>

<a id="amisim-f8"></a>
## 原图卡：AMISim F8：等效吞吐与能效

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Kalman 联合求解矩阵维度扫描，CPU/GPU与模拟 INV 电路的等效吞吐和能效折线](../experimental/assets/arxiv-2026-amisim-F8.png)](../experimental/assets/arxiv-2026-amisim-F8.png)

**F8，物理 p6，arXiv:2612.22502v1，样本外预印本，未经本项目复现实验；非商业、相同许可共享。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-amisim.md#amisim-f8) · [原文](https://arxiv.org/pdf/2612.22502v1#page=6)。

**先看图：** 三条曲线是否全是实测芯片数据？

<details><summary>核对答案与选图建议</summary>

§VI：CPU Xeon Gold6330 与 GPU RTX4090 oneMKL/cuSOLVER 实测，模拟 INV 由 AMISim 估计延迟/能量；共同求 N+1 个右手项，数字 FP32、模拟 24bit 定点，正文报告数量级 10⁻⁸ 相对误差。N=1024 估计相对 GPU/CPU 吞吐倍率 3.61/12.87，能效3.82/24.35。不能解释成真实模拟芯片基准，亦非墙钟仿真速度。

**数据 → 画法：** 同一负载的等效吞吐和能效分面共享规模轴；用图注或线型明示实测与模型估计。 对读 [F1–F5 电路与建模结构](design-simulators.md#case-amisim)。

</details>

<a id="hyperrpcbench-f9"></a>
## 原图卡：HyperRPCBench F9：性能预测的输入相关性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![压缩比/文件大小与解压吞吐，消息大小与加解密吞吐散点三面板](../experimental/assets/arxiv-2026-rpc-accel-sched-F9.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F9.png)

**F9，物理 p7，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f9) · [原文](https://arxiv.org/pdf/2612.20499v1#page=7)。

**先看图：** 三张图的吞吐单位和硬件位置完全一致吗？

<details><summary>核对答案与选图建议</summary>

图注与§IV-C，(a)压缩比与解压吞吐MB/s（×10⁴），(b)文件大小与解压吞吐GB/s，两者ZStd-CDPU的Chipyard目标、HyperCompressBench payload；(c)消息大小与加解密Gb/s（bit/s，不是Byte/s），Rocket核的合成payload。展示相关潜力，不展示训练/验证切分、预测误差或因果证据。

**数据 → 画法：** 明确每个散点变量、单位和采样平台；若声称预测准确需要独立误差/验证图，不能只靠相关散点。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="hyperrpcbench-f10"></a>
## 原图卡：HyperRPCBench F10：mean/P99调度折线与CPU基线比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![P5双加速器理想模型下平均及P99周转，右侧分别相对CPU改善百分比](../experimental/assets/arxiv-2026-rpc-accel-sched-F10.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F10.png)

**F10，物理 p8，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f10) · [原文](https://arxiv.org/pdf/2612.20499v1#page=8)。

**先看图：** 右图每个点的x/y是两个独立负载吗？

<details><summary>核对答案与选图建议</summary>

§IV-D：10000 P5 compression payloads，平均到达间隔500ns–8µs，kill/switch penalty 1µs、两个模型加速器。a/b报告mean和P99 (ns)，c针对同一策略/到达条件以CPU-only的P99与mean各自为基线报告改善率，不可把与GREED相比上达5.7×的P99结论当作(c)的分母。平均间隔越小通常竞争越强，模型假定CPU资源足够。

**数据 → 画法：** 分开均值与尾延迟曲线并共享到达轴；双指标tradeoff图保留相同策略/条件及各自基准。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="hyperrpcbench-f13"></a>
## 原图卡：HyperRPCBench F13：x86 proof-of-concept 的平均周转

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![P5与P3八个payload窗口在x86原型中的平均周转时间折线](../experimental/assets/arxiv-2026-rpc-accel-sched-F13.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F13.png)

**F13，物理 p10，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f13) · [原文](https://arxiv.org/pdf/2612.20499v1#page=10)。

**先看图：** P3和P5是否排序相同且纵轴相同？

<details><summary>核对答案与选图建议</summary>

§V-B：八个compression payload窗口来自模拟10000流，用x86 AWS EC2 C++原型，单模拟加速器、真实线程管理；P5长任务有重做获益，P3多为sub-1µs且工作转移代价大，GREED更合适。面板纵轴分别×10⁵/×10⁴ ns；仅average，不是P99或实测加速器。

**数据 → 画法：** 用反例负载分面展示算法边界，保持横轴策略相同并标不同纵轴倍率；写明原型模拟的资源。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="hyperrpcbench-f14"></a>
## 原图卡：HyperRPCBench F14：纳入实测线程成本的模型校验

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![P5与P3更新模型的average turnaround，与F13同样到达条件](../experimental/assets/arxiv-2026-rpc-accel-sched-F14.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F14.png)

**F14，物理 p10，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f14) · [原文](https://arxiv.org/pdf/2612.20499v1#page=10)。

**先看图：** 为什么F14更像F13却不能说原型和模型是两个独立实测？

<details><summary>核对答案与选图建议</summary>

§V-C用原型测得的调度、取消、启动延迟填入更新模型，重跑同一payload stream；到达间隔覆盖1–8µs。正文报告全程序/类型/竞争情况下平均周转差<17%，并非各点误差棒、P99准确率或独立硬件验证；面板依然有不同×10⁵/×10⁴刻度，且图例颜色发生改变（F13 CPU为粉、ULTD为灰，F14 CPU为棕、ULTD为粉，RAND未绘出）；必须按策略名匹配。与F10理想双加速器10000样本不能直接逐点对齐。

**数据 → 画法：** 模型与原型采用相同策略、payload、资源、观测量和到达条件；同时报告校准数据和误差定义。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="archeval-f5"></a>
## 原图卡：ArchEval F5：每任务三次运行的基线胜负

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![逐任务逐agent的三次运行符号矩阵，胜两级基线与错误分开](../experimental/assets/arxiv-2026-archeval-F5.png)](../experimental/assets/arxiv-2026-archeval-F5.png)

**F5，物理 p7，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f5) · [原文](https://arxiv.org/pdf/2612.21142v1#page=7)。

**先看图：** 实心、半实心、空心与红叉分别计入哪个分母？

<details><summary>核对答案与选图建议</summary>

§6.1 六个agent×15任务×3 runs；本图仅12个有improved baseline的任务，实心超改进、半实心仅超已发表、空心两者未超、红叉不正确。Joint BP/BTB/LLC无published baseline，只计improved的胜负。任务按每run击败基线数排序，不能按行序解释复杂度或当所有15任务的正确率。

**数据 → 画法：** 小重复次数用一run一符号展示原始离散结果；基线缺失和错误各自编码，不只展示总体平均。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f6"></a>
## 原图卡：ArchEval F6：正确运行的两基线归一化热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![11个同时有两种基线任务的agent正确运行中位成绩，色深、红叉与粗体最佳标记](../experimental/assets/arxiv-2026-archeval-F6.png)](../experimental/assets/arxiv-2026-archeval-F6.png)

**F6，物理 p7，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f6) · [原文](https://arxiv.org/pdf/2612.21142v1#page=7)。

**先看图：** 负值代表任务没有正确的运行吗？

<details><summary>核对答案与选图建议</summary>

§6.1：0=最强published，1=最强improved，以正确运行的中位数绘制；小于0仍可能正确，只是弱于已发表。叉号无正确运行，粗体是行最优1%内；基线接近可使比值极大或极小，不能跨任务线性平均成通用加速。论文60个非空成绩中的27个≥1、12个<0，其余21个在二者之间。

**数据 → 画法：** 数值与颜色同时编码，特殊状态单独标注；以同一行两基线归一化，避免误用跨任务数值尺度。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f10"></a>
## 原图卡：ArchEval F10：真实执行时间线与阶段比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CUDA Model Suite首run的阶段轨迹、局部15分钟放大与多run平均100%比例条](../experimental/assets/arxiv-2026-archeval-F10.png)](../experimental/assets/arxiv-2026-archeval-F10.png)

**F10，物理 p9，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f10) · [原文](https://arxiv.org/pdf/2612.21142v1#page=9)。

**先看图：** 左边总时长与右边比例是一一对应吗？

<details><summary>核对答案与选图建议</summary>

§6.3：左CUDA Model Suite每agent run1的小时轴与GPT-6.1 Sol最初15min局部，三角是workload characterization事件；右每agent5任务15次的平均时间份额（Argon/Carbon各14），等待后台模拟计入查询。自动分类与285个人工标注约80%一致；平均比例不能乘左侧某个run的总时长得右边绝对值。

**数据 → 画法：** 左时间线看单run行为，右百分比看聚合构成；放大框明确分钟轴和原窗口，说明类别与分类误差。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f11"></a>
## 原图卡：ArchEval F11：开发集查询数与最佳设计进度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两任务各agent中位run的log查询轴分段条，颜色为最佳设计所处基线区间](../experimental/assets/arxiv-2026-archeval-F11.png)](../experimental/assets/arxiv-2026-archeval-F11.png)

**F11，物理 p9，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f11) · [原文](https://arxiv.org/pdf/2612.21142v1#page=9)。

**先看图：** 每个颜色段的像素面积就是查询次数吗？

<details><summary>核对答案与选图建议</summary>

§6.3：每条为开发工作负载上的中位run，条终点标中位查询数，分段颜色为截至查询得到的median best-so-far相对两基线的区间。log轴段宽不是线性查询数或时长；只有Accelerator DSE和DRAM Scheduler在所有开发负载记录两种基线，不能解释为held-out胜率。

**数据 → 画法：** 跨数量级累积进度用log轴，颜色图例表达状态，标终点实际次数；开发与评估数据须分开。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f12"></a>
## 原图卡：ArchEval F12：设计流程提示消融与预测误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三任务两种prompt的best-so-far阶梯曲线，与设计流程提示下各次预测相对误差散点/中位趋势](../experimental/assets/arxiv-2026-archeval-F12.png)](../experimental/assets/arxiv-2026-archeval-F12.png)

**F12，物理 p10，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f12) · [原文](https://arxiv.org/pdf/2612.21142v1#page=10)。

**先看图：** 改写prompt后少查询是否总能提升held-out score？

<details><summary>核对答案与选图建议</summary>

§6.4.1：GPT-6.1 Sol三次运行/每prompt，在开发集按最强基线做分数比；左横轴log query，显示median最终分数与次数，右为每个预测相对于实测工具结果误差及中位数。查询减少但设计分数有升有降；Table6给held-out测试，不能从开发集阶梯直接推held-out胜率。该图不代表所有agent或当前费用。

**数据 → 画法：** 同任务/模型/预算保留默认与修改提示两线；绝对查询数、最优成绩、预测误差与最终held-out得分分别记录。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="gpgpu-parallel-f2"></a>
## 原图卡：GPGPU-Parallel F2：同一负载的宿主运行秒数与周期误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个长运行benchmark，左侧顺序与8worker墙钟时间分组柱，右侧目标GPU模拟周期绝对相对误差](../experimental/assets/parma-ditam-2026-gpgpu-parallel-F2.png)](../experimental/assets/parma-ditam-2026-gpgpu-parallel-F2.png)

**F2，物理 p9，PARMA-DITAM 2026, OASIcs 141, article 6, pp. 6:1–6:13, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-gpgpu-parallel.md#gpgpu-parallel-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=9)。

**先看图：** SGEMM左图的48887与13678是物理GPU运行耗时吗？右图3.22%相对于谁？0%是否证明真实GPU的周期绝对准确？

<details><summary>核对答案与选图建议</summary>

§4.4–5.1：左图是宿主运行秒数，三次运行均值；S8=Tseq/T8，四个负载平均加速3.58×。右图为 |C8−Cseq|/Cseq×100%，基准是原顺序版本模拟出的周期而非真实H100；SGEMM 3.22%、SM2SM_HIST 0.59%、其余两个0%。作者推测缓存访问顺序与网络消息顺序造成偏差，未独立确认因果。周期统计是作者用于检验的代理指标，不能证明所有统计、功能结果或硬件预测均等价。

**数据 → 画法：** 共享工作负载轴并排呈现墙钟时间与目标输出偏差，标注不同单位、方向、基准与均值次数；不要把并行加速倍数和目标cycle误差合并成一个轴。

</details>

<a id="gpgpu-parallel-f3"></a>
## 原图卡：GPGPU-Parallel F3：宿主线程扩展的峰值与拐点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四条速度比折线，横轴1–32 worker，纵轴相对原顺序版本](../experimental/assets/parma-ditam-2026-gpgpu-parallel-F3.png)](../experimental/assets/parma-ditam-2026-gpgpu-parallel-F3.png)

**F3，物理 p10，PARMA-DITAM 2026, OASIcs 141, article 6, pp. 6:1–6:13, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-gpgpu-parallel.md#gpgpu-parallel-f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=10)。

**先看图：** 横轴是被模拟H100的SM数吗？为何超过16个线程反而变慢？可以直接和 F2 的八线程柱比较吗？

<details><summary>核对答案与选图建议</summary>

§4.5/Table 2、§5.2：横轴是宿主 worker 线程数，纵轴同负载原顺序版本与并行版墙钟时间比；四个负载峰值分布在10/14/16线程，VECTOR_ADD峰值4.38×。双路宿主每NUMA节点16 CPU cores，N≤16被限制在单节点，超过16的下降是作者推测与NUMA延迟有关，并非独立受控因果验证。规模实验输入比F2长任务小（如SGEMM 1024×1024 vs 2048×2048），不能把二图的8线程点直接等同。

**数据 → 画法：** 多曲线表达宿主资源扩展拐点、标记硬件拓扑与实验输入规模；要画强扩展须固定同一条曲线的输入，并独立报告准确性，而不是推断更多线程一定提升速度或周期一致。

</details>
