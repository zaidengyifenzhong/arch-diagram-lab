# 专用硬件、封装与系统性能

[实验图鉴首页](experimental-figures.md) · [按数据选图](experimental-selection.md#choose-by-data)

<a id="mocha-f4"></a>
## 原图卡：MOCHA F4：封装×工序的制造碳绝对堆叠柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种封装各DoD DoW WoW子组的逻辑、DRAM、混合键合及平面RE碳排放](../experimental/assets/arxiv-2026-mocha-F4.png)](../experimental/assets/arxiv-2026-mocha-F4.png)

**F4，物理 p6，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f4) · [原文](https://arxiv.org/pdf/2612.22383v1#page=6)。

**先看图：** 3D chiplet是否在所有封装和工序上都降低每个组成项？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2 每柱为估计每封装芯片的总embodied kg CO2e，非百分比。假设键合良率0.95、台湾电网583 g CO2e/kWh、N5逻辑与1γ DRAM。相同工序3D chiplet相对monolithic最多降39.8%，较小die良率高；DoD有利低die良率，WoW适合高die良率。CoWoS和EMIB的平面制造开销平均71.5与45.1kg。降低总量不表示每组成项都下降。

**数据 → 画法：** 多因子分类使用同一组序和固定堆叠图例，纵轴写每芯片绝对排放量，明确工艺假设；不与运行功率相加。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>

<a id="mocha-f5"></a>
## 原图卡：MOCHA F5：不同推理阶段功率与延迟双轴图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![总阶段、prefill、decode的三项功率堆叠柱与红色归一化延迟点线](../experimental/assets/arxiv-2026-mocha-F5.png)](../experimental/assets/arxiv-2026-mocha-F5.png)

**F5，物理 p6，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f5) · [原文](https://arxiv.org/pdf/2612.22383v1#page=6)。

**先看图：** 3D chiplet功率最低是否等价于耗能和碳排最低？

<details><summary>核对答案与选图建议</summary>

§4.3 每柱W，纹理区分compute/DRAM/NoC，封装用颜色；红折线读右侧正常化latency。总场景3D chiplet功率低43.5%，但延迟高80.4%；能量要按同一执行区间积分，运行碳还乘碳强度。prefill偏计算，decode偏内存，NoC相对功率上升。不同阶段功率不能直接相加，总功率是聚合值而非两柱之和。均为MOCHA模型估计，不是现场功率测量。

**数据 → 画法：** 若必须双轴，轴色与标记一致，阶段明确分隔；能量和延迟不能用两个不同轴的像素高度比较，必要时分面。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>

<a id="mocha-f6"></a>
## 原图卡：MOCHA F6：生命周期碳与延迟的对数等积取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![制造碳主导及运行碳主导两幅双对数散点，绿色最优与红色最差等tCDP线](../experimental/assets/arxiv-2026-mocha-F6.png)](../experimental/assets/arxiv-2026-mocha-F6.png)

**F6，物理 p7，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f6) · [原文](https://arxiv.org/pdf/2612.22383v1#page=7)。

**先看图：** 点在更低功率区域是否一定更优？两场景的碳份额准确是多少？

<details><summary>核对答案与选图建议</summary>

§5 tCDP=芯片总生命周期碳×目标负载执行时间；横轴为归一化delay，纵轴为总碳g CO2e。乘积最小对应偏好左下，等积线不是拟合趋势；仅Llama3 8B单芯片128/128 tokens、DoW假设。F6图注明示制造主导80%、运行主导90%，正文§5却说制造约90%、运行约80%；原文不一致，不能擅自确定唯一数值。排序可读：左3.5D EMIB最优，右monolithic最优。

**数据 → 画法：** 两场景用同一符号映射，明确乘积等值线的定义和单位；图注与实验配置的比例必须一致，否则保留歧义。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>

<a id="mocha-f7"></a>
## 原图卡：MOCHA F7：序列长度改变封装tCDP排序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![短128/128与长768/7168输入输出token两个分面，8B单芯片和405B八芯片各四封装](../experimental/assets/arxiv-2026-mocha-F7.png)](../experimental/assets/arxiv-2026-mocha-F7.png)

**F7，物理 p8，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f7) · [原文](https://arxiv.org/pdf/2612.22383v1#page=8)。

**先看图：** 能否从某个归一化柱直接说405B比8B排放更大？

<details><summary>核对答案与选图建议</summary>

§5.2 两种模型和短长分别比较封装，横向分别单chip 8B和8-chip 405B（TP4 PP2）。各组monolithic标1；不同面板y轴范围明显不同，因此不能用柱像素高度比较绝对tCDP。长序列3D chiplet受带宽限制，monolithic在8B与405B分别最多优势5.28×与2.25×；短序列405B chiplet可降低制造碳。此为制造碳主导场景，不是所有部署的统一结论。

**数据 → 画法：** 对不同负载分面并重申同组基线；如果轴范围不同写清刻度，保持颜色、顺序一致并避免跨组绝对量推断。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>

<a id="mocha-f8"></a>
## 原图卡：MOCHA F8：堆叠高度与制造碳组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1-Hi、2-Hi、4-Hi、8-Hi各四封装的绝对碳分解，红绿星标最高最低](../experimental/assets/arxiv-2026-mocha-F8.png)](../experimental/assets/arxiv-2026-mocha-F8.png)

**F8，物理 p8，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f8) · [原文](https://arxiv.org/pdf/2612.22383v1#page=8)。

**先看图：** 星标代表某一制造阶段碳排最高还是整根柱最高？

<details><summary>核对答案与选图建议</summary>

§5.3 星标表示该DRAM高度下四种封装总制造碳的最高与最低，不是误差条；3D chiplet一直最低。1-/2-Hi的最高CoWoS随4-/8-Hi切为monolithic；良率连乘使深堆叠键合开销上升。横轴虽按1,2,4,8分组，但柱间距离不编码层数比例；模型并未实测各芯片生产碳。

**数据 → 画法：** 层数×设计的分组堆叠柱可以同时比较组成与总量，在组内极值加星标并说明含义；不要把模型参数当误差范围。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>

<a id="mocha-f9"></a>
## 原图卡：MOCHA F9：DRAM堆叠高度与tCDP敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![短/长序列分面，四种封装在1/2/4/8层下的归一化tCDP](../experimental/assets/arxiv-2026-mocha-F9.png)](../experimental/assets/arxiv-2026-mocha-F9.png)

**F9，物理 p8，arXiv 2612.22383v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-mocha.md#mocha-f9) · [原文](https://arxiv.org/pdf/2612.22383v1#page=8)。

**先看图：** 正文以4-Hi为比较基准，图上4-Hi每根柱都等于1吗？

<details><summary>核对答案与选图建议</summary>

§5.3 Llama3 8B单芯片，1/2/4/8层模型带宽分别2.4/4.8/9.6/19.2 TB/s。图中单片1-Hi为1而4-Hi不都为1；正文另用4-Hi作层数变化比较（8-Hi平均恶化54.5%，长序列2-Hi平均改善12.8%），不可把柱直接与1相比得到这些变化率。该结论限所设带宽、制造碳主导与工作负载。

**数据 → 画法：** 参数扫描固定其它条件、并列工作负载，单独说明绘图归一化参考与正文相对变化基准；两者不同时不能共用倍率。 对读 [机制图](design-specialized-continued.md#case-mocha)。

</details>
