# 推理服务与质量—成本取舍（续）

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [第一册](experimental-inference-serving.md) · [第三册](experimental-inference-serving-continued-2.md)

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

<a id="loopxpu-f15"></a>
## 原图卡：Loop.xpu F15：三种branch接纳策略的控制消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型无效分支数量与OrbitLM单独吞吐，A3/A4/A5](../experimental/assets/arxiv-2026-loop-xpu-F15.png)](../experimental/assets/arxiv-2026-loop-xpu-F15.png)

**F15，物理 p12，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f15) · [原文](https://arxiv.org/pdf/2612.32117v1#page=12)。

**先看图：** 分支数减少是否自动说明每个模型都得到12.5%加速？A3无分支为何没画在左侧？

<details><summary>核对答案与选图建议</summary>

§6.4：8 Elite Gen5每模型五LongBench任务、context capacity3584，固定graph和KV组织；A3不分支，A4总分支，A5latency-guided。左图A4→A5无效branch计数86→37、99→54、58→13，减少45.5–77.6%；A3无分支不产生该事件，图未给A3计数。右图仅OrbitLM-1.8B-Thinking，A3 11.75、A4 11.10、A5 12.49 tok/s；相对A4 +12.5%，相对A3 +6.3%，不外推其他模型或分支接受概率。

**数据 → 画法：** 消融带无机制baseline与朴素机制baseline；中间事件用明确计数分母，右图只标实际测量的模型与不同参照。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f16"></a>
## 原图卡：Loop.xpu F16：shape-aware graph管理的递进消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分面：A0/A1 decode、A0/A1/A2 TTFT、A2/A3 reallocations/request，三模型绝对值](../experimental/assets/arxiv-2026-loop-xpu-F16.png)](../experimental/assets/arxiv-2026-loop-xpu-F16.png)

**F16，物理 p13，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f16) · [原文](https://arxiv.org/pdf/2612.32117v1#page=13)。

**先看图：** A3是否每个指标都有一根bar？A1加KV banks一定使TTFT下降？

<details><summary>核对答案与选图建议</summary>

§6.4.2：A0 LOON，A1 per-loop banks与selective readout，A2再加bank-local prefill，A3再加12-slot graph pool。A1比A0 decode throughput +14.6–52.6%但因global view扫描masked earlier banks，TTFT +9.5–23.0%；Ouro-2.6B 11.30→13.90→5.99s，A2相对A1下降56.5–57.4%（跨模型），相对A0 47.0–53.3%。A3相比A2重分配次数/req 56.3–64.8%下降（135.2→47.6、50→19.8、88.4→38.6）且文称throughput +3.6–5.9%；共享buffer故测得ION不增。每分面选不同相邻config，不是缺省bar=0，也不能以A1、A2、A3逐图累计推精确总收益。

**数据 → 画法：** 递进消融为每项设计选择最有关联的响应指标，同时保留不利副作用；各子图标有数据的具体阶段而非暗示每项指标全测。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f17"></a>
## 原图卡：Loop.xpu F17：prefill chunk大小的工作区与TTFT折中

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Unchunked、256、512、1024，HTP workspace MiB及TTFT秒，512强调](../experimental/assets/arxiv-2026-loop-xpu-F17.png)](../experimental/assets/arxiv-2026-loop-xpu-F17.png)

**F17，物理 p13，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f17) · [原文](https://arxiv.org/pdf/2612.32117v1#page=13)。

**先看图：** chunk越小是否又快又省？默认512是否两项都最小？

<details><summary>核对答案与选图建议</summary>

§6.5：8 Elite Gen5、Ouro-2.6B LongBench、context capacity3584。未chunked 402.9MiB/4.94s，256降至54.1MiB（−86.6%）但TTFT6.98s（+41.3%）；512 108.1MiB/4.58s、host buffer22.1MiB（原82.1）；1024 216.0MiB/4.35s，workspace近翻倍但仅快0.23s。512折中并非任一单目标最优；HTP workspace不是全部运行时内存。

**数据 → 画法：** 共同参数横向对齐资源与时延绝对值，标推荐点和边际代价；勿将配色高亮当统计显著性或唯一最优。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="loopxpu-f18"></a>
## 原图卡：Loop.xpu F18：保留中段KV块数与稀疏loop选择扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上排K=2/4/8/12/16、middle-pruned%、draft rejection counts；底排K=8不同loop位置吞吐](../experimental/assets/arxiv-2026-loop-xpu-F18.png)](../experimental/assets/arxiv-2026-loop-xpu-F18.png)

**F18，物理 p13，arXiv 2612.32117v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-loop-xpu.md#loopxpu-f18) · [原文](https://arxiv.org/pdf/2612.32117v1#page=13)。

**先看图：** (a)81%是否是全部KV删除率？(b)比dense12更少reject能否证明输出质量不损失？

<details><summary>核对答案与选图建议</summary>

§6.5：Ouro-1.4B在loop1–2扫保留middle块预算K。K2/4/8剪61.2–81.0%仅middle区（另保sink/recent），bitmap mask而非删除KV；reject24–31比dense12高，生成96tokens需156–175 steps vs115。K12/16 reject10/6、steps109–117，throughput14.74–14.84 vs dense11.60 tok/s。底图固定K8改变loop位置，1–2→2–3保 drafting及final验证全context，reject24→14、steps156→97、吞吐11.86→14.76（非改变K）；dense baseline 11.60。Sparse可能改变hidden states，reject更少不等质量更高、非严格greedy等价；任务F1另见§6.4.3。

**数据 → 画法：** 将预算大小与机制放置拆成独立扫描，标dense参照、百分比子集分母和固定变量；拒绝数与任务质量需独立衡量。 对读 [架构机制](design-systems-continued.md#case-loop-xpu)。

</details>

<a id="edgeloopspec-f1"></a>
## 原图卡：EdgeLoopSpec F1：DRAM访问量/容量与任务准确率—能耗

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上两组GB绝对堆叠按context；下不同模型各方法准确率对J/accepted token对数散点](../experimental/assets/arxiv-2026-edge-loop-spec-F1.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F1.png)

**F1，物理 p1，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f1) · [原文](https://arxiv.org/pdf/2612.34918v1#page=1)。

**先看图：** 访问量和required storage是否同一种GB？2.6×、3.1×与下方2–3.5×能否连乘？

<details><summary>核对答案与选图建议</summary>

§III/§V-B/G：上图Ouro-1.4B，32K shared KV使pipelined DRAM访问/accepted token相对per-LI LoopSpec减少2.6×，required storage约3.1×降低；前者按接受token累积传输，后者为驻留权重/KV容量，不能互换。下图对LoopCache比较全部四项技术的能效/mean accuracy，三Ouro在32K、Huginn在4K，energy J/accepted token含整板idle；Huginn因最大context4K且32 LI，非同context横比。对LoopCache energy低2.0–3.5×，mean accuracy相对原BF16变化−0.1至−1.3个百分点（表IV），不是所有任务无损；y轴断轴、x轴log。各倍数分母和配置不同不连乘。

**数据 → 画法：** 同一单位若含不同物理口径应分面；能效—质量散点标每个点模型/context、baseline和取舍方向，避免把跨模型、不同阶段倍数相乘。 对读 [机制图](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f6"></a>
## 原图卡：EdgeLoopSpec F6：Roofline与DRAM流量—整板每步能耗关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左对数roofline五解码方法不同context、右每step GB到J散点线](../experimental/assets/arxiv-2026-edge-loop-spec-F6.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F6.png)

**F6，物理 p6，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f6) · [原文](https://arxiv.org/pdf/2612.34918v1#page=6)。

**先看图：** 所有点memory-bound是否证明任意decode、batch、设备都线性？右图J是每token吗？

<details><summary>核对答案与选图建议</summary>

§IV-C：Ouro-1.4B 1K–32K context、batch1 Jetson Thor；peak compute113TFLOP/s、DRAM273 GB/s，测得解码step处于memory-bound，81–88%峰值带宽。右图每decode step的DRAM访问GB和能量J呈近线性；实测功率整板含idle，不能解释成单DRAM器件能耗，也不是J/accepted token（还需接受率a）。在本批量、推理模式与context支持Eq(1)的分析前提，非普遍性能定律。

**数据 → 画法：** 把roofline的资源瓶颈与同一step的能量观察配对；标峰值、实测区间、单位及数据来源，避免拿per-step结果替代per-accepted-token。 对读 [机制图](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f7"></a>
## 原图卡：EdgeLoopSpec F7：BF16共享KV的能效、流量和接受率解释

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左能量/accepted token随context；中4K/32K访问GB堆叠及a、tokens/s；右容量曲线](../experimental/assets/arxiv-2026-edge-loop-spec-F7.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F7.png)

**F7，物理 p7，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f7) · [原文](https://arxiv.org/pdf/2612.34918v1#page=7)。

**先看图：** 为什么32K的shared KV与per-LI LoopSpec a同为0.59，却有截然不同的速度？中间16.2 GB是否是驻留KV容量？

<details><summary>核对答案与选图建议</summary>

§V-B：Ouro-1.4B BF16，只启用共享KV技术➊。32K LoopSpec per-LI读41.3GB/accepted token、a=.59、5.8 tok/s，共享16.2GB、a=.59、14.6 tok/s；每步平均读取cache个数3.3→1.04，访存/accepted token降2.6×，J/token降约2.5×。4K a .64→.71，5.0 vs8.4GB/token。DtV单step仅1个LI，无类似cache traffic降幅。右容量图比较per-LI与shared（另含权重），不是单step流量；左板级能耗还含idle。

**数据 → 画法：** 把同一系统上下文扫描与选定条件的指标分解对齐；标accepted token、decode step、容量三类分母，解释性能相近的接受率不意味着同样吞吐。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f8"></a>
## 原图卡：EdgeLoopSpec F8：循环与非循环模型的长上下文板级能耗

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1K到32K，Ouro-1.4B LoopSpec、Qwen3-4B AR、四技术组合J/accepted token](../experimental/assets/arxiv-2026-edge-loop-spec-F8.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F8.png)

**F8，物理 p7，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f8) · [原文](https://arxiv.org/pdf/2612.34918v1#page=7)。

**先看图：** 绿线2K→8K降低，是否证明更长上下文总更省能耗？可否将两个不同模型当同质量同输入严格消融？

<details><summary>核对答案与选图建议</summary>

§V-F：三条均6.5-bit quantization，Ouro共享KV+其他三技术使相对相似准确率的Qwen3-4B AR优势从约2K扩到32K。LongBench prompts随context变化；作者将绿线2K→8K降低归因更多copies与early-exit机会，非N单变量受控证明。虽每step能耗增长，每accepted token还依赖a；不同模型、不同解码方法，不能当纯模型结构因果或逐任务质量等价。

**数据 → 画法：** 上下文扫描标能耗分母、模型和精度，说明不同prompt长度改变可预测性；不把跨模型比较写成同模型消融。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f9"></a>
## 原图卡：EdgeLoopSpec F9：早退与逐LI位宽的质量—每步能耗Pareto图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种marker位宽/早退、mean accuracy阈值、Pareto front与10.5%箭头](../experimental/assets/arxiv-2026-edge-loop-spec-F9.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F9.png)

**F9，物理 p7，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f9) · [原文](https://arxiv.org/pdf/2612.34918v1#page=7)。

**先看图：** 最低J/step就是推荐配置吗？accuracy limit是95%置信区间？

<details><summary>核对答案与选图建议</summary>

§V-C：32K Ouro-1.4B shared-KV，不同KV位宽设置各自QAT；横轴J/decode step，纵轴五项推理与编码任务mean accuracy，水平虚线为相对原BF16均值下降≤1.5个百分点的作者阈值，非CI。KV4-4-4-6与early exit阈值0.9满足界限，较6-6-6-6每步省10.5%；3-3-3-6无早退节能不足，最低能量3-3-3-3不满足准确率。4-4-4-4虽不读低位但在Pareto front下。早退改变输出，均值界限不是逐任务保证。

**数据 → 画法：** 约束优化画可接受区域、配置编码和Pareto front；指明横轴per-step不是per-token、阈值和候选训练差异，不把最低能量直接称最优。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f10"></a>
## 原图卡：EdgeLoopSpec F10：相同page预算下的每步KV流量与准确率标记

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HiKV channels、Quest pages；三cache/selection组合GB/step，虚线no-selection和下降箭头](../experimental/assets/arxiv-2026-edge-loop-spec-F10.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F10.png)

