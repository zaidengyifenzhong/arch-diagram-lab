# 推理服务与质量—成本取舍（续）

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [第一册](experimental-inference-serving.md)

<a id="loopxpu-f3"></a>
## 原图卡：Loop.xpu F3：工作负载依赖的草稿收益与批量NPU代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)两固定草稿策略相对baseline吞吐变化正负bar；(b)两芯片batch step latency](../experimental/assets/arxiv-2026-loop-xpu-F3.png)](../experimental/assets/arxiv-2026-loop-xpu-F3.png)

**F3，物理 p4，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f3) · [原文](https://arxiv.org/pdf/2612.32117v1#page=4)。

**先看图：** 4→5和5→6的代价一样吗？平均正收益可以证明固定复制或分支策略总好？

<details><summary>核对答案与选图建议</summary>

§3.1：(a)Snapdragon 8 Elite Gen5，在cross-loop SSD baseline上CopyLoop对fib code +16.0%、counting +5.8%，创意和说明文−2.7/−12.1%；dual branching创意+8.9%，其余−1.9/−10.2/−6.6%。相对同任务吞吐百分比，不是acceptance率。(b)Ouro-2.6B在8 Elite和8 Elite Gen5，step latency随batch增大变化，4→5转换HVX→HMX的增量+4.6/+5.9ms，之后趋平。不是每token生成时延，且profile用于估计、仍依赖活跃loop和KV。

**数据 → 画法：** 正负条展示策略反例，再用绝对latency扫描解释同一增量batch不同成本；标设备、模型、横轴转折及不同分母。 对读 [机制图](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f5"></a>
## 原图卡：Loop.xpu F5：KV 压力、逐loop召回影响与异构竞争

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)prompt vs mean step latency，(b)两个任务draft acceptance表，(c)延迟下降两口径，(d)GPU调度不同NPU decode time](../experimental/assets/arxiv-2026-loop-xpu-F5.png)](../experimental/assets/arxiv-2026-loop-xpu-F5.png)

**F5，物理 p5，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f5) · [原文](https://arxiv.org/pdf/2612.32117v1#page=5)。

**先看图：** (c)每步延迟降20.2%时，总decode时间也必然降20.2%？(d)GPU周期调度能否证明永远无竞争？

<details><summary>核对答案与选图建议</summary>

§3.3：(a)Ouro-2.6B prompt116→1501，mean step80.8→136.6ms，非固定token数整段latency。(b)Ouro-1.4B固定block预算每次只筛一个intermediate loop，MultiFieldQA full KV87.2%，loop1/2/3=86.2/89.4/88.3%；Qasper83.6%对82.2/87.3/75.6%，非任务F1分数。(c)retrieval task fixed early-window相对full KV，1.4/1.8/2.6B每步降20.2/17.4/18.7%，总decode降13.7/3.2/10.9%；reject增加steps抵消部分收益。(d)8 Elite，idle6.69s、60ms周期6.64s、持续reordering8.40s，仅对应测试间隔和任务，不能断言GPU永不竞争。

**数据 → 画法：** 组合实验分开步长、接受率、总时间与设备竞争；每分面标测试条件与绝对/相对分母，不把每步缩短当同等端到端改善。 对读 [机制图](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f11"></a>
## 原图卡：Loop.xpu F11：两款SoC上的归一化解码TPOT

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2设备×3模型×4任务七方法bar，各组OpenCL GPU=1](../experimental/assets/arxiv-2026-loop-xpu-F11.png)](../experimental/assets/arxiv-2026-loop-xpu-F11.png)

