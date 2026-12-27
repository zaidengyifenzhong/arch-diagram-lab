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

<a id="qtss-f4"></a>
## 原图卡：QTSS F4｜优先级／权重与响应、完成时延的差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相同类顺序的响应与完成均值折线](../experimental/assets/arxiv-2026-qtss-F4.png)](../experimental/assets/arxiv-2026-qtss-F4.png)

**F4，物理 p10，arXiv:2612.31901v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-qtss.md#qtss-f4) · [原文](https://arxiv.org/pdf/2612.31901v1#page=10)。

**先看图：** 高权重的WFQ响应很快，是否意味着完成时延与权重成反比？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2：同49个电路分配4、3、2、1类别，全部同时到达；两图横轴降序类别，响应为提交到首shot开始、完成为提交到最后shot结束。HyperQ忽略分类，响应3.1–3.4s、完成4.5–4.9s；PRIO的4类1.9s响应及2.3s完成，但低优先级更慢。WFQ中高权重先结束后，低权重获得的资源改变，完成时间非权重倒数。图为156-qubit闭环仿真的虚拟时钟结果，包含表3计费，不是完整156-qubit本地控制器实测；真实shot时间与16通道装载模型提供输入。

**数据 → 画法：** 有序服务类别可画并列同尺度曲线，显式区分响应和完成的端点定义；不要把优先级数值直接当连续物理量。 对读 [QTSS 的本地控制与区域机制](design-systems-continued.md#case-qtss)。

</details>

<a id="qtss-f5"></a>
## 原图卡：QTSS F5｜一次准入与每片切换两种控制开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按作业及按时间片的水平分解柱，附切换P99刻度](../experimental/assets/arxiv-2026-qtss-F5.png)](../experimental/assets/arxiv-2026-qtss-F5.png)

**F5，物理 p10，arXiv:2612.31901v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-qtss.md#qtss-f5) · [原文](https://arxiv.org/pdf/2612.31901v1#page=10)。

**先看图：** 135 ms与0.70 ms可以直接相加算每个请求成本吗？黑竖线是什么统计量？

<details><summary>核对答案与选图建议</summary>

§5.3在16通道实际控制器测控制路径，(a)逐个到达，每作业一次准入均值135ms，gcc占过半、位置调度约5ms；(b)饱和、100-shot时间片间的平均开销RR/WFQ均0.70ms、FIFO 0.13ms，RR/WFQ主要写程序0.59ms。黑竖刻线是各策略P99，例如RR 2.6ms，不是分解堆叠的一部分或误差棒。(a)/(b)分别按job与切换事件、不同到达条件及横轴尺度；总job成本还依赖切换数量、等待和shot时长。控制器不连接QPU，不能称为量子端到端实测。

**数据 → 画法：** 对同一系统的固定与循环开销分面，并在标题写明频次、负载状态与统计量；尾部以独立刻线表示，不加到均值堆叠。 对读 [QTSS 的本地控制与区域机制](design-systems-continued.md#case-qtss)。

</details>

<a id="qtss-f6"></a>
## 原图卡：QTSS F6｜控制器双槽装载与两类shot间隔的时间片扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种重复延迟下单槽与双槽的时间片间占比曲线](../experimental/assets/arxiv-2026-qtss-F6.png)](../experimental/assets/arxiv-2026-qtss-F6.png)

**F6，物理 p11，arXiv:2612.31901v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-qtss.md#qtss-f6) · [原文](https://arxiv.org/pdf/2612.31901v1#page=11)。

**先看图：** 为何双槽低于1%的阈值在左边10 shots而右边300 shots？

<details><summary>核对答案与选图建议</summary>

§5.3/5.4.2：实测控制器，RR下29电路都已排队，两面板250µs/1µs repetition delay，横轴对数且范围不同。单槽100 shots时间片间占比分别2.5%与35%；双槽在当前片运行时加载下片，若写操作及时完成，切换硬件成本116ns。虚线标记双槽开销占比持续低于1%的shot数，作者指出两者对应约3ms脉冲时间，不是10和300个shot本身有相同总长。双槽额外占用每核内存，且到达或停机最迟多一片生效；占比低不保证响应/完成时延都最优。

**数据 → 画法：** 有不同单次工作量的系统，扫描片长时同时说明物理时间和次数；以阈值线及代价条件说明区间而不只报单点收益。 对读 [QTSS 的本地控制与区域机制](design-systems-continued.md#case-qtss)。

</details>

<a id="tensorbridge-f1"></a>
## 原图卡：TensorBridge F1｜批大小与前缀长度下的解码时间组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型各批大小成对100%堆叠柱](../experimental/assets/arxiv-2026-tensorbridge-F1.png)](../experimental/assets/arxiv-2026-tensorbridge-F1.png)

**F1，物理 p2，arXiv:2612.39491v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f1) · [原文](https://arxiv.org/pdf/2612.39491v1#page=2)。

**先看图：** 同一batch下一左一右两根柱都等高，是否表示绝对解码时间相同？

<details><summary>核对答案与选图建议</summary>

F1图注及§2.1：vLLM decode-phase推理时间分GEMM、attention、others；两模型每个batch左柱输入前缀128，右柱1024。纵轴Ratio 0–1，各柱按自身总时间归一化；GEMM占比大于70%是优化动机，不能由堆叠高度推导两个前缀的绝对GEMM时间相同或相反，须另报总时长。

**数据 → 画法：** 份额组成用100%堆叠，成对配置必须在局部图例明确；若结论含绝对时间，应另提供总量。 对读 [TensorBridge 的目标GPU与位域/流水线设计](design-specialized-continued.md#case-tensorbridge)。

</details>

<a id="tensorbridge-f6"></a>
## 原图卡：TensorBridge F6｜正常FP编码的逐案例误差与组合矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FPMA三个误差案例及2×8尾数组合误差矩阵](../experimental/assets/arxiv-2026-tensorbridge-F6.png)](../experimental/assets/arxiv-2026-tensorbridge-F6.png)

**F6，物理 p7，arXiv:2612.39491v1，样本外预印本；与非实验轨同一精确PDF。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f6) · [原文](https://arxiv.org/pdf/2612.39491v1#page=7)。

**先看图：** 右边矩阵的五个深色格能否解释为实际模型31.25%的权重误差？

<details><summary>核对答案与选图建议</summary>

§4.2.2的正常E4M3×E2M1计算分析：16个尾数组合中5种发生1 ULP偏差，左边三例分别是精确、不能精确表示时与round-to-even不同、可表示但近似少1 ULP。格子等数不是实际模型输入概率；作者另枚举全部4096编码对，预处理后1584对进入bridge，1092精确、484差1 ULP，subnormal例外另见§4.2.3（这些集合含不同输入条件，不能将数字按图例直接推为模型精度）。F6是计算/枚举误差证据，不是硬件精度测量或任务准确率。

**数据 → 画法：** 对有限编码状态可用案例和全组合误差矩阵明确适用域，注明值域、误差单位和是否按工作负载频率加权。 对读 [TensorBridge 的目标GPU与位域/流水线设计](design-specialized-continued.md#case-tensorbridge)。

</details>

<a id="tensorbridge-f11"></a>
## 原图卡：TensorBridge：不同 GEMM 形状的归一化性能

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个 M 值内按模型、矩阵形状分组的多基线加速柱状图](../experimental/assets/arxiv-2026-tensorbridge-F11.png)](../experimental/assets/arxiv-2026-tensorbridge-F11.png)

**F11，物理 p12，arXiv:2612.39491v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f11) · [原文](https://arxiv.org/pdf/2612.39491v1#page=12)。

**先看图：** 四行为何用同一纵轴？末列和正文报告的 1.91× 是否是同一统计量？

<details><summary>核对答案与选图建议</summary>

图中四行分别为 M=16、128、512、4096，每行10个模型来源的矩阵形状，最后一列是本行形状几何平均；§5.3 以重复测量中位延迟计算相对 cuBLAS BF16 加速，共40个配置。正文全配置几何平均 1.91× 对 BF16、1.15× 对 CUTLASS W4A8、2.62× 对 NVFP4A16 Marlin，分母不同。DeepSeek-V3 MoE down 在 M=16 和128分别约0.9×、0.8×，并非全面胜出。§5.1 除另注明外为单节点8×H100、PyTorch 2.11.0、CUDA 12.8；这里不是八卡端到端服务吞吐。

**数据 → 画法：** 多个基线、形状和批次采用小倍图并共享基准线；汇总列与各面板标签分离，明确几何平均的样本集合。 对照[机制原图与读法](../gallery/papers/arxiv-2026-tensorbridge.md)中 F3–F10。

</details>

<a id="tensorbridge-f12"></a>
## 原图卡：TensorBridge：离线 output-token 吞吐随批量变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四模型五批量点的离线生成吞吐折线小倍图](../experimental/assets/arxiv-2026-tensorbridge-F12.png)](../experimental/assets/arxiv-2026-tensorbridge-F12.png)

**F12，物理 p12，arXiv:2612.39491v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f12) · [原文](https://arxiv.org/pdf/2612.39491v1#page=12)。

**先看图：** 这些面板纵轴是否同尺度？最低批量的高相对增益等于最大吞吐吗？

<details><summary>核对答案与选图建议</summary>

F12 是 vLLM 固定长度离线生成，1024输入、512输出 token，FP8 KV cache、关闭 prefix cache，批量1/4/16/64/256；Llama-3.3-70B TP=2。四个面板纵轴上限不统一，图内 Max vs BF16 表示最优相对增益点，不表示该点的绝对吞吐最大。§5.4.1 全四模型五批量几何平均吞吐比为 BF16 1.64×、FP8 1.09×、W4A8 1.13×、Marlin 1.35×；B=256 时 W4A8 略高，TensorBridge 为其0.98–0.99×。不是在线请求 SLO 或单次响应时长。

**数据 → 画法：** 用批量扫描折线展示不同负载区间；对不同模型保留实际单位与独立纵轴，绝对吞吐和相对增益分开标明。 对照[机制原图与读法](../gallery/papers/arxiv-2026-tensorbridge.md)中 F3–F10。

</details>

<a id="tensorbridge-f13"></a>
## 原图卡：TensorBridge：在线供给请求率与持续吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ShareGPT 四模型在线请求率扫描及持续请求吞吐折线](../experimental/assets/arxiv-2026-tensorbridge-F13.png)](../experimental/assets/arxiv-2026-tensorbridge-F13.png)

**F13，物理 p13，arXiv:2612.39491v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f13) · [原文](https://arxiv.org/pdf/2612.39491v1#page=13)。

**先看图：** 哪个轴是提供的请求负载？平台以后仍可推出低延迟或 SLO 达标吗？

<details><summary>核对答案与选图建议</summary>

F13 的横轴是 offered request rate，纵轴是 sustained request throughput（均 req/s），四模型横纵轴范围不同。§5.4.2 ShareGPT 回放报告本方法峰值依次73.1、66.7、44.6、19.5 req/s，相对 BF16 1.16–1.63×；图中文字为相对 BF16 的最大增益及对应负载，不是所有点的比率。另文中报道低负载 70B p90 TPOT 20.4ms vs W4A8 22.4ms，但 F13 并未画 TPOT；即使附上边际 p90 也不能推导 TTFT 与 TPOT 的联合请求达标率。

**数据 → 画法：** 供给负载作横轴、实际完成吞吐作纵轴，折线显示饱和点；若主张 SLO，应另画请求级联合达标率或延迟随负载曲线。 对照[机制原图与读法](../gallery/papers/arxiv-2026-tensorbridge.md)中 F3–F10。

</details>

<a id="tensorbridge-f14"></a>
## 原图卡：TensorBridge：Prefill 与 Decode 的管线利用率消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种形状分别消融自身关键优化，分组柱比较三个资源的峰值占比](../experimental/assets/arxiv-2026-tensorbridge-F14.png)](../experimental/assets/arxiv-2026-tensorbridge-F14.png)

**F14，物理 p13，arXiv:2612.39491v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-tensorbridge.md#tensorbridge-f14) · [原文](https://arxiv.org/pdf/2612.39491v1#page=13)。

**先看图：** TC、ALU 与 DRAM 的利用率可以相加成一个百分比吗？两面板的去除项相同吗？

<details><summary>核对答案与选图建议</summary>

§5.5 的 prefill GEMM(4096,24576,4096) 中完整内核 TC 活动78.8%、ALU 活动36.8% 可重叠，各分母为本资源峰值，不能堆成115.6%。恢复普通调度 TC74.4%，去预交错布局 TC61.7%、ALU44%。decode GEMM(16,8192,28672) TC活动7.1%；132个SM仅64个输出 tile，去掉 Stream-K 后 DRAM利用率从58.8%降到36.5%，同形状 CUTLASS W4A8 39.7% 是正文另述、非本图曲线。每面板仅选择一个代表形状，不支持所有负载的因果量级。

**数据 → 画法：** 分组柱比较各资源独立利用率，颜色区分实际消融项；不同 regime 以分面和明确形状标明，避免用百分比堆叠混淆重叠。 对照[机制原图与读法](../gallery/papers/arxiv-2026-tensorbridge.md)中 F3–F10。

</details>

<a id="agentfs-f2"></a>
## 原图卡：AgentFS：准入成本与镜像层复用的动机证据

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![准入阶段堆叠柱、固定64MiB文件数扫描与层复用容量柱](../experimental/assets/arxiv-2026-agentfs-F2.png)](../experimental/assets/arxiv-2026-agentfs-F2.png)

**F2，物理 p3，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f2) · [原文](https://arxiv.org/pdf/2612.33321v1#page=3)。

**先看图：** 为何三个面板不能直接比较柱或曲线高度？

<details><summary>核对答案与选图建议</summary>

§2.3、F2(a1) 每批1、4、6冷启动的两个堆叠柱依次Kuasar virtiofs及本地Firecracker ext4，分解 import/unpack/launch/mkfs，单位秒；(a2) 固定64MiB，仅改变文件数64/1k/16k，比较 buffered 与 syncfs 后的毫秒对数轴；(b) 六个suite按唯一/重复压缩字节堆叠、单位GiB。SWE-bench Verified 73.5%重复、MLAgentBench 82.0%，R2E-Gym 4.6%为文本报告；不是缓存命中率。§4.1 Testbed A 为i9-14900K与本地NVMe，100k准入suite按510公开manifest的统计构造镜像，不是直接运行510个原始镜像。

**数据 → 画法：** 动机页把时间分解、受控参数扫描、数据分布并排，维持独立单位及分母，说明测试层级。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f3"></a>
## 原图卡：AgentFS：并发耐久争用与历史深度扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![checkpoint p99对数轴与600文件stat归一化查找延迟](../experimental/assets/arxiv-2026-agentfs-F3.png)](../experimental/assets/arxiv-2026-agentfs-F3.png)

**F3，物理 p3，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f3) · [原文](https://arxiv.org/pdf/2612.33321v1#page=3)。

**先看图：** 右图叉号是一个已测延迟值还是不可测条件？

<details><summary>核对答案与选图建议</summary>

F3左面板画耐久checkpoint p99（1MiB/turn，C=1–64，log ms），§2.3 由C=1到64，DeltaFS 8.5→64ms、Btrfs 9.4ms→1.6s、XFS20ms→6.5s；各自倍率7.5/173/325×。右面板为600文件stat查找延迟，随版本深度相对自身浅层归一化，OverlayFS到深层升3.54×，D≈100有mount失败叉号，不应将该点当测量值；DeltaFS升2.24×。图内标(c)/(d)，总图注称(a)/(b)，按左右实际内容读。

**数据 → 画法：** 分别画并发和历史深度敏感性，失败点标为不可用而不是填高延迟；保留真实单位、归一化基准与面板差异。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f7"></a>
## 原图卡：AgentFS：六类负载的实时MicroVM准入并发扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六面板断轴分组柱展示请求并发与VM每小时准入吞吐](../experimental/assets/arxiv-2026-agentfs-F7.png)](../experimental/assets/arxiv-2026-agentfs-F7.png)

**F7，物理 p10，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f7) · [原文](https://arxiv.org/pdf/2612.33321v1#page=10)。

**先看图：** 10万沙箱是每个柱实际运行十万次吗？断轴可用柱高比例读加速吗？

<details><summary>核对答案与选图建议</summary>

§4.2 Testbed B为双Kunpeng 950（384逻辑CPU、1TiB、21TiB LVM ext4）；多批实际KVM启动、验证可写Guest，以稳态实测吞吐推导100k完成时间，并非每柱完整实跑100k。B=8–256，F7每面板有断轴与不同取值范围；B=256 AgentFS两VMM跨suite 96.3k–196.3k VMs/h，约0.51–1.04h/100k，Nydus分母1.59–8.30×。§4.1 镜像根据公开manifest统计构建。与F8仅storage/runtime-pool无VMM不同。

**数据 → 画法：** 数量级相差大的吞吐柱可断轴，但需清楚标记并读刻度，不按可见柱高比计算；区分实测速率与推导总时长。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f8"></a>
## 原图卡：AgentFS：空存储准入过程的四轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![冷缺失率、累积磁盘、任务中位延迟、吞吐及消融同步轨迹](../experimental/assets/arxiv-2026-agentfs-F8.png)](../experimental/assets/arxiv-2026-agentfs-F8.png)

**F8，物理 p11，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f8) · [原文](https://arxiv.org/pdf/2612.33321v1#page=11)。

**先看图：** 横轴10k是时间还是已完成任务？冷缺失下降与累计容量持平分别证明什么？

<details><summary>核对答案与选图建议</summary>

§4.2 F8是100,096沙箱流的起始10,240个、96 unique bases、B=256、Testbed B，横轴已完成沙箱（千），不含VMM启动。四轨分别cold miss比例、log disk累计量、median task latency与pool throughput；约6.9k任务吸收完初始cold base，全文100,096 storage任务7.61min、789.7k/h全程平均、warm稳态1.2–1.35M/h。去共享层或ShardGroupWal改变曲线；与F7 live KVM 吞吐不是同一口径。不能从进度轴推断等时间间距。

**数据 → 画法：** 同一个过程的多种指标共享进度轴并上下对齐；用消融追踪资源、时延和速率，横轴不标作时间。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f9"></a>
## 原图卡：AgentFS：双试验平台的并发checkpoint吞吐与尾延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双平台分面比较吞吐、p99、AsyncPublisher消融与在线GC](../experimental/assets/arxiv-2026-agentfs-F9.png)](../experimental/assets/arxiv-2026-agentfs-F9.png)

**F9，物理 p11，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f9) · [原文](https://arxiv.org/pdf/2612.33321v1#page=11)。

**先看图：** A、B两个平台的吞吐曲线能直接当作架构加速比吗？星号代表什么？

<details><summary>核对答案与选图建议</summary>

F9是每turn 1MiB的耐久checkpoint。Testbed B（集群磁盘阵列，C=1–256）与A（本地NVMe，C=1–64，且额外x86-only DeltaFS）是不同硬件和基线集合；§4.3 B端 C=256实测393.3 ckpt/s，10,240次/26.0s、p99=0.68s；A端 C=64为1,387.6 ckpt/s。对相同测试台基线比较，Btrfs 5.8×、OverlayFS-tar 37.8×、XFS 40.5×仅B端C256。星号是+Online GC干扰条件，不是误差或显著性。

**数据 → 画法：** 采用平台×指标矩阵小倍图，同时看吞吐与尾延迟；消融用线型，干扰条件用专门标记，不能跨平台直接计算优化倍率。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f10"></a>
## 原图卡：AgentFS：耦合进程与文件系统的 checkpoint 和 rollback

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![固定文件系统增量、扫描触达Python堆大小的双面板对数延迟折线](../experimental/assets/arxiv-2026-agentfs-F10.png)](../experimental/assets/arxiv-2026-agentfs-F10.png)

**F10，物理 p12，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f10) · [原文](https://arxiv.org/pdf/2612.33321v1#page=12)。

**先看图：** 两面板的 volatile tmpfs 参考与耐久方案是否满足相同持久性？

<details><summary>核对答案与选图建议</summary>

F10 Testbed A local NVMe，FS delta固定16MiB、Touched Python Heap 32MiB–1GiB，纵轴log ms。§4.3 durable coupled checkpoint 2.93–8.05ms 对 CRIU 系统12.5–416ms；durable rollback 1.64–6.16ms、对照24.2–160.4ms，后一范围仅32–512MiB；至1GiB hot rollback为11.27ms。DBox* tmpfs 明示不落盘同步，不是同耐久等级对照。AgentFS热回退利用guest内CoW fork，§5大匿名堆跨宿主冷恢复另需序列化或懒加载，不能把该曲线当冷恢复。

**数据 → 画法：** 两个操作在相同堆大小与单位下分面，额外固定FS delta；用图例区分不同语义而不是只按最快柱排名。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f11"></a>
## 原图卡：AgentFS：脏数据规模扫描与提交路径消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4KiB至512MiB的耐久快照延迟折线，含Guest RPC和宿主耐久点](../experimental/assets/arxiv-2026-agentfs-F11.png)](../experimental/assets/arxiv-2026-agentfs-F11.png)

**F11，物理 p12，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f11) · [原文](https://arxiv.org/pdf/2612.33321v1#page=12)。

**先看图：** 为什么提交延迟很平坦也不等于写入512MiB只需数毫秒？

<details><summary>核对答案与选图建议</summary>

F11 固定Testbed A NVMe，4KiB到512MiB增量为131,072×，横轴为离散大小（非统一线性距离），纵轴log ms。§4.3 本方法耐久 snapshot 1.64–3.61ms、guest RPC 1.99–4.02ms；对 OverlayFS-tar 最高73.0×。写入期间4KiB脏块已流到日志，提交只封存增量；图不是脏数据生成或完整写入总耗时。w/o Prezero+Spare 去除备段机制是后回退与cold-state提交的对照，图内标(c)仍按完整F11记录。

**数据 → 画法：** 把随参数变化的操作延迟与端到端RPC同时画出，标清数据准备在哪一步；消融须明确省掉的是哪部分工作。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f12"></a>
## 原图卡：AgentFS：分支扇出的总准备时长

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按1到64并行分支数的分组对数柱](../experimental/assets/arxiv-2026-agentfs-F12.png)](../experimental/assets/arxiv-2026-agentfs-F12.png)