**F10，物理 p8，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f10) · [原文](https://arxiv.org/pdf/2612.34918v1#page=8)。

**先看图：** Quest55%选页意味着总流量必然下降45%吗？HiKV共享选择流量最低是否可取？

<details><summary>核对答案与选图建议</summary>

§V-D/Table III：32K、6.5-bit Ouro-1.4B，F10为每pipelined step KV DRAM accesses；per-LI no selection10.5GB、shared no selection2.7GB；Quest55% shared-cache per-LI selection 2.1→shared selection1.8GB（−15%相对蓝bar），并非总weights+KV traffic−45%。Quest55%共选满足mean accuracy阈值，50%不满足；HiKV共channels即使更少读量也accuracy崩坏。作者以previous step的R queries估计求和，KV整页保token，非eviction；比例分母为pages或channels，读GB受重叠/敏感位置影响。

**数据 → 画法：** 同预算法并列每query选与统一选择的总实际读量，标no-selection绝对基线及质量约束；不把元素比例当总I/O比例。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f11"></a>
## 原图卡：EdgeLoopSpec F11：投机集合单项收益与联合边际收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)32K各drafting set独立正负节能、(b)在已选择两组上再添加的边际变化、(c)4K/32K实测能耗及a](../experimental/assets/arxiv-2026-edge-loop-spec-F11.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F11.png)

**F11，物理 p9，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f11) · [原文](https://arxiv.org/pdf/2612.34918v1#page=9)。

**先看图：** (a)独立为正的集合加入后为何(a)和(b)符号可能相反？+all sets接受率最高是否最低能耗？

<details><summary>核对答案与选图建议</summary>

§V-E：shared KV削减intermediate refill DRAM导致每避免一步节能变小，extra draft计算能耗占比变大。静态offline基于记录draft选择LI-3 top1、LI-1 top2，(a)单集合与(b)在选定两组之上添加的条件不同；例如LI-1 top4单独正收益但新增在shared下降3.7个百分点，因为避免同一restart可重合。右LongBench绝对板级J/accepted token与a；shared baseline 1.15/2.82 J在4K/32K，选定+copies降到.92/2.49（20.1%/11.7%），all 1.81/4.24且a更大。DtV+copies为另一baseline。不能把各set独立节能相加或把accepts/step当能效。

**数据 → 画法：** 特征选择消融同时显示独立收益、条件边际和最终组合实测，允许负收益并保留a等机制指标；明确每个百分比的参照。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="edgeloopspec-f12"></a>
## 原图卡：EdgeLoopSpec F12：四项技术递进叠加的能耗与吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4K/32K两分面，横条mJ/accepted token、右侧tokens/s同配置；LoopSpec/LoopCache及累积四技术](../experimental/assets/arxiv-2026-edge-loop-spec-F12.png)](../experimental/assets/arxiv-2026-edge-loop-spec-F12.png)

**F12，物理 p9，arXiv 2612.34918v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-edge-loop-spec.md#edgeloopspec-f12) · [原文](https://arxiv.org/pdf/2612.34918v1#page=9)。

**先看图：** 2.1×和1.8×的分母是LoopSpec还是LoopCache？每步改动是否独立、一项不受另一项影响？

<details><summary>核对答案与选图建议</summary>

§V-F：同LongBench prompts与6.5-bit、Jetson Thor batch1，LoopCache和LoopSpec per-LI baseline同原模型、kernels/prompts；➊用shared-KV微调模型，➋起用最终优化模型，后续累积，非独立单因素。32K LoopSpec7171 mJ/accepted token、LoopCache3997，➊2819→➋2544→➌2147→➍1942，吞吐12.5/22.6→42.4；4K LoopCache1532→873，吞吐49.5→82.9。2.1×、1.8×相对LoopCache，非整板功率减少同倍；能耗=功率/吞吐。最终Ouro-1.4B mean accuracy较原BF16−.8pp（表IV），不等严格lossless。

**数据 → 画法：** 递进消融显示每个阶段准确配置、独立baseline和同单位绝对量；标倍数的参照以及训练、精度或数据路径变化，避免归因独立。 对读 [架构机制](design-systems-continued.md#case-edge-loop-spec)。

</details>

<a id="starinfer-f2"></a>
## 原图卡：StarInfer F2：跨GPU代际资源趋势与机架传输带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a per-GPU H100相对提升、b随传输size H2D/D2H/GPU–GPU带宽与公开规格虚线](../experimental/assets/arxiv-2026-starinfer-F2.png)](../experimental/assets/arxiv-2026-starinfer-F2.png)

**F2，物理 p2，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f2) · [原文](https://arxiv.org/pdf/2612.35240v1#page=2)。

**先看图：** a的3000%是否是3000×？b虚线900/225是否是每个copy实际达到值？

<details><summary>核对答案与选图建议</summary>

§1/2.1：a各资源不同GPU类别相对H100提升百分比（不是绝对速率或同一实验），正文跨GPU带宽从H100+RDMA到GB300 NVL72约17×，未来产品曲线不是实测统一benchmark。b机架传输size扫描中host–GPU 225GB/s、GPU–GPU 900GB/s为公开每方向上限，实测大块GPU–GPU相对host约3.4×，不是任何size固定。容量、HBM带宽、compute与互连不同量纲分别归一，不能相加。

**数据 → 画法：** 规格演进用明确参考的百分比图，实际带宽随size另图并标规格上限；勿混淆理论与实测或跨代速度提升。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f3"></a>
## 原图卡：StarInfer F3：重算前缀与多种缓存恢复路径

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a不同prefix长度的绝对恢复时间对数；b比本地cache hit增加TTFT (%)](../experimental/assets/arxiv-2026-starinfer-F3.png)](../experimental/assets/arxiv-2026-starinfer-F3.png)

