# 推理服务与质量—成本取舍

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [继续浏览下一册](experimental-inference-serving-continued.md)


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

<a id="ndguard-f1"></a>
## 原图卡：NDGuard F1：同题十次准确率与固定设置基准

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两组会话各五轮GSM8K准确率，修复后0.72水平线](../experimental/assets/arxiv-2026-ndguard-F1.png)](../experimental/assets/arxiv-2026-ndguard-F1.png)

**F1，物理 p1，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f1) · [原文](https://arxiv.org/pdf/2612.40881v1#page=1)。

**先看图：** 十根柱表示十种模型吗？0.72是模型训练得到的准确率提升？

<details><summary>核对答案与选图建议</summary>

每轮同一100题，8 Elite NPU、Llama3.2 3B、4bit、greedy。默认单轮0.13–0.63，两会话均值不同，Fix B每次0.72；约半数默认回复崩成@，未崩部分也0.72。因此不是十个模型或学习提升。§7以十轮波动模拟两个配置相差10个百分点时误排名37%，不是直接测得所有配置的错误排名。

**数据 → 画法：** 重复实验按时间顺序保留每一次结果及会话边界，并画固定配置参考，不用平均值遮盖失败轮次。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f4"></a>
## 原图卡：NDGuard F4：不同运行时文本变化率与分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横向比率条形图附变化调用数与总调用数](../experimental/assets/arxiv-2026-ndguard-F4.png)](../experimental/assets/arxiv-2026-ndguard-F4.png)

**F4，物理 p4，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f4) · [原文](https://arxiv.org/pdf/2612.40881v1#page=4)。

**先看图：** 0/8072是否证明对应NPU任何情况下确定？各条是否在相同温度和并发条件下？

<details><summary>核对答案与选图建议</summary>

§4.1量是相同prompt的回复文本变化率，不是内部log probability位一致率。91/298约31%，42/298约14%；Genie热机、LiteRT双进程、llama.cpp压力协议各条件不同，8 Gen2为较小1B模型且≤65°C。零观察不等于零风险或对等压力环境。

**数据 → 画法：** 比例横条同时写分子分母，明确每组触发条件；若叫跨平台公平比较需匹配模型、负载、温度与运行时。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f5"></a>
## 原图卡：NDGuard F5：长度扫描与逆序复测

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![对数横轴prompt长度，正序及逆序两条位一致率曲线](../experimental/assets/arxiv-2026-ndguard-F5.png)](../experimental/assets/arxiv-2026-ndguard-F5.png)

**F5，物理 p5，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f5) · [原文](https://arxiv.org/pdf/2612.40881v1#page=5)。

**先看图：** 两条曲线是否代表两个芯片？700 token是各模型硬阈值吗？

<details><summary>核对答案与选图建议</summary>

§4.2同一8 Gen3三HVX线程，六个原prompt裁成12种长度；第二遍反序，排查长度与运行先后混淆。≤110都一致、≥700都不一致是本协议观察，并非普遍硬阈值；与F4文本变化不同，这里位一致率。

**数据 → 画法：** 控制顺序可能影响温度时同时画正/逆序，标原始输入类别与变换，避免把样本范围当成设备规格。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f6"></a>
## 原图卡：NDGuard F6：随机冷热分组和冷启动时间轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![冷热随机分组柱与两芯片连续调用块折线，左右指标相反](../experimental/assets/arxiv-2026-ndguard-F6.png)](../experimental/assets/arxiv-2026-ndguard-F6.png)

**F6，物理 p5，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f6) · [原文](https://arxiv.org/pdf/2612.40881v1#page=5)。

**先看图：** 两面板纵轴可直接拼接？初始20次等于全程通过？

<details><summary>核对答案与选图建议</summary>

(a)同一会话内随机冷热块，8 Elite 84.8% vs73.3%，8 Gen3 97.1% vs88.1%，Wilson 95%区间；(b)冷启动每20调用与固定回答相同的比例，细线是7组8 Gen3和4组8 Elite，粗线为均值。一个是变化率，另一个是等于参考的比例，协议也不同；短测试可能只见早期。

**数据 → 画法：** 用对照组检验条件影响，再用连续时间图揭示失效何时发生；分开纵轴符号与统计单位。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f7"></a>
## 原图卡：NDGuard F7：采样温度与固定配置对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个温度加不截断采样，两次默认值及修复组的20 prompt计数](../experimental/assets/arxiv-2026-ndguard-F7.png)](../experimental/assets/arxiv-2026-ndguard-F7.png)

**F7，物理 p6，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f7) · [原文](https://arxiv.org/pdf/2612.40881v1#page=6)。

**先看图：** 柱顶12是100次调用中的12次吗？提高采样温度可消除非确定性？

<details><summary>核对答案与选图建议</summary>

§4.6 8 Gen3，20 agent prompts×5，seed42固定，两个默认run和Fix A。纵轴为有文本变化的prompt数/20，不是单次调用比例；所有默认组的20个prompt token层均变化（灰参考线），文本变化8–15，Fix A观察为0。采样温度是算法参数，不是F6芯片热度。

**数据 → 画法：** 按配置并排显示复测与修复组，把prompt级统计与调用级统计分开，同时注明seed和温度定义。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f8"></a>
## 原图卡：NDGuard F8：线程数、局部交接干预与竞争解释排查

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)两芯片两模型线程扫描，(b)局部单线程干预及全部固定，(c)排查表](../experimental/assets/arxiv-2026-ndguard-F8.png)](../experimental/assets/arxiv-2026-ndguard-F8.png)

