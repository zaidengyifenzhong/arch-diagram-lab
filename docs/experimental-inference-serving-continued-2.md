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

<a id="lmsysdojo-f3"></a>
## 原图卡：LMSysDojo F3：benchmark筛选漏斗、组成与专家headroom

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![子系统、工作负载横条，model type/bound phase环图，五项速度比及筛选表](../experimental/assets/arxiv-2026-lmsysdojo-F3.png)](../experimental/assets/arxiv-2026-lmsysdojo-F3.png)

**F3，物理 p5，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f3) · [原文](https://arxiv.org/pdf/2612.31405v1#page=5)。

**先看图：** 39411→900→100是否是通过测试的百分比？MoE与VLM表中能够直接相加吗？

<details><summary>核对答案与选图建议</summary>

§2/F3：39411合并PR扫描，900可重建测量设置，100项由clean measurement及专家E2E>1.075×噪声地板筛选（开发30、pre/post截止各35）。这些是benchmark构造筛选不是agent成功率。圆环模型类别互斥（MoE VLM算VLM），表中MoE/VLM份额可重叠。专家E2E geomean1.77×（同baseline，median1.43×），其余TTFT/ITL/TPS/RPS是不同指标，不是相加份额。语料2.3%入选测量，不外推全量PR。

**数据 → 画法：** 数据集刻画可用计数横条、互斥组成环形、筛选漏斗/表及同基线headroom分面；明示统计对象和过滤条件，性能倍数不要塞入组成图。

</details>

<a id="lmsysdojo-f5"></a>
## 原图卡：LMSysDojo F5：固定分析与整管线重跑的组内波动分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种gap analysis的实心整管线/空心固定analysis，横轴log E2E speedup spread，ticks为中位数](../experimental/assets/arxiv-2026-lmsysdojo-F5.png)](../experimental/assets/arxiv-2026-lmsysdojo-F5.png)

**F5，物理 p7，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f5) · [原文](https://arxiv.org/pdf/2612.31405v1#page=7)。

**先看图：** 0.067与0.010是速度比吗？平方后中位数波动减少97–98%能否当成方差估计？

<details><summary>核对答案与选图建议</summary>

§3–4/F5：点是item内重跑log E2E speedup的spread，横轴是spread尺度（非加速倍数），固定分析vs整管线两对；gap 0.067→0.010、structured 0.072→0.012，中位数平方比下降约97–98%。这是平方中位spread的比较，不是直接对全体样本方差、吞吐或平均性能的估计。固定analysis另重复implementer；提示分析对结果波动影响大，并非冻结任意分析就保证更快。

**数据 → 画法：** 两因素重跑用同尺度点分布及中值标线；说明log指标、重跑粒度和统计定义，避免把平方中位数当普通方差或性能收益。

</details>

<a id="lmsysdojo-f7"></a>
## 原图卡：LMSysDojo F7：交付patch、可学习组与同实现者归一化收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上部两种未训练rollout诊断，下部相同Opus实现者的held-out normalized gain](../experimental/assets/arxiv-2026-lmsysdojo-F7.png)](../experimental/assets/arxiv-2026-lmsysdojo-F7.png)

**F7，物理 p8，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f7) · [原文](https://arxiv.org/pdf/2612.31405v1#page=8)。

**先看图：** 5.6%→64%是否同模型同任务预算的受控消融？0/67%代表正确patch比例吗？

<details><summary>核对答案与选图建议</summary>

§4/F7：top为不同untrained setup：Qwen3.8-27B whole solver与Qwen3.5-9B analyzer+Opus5 implementer，模型、任务、预算、覆盖不同；patch交付5.6/64%，具有组内reward spread的rollout 0/67%，后者不是正确patch率。下部同Opus5 implementer与同benchmark protocol，K=1，Qwen3.5-9B analyzer收益1.5% vs Opus5 analyzer 55–62%；normalized gain=(patch speedup−1)/(expert speedup−1)，不是直接加速百分比。

**数据 → 画法：** 比较训练瓶颈要按成功交付、有效学习信号与独立同设置性能三面板分开；若设置不同明确非受控，不把不同百分比相减。

</details>

<a id="lmsysdojo-f8"></a>
## 原图卡：LMSysDojo F8：候选数量、oracle选择余量与检查筛选结果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![70 held-out items E2E，K扫描，mean/pick/oracle点及stopped/pass小提琴](../experimental/assets/arxiv-2026-lmsysdojo-F8.png)](../experimental/assets/arxiv-2026-lmsysdojo-F8.png)

**F8，物理 p11，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f8) · [原文](https://arxiv.org/pdf/2612.31405v1#page=11)。

**先看图：** 76.9%是否代表端到端平均快76.9%？oracle能否作为无需测量的可部署策略？

<details><summary>核对答案与选图建议</summary>

§5/F8覆盖两个held-out split共70项。normalized gain相对专家增益=(patch speedup−1)/(expert speedup−1)，100%匹配专家，正文按item截顶300%；K=10 iterative pick为76.9%，structured 73.7%，gap 68.3%，vanilla+ranker61.6%，无选择信号59.1%。post-hoc best-of-ten oracle使用已测结果，不能在只测一条的部署中直接选择。(c) checks拒绝48%/通过52%，已交付测量分析的group geometric mean 1.22×/1.78× E2E speedup，另一分母；筛选相关性不证明检查本身使任意候选加速。

**数据 → 画法：** 候选选择研究把采样预算、随机池均值、可部署预测pick与后验oracle画清，另以组内分布验证筛选；归一化gain与绝对倍速不同面板。

</details>

<a id="lmsysdojo-f9"></a>
## 原图卡：LMSysDojo F9：按数据分割及指标分面的候选质量—选择余量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![dev/pre/post三个面板，E2E、TTFT、ITL、TPS、RPS；颜色方法、点/带/三角/箭头/空圆各异](../experimental/assets/arxiv-2026-lmsysdojo-F9.png)](../experimental/assets/arxiv-2026-lmsysdojo-F9.png)

**F9，物理 p12，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f9) · [原文](https://arxiv.org/pdf/2612.31405v1#page=12)。

**先看图：** 阴影带是95%置信区间吗？三个面板的纵轴相同吗？

<details><summary>核对答案与选图建议</summary>

§5/F9：K=10，dev30、held-out pre35、post35，各指标normalized gain相对同item专家增益。实心点单分析pool mean、±1个within-item SD带（不是均值CI）、三角预测选中pick、箭头iterative pick、空圆已测十项后验oracle。三面板轴域不同（约40–180、30–100、20–140%）；必须读值而非比较像素高度。结构+并行在held-out 9/10指标×split优于未结构化，迭代pick并非每一格都最好。

**数据 → 画法：** 分面点带图区分候选池质量、内部波动、可执行选择和后验上限；明确标准差与置信区间不同，轴域一致更适合跨面板直接比较。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f10"></a>
## 原图卡：LMSysDojo F10：预测与交付实测E2E速度的对数散点验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分割双对数散点、两类分析、Theil–Sen拟合、y=x理想对角线，Spearman ρ及bootstrap CI](../experimental/assets/arxiv-2026-lmsysdojo-F10.png)](../experimental/assets/arxiv-2026-lmsysdojo-F10.png)

**F10，物理 p12，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f10) · [原文](https://arxiv.org/pdf/2612.31405v1#page=12)。

**先看图：** ρ=0.85是否表示85%预测值准确？一个点对应一条候选还是一个item？

<details><summary>核对答案与选图建议</summary>

§5/F10：每个点为一个item中成功交付并实测的分析预测/实测E2E speedup几何平均，非逐候选点；log-log实线为对log speedup的稳健Theil–Sen拟合，虚线y=x是完美一致参考。held-out Spearman ρ 0.70–0.85、95% bootstrap CI（如post gap 0.85[0.68,0.94]，structured 0.82[0.62,0.92]）。秩相关衡量排序，不等于绝对误差或校准；点偏离对角线仍可能高相关。论文另外统计item内差异超过噪声的候选对排序正确65–76%，不等于此item级ρ。

**数据 → 画法：** 预测验证必须同时保留真实值、预测值、理想一致线、拟合及独立误差/排序指标，标清点的聚合粒度与被排除的失败候选。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f11"></a>
## 原图卡：LMSysDojo F11：分析候选预算扩展到50并对照专家水平

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![post-cutoff n35，K=1/10/20/30/40/50，三策略normalized gain，100%专家线](../experimental/assets/arxiv-2026-lmsysdojo-F11.png)](../experimental/assets/arxiv-2026-lmsysdojo-F11.png)