**F12，物理 p12，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f12) · [原文](https://arxiv.org/pdf/2612.33321v1#page=12)。

**先看图：** G=64时37.2ms是每分支耗时吗？

<details><summary>核对答案与选图建议</summary>

F12 1→G fan-out prep，G=1/4/16/64、五轮中位数、Testbed A NVMe；§4.4 固定69,552文件、3.04GiB rootfs。总准备0.28ms→37.2ms，64个分支平均分摊约0.58ms，并非每分支实际延迟测量；最大并发下相对XFS 86×、DeltaBox pool 3.5×。该图未测VM启动或共享RAM占用，后者来自正文。

**数据 → 画法：** 分组柱适合少量离散并发设置，数量级跨度大可用log轴，并明确 total vs 单操作分摊。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f13"></a>
## 原图卡：AgentFS：版本历史深度的普通查找与回退

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一历史深度分别画600文件归一化stat和回退毫秒对数图](../experimental/assets/arxiv-2026-agentfs-F13.png)](../experimental/assets/arxiv-2026-agentfs-F13.png)

**F13，物理 p13，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f13) · [原文](https://arxiv.org/pdf/2612.33321v1#page=13)。

**先看图：** 左图查找近似平坦，右图回退也能称为恒定吗？

<details><summary>核对答案与选图建议</summary>

F13 Testbed A D=1–100；左归一化600文件stat，参照各方法浅层；OverlayFS在D≈100 mount失败，3.54×标记不能当成功测量，DeltaFS正文2.24×。右图有qcow2+reboot、OvFS+reboot、DBox CRIU及本方法，纵轴log ms且AgentFS绿色随深度上升。§4.4 D100宿主回放<9ms；普通查找脱离历史深度，不等于构建/还原视图也恒定。另10,240-op并发rollback storm C=1–256的0.08–0.10ms中位来自Testbed B，不是F13纵轴。

**数据 → 画法：** 为不同操作分别画指标，保留归一化和真实时延两种口径；将失败标记为失败。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f14"></a>
## 原图卡：AgentFS：编程搜索与强化学习的状态编排成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同平台和任务的状态耗时对数柱，对照完整波次和仅checkpoint下界](../experimental/assets/arxiv-2026-agentfs-F14.png)](../experimental/assets/arxiv-2026-agentfs-F14.png)

**F14，物理 p13，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f14) · [原文](https://arxiv.org/pdf/2612.33321v1#page=13)。

**先看图：** 右面板中所有 baseline 是否也完成了与本方法相同的整波次？

<details><summary>核对答案与选图建议</summary>

F14(a) Testbed A、12 repo、144 live-KVM节点、156 checkpoints及96 backtracks，状态时间2.49s vs OverlayFS-tar+reboot49.8s、DeltaBox CRIU8.98s，20×是状态开销比，不是总任务墙钟；tLLM=0总墙钟87.6s vs volatile tmpfs85.4s是正文另一比较。(b) Testbed B，64×32=2,048轨迹、2,112活跃沙箱，本方法16.1s含fan-out+ckpt+rollback+GC，对比的Btrfs30.1s、OverlayFS-tar196.9s、XFS210.7s仅ckpt，属于其它完整方案可能耗时的下界，不是完整RL训练速度实测。

**数据 → 画法：** 分别给平台和任务分面，操作覆盖范围不同需在标签里注明完整波次与下界，不包装为同工作量平均加速。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f15"></a>
## 原图卡：AgentFS：稳态工作负载与修改比例的I/O加速

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![宏/构建任务分组柱与文件修改比例扫描柱，参考1×](../experimental/assets/arxiv-2026-agentfs-F15.png)](../experimental/assets/arxiv-2026-agentfs-F15.png)