**F8，物理 p8，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f8) · [原文](https://arxiv.org/pdf/2612.40881v1#page=8)。

**先看图：** 只将weight dequantize单线程是否足够？(a)和(b)纵轴定义一致吗？

<details><summary>核对答案与选图建议</summary>

§5–6：20 prompts×5、两遍，(a)bit-identical率按HVX线程数，v75一线程Qwen3的97%包含每会话可重复的首次调用差异；(b)相对Fix答案一致率，weight84、output53，三个步骤或只对FFN乘加均100。不是修复所有硬件同步的保证，也不能把表中仍变化的memory barrier解释为所有内存屏障均无效。

**数据 → 画法：** 用线程扫描先定位触发条件，再用局部干预柱指出哪一段必要、最后列可证伪替代解释；复用相同分母时也要说明参考对象。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f9"></a>
## 原图卡：NDGuard F9：冻结风险模型与按温度分箱的留出验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种等待量，每格温度—变化份额点及Wilson区间、冻结曲线](../experimental/assets/arxiv-2026-ndguard-F9.png)](../experimental/assets/arxiv-2026-ndguard-F9.png)

**F9，物理 p10，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f9) · [原文](https://arxiv.org/pdf/2612.40881v1#page=10)。

**先看图：** 蓝点用于拟合橙线吗？分箱相同是否代表每箱样本量相同？

<details><summary>核对答案与选图建议</summary>

§6.2/F9第二遍为留出，5°C分箱，Wilson 95%，橙线为第一遍冻结参数a=.80,b=2.0,c=5.9。每等待量298次调用；0µs观察277预测286，100µs观察26预测38。右移与机制一致，但CPU温度是观测代理，并非直接测量NPU交接延迟。

**数据 → 画法：** 多条件共享小面板坐标，点和线分别标留出测量与冻结预测，显示整组计数及分箱不确定性。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f10"></a>
## 原图卡：NDGuard F10：在线切换前后按调用块变化数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两芯片各五个20调用块，无guard、一canary、三canary轨迹](../experimental/assets/arxiv-2026-ndguard-F10.png)](../experimental/assets/arxiv-2026-ndguard-F10.png)

**F10，物理 p10，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f10) · [原文](https://arxiv.org/pdf/2612.40881v1#page=10)。

**先看图：** 切换后0是否说guard从第一调用起保证所有回答正确？

<details><summary>核对答案与选图建议</summary>

§6.3对比Fix答案，每块20调用，曲线为两遍平均；事后按注册run统计块计数。Guard在发现canary不一致后才切换，因此切换前仍可能有变化。观察到切换后0指llama.cpp本次配置，不等于所有封闭运行时或模型语义正确。

**数据 → 画法：** 按块画事件前后轨迹，标切换点和检测窗口；不要把变化数归零说成零检测延迟。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f12"></a>
## 原图卡：NDGuard F12：模型输出到应用决策的逐层差异计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两芯片四层差异tick数，gate/merge标注与固定配置零差异](../experimental/assets/arxiv-2026-ndguard-F12.png)](../experimental/assets/arxiv-2026-ndguard-F12.png)

**F12，物理 p11，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f12) · [原文](https://arxiv.org/pdf/2612.40881v1#page=11)。

**先看图：** 四层条形能否相加成为总错误数？plant state0证明模型预测正确吗？

<details><summary>核对答案与选图建议</summary>

§7：18 episodes两次运行；8 Gen3 3560 ticks、8 Elite3555。输出文本86/73变化，发布top cause4/0，8 Gen3建议动作4；8 Elite默认动作未记录（Table6 n/r），不能按零解释。事实状态0是独立路径，Fix时已记录各层0。重复性不等于分类准确率。

**数据 → 画法：** 共享相同事件ID的层级比较用对齐横条，不累计；标缺测区别于零，配机制图显示隔离路径。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f15"></a>
## 原图卡：NDGuard F15：每个prompt的替代token序列复现分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两芯片二十个prompt变化计数堆叠，最常见/其他与跨芯片出现色深](../experimental/assets/arxiv-2026-ndguard-F15.png)](../experimental/assets/arxiv-2026-ndguard-F15.png)

**F15，物理 p17，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f15) · [原文](https://arxiv.org/pdf/2612.40881v1#page=17)。

**先看图：** 深色是否为同芯片log probability完全重复？两个面板柱高可直接比较频率？

<details><summary>核对答案与选图建议</summary>

附录F事后统计默认arm中token ids不同于固定答案的调用数；蓝/橙区分最常见替代和其他，深浅标另一芯片也出现该替代。面板纵轴最大值不同，且未按每prompt总调用归一。完整record还含top20 logprob位，正文指出其不重复；不能把替代token复现等同完全record复现。

**数据 → 画法：** 分类堆叠要标分类互斥关系、跨面板含义、分母；若比较风险率而非数量应补充总调用数。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="ndguard-f16"></a>
## 原图卡：NDGuard F16：量化格式变化与线程差异的双层对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五模型两面板比较文本和top diagnosis变化，80 prompts分母](../experimental/assets/arxiv-2026-ndguard-F16.png)](../experimental/assets/arxiv-2026-ndguard-F16.png)

**F16，物理 p20，arXiv 2612.40881v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ndguard.md#ndguard-f16) · [原文](https://arxiv.org/pdf/2612.40881v1#page=20)。

**先看图：** 蓝柱和红柱都是运行间随机变化吗？80个变化是否意味着80个错误诊断？

<details><summary>核对答案与选图建议</summary>

附录K：同80 agent prompts，蓝比较4bit和16bit（†是8bit），红比较同4bit文件默认和单线程；正文明确四模型的红色含固定差异而非随机变动。上层措辞、下层top diagnosis；小Qwen2.5 0.5B常按位置选，69/80诊断差别不等于69错误。

**数据 → 画法：** 同题配对的不同变更来源用并列柱，分开文本和任务决策；量化变化、确定的配置差异及运行内随机性不要统称噪声。 对读 [机制图](design-systems-continued.md#case-ndguard)。

</details>

<a id="plateautree-f1"></a>
## 原图卡：PlateauTree F1：核级矩阵乘时延台阶、波次突变和模板切换

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![64层BF16 MatMulV3随总验证token M的时延，标平台、uniform-11点与局部放大](../experimental/assets/arxiv-2026-plateautree-F1.png)](../experimental/assets/arxiv-2026-plateautree-F1.png)

**F1，物理 p4，arXiv 2612.40521v1，样本外预印本，未复现。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-plateautree.md#plateautree-f1) · [原文](https://arxiv.org/pdf/2612.40521v1#page=4)。

**先看图：** M∗=192之后还能免费增加树token吗？M=11、12比16慢是否由蓝线实测得出？

<details><summary>核对答案与选图建议</summary>

§2.3/Table1/8，Ascend 950DT TP1，Qwen3.8-27B 64层dense projection，排除GDN与MoE fanout。M=56→60约48% cliff，176→192下降7.74ms为CANN模板切换；B32 stock M=192已在校准plateau，uniform M352额外117.4%投影时延。M11/12 live尾tile惩罚来自Table8完整serving：35.64/36.30ms vs M16 34.28ms；孤立投影Table1 M11相对stock仅+.6%，不能将两实验混为一个曲线。plateau依硬件/精度/B校准，非普遍16倍数规则。

**数据 → 画法：** 非单调扫描保留台阶与局部下降；用绿区和标注说明约束，区分本曲线的核级测量与引用其他现场实验的注释。

</details>

<a id="plateautree-f6"></a>
## 原图卡：PlateauTree F6：逐版本step时延堆叠与两模型附加开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左stock、pre-async、一次graph commit、zero-sync四组绝对ms，右两模型额外tree开销堆叠](../experimental/assets/arxiv-2026-plateautree-F6.png)](../experimental/assets/arxiv-2026-plateautree-F6.png)

**F6，物理 p12，arXiv 2612.40521v1，样本外预印本，未复现。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-plateautree.md#plateautree-f6) · [原文](https://arxiv.org/pdf/2612.40521v1#page=12)。

**先看图：** step从30.7升到33.4ms为何仍可能提升端到端吞吐？右.65ms是不是新模型完整step时间？

<details><summary>核对答案与选图建议</summary>

§5.2–5.3/Table6：Qwen3.8-27B BF16 c1 FULL_DECODE_ONLY，stock30.7ms、eager37.7、one-graph36.6、zero-sync33.4，最终相对stock+8.8%每step，但接受token数提升补偿，MMMU n49 E2E 127.8→135.5 tok/s +6.0%（准确率.429/.408；非完全相同答题结果）。右为各自stock基准上每step附加开销：Qwen+2.70ms含GDN净1.51，Glimmer+0.65ms且GDN为0，不是总step或等模型横评。左呈现逐版完整堆叠而非传统浮动waterfall，右不能和左绝对高度比。

**数据 → 画法：** 同配置的逐步优化用绝对堆叠显示各阶段；若新增开销用另面板，明示相对自己的baseline。用接受token/step与step latency一起判断吞吐。

</details>

<a id="plateautree-f7"></a>
## 原图卡：PlateauTree F7：单层与48层GDN核开销、接受收益折衷相图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左上48层ms与左下单层µs对照、右Δstep百分比与Δτ百分比盈亏区](../experimental/assets/arxiv-2026-plateautree-F7.png)](../experimental/assets/arxiv-2026-plateautree-F7.png)

**F7，物理 p14，arXiv 2612.40521v1，样本外预印本，未复现。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-plateautree.md#plateautree-f7) · [原文](https://arxiv.org/pdf/2612.40521v1#page=14)。

**先看图：** 左上MIX-core更快是否就能推出端到端更快？右y=x是经验拟合还是公式阈值？

<details><summary>核对答案与选图建议</summary>

§3.2/5.5/Table8：左上48层in-graph B1 T16，Triton BV128 1.75ms、native AIV 2.10ms、MIX Tree-WY 1.62ms但80–85% scalar stall及BF16 state drift，live122.5 vs138.6 tok/s且τ4.35 vs4.78。左下另一次1层msprof op：42.9µs vs60.7µs，69.7%AIV vec/2.06%带宽与33.3%SFU是各自工具指标，不能当互斥百分比分项。右轴为相对原linear的Δt_step%和Δτ%，吞吐近似τ/t_step时Eq1得到Δτ>Δt判定，y=x理论边界；正接受提升仍可能落fallback。紫箭头跨模型、draft与confidence gate同时变，非一变量控制试验。

**数据 → 画法：** 把核级与端到端证据分开并标层数与单位，二维阈值图标公式与适用条件；若箭头连接多个配置，说明改变了哪些因素。

</details>

<a id="moesuika-f2"></a>
## 原图卡：MoE-Suika F2：32GiB设备预算中的逐上下文显存组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4K到32K堆叠GiB，固定W4+trunk、mirror、其他、compact slots](../experimental/assets/arxiv-2026-moe-suika-F2.png)](../experimental/assets/arxiv-2026-moe-suika-F2.png)

**F2，物理 p2，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f2) · [原文](https://arxiv.org/pdf/2612.32217v1#page=2)。

**先看图：** 总高度都32GiB，是否说明上下文翻倍不增加内存压力？32K的4.88GiB能全缓存专家吗？

<details><summary>核对答案与选图建议</summary>

§2.1：W4+target trunk 18.4GiB固定；32K时11.06→4.88GiB专家池口径含mirror，draft KV独占3.0GiB，剩1.88GiB weight arena约423 slots（4K 2423），只占6144专家6.9%。固定budget展示的是分配/容量约束，不等同实测峰值总显存，更不等同hit rate。

**数据 → 画法：** 固定显存预算用绝对堆叠并标cap，给各组件GiB和离散slot数；容量与实际访问命中分别量化。 对读 [机制图](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f3"></a>
## 原图卡：MoE-Suika F3：条件分布与熵的打乱消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同code Q=12不同scale bin的log2|W|密度及四条件经验熵](../experimental/assets/arxiv-2026-moe-suika-F3.png)](../experimental/assets/arxiv-2026-moe-suika-F3.png)

**F3，物理 p3，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f3) · [原文](https://arxiv.org/pdf/2612.32217v1#page=3)。

**先看图：** 左密度峰位差是否直接证明压缩包7.81bpw？打乱scale仍保存分布，结果为何回退？

<details><summary>核对答案与选图建议</summary>

§2.2：24 sampled Qwen3 experts，固定Q=12，S_b从−8到−7时log2|W|分布转移；右经验熵None10.49、Q8.06、Shuf.S8.05、Q+S7.81 bit/weight。在每个projection内打乱scale bin保持边缘分布但破坏与单个权重的关联。7.81是样本条件熵估计，不是实际序列化率（F7全专家bank 7.82bpw）或吞吐。

**数据 → 画法：** 并排统计现象和干预消融，写明样本、条件和熵估计；用后续完整payload图核对实现开销。 对读 [机制图](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f4"></a>
## 原图卡：MoE-Suika F4：PCIe链路宽度的速度反转与恢复中位延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两链路吞吐，单专家DF11/compact/parallel恢复µs](../experimental/assets/arxiv-2026-moe-suika-F4.png)](../experimental/assets/arxiv-2026-moe-suika-F4.png)

**F4，物理 p3，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f4) · [原文](https://arxiv.org/pdf/2612.32217v1#page=3)。

**先看图：** compact更省bit是否一定最高吞吐？4.6×具体加速何物？

<details><summary>核对答案与选图建议</summary>

§2.3：同RTX5090/Qwen3/32GiB，只改变PCIe Gen4×4 6.65GiB/s和Gen5×16 22.4GiB/s。compact在窄链相对DFloat11 8.8→11.2 tok/s（+27%）而宽链15.7→14.4（−8.5%）；parallel宽链16.9（+7.4%）。右单专家恢复中位47.4→10.3µs=4.6×（DF11 21.5），不是端到端4.6×。miss才付传输，hit也付恢复，二者串行模型仅近似重叠。

**数据 → 画法：** 用同GPU控制链路及微基准面板解释性能反转，明确各自单位与基线，不把局部加速倍数当全请求。 对读 [机制图](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f7"></a>
## 原图卡：MoE-Suika F7：全专家bank序列化位数构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四布局每目标权重packet bits及主字段、辅助、escape/meta](../experimental/assets/arxiv-2026-moe-suika-F7.png)](../experimental/assets/arxiv-2026-moe-suika-F7.png)

**F7，物理 p6，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f7) · [原文](https://arxiv.org/pdf/2612.32217v1#page=6)。

**先看图：** 7.82bpw是否包含已经驻留的W4 predictor？parallel 9.25bpw是否总内存一定更高？

<details><summary>核对答案与选图建议</summary>

§3.3：全6144 Qwen3专家；DFloat11 10.81，parallel9.25（8.00主、0.72 center、0.53 escape/meta），code-only compact8.36、conditional compact7.82。单位为sidecar per target weight，不包含已常驻draft、target trunk、KV和scratch；7.82相对10.81少27.7%，尚未计实际miss次数/传输overlap。parallel速度不同，需结合F4与cache capacity。

**数据 → 画法：** 堆叠位数对比序列化格式，注明计量边界、所有元数据与共享先验，另图区分压缩率/传输量/速度。 对读 [机制图](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f9"></a>
## 原图卡：MoE-Suika F9：三GPU×三MoE完整请求吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九面板，五基准数据集+aggregate AVG与多baseline](../experimental/assets/arxiv-2026-moe-suika-F9.png)](../experimental/assets/arxiv-2026-moe-suika-F9.png)

**F9，物理 p8，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f9) · [原文](https://arxiv.org/pdf/2612.32217v1#page=8)。

**先看图：** AVG是否是五个柱子的算术均值？每面板1.07–1.51×是否以同一个baseline为分母？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2：3个模型×RTX5090/4090/A100，五数据集GK/WT/HE/GP/C4；AVG=所有运行总committed tokens/总request wall time，含prefill+decode，排除加载/warmup，不是5柱简单平均。每面板标签均相对该面板最快baseline，可能不同；Mixtral RTX4090所有方法同一48GiB卡限32607MiB，非所有RTX4090本来32GiB。不同面板纵轴量程不同，不能直接比较柱高。

**数据 → 画法：** 九宫格按硬件与模型分面，统一配色、标真实资源预算、聚合公式和每面板最快对照；避免把最大倍数泛化。 对读 [机制图](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f10"></a>
## 原图卡：MoE-Suika F10：H2D流量比例与按需cache命中率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同六配置两面板，H2D是Specter百分比，标注DFloat11相对减少/命中率pp](../experimental/assets/arxiv-2026-moe-suika-F10.png)](../experimental/assets/arxiv-2026-moe-suika-F10.png)

**F10，物理 p9，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f10) · [原文](https://arxiv.org/pdf/2612.32217v1#page=9)。

**先看图：** 上图27%与下图+2.4pp能否加总？Mixtral缺的柱是否等于0？

<details><summary>核对答案与选图建议</summary>

§5.3：同A100 runtime固定路由lookahead、verification、LRU、prefetch；上图每committed token专家H2D bytes归一到Specter100，标注compact相对DFloat11的27–54%下降，并非与Specter的百分点差。下图按需命中率绝对百分比，标注compact较DFloat11增益pp（Qwen3 32GiB 4K +16.3pp）。Mixtral32GiB所有布局<0.2%而省略；DS/Mix未画parallel，不能当作零。F7单miss payload下降不是每token总H2D，一并受命中率影响。

**数据 → 画法：** 分面显示流量与命中率，标归一baseline和增益分母，缺失/省略与零区分。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f11"></a>
## 原图卡：MoE-Suika F11：GPU显存预算与PCIe条件下的布局选择

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分面绝对吞吐tok/s，固定layout线与startup-selected菱形](../experimental/assets/arxiv-2026-moe-suika-F11.png)](../experimental/assets/arxiv-2026-moe-suika-F11.png)

**F11，物理 p10，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f11) · [原文](https://arxiv.org/pdf/2612.32217v1#page=10)。

**先看图：** 减少10GiB箭头是否表示每个配置显存都缩小？菱形是不是纯模型预测？

<details><summary>核对答案与选图建议</summary>

§5.4：各面板固定GPU/PCIe试不同cap、同cap比较固定layout；Gen4×4时compact在22–32GiB领先；全Gen5×16和A100在高cap parallel更优，32GiB RTX5090比compact高17.4%。−10GiB箭头对比22GiB MoE-Suika和32GiB uncompressed Specter吞吐，非同配置显存改变量。后两面板7个蓝菱形为live startup选择后实测，距两固定布局较快者不超1.1%；A100还有40GiB点，各面板y轴截断范围不同。

**数据 → 画法：** 在预算扫描图上明确横向等吞吐对照与纵向同预算比较；真实自动选择点与固定策略分样式。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f12"></a>
## 原图卡：MoE-Suika F12：启动评分阈值与实际赢家

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![x对数startup score，y compact/parallel throughput，阈值与分区](../experimental/assets/arxiv-2026-moe-suika-F12.png)](../experimental/assets/arxiv-2026-moe-suika-F12.png)

**F12，物理 p10，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f12) · [原文](https://arxiv.org/pdf/2612.32217v1#page=10)。

**先看图：** 0/11错误意味着所有新模型都能100%选择正确吗？两个阈值线的含义相同吗？

<details><summary>核对答案与选图建议</summary>

§3.4 Eq(6–7)/§5.4：Rio=(1−估计hit率)×compact平均payload/(PCIe带宽×compact restore latency)，估计miss传输时间/恢复时间的无量纲比；x≥1选compact（非拟合回归），y≥1表示测得compact不慢。11个Qwen3部署落在一致象限，τ∈[.88,1.30]这些观测选择相同，不是普适阈值置信区间、独立验证集或新模型保证。F11七个live点距固定赢家≤1.1%是另一统计量。

**数据 → 画法：** 决策分数对实际收益用散点、水平/垂直阈值及正确/错误区域，报告样本数与阈值敏感范围，不把样本命中率泛化。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f13"></a>
## 原图卡：MoE-Suika F13：Nsight解码窗口的四种互斥状态

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每布局100%堆叠，H2D only、H2D+kernel、kernel only、neither](../experimental/assets/arxiv-2026-moe-suika-F13.png)](../experimental/assets/arxiv-2026-moe-suika-F13.png)

**F13，物理 p10，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f13) · [原文](https://arxiv.org/pdf/2612.32217v1#page=10)。

**先看图：** compact的kernel only 51.7%比parallel 38.0%高，能说GPU kernel绝对时间多13.7ms吗？Neither就是CPU空闲吗？

<details><summary>核对答案与选图建议</summary>

§5.4/F13：各条归一到各自Nsight捕获decode窗口，DFloat11 H2D-only13.5%、overlap14.5%、kernel-only36.0%、neither36.0%；compact H2D-only4.8%、kernel-only51.7%，parallel kernel-only38.0%。share差13.7pp不是绝对毫秒；H2D+kernel重叠只计一个区间，不能相加两类再称总时长；neither只表示没有记录kernel或H2D，不能判定CPU空闲或GPU无其他工作。

**数据 → 画法：** 将时间线按互斥活动状态归一，明确窗口长度与重叠计数；若要解释绝对耗时需另列原始时间。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f14"></a>
## 原图卡：MoE-Suika F14：长上下文容量下降导致layout反转

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4K–32K相对DF11吞吐和每token H2D GiB分面](../experimental/assets/arxiv-2026-moe-suika-F14.png)](../experimental/assets/arxiv-2026-moe-suika-F14.png)

