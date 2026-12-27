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