**F15，物理 p13，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f15) · [原文](https://arxiv.org/pdf/2612.33321v1#page=13)。

**先看图：** 第三种缓存策略为什么标 unsafe？速度比可直接当相同功能的替代吗？

<details><summary>核对答案与选图建议</summary>

F15 Testbed A，统一参照uncached stock virtiofsd+OverlayFS的1.0×（虚线），纵轴log speedup。(a) uncached AgentFS 四项1.07–1.25×、git0.95×；immutable缓存3.3–9.7× read-heavy。(b) 每组对2,000文件metadata+read scan，0–20%修改率，AgentFS相对uncached为7.3–10.2×。virtiofsd cache=auto 会缓存mutable文件/目录项，§4.5指出host rollback后可陈旧，故标unsafe；不是同可回退语义基线。

**数据 → 画法：** 统一参考线，按缓存模式与工作负载分组；将语义不等价的高性能参考明确标记。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="agentfs-f16"></a>
## 原图卡：AgentFS：冷恢复延迟与跨负载存储成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![日志容量对冷恢复毫秒折线及逻辑容量对CAS真实磁盘的对数柱](../experimental/assets/arxiv-2026-agentfs-F16.png)](../experimental/assets/arxiv-2026-agentfs-F16.png)

**F16，物理 p14，arXiv:2612.33321v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-agentfs.md#agentfs-f16) · [原文](https://arxiv.org/pdf/2612.33321v1#page=14)。

**先看图：** 左图时间可直接代表掉电恢复验证吗？右图两种容量为何相差多个数量级？

<details><summary>核对答案与选图建议</summary>

F16(a) Testbed A NVMe，64KiB/turn与1MiB/turn，X轴uncompacted journal MiB(log)、Y轴恢复ms线性；§4.6 另报告10 commits 0.17ms至500MiB 12.0ms；图中1MiB/turn最右点约8ms，64KiB/turn最右点约17ms且日志更小，图面并未给出明确的500MiB/12ms对应点。图文口径保留差异，不以文字替代读数。1,200次SIGKILL为userspace daemon崩溃（1,114 post-fdatasync、86 pre-fdatasync），全部无腐坏，但不包含block reordering和完整power-cut模拟。(b) 比较100k sandbox的逻辑解包体积和共享CAS磁盘，正文128–220TiB、19–2,680×减少；是共享去重，不是单镜像压缩率，额外内存/预零化开销另在Table2。

**数据 → 画法：** 将恢复规模扫描与成本对数柱分面，分别明确横轴数据量和物理/逻辑容量；可靠性结论需注明实际故障模型。 对读[机制原图](../gallery/papers/arxiv-2026-agentfs.md)中F1、F4–F6。

</details>

<a id="coverpipe-f3"></a>
## 原图卡：CoverPipe：固定10小时预算下的低带宽收敛

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Dense与MoE训练loss随带宽折线及对最优baseline的loss gain柱](../experimental/assets/arxiv-2026-coverpipe-F3.png)](../experimental/assets/arxiv-2026-coverpipe-F3.png)