**F11，物理 p11，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f11) · [原文](https://arxiv.org/pdf/2612.32117v1#page=11)。

**先看图：** 所有红柱是否都是同一lossless模式？从上下两排能直接判断两芯片谁绝对更快？

<details><summary>核对答案与选图建议</summary>

§6.1/6.2：每设备、模型、任务独立归一到同组OpenCL GPU TPOT=1，越低越好，不能比较两芯片absolute速度。GSM8K/MBPP/CNN-DailyMail用Full（全上下文）；LongBench用Sparse（早loop近似）。Full前三任务跨模型平台geomean相对Serial-NPU 2.03×，相对 LOON 1.57×；Sparse LongBench相对LOON 1.57×，不是同quality条件。Full仅在受测输入greedy输出与Serial-NPU核验一致；Sparse另看F1 score。baseline同权重量化，LoopTransX/LOON是作者在Hexagon backend重实现。

**数据 → 画法：** 多设备与多模型分面统一各自baseline标识，标模式差异和归一化分母；跨设备真实速度另报原始ms/token或tokens/s，不能直接比柱高。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f12"></a>
## 原图卡：Loop.xpu F12：TTFT与端到端延迟双指标比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左右CNN/DailyMail与LongBench，上TTFT下E2E；同组LOON=1，红字speedup](../experimental/assets/arxiv-2026-loop-xpu-F12.png)](../experimental/assets/arxiv-2026-loop-xpu-F12.png)

**F12，物理 p11，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f12) · [原文](https://arxiv.org/pdf/2612.32117v1#page=11)。

**先看图：** 红字2.14×是E2E还是TTFT？为何个别baseline的TTFT更短但E2E更长？

<details><summary>核对答案与选图建议</summary>

§6.2：Snapdragon 8 Elite Gen5；各模型任务指标分别归一到LOON。CNN/DailyMail Full的TTFT 1.54–1.73×、E2E 1.49–1.87×；LongBench Sparse的TTFT1.93–2.14×、E2E1.60–2.02×；红字是LOON延迟/本方法延迟，与bar的归一化互为倒数，两个分母分别是TTFT和全请求时间，不能作减法得到decode。Serial-NPU/SelfSpec-NPU有时TTFT更低但后续decode更慢；LongBench模式近似，F1质量另核验。

**数据 → 画法：** 将prefill与全请求latency同任务同baseline分面展示；红字标speedup的参照，不把独立归一化相加减。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f13"></a>
## 原图卡：Loop.xpu F13：NPU步时、每步提交token数和实测TPOT

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三组横条，LOON/Full/Sparse，ms/step、tokens/step、ms/token](../experimental/assets/arxiv-2026-loop-xpu-F13.png)](../experimental/assets/arxiv-2026-loop-xpu-F13.png)

**F13，物理 p12，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f13) · [原文](https://arxiv.org/pdf/2612.32117v1#page=12)。

**先看图：** Sparse NPU step从74.2ms降到52.5ms，TPOT为何只降1.4%？能直接计算74.2/0.94=84.4吗？

<details><summary>核对答案与选图建议</summary>

§6.3：8 Elite Gen5选定LongBench样本；OrbitLM Full NPU74.2ms/step、commit0.94 tok/step、TPOT84.4ms/tok，Sparse52.5/0.66/83.2；每步更快但提交率更低，端口径不成比例。74.2/0.94≈78.9只用NPU执行时间除提交率，不包含其他runtime耗时，非实测84.4；中间各项统计与实际执行路径不同。Full较LOON NPU步时减少26.3–40.8%，commit少2.1–14.2%，仍实测TPOT低15.2–40.1%。Sparse不保证lossless。

**数据 → 画法：** 机制收益拆成单步成本、有效成果/步与最终单位成果耗时；三组各标单位、保持同任务与方法排序，勿以简化除法替代实测。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f14"></a>
## 原图卡：Loop.xpu F14：运行时buffer容量与组成的绝对堆叠图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LOON和Ours三模型绝对MiB，KV/HTP compute/other堆叠带总值](../experimental/assets/arxiv-2026-loop-xpu-F14.png)](../experimental/assets/arxiv-2026-loop-xpu-F14.png)

**F14，物理 p12，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f14) · [原文](https://arxiv.org/pdf/2612.32117v1#page=12)。

**先看图：** 为何Ouro-2.6B总节省同为531.9MiB但相对百分比更小？Ours是否包含两模式的合计？

<details><summary>核对答案与选图建议</summary>

§6.3：8 Elite Gen5选定LongBench，Full和Sparse三类allocation相同故共享一根Ours bar，并非相加。三组总量2090.1→1558.2、2978.2→1758.9、3518.1→2986.2MiB，减531.9/1219.3/531.9MiB，相对各自LOON15.1–40.9%。共享workspace与chunk prefill使HTP workspace下降78.8–80.9%，OrbitLM1458.0→308.8MiB；优化后KV占已报告runtime buffer81.2–95.6%。不是设备总内存或完整常驻模型大小。

**数据 → 画法：** 绝对堆叠同时标总量与组成；相同绝对差可能因baseline不同而有不同百分比；注明统计范围和两配置共享同一柱的原因。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>