**F3，物理 p3，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f3) · [原文](https://arxiv.org/pdf/2612.35240v1#page=3)。

**先看图：** 128K前缀重算10s、peer copy 3.5ms是否就代表最终请求快约2857×？

<details><summary>核对答案与选图建议</summary>

§2.1：Kimi K3 vLLM于一GB300 tray，前缀128K重算约10s、其他GPU搬运3.5ms、host搬运17.7ms为恢复阶段；b为不同路径相对本地cache hit的TTFT增幅，不是a搬运时间的比值，TTFT还含未命中tail及其他调度计算。GPU同tray/跨tray/host区别保留，不能把阶段速度比作端到端。

**数据 → 画法：** 同时给绝对阶段时间和端到端相对代价，用不同纵轴和基准，解释两者之间非线性关系。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f4"></a>
## 原图卡：StarInfer F4：两副本NVLink发送利用率在两个时间尺度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a14s内10ms均值，tray发送及between trays；b单prefill 20ms、50µs采样](../experimental/assets/arxiv-2026-starinfer-F4.png)](../experimental/assets/arxiv-2026-starinfer-F4.png)

**F4，物理 p3，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f4) · [原文](https://arxiv.org/pdf/2612.35240v1#page=3)。

**先看图：** a曲线低值能否证明微秒尺度从不出现饱和？between trays近零是否全部是网络闲置？

<details><summary>核对答案与选图建议</summary>

§2.1及图注：两个GB300 trays各一Kimi K3 vLLM replica；纵轴NVLink TXutil，a以10ms windows平均观察14s，b是20ms prefill内50µs采样，瞬时有高尖峰，粗粒度会平滑；between trays曲线描述跨tray流，不是GPU局部通信率。不能从一条轨迹推出所有负载均有可用余量。

**数据 → 画法：** 并列粗、细采样间隔及观察窗口，展示利用率聚合造成的遮蔽，明确发送方向和拓扑边界。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f5"></a>
## 原图卡：StarInfer F5：Copy Engine与SM copy资源竞争

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a sender带宽每pair、b并发NCCL all-reduce p99 slowdown，横轴copy CTA limit](../experimental/assets/arxiv-2026-starinfer-F5.png)](../experimental/assets/arxiv-2026-starinfer-F5.png)

**F5，物理 p3，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f5) · [原文](https://arxiv.org/pdf/2612.35240v1#page=3)。

**先看图：** Copy engine水平线是否意味着带宽不受HBM与互连竞争？CTA数量可直接等同实测occupancy吗？

<details><summary>核对答案与选图建议</summary>

§2.1：B300节点，通信与NCCL all-reduce（128KiB BF16/rank、50µs gaps）并发，copy engine为cudaMemcpyBatchAsync，不消耗SM tile但共享HBM和link；TMA约需32 CTA接近copy engine带宽并可令all-reduce p99慢1.5×，register copy为1024threads/CTA×每线程8个16B向量。横轴限制copy CTA而非copy engine占用资源量，不代表全模型时延。

**数据 → 画法：** 配对画吞吐和并发干扰的尾部代价，控制消息和调度条件，避免仅看快拷贝就选SM-consuming kernel。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f6"></a>
## 原图卡：StarInfer F6：本地miss可由peer满足与两副本KV重复的不同构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五工作负载双横条，a peer可复用tokens／local-miss tokens，b两副本共同KV／任一副本KV](../experimental/assets/arxiv-2026-starinfer-F6.png)](../experimental/assets/arxiv-2026-starinfer-F6.png)

**F6，物理 p4，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f6) · [原文](https://arxiv.org/pdf/2612.35240v1#page=4)。

**先看图：** 两面板的24.8%与75.4%能否相加视作收益？b 88.3%是否已经获得同量的机架容量回收？

<details><summary>核对答案与选图建议</summary>

§2.2：GB200 NVL16上两K3 TP8/EP8 replicas、缓存16GB/GPU，vLLM默认平衡路由。a只在本地miss提示tokens中算peer可复用份额（6–42%）；b在任一副本已留存的不同KV token集合中算两者都有的份额（51–88%）。不同分母、单位非bytes，不能相加，不代表直接释放等比例HBM（需考虑层、checkpoint、活跃引用及搬运）。

**数据 → 画法：** 并排条形对比时把分母直接放轴名，跨面板不相加；实际优化要另用memory容量和性能指标验证。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f7"></a>
## 原图卡：StarInfer F7：前台KV与背景传输、解码吞吐干扰

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a接收KV下decode吞吐损失；b–d背景传输数量和前台延迟，分别所有source被D拉、多个receiver拉P0、各source推D](../experimental/assets/arxiv-2026-starinfer-F7.png)](../experimental/assets/arxiv-2026-starinfer-F7.png)

**F7，物理 p5，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f7) · [原文](https://arxiv.org/pdf/2612.35240v1#page=5)。

**先看图：** a的横纵轴与b–d能否统一看作一个延迟曲线？4个后台传输是否都会增加24×延迟？

<details><summary>核对答案与选图建议</summary>

§2.3：a vLLM产生八个responses同时接收prefill KV，marker为prefill instance数、线型为KV block tokens；最多损失59% decode吞吐。b–d前台P0→D每5ms调度192MiB/GPU KV，在不同push/pull端点安排下并发背景，b四个12GB transfer从1.03到25.04ms约24×，源推或不同receiver拉的c/d仍涨30–45%，但机制不同；b串行阻塞，c/d重叠争用。不同子图的量纲与纵轴尺度都不同，不能当统一窗口。

**数据 → 画法：** 四分面把应用吞吐与单传输延迟区分，明确push/pull及端点、背景数据量与前台节奏，避免只画并发数隐藏拓扑。 对读 [机制图](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f9"></a>
## 原图卡：StarInfer F9：大权重fetch阻塞小KV的时间线实证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板D→P weights与P→D KV，KV ready为t=0，等待8.34/0.65ms](../experimental/assets/arxiv-2026-starinfer-F9.png)](../experimental/assets/arxiv-2026-starinfer-F9.png)

**F9，物理 p6，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f9) · [原文](https://arxiv.org/pdf/2612.35240v1#page=6)。

**先看图：** 0.65ms是否是纯硬件传输时间？分块是否抢占正在飞的copy descriptor？

<details><summary>核对答案与选图建议</summary>

§3.1/F9：整层4.3GB copy在飞令KV等8.34ms；deadline-aware weight chunk后等下一小块完成，再发KV，等待0.65ms，其中0.57ms为CPU发起copy时间。这里是从KV ready算起的等待而非整个request TTFT，也不是0.65ms全部硬件排队；chunk为非抢占time slice，不能暂停在飞descriptor。

**数据 → 画法：** 同一起点双泳道时间线分出在飞块和等待，标绝对等待时间及CPU发起成本，避免把等待改进混为端到端提速。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f10"></a>
## 原图卡：StarInfer F10：大KV传输对权重截止期的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GPU0层、GPU1→0 weights、GPU2→0 KV三泳道，ready/deadline和1.7ms等待](../experimental/assets/arxiv-2026-starinfer-F10.png)](../experimental/assets/arxiv-2026-starinfer-F10.png)

**F10，物理 p6，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f10) · [原文](https://arxiv.org/pdf/2612.35240v1#page=6)。

**先看图：** 4 GiB KV发完越早是否总意味着层计算越快？分块是否必须牺牲KV deadline？

<details><summary>核对答案与选图建议</summary>

§3.1/F10：整KV传输阻塞四次1GB weight fetch使第13层等1.7ms；分块让更紧迫weights及时插入，KV仍在deadline前到达。图中KV标4 GiB而图注写4 GB，保留两种标注不擅自换算；横轴单次forward ms，deadline为消费者需要，但不证明所有负载零miss。

**数据 → 画法：** 同一forward三泳道对齐ready及deadline，标消费者实测等待并报告背景流是否仍满足其时限；不要只优化一种flow。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f11"></a>
## 原图卡：StarInfer F11：all-reduce被weight copy干扰与分块后避让

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![t=0 collective start，−0.4到+0.4ms，weight复制与TP all-reduce重叠/非重叠，323µs／139µs](../experimental/assets/arxiv-2026-starinfer-F11.png)](../experimental/assets/arxiv-2026-starinfer-F11.png)

**F11，物理 p7，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f11) · [原文](https://arxiv.org/pdf/2612.35240v1#page=7)。

**先看图：** 提高通信吞吐是否一定应尽量复制与collective重叠？139 µs是否是整个权重fetch完成时长？

<details><summary>核对答案与选图建议</summary>

§3.1/F11：all-reduce在SM critical path，copy engine虽不占SM但共享link/HBM；整layer copy重叠令collective 323µs，相比chunk且不重叠139µs慢2.3×，后者匹配无并发copy对照。计算stream标记即将发生collective，暂停发新chunk而不取消在飞。时间围绕collective start，测量仅all-reduce延迟非整个weight transfer/TTFT。

**数据 → 画法：** 允许通信图中明确避免重叠的理由，用同一起点显示两种排程及shared-resource干扰指标，而不把无重叠当低效率。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f13"></a>
## 原图卡：StarInfer F13：缓存容量扫描下多工作负载的命中比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三策略StarInfer/LRU/LFU分面，七workloads，cache 16/64/184 GiB per GPU，% of offline best](../experimental/assets/arxiv-2026-starinfer-F13.png)](../experimental/assets/arxiv-2026-starinfer-F13.png)

**F13，物理 p7，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f13) · [原文](https://arxiv.org/pdf/2612.35240v1#page=7)。

**先看图：** 100%是否等于所有提示token命中？图能否直接读出GPU缓存总字节数？

<details><summary>核对答案与选图建议</summary>

§3.2/F13：两replicas Kimi K3 hybrid KDA/MLA，纵轴每策略的token hit ratio／best offline search result百分比，不是绝对hit rate或理论最优oracle；横轴每GPU GiB非机架总内存。各策略与workload基于其同一容量的offline结果。StarInfer跨副本并按hybrid状态复用边界驱逐，接近offline结果并非所有输入都已缓存；曲线差别不证明相同绝对百分点。

**数据 → 画法：** 比较多个缓存策略时用相同横轴各方法分面并注清归一分母；若要绝对命中，还应展示原始hit ratio和offline方法限制。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f15"></a>
## 原图卡：StarInfer F15：四种模型×四种负载的吞吐量—首token延迟矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![16个小图，五种引擎，四模型两类硬件配置及四负载，横轴吞吐tokens/s，纵轴平均TTFT(s)](../experimental/assets/arxiv-2026-starinfer-F15.png)](../experimental/assets/arxiv-2026-starinfer-F15.png)

**F15，物理 p10，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f15) · [原文](https://arxiv.org/pdf/2612.35240v1#page=10)。

**先看图：** 哪个负载更受益？顶部三角形是否是恰好5s的数据？能否将每格横轴长度比较成同一提升倍数？

<details><summary>核对答案与选图建议</summary>

§5.2.1/F15和§5.1：每系统每prefill GPU配置125 GB host memory，前缀感知prefill路由相同；四模型和四负载各面板横轴范围、刻度不同。三角标第一处越界点，不是恰好5s。NarrativeQA、SWE-bench Pro工作集超出单副本GPU+host时，缓存命中差异大；Mooncake和Claude Code有时工作集能放进两层，命中相近但跨GPU命中与host命中代价不同。文中NarrativeQA在GB200 DeepSeek/GLM达最佳基线峰值吞吐5.5–6.5×，不是所有16格同样快。没有尾延迟或等预算跨型号性能结论。

**数据 → 画法：** 多模型多负载用行列分面共享方法图例与纵轴指标，同时保留每格真实吞吐范围和越界符号说明；横轴若混用线性/对数须逐格辨认，避免由图内水平距离估算跨格速度倍数。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f16"></a>
## 原图卡：StarInfer F16：端到端TTFT与通信p99配对的分块消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五负载同列对齐，上排平均首token延迟(log)，下排所施压通信类型p99延迟(ms)](../experimental/assets/arxiv-2026-starinfer-F16.png)](../experimental/assets/arxiv-2026-starinfer-F16.png)

**F16，物理 p10，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f16) · [原文](https://arxiv.org/pdf/2612.35240v1#page=10)。

**先看图：** 下排是否都是同一种端到端请求尾延迟？为何Claude Code的通信明显改善，平均TTFT只降4%？

<details><summary>核对答案与选图建议</summary>

§5.3.1/F16：2P1D GB200 NVL16、DeepSeek-V3.2，对照有/无deadline-aware chunking。上排平均TTFT对数刻度；下排分别all-reduce、P→D KV copy、short-request KV copy、P→D copy等通信p99，横轴都是req/s但取值不同。NarrativeQA有长缓存故事、短计算，通信占比大；Claude Code prefill compute主导，端到端TTFT降3–4%，两曲线9 req/s均越过5s。下排不是端到端p99；TPOT基本不变据正文。箭头百分比对应特定负载与负荷点，不是整条曲线常数。

**数据 → 画法：** 按负载将用户指标和机制指标上下配对，保持同列请求率一致，独立标清平均/分位数、通信类型及单位；若机制大幅改善而总耗时变化小，解释占比而非隐藏反例。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f17"></a>
## 原图卡：StarInfer F17：给定TTFT目标的host memory容量—goodput

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两负载GLM-5.3 Mooncake/Claude Code，容量0–180 GB每prefill GPU，goodput tokens/s](../experimental/assets/arxiv-2026-starinfer-F17.png)](../experimental/assets/arxiv-2026-starinfer-F17.png)