**F3，物理 p8，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f3) · [原文](https://arxiv.org/pdf/2612.36109v1#page=8)。

**先看图：** 十小时loss点是每种配置独立实跑十小时得到的单点吗？

<details><summary>核对答案与选图建议</summary>

§4.2、Appendix D.1/F8：由训练tokens seen按各方法实测平均TPS换算wall-clock并截到10h，取10小时最近20个记录epoch平均training loss，而非每个点直接10h单次观测。60/100/200/500Mbps、主路径ρ=64；Dense η=8/8/16/32、MoE η=16/16/32/64（Table5，BF16-sized slots/token，实测TPS相对SSN下降≤2%）。C.4 MoE总690M参数、active275M、8专家top2；Dense约205.7M（C.1）。(c)对最佳baseline的绝对loss差为正表示改善，不是百分比或吞吐加速。

**数据 → 画法：** 固定耗时预算的损失曲线把通信吞吐与收敛共同呈现；配套绝对差图，注明时间换算方法与每点所选附加通信参数。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f4"></a>
## 原图卡：CoverPipe：固定token预算下的压缩与残差扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![主路径压缩比与附加残差量的两幅validation loss折线](../experimental/assets/arxiv-2026-coverpipe-F4.png)](../experimental/assets/arxiv-2026-coverpipe-F4.png)

**F4，物理 p8，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f4) · [原文](https://arxiv.org/pdf/2612.36109v1#page=8)。

**先看图：** 为何固定token的F4和固定10小时的F3不能混着排名？

<details><summary>核对答案与选图建议</summary>

§4.3、C.1/C.2：8个logical stages在单GPU单进程运行，压缩/解压保持一致，固定120K steps≈3.9B tokens（约20 tokens/parameter）。F4a η=0，ρ=8×–128×，各方法每ρ选最优lr；无压缩虚线仍低于压缩。F4b ρ各线、η=0/8/16/32/64/128，D.1/F10固定lr=0.001。汇总loss取EMA(λ=0.9)曲线末20记录epoch均值；不能据末点直接判断达到该loss的真实耗时或吞吐。η是额外wire slots/token，主路径比率不等于总发送比率。

**数据 → 画法：** 将速度与训练质量拆为固定时间和固定工作量两组图。对参数矩阵用每条曲线一个固定ρ，不能混用学习率比较口径。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f5"></a>
## 原图卡：CoverPipe：模型规模的loss差与压缩惩罚

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![随层数4、8、16变化的无压缩和压缩validation loss](../experimental/assets/arxiv-2026-coverpipe-F5.png)](../experimental/assets/arxiv-2026-coverpipe-F5.png)

**F5，物理 p8，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f5) · [原文](https://arxiv.org/pdf/2612.36109v1#page=8)。

**先看图：** 横轴只改变深度吗？差值数字是相对百分比还是绝对loss差？

<details><summary>核对答案与选图建议</summary>

Appendix C.4 Table4、D.1/F11：层数4/8/16、H=512/1024/2048同步变化，维持H/L=128；参数65.1M/205.7M/1028M，压缩边界3/7/15、ρ=32、η=0。三模型均120K步，非每个规模单独调整到相同tokens/parameter。图差约0.47、0.31、0.25是绝对validation loss差；正文提出更大计算窗可能容纳更多残差，但F5不含重叠，也没有隔离深度单变量效应。

**数据 → 画法：** 当多个规模维度联动，应给出规模配置表；可加绝对间距标记，不把联合缩放归因于单个自变量。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f6"></a>
## 原图卡：CoverPipe：稀疏设计的训练稳定性消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同前后向选择与完整稀疏设计的training loss随token变化](../experimental/assets/arxiv-2026-coverpipe-F6.png)](../experimental/assets/arxiv-2026-coverpipe-F6.png)

**F6，物理 p8，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f6) · [原文](https://arxiv.org/pdf/2612.36109v1#page=8)。

**先看图：** 三条曲线是否能单独确定index compression与norm rescaling各自贡献？

<details><summary>核对答案与选图建议</summary>

§4.4、Appendix D.1：8层dense、ρ=64、lr=0.003，独立前后向选择的曲线明显不收敛；复用前向索引的backward matching恢复稳定；完整设计仍无residual overlap，加入索引压缩与保范数rescaling后改善。图不单独拆二者的效应；横轴tokens seen B、纵轴training loss，非validation或实际时间。backward matching编码BF16值和INT32索引，其稀疏范围至少sequence length×hidden dimension。

**数据 → 画法：** 训练稳定性用完整随工作量的曲线，不仅末值；消融若同时改变多个项，明确这是联合改动而非逐项因果。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f7"></a>
## 原图卡：CoverPipe：隐藏方向激活梯度的归一化空间轮廓

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四方法第五stage attention输出梯度绝对值随hidden index](../experimental/assets/arxiv-2026-coverpipe-F7.png)](../experimental/assets/arxiv-2026-coverpipe-F7.png)