**F11，物理 p13，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f11) · [原文](https://arxiv.org/pdf/2612.31405v1#page=13)。

**先看图：** K=50达到103.8%是否代表实测速度为专家的1.038×？为何不能理解为没有增加计算成本？

<details><summary>核对答案与选图建议</summary>

§5/F11：held-out post-cutoff35项，每个K取随机排列的前K分析，只实现/测量预测最高的一个winner，三个shuffle平均；iterative K为并行tracks、每track最多3次重试。normalized gain=(patch speedup−1)/(expert speedup−1)，100%为专家增益，K40 iterative101.9%、K50 103.8%，不是绝对速度比；K20约94%，20–30增益开始变缓。目标部署测量数未随K增长，但analysis tokens、模型时间和审计工作增加；未经审计估计的optimizer curse风险增加。

**数据 → 画法：** 预算扩展图标出单位（分析track而非GPU数）、重复聚合、固定测量预算、基线线；同时说明扩展前端计算成本，不能用检测收益替代成本证据。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f12"></a>
## 原图卡：LMSysDojo F12：分析RL训练奖励与训练rollout收益双轴曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![200 gradient steps，左轴clipped median log speedup reward，右轴normalized gain](../experimental/assets/arxiv-2026-lmsysdojo-F12.png)](../experimental/assets/arxiv-2026-lmsysdojo-F12.png)

**F12，物理 p13，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f12) · [原文](https://arxiv.org/pdf/2612.31405v1#page=13)。

**先看图：** 两条曲线是否使用同一单位/同一数据集？训练reward是预测值、留出泛化还是实测信号？

<details><summary>核对答案与选图建议</summary>

§4–5/F12：Qwen3.5-9B analyzer用GRPO，100个单GPU corpus items，和LMSysDojo-100不重叠；每item8分析、frozen Opus5 implementer。reward是有效性/忠实实现门槛下E2E、TTFT、ITL相对baseline log speedup的clipped median，不包含预测gain；200优化器更新，reward约0.01→0.046，训练rollout normalized gain约6%→15%（专家收益分母）。这是训练轨迹，不能直接报held-out效果；论文表3另报告K1 1.5→4.1%、K8 7.4→16.3% held-out。双轴斜率及交点不能证明两指标等价。

**数据 → 画法：** 双轴进度图标清轴及颜色、训练/留出集、更新单位和指标分母；另给held-out评估，最好用独立小图避免视觉相关误读。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f13"></a>
## 原图卡：LMSysDojo F13：语料季度规模与配置分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![季度堆叠柱及GPU数、模型规模、模型类型、首声明指标、输入、负载、主题的横向条图](../experimental/assets/arxiv-2026-lmsysdojo-F13.png)](../experimental/assets/arxiv-2026-lmsysdojo-F13.png)

**F13，物理 p21，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f13) · [原文](https://arxiv.org/pdf/2612.31405v1#page=21)。

**先看图：** 黑色benchmark段是不是另一组额外新增的setup？声明指标占比是实际速度吗？

<details><summary>核对答案与选图建议</summary>

附录A.3/F13：900个符合条件的PR setup，按fix合并季度计数，黑段标记其中100个benchmark items；时间截点2026-05-01。底部每组是语料配置或标签的占比而非实测性能，如单GPU 64%、4–10B 53%、closed loop 92%；declared metric是PR声明的首项指标，不等于复测E2E分布。与F15不同，F13分母是900个语料对象，非100项基准。

**数据 → 画法：** 用堆叠计数柱讲采样时间与子集，用同基数的横向条讲类别分布；分别标明子集、分母和标签是否可重叠。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f14"></a>
## 原图卡：LMSysDojo F14：候选筛选增益分布与镜像负对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![语料及基准的分布、对数尺度镜像负对照、阈值扫描](../experimental/assets/arxiv-2026-lmsysdojo-F14.png)](../experimental/assets/arxiv-2026-lmsysdojo-F14.png)

**F14，物理 p22，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f14) · [原文](https://arxiv.org/pdf/2612.31405v1#page=22)。

**先看图：** 1.075×是否意味着每个实验的误差都不超过7.5%？左图两组测量口径完全相同吗？

<details><summary>核对答案与选图建议</summary>

附录A.3/F14：(a) 900语料以各自声明指标计，与100 benchmark的E2E速度提升分布并排，语料中位1.09×、benchmark E2E中位1.43×，不应解释为同一批任务的前后提升。(b) 语料慢于baseline的71个setup将小于1的速度比镜像成倒数，和对数轴上的正向分布比较。(c) 分指标汇总阈值t下N(g<1/t)/N(g>t)，是镜像负对照比率，不是真值已知的逐项错误率。1.075×是基准纳入规则，不是逐项误差界或置信区间。

**数据 → 画法：** 阈值选择不仅画门槛线，还给负对照分布及阈值敏感性；注明替代统计量含义及不同样本、指标分母。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f15"></a>
## 原图卡：LMSysDojo F15：三组数据划分的九种构成百分比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3×3多面板100%堆叠条，dev/pre/post，engine、GPU、规模、类型、workload、瓶颈、data、load、topic](../experimental/assets/arxiv-2026-lmsysdojo-F15.png)](../experimental/assets/arxiv-2026-lmsysdojo-F15.png)

**F15，物理 p24，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f15) · [原文](https://arxiv.org/pdf/2612.31405v1#page=24)。

**先看图：** 每条总长相同，所以三组任务数量相等吗？某一颜色跨面板是否表示相同含义？

<details><summary>核对答案与选图建议</summary>

附录A.4/F15：dev30、held-out pre35、post35，每条以本split任务为分母100%，九个独立分类各有图例。engine中pre vLLM约94%而post约63%；并非同样数量或同一批任务。GPU数量、模型类型、瓶颈和负载分别描述不同维度，不能相加或由边际分布推断联合概率。topic取自item名称；时间切分减少但不能排除先前接触。

**数据 → 画法：** 用100%堆叠小多图比较多维构成而不是绝对规模；同时呈现每组n，各色只在对应面板内复用，必要时补联合列联表。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f16"></a>
## 原图卡：LMSysDojo F16：专家收益分位跨度与代码改动规模

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左五指标分割第10–90百分位及几何均值，右文件数和行数箱体](../experimental/assets/arxiv-2026-lmsysdojo-F16.png)](../experimental/assets/arxiv-2026-lmsysdojo-F16.png)

