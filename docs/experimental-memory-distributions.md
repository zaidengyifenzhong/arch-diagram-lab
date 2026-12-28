# 访存分布与概率式实时约束

[实验图鉴总览](experimental-figures.md) · [异构内存放置](experimental-memory-placement.md)

单次读事务延迟和整应用运行时间是不同随机变量。先确认分箱、概率分母及采样时钟，再核对理论目标、实测分布与调控策略。

<a id="mldd-regulator-f5"></a>
## 原图卡：MLDD-Regulator F5：先验证建模假设，再检验调控收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![隔离与争用两条件下四任务的LLC miss计数和估算compute time](../experimental/assets/ecrts-2023-mlddr-F5.png)](../experimental/assets/ecrts-2023-mlddr-F5.png)

**F5，物理 p14，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=14)。

**先看图：** 为何两面板单位不同？柱高度相近能否说明争用没有使应用运行时间变长？

<details><summary>核对答案与选图建议</summary>

§7.3/F5：a为100次运行平均LLC miss总数，作者称隔离/争用平均差<1%；b为测得的最坏执行时间E减读事务总延迟L后的C=E−L，平均差<1.8%，不是直接观测到的独立计算阶段。对该平台及四负载，这支持缓存分区和计算/读延迟相加的近似，但不能说明总E相同；§7.2的独立同分布检验另见Table 2，有失败情形，不能由F5证明所有假设。

**数据 → 画法：** 建模验证把计数与残差时间分两个面板，明确平均或最坏值、采样范围和计算公式。

</details>

<a id="mldd-regulator-f6"></a>
## 原图卡：MLDD-Regulator F6：同一应用访存延迟PMF的分布偏移

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![disparity独占与争用时8个读请求延迟箱的概率柱](../experimental/assets/ecrts-2023-mlddr-F6.png)](../experimental/assets/ecrts-2023-mlddr-F6.png)

**F6，物理 p16，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=16)。

**先看图：** 为什么横轴最后280到2000的间隔画得和40周期箱一样宽？是否可以把面积看成概率密度？

<details><summary>核对答案与选图建议</summary>

§6.1/7.3：ZCU102 APM以RT core AXI ID过滤读事务；8箱0–40、41–80、…、241–280、281–2000，柱高为箱内事务数/全部观测读事务数。isolated多数≤80周期，contended三NRT MemBomb并行时多数41–160周期。横轴是类别式区间边界、末箱更宽，面积不是连续概率密度；周期取APM全局533.5MHz计数基准，并非1.2GHz CPU周期。单事务PMF不是100次程序运行时间分布。

**数据 → 画法：** 固定区间、概率归一化分母与时钟域后比较两分布；不等宽的末箱必须标注，不能从等宽柱面积推导密度。

</details>

<a id="mldd-regulator-f7"></a>
## 原图卡：MLDD-Regulator F7：改变分箱宽度，不等于硬件更快

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![争用条件下75周期分箱的读请求延迟概率柱](../experimental/assets/ecrts-2023-mlddr-F7.png)](../experimental/assets/ecrts-2023-mlddr-F7.png)

**F7，物理 p16，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=16)。

**先看图：** F7峰值高于F6b，能否说明争用更重或平均时延更低？

<details><summary>核对答案与选图建议</summary>

§7.4.3：同一争用配置改用75周期箱，原40周期配置见F6b。更宽箱将不同延迟合并，峰值和形状随量化改变；作者指出375周期以上几乎空箱，因而选择40周期与末箱2000上界。没有更改硬件或调控算法的对照，不能据峰值判断平均或尾部变好；需在共同区间或原始逐请求样本上比较。

**数据 → 画法：** 直方图参数敏感性应另画，明确所改变的是bin size；跨图比较前统一区间与观测分母。

</details>

<a id="mldd-regulator-f9"></a>
## 原图卡：MLDD-Regulator F9：概率门限与程序实际执行时间的对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两目标下预期离散 bell 曲线、实测分布柱与多个α阈值线](../experimental/assets/ecrts-2023-mlddr-F9.png)](../experimental/assets/ecrts-2023-mlddr-F9.png)

**F9，物理 p18，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=18)。

**先看图：** 虚线和实线各是什么？α=0.01表示0.01%还是1%？这里的横轴还是逐访存周期吗？

<details><summary>核对答案与选图建议</summary>

§7.5/F9：与F8a同组disparity+三NRT MemBomb，横轴是整任务Execution time(ms)，预期离散分布由模型计算、柱为实际运行样本。作者用α=0.01、0.3、0.7、0.99，即概率比例；分别对应预期/实际分布的阈值，以虚线/实线表示，作者报告各点Ereg<Ē。固定分布的分位点对读不能替代独立重复控制实验或保证全部未来样本；100次运行难以单独证明0.1%尾概率，理论目标还依赖§3假设。

**数据 → 画法：** 将目标概率门限、模型曲线与经验分布并置，标出分母和样本数；不要把少量观测中的零违约解释为极低尾概率已充分测量。

</details>

<a id="mldd-regulator-f10"></a>
## 原图卡：MLDD-Regulator F10：从逐请求PMF转CDF的参考门限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![隔离蓝、争用橙与目标绿的读请求延迟CDF](../experimental/assets/ecrts-2023-mlddr-F10.png)](../experimental/assets/ecrts-2023-mlddr-F10.png)

**F10，物理 p18，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=18)。

**先看图：** 绿色CDF是开启调控后的实测曲线吗？F10与F6能直接核对哪类数据？

<details><summary>核对答案与选图建议</summary>

§7.5/F10：蓝、橙CDF由F6隔离/争用PMF累计得到；绿为F8a第一个目标执行时间3755ms对应的参考CDF（规则使用每个bin上的阈值），不是开启调控后的实际逐请求CDF。参考介于两观测包络，横轴是读事务延迟周期，与F9运行时间ms不同；末箱边界2000远于280，不将横距当连续时间轴。

**数据 → 画法：** CDF图标记实测与参考，保持逐事务的定义与分箱一致；从PMF到CDF需明确累计方向及端点。

</details>

<a id="mldd-regulator-f11"></a>
## 原图卡：MLDD-Regulator F11：平均读访存延迟与NRT调控比例双轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种运行设置的逐时间平均读延迟线和两种目标的调控百分比虚线](../experimental/assets/ecrts-2023-mlddr-F11.png)](../experimental/assets/ecrts-2023-mlddr-F11.png)

**F11，物理 p19，ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-mlddr.md#mldd-regulator-f11) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=19)。

**先看图：** 右轴百分比是否为带宽下降率？这组曲线能否当作100次运行平均？

<details><summary>核对答案与选图建议</summary>

§7.6/F11：左轴读总延迟/读事务总数，按1ms间隔测量；右轴NRT被暂停的调控间隔比例。作者选100次运行中最大观测E的运行（而非跨运行平均），两个目标的观测最大E为3714/4037ms，平均读延迟约70/90周期，调控比例从75%降至50%。右轴不是吞吐损失或整个应用平均CPU利用率，且各设置运行时长不同，不宜在未匹配末端时刻比较终点。Table 3单独在RT slowdown=1.03时比较NRT slowdown。

**数据 → 画法：** 双轴线图明确每条线的指标、时间窗与观测场景，至少区分平均读延迟、墙钟运行时长和被暂停的间隔比例。

</details>