**F17，物理 p11，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f17) · [原文](https://arxiv.org/pdf/2612.35240v1#page=11)。

**先看图：** goodput是否等于任意请求率下的最高吞吐？0GB是否表示整个系统没有内存？

<details><summary>核对答案与选图建议</summary>

§5.2.2/F17：GLM-5.3、16 GB200、3P1D。定义goodput为平均TTFT≤1s时的最高吞吐，不等于F15未设相同SLO的峰值；横轴仅每prefill GPU用于缓存的host memory，不含HBM或主机其他用途。Claude Code StarInfer在8–16 GB达平台，SGLang约96GB才匹配，vLLM(Mooncake)虽在64GB保持自己的goodput但平台不同。两面板纵轴刻度不同，且非全线性，不能看斜率直比。

**数据 → 画法：** 容量扫描应写清固定SLO与goodput筛选规则，同时保留真实横轴单位、各方法平台和未达目标的情况；不要把平均SLO宣称为每请求保证。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f18"></a>
## 原图卡：StarInfer F18：跨副本fetch、驱逐、路由阈值及驻留比例的成组消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六面板，(a/b)绝对TTFT-吞吐，(c/d)阈值-平均TTFT/TPOT，(e/f)驻留率-归一TTFT/权重等待份额](../experimental/assets/arxiv-2026-starinfer-F18.png)](../experimental/assets/arxiv-2026-starinfer-F18.png)

**F18，物理 p12，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f18) · [原文](https://arxiv.org/pdf/2612.35240v1#page=12)。

**先看图：** 降低权重驻留比例是否对TTFT和TPOT都单调有利？(e)的0.6是否等于0.6秒？

<details><summary>核对答案与选图建议</summary>

§5.3.2/F18：2P1D GB200、DeepSeek-V3.2；(a/b) NarrativeQA，关闭cross-replica weight fetch恢复每副本完整权重、cache缩小；本地LRU+peer fetch和local LRU only拆开驱逐与跨副本取数。(c/d) L-Eval门限τ为未缓存tail token数；24 req/s时τ=64平均TTFT约0.24s，对τ=0为13s，TPOT从9.6升12.1ms；τ=256又升15.2ms。(e/f) r扫描：TTFT归一基准为同工作负载r=1非秒，stall为prefill时间等待streamed weights百分比；不同工作负载采用1或2 req/s，较低r释放缓存但等待不必为零。不能推出全部负载最佳τ/r。

**数据 → 画法：** 把不同机制消融与参数扫描分行，成对画TTFT/TPOT、归一收益/绝对等待占比，标清工作负载及固定请求率；避免把归一值当时间、把折中参数当通用最优。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f19"></a>
## 原图卡：StarInfer F19：部署并行度组合的端到端和GPU核时间对读

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a/b) prefill TTFT vs input、decode TPOT vs output throughput，(c/d) attention与MoE communication kernel-time boxplots](../experimental/assets/arxiv-2026-starinfer-F19.png)](../experimental/assets/arxiv-2026-starinfer-F19.png)