**F14，物理 p11，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f14) · [原文](https://arxiv.org/pdf/2612.32217v1#page=11)。

**先看图：** 为何32K compact流量相对DF11少30%，比4K少53%反而更适合compact？

<details><summary>核对答案与选图建议</summary>

§5.5/F2：同RTX5090/32GiB和matched expert-pool budgets，compact slots2423→423，demand hit70.8→12.5%。4K parallel1.19× vs compact1.11×；8K趋近，16–32K compact领先18.1–20.8%（相对parallel），吞吐相对DF11的1.41×/1.39×/1.33×另一分母，配对95%CI。DF11 traffic2.8→59.8GiB/committed token，32K compact少18.1GiB/tok（较parallel少8.8），即使比例下降，绝对miss流量仍大；两面板都非cache hit率。

**数据 → 画法：** 统一横轴分面比相对吞吐与绝对流量；标分母、置信区间与容量约束，结合容量机制解释反转而不是相加百分比。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f15"></a>
## 原图卡：MoE-Suika F15：C++单请求消融与多请求并发

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上四预算/链路配置的stock BF16、+Demand、+Shared-Q4，下两GPU aggregate吞吐B扫描](../experimental/assets/arxiv-2026-moe-suika-F15.png)](../experimental/assets/arxiv-2026-moe-suika-F15.png)