**F7，物理 p9，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f7) · [原文](https://arxiv.org/pdf/2612.36109v1#page=9)。

**先看图：** 每条曲线最高点都为1，能否说明不同方法梯度绝对量级相等？

<details><summary>核对答案与选图建议</summary>

§4.4、Appendix D.1：epoch100 checkpoint，ρ=16、η=4，第五stage attention输出的梯度幅值。每(method, layer)分别除以其峰值，图显示分布形状而非绝对梯度大小；固定子空间方法边界h=64后被压低，CoverPipe在多方向保持非零信号；F12补其他layer。不能从归一化曲线推出各层绝对梯度或任务精度相同，更不是每个样本统一收到全部方向。

**数据 → 画法：** 按坐标索引的小倍图适合查看集中或抑制的空间模式，但逐曲线归一化必须明示；绝对比较另保留尺度。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f8"></a>
## 原图卡：CoverPipe：固定时间预算的完整曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Dense和MoE各四种带宽的训练loss和转换时间轨迹](../experimental/assets/arxiv-2026-coverpipe-F8.png)](../experimental/assets/arxiv-2026-coverpipe-F8.png)

**F8，物理 p22，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f8) · [原文](https://arxiv.org/pdf/2612.36109v1#page=22)。

**先看图：** F8与F3是独立重复实验吗？某条曲线相同横坐标意味着处理token数相同吗？

<details><summary>核对答案与选图建议</summary>

Appendix D.1说明F8就是F3(a/b)的底层曲线，非另一组重复实验。每方法以tokens seen除以实测平均throughput换为wall-clock，截取10小时；F3末值取近10h的20个记录epoch平均。每行固定模型（Dense200M、MoE690M），每列带宽60/100/200/500Mbps，各选η见Table5。相同估计时间可对应不同token数量与训练进展；该轨迹不表示每一步 wall-clock 被独立计时。

**数据 → 画法：** 用模型×数据条件的共同轴小倍图展示完整学习曲线，主文摘要末点时链接同一实验和统计汇总窗口。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f9"></a>
## 原图卡：CoverPipe：不同压缩比与各方法的完整验证曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个压缩方法，每种五个rho值的validation loss/token折线](../experimental/assets/arxiv-2026-coverpipe-F9.png)](../experimental/assets/arxiv-2026-coverpipe-F9.png)

**F9，物理 p23，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f9) · [原文](https://arxiv.org/pdf/2612.36109v1#page=23)。

**先看图：** 哪一个面板对应F4a的绿色曲线？为何没有无压缩baseline？

<details><summary>核对答案与选图建议</summary>

Appendix D.1 F9是F4a底层数据，SSN、ResBM、TokenTopK（即CoverPipe η=0）三面板，每条ρ=8/16/32/64/128；各方法各ρ使用独立调优lr。F4a有无压缩参考线但F9不展示该曲线。120K步约3.9B tokens，D.1 末20记录epoch的EMA(λ=.9)均值用于汇总。不是按真实时间比较收敛，也无需把F9的15条曲线当作15个独立seed。

**数据 → 画法：** 多因素算法比较先按方法分面、再用同一颜色强度表达固定压缩参数；如摘要图有额外参考线，注明其不在完整曲线面板中。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f10"></a>
## 原图卡：CoverPipe：各固定rho的残差量训练轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五个固定主路径压缩比面板，分别扫描附加残差量](../experimental/assets/arxiv-2026-coverpipe-F10.png)](../experimental/assets/arxiv-2026-coverpipe-F10.png)

**F10，物理 p23，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f10) · [原文](https://arxiv.org/pdf/2612.36109v1#page=23)。

**先看图：** 与F9不同，F10各曲线是否重新调优学习率？

<details><summary>核对答案与选图建议</summary>

D.1 F10为F4b底层曲线，ρ=8/16/32/64/128五面板，各η=0/8/16/32/64/128，全部固定lr=.001（包含η=0）。坐标tokens seen B及validation loss，末20记录epoch的EMA(λ=.9)均值形成F4b。η是额外的BF16-sized slots/token，不含在主路径ρ中；固定token实验的单GPU逻辑stage不直接证明低带宽环境额外传输均能藏在空闲窗口。

**数据 → 画法：** 一个因素固定作分面、另一个作曲线，控制学习率与总数据量；不同ρ间不能把相同η当作相同总压缩比例。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f11"></a>
## 原图卡：CoverPipe：三模型规模的训练轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种层数各两条压缩与无压缩验证loss曲线](../experimental/assets/arxiv-2026-coverpipe-F11.png)](../experimental/assets/arxiv-2026-coverpipe-F11.png)

**F11，物理 p23，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f11) · [原文](https://arxiv.org/pdf/2612.36109v1#page=23)。

**先看图：** F11与F5的结论是否为不同训练样本？为何3幅曲线的loss绝对值不能归因于压缩？

<details><summary>核对答案与选图建议</summary>

Appendix C.4/Table4、D.1：F11是F5底层曲线，层数4/8/16、H=512/1024/2048、65.1M/205.7M/1028M参数，边界3/7/15；共同ρ=32、η=0和120K步。最佳lr曲线EMA(.9)；模型宽度与深度共同变化。应在每面板内看压缩vs本尺寸baseline差，而非把跨面板绝对loss下降全归因于压缩。F5最终差距0.47→0.31→0.25不构成不同模型训练速度或统计显著性证据。

**数据 → 画法：** 模型规模分面内做同配置对照，主文放末值时保留完整训练曲线与混杂变量表。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f12"></a>
## 原图卡：CoverPipe：各层归一化梯度方向分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七个layer的四方法梯度轮廓矩阵和h=64边界](../experimental/assets/arxiv-2026-coverpipe-F12.png)](../experimental/assets/arxiv-2026-coverpipe-F12.png)

**F12，物理 p24，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f12) · [原文](https://arxiv.org/pdf/2612.36109v1#page=24)。

**先看图：** 所有小图峰值都为1，能跨行或跨列比较梯度绝对幅值吗？

<details><summary>核对答案与选图建议</summary>

D.1，epoch100，ρ=16、η=4，F7正文称第五stage，F12原图行标0,1,2,3,4,6,7（缺layer5）；编号对应关系不明确，照实保留。每(method,layer)分别峰值归一化；虚线h=64为固定保留子空间界线。图中边缘layer0/7的SSN/ResBM残余梯度分布较中间层更宽，不能说所有层的补空间都为零。不能从这些图推出绝对梯度、跨seed稳定性或所有时间点均成立。

**数据 → 画法：** 层×方法矩阵适合展示规律与例外，统一坐标但说明逐面板归一化；保留layer编号与原文映射的不明确处。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f13"></a>
## 原图卡：CoverPipe：Dense吞吐与附加残差量阈值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![无压缩带宽–TPS曲线与四带宽并排候选方法吞吐柱](../experimental/assets/arxiv-2026-coverpipe-F13.png)](../experimental/assets/arxiv-2026-coverpipe-F13.png)

**F13，物理 p25，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f13) · [原文](https://arxiv.org/pdf/2612.36109v1#page=25)。

**先看图：** 红色水平虚线是服务SLO或统计误差吗？为什么左面板含100,000Mbps？

<details><summary>核对答案与选图建议</summary>

D.2 F13与F3同配置。左面板无压缩跨60、100、200、500、100,000 Mbps的平均TPS；左图带宽横轴呈对数间距，应按刻度而非线性距离读数。后四面板分别固定60/100/200/500Mbps，比较SSN、ResBM及TokenTopK η=8/16/32/64，红色虚线是每面板SSN TPS×0.98，不是误差条。按最大仍在阈值之上的η选取 Table5 Dense 8/8/16/32，不能把100,000Mbps参考误读为第五个同配置压缩组。

**数据 → 画法：** 将带宽扫描和固定带宽的候选参数柱分开，画出每面板独立阈值并说明其相对基线；选择规则不是测量误差。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f14"></a>
## 原图卡：CoverPipe：MoE吞吐阈值与计算窗口

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MoE无压缩TPS曲线和四带宽带残差参数候选柱](../experimental/assets/arxiv-2026-coverpipe-F14.png)](../experimental/assets/arxiv-2026-coverpipe-F14.png)