**F19，物理 p12，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f19) · [原文](https://arxiv.org/pdf/2612.35240v1#page=12)。

**先看图：** 4×(TP4,EP4)是否表示整个机架只有4张GPU？能否直接把(c/d)的箱图中位数相加当TTFT？

<details><summary>核对答案与选图建议</summary>

§5.3.3/F19：Qwen3-235B NarrativeQA、16 GB200。标签为引擎数量×(attention并行方式,MoE并行方式)，4×(TP4,EP4)用4个4 GPU引擎。a和b的吞吐分母不同：input vs output tokens/s。c/d由torch profiler取每DP group一个rank的每请求kernel时间，不是全机架求和或端到端时间；图注未定义箱须具体分位数。TP1相比TP4的attention时间长3.5–4×；EP16 token exchange约2倍于tray内，不能据此说所有decode情形wide-EP差。多副本缓存复用与并行度也共同影响TTFT。

**数据 → 画法：** 以相同硬件总数比较多个并行部署，用端到端曲线加核时间分布解释机制，标题写明输入/输出、每rank或每group的统计口径，勿把两个箱图直接拼成请求耗时。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f20"></a>
## 原图卡：StarInfer F20：宏基准输入与输出长度CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个log-x累计请求比例，ISL与OSL，四负载](../experimental/assets/arxiv-2026-starinfer-F20.png)](../experimental/assets/arxiv-2026-starinfer-F20.png)

**F20，物理 p22，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f20) · [原文](https://arxiv.org/pdf/2612.35240v1#page=22)。

**先看图：** 曲线更靠右是否表示系统更慢？NarrativeQA的12-token均值能从CDF的阶跃直接读出吗？

<details><summary>核对答案与选图建议</summary>

补充§B/F20：分布是请求输入/输出token长度而非系统延迟。统一用Kimi K3 token计数；NarrativeQA、Mooncake、Claude Code取一个Kimi K3 rate point的预热和测量请求；SWE-bench Pro为重放Codex轨迹每请求。文中NarrativeQA/Claude Code/SWE-bench Pro大多20k–130k输入，Mooncake约一半输入<10k，后两agent负载输出限64，请求数CDF不是累计token量。平均NarrativeQA 12来自正文，非由一个中位数代替平均；不据此比较架构速度。

**数据 → 画法：** 用同一请求计数分母将输入与输出长度分别分面，在长尾时采用log-x；标明tokenizer、选取负载和截断，和实际测得的请求延迟分开。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f21"></a>
## 原图卡：StarInfer F21：缓存冗余、路由负载不均和decode代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a) 重复KV与max/mean load散点含尺寸，(b) 副本数扫描，(c) sticky/LB TPOT均值±标准差](../experimental/assets/arxiv-2026-starinfer-F21.png)](../experimental/assets/arxiv-2026-starinfer-F21.png)

**F21，物理 p23，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f21) · [原文](https://arxiv.org/pdf/2612.35240v1#page=23)。

**先看图：** sticky是否减少重复又同时降低最大副本负载？(c)是在打开prefix reuse的同一实验吗？

<details><summary>核对答案与选图建议</summary>

补充§B/F21：Poisson会话到达下的路由模拟，对比fewest-outstanding load balance与同会话sticky；(a)(b) base rate，marker size表示4/8/16副本。(a) load balance重复KV 29–97%，sticky≤17%；(b) 16副本时若干trace最忙副本达均值1.2–1.4×。(c) 两种策略都关prefix reuse以隔离路由，8副本、五种arrival seed的均值±标准差；纵轴sticky/LB TPOT并非ms，Claude Code中等负载可到1.36×。不能把重复减少视为实际硬件绝对性能提升或将误差棒当CI。

**数据 → 画法：** 将重复率与负载不均放在同一二维散点，分别扫描副本数和负载；独立控制是否复用，并说明模拟、种子、归一基准和误差棒。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f22"></a>
## 原图卡：StarInfer F22：移除GPU池化后基础引擎的对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三引擎两面板，平均TTFT与每输出token时间相对吞吐](../experimental/assets/arxiv-2026-starinfer-F22.png)](../experimental/assets/arxiv-2026-starinfer-F22.png)

**F22，物理 p23，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f22) · [原文](https://arxiv.org/pdf/2612.35240v1#page=23)。

**先看图：** F22是否证明StarInfer的base engine本身比所有对手快？与F15能否直接叠成一张曲线？

<details><summary>核对答案与选图建议</summary>

补充§B/F22：DeepSeek-V3.2 NarrativeQA、16 GB200 3P1D，三系统均无host memory；StarInfer保持全权重驻留，不跨副本取cache，local LRU，取消chunking。TTFT、吞吐介于两个基线之间，生成每token时间相近，因此提供“收益并非仅基础引擎更快”的对照，不证明整个引擎完全等价或隔离每个新机制。F15双方都有125GB host缓存，实验条件不同不可无说明拼接。

**数据 → 画法：** 新系统与基线比时可加关闭整组创新机制的对照，固定硬件与存储预算；同时展示pre/decode指标，避免把框架实现差异伪装成全部机制收益。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f23"></a>
## 原图卡：StarInfer F23：共享decode条件下prefill副本扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板1P1D、2P1D、3P1D，平均TTFT—token/s曲线，vLLM前缀感知仅2/3P1D](../experimental/assets/arxiv-2026-starinfer-F23.png)](../experimental/assets/arxiv-2026-starinfer-F23.png)

**F23，物理 p23，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f23) · [原文](https://arxiv.org/pdf/2612.35240v1#page=23)。

**先看图：** 添加一个prefill副本是否必然近线性提高所有系统吞吐？红线恢复hit ratio就能继续扩展吗？

<details><summary>核对答案与选图建议</summary>

补充§B/F23：DeepSeek-V3.2 L-Eval、GB200 NVL16平台，1至3个prefill共享1个decode；文中StarInfer在平均TTFT≤1.1s可持续13/36/48 req/s，对vLLM 8/16/18 req/s。图横轴是token/s非上述req/s；不同图面横轴最大值不同。普通LB使vLLM hit ratio 81→73%，prefix-aware可恢复但3P1D因共享decode延迟而不再扩展；StarInfer还把短tail送decode。不能称纯硬件强/弱扩展、也不是各副本无限独立。

**数据 → 画法：** 扩展实验用三面板和同一延迟阈值，标清共享瓶颈、伸缩资源和请求率/吞吐口径，报告不扩展的对照与原因。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f24"></a>
## 原图卡：StarInfer F24：短prefill span的权重等待与decode慢化折中

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板prefill步token数与权重等待份额、送decode span与TPOT slowdown，散点/均值](../experimental/assets/arxiv-2026-starinfer-F24.png)](../experimental/assets/arxiv-2026-starinfer-F24.png)

**F24，物理 p23，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f24) · [原文](https://arxiv.org/pdf/2612.35240v1#page=23)。

**先看图：** 左图50%是半数请求卡住还是一次forward时间份额？64-token路由阈值是否由图唯一决定？

<details><summary>核对答案与选图建议</summary>

补充§B/F24：48-layer K3 TP4 B300。(a) partial prefill每forward fetch10层，点是单步weight wait占forward时间比例，包括serving steps与isolated spans；L-Eval服务合计仅0.6% prefill GPU时间等weights，因为各步长短/时长不同。(b) decode跑16 requests，每250ms送一个span，两次run/size及均值；32–512 tokens使TPOT增5–23%，虚线64-token阈值，不是左图1K虚线同单位的边界或普适最优。短span计算不足以隐藏fetch，但送太多至decode又抢占其计算。

**数据 → 画法：** 用左图散点保留每步波动、右图均值与重复点展示另一侧代价；标明每步与全程分母不同，阈值应对应政策而非声称普适最优。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f25"></a>
## 原图卡：StarInfer F25：驱逐打分CPU开销与请求TTFT

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![累积优化横向log条形、median(p10–p90)，右图TTFT—每pass打分ms](../experimental/assets/arxiv-2026-starinfer-F25.png)](../experimental/assets/arxiv-2026-starinfer-F25.png)

**F25，物理 p24，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f25) · [原文](https://arxiv.org/pdf/2612.35240v1#page=24)。

**先看图：** 优化后CPU规划12ms是否等于每请求增加12ms？虚线是驱逐规划时间的SLO吗？

<details><summary>核对答案与选图建议</summary>

补充§B/F25：(a) 20次重放64个SWE-smith reclamation batch，累积优化，median(p10–p90)，不是独立消融；规划每evicting request从4.6s降12ms约400×，victim不变；skip duplicates贡献140→12ms。虚线是L-Eval serving平均GPU forward time/request，scoring在host线程并发，不是CPU SLO。(b) 横轴每次scoring pass时间，与(a)每request分母不同；TTFT仍随打分时间变，因为准入时GPU可能等驱逐计划。off-path从0.51降0.43s按正文，不能把(a)规划降幅等同TTFT降幅。

**数据 → 画法：** 累积算法优化用log条形并标注误差口径；若声称重叠隐藏开销，另画端到端随该开销变化，清楚区分per request和per pass。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f26"></a>
## 原图卡：StarInfer F26：fetch卡住时两端内存占用引发的准入延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![source/destination并排，横轴排队后时间s、纵轴delay ms，No pause/Naive/Revocation](../experimental/assets/arxiv-2026-starinfer-F26.png)](../experimental/assets/arxiv-2026-starinfer-F26.png)

**F26，物理 p24，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f26) · [原文](https://arxiv.org/pdf/2612.35240v1#page=24)。

**先看图：** 10ms内存压力阈值是否意味着所有请求最多只等待10ms？No pause是否代表完全没有传输？

<details><summary>核对答案与选图建议</summary>

补充§B/F26：人为暂停KV fetch，source pin及destination reservation会占内存，阻塞本地请求准入；No pause仅不人为暂停fetch。naive两端准入等552/653ms；revocation在10ms持续内存压力后释放两端hold，观测等待降27/26ms，原fetch请求改为重算其prefix。10ms为触发条件而非最终等待上界；图是故障注入场景，不是普通流量p99或实际故障率。

**数据 → 画法：** 同轴并排两端受害请求，明确人为暂停和正常对照、检测阈值与实测恢复时延，并说明被取消工作如何补救。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f27"></a>
## 原图卡：StarInfer F27：chunk粒度影响CPU/传输时间占比及有效带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![15种chunk大小，百分比堆叠柱+有效带宽折线，单次4GB peer DMA](../experimental/assets/arxiv-2026-starinfer-F27.png)](../experimental/assets/arxiv-2026-starinfer-F27.png)

**F27，物理 p24，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f27) · [原文](https://arxiv.org/pdf/2612.35240v1#page=24)。

**先看图：** 柱的蓝色越长是否表示传输耗时越大？256MiB的752GB/s是否是机架理论峰值？

<details><summary>核对答案与选图建议</summary>

补充§B/F27：B300 NVLink，经deadline-DMA issuer独立4GB peer transfer；64KiB至4GB共15种granularity。(a)每粒度该传输墙钟时间100%拆为实际Copy Engine DMA、CPU submit、CPU completion/poll，分母随粒度变化，不是绝对时长。(b) 4GB总传输的有效bandwidth，256MiB 752GB/s约unchunked 826GB/s的91%，512MiB 789约96%。粒度细的每块固定CPU成本高；单次无其他flow的带宽不是理论link峰值或混合工作负载最佳粒度。

**数据 → 画法：** 参数扫同时画时间成分百分比和绝对带宽，把每柱分母与固定传输字节写进图注；不能只凭蓝色份额判断绝对等待或带宽。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="starinfer-f28"></a>
## 原图卡：StarInfer F28：固定分块本身与deadline调度的反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相同NarrativeQA请求率扫描，平均TTFT(ms)与p99 all-reduce(ms)，三种策略](../experimental/assets/arxiv-2026-starinfer-F28.png)](../experimental/assets/arxiv-2026-starinfer-F28.png)

**F28，物理 p25，arXiv 2612.35240v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-starinfer.md#starinfer-f28) · [原文](https://arxiv.org/pdf/2612.35240v1#page=25)。

**先看图：** 任何分块是否总比不分块有更低collective尾延迟？图的TTFT与F16是否使用相同单位？

<details><summary>核对答案与选图建议</summary>

补充§B/F28：F16相同设置与NarrativeQA；chunking only仅把每个transfer切256MiB并轮转ready flow，不识别deadline和all-reduce/decode需要。可让KV插在weights间，但因仍同collective重叠，p99 all-reduce达StarInfer 2.3–4.1×、且高于无分块；forward等weights时间增15–23%、mean TTFT高9–12%据正文。F28平均TTFT为ms，F16为s且范围/刻度不同；机制指标与端到端折中可不一致。

**数据 → 画法：** 给最朴素的机制替代方案单独一条曲线，与完整机制和禁用对照；同时画用户延迟与内部尾延迟，保留反直觉次序以说明为何还要调度。 对读 [架构机制](design-systems-continued-2.md#case-starinfer)。

</details>

<a id="sandglass-f7"></a>
## 原图卡：Sandglass F7：前景SLO违约与背景吞吐折中

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个负载(a)embedding passages/s (b)training images/s，纵轴违约请求比例log，1%预算线](../experimental/assets/arxiv-2026-sandglass-F7.png)](../experimental/assets/arxiv-2026-sandglass-F7.png)

