# 推理服务与质量—成本取舍

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)


<a id="brace-f1"></a>
## 原图卡：BRACE F1：读者准确率与修复比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三Agent debate的sender-ranked和random曲线，TEXT及zero锚点](../experimental/assets/arxiv-2026-brace-F1.png)](../experimental/assets/arxiv-2026-brace-F1.png)

**F1，物理 p2，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f1) · [原文](https://arxiv.org/pdf/2612.17590v1#page=2)。

**先看图：** 10% token修复达到77.3%是否已经证明所有模型等价？

<details><summary>核对答案与选图建议</summary>

F1和Appendix N.3是Llama3.1-8B三Agent pilot，TEXT77.7%、zero70.9%。10% ranked77.3%；文中配对差约−0.3pp及区间[−2.7,2.0]在此pilot 3pp等价阈值内。曲线不具跨模型结论，ranked/random为不同选择对照；F4另比较输出分布KL而非准确率。

**数据 → 画法：** 扫描修复比例并用独立水平参考线标TEXT；点估计与配对区间要一起给，明确pilot设计和区间的等价阈值。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f2"></a>
## 原图卡：BRACE F2：负载、联合达标吞吐及TTFT尾部

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![A100 prefill-pool的goodput、TTFT p50/p95和SLO倍率敏感性](../experimental/assets/arxiv-2026-brace-F2.png)](../experimental/assets/arxiv-2026-brace-F2.png)

**F2，物理 p2，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f2) · [原文](https://arxiv.org/pdf/2612.17590v1#page=2)。

**先看图：** 1.73×是相同offered load的提升吗？

<details><summary>核对答案与选图建议</summary>

§3.7：两个峰值12.1/20.9 good requests/s来自不同负载；同18.7 offered req/s，BRACE18.0 vs TEXT9.1、p95 TTFT 117 vs341ms。分面c改变SLO设置；比值在TEXT接近0时敏感，不能与峰值比混为同一测点。这里TTFT不是全请求完成时间。

**数据 → 画法：** 负载横轴明确offered不是achieved，goodput和TTFT上下分面；同时披露各自峰值、同负载比较及SLO门槛。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f4"></a>
## 原图卡：BRACE F4：五模型修复cell比例与KL

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五面板mean repaired-cell share对first-eight-token KL，各方法标记](../experimental/assets/arxiv-2026-brace-F4.png)](../experimental/assets/arxiv-2026-brace-F4.png)

**F4，物理 p8，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f4) · [原文](https://arxiv.org/pdf/2612.17590v1#page=8)。

**先看图：** 相同ε预算是否等价相同的token/layer重算开销？

<details><summary>核对答案与选图建议</summary>

§3.2：cell share κprompt与KL8是不同口径，TEXT为1且KL相对自身0。BRACE(Full)固定15%全深度并与共同executor的EPIC/CacheBlend重实现比较；预算版包含TEXT退出，退出为全重算且0 distortion。ε为绝对归一化读误差，0.2时不同模型重算cell比例从0.083到0.551；不能据点排序断言固定工作量下均优。

**数据 → 画法：** 多模型共轴小分面，把实际重算cell份额放横轴而不是只列算法名；固定方案和自适应预算分别标记。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f5"></a>
## 原图卡：BRACE F5：预算跟踪与队列消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左预测／已实现mean distortion随平均预算，右在线BRACE与cap-only replay](../experimental/assets/arxiv-2026-brace-F5.png)](../experimental/assets/arxiv-2026-brace-F5.png)

**F5，物理 p8，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f5) · [原文](https://arxiv.org/pdf/2612.17590v1#page=8)。

**先看图：** 平均误差接近预算，是否保证每次读均低于0.35？

<details><summary>核对答案与选图建议</summary>

§3.3：0.35是predicted per-read cap，平均预算0.1/0.2/0.3。0.2时online mean预测约0.18–0.21、Dtab约0.18–0.22，右图cap-only replay各模型均更高；正文区分存储响应Dtab与真实执行Dexec，预算0.2仍有8.5–17.4%在线segments的Dtab超过0.35。消融右图把实际online与replay并列，不能声称真实硬上限。

**数据 → 画法：** 给平均预算参考斜线，并对尾部越界另报比例；消融写明在线／回放来源，避免以均值代表个体约束。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f6"></a>
## 原图卡：BRACE F6：离群贡献与修复深度敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左top10%捕获full reuse distortion份额柱；右固定λ=0.2深度tier与residual fraction](../experimental/assets/arxiv-2026-brace-F6.png)](../experimental/assets/arxiv-2026-brace-F6.png)

**F6，物理 p9，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f6) · [原文](https://arxiv.org/pdf/2612.17590v1#page=9)。

**先看图：** 左的60–68%是否等于20%深度修复后的准确率提升？

<details><summary>核对答案与选图建议</summary>

§3.4：左作者sender scorer top10%占full-reuse误差质量60–68%，reader oracle75–81%；右λ=0.2、tier 8=全深度，纵轴残留Φ=D/A，非答题正确率。相同位置比例下不同深度残差差异显著；不等价效果直接相加。

**数据 → 画法：** 把位置选择和深度参数拆图；分母写明为full-reuse误差，不能用captured share冒充任务准确率。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f7"></a>
## 原图卡：BRACE F7：匹配已实现误差再比较成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![mean Dtab与message cost/TEXT，静态计划凸包及预算控制器星点](../experimental/assets/arxiv-2026-brace-F7.png)](../experimental/assets/arxiv-2026-brace-F7.png)

**F7，物理 p9，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f7) · [原文](https://arxiv.org/pdf/2612.17590v1#page=9)。

**先看图：** 星点相对于凸包的差是整体任务加速比吗？

<details><summary>核对答案与选图建议</summary>

§3.5：静态34种方案的下凸包可事后混合相邻计划，比较同已实现平均Dtab；300 GB/s预设。Llama预算0.1少15.6个百分点TEXT message cost。图为成本模型回放，通信和重算成本关于消息，不含不变的私有上下文与decode；不是真机任务时延。

**数据 → 画法：** 成本—质量平面使用匹配误差的插值或可行边界，注明TEXT分母、预设带宽、绝对百分点与相对降幅不同。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f8"></a>
## 原图卡：BRACE F8：工作量与H200测时分开

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三轮Agent数扫描左token-forwards/task，右实测GPU-s prefill+merge](../experimental/assets/arxiv-2026-brace-F8.png)](../experimental/assets/arxiv-2026-brace-F8.png)