**F16，物理 p24，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f16) · [原文](https://arxiv.org/pdf/2612.31405v1#page=24)。

**先看图：** 三个面板的区间含义是否一致？右图中位数能直接解释左图速度提升吗？

<details><summary>核对答案与选图建议</summary>

附录A.4/F16：左图log speedup轴，每指标、每split显示第10–90百分位范围及几何均值刻线，参考1×；右两图箱体为IQR，须线为10–90百分位，文件数和改动行数为规模统计，中位数分别约3/4/4文件及144.5/100/212行。dev30、pre35、post35；不是置信区间，也未呈现同item的收益—改动量对应点，不能推因果或关联。

**数据 → 画法：** 并列分布对照时在每个面板标清中心统计、区间定义和对数轴；若想论证改动规模和收益相关，另画逐item配对散点。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f20"></a>
## 原图卡：LMSysDojo F20：阶段平均耗时与条件分布并列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上方各资源平均耗时堆叠条；下方各阶段中位数、IQR、p10–p90及样本数](../experimental/assets/arxiv-2026-lmsysdojo-F20.png)](../experimental/assets/arxiv-2026-lmsysdojo-F20.png)

**F20，物理 p33，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f20) · [原文](https://arxiv.org/pdf/2612.31405v1#page=33)。

**先看图：** 上方42分钟是否等于下方11个中位数之和？为何探针阶段n=780而分析n=4242？

<details><summary>核对答案与选图建议</summary>

附录C.3/F20：稳态10小时4242个分析，上图分母统一为4242，未到阶段计0；模型分析约19.9分钟，构建约4.8分钟。下图每阶段仅对应到达该阶段的对象，GPU探针780、实际测量2572，分析4242。已测rollout端到端中位42.4分钟，p10–p90为32.2–62.8，不能由各条件中位数相加求得。

**数据 → 画法：** 同时用共同分母的阶段均值堆叠条说明总体成本、条件箱线展示分布与覆盖率；将端到端统计独立报告。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f21"></a>
## 原图卡：LMSysDojo F21：流水线实时快照与六小时队列变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![顶部各阶段当前计数、左下缓冲组数及训练步骤、右下按组排列的rollout状态](../experimental/assets/arxiv-2026-lmsysdojo-F21.png)](../experimental/assets/arxiv-2026-lmsysdojo-F21.png)

**F21，物理 p34，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f21) · [原文](https://arxiv.org/pdf/2612.31405v1#page=34)。

**先看图：** 同一时刻stage计数与六小时轨迹能拼成一条单rollout的时序吗？每格表示GPU还是rollout？

<details><summary>核对答案与选图建议</summary>

附录C.2–C.3/F21：(a) 同一时刻快照含238分析运行、418排队、46构建、17等待或测量、11组缓冲、训练step75，策略服务step74；(b) 六小时组数轨迹和训练步、重试、最少8个有效组门槛；(c) 同(a)时刻110组，11完成、52处理中、47排队，每小块一个rollout（每组8），颜色阶段而非GPU。训练组增加可能表明trainer限制，等待有效组则可能是rollout限制；不像硬件拓扑，不能从单次快照证明长期瓶颈。

**数据 → 画法：** 排队系统用同一时刻流程快照、跨时段队列曲线、离散任务状态矩阵对读，标清状态对象和时钟，不用算法流程图替代实测证据。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f22"></a>
## 原图卡：LMSysDojo F22：异步训练吞吐及局部机制异量纲收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左每小时有reward spread的训练组数，右各机制针对各自指标的对数倍数条](../experimental/assets/arxiv-2026-lmsysdojo-F22.png)](../experimental/assets/arxiv-2026-lmsysdojo-F22.png)

**F22，物理 p34，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f22) · [原文](https://arxiv.org/pdf/2612.31405v1#page=34)。

**先看图：** 4.7×是硬件同负载的实测加速吗？右侧所有倍数能相乘得到左侧4.7×吗？

<details><summary>核对答案与选图建议</summary>

附录C.3/F22：最终异步弹性方案29.7组/h，比较6.2组/h为用最终配置各阶段实测持续时间计算的同步循环（相同20分钟straggler截止），不是另一次完整同步执行实测；中间12、26组/h均1 trainer/1 server，最后1+2e trainers/1+1e servers，e为借入pool节点。右侧3.5× batches/h、5.1× downtime saving、23× GPU-min saving等量纲与参考不同，不能相乘或相加推出总吞吐。

**数据 → 画法：** 并列端到端吞吐和局部机制比值时，注明硬件资源、基线实测或计算、每个比值的独立分母；禁止直接乘局部加速。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f23"></a>
## 原图卡：LMSysDojo F23：训练会话负载的四面板轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![200 gradient steps，输出token、输入token、轮数、交付分析字符中位数，各自轴域](../experimental/assets/arxiv-2026-lmsysdojo-F23.png)](../experimental/assets/arxiv-2026-lmsysdojo-F23.png)

**F23，物理 p35，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f23) · [原文](https://arxiv.org/pdf/2612.31405v1#page=35)。

**先看图：** 训练后期字符数下降是否证明模型推理成本变低？四个子图能用视觉斜率直接对照吗？

<details><summary>核对答案与选图建议</summary>

附录C.4/F23：每优化器步的训练会话中位数，末60步输出约55–60k（初期约33k），轮数约140–170（初期约105）；输入为读入prompt tokens，可受上下文重用和多轮影响，字符为交付analysis文本长度。不同单位及轴域，字符下降不意味着总token或时间下降；轨迹沿保留训练lineage，非完整独立重复，也非held-out泛化。

**数据 → 画法：** 同阶段多指标用共享横轴小多图、独立纵轴和统计量说明，相对趋势不能替代绝对耗时、吞吐及独立留出评价。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f24"></a>
## 原图卡：LMSysDojo F24：各split候选预算与选择曲线的三种口径

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![dev/pre/post三分面，色区分分析方法，实线期望选择、浅线run order选择、点划线不选择](../experimental/assets/arxiv-2026-lmsysdojo-F24.png)](../experimental/assets/arxiv-2026-lmsysdojo-F24.png)