**F7，物理 p9，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f7) · [原文](https://arxiv.org/pdf/2612.31910v1#page=9)。

**先看图：** 吞吐最高点是否就是最好策略？HPF在训练面板是否满足1%违约预算？

<details><summary>核对答案与选图建议</summary>

§6.3/F7：ResNet-50 inference与BGE-large或ViT-B/16共GPU，纵轴前景请求未达SLO百分比，越低越好；背景吞吐越高越好，两面板单位不同。(a) HPF 2953 passages/s、0.13% misses，比32SM Green Context吞吐高75%；相同priority的XSched 2787但1.88%不满足约束。(b) HPF 1131 images/s但1.34%仍超预算；SloShare反馈+launch gating以957 images/s达到0.59%，比最佳可行static快42%。closed kernels约一半训练GPU时间，单靠反应式回收不足。不能将不同policy点混为同一曲线或忽略失败点。

**数据 → 画法：** 两目标用吞吐–违约二维散点并画硬预算线，比较可行点而非只取最右；分别写明负载/单位，保留未达预算的方案。 对读 [机制图](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f8"></a>
## 原图卡：Sandglass F8：三种负载的SLO达成率点图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个负载，四种部署同一%横轴，箭头标+5.6/+11.0/+14.4百分点](../experimental/assets/arxiv-2026-sandglass-F8.png)](../experimental/assets/arxiv-2026-sandglass-F8.png)

**F8，物理 p9，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f8) · [原文](https://arxiv.org/pdf/2612.31910v1#page=9)。

**先看图：** +14.4是14.4%相对提升还是14.4个百分点？左端20%是否等于零？

<details><summary>核对答案与选图建议</summary>

§6.3/F8：Qwen3-8B SGLang prefill–decode multiplexing，纵轴三工作负载，横轴请求在SLO内比例%且从20起画。Sandglass分别84.2%、92.5%、59.5%，箭头相对每负载最强baseline（PD-Multiplexing）提高5.6、11.0、14.4个百分点，不是相对百分比。根据decode剩余时间预算切换shared-SM/PD-Mux规则，不能推出每请求延迟下降相同比例，Azure holdout仍有大量违约。

**数据 → 画法：** 相同百分比尺度下用对齐点图与直接标注百分点，避免截断条形产生面积错觉；明确比较对象、达成率分母和绝对水平。 对读 [机制图](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f9"></a>
## 原图卡：Sandglass F9：三个tenant共GPU时的SLO与embedding吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Qwen3-8B prefill/decode加embedding，前景违约log轴与吞吐passages/s，static扫线和离散policy点](../experimental/assets/arxiv-2026-sandglass-F9.png)](../experimental/assets/arxiv-2026-sandglass-F9.png)

**F9，物理 p9，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f9) · [原文](https://arxiv.org/pdf/2612.31910v1#page=9)。

**先看图：** 4倍吞吐是否比F7的HPF高75%更公平？Sandglass的点是否零违约？

<details><summary>核对答案与选图建议</summary>

§6.3/F9：Azure morning ramp，PD-Multiplexing仍管理prefill/decode，另一policy在prefill压力时缩embedding至8 SM。Sandglass 1260 passages/s且98.3% SLO attainment即约1.7% misses；相比4-SM Green Context 98.0% attainment时吞吐4×。static MPS与Green Context为多容量扫描连线，其他policy单点。F7对象ResNet且1%预算，本图Qwen serving无同一预算线，不能直比两倍数或称零违约。

**数据 → 画法：** 多租户收益图同时显示主任务SLO和额外工作吞吐；明确动态/静态配置、基线在相似SLO水平的点，不跨场景复用百分比。 对读 [机制图](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f10"></a>
## 原图卡：Sandglass F10：四个prefill batch内的SM动态分配时序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两行实际prefill分配，蓝132 SM、橙PD-Mux table条目及SM标数，横轴ms](../experimental/assets/arxiv-2026-sandglass-F10.png)](../experimental/assets/arxiv-2026-sandglass-F10.png)

**F10，物理 p9，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f10) · [原文](https://arxiv.org/pdf/2612.31910v1#page=9)。

**先看图：** 蓝色条的长度是否直接表示132 SM都忙？水平空白是否是GPU整个机架闲置？

<details><summary>核对答案与选图建议</summary>

§6.4/F10：四个连续prefill batch的实测分配trace，每bar一批，Sandglass在full-GPU和table-based分配间切换七次，较PD-Mux batch completion time降16–28%。PD-Mux整批固定，Sandglass根据decode剩余时间预算改变资源上限。蓝色标全部132 SM可分配，橙色为规则给出的SM数，不是实测各SM忙度；条带空档不能断言全GPU空闲，因为decode另有工作。

**数据 → 画法：** 运行时分配用同一时间轴将不同策略的每批资源条带对齐，标资源数和切换条件；图区分分配和实际occupancy，避免把示意F3与实测F10混淆。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f11"></a>
## 原图卡：Sandglass F11：在线改变SLO时的服务连续性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板0–120s累计输出token、按请求提交时间累积违约数，40s目标变化线](../experimental/assets/arxiv-2026-sandglass-F11.png)](../experimental/assets/arxiv-2026-sandglass-F11.png)

**F11，物理 p10，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f11) · [原文](https://arxiv.org/pdf/2612.31910v1#page=10)。

**先看图：** 目标变更后累计违约曲线平缓是否等于恢复时延小于60µs？Restart的43s是不是每个请求延迟？

<details><summary>核对答案与选图建议</summary>

§6.4/F11：40s将SGLang服务目标由TTFT改inter-token latency，需要新SM分配表；Sandglass安装表<60µs，据正文后续211请求中仅1–4违约，保留旧表则138。重启原生server首token延迟43s；hot standby故障运行漏171请求、另一无故障运行100请求。图a为累计输出非瞬时吞吐，b按提交时间统计累计SLO misses不是每请求延迟，表安装耗时不等于所有请求恢复时间。

**数据 → 画法：** 在线重配置用显眼事件线、累计有用产出及累计违约配对，另报告控制动作的安装时间和服务恢复延迟；注明重启/故障假设。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f12"></a>
## 原图卡：Sandglass F12：同一资源政策下不同实施机制的延迟—吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个政策pause、shrink by load、fixed share；foreground p99微秒(log-x)、归一GEMM吞吐，绿色为对应allocation点](../experimental/assets/arxiv-2026-sandglass-F12.png)](../experimental/assets/arxiv-2026-sandglass-F12.png)

**F12，物理 p10，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f12) · [原文](https://arxiv.org/pdf/2612.31910v1#page=10)。

**先看图：** 能否把三面板各最优点相除称为某一机制的加速？固定share为何改善很小？

<details><summary>核对答案与选图建议</summary>

§6.1/§6.5/F12：主测试H100 NVL，固定allocation rule只变执行机制；背景throughput相对solo execution，前景p99为绝对µs，log刻度。pause时相近GEMM吞吐，Sandglass前景p99较host gating低64%；shrink时文中1.86× streaming吞吐伴随19%更高p99，不能将streaming数字改标为图中GEMM数据；fixed sharing两者相近。绿色点按native allocation设定，不是任意优化后的最优点，面板标题为不同policy。原图legend文字有轻微相贴，保留原样。

**数据 → 画法：** 想隔离机制效果，就固定分配规则与baseline点，按policy分面展示两指标的trade-off；用颜色/marker区分实施机制，图例空间留足。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f13"></a>
## 原图卡：Sandglass F13：stream-order与submit/poll信号的机制消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板让出时间µs、满足1.5×延迟的step份额、run-ahead背景归一吞吐；纹理区分yield边界](../experimental/assets/arxiv-2026-sandglass-F13.png)](../experimental/assets/arxiv-2026-sandglass-F13.png)

**F13，物理 p10，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f13) · [原文](https://arxiv.org/pdf/2612.31910v1#page=10)。

**先看图：** Submit的yield最短为何不一定最优？(b)接近1是所有请求绝对延迟均等吗？

<details><summary>核对答案与选图建议</summary>

§6.5/F13：相同strict-priority 16-SM window应用到GEMM，stream/poll/early submit不同通知方式。poll较Sandglass晚26µs释放SM；submit可早于GPU实际执行，提前限制background。(c)前景step提前1.2ms提交，stream-order保留solo背景吞吐60–65%，submit仅35–36%。(b)是foreground steps满足≤1.5× solo p99的比例（均至少99.9%），非请求平均值或每请求同一耗时；(a)响应更快不是保证总吞吐最高。

**数据 → 画法：** 同政策下拆分控制延迟、SLO达成及背景效率，明确host提交与device执行的时间差；把不同粒度用纹理区分，三面板各自保留单位。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f14"></a>
## 原图卡：Sandglass F14：tile级让出与tile内中止的延迟—吞吐前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![convolution和2048 tokens GEMM，foreground p99/solo p99、background throughput/solo，1.5×垂线](../experimental/assets/arxiv-2026-sandglass-F14.png)](../experimental/assets/arxiv-2026-sandglass-F14.png)

**F14，物理 p11，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f14) · [原文](https://arxiv.org/pdf/2612.31910v1#page=11)。

**先看图：** tile内中止能否同时让所有工作负载前景更快、背景吞吐更高？两个面板是否使用相同solo延迟？

<details><summary>核对答案与选图建议</summary>

§6.5/F14：各点pressed alloc为2、8、16、33、66 SM，横轴前景p99归一到该工作负载solo p99，纵轴背景相对自身solo，1.5×目标线。Convolution在16SM时p99 351→221µs，in-tile在33SM以内达目标；GEMM同16SM p99 489→320µs但背景吞吐59%→49%（software pipelining被打断）。两个工作负载不能共享绝对延迟分母；两曲线间trade-off并非全点无成本支配。

**数据 → 画法：** 机制粒度对比用相同资源扫描点和前景SLO线，保留不满足目标的工作负载，注明分子分母及各点具体资源；若点上未标资源数，正文或图注给出对应顺序。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f15"></a>
## 原图卡：Sandglass F15：同策略通用transport开销与进程退出后的恢复

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3面板 (a) A p99/solo p99 (b) B throughput/plain alone (c) B/alone vs time after A kill，20ms lease/no lease](../experimental/assets/arxiv-2026-sandglass-F15.png)](../experimental/assets/arxiv-2026-sandglass-F15.png)

**F15，物理 p11，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f15) · [原文](https://arxiv.org/pdf/2612.31910v1#page=11)。

**先看图：** A终止后B有无lease的恢复曲线说明新kernel是否被重启？(b) idle下1.0等于相同A/B基准吗？

<details><summary>核对答案与选图建议</summary>

§6.6/F15：对照同一gated policy的82-line dedicated kernel与通用transport，(a) foreground A自身solo p99归一，(b) background B plain-alone throughput归一，两者不是同一分母。通用机制前景p99低3–12%，代价背景在争用时约低6个百分点、idle低4–7%。(c) 20ms lease使foreground终止后其紧迫信号到期，B恢复接近solo吞吐；无lease约3%而非3倍慢。横轴相对kill秒，20ms lease并非可从图保证每次严格恢复时间；不表示重启所有kernel或应用。

**数据 → 画法：** 在同policy对照里画保护指标、背景成本与异常后的时间响应三联，归一分母和事件时刻分开，说明lease作用及未支持的恢复断言。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f16"></a>
## 原图卡：Sandglass F16：强制检查粒度对各GEMM耗时的开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2048/8192 token两面板，QKV/O/Up/Down，Fast path/Default/Spans always三组与cuBLAS线](../experimental/assets/arxiv-2026-sandglass-F16.png)](../experimental/assets/arxiv-2026-sandglass-F16.png)

**F16，物理 p11，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f16) · [原文](https://arxiv.org/pdf/2612.31910v1#page=11)。

**先看图：** 1.1是否表示整个LLM服务平均延迟高10%？cuBLAS线是其他所有柱的分母吗？

<details><summary>核对答案与选图建议</summary>

§6.6/F16：Qwen3-8B prefill GEMMs，柱是相对uncontrolled Triton GEMM时间，cuBLAS是独立时间参考线而非归一分母。Fast path 0.3–2.2% overhead，tile-boundary 1.2–8.0%，in-tile 6.6–10.8%按正文，主要与Triton软件流水补充相关。控制检查开销按kernel/shape不同；两输入大小不同，不能据单个GEMM的ratio断言端到端；发布demand对decode step约2%是另一测量。

**数据 → 画法：** 每个kernel族与形状用同一1×基线的小倍图，独立参考实现用水平线但明确分母，显示细粒度检查的实际成本。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="sandglass-f17"></a>
## 原图卡：Sandglass F17：约束开销下的kernel控制覆盖和每kernel代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a) 按控制级别的100% GPU时间堆叠，vLLM/SGLang和P/P+G/D/DL；(b) kernel overhead%，10%预算线](../experimental/assets/arxiv-2026-sandglass-F17.png)](../experimental/assets/arxiv-2026-sandglass-F17.png)

**F17，物理 p12，arXiv 2612.31910v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-sandglass.md#sandglass-f17) · [原文](https://arxiv.org/pdf/2612.31910v1#page=12)。

**先看图：** 覆盖86–93%是否等于86–93% kernel数量或所有GPU利用率？右图高于10%的柱是否说明机制完全不适用？

<details><summary>核对答案与选图建议</summary>

§6.6/F17：10%是per-kernel overhead预算，(a)每工作负载GPU执行时间分母，分类L2 in-tile、L1 tile、L0 kernel、Closed、Other，不是kernel数量或100%物理GPU utilization。P+G在prefill替换linear layers为cooperative GEMM，使fine control覆盖86–93% prefill GPU时间，总GPU执行时间变化最多3%；auto rewrite在vLLM prefill和long-context decode仅34–50%。(b)独立kernel类别P/D的控制开销，Norm等可能高于预算；选较粗粒度或保留原执行路径，而非承诺全kernel支持。

**数据 → 画法：** 对适用性用运行时间加权的100%组成图，与每kernel额外开销和门槛并列；区分覆盖率、性能与硬件占用，不按kernel个数偷换分母。 对读 [架构机制](design-systems-continued-2.md#case-sandglass)。

</details>

<a id="mobidraft-f1"></a>
## 原图卡：MobiDraft F1：FREE机制为何增加移动SoC去噪耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上部draft/verify/accept流程与CPU/NPU/GPU泳道，下部Target-only 22.04s VS FREE39.82s组成](../experimental/assets/arxiv-2026-mobidraft-F1.png)](../experimental/assets/arxiv-2026-mobidraft-F1.png)

**F1，物理 p2，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f1) · [原文](https://arxiv.org/pdf/2612.32061v1#page=2)。

**先看图：** 下部58.4%是否指NPU利用率？图中Reject d3以后r4的计算去了哪里？

<details><summary>核对答案与选图建议</summary>

§I/§II-A：作者在Snapdragon8 Gen3部署FREE，PixArt-α 256²、500步、CFG1。上部是一个draft group示意，d3拒绝使r4预测作废；NPU负责草拟和target验证，GPU全程idle。下部是平均去噪时间：Target-only 22.04s，FREE39.82s，其中验证23.24s（58.4%总去噪时间）、其他T9.03s、draft5.94s、sampling1.61s；百分比不是硬件利用率。每image 489.8 draft、123.2 group、114.4 discarded为平均计数。不是所有投机算法都更慢，整图有实测组成故归实验。

**数据 → 画法：** motivation可用一个机制反例与同配置端到端分解配对，图中用红虚线标浪费路径；计数、占比与时间单位单列，不把示意图当计时记录。 对读 [机制图](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f2"></a>
## 原图卡：MobiDraft F2：两种步数的首次草稿接受率曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![500/250步并列，进度%，逐步散点、移动均值及拟合分段虚线](../experimental/assets/arxiv-2026-mobidraft-F2.png)](../experimental/assets/arxiv-2026-mobidraft-F2.png)

**F2，物理 p2，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f2) · [原文](https://arxiv.org/pdf/2612.32061v1#page=2)。

**先看图：** 两幅横轴80%是否是同一个绝对去噪步？分段边界是否是三阶段运行时边界？

<details><summary>核对答案与选图建议</summary>

§II-A/F2：PixArt-α CFG1.5，2K校准输入，用同一FREE drafter和RMC，横轴归一进度而非秒或绝对步号。500步首10%平均91.4%、末10%45.8%；250步为87.8%/26.7%；前3/4均值88.4%/82.7%。虚线为对接受概率拟合的段边界，不直接等于S1/S2（另用风险与计时离线决定）；校准接受率非部署之后所有请求保证。

**数据 → 画法：** 对不同长度轨迹用归一进度便于形状对照，标实际步数、窗口和散点；分段拟合与策略边界要用不同标注，保留尾部变化。 对读 [机制图](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f3"></a>
## 原图卡：MobiDraft F3：估计DDPM方案与实机prediction head步耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PixArt-α 250步、PixArt-Σ 500步，进度%，均值ms/step，两条曲线](../experimental/assets/arxiv-2026-mobidraft-F3.png)](../experimental/assets/arxiv-2026-mobidraft-F3.png)

**F3，物理 p3，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f3) · [原文](https://arxiv.org/pdf/2612.32061v1#page=3)。

**先看图：** 两条线都直接测量吗？交叉点能否直接定作所有输入的阶段切换？

<details><summary>核对答案与选图建议</summary>

§II-A/F3：256²、CFG1.5。每个refresh interval用drafting、verification、recovery等总成本除步数；DDPM公式方案耗时为估计，prediction head为实机测量。早期公式较快，中后期prediction head在很多interval较快，末段接受率下降；阶段边界还需比较从同一committed state的剩余去噪时间及切换成本（§III-D）。不同面板模型和步数不同，不能用曲线位置直接做全局性能排名。

**数据 → 画法：** 用同单位时序曲线比较两方案，但给估计和实测不同线型/图例，明确统计区间，策略切换需另有可复查规则。 对读 [机制图](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f4"></a>
## 原图卡：MobiDraft F4：复用残差的block pair×缓存年龄误差热力图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Step24/240/456三个panel，cache age、block pair和对数relative L2 error%](../experimental/assets/arxiv-2026-mobidraft-F4.png)](../experimental/assets/arxiv-2026-mobidraft-F4.png)

**F4，物理 p3，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f4) · [原文](https://arxiv.org/pdf/2612.32061v1#page=3)。

**先看图：** 图中同一颜色是否意味着所有block一起跳过后误差相同？较浅的颜色是否表示更快？

<details><summary>核对答案与选图建议</summary>

§II-A/F4：每格表示仅一个block pair复用上次refresh残差时噪声预测的相对L2误差；cache age是距refresh的步数，三panel固定不同采样位置，共用对数颜色尺度。不同block pair误差不同，文中特别比较同年龄13–14与3–4。单pair误差不能直接相加推断多block组合，也不是实测速度或图像质量；据此选缓存区间还需校准及质量/计时证据。

**数据 → 画法：** 二维敏感度用共享色标、多固定阶段面板清晰展示非均匀误差，必须标每格控制变量、对数单位及是否单项干预，别以颜色推断速度。 对读 [机制图](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f11"></a>
## 原图卡：MobiDraft F11：两代移动SoC×去噪步数×执行设备耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型/分辨率面板，SM8650/SM8750 NPU-only与NPU+GPU柱，100*与100等步数](../experimental/assets/arxiv-2026-mobidraft-F11.png)](../experimental/assets/arxiv-2026-mobidraft-F11.png)

**F11，物理 p8，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f11) · [原文](https://arxiv.org/pdf/2612.32061v1#page=8)。

**先看图：** 左边100*与100能直接当同配置的两次测量吗？1.88秒是否包含文本编码和VAE？

<details><summary>核对答案与选图建议</summary>

§IV-B/C/F11：100*是CFG1，其余CFG1.5；上两panel PixArt-α/Σ 256²、第三Σ512²；四柱两代SoC上各NPU-only/NPU+GPU。预热后mean denoising time从condition preparation至最后DDPM step、重叠只计一次，排除text encoder/VAE。SM8750 Σ256² 100* 1.88s不能当完整生成时长；同配置对比两个硬件时仍需核对verifier build（512²/500步等不同）。

**数据 → 画法：** 多因素比较用分面+重复一致图例，特殊CFG以星标并解释；时间轴明确开始结束与是否含前后处理。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f12"></a>
## 原图卡：MobiDraft F12：512²两种步数跨框架绝对耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![250/500步面板，同SM8650三framework baseline、MobiDraft NPU/双设备及SM8750组](../experimental/assets/arxiv-2026-mobidraft-F12.png)](../experimental/assets/arxiv-2026-mobidraft-F12.png)

**F12，物理 p9，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f12) · [原文](https://arxiv.org/pdf/2612.32061v1#page=9)。

**先看图：** 能否把SM8750的55.77s除以stable-diffusion.cpp当同机器算法speedup？

<details><summary>核对答案与选图建议</summary>

§IV-B/C/F12：PixArt-Σ512² CFG1.5，250/500步面板尺度不同；同SM8650最快baseline是MNN-Diffusion的DiCache，GPU–NPU方案59.29/119.88s（1.65×/1.35×），SM8750为55.77/109.16s。这些跨SoC bars是绝对时间，不能拿另一芯片baseline直接定义算法speedup；500步设备和SM8650两模式verifier builds有变化，并非单一独立变量。未含文本编码/VAE。

**数据 → 画法：** 跨框架与跨硬件并列时分组标端，优先报告同device同输入的speedup，注明配置变化和不同y轴；把绝对时间与归一化图分开。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f13"></a>
## 原图卡：MobiDraft F13：四项生成质量指标的配置匹配点图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FID-5K下降、CLIPScore上升、KID下降、Coverage上升，八配置散点与同配置Target-only短灰线](../experimental/assets/arxiv-2026-mobidraft-F13.png)](../experimental/assets/arxiv-2026-mobidraft-F13.png)

**F13，物理 p9，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f13) · [原文](https://arxiv.org/pdf/2612.32061v1#page=9)。

**先看图：** 红点越高就越好吗？和同配置灰线接近是否证明统计等效？

<details><summary>核对答案与选图建议</summary>

§IV-B/D/F13：COCO5K同5000 prompts/seeds，云端模拟W8A16评估配置（而非手机端的耗时实验）；FID/KID越低越好，CLIPScore/Coverage越高，灰虚线为各配置Target-only。表述八配置FID-5K、CLIPScore平均绝对差0.29/0.06，Coverage最多1.64百分点，KID七项更低；未给等效性置信区间或阈值，接近不等于严格等效，也不能由点图推断真实设备像素逐项相同。

**数据 → 画法：** 同配置点图加匹配baseline短标，箭头标指标方向，非共享纵轴；说明样本/设备/量化条件，并另列置信区间或等效检验才谈统计等效。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f15"></a>
## 原图卡：MobiDraft F15：验证调用构成与被跳过草稿的拒绝比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a 四类V calls/100 steps堆叠，b 八配置even/random/risk-based被skip draft拒绝](../experimental/assets/arxiv-2026-mobidraft-F15.png)](../experimental/assets/arxiv-2026-mobidraft-F15.png)

**F15，物理 p10，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f15) · [原文](https://arxiv.org/pdf/2612.32061v1#page=10)。

**先看图：** a中59.4是否表示59.4%的草稿都被拒绝？b的5.63%是否是端到端图像生成失败率？

<details><summary>核对答案与选图建议</summary>

§IV-E/F15a：十个device输入/配置，四类cached verifier V调用：first visit、recovery、revisits、Phase3 direct sampling；总次数按每100去噪步归一，不是拒绝率，亦不含T full refresh。500步α的59.4 V/100步含42.4 first visit、10.2 recovery及剩余重访/直接采样。b另用每配置1000 held-out prompt、CFG1.5，V核验每ordinary step，再按相同quota判断被各mask跳过草稿中遭拒比例，random对所有可行mask均匀平均。α500步risk-based 5.63% vs even14.19/random14.10；分母是被跳过草稿，非全步/图像失败率。a有100* CFG1，b没有。

**数据 → 画法：** 机制调用量用归一堆叠说明总量来源，选择策略用同quota匹配的条件拒绝率对比；图注明确a/b样本、分母和是否计重访，不能跨图直接相除。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f16"></a>
## 原图卡：MobiDraft F16：同配置NPU-only归一化的两级GPU并行收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型×3种步数，灰NPU-only、浅红same-step overlap、红overlap+refresh lookahead；局部y轴、秒数标注](../experimental/assets/arxiv-2026-mobidraft-F16.png)](../experimental/assets/arxiv-2026-mobidraft-F16.png)

**F16，物理 p10，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f16) · [原文](https://arxiv.org/pdf/2612.32061v1#page=10)。

**先看图：** 彩柱高度94是否意味着每张图生成94秒？能否只看柱间高度得到跨配置绝对耗时？

<details><summary>核对答案与选图建议</summary>

§IV-F/F16：SM8650 256² CFG1.5；每配置相同inputs和verifier build，柱高=去噪耗时相对该配置NPU-only的百分比，柱内标mean s/image。same-step overlap减少0.56–4.90%，再加refresh lookahead总减少2.16–6.68%。轴从92%而非0开始，差异视觉放大；同一配置相对收益可比较，跨模型/步数绝对时间应看秒数，不是整机功耗或完整图像生成耗时。

**数据 → 画法：** 消融显示逐项加入策略后的同条件归一化，旁标真实数值及百分比降幅；截轴明确并避免用柱长比夸大收益。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>

<a id="mobidraft-f17"></a>
## 原图卡：MobiDraft F17：额定适配器功率乘时长的能量估算

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四组方法小横条与Est. energy J/image数值，MobiDraft NPU only1008与NPU+GPU960](../experimental/assets/arxiv-2026-mobidraft-F17.png)](../experimental/assets/arxiv-2026-mobidraft-F17.png)

**F17，物理 p11，arXiv 2612.32061v1，样本外预印本，未复现。** [署名与 CC0 1.0](../experimental/credits-arxiv-2026-mobidraft.md#mobidraft-f17) · [原文](https://arxiv.org/pdf/2612.32061v1#page=11)。

**先看图：** 960 J/image是电表测出来的能量吗？960/1578能否证明GPU+NPU的实际功耗更低？

<details><summary>核对答案与选图建议</summary>

§IV-G/F17：SM8650 PixArt-α256²、500步、CFG1.5，以适配器额定60 W乘mean denoising seconds得到估算；不是实时功率乘积分，不确认实际GPU/NPU功耗。baseline时间取main experiment，MobiDraft取九个matched ablation inputs，后者16s×60=960J；DiCache ONNX1578J对应26.3s。不同取样来源且共同假设固定功率，不能据此证明实测节能、能效提升或整机功率降低；跨方案实际使用应测量对应能量域（可对读[HEPscore](experimental-hpc-energy.md#hepscore-f3)，其外部整机 vs RAPL并非同域）。

**数据 → 画法：** 估算值用“Est.”和公式/功率假设，不将其与电表或计数器实测能量混用；若结论要求能效，补实测功率积分、同步边界和匹配输入。 对读 [架构机制](design-systems-continued-2.md#case-mobidraft)。

</details>