**F15，物理 p11，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f15) · [原文](https://arxiv.org/pdf/2612.32217v1#page=11)。

**先看图：** 上图1.68×能否直接和下图1.27×比较？B=4 aggregate tok/s是每请求速度吗？

<details><summary>核对答案与选图建议</summary>

§5.5：上native C++/llama.cpp CLI单请求，+Demand条件压缩无lookahead，+Shared-Q4复用draft同时恢复与多步prefetch；相对stock四配置1.32–1.68×。下为32GiB multi-batch server harness，B=1/2/4同时请求，预分配KV与调度槽，B=4相对stock A100 1.14×/5090 1.27×。aggregate为所有请求合计，非单请求吞吐或延迟，上下不同harness和基线条件不可直接作差。

**数据 → 画法：** 不同实验harness分面，显式区分单请求与aggregate吞吐、batch/并发以及各自的matched baseline。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="moesuika-f16"></a>
## 原图卡：MoE-Suika F16：四GPU主机内存准入与C++吞吐扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上PyTorch主机RAM及失败，下面C++按(K,B)配对散点](../experimental/assets/arxiv-2026-moe-suika-F16.png)](../experimental/assets/arxiv-2026-moe-suika-F16.png)

**F16，物理 p11，arXiv 2612.32217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-moe-suika.md#moesuika-f16) · [原文](https://arxiv.org/pdf/2612.32217v1#page=11)。

**先看图：** K=2 Specter失败而主机251GiB未耗尽，原因是什么？K=4 B=4能否当作单GPU→四GPU固定batch扩展？

<details><summary>核对答案与选图建议</summary>

§5.5：4 RTX4090，每worker24GiB设备预算、host251GiB、各自pin expert bank；Specter K2 NUMA局部准入失败、K4超总容量，叉非0GiB。compact K4峰149GiB vs DF11约198GiB少49GiB。下C++在共同measurement window计所有worker tokens，K=1/2/4且B=1为13.0/25.6/51.2 tok/s（约3.94×扩展）；K4 B4 67.8tok/s/stock41.3≈1.64×，同时改变B不是相同batch强扩展。上内存PyTorch，下吞吐native C++，不能直接算同运行的tok/s/GiB。

**数据 → 画法：** 资源准入失败要标实际原因并留缺失值；吞吐用每配置成对比较，区分worker数量和每worker并发，跨backend指标不可直接相除。 对读 [架构机制](design-systems-continued.md#case-moe-suika)。

</details>

<a id="mia-f5"></a>
## 原图卡：MIA F5：三部署四到达率的TTFT与JCT

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2×3分面，TTFT和JCT秒，横轴JPS jobs/s](../experimental/assets/arxiv-2026-mia-advisor-F5.png)](../experimental/assets/arxiv-2026-mia-advisor-F5.png)

**F5，物理 p8，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f5) · [原文](https://arxiv.org/pdf/2612.33167v1#page=8)。

**先看图：** 这里JPS是LLM每秒requests数吗？TTFT降28.7%能直接推JCT也降28.7%吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2：Terminal40 40非图像trace、1895 business requests，强制解码原输出且保留tool waits；四job arrival rates 0.020–0.035 JPS，不是request QPS。TTFT business-request start→first token；JCT scheduled job arrival→completion（含工具wait）；12个vLLM-MIA配对mean TTFT降1.6–28.7%，JCT降1.7–9.1%。vLLM本身Mooncake-backed层级缓存，Continuum是论文复现，MIA辅助推理计入端到端成本。各面板y范围不同且非零起点，不直接比较视觉斜率。

**数据 → 画法：** 按部署和指标分面、匹配到达率，明确请求/作业统计边界与竞争baseline，不以一个指标的最大改进泛化另一个。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f6"></a>
## 原图卡：MIA F6：长时域任务的latency柱图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Common28两个A100部署，mean TTFT/JCT四面板且非零轴](../experimental/assets/arxiv-2026-mia-advisor-F6.png)](../experimental/assets/arxiv-2026-mia-advisor-F6.png)

**F6，物理 p8，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f6) · [原文](https://arxiv.org/pdf/2612.33167v1#page=8)。

**先看图：** 柱高比能直接计算34%改善吗？这和F5的到达率、数据集相同吗？

<details><summary>核对答案与选图建议</summary>

§4.3：Common28 28 Trace Commons、4354 requests、4020 rounds；200k上下文限/160k sliding window，JPS0.002；两A100 mean TTFT降18.8–34.0%、JCT降2.0–8.7%。四面板非零y轴（TTFT或千秒级JCT），不能依视觉柱高比例算倍数；长任务不同trace、到达率和上下文设置，与F5不构成单变量holdout。

**数据 → 画法：** 绝对延迟分面要明确零点；比较长短工作负载时标不同trace、时间尺度和资源条件。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f7"></a>
## 原图卡：MIA F7：典型和尾部延迟四面板

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![A100 9B，TTFT/JCT P50和P90随JPS](../experimental/assets/arxiv-2026-mia-advisor-F7.png)](../experimental/assets/arxiv-2026-mia-advisor-F7.png)

