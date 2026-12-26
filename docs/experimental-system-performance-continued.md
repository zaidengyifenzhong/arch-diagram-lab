# 系统性能、通信与硬件开销（续）

[实验图鉴首页](experimental-figures.md) · [按数据选图](experimental-selection.md#choose-by-data) · [第一册](experimental-system-performance.md)

<a id="rill-f1"></a>
## 原图卡：Rill：固定分母的轨迹有效性点阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OSWorld/WebArena分别Stock与Rill，四个768点阵及0、720、698、751有效轨迹数](../experimental/assets/arxiv-2026-rill-F1.png)](../experimental/assets/arxiv-2026-rill-F1.png)

**F1，物理 p1，arXiv 2612.40713v1，样本外，实机部署与交互轨迹重放。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rill.md#rill-f1) · [原文](https://arxiv.org/pdf/2612.40713v1#page=1)。

**先看图：** 每个深色点是什么？720/768是否是OSWorld benchmark任务解决率？这四组能否直接归因于同一种guest机制？

<details><summary>核对答案与选图建议</summary>

F1每个布局768 trajectories，深色点表示该轨迹每一步都有效；§4.1 valid step无timeout（300s cap）、exception、nonzero exit，clean trajectory是全部step有效，不等于benchmark solve rate。Stock THP vs Rill，OSWorld 0→720，WebArena698→751；Table 4原文p5另报valid steps、缺timestamp、PSI、stall、tail latency。§4.2说明swap布局（stock 608GiB ZRAM+独立SSD vs Rill 1024GiB ZRAM+CLW）和socket backlog不同，属整套deployment比较，不能孤立归因。Table 5 p6同host比较native reporting vs Rill handoff，OSWorld Wait RSS下降但next p99上升，WebArena无residency/latency收益；仅common successful successors用于tail。

**数据 → 画法：** 固定分母的小多图点阵让整体完成数立刻可见；用精确计数配图，不凭点位置推断顺序或轨迹ID。多指标与同host对照可用表格而不强制再画图。 对读 [F2页回收与fault路径](../gallery/papers/arxiv-2026-rill.md#f2)。

</details>

<a id="nexkv-f3"></a>
## 原图卡：NexKV F3｜新旧 token 二维带宽需求与链路阈值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个模型带宽需求热图与四条带宽等值线](../experimental/assets/arxiv-2026-nexkv-F3.png)](../experimental/assets/arxiv-2026-nexkv-F3.png)

**F3，物理 p4，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f3) · [原文](https://arxiv.org/pdf/2612.33383v1#page=4)。

**先看图：** 缓存token增加、新token增加分别怎样改变颜色？等值线表示什么？

<details><summary>核对答案与选图建议</summary>

§2.3定义单GPU所需带宽为每层KV数据量÷上层计算可重叠时间，单请求、两路张量并行。缓存增加使传输量增大，新token增加则增大计算重叠窗口。64K cached/128 new时三模型分别约298、91、50 GB/s。12.5–100 GB/s线是链路能力阈值，低于相应需求的链路可能导致等待；非实测每点网卡吞吐。色条为对数；F4的负载分布解释哪些区域常遇到。

**数据 → 画法：** 二维参数网格用共享色标，再叠加可实现带宽阈值；明确GB/s与Gbps转换及每GPU/整个节点区别。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f4"></a>
## 原图卡：NexKV F4｜缓存与输入 token 的边际累计分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种工作负载上 Cached 与 Input 双线型的CDF](../experimental/assets/arxiv-2026-nexkv-F4.png)](../experimental/assets/arxiv-2026-nexkv-F4.png)

**F4，物理 p4，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f4) · [原文](https://arxiv.org/pdf/2612.33383v1#page=4)。

**先看图：** 实线和虚线是同一个请求的配对数据吗？

<details><summary>核对答案与选图建议</summary>

F4纵轴为各自样本累计比例，横轴对数token数，颜色区分五个trace，实线Cached、虚线Input。§2.3用它说明典型长缓存、短新增输入的负载背景；图只展示边际CDF，不能从任一分位点推断两变量的联合分布或某一请求的精确cached/new组合，更不能将其等同F3的实测性能。

**数据 → 画法：** 用配色分来源、线型分字段并保留共同单位；若要判断两变量是否同时出现，需二维联合分布，而非两个边际CDF。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f9"></a>
## 原图卡：NexKV F9｜与全量取回对比的TTFT二维加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个模型新token×缓存token的TTFT加速矩阵](../experimental/assets/arxiv-2026-nexkv-F9.png)](../experimental/assets/arxiv-2026-nexkv-F9.png)

**F9，物理 p8，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f9) · [原文](https://arxiv.org/pdf/2612.33383v1#page=8)。

**先看图：** 6.6×对应哪个区域，为什么不等于每个请求都加速6.6×？

<details><summary>核对答案与选图建议</summary>

§4.2对每个配置加载一个请求上下文、预热并取10个请求的TTFT中位数；每格比较同模型同token配置下Full-Retrieval/NexKV。Mistral 64K cached/64 new处为6.6×，128K/64约6.5×；长上下文达到预算0.1下限后收益趋平。F3需求与此同维度，但F3是所需带宽，F9是端到端时间比。

**数据 → 画法：** 热图复用动机图的行列编码与共同色条，格内标值便于检查极值和边界；明确每一格的基准。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f10"></a>
## 原图卡：NexKV F10｜输出长度摊销首段取回开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个模型每输出token耗时曲线及256-token局部插图](../experimental/assets/arxiv-2026-nexkv-F10.png)](../experimental/assets/arxiv-2026-nexkv-F10.png)

**F10，物理 p8，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f10) · [原文](https://arxiv.org/pdf/2612.33383v1#page=8)。

**先看图：** 为什么曲线随输出长度增长下降？三个插图纵轴可以直接比高度吗？

<details><summary>核对答案与选图建议</summary>

§4.2的TPOT是总decode时间÷输出token数；早期取回开销随输出变长被摊薄。Local-Context全部在HBM，作为仅decode基准；Full-Retrieval和NexKV最终都拥有完整上下文。作者报告256 tokens三模型平均相对Local-Context高8.5%，但每模型纵轴和放大插图的量程不同，不能按高度直接跨模型比较，也不能把TPOT当TTFT。

**数据 → 画法：** 长跨度计数用对数横轴，在小差异关键位置配局部放大；旁注量程和分母，避免遗漏首段开销。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f11"></a>
## 原图卡：NexKV F11｜吞吐与中位TTFT的负载曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种配置三模型的请求吞吐—P50 TTFT曲线](../experimental/assets/arxiv-2026-nexkv-F11.png)](../experimental/assets/arxiv-2026-nexkv-F11.png)

**F11，物理 p9，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f11) · [原文](https://arxiv.org/pdf/2612.33383v1#page=9)。

**先看图：** 曲线向右到饱和与向上增加TTFT分别传达什么？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2用Poisson到达的开放环请求率扫描，保持trace前缀共享分布；横轴实际吞吐req/s，纵轴P50 TTFT(ms)为对数。NexKV与Full-Retrieval均完整解码，吞吐近似而中位TTFT较低；NexKV(Sparse)固定0.2预算、只用子集解码，减少每请求占用、批量更大，不能把其吞吐提升视为同等完整上下文质量。表3的goodput用90%请求满足4s TTFT SLO，不能直接从该P50曲线读出。

**数据 → 画法：** 服务系统画负载—延迟联合曲线，而非仅给单一峰值；若声称满足SLO，另给相应分位或达标率。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f12"></a>
## 原图卡：NexKV F12｜实际 BF2 的客户端并发扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种上下文长度在BF2上的检索吞吐折线](../experimental/assets/arxiv-2026-nexkv-F12.png)](../experimental/assets/arxiv-2026-nexkv-F12.png)

**F12，物理 p10，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f12) · [原文](https://arxiv.org/pdf/2612.33383v1#page=10)。

**先看图：** 8客户端后平台是链路饱和还是SmartNIC内部瓶颈？

<details><summary>核对答案与选图建议</summary>

§4.5为检索吞吐（非端到端生成吞吐），0.1预算下限，5K请求预热、5次运行中位数；16K/32K/64K上下文各一线。8客户端后趋平，正文称链路仅约5.5/12.5 GB/s且ARM未饱和，因每KV字节在SmartNIC内存一写一读需2倍网络带宽，作者归因为内存带宽。曲线本身只能展示扩展性，瓶颈归因要结合正文。

**数据 → 画法：** 并发扩展曲线附关键资源上限及测量证据；切勿以平坦曲线单独判定网卡线速已满。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f13"></a>
## 原图卡：NexKV F13｜prefill 等待占 TTFT 的二维对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Qwen3-30B-A3B两种配置的等待占比矩阵](../experimental/assets/arxiv-2026-nexkv-F13.png)](../experimental/assets/arxiv-2026-nexkv-F13.png)

**F13，物理 p16，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f13) · [原文](https://arxiv.org/pdf/2612.33383v1#page=16)。

**先看图：** 92%降到53%是什么意思？能否直接推得TTFT减少39%？

<details><summary>核对答案与选图建议</summary>

附录E解释每格为GPU等待KV数据的时间占该配置自身TTFT比例。128K cached/64 new时Full为92%、NexKV为53%，差39个百分点，但总TTFT也变化，不能直接按39%计算绝对TTFT减少；需结合F9相同模型配置的时间比。两图共享参数轴，有助于把收益与等待机制对读，但百分比并非绝对时间。

**数据 → 画法：** 归因图保持与总性能图同一参数格；标明百分比各自分母，必要时另报数值时长。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>

<a id="nexkv-f14"></a>
## 原图卡：NexKV F14｜实测 BF2 与投影 BF4 的并排扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BF2实测与BF4模拟检索吞吐双面板](../experimental/assets/arxiv-2026-nexkv-F14.png)](../experimental/assets/arxiv-2026-nexkv-F14.png)

**F14，物理 p17，arXiv:2612.33383v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-nexkv.md#nexkv-f14) · [原文](https://arxiv.org/pdf/2612.33383v1#page=17)。

**先看图：** 两幅曲线能否按相同纵轴、相同设备实测作比较？

<details><summary>核对答案与选图建议</summary>

附录H明确BF4尚未可用，以BF2实测开销投影到250 GB/s内存、100 GB/s链路的设备；左BF2实测，右BF4模拟，坐标范围和并发点不同。预测64客户端16K/32K/64K约13.5K/6.7K/3.4K req/s，非现实BF4实测，也不是每秒生成token。

**数据 → 画法：** 未来硬件投影与实测分面并显式标注方法及资源假设，保留刻度；不可将预测混入实测平均值。 对读 [NexKV 的架构与机制](design-systems-continued.md#case-nexkv)。

</details>