**F24，物理 p36，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f24) · [原文](https://arxiv.org/pdf/2612.31405v1#page=36)。

**先看图：** 实线与浅线是否是两次不同的训练？为什么vanilla没有selector？

<details><summary>核对答案与选图建议</summary>

附录D.1/F24：同一批原始分析，K=1–10，实线对K候选抽取的组合做期望选择，浅线按既定run order依次加入选最高预测，点划线是前K次运行均值、不做选择；vanilla没有预测因此无selector。dev30用于调参，held-out pre/post各35，图面纵轴区间不同（dev60–110，pre50–75，post50–85），K10 structured expected pick为104.9/70.7/77.3%专家归一化增益；不是实际速度值。

**数据 → 画法：** 同样本预算图可并列期望选择、单次序列和不筛选对照，标清抽样方案与数据划分，保持跨分面数值而非像素对照。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f25"></a>
## 原图卡：LMSysDojo F25：成对显著性矩阵把效果值和p值分三角显示

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个5×5矩阵，主对角方法值、上三角未校正p值、下三角差值百分点](../experimental/assets/arxiv-2026-lmsysdojo-F25.png)](../experimental/assets/arxiv-2026-lmsysdojo-F25.png)

**F25，物理 p36，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f25) · [原文](https://arxiv.org/pdf/2612.31405v1#page=36)。

**先看图：** p=0.003是否等于0.3%的性能差？右下两种并行方法差5.3点是否已证明显著？

<details><summary>核对答案与选图建议</summary>

附录D.1/F25：K10 E2E，dev30、pre35、post35、合并held-out70；配对单位是同item的差异，sign-flip permutation。主对角是各策略专家归一化增益百分比，上三角p未作多重检验校正，下三角为百分点差。合并held-out structured+parallel 73.7对gap+parallel 68.3，差5.3点（未四舍五入数据），p=0.248；不能以差值正负宣称显著。合并不是简单把两个p值平均。

**数据 → 画法：** 成对矩阵同时展示差值、中心值、显著性，但分区标注三种量及配对单元、多重比较处理，不用色深代替实际效应。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f26"></a>
## 原图卡：LMSysDojo F26：条件模型拟合迁移与有符号残差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三split双层小图，实线实测候选选择曲线，点线Eq5预测，下层预测减观察值和RMS](../experimental/assets/arxiv-2026-lmsysdojo-F26.png)](../experimental/assets/arxiv-2026-lmsysdojo-F26.png)

**F26，物理 p39，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f26) · [原文](https://arxiv.org/pdf/2612.31405v1#page=39)。

**先看图：** held-out模型RMS 1.1点是否证明能预测未运行新任务的结果？

<details><summary>核对答案与选图建议</summary>

附录D.3/F26：只在dev30拟合rho_A，迁移至pre/post35；每split的实测候选池仍提供mu_A/sigma_A。因此验证的是给定已测候选池的选择响应，而非预测未知池或无需测量。structured pre/post RMS为1.1/2.3百分点，free-form为3.8/0.8；dev自身4.5/5.6。残差是预测减观察，便于识别高K结构化曲线预测偏低；不是RMS speedup比或逐item误差。

**数据 → 画法：** 条件模型验证同时画曲线和有符号残差，列出拟合参数与留出时仍需测得的输入，防止把条件拟合误当端到端预测。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f27"></a>
## 原图卡：LMSysDojo F27：证据来源权重、准确性、排序和失败的六联诊断

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三指标权重堆叠、逐claim排序、准确率/失败率趋势及相关性和假设错误分组](../experimental/assets/arxiv-2026-lmsysdojo-F27.png)](../experimental/assets/arxiv-2026-lmsysdojo-F27.png)