**F7，物理 p8，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f7) · [原文](https://arxiv.org/pdf/2612.33167v1#page=8)。

**先看图：** P90是否是P50的百分百增长？四个面板差异证明所有用户都有收益吗？

<details><summary>核对答案与选图建议</summary>

§4.4：A100 9B Terminal40四JPS仅vLLM/MIA；每负载P50/P90 TTFT/JCT均较低，P90为请求/作业相应分位数，不是P50相对量。不是每个个体都更快、不证明P99或其他部署尾延迟；均值见F5，样本聚合对象不同。

**数据 → 画法：** 分位数曲线按统计量分面，注明请求还是job、单位和负载；罕见尾部或单项回归不由两分位数排除。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f8"></a>
## 原图卡：MIA F8：五次独立服务运行重复性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![固定A1009B Terminal40 JPS .030，两指标五run序号](../experimental/assets/arxiv-2026-mia-advisor-F8.png)](../experimental/assets/arxiv-2026-mia-advisor-F8.png)

**F8，物理 p13，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f8) · [原文](https://arxiv.org/pdf/2612.33167v1#page=13)。

**先看图：** 连线是否代表一个运行随时间学习到的改善？5个点能当95%置信区间吗？

<details><summary>核对答案与选图建议</summary>

AppendixB.1：五次独立service runs，x为run序号而非实时时间/训练步；相应method的mean TTFT与JCT复测，MIA TTFT在第4次接近/略高于vLLM，不能说每个重复都改善两指标。未报CI或显著性检验，线连接离散run仅帮助对读。

**数据 → 画法：** 重复性用run散点或配对标记，若连线要注明序号非时间，保留异常/反例并避免自称CI。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f9"></a>
## 原图卡：MIA F9：Hint生命周期计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![提交231、返回197、有效197、decision用了170 handles](../experimental/assets/arxiv-2026-mia-advisor-F9.png)](../experimental/assets/arxiv-2026-mia-advisor-F9.png)

**F9，物理 p13，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f9) · [原文](https://arxiv.org/pdf/2612.33167v1#page=13)。

**先看图：** 197 valid是所有231提交100%有效吗？170 used能推导588次收益吗？

<details><summary>核对答案与选图建议</summary>

AppendixB.2/Table4：197 returned全部valid（返回者分母），valid/submitted=197/231≈85.3%；170/197≈86.3% handles参与决策。588 full-policy applications与588 demote-order events是不同对象与分母，并非每Hint产生因果收益或588次hint-only gains。辅助inference 180053 tokens及policy开销另见Table3，ablation见Table2。

**数据 → 画法：** 生命周期计数用水平条列绝对数量与条件分母，参与、实际操作、效果三个层次分开。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f10"></a>
## 原图卡：MIA F10：三条实际业务请求事件轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![enqueue、lookup、GET API区段、first engine token，0.463/0.481/2.057s](../experimental/assets/arxiv-2026-mia-advisor-F10.png)](../experimental/assets/arxiv-2026-mia-advisor-F10.png)

**F10，物理 p14，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f10) · [原文](https://arxiv.org/pdf/2612.33167v1#page=14)。

**先看图：** 第3条蓝GET条段等于完整业务TTFT吗？是否能据三条轨迹推算总体平均？

<details><summary>核对答案与选图建议</summary>

AppendixB F10：三条observed MIA request traces，时间原点client request start，diamond为first engine token（不一定客户端收到token）；第一条未见GET条段，第二短GET、第三近2s长GET。其余间隔可能包括其他等待；GET API区段非整个TTFT或纯PCIe传输；三条示例非随机总体，不能估计均值或相对baseline收益。

**数据 → 画法：** 事件条带放同一时间原点，区分区间与瞬时marker，明确末事件含义；示例不代替汇总样本统计。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f11"></a>
## 原图卡：MIA F11：有限trace业务输出速率柱图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![A1009B Terminal40 JPS .030，三方法output tokens/s](../experimental/assets/arxiv-2026-mia-advisor-F11.png)](../experimental/assets/arxiv-2026-mia-advisor-F11.png)

**F11，物理 p14，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f11) · [原文](https://arxiv.org/pdf/2612.33167v1#page=14)。

**先看图：** MIA吞吐柱更高，是否等于饱和稳态decode tokens/s？辅助Hint tokens是否也算业务输出？

<details><summary>核对答案与选图建议</summary>

AppendixB.3：business output tokens/从测量开始至最后completion的区间（包括arrivals、drain），不包括Hint计算token作分子（辅助推理占服务资源仍计成本）；该值受固定trace时长、tool wait、到达和尾部收尾影响，不是纯GPU decode throughput或无限持续load容量。

**数据 → 画法：** 吞吐柱图明确分子只业务tokens且分母包含哪些阶段；另报稳态饱和吞吐或请求延迟。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f12"></a>
## 原图卡：MIA F12：有限trace输出速率随到达率变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三部署四JPS，业务output tok/s](../experimental/assets/arxiv-2026-mia-advisor-F12.png)](../experimental/assets/arxiv-2026-mia-advisor-F12.png)

**F12，物理 p14，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f12) · [原文](https://arxiv.org/pdf/2612.33167v1#page=14)。

**先看图：** 曲线随JPS接近平坦，是否证明这就是服务器极限吞吐？

<details><summary>核对答案与选图建议</summary>

AppendixB.3/F12：同Terminal40有限trace业务outputs/(arrivals+drain测量窗)，不是饱和测试；三部署分面（RTX4090纵轴范围与A100不同），可评价完成既定trace的业务速率，不能证明极限capacity、SLO goodput或每用户速率。F11对应A1009B .030其中一点。

**数据 → 画法：** 负载扫描注明有限/稳态窗口，绝对速率和延迟同时阅读；不同系统纵轴及工作量不能用视觉高度替代比较。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="mia-f13"></a>
## 原图卡：MIA F13：HBM KV容量扫描与回归点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![9B 512–1536及35B-A3B 224–448 blocks各五点，TTFT/JCT四分面](../experimental/assets/arxiv-2026-mia-advisor-F13.png)](../experimental/assets/arxiv-2026-mia-advisor-F13.png)

**F13，物理 p15，arXiv 2612.33167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mia-advisor.md#mia-f13) · [原文](https://arxiv.org/pdf/2612.33167v1#page=15)。

**先看图：** 两个模型同block数就意味着相同显存吗？高容量意味着MIA必然改善吗？

<details><summary>核对答案与选图建议</summary>

AppendixB.4：A100 Terminal40 JPS .030，9B五cap512/640/768/1024/1536，35B224/256/320/384/448，各自block layout不同，不能直接比较物理bytes。保留35B低容量TTFT及9B 1536 block JCT回归；高cap时原native策略已经能保留更多KV，可能抵消语义建议收益，图只显示关联且无单独因果控制。

**数据 → 画法：** 参数扫描保留实际退化和相同模型的匹配cap，不把逻辑block数量当物理容量，并说明不同y轴/指标。 对读 [机制图](design-systems-continued.md#case-mia-advisor)。

</details>

<a id="rampmeter-f3"></a>
## 原图卡：RampMeter F3：decode step model与op-level kernel实测

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型32K context，α+βB+f(B)堆叠拟合与实测点、HBM容量红线](../experimental/assets/arxiv-2026-rampmeter-F3.png)](../experimental/assets/arxiv-2026-rampmeter-F3.png)

**F3，物理 p4，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f3) · [原文](https://arxiv.org/pdf/2612.38927v1#page=4)。

**先看图：** 堆叠色带代表直接测得各组件运行时间吗？0.7–2.0% MAPE可否说整个系统仿真误差<2%？

<details><summary>核对答案与选图建议</summary>

§4.1：TBT(B)=α+βB+f(B)，α固定权重读/网络、βB按request KV读取、f(B)MoE活跃experts开销（dense为0，较大batch饱和）。按模型、TP、context分别拟合，points为vLLM0.24 op-level GPU kernel时间和，非端到端；MAPE0.7/1.9/2.0%是此拟合对点吻合，非独立系统预测或所有设置误差。红竖线为KV budget对应最大可容纳batch，非GPU算力峰值。

**数据 → 画法：** 组件拟合堆叠与实测散点叠加，标拟合/测量来源、容量限制和误差评估集合。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f4"></a>
## 原图卡：RampMeter F4：解析吞吐-KV需求关系及容量截点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3模型×3 context的KV/每GPU GB随normalized throughput ρ，红线KV容量](../experimental/assets/arxiv-2026-rampmeter-F4.png)](../experimental/assets/arxiv-2026-rampmeter-F4.png)

**F4，物理 p4，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f4) · [原文](https://arxiv.org/pdf/2612.38927v1#page=4)。

**先看图：** ρ=0.5是否指HBM占用50%？为什么KV需求增长超线性？

<details><summary>核对答案与选图建议</summary>

§4.1：dense定长恒定到达平衡B/(Lout*TBT)=λ，ρ=βLoutλ=βB/TBT即per-request工作时间比例，C(λ)=kα/β·ρ/(1−ρ)；不是显存利用率或GPU occupancy。MoE扩展见AppendixA。不同context和TP影响k、α、β；32K时Llama约ρ.65填满KV，Qwen3约.43–.55。线是模型需求不等于实际分配GB，红线容量来自模型资源设定。

**数据 → 画法：** 模型预测曲线标参数条件和可部署容量线，区分无量纲吞吐份额与HBM占用。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f5"></a>
## 原图卡：RampMeter F5：短burst恢复常数和KV满载后的线性排队

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左模型/测点秒对ρ，右backlog归一百分比随时间](../experimental/assets/arxiv-2026-rampmeter-F5.png)](../experimental/assets/arxiv-2026-rampmeter-F5.png)

**F5，物理 p5，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f5) · [原文](https://arxiv.org/pdf/2612.38927v1#page=5)。

**先看图：** 右边两条是不是都显示同一burst大小的恢复？左恢复时间是不是直到所有请求都结束？

<details><summary>核对答案与选图建议</summary>

§4.2：headroom内小扰动exponential时间常数τ/T*=1/(1−ρ)，T*=Lout*TBT*是平衡request服务时间，不是全部backlog清零时间；模型在ρ≤.5和测点约10%内，ρ=.6测约短18%（扩展含MoE/prefill）。右同Qwen3 32K/2K及0.9ρcap，短burst未填满KV；10min双倍到达者填满池后固定spare capacity线性排空，burst size不同。百分比backlog不等于绝对请求数。

**数据 → 画法：** 恢复图用模型常数与真实时间轨迹配对，标clear定义、起始backlog和是否命中容量限制。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f6"></a>
## 原图卡：RampMeter F6：相同平均到达率下的SLO安全headroom

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3模型，上SLO violation对均值KV占用，下ρ对占用及1/5/10%点](../experimental/assets/arxiv-2026-rampmeter-F6.png)](../experimental/assets/arxiv-2026-rampmeter-F6.png)

