# 推理服务与质量—成本取舍（第三册）

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [第一册](experimental-inference-serving.md) · [第二册](experimental-inference-serving-continued.md)

<a id="copack-f2"></a>
## 原图卡：CoPack F2：严格5GiB限制下沙箱密度与内核RAM

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![沙箱数、不同swap策略、内存压力和kernel元数据对照](../experimental/assets/arxiv-2026-copack-agents-F2.png)](../experimental/assets/arxiv-2026-copack-agents-F2.png)

**F2，物理 p6，arXiv 2612.35695v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-copack-agents.md#copack-f2) · [原文](https://arxiv.org/pdf/2612.35695v1#page=6)。

**先看图：** 1024个标称512GiB的microVM成功，是否代表512GiB同时驻留在RAM？失败容量如何从图读出？

<details><summary>核对答案与选图建议</summary>

§5.1：固定5.0GiB cgroup v2，上限与实际驻留不是一回事。8GiB与32GiB NVMe swap分别在320/904个成功后321/905发生OOM；CoPack 1024/1024成功，不意味着512GiB同时活跃驻留。内核元数据传统策略达2.81GiB；CoPack期末约0.25GiB、峰值约0.31GiB。抽查恢复100/100不是每个VM所有页完整验证。

**数据 → 画法：** 密度上限图必须同时标内存预算、成功数与首次失败点，配内核元数据占用分解；避免把累计虚拟容量当物理驻留。 对读 [机制图](design-systems-continued-2.md#case-copack-agents)。

</details>

<a id="copack-f3"></a>
## 原图卡：CoPack F3：KV驱逐策略分母与NVMe重载代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![多种KV驱逐及优先级策略的性能对照，CPU staging buffer大小与重载/冷prefill比](../experimental/assets/arxiv-2026-copack-agents-F3.png)](../experimental/assets/arxiv-2026-copack-agents-F3.png)

**F3，物理 p7，arXiv 2612.35695v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-copack-agents.md#copack-f3) · [原文](https://arxiv.org/pdf/2612.35695v1#page=7)。

**先看图：** 左侧相对百分比与正文的5.9%、17.1%使用相同分母吗？右侧低于1×是否代表重载更快？

<details><summary>核对答案与选图建议</summary>

§5.2：图中81/24/72%等相对项以LRU+FCFS为基准；413 vs439s、6.95 vs8.39s、145 vs159G以ARC+Pri作对照，分母不同。记录的T4使用了未来tool sleep时长提示（作者称后续移除），cache_salt=None表示共享prefix；无LRU+Pri对照。右侧比值以冷prefill作参照，2GiB buffer时16/24k为0.79/0.87×，6GiB时2.39–2.85×；按作者的速度比定义低于1表示重载较慢。1.25× staging guard是该配置下的设计条件，不是所有模型的普遍结论。

**数据 → 画法：** 多策略对照统一基准并明确策略组合；另画相对速度与buffer扫描，画1×参照线，避免混淆百分比降低和倍数速度。 对读 [机制图](design-systems-continued-2.md#case-copack-agents)。

</details>

<a id="copack-f4"></a>
## 原图卡：CoPack F4：多轮共置吞吐、完成时间和TTFT尾部的取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![并发/多轮配置的成功数、吞吐、makespan与P95 TTFT](../experimental/assets/arxiv-2026-copack-agents-F4.png)](../experimental/assets/arxiv-2026-copack-agents-F4.png)

**F4，物理 p8，arXiv 2612.35695v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-copack-agents.md#copack-f4) · [原文](https://arxiv.org/pdf/2612.35695v1#page=8)。

**先看图：** 吞吐提高是否意味着尾延迟也下降？OOM是否应该当作零延迟或零吞吐？

<details><summary>核对答案与选图建议</summary>

§5.3：3.0GiB sandbox cap，2-turn未调度配置安全至16，并发24时3个OOM；zero-swap配置128成功，192出现4 OOM。4-turn并发128组合decode吞吐49.3→69.2 tok/s，makespan316.1→225.1s，但TTFT p95由11.9→117.1s。不同配置与指标不能互相替代，失败样本需独立标注，不填零。

**数据 → 画法：** 服务系统同时画容量/成功率、吞吐及尾延迟，以同配置对照突出冲突；大幅延迟退化保留原始单位。 对读 [机制图](design-systems-continued-2.md#case-copack-agents)。

</details>

<a id="copack-f5"></a>
## 原图卡：CoPack F5：随机混合agent负载下容量与KV命中反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![N=48/96两个负载规模的makespan、解码吞吐、命中率，冷暖turn对照](../experimental/assets/arxiv-2026-copack-agents-F5.png)](../experimental/assets/arxiv-2026-copack-agents-F5.png)

**F5，物理 p9，arXiv 2612.35695v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-copack-agents.md#copack-f5) · [原文](https://arxiv.org/pdf/2612.35695v1#page=9)。

**先看图：** N=48的70.1%与56.5%差异应写成百分点还是百分比？N=96还能照搬同一收益吗？

<details><summary>核对答案与选图建议</summary>

§5.4：N48共216 turns，组合策略相对LRU+FCFS makespan−13.2%、decode throughput+21.4%，KV hit56.5%→70.1%（+13.6个百分点）；冷Complex Turn0 67.1 vs33.1s，warm 9.19 vs11.5s。N96共425 turns，KV hit28.7 vs25.8%，96/96成功但makespan +1.4%；作者解释vLLM固定3GiB CPU缓冲而live KV约15GiB，引出未来弹性共享，并非本实现已支持。未独立消融各组件，不能归因单一策略。

**数据 → 画法：** 按负载规模分面保留百分点、绝对单位和成功数，用更高负载反例说明有效区间；冷暖阶段与总体均值分别展示。 对读 [机制图](design-systems-continued-2.md#case-copack-agents)。

</details>

<a id="symbiosys-f9"></a>
## 原图卡：SymbioSys F9：多负载质量、平均与尾部JCT及截尾下界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Light/Medium/Heavy三组，质量、mean JCT、p95 JCT，置信区间、延迟下界大于等于标注](../experimental/assets/arxiv-2026-symbiosys-F9.png)](../experimental/assets/arxiv-2026-symbiosys-F9.png)

**F9，物理 p9，arXiv 2612.32668v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-symbiosys.md#symbiosys-f9) · [原文](https://arxiv.org/pdf/2612.32668v1#page=9)。

**先看图：** 900s截止后仍未完成的请求是否从数据中排除？不同负载的质量变化可以直接归因于负载吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F9：300/600/900请求对应三个负载且任务集不同；三次运行平均，误差条为95%置信区间。900s未完成请求按质量0处理，延迟以≥标出下界，而非实际完成时间。SymbioSys在三组为62/66/64%质量、23/34/57s mean JCT、76/128/212s p95；同组对照才有效。不能把固定不同任务集合的质量变化视作负载唯一影响，也不能以被截尾的≥数值计算精确百分比改善。附录H提供逐项数值；本文未复现。

**数据 → 画法：** 多负载系统数据可用行对齐的质量、均值、p95组合图，明确单位、方向、样本集及超时编码，不要把下界画成完整实测点。

</details>

<a id="symbiosys-f10"></a>
## 原图卡：SymbioSys F10：暂态模型拥塞期间适配决策类型分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一请求trace的两条方法，每15s窗口决策类型堆叠、90至210s大模型忙碌阴影](../experimental/assets/arxiv-2026-symbiosys-F10.png)](../experimental/assets/arxiv-2026-symbiosys-F10.png)

**F10，物理 p9，arXiv 2612.32668v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-symbiosys.md#symbiosys-f10) · [原文](https://arxiv.org/pdf/2612.32668v1#page=9)。

**先看图：** 阴影表示什么？顶部更多适配类别是否意味着每一秒都产生更高吞吐？

<details><summary>核对答案与选图建议</summary>

§4.2/F10：相同请求trace，首条到达后90–210s人为使大模型池忙碌，共120s；每15s柱统计适配决策的数量和类型，非请求完成数、token量或延迟。AFlow+HW-Router只能重定向模型调用，SymbioSys还能调整提示、努力、验证和工作流；图无精确数值纵轴刻度，不能读取每柱确切条数，亦不能单从堆叠类别证明性能改善。结合F9同负载质量/JCT、表3模型调用份额与slowdown；表3是另一统计，不能当F10同窗口数据。

**数据 → 画法：** 受控扰动时间线用共享时间轴与阴影标注干预区间；类型堆叠明确每窗口单位，另给任务性能和对照以评价适配是否有效。

</details>