**F27，物理 p40，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f27) · [原文](https://arxiv.org/pdf/2612.31405v1#page=40)。

**先看图：** 未声明字面量权重58%是否意味着它贡献58%的加速？误差棒能直接用于确认独立任务因果吗？

<details><summary>核对答案与选图建议</summary>

附录D.4/F27：1000 structured submissions，848 traceable E2E claims，无声明字面量平均敏感度权重58%（上方E2E全体含does not run分组unaccounted49%），21% traceable claims profiles权重为0。敏感度说明预测对输入的依赖，不等于输入贡献的实测speedup。profile组秩相关0.52/0.52/0.67；重错误假设（最大权重≥0.5）1.20× vs 无错误1.42×，p=.013；图95% bootstrap interval，作者指出忽略item内attempt聚类，探索性，非因果干预证据。

**数据 → 画法：** 诊断组合图把覆盖、权重、精度、排序、失败、结果区分开；即使误差棒为95%区间，也应标明聚类及统计单位限制。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f28"></a>
## 原图卡：LMSysDojo F28：有反馈重试的选择增益与原候选池均值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三split四种检查策略，实线反馈选择，点划线原池的通过集合均值](../experimental/assets/arxiv-2026-lmsysdojo-F28.png)](../experimental/assets/arxiv-2026-lmsysdojo-F28.png)

**F28，物理 p41，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f28) · [原文](https://arxiv.org/pdf/2612.31405v1#page=41)。

**先看图：** 实线与点划线的差就是检查本身对原分析的提升吗？

<details><summary>核对答案与选图建议</summary>

附录B.2/D.4/F28：实线为每个track若被停止最多重试三次后，对K个最终候选取最高预测；点划线均值为原始K分析中通过检查的均匀抽取期望，无通过时退回全部K。两类曲线对应不同候选集合与选择规则，差值不能归因于单独检查。K10双检查实线dev/pre/post 113.5/73.1/82.7%专家增益，原池通过均值92.2/68.3/67.3；无检查实线104.9/70.7/77.3，横跨不同样本轴域。

**数据 → 画法：** 有过滤和重试的系统实验图要拆开原池质量、选择策略和重试产生的新候选，写清空集合回退与额外预算。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="lmsysdojo-f29"></a>
## 原图卡：LMSysDojo F29：分割下的检查通过/停止分布及筛选均值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3×4组图，前三列停止/通过分布与比例，末列原池通过均值K曲线](../experimental/assets/arxiv-2026-lmsysdojo-F29.png)](../experimental/assets/arxiv-2026-lmsysdojo-F29.png)

**F29，物理 p41，arXiv 2612.31405v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lmsysdojo.md#lmsysdojo-f29) · [原文](https://arxiv.org/pdf/2612.31405v1#page=41)。

**先看图：** 停止52%说明检查准确率52%吗？被通过的组一定更快么？

<details><summary>核对答案与选图建议</summary>

附录B.2/D.4/F29：dev30、pre/post35各含10次原始候选；三种检查分别划分原分析而非重试后的最终结果。post双检查停止52%、通过48%，标注1.14×/1.29×为各组的交付E2E增益摘要；达到1.3×的份额17%/44%，仍有停止者很快也有通过者不快，停止率非准确率。右图为K候选均匀取通过集合的预期专家归一化增益，无通过则退回全部；K1和无检查相同，K10 post双检查67.3%，不等于F28含反馈重试的82.7%。

**数据 → 画法：** 过滤器评估用通过/停止分布、比例、阈值达标率和不筛选对照；检查接受集合的选择收益应与重试后性能分开。 对读 [机制图 F19/F30](design-systems-continued-2.md#case-lmsysdojo-fleet-hashing) · [其余原文图入口](../experimental/credits-arxiv-2026-lmsysdojo.md)。

</details>

<a id="vector-cgra-f2"></a>
## 原图卡：Vector-CGRA F2：CPU上不同精度和模型规模的推理时间构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FP32与INT8各3根100%堆叠柱，注意力、分类器、FFN矩阵乘及非线性时间比例](../experimental/assets/parma-ditam-2026-vectorized-cgra-F2.png)](../experimental/assets/parma-ditam-2026-vectorized-cgra-F2.png)

**F2，物理 p6，PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-vectorized-cgra.md#vector-cgra-f2) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=6)。

**先看图：** 柱高都100%是否说明不同模型用时相等？这个分解是否测得CGRA上的硬件开销？

<details><summary>核对答案与选图建议</summary>

§4.1/F2：作者在AMD Ryzen 3 5300U单线程CPU上对15M、42M、110M Llama2及对应INT8量化版本作时间profiling。每根柱以该设置的推理总时间归一化，不是固定秒数，也不是算术操作数或CGRA实测。随着模型增大FFN所占比例增大、非线性占比降低是图在此CPU条件下的观察；不能推导CGRA上的绝对时间变化。

**数据 → 画法：** 使用100%堆叠柱表示时间份额，分面区分精度；注明每个百分比的分母、测量设备和实际规模，若要说明总体速度再画绝对时间。

</details>

<a id="vector-cgra-f4"></a>
## 原图卡：Vector-CGRA F4：解析模型与RTL执行的目标周期对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FP32和INT8两个面板，向量4/8/16，建模与RTL周期成对柱](../experimental/assets/parma-ditam-2026-vectorized-cgra-F4.png)](../experimental/assets/parma-ditam-2026-vectorized-cgra-F4.png)

**F4，物理 p10，PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-vectorized-cgra.md#vector-cgra-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=10)。

**先看图：** 纵轴下界约2×10^8而不是0，视觉柱差能直接换算加速比吗？Qvec与Vec是否只改变数据精度？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2/Table 2：42M Llama2完整生成一个token的步骤；比较同一配置的解析模型与RTL执行周期，正文最大误差FP32 1.3%、INT8 1.5%，§4.3另报包括小基准及完整模型的平均0.9%、最大2.5%，不是同一统计范围。FP32 Vec 配VFPU，Qvec配VMUL，网格大小随向量宽度变化。轴非零起点，应读数计算比值；RTL周期是模拟，不是实机耗时，图中未显示Baseline。

**数据 → 画法：** 用相同配置成对比较目标周期；轴若截断须明显标注且不把柱高相对差当真实比值，分开写全量验证与子集误差口径，并标清参考是RTL。

</details>

<a id="vector-cgra-f5"></a>
## 原图卡：Vector-CGRA F5：综合后功耗与面积的绝对量和组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Vec4/Vec8/Qvec4/Qvec8，功耗mW及面积mm²双面板，堆叠段内百分比](../experimental/assets/parma-ditam-2026-vectorized-cgra-F5.png)](../experimental/assets/parma-ditam-2026-vectorized-cgra-F5.png)

**F5，物理 p11，PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2026-vectorized-cgra.md#vector-cgra-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=11)。

**先看图：** Qvec8 NoC面积占比72.6%能否说明其NoC绝对面积超过Vec8？柱高和内部百分比是什么量？

<details><summary>核对答案与选图建议</summary>

§5.3/F5：仅选Vec4、Vec8、Qvec4、Qvec8进行GF22nm、200MHz综合；功耗由门级仿真切换活动用PrimeTime估算，面积由Design Compiler综合结果获得。总柱为mW或mm²，内部数值是该配置的总功耗或总面积内的分量占比。比例上升既可能与分子增加也可能与其他部分缩小有关，绝对分量需按实际总量×占比比较。该图不直接提供每token能量、实测芯片功耗或所有向量配置。

**数据 → 画法：** 将绝对堆叠量与比例标注结合，分面分清单位与分母；综合估算明确工艺、频率、活动数据来源和被筛掉的配置，不将较小功耗直接解释为较小能量。

</details>