**F6，物理 p5，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f6) · [原文](https://arxiv.org/pdf/2612.38927v1#page=5)。

**先看图：** KV平均占用30%是不是普遍SLO安全阈值？下黑线和上测点是否同一指标？

<details><summary>核对答案与选图建议</summary>

§3/4.3：32K/2K，Poisson/gamma/lognormal CV2/recurring burst(每30min 5min double rate)均值匹配；TTFT及TBT SLO为各自单请求unloaded 5×，违反任一或窗口未完成计violation。λSLO是<5% violation最大mean rate。Poisson约29–36% mean occupancy失效，recurring23–25%、gamma3–9%；不代表任意输入或业务SLO固定阈值。下黑线解析归一ρ与occupancy，marker是不同SLO level对应的运行点，不是上图比例。

**数据 → 画法：** 用相同occupancy横轴分面，在阈值线上标工作负载与SLO定义，区分模型趋势与实际/仿真运行点。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f7"></a>
## 原图卡：RampMeter F7：生产trace会话calls分布与单session时序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左两trace calls/session CDF，右各一session prefix/new input/output条](../experimental/assets/arxiv-2026-rampmeter-F7.png)](../experimental/assets/arxiv-2026-rampmeter-F7.png)

**F7，物理 p6，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f7) · [原文](https://arxiv.org/pdf/2612.38927v1#page=6)。

**先看图：** 右侧token量是缓存命中后的实际prefill计算量吗？能用一session图代表整个trace分布吗？

<details><summary>核对答案与选图建议</summary>

§3/Table1：FreeInference259 sessions、Azure Copilot22492；median39/16 calls，median input167K/53K、new670/721 tokens，输入prefix reuse占98/95%。右bar覆盖每call起止，颜色区分逻辑prefix/new/output，gap工具/用户时间；prefix可复用并不代表运行中必命中，容量限制下需重算。两个示例非典型性证明，左CDF才是全session分布。

**数据 → 画法：** 将工作负载输入分布与一条可解释轨迹同页呈现，注明样本数和逻辑数据量/实际计算差异。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f8"></a>
## 原图卡：RampMeter F8：稳态到达率-完成率饱和与崩溃对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chutes conversational与FreeInference agentic，限容量与unlimited对照、y=x](../experimental/assets/arxiv-2026-rampmeter-F8.png)](../experimental/assets/arxiv-2026-rampmeter-F8.png)

**F8，物理 p6，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f8) · [原文](https://arxiv.org/pdf/2612.38927v1#page=6)。

**先看图：** 归一化1是不是同一绝对calls/s？agentic崩溃后输入仍增大为什么完成率反而降低？

<details><summary>核对答案与选图建议</summary>

§5.1：同Llama3.1-70B replica、host211.5GB/GPU，each run固定session start rate；两轴按同session集合unlimited KV最大completion rate归一，每trace基准可能不同。Chutes不共享prefix，过载平台；FreeInference限KV在≈.55服务速率knee后completion降至.12–.20，unlimited约.87–1.0；额外prefix recomputation增加单call工作。稳态扫描非同一次burst轨迹，completion包括非SLO达标请求，不等同goodput，均为trace驱动模拟。

**数据 → 画法：** 对照稳态曲线用y=x基准和无限资源参照，说明每组归一分母；再以burst时间线确认是否持久失效。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f9"></a>
## 原图卡：RampMeter F9：暂时burst结束后的goodput恢复对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![会话/单次请求两trace，no burst与burst限/不限KV，阴影burst](../experimental/assets/arxiv-2026-rampmeter-F9.png)](../experimental/assets/arxiv-2026-rampmeter-F9.png)

**F9，物理 p7，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f9) · [原文](https://arxiv.org/pdf/2612.38927v1#page=7)。

**先看图：** burst后橙线长期为0意味着没有请求完成吗？不限KV绿线能否当实际硬件部署？

<details><summary>核对答案与选图建议</summary>

§5.1：稳态baseline r0=.82λSLO，Chutes arrival tenfold、Azure 10λSLO 20min新sessions后回r0。goodput为5min窗TTFT达5×unloaded且cap20s的calls/s，与§3双SLO总体口径区分。橙线0意味着无达标goodput，不等于所有请求零完成；Chutes13–30min回升，Azure限KV持续退化；不限KV模拟无prefix eviction约20min恢复，非无限资源真实硬件。两面板不同负载与y轴，不拿绝对rate直接对比。

**数据 → 画法：** 对齐突发背景与恢复轨迹，标goodput合格条件、窗口和无限资源反事实；不能把达标吞吐为零等同服务完全停止。 对读 [机制图](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f11"></a>
## 原图卡：RampMeter F11：突发强度与长度的亚稳态发生计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FreeInference与Azure热图，单元格持久崩溃runs/seed总数](../experimental/assets/arxiv-2026-rampmeter-F11.png)](../experimental/assets/arxiv-2026-rampmeter-F11.png)

**F11，物理 p7，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f11) · [原文](https://arxiv.org/pdf/2612.38927v1#page=7)。

**先看图：** 5/5是否证明发生概率100%？ρ>1为何不与F4的0–1限制矛盾？

<details><summary>核对答案与选图建议</summary>

§5.2：burst期间ρ标offered load（非平衡完成吞吐份额），duration扫描。FreeInference 5min即ρ3也是0/5；≥30min且ρ≥2为5/5。Azure ρ1.27所有测试0/4；ρ2.55 15min为2/4、20/30min 4/4。每格仅4或5 seeds的观测比例，不是严格概率界；两trace强度/时长采样点不同。F4ρ的≤1来自稳定均衡模型，过载offered可以超1。

**数据 → 画法：** 二维条件扫描用原始崩溃次数/总runs标签，以相同色标比较比例并保留不同采样数量，避免外推到未测阈值。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f12"></a>
## 原图卡：RampMeter F12：两个agentic trace的goodput和prefix hit崩溃

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2×2同步时轴，无burst黑与burst橙，阴影标burst](../experimental/assets/arxiv-2026-rampmeter-F12.png)](../experimental/assets/arxiv-2026-rampmeter-F12.png)

**F12，物理 p7，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f12) · [原文](https://arxiv.org/pdf/2612.38927v1#page=7)。

**先看图：** goodput零与hit rate零是不是同一指标？两图说明是所有个别seed均崩溃吗？

<details><summary>核对答案与选图建议</summary>

§5.2：同session集合有/无burst，FreeInference总offered load ρ2.0×20min，Azure沿§5.1配置，汇报14与4 seeds中位。burst后两trace median goodput低至零，prefix hit从约90%降至近零；命中率与SLO达标calls/s不是相同量，低hit导致recompute但不能只凭相关曲线证明完整反馈因果。后续F16中FreeInference部分seed恢复；median不可当逐seed全失败。

**数据 → 画法：** 将机制代理指标与业务goodput同步成对，标事件、seed聚合和同session反事实；分清中位图与单次结果。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f13"></a>
## 原图卡：RampMeter F13：KV物理占用、预期需求与命中率三层监测

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![一个FreeInference burst run，GPU/CPU occupancy、expected demand/pool和follow-up/all-call hit](../experimental/assets/arxiv-2026-rampmeter-F13.png)](../experimental/assets/arxiv-2026-rampmeter-F13.png)