**F8，物理 p10，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f8) · [原文](https://arxiv.org/pdf/2612.17590v1#page=10)。

**先看图：** 节省72% token-forwards能直接推出同样的实际GPU耗时减少吗？

<details><summary>核对答案与选图建议</summary>

§3.6 三轮400 private tokens/agent、250-token消息，prefix-cached TEXT仅重新prefill新消息。固定κ=0.2，在8agent左减少72%（层token计算数非FLOPs），右按round batch 1.50→0.54 GPU-s/task约2.8×，ZERO0.29；独立H200执行微基准，不含全服务任务时延。

**数据 → 画法：** 同横轴并列工作量与实测计时，标GPU-s及批次；不要用token减少比例替代吞吐或时间。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f9"></a>
## 原图卡：BRACE F9：链路传输与重算的交叉点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![log Gb/s链路扫描，对TEXT round speedup，完整KV传输几种计划](../experimental/assets/arxiv-2026-brace-F9.png)](../experimental/assets/arxiv-2026-brace-F9.png)

**F9，物理 p10，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f9) · [原文](https://arxiv.org/pdf/2612.17590v1#page=10)。

**先看图：** 44.8 Gb/s交叉点是作者在不同物理网络设备上逐一测量的吗？

<details><summary>核对答案与选图建议</summary>

§3.6：H200两个250-token消息，实测prefill+merge成本结合模型化通信；固定20%修复约在44.8 Gb/s与TEXT交叉，足够快链路趋近1.79×。TEXT/repair exit参考线，ZERO与其他深度不同；本图未实测所有链路、更不能把Gb/s当GB/s。

**数据 → 画法：** 给基线1水平线和对数带宽，明确实测与模型混合来源；交叉点是条件化决策边界，不是普遍常数。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f10"></a>
## 原图卡：BRACE F10：跨读误差关系与排序泛化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左单消息Dexec对KL8及带状区间，右Fit/Context/Task/Type排序相关性](../experimental/assets/arxiv-2026-brace-F10.png)](../experimental/assets/arxiv-2026-brace-F10.png)

**F10，物理 p25，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f10) · [原文](https://arxiv.org/pdf/2612.17590v1#page=25)。

**先看图：** 左图单调趋势不一致，是否足以否定右图对同prompt的排序？

<details><summary>核对答案与选图建议</summary>

Appendix H/I及F10：跨read汇总关系与同prompt计划排序是不同统计对象，Llama等低误差段上升后饱和或下降，Qwen跨样本趋势较弱；右为held-out score correlation，约0.75–0.81，不是预测误差相同或因果证明。带状区域具体统计定义需查原文设置，不能直接称置信区间。

**数据 → 画法：** 把跨样本校准和排序泛化分面，标清保留样本类别；不要用一个相关系数替代两种验证。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>

<a id="brace-f11"></a>
## 原图卡：BRACE F11：不同上下文池的修复质量曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![original debate与twelve-persona场景独立准确率曲线及TEXT参考、random sibling](../experimental/assets/arxiv-2026-brace-F11.png)](../experimental/assets/arxiv-2026-brace-F11.png)

**F11，物理 p33，arXiv 2612.17590v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-brace.md#brace-f11) · [原文](https://arxiv.org/pdf/2612.17590v1#page=33)。

**先看图：** 两个面板的TEXT横虚线和random数据是否可以合并为同一个实验？

<details><summary>核对答案与选图建议</summary>

Appendix N.3：上下文池不同且random来自sibling campaign；纵轴范围不同。原始池10% scorer77.3%接近TEXT77.7%，另一个池需看其单独TEXT参考；误差棒与点差不能直接当配对等价检验。正文另给配对差区间与3pp阈值；避免从跨面板像素距离推出泛化。

**数据 → 画法：** 多个上下文池用独立分面，注明数据是否同一campaign；显示不确定性并把正式配对检验与视觉趋势分开。 对读 [机制图](design-systems-continued.md#case-brace)。

</details>