**F14，物理 p25，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f14) · [原文](https://arxiv.org/pdf/2612.36109v1#page=25)。

**先看图：** 相比Dense F13，MoE在相同带宽是否容纳更多附加传输？

<details><summary>核对答案与选图建议</summary>

F14同F13版式，D.1/Table5在60/100/200/500Mbps选η=16/16/32/64，Dense为8/8/16/32；每面板按最大仍不低于SSN TPS×.98选择。MoE top2专家计算时窗增大，容纳较大η；D.2正文误写clear threshold at a smaller η，和Table5较大可选η方向不一致，保留原文与选择规则并分别解释。绝对TPS因模型计算量不同不能用相同带宽直接计算通信方法跨模型加速。

**数据 → 画法：** 相同图形布局适合跨模型对读，但阈值是各模型自己的；正文与图表方向不合时保留核对线索。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="coverpipe-f15"></a>
## 原图卡：CoverPipe：先工作配置的相对顺序复核与新方法扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2B浅宽模型在五十亿token预算下的复现曲线与eta扫描](../experimental/assets/arxiv-2026-coverpipe-F15.png)](../experimental/assets/arxiv-2026-coverpipe-F15.png)

**F15，物理 p26，arXiv:2612.36109v1，固定100篇之外补充案例。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coverpipe.md#coverpipe-f15) · [原文](https://arxiv.org/pdf/2612.36109v1#page=26)。

**先看图：** 作者说复现排名一致，等于复现了原论文完全相同的绝对loss吗？

<details><summary>核对答案与选图建议</summary>

D.2：复用Aboudib等工作浅宽2.03B、8 blocks、H=4096、ρ=100（h=40）、5B tokens配置（约2.5 tokens/param），但数据OpenWebText而非C4、warmup/衰减和clip设置不同；作者明确绝对loss不可跨论文比。F15a 五种模型含AdamW/Muon，顺序匹配（ResBM领先SSN，Muon优于AdamW，uncompressed最好）。F15b CoverPipe统一AdamW、η=0/20/40/81，曲线EMA=.9；是作者实现下的相对结论，不是独立复现实验或硬件吞吐图。

**数据 → 画法：** 在复现实验中把与先工作对齐的对照与新方法扩展分面；列出不一致的训练设置，不用跨论文绝对数值宣称复现。 对读[调度与传播路径原图](../gallery/papers/arxiv-2026-coverpipe.md) F1/F2。

</details>

<a id="sbox-f3"></a>
## 原图卡：SBox：四语言运行时的FaaS端到端延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两组带断轴的多基线平均延迟柱状图，叉号表示不支持](../experimental/assets/arxiv-2026-sbox-F3.png)](../experimental/assets/arxiv-2026-sbox-F3.png)

**F3，物理 p11，arXiv:2612.39046v1，固定100篇之外补充案例。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-sbox.md#sbox-f3) · [原文](https://arxiv.org/pdf/2612.39046v1#page=11)。

**先看图：** 左面板顶端3255和若干叉号该如何读？

<details><summary>核对答案与选图建议</summary>

§5.2 单台Xeon Gold6530、64物理核、128GB DDR5、Debian13/Linux6.12，关闭超线程与turbo；§5.4 SeBS。F3左Python纵轴断裂表示超高值（ptrace py/ffmpeg约3255ms），右侧Node.js/Rust/Go采用另一纵轴；叉号表示Secpoline某配置未完成或不兼容，不是0ms。正文Python SBox平均7.75% overhead（pagerank例外），其它语言平均12%，相对vanilla。图中误差线的精确定义未在该节交代，不能解释为置信区间。§5.3微基准Table2冷暖路径开销与端到端不同。

**数据 → 画法：** 不同范围可分面或断轴，并标记失败；给出绝对时延和共同baseline，不按截断柱长算倍率。 对读[可信边界与快慢路径F1](../gallery/papers/arxiv-2026-sbox.md#f1)。

</details>

<a id="sbox-f4"></a>
## 原图卡：SBox：PKRU-Safe与拦截组合的延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四FaaS任务比较无拦截、SBox及ptrace组合平均时延](../experimental/assets/arxiv-2026-sbox-F4.png)](../experimental/assets/arxiv-2026-sbox-F4.png)

**F4，物理 p12，arXiv:2612.39046v1，固定100篇之外补充案例。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-sbox.md#sbox-f4) · [原文](https://arxiv.org/pdf/2612.39046v1#page=12)。

**先看图：** pink baseline表示完整受保护且语义等价的配置吗？

<details><summary>核对答案与选图建议</summary>

§5.5 Rust PKRU-Safe case study，四个函数分别pagerank/file-hashing/compression/thumbnailer，粉色默认PKRU-Safe无拦截，SBox与ptrace补系统调用政策；作者指出默认配置并不具备该层保护。相对默认平均SBox增加5%、ptrace增加349%。Secpoline独占MPK，seccomp无法以PKRU区分部件，因此未画；不能将缺失条视为零成本。误差线定义未在图注交代。

**数据 → 画法：** 基线语义弱于新增保护时显式写出，使用绝对延迟柱和同工作负载分组，别只报最低延迟。 对读[可信边界与快慢路径F1](../gallery/papers/arxiv-2026-sbox.md#f1)。

</details>

<a id="sbox-f5"></a>
## 原图卡：SBox：简化用户态内核场景的拦截开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四函数相对unsandboxed百分比开销的对数分组柱](../experimental/assets/arxiv-2026-sbox-F5.png)](../experimental/assets/arxiv-2026-sbox-F5.png)

**F5，物理 p12，arXiv:2612.39046v1，固定100篇之外补充案例。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-sbox.md#sbox-f5) · [原文](https://arxiv.org/pdf/2612.39046v1#page=12)。

**先看图：** 为何SBox结果不能当完整gVisor替代的端到端结论？

<details><summary>核对答案与选图建议</summary>

§5.5 将四函数静态链接，至多18种系统调用；从namespace建立后计时排除setup，SBox仅移植gVisor部分沙箱功能控制变量，不是完整等价实现。图纵轴 Overhead in % 的对数刻度，分母为unsandboxed执行，不是加速比。作者报告SBox四项<3.8%，systrap pagerank14.9%、thumbnailer28.8%；file-hashing/compression正文称2.27×/3.73×，图中对应约127%/273%附加开销（总时长为2.27×/3.73×），不要把百分比开销直接读成总倍率。

**数据 → 画法：** 当拦截成本跨数量级用log百分比轴，注明基线与排除setup的测量边界；不要用简化组件测试声称整体系统等价。 对读[可信边界与快慢路径F1](../gallery/papers/arxiv-2026-sbox.md#f1)。

</details>

<a id="sbox-f6"></a>
## 原图卡：SBox：文件系统sandbox的相对开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![gzip、curl与untar三任务的百分比对数柱](../experimental/assets/arxiv-2026-sbox-F6.png)](../experimental/assets/arxiv-2026-sbox-F6.png)

**F6，物理 p12，arXiv:2612.39046v1，固定100篇之外补充案例。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-sbox.md#sbox-f6) · [原文](https://arxiv.org/pdf/2612.39046v1#page=12)。

**先看图：** 118% overhead是否代表运行时间仅为原生的1.18×？

<details><summary>核对答案与选图建议</summary>

§5.5 将mbox原政策与sanitization逻辑移植到SBox monitor；分母为native unsandboxed执行。gzip压缩Linux源码，SBox<1%、seccomp13.5%；curl从本地服务器下载1GB，约2% vs7.9%；untar解包源码，图文报告约3% vs118%。118%是额外时间（相对原生2.18×总时长），不是1.18×；操作频率和计算/网络比例解释差异来自正文，不是柱本身测出的因果分解。

**数据 → 画法：** 对数百分比柱仍保留负载定义以及native分母；开销转换为总时长时加1，比较频繁/稀少拦截场景。 对读[可信边界与快慢路径F1](../gallery/papers/arxiv-2026-sbox.md#f1)。

</details>

<a id="sbox-f7"></a>
## 原图卡：SBox：Redis与Lighttpd实际服务吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![分面比较四Redis操作和三个HTTP响应大小的千请求每秒](../experimental/assets/arxiv-2026-sbox-F7.png)](../experimental/assets/arxiv-2026-sbox-F7.png)

**F7，物理 p12，arXiv:2612.39046v1，固定100篇之外补充案例。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-sbox.md#sbox-f7) · [原文](https://arxiv.org/pdf/2612.39046v1#page=12)。

**先看图：** 同是千请求每秒，不同Redis操作和HTTP响应大小能直接合并吗？

<details><summary>核对答案与选图建议</summary>

§5.5 Redis-benchmark分别set/get/lpush/lpop，Lighttpd用ab对552B、11KB、123KB内容发1M请求、并发10、重复5轮。图是各工作负载的绝对吞吐（kreq/s），相同工作负载内比较 vanilla 与四拦截方法；正文Lighttpd552B SBox降低约3.7%、Secpoline5.7%，响应更大时相对差异减小。不同操作或响应大小请求所含服务工作量不同，不等价于字节带宽，也不支持p99或请求级SLO。

**数据 → 画法：** 服务吞吐按任务及大小小倍图、保持统一单位；若需尾延迟或带宽，另画相应真实数据。 对读[可信边界与快慢路径F1](../gallery/papers/arxiv-2026-sbox.md#f1)。

</details>

<a id="decompresso-f4"></a>
## 原图卡：Decompresso F4：压缩编码的保留位数与熵界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BF16和FP8的top-3/top-7保留top-half位数与三种范围的熵参考](../experimental/assets/arxiv-2026-decompresso-F4.png)](../experimental/assets/arxiv-2026-decompresso-F4.png)

**F4，物理 p6，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f4) · [原文](https://arxiv.org/pdf/2612.18027v1#page=6)。

**先看图：** 两个面板纵轴相同吗？线就是实测完整压缩后的位宽吗？

<details><summary>核对答案与选图建议</summary>

§4：BF16 和 FP8 的指数 top half 分别为8位和4位；top-3/top-7 编码的位数与 tile、tensor、global 范围的零阶熵参考做对照。这里仅统计上半位，F4 的理想值排除了 seek metadata、packing 和 fragmentation；不能直接当成完整元素或实际内存流量。

**数据 → 画法：** 不同浮点格式按面板区分位宽，用柱表示实际方案统计、线表示熵参考，注明理想参考与元数据边界。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f6"></a>
## 原图卡：Decompresso F6：各编码的总保留位数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![跨张量类别的不同 codec 压缩位数、熵参考及非DNN输入](../experimental/assets/arxiv-2026-decompresso-F6.png)](../experimental/assets/arxiv-2026-decompresso-F6.png)

**F6，物理 p6，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f6) · [原文](https://arxiv.org/pdf/2612.18027v1#page=6)。

**先看图：** 与 F4 的位数能无条件放到一条轴上比较吗？

<details><summary>核对答案与选图建议</summary>

F6 统计完整值的位数并比较编码器与熵参考，§4 说明 BDI 面向指针/整数、BPC 为 bit-plane、ES 用固定长度编码；BF16 原始16位，FP8 原始8位，不能以同一个16位分母解释 FP8。同一张量类别比较方案，不能从位数直接推出速度、面积或功耗；后续 F11/F16 另证。

**数据 → 画法：** 多类输入统一单位但标出不同原始位宽；熵参考用线，编码方案用分组柱，避免把压缩后位数当吞吐。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f8"></a>
## 原图卡：Decompresso F8：动态编码可释放的 L1 份额

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![可变大小均值线、离线校准与 Misra-Gries 字典方法分组柱](../experimental/assets/arxiv-2026-decompresso-F8.png)](../experimental/assets/arxiv-2026-decompresso-F8.png)

**F8，物理 p7，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f8) · [原文](https://arxiv.org/pdf/2612.18027v1#page=7)。

**先看图：** 虚线是另一种实际可用的固定分配方案吗？

<details><summary>核对答案与选图建议</summary>

§4.2–4.3：variable-size(mean) 表示随实际压缩尺寸可利用的均值参考，校准与 MG 按固定 slot 可用容量；正文解释差距对应编译时固定分配与输入变化的代价。O in 的校准近于零并不意味着所有输入完全不可压缩；不显示端到端 speedup。

**数据 → 画法：** 固定容量方案用成对/分组柱、理想可变分配用参考线，纵轴用释放比例，注明是否可真正静态复用。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f10"></a>
## 原图卡：Decompresso F10：段、tile 与 block 的 slot 超界分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![实际压缩尺寸除以分配 slot 的箱线图及 y=1 虚线](../experimental/assets/arxiv-2026-decompresso-F10.png)](../experimental/assets/arxiv-2026-decompresso-F10.png)

**F10，物理 p8，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f10) · [原文](https://arxiv.org/pdf/2612.18027v1#page=8)。

**先看图：** 箱线部分超过1是否意味着相同比例的 kernel launch 会溢出？

<details><summary>核对答案与选图建议</summary>

§4.3：单位分别 segment、tile、block；仅一个 block 总尺寸超过固定 slot 才触发消费者选择未压缩 slot 变体。图上1为实际尺寸等于分配，不是压缩比1；正文报告72段聊天中 Qwen3-32B 步进0.4%和GLM-5.3 0.6% kernel launch 回退，不是 segment 超界频率。具体箱须/离群点定义未在图注明示。

**数据 → 画法：** 用同一阈值线配多粒度分布；报告真正触发条件的统计单位，不能从分段箱线图反推 launch 概率。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f11"></a>
## 原图卡：Decompresso F11：速度和能量与资源扩容方案四组对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同工作负载上的归一化速度柱和能量变化百分比配对图](../experimental/assets/arxiv-2026-decompresso-F11.png)](../experimental/assets/arxiv-2026-decompresso-F11.png)

**F11，物理 p10，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f11) · [原文](https://arxiv.org/pdf/2612.18027v1#page=10)。

**先看图：** 上图1.25×、下图−12% 能否直接相减？各方案一样面积吗？

<details><summary>核对答案与选图建议</summary>

§5.2–5.3、§6：基线为 Wormhole n150 未压缩执行，另外比较 L1 +25%、片外带宽 +25%、片内外带宽 +25%。L1 增容对应每核面积+12.5%，Decompresso +1.6%，带宽方案不提供同面积约束；上图速度以1为基线，下图能量用相对基线百分数（0为基线，负值为节省）。正文报告速度几何均值25%、最高40%，平均能量节省12%、最高28%。Wormhole 基线有微基准/软件对照，增强路径经 Loom/tt-sim 建模、RTL 校验，能量估计含 DRAM pJ/bit、实测功耗校准及综合活动，不是新芯片逐个实测。

**数据 → 画法：** 统一工作负载顺序配上下两个坐标轴，明确速度倍率与百分比变化、综合面积分母，geomean 与单个样本分开。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f12"></a>
## 原图卡：Decompresso F12：FP8 下速度变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左FP8 weights与KV cache、右端到端step的FP8 weights/BF16 KV速度增益](../experimental/assets/arxiv-2026-decompresso-F12.png)](../experimental/assets/arxiv-2026-decompresso-F12.png)

**F12，物理 p10，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f12) · [原文](https://arxiv.org/pdf/2612.18027v1#page=10)。

**先看图：** 这两组柱能否直接当成相同精度的端到端实验？

<details><summary>核对答案与选图建议</summary>

F12(a) 标为 FP8 weights and KV cache，虚线分隔 kernels 与 steps；(b) 只画 steps，标为 fp8 weights, bf16 KV。两边保留独立工作负载、精度及阶段边界，比较各自未压缩执行的速度增益。§6 报告几何均值7%、最高19%（正文整体描述）；图中端到端部分还有更高的单项柱，不应把19%套给全部面板或视为统一上限。

**数据 → 画法：** 压缩格式/工作负载变化须在分面标题明确，速度百分比轴以0为基准，不把不同精度样本合并平均。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f13"></a>
## 原图卡：Decompresso F13：片外、片内和容量共同作用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![原始基线速度增益堆叠和理想内存控制器解码对比，右轴为DRAM流量占原始比例](../experimental/assets/arxiv-2026-decompresso-F13.png)](../experimental/assets/arxiv-2026-decompresso-F13.png)

**F13，物理 p10，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f13) · [原文](https://arxiv.org/pdf/2612.18027v1#page=10)。

**先看图：** 更低 DRAM 流量的理想解码器为何不一定更快？

<details><summary>核对答案与选图建议</summary>

§6.1：白色空心柱为内存控制器处理想、无吞吐上限的熵界解码；分段柱逐步保留片外、片内和 L1 压缩并重分块。右轴点是各方案的 DRAM traffic % raw，不是速度百分比。理想方案约65–70%原始流量、ES约70–75%，但仅压缩片外会遇到本地 NoC 带宽瓶颈；保留片内压缩和重分块额外增加速度。堆叠是顺序加入机制的增益，不是独立贡献或各阶段时间。

**数据 → 画法：** 多机制消融用累积堆叠，另轴用不同记号注明流量分母，明确加入顺序和资源饱和条件。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f14"></a>
## 原图卡：Decompresso F14：静态权重、长寿命状态与激活逐步压缩

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![权重、KV/state、activations 三阶段速度与归一化EDP对照](../experimental/assets/arxiv-2026-decompresso-F14.png)](../experimental/assets/arxiv-2026-decompresso-F14.png)

**F14，物理 p10，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f14) · [原文](https://arxiv.org/pdf/2612.18027v1#page=10)。

**先看图：** 相邻柱之间的差值是否能跨工作负载直接合并？

<details><summary>核对答案与选图建议</summary>

§6.2 权重离线压缩，持久 KV/state 可按页或在线编码，activations 依赖在线 encoder。Qwen3-32B decode 从1.05×到1.30×，Evo2 decode 从1.12×到1.30×；π0.5 由1.07×到1.14×，增益受负载特点影响。正文总体从1.15×到1.24×几何均值：增益分母是超出1的0.24，不是整个1.24（0.09/0.24≈37.5%）；EDP是能量×延迟归一化，不是能量单项。

**数据 → 画法：** 同一工作负载按添加顺序分组柱，EDP单列且标基线1；解释“贡献百分比”究竟除以总增益还是总性能。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f15"></a>
## 原图卡：Decompresso F15：内存容量/带宽敏感性按工作负载类别分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![decode、prefill、encoders、non-DNN四组，L1与BW扫描的speedup和EDP](../experimental/assets/arxiv-2026-decompresso-F15.png)](../experimental/assets/arxiv-2026-decompresso-F15.png)

**F15，物理 p10，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f15) · [原文](https://arxiv.org/pdf/2612.18027v1#page=10)。

**先看图：** L1 size×与 BW× 是同一个参数同时缩放吗？

<details><summary>核对答案与选图建议</summary>

§6.3：两组独立扫描，L1 从0.5×至1.25×，BW从0.75×至1.25×；各列是负载类型，速度和EDP的归一化参考为未压缩基线。内存受限 decode/non-DNN 对带宽更敏感，计算受限 prefill/encoder 对L1容量更敏感；减小 L1 也可能降低能量开销。注意 caption 的0.75×与1.25×比较不能把这两组单变量扫描当作两个旋钮同改后的实测。

**数据 → 画法：** 两个资源轴分行、工作负载分列、速度与EDP分别画；同轴线型统一，标扫描时其他条件及归一化参考。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="decompresso-f16"></a>
## 原图卡：Decompresso F16：编码方式的速度—面积权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![理想per-tile熵界和BPC、FP-H、ES各编码的速度增益与图例面积开销](../experimental/assets/arxiv-2026-decompresso-F16.png)](../experimental/assets/arxiv-2026-decompresso-F16.png)

**F16，物理 p11，arXiv:2612.18027v1，样本外预印本，论文统计与仿真，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-decompresso.md#decompresso-f16) · [原文](https://arxiv.org/pdf/2612.18027v1#page=11)。

**先看图：** 理想熵编码柱能否解释为实际可实现的最优硬件？

<details><summary>核对答案与选图建议</summary>

§6.4：per-tile entropy book 为理想参考，实际在消费者速率下解码复杂且不易在线生成；BPC +2.4%每核面积、FP-H +19.2%、ES +1.6%，不同压缩率可参照F6。速度百分比以未压缩执行0%增益为基线，图例面积开销来自 RTL 综合估计，不是速度曲线上的第二轴。更高压缩率并不自动带来可接受的成本或所有负载提高。

**数据 → 画法：** 用共同速度基线的分组柱与清楚标注的面积成本，理想参考用线，明确面积分母和综合条件。 对读 [F1–F9 硬件和数据格式](design-specialized-continued.md#case-decompresso)。

</details>

<a id="page-parcels-f7"></a>
## 原图卡：Page Parcels F7：布局开销后的净容量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一模型原始容量为100%的BF16和FP8分组柱与ZipNN参考线](../experimental/assets/arxiv-2026-page-parcels-F7.png)](../experimental/assets/arxiv-2026-page-parcels-F7.png)

**F7，物理 p15，arXiv:2612.21497v1 (2026), 26 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-page-parcels.md#page-parcels-f7) · [原文](https://arxiv.org/pdf/2612.21497v1#page=15)。

**先看图：** 两个精度的百分数能不能解释成绝对GB？

<details><summary>核对答案与选图建议</summary>

§7.1：四模型按各自native footprint归一化。精确编码尺寸含64B对齐和CVT，BF16占70.9–71.2%，FP8混合精度84.4–88.2%；packing/CVT加0.91–1.09个百分点，RDT及每流状态单列，未计全部allocator/翻译/cache开销。这是捕获数据的计算结果不是硬件实测，ZipNN线并非另一套Page Parcels系统运行。

**数据 → 画法：** 分组柱匹配模型，原始100%水平线标分母；列出计入和排除的元数据，不能换成绝对容量。 对读 [机制图](design-specialized-continued.md#case-page-parcels)。

</details>

<a id="page-parcels-f8"></a>
## 原图卡：Page Parcels F8：跨提示复用字典的热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Qwen3、Llama3.1和Gemma2的profile prompt到apply prompt矩阵与共同色条](../experimental/assets/arxiv-2026-page-parcels-F8.png)](../experimental/assets/arxiv-2026-page-parcels-F8.png)

**F8，物理 p16，arXiv:2612.21497v1 (2026), 26 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-page-parcels.md#page-parcels-f8) · [原文](https://arxiv.org/pdf/2612.21497v1#page=16)。

**先看图：** 对角vs非对角颜色是否代表推理准确率？

<details><summary>核对答案与选图建议</summary>

§7.1：逐层top-7 KV映射，一个提示profile，应用于其他提示；行列分别输入来源和应用对象，数字为value-stream MDR，即值流大小相对原始比例。41 cells跨三架构正文变化至多0.06个百分点；图中70.7/70.8为舍入值，颜色范围窄；不是模型质量/准确率或端到端物理容量，也不保证未来任意提示。

**数据 → 画法：** 横纵轴明确profile与apply，公共色条标精确单位和窄范围；展示数值让读者检查色差是否有实际意义。 对读 [机制图](design-specialized-continued.md#case-page-parcels)。

</details>

<a id="page-parcels-f9"></a>
## 原图卡：Page Parcels F9：权重和KV覆盖与投影/实测边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Llama3.1与Qwen3在32K context的batch scan，HW投影与GPU软件实测分线](../experimental/assets/arxiv-2026-page-parcels-F9.png)](../experimental/assets/arxiv-2026-page-parcels-F9.png)

**F9，物理 p19，arXiv:2612.21497v1 (2026), 26 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-page-parcels.md#page-parcels-f9) · [原文](https://arxiv.org/pdf/2612.21497v1#page=19)。

**先看图：** 绿色与红色都来自已实现的同一硬件吗？

<details><summary>核对答案与选图建议</summary>

§7.2–7.3：绿色/黄色是压缩traffic推得的近似带宽受限上界；红色DFloat11在A100-80GB对比matched BF16实测软件解码。图中软件在batch1–8有点，后续曲线只显示投影；原生1为基线。预计加速依赖内存路径decoder够快、隐藏开销；Ramulator 2.0 replay验证流量和drain cycles，不是端到端。native roofline校准要求均误差≤10%，DSv2的14.7%被排除；校准误差不是压缩硬件预测CI。红线按同一 Transformers BF16 harness 归一化；虚线为流量上界，并非单独的 native-vLLM 校准延迟投影。

**加练：** [F1 的解码器](https://arxiv.org/pdf/2612.21497v1#page=2)如果每秒只输出等于 DRAM 物理带宽 B 的原始字节数，F9 的流量上界能兑现吗？

核对 [Table 7 p18](https://arxiv.org/pdf/2612.21497v1#page=18) 和 [§7.4 Eq.(2) p20](https://arxiv.org/pdf/2612.21497v1#page=20)：两层序列化 Ramulator 重放中 Llama3.1-8B、32K 的 parcel/native 字节比 r=0.724。若原始字节数为 D₀，重建速率 Q（native bytes/s），则 T ≥ max(rD₀/B, D₀/Q)，要达到流量上界须 Q ≥ B/r ≈ 1.38B。Q=B 时重建本身即占原始传输时长。该值是单个表格配置的供给要求，不是所有 batch 点的值、实测解码速率或硬件验证；还须考虑计算吞吐、重叠、元数据与启动开销。

**数据 → 画法：** 同轴分面标清“projected”“measured”，不给缺测点插值；带宽上界、模型校准和实测分别注明。 对读 [机制图](design-specialized-continued.md#case-page-parcels)。

</details>

<a id="hyperrpcbench-f5"></a>
## 原图卡：HyperRPCBench F5：目标SoC压缩运行时间分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各program与fleet聚合的压缩runtime箱线图，ns×1e3](../experimental/assets/arxiv-2026-rpc-accel-sched-F5.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F5.png)

**F5，物理 p5，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f5) · [原文](https://arxiv.org/pdf/2612.20499v1#page=5)。

**先看图：** 纵轴的1e3代表什么？Fleet是否等于十个箱线中位数平均？

<details><summary>核对答案与选图建议</summary>

§III-B 用Chipyard SoC的CDPU Snappy硬件目标，在FireSim中运行；纵轴ns且×10³，即微秒量级，程序P5长尾大，fleet为聚合payload。文中未明确箱须分位规则。不是实物芯片测量或十个程序均值/中位数的简单算术平均。

**数据 → 画法：** 同一平台上分组箱线显示偏态与长尾，标单位倍率、聚合样本定义及模拟对象。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="hyperrpcbench-f6"></a>
## 原图卡：HyperRPCBench F6：x86压缩运行时间分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Intel Xeon Skylake 8175M EC2各program与fleet压缩箱线图，ns×1e5](../experimental/assets/arxiv-2026-rpc-accel-sched-F6.png)](../experimental/assets/arxiv-2026-rpc-accel-sched-F6.png)

**F6，物理 p5，arXiv:2612.20499v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rpc-accel-sched.md#hyperrpcbench-f6) · [原文](https://arxiv.org/pdf/2612.20499v1#page=5)。

**先看图：** 和 F5 纵轴刻度是不是相同？

<details><summary>核对答案与选图建议</summary>

§III-B：x86 AWS EC2 VM无硬件加速器，Snappy在CPU运行；纵轴为ns×10⁵，与F5的10³倍率差100。两图P5均存在明显长尾；箱线聚合不提供一一配对的加速比或同一物理测试台。

**数据 → 画法：** 跨平台并列分布图若刻度不同，将倍率显著标注；不能按视觉柱高推跨平台speedup。 对读 [机制图](design-simulators.md#case-hyperrpcbench)。

</details>

<a id="archeval-f2"></a>
## 原图卡：ArchEval F2：任务代码规模与人时估计

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![多基准任务代码行数的对数点图，人工工时估计和工具辅助实测工时范围](../experimental/assets/arxiv-2026-archeval-F2.png)](../experimental/assets/arxiv-2026-archeval-F2.png)

**F2，物理 p3，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f2) · [原文](https://arxiv.org/pdf/2612.21142v1#page=3)。

**先看图：** 174–401h和3–13h是同一任务的配对计时吗？

<details><summary>核对答案与选图建议</summary>

§2：灰段手工构建用两种估计法（写作/审查价格及已发表基准构建工作量比例），范围为低高估计、数字是中心值；蓝色来自实际任务作者时间。点图的代码基准计数范围不完全相同，SWE-bench等只部分相同规则。对数轴不可从像素长度线性相减；不是随机对照耗时或每任务精确倍率。

**数据 → 画法：** 估计与实测用不同标记，并列分面展示规模与成本；明确统计方法、轴尺度及不同计数覆盖。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f7"></a>
## 原图卡：ArchEval F7：费用和成绩的Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![6面板比较每run小时、token、USD与pairwise win rate/Beat-Improved](../experimental/assets/arxiv-2026-archeval-F7.png)](../experimental/assets/arxiv-2026-archeval-F7.png)

**F7，物理 p8，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f7) · [原文](https://arxiv.org/pdf/2612.21142v1#page=8)。

**先看图：** 成本最低的agent一定在所有前沿上吗？

<details><summary>核对答案与选图建议</summary>

§6.1 和Table5：每点一个agent，虚线连接未被同时更便宜且更优的点；pairwise win rate按同任务配对、每任务等权，<1%差视为tie计半胜；Beat-Improved限12个任务且无此tie margin。美元成本取论文规定价格，部分模型用第三方list price，且运行时间/工具版本不一致；不是现在的套餐消费报价。

**数据 → 画法：** 不同成本单位分面共用成绩轴，前沿定义写清，注明价格基准时间、任务分母和是否比较相同agent集合。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f8"></a>
## 原图卡：ArchEval F8：任务规模与成绩相关性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![任务说明词数和代码行数对baseline beaten的散点、最小二乘拟合与95%带](../experimental/assets/arxiv-2026-archeval-F8.png)](../experimental/assets/arxiv-2026-archeval-F8.png)

**F8，物理 p8，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f8) · [原文](https://arxiv.org/pdf/2612.21142v1#page=8)。

**先看图：** 拟合带是否意味着增大代码量一定导致失败？

<details><summary>核对答案与选图建议</summary>

12个有improved baseline的任务，每点一个任务；每run击败改进计2、仅已发表计1、其他0，无published的Joint BP/BTB/LLC只0或2。代码行包括grader与baselines；论文Spearman −0.65/−0.69，区间−0.91至−0.08、−0.93至−0.19。拟合95%带不是个别任务预测、也非因果或模型普遍规律。

**数据 → 画法：** 散点以真实任务为单位，log横轴与回归带区分秩相关统计；说明特殊打分分支。 对读 [机制图](design-simulators.md#case-archeval)。

</details>

<a id="archeval-f9"></a>
## 原图卡：ArchEval F9：检查发现问题的去向流图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![152个问题划分infrastructure/architecture后关闭与保留的Sankey计数](../experimental/assets/arxiv-2026-archeval-F9.png)](../experimental/assets/arxiv-2026-archeval-F9.png)

**F9，物理 p8，arXiv:2612.21142v1 (2026-12-13), 14 physical pages，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-archeval.md#archeval-f9) · [原文](https://arxiv.org/pdf/2612.21142v1#page=8)。

**先看图：** 152条带代表152个任务或152次agent运行吗？

<details><summary>核对答案与选图建议</summary>

§6.2 across drafts：152个漏洞分类为110 infrastructure和42 architecture；114在任何agent使用之前关闭、17试运行后关闭、21最终仍开放，其中4在评估中有使用记录、17未找到使用。这里计漏洞而非run；正文9/270 runs命中4项，不能将9与4相加，未找到不证明绝无使用。

**数据 → 画法：** 对离散对象去向用Sankey并写每层计数，明确最后分流是上层子集而不是新的样本。 对读 [机制图](design-simulators.md#case-archeval)。

</details>