**F13，物理 p8，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f13) · [原文](https://arxiv.org/pdf/2612.38927v1#page=8)。

**先看图：** GPU和CPU物理占用接近满载时为何预测压力还会超过1？预警在掉命中之前多久？

<details><summary>核对答案与选图建议</summary>

§5.3/Eq1：该单次例中两tier已99.4–100%满，在stable和metastable均近满，当前占用无区分力。estimated demand是open sessions按未来KV和返回概率加权总量、除pool容量可>1，不是物理存储超容量。跨run超过pool发生于burst后1.3–6.1min，相对follow-up hit掉落中位预警10min；466 runs中60次崩溃全预警到，但不报告全部false positives，非100%分类准确率。all-call包含初次请求，与follow-up hit不同。

**数据 → 画法：** 同一事件对齐物理占用、风险估计和实际结果，分别标阈值及对象，预警能力需报告漏报与误报。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f14"></a>
## 原图卡：RampMeter F14：30分钟未来复用working set与崩溃关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五session seeds，每分钟incoming calls对reuse KV token，叉标collapsed，GPU及GPU+CPU容量线](../experimental/assets/arxiv-2026-rampmeter-F14.png)](../experimental/assets/arxiv-2026-rampmeter-F14.png)

**F14，物理 p8，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f14) · [原文](https://arxiv.org/pdf/2612.38927v1#page=8)。

**先看图：** 这些reuse KV能实时直接观测吗？超过pool是否一定崩溃？

<details><summary>核对答案与选图建议</summary>

§5.3：在每时刻统计call进行中或未来30min会返回的session KV，是未来信息的oracle working set，在线不可直接获知。五sets均值拟合非本文；低于pool0.6的runs都健康，首个collapsed点0.64–1.72×pool，seed有在1.16×仍健康，所以非硬阈值。x incoming calls/min非session arrival rate，纵轴token非GB；风险模型Eq1用24h条件返回概率近似未来需求，而不是实时知道30min结果。

**数据 → 画法：** 用容量水平线与不同seed实点/叉号展示不确定过渡区；oracle离线证据与在线估计需明确区分。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f16"></a>
## 原图卡：RampMeter F16：会话准入的SLO与goodput代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两trace×attainment/goodput，burst阴影，baseline橙/RampMeter蓝/无burst虚线](../experimental/assets/arxiv-2026-rampmeter-F16.png)](../experimental/assets/arxiv-2026-rampmeter-F16.png)

**F16，物理 p9，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f16) · [原文](https://arxiv.org/pdf/2612.38927v1#page=9)。

**先看图：** 恢复no-burst-level是否表示burst期间新session也都达标？FreeInference baseline为何末尾回到38%？

<details><summary>核对答案与选图建议</summary>

§6：SLO attainment=每5min到达calls中TTFT达标比例，held call等待计入TTFT。baseline在Azure到0、FreeInference约6%，后者6/14 seeds恢复使汇总回38%。RampMeter burst期间跌至64–70%，Azure65min/FreeInference135min后回no-burst；新sessions median waiting22–35min（baseline约1min），首call多miss，存量later calls不hold。goodput右轴calls/min（F12 calls/s）；no-burst虚线各method对照，非另一个SLO门槛。无burst仅2/181 FreeInference sessions短hold、Azure无hold。

**数据 → 画法：** 汇报恢复与新session等待代价，统一事件时轴且分别标达标比例和实际goodput单位；不得只展示收益忽略准入损失。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f17"></a>
## 原图卡：RampMeter F17：host KV层大小与突发持续时间敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2×2 trace/10或20min cap扫描，host tier相对于GPU budget](../experimental/assets/arxiv-2026-rampmeter-F17.png)](../experimental/assets/arxiv-2026-rampmeter-F17.png)

**F17，物理 p9，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f17) · [原文](https://arxiv.org/pdf/2612.38927v1#page=9)。

**先看图：** host tier=0代表无任何KV吗？每点是突发期间还是长期恢复窗口？

<details><summary>核对答案与选图建议</summary>

§6：host tier 0–2×GPU KV budget；0仍有GPU KV，不是无KV。SLO attainment统计burst start后130–190min到达calls，非burst期间或整个run。Azure各tier RampMeter距no-burst≤7pp，FreeInference改善38–87pp但≤1×host可能仍距无burst35pp；baseline仅Azure10min/2×host恢复。 across35 burst sizes/lengths，RampMeter160 runs中1个仍collapsed，不是无条件永不崩溃。

**数据 → 画法：** 容量扫描按burst时长和trace分面，标分母GPU KV budget、统计恢复窗口和no-burst参考，保留失败/未恢复点。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f18"></a>
## 原图卡：RampMeter F18：真实服务器与同session模拟器的burst对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三条件（无burst/基线burst/准入burst）×goodput/attainment，实线真实、虚线模拟](../experimental/assets/arxiv-2026-rampmeter-F18.png)](../experimental/assets/arxiv-2026-rampmeter-F18.png)

**F18，物理 p10，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f18) · [原文](https://arxiv.org/pdf/2612.38927v1#page=10)。

**先看图：** 模拟虚线接近真实实线，能否宣称所有模型和拓扑的绝对延迟都精确？

<details><summary>核对答案与选图建议</summary>

§6/AppendixE：实机vLLM Qwen3-30B-A3B 单H200+CPU KV tier，RampMeter在engine前拦new session不用改vLLM；同sessions驱动sim。10×20min burst，baseline约10min内collapse；guarded dip约65%后回90%。无burst二者goodput0.444 calls/s；guard burst new-session median wait2795s实机/2785s模拟。三条件验证趋势和该统计量，非通用误差界；§3声明sim不含全部framework overhead，不能将F16多trace模拟当同一硬件实验。

**数据 → 画法：** 三条件统一实际/模拟线型，报告同输入、硬件、等待量等独立可对照读数，验证范围与未校准条件明确。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f19"></a>
## 原图卡：RampMeter F19：输入／输出长度对SLO吞吐与KV占用的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种模型，上排固定输出2K扫输入长度（对数纵轴），下排固定输入8K扫输出长度（线性纵轴），模型曲线和SLO星号](../experimental/assets/arxiv-2026-rampmeter-F19.png)](../experimental/assets/arxiv-2026-rampmeter-F19.png)

**F19，物理 p15，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f19) · [原文](https://arxiv.org/pdf/2612.38927v1#page=15)。

**先看图：** 为什么输入变长、输出变长的影响并不相同？上下两排星号的垂直距离能直接比较吗？

<details><summary>核对答案与选图建议</summary>

附录C：Poisson到达，上排输出2K，输入2K→32K时SLO合规输出吞吐下降7–14倍，prefill工作和KV需求增加；下排输入8K，输出1K→4K分摊prefill，吞吐最多提高2.1倍，8K比4K下降6–11%，因为请求更久占用KV。上排纵轴对数而下排线性，不能比较像素距离；曲线是分析模型而星号标1%／5% SLO违反 operating point，不应将整条曲线称为实机测量。

**数据 → 画法：** 两组独立控制变量按行分面，同一模型按列；标固定长度、吞吐单位、轴尺度与服务目标点，避免把短输出与短输入混为同一工作量。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f20"></a>
## 原图卡：RampMeter F20：容量归一化吞吐与KV headroom

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型的归一化吞吐，2K/8K/32K输入；星号为TTFT违反比例，虚线投影至占用轴](../experimental/assets/arxiv-2026-rampmeter-F20.png)](../experimental/assets/arxiv-2026-rampmeter-F20.png)

**F20，物理 p15，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f20) · [原文](https://arxiv.org/pdf/2612.38927v1#page=15)。

**先看图：** 纵轴0.9是否表示GPU利用率90%？5% TTFT违反点为何在KV占用远低于100%？

<details><summary>核对答案与选图建议</summary>

附录C：纵轴ρ/ρcap是对应容量极限的归一化吞吐，不是实际HBM忙碌率或KV物理占用。TTFT SLO在0.86–0.97ρcap处失效，均值KV占预算55–79%；虚线只将5%标记投影到横轴，不证明所有工作负载共享一个固定headroom阈值。F19用绝对输出K tokens/s，F20换成相对容量，且图注明确TTFT（不能直接套回F6联合TTFT/TBT目标）。

**数据 → 画法：** 绝对吞吐和容量比例分别作图，标每条曲线的分母、SLO类型及投影规则；保留不同模型的阈值范围。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f21"></a>
## 原图卡：RampMeter F21：多节点池化对单节点SLO负载的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型TP1/4/8各自1、2、4、8节点，蓝线中位、阴影10–90百分位](../experimental/assets/arxiv-2026-rampmeter-F21.png)](../experimental/assets/arxiv-2026-rampmeter-F21.png)

**F21，物理 p16，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f21) · [原文](https://arxiv.org/pdf/2612.38927v1#page=16)。

**先看图：** 从1到8节点，纵轴增加34–53%是否就是八节点总吞吐只提高34–53%？

<details><summary>核对答案与选图建议</summary>

附录D：每节点重放Azure Copilot trace的不同时间窗口，同每节点负载，least-outstanding router把calls分配至共享host tier的节点。1→8节点的每节点5% SLO违反ρ提高34–53%，不是集群总tokens/s倍率，更不是单节点硬件升级。每模型TP度不同且ρ归一化基准不同；阴影10–90百分位不是置信区间。解释机制是异步burst与路由池化，需要该trace条件。

**数据 → 画法：** 规模扫描同时标每节点或全局统计口径、扩展轴及路由/共享资源条件；中位与分位带区分，不把归一化负载当绝对吞吐。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f22"></a>
## 原图卡：RampMeter F22：复用前缀Token的剩余尾部

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FreeInference所有会话的累积复用prefix token占比，横轴gap对数、纵轴每格剩余份额十倍下降](../experimental/assets/arxiv-2026-rampmeter-F22.png)](../experimental/assets/arxiv-2026-rampmeter-F22.png)

**F22，物理 p17，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f22) · [原文](https://arxiv.org/pdf/2612.38927v1#page=17)。

**先看图：** 90→99→99.9%的纵向步长是否代表相同百分点？这条曲线可直接作为单个idle session未来返回概率吗？

<details><summary>核对答案与选图建议</summary>

附录F：gap从前一call结束至下一call开始，按下一call复用的前缀token数量加权；99%在12min内，99.9%在3.4h内，99.99%在15.6h内。纵轴每格未复用剩余份额10倍下降，不能按等百分点读。Eq1返回概率是按idle年龄区间的时间加权条件事件（24h内有下一call），最终无限idle段仅计分母；与本图token加权CDF分母不同。作者以不同trace days估计增长/返回表与评估。

**数据 → 画法：** 长尾CDF用剩余份额十倍刻度强调稀有尾部，清楚标加权对象和时间起止；区分token质量分布和session事件概率。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="rampmeter-f23"></a>
## 原图卡：RampMeter F23：亚稳态反馈链的两个实证关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![一副本Azure Copilot Llama3.1-70B，5分钟bin中位，左KV需求/池对hit率，右call延迟对open sessions](../experimental/assets/arxiv-2026-rampmeter-F23.png)](../experimental/assets/arxiv-2026-rampmeter-F23.png)

**F23，物理 p18，arXiv 2612.38927v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rampmeter.md#rampmeter-f23) · [原文](https://arxiv.org/pdf/2612.38927v1#page=18)。

**先看图：** KV open sessions/pool超过1表示物理缓存写到容量之外吗？两张关联图足以证明所有trace都有同一因果阈值吗？

<details><summary>核对答案与选图建议</summary>

附录G：基线burst前绿、期间黄、之后橙，灰色为无burst/有RampMeter。open-session KV需求超过约1.6×pool后hit率落零（不是物理存储越界）；中位call latency 2.6s→540s，open sessions中位11→159。无burst/guarded runs保持低于半池且call快。两面板同为5min bins中位，右横轴对数，展示特定trace的一副本反馈链关联，不独立证明通用因果阈值或逐请求延迟。

**数据 → 画法：** 将机制中连续两个中间变量分别关联下一变量，使用事件阶段同色与明确聚合口径；与反事实组/时间序列F12对读，不把相关折线当严格因果证明。 对读 [架构机制](design-systems-continued.md#case-rampmeter)。

</details>

<a id="shortprompts-f2"></a>
## 原图卡：ShortPrompts F2：同seed的冷态、降载及恢复时间序列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![hit rate、运行KV占用、服务器队列同步，红burst与蓝同seed无burst，负载阶段阴影](../experimental/assets/arxiv-2026-short-prompts-F2.png)](../experimental/assets/arxiv-2026-short-prompts-F2.png)

**F2，物理 p2，arXiv 2612.37815v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-short-prompts.md#shortprompts-f2) · [原文](https://arxiv.org/pdf/2612.37815v1#page=2)。

**先看图：** 为何hit率恢复不能单独证明恢复前经历了同样负载？80分钟后恢复是否是自发回暖？

<details><summary>核对答案与选图建议</summary>

§4.2：seed61配对示例，λ=2 req/s观察75min持续冷，降至λ=1（约0.56 all-miss capacity）后43min排空、再20s复用恢复，之后恢复原负载。4个预筛seed均在降载后40–50min排空，40s内复用恢复；不是所有可能seed的概率。三曲线30s trailing mean；KV usage是运行请求占池、忽略idle prefix；queue仅已release请求，非总计划backlog。降载为干预，不是自主恢复。

**数据 → 画法：** 事件序列对齐同seed控制，清楚区分干预前后、队列统计域、平滑窗口以及恢复判据，避免把降载后复用恢复解释成未干预。 对读 [机制图](design-systems-continued.md#case-short-prompts)。

</details>

<a id="shortprompts-f4"></a>
## 原图卡：ShortPrompts F4：暖／冷容量与危险负载区间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![完成req/s对计划req/s，实空标缓存关开，红闭环蓝开环，等速对角线](../experimental/assets/arxiv-2026-short-prompts-F4.png)](../experimental/assets/arxiv-2026-short-prompts-F4.png)

**F4，物理 p10，arXiv 2612.37815v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-short-prompts.md#shortprompts-f4) · [原文](https://arxiv.org/pdf/2612.37815v1#page=10)。

**先看图：** 计划2.0 req/s低于warm capacity，为何仍可能持续积压？开环关闭cache的1.5点靠近对角线是否通过？

<details><summary>核对答案与选图建议</summary>

§4.1/Appendix A.2：单次run/每rate，闭环all-miss capacity约1.80 req/s，warm约2.4，灰带为该schedule的危险区，λ2.0≈1.11×all-miss；有cache时可处理，cache失效时λ>容量而backlog增长，因此不是第二稳态。open cache-off λ1.5虽接近等速线却失败于同时限制队列增长的keep-up rule，只在1.0满足。不同release和cache配置不能把完成率当SLO goodput；闭环warm阈值并非全部seed一样。

**数据 → 画法：** 吞吐—负载图加理想到达=完成线、实验区间和阈值来源；可持续性需同时看队列斜率而非近似对角。 对读 [机制图](design-systems-continued.md#case-short-prompts)。

</details>

<a id="shortprompts-f5"></a>
## 原图卡：ShortPrompts F5：仅改变turn释放规则的反事实

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![seed15，三指标同步，蓝open闭环红，burst暗带/end-window浅带及最后计划到达虚线](../experimental/assets/arxiv-2026-short-prompts-F5.png)](../experimental/assets/arxiv-2026-short-prompts-F5.png)

**F5，物理 p11，arXiv 2612.37815v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-short-prompts.md#shortprompts-f5) · [原文](https://arxiv.org/pdf/2612.37815v1#page=11)。

**先看图：** 两种规则同session与burst，是否说明两种真实代理分别必然成功、失败？闭环曲线最后下降是否已经恢复？

<details><summary>核对答案与选图建议</summary>

§4.3：五个seed同session与burst，closed 5/5 cold、held 5/5 cold、open 5/5 recovered，配对样本不是普适保证。图绘seed15；open可在前turn未结束前释放及共享仍在用prefix，前burst重叠39–42%、burst后300s 88–96%，不能推导真实代理能这么调度。最后计划到达后队列自然变化，不意味着原负载持续时恢复；end window按Table5判定，线为30s trailing mean。

**数据 → 画法：** 同输入seed和干预在一图直接对照，标最后计划到达及评价窗；把改变的release语义写入图注，而不是只换方法颜色。 对读 [机制图](design-systems-continued.md#case-short-prompts)。

</details>

<a id="shortprompts-f6"></a>
## 原图卡：ShortPrompts F6：空闲复用与free-pool turnover的关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按A/F分箱，closed/open/cap40三组命中率，点旁turn数](../experimental/assets/arxiv-2026-short-prompts-F6.png)](../experimental/assets/arxiv-2026-short-prompts-F6.png)

**F6，物理 p12，arXiv 2612.37815v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-short-prompts.md#shortprompts-f6) · [原文](https://arxiv.org/pdf/2612.37815v1#page=12)。

**先看图：** x=2是2秒吗？1–2箱的跌落能说所有三组都独立验证了吗？

<details><summary>核对答案与选图建议</summary>

§5.2：A是前turn结束至本turn首token之间新分配的tokens，F是前turn结束时free pool token数，x=A/F无量纲，不是秒；点旁为各箱turn数，<20箱不绘，open在1–2箱只有18个turn被省略，故1–2下降由cap40三run单独绘。open不含仍在使用prefix的12887/27177(47%全部复用)，另786负allocation因counter timing排除；闭环5run全在≥8 turnover处，非逐run均值。作者明确未独立控制think gap、queue与free share，非因果定律。

**数据 → 画法：** 分箱趋势注明无量纲分母、各箱样本数、过滤条件和断线；不同组的稀疏区不能靠插值生成不存在的证据。 对读 [机制图](design-systems-continued.md#case-short-prompts)。

</details>

<a id="shortprompts-f7"></a>
## 原图卡：ShortPrompts F7：session cap和可容纳工作集边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![seed15，uncapped红（截于90）、control peak紫29、cap40橙、open蓝、24–31灰容量带](../experimental/assets/arxiv-2026-short-prompts-F7.png)](../experimental/assets/arxiv-2026-short-prompts-F7.png)

**F7，物理 p24，arXiv 2612.37815v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-short-prompts.md#shortprompts-f7) · [原文](https://arxiv.org/pdf/2612.37815v1#page=24)。

**先看图：** 红色峰值90是否真实最大并发？cap29是普适容量上限，是否意味着用户请求无等待？

<details><summary>核对答案与选图建议</summary>

Appendix B.5：红线显示截于90但真实峰296；灰带96,656 KV tokens除最长/平均prompt得24.4–31.5，会随prompt改变。cap设各seed无burst control峰25–29，0/5 cold；并非从池计算cap的新实验。cap40的预设结果2/3 cold，事后turn-release判据3/3；积压转移至client cap队列，平均222–332s等待，55–85个session结束仍未admit。运行中session并发不是已到达总数；未隔离工作集机制与有效burst变化。

**数据 → 画法：** 同一事件图显示截幅与实际峰值、容量带的计算口径；cap策略需要同时报告客户端排队、未完成或未准入，不能仅看服务器队列。 对读 [机制图](design-systems-continued.md#case-short-prompts)。

</details>
