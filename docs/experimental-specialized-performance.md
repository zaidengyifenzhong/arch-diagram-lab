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

<a id="unison-f7"></a>
## 原图卡：Unison F7：更新粒度决定同步字节数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按element、64B、256B、4KB、row、2MB及整tensor比较移动字节占完整权重百分比](../experimental/assets/arxiv-2026-unison-F7.png)](../experimental/assets/arxiv-2026-unison-F7.png)

**F7，物理 p8，arXiv 2612.18092v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-unison.md#unison-f7) · [原文](https://arxiv.org/pdf/2612.18092v1#page=8)。

**先看图：** 为什么2MB粒度的搬运字节比例可以超过100%？

<details><summary>核对答案与选图建议</summary>

§4.3 某block含任何变化元素就搬整块；更新分散，element仅0.8%，64B约12.6%（柱标13）、4KB 83%、embedding row 81%、2MB 111%因为几乎所有块dirty且tensor padding至整块。分母为full weights字节；非更新元素比例、延迟或带宽。

**数据 → 画法：** 粒度是离散类别而非连续线性轴；标100%参考线与超过基线的padding，说明变化元素与实际传输粒度不同。 对读 [机制图](design-specialized-continued.md#case-unison)。

</details>

<a id="unison-f8"></a>
## 原图卡：Unison F8：同步时长与完整RL步耗时分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![7B/30B/72B分别dense/sparse，400Gbps与200Gbps基线柱，CXL蓝纹单柱，上同步时长下完整RL步](../experimental/assets/arxiv-2026-unison-F8.png)](../experimental/assets/arxiv-2026-unison-F8.png)

**F8，物理 p10，arXiv 2612.18092v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-unison.md#unison-f8) · [原文](https://arxiv.org/pdf/2612.18092v1#page=10)。

**先看图：** 同步最快的方案是否在72B的完整RL步也最快？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2 三个RL步/运行中位数、两步warm-up后；横向分模型与dense/sparse，纵向同步时间(s)与RL step(s)，不同轴范围。Unison不走NIC，只一柱（不是缺了一个RDMA速率）。72B sparse在400Gbps对AReaL-DTE和RDMA-Store+CS完整RL步分别慢1.26和1.32倍，即使同步快；pool optimizer访问较慢。不能把同步倍率当端到端倍率。

**数据 → 画法：** 将局部阶段指标和端到端上下对齐，保持相同系统顺序、注明不同轴尺度及单柱原因，保留反例而非仅列最大收益。 对读 [机制图](design-specialized-continued.md#case-unison)。

</details>

<a id="unison-f9"></a>
## 原图卡：Unison F9：训练优化逐步消融及局部回退

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![7B与30B trainer-only逐项加入GPU优化器、state in pool、layers from pool和multicast的横条及百分比](../experimental/assets/arxiv-2026-unison-F9.png)](../experimental/assets/arxiv-2026-unison-F9.png)

**F9，物理 p12，arXiv 2612.18092v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-unison.md#unison-f9) · [原文](https://arxiv.org/pdf/2612.18092v1#page=12)。

**先看图：** 最终每个百分数是相对FSDP2起点还是紧邻配置？

<details><summary>核对答案与选图建议</summary>

§5.4 trainer alone，training step为前向、反向及optimizer。百分比相对紧邻上一配置，GPU optimizer使时间降40–65%，state进pool增16–23%，layer/gather经pool增12–37%，最后multicast降14–17%。同模型相同NIC基线逐步变化；不能简单相加百分比或将训练耗时当weight sync。最终蓝柱无NIC依赖。

**数据 → 画法：** 逐步变化的消融表用绝对秒数加相邻变化率，编号每项并保留负优化，区分累积效果和单项变化。 对读 [机制图](design-specialized-continued.md#case-unison)。

</details>

<a id="unison-f10"></a>
## 原图卡：Unison F10：rollout重启和训练停顿事件对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上下时间轴对齐，rollout worker数阶梯及trainer stall的离散同步点，停止与恢复标记](../experimental/assets/arxiv-2026-unison-F10.png)](../experimental/assets/arxiv-2026-unison-F10.png)

**F10，物理 p12，arXiv 2612.18092v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-unison.md#unison-f10) · [原文](https://arxiv.org/pdf/2612.18092v1#page=12)。

**先看图：** 蓝色58.0秒是weight sync耗时还是停止到恢复服务的时间？

<details><summary>核对答案与选图建议</summary>

§5.5 7B dense两rollout之一在50s停下并重启；恢复服务用时58.0与60.3s（非绝对时间坐标），startup单独44.7s。join时trainer stall分别0.19和3.36s，新增stall约0.096和0.594s，区别于总stall和恢复时间。上阶梯为服务worker数，下折线为各次同步点，不是连续采样的训练停顿率。

**数据 → 画法：** 共享事件时间轴，上面状态下面事件指标，注明stop至join时间与join单次stall，避免将恢复总时长误作同步时间。 对读 [机制图](design-specialized-continued.md#case-unison)。

</details>

<a id="unison-f11"></a>
## 原图卡：Unison F11：相同种子训练奖励及不同种子对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![7B共100 RL steps，veRL seed1/seed2和Unison seed1三条十步窗口平均reward曲线](../experimental/assets/arxiv-2026-unison-F11.png)](../experimental/assets/arxiv-2026-unison-F11.png)

**F11，物理 p12，arXiv 2612.18092v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-unison.md#unison-f11) · [原文](https://arxiv.org/pdf/2612.18092v1#page=12)。

**先看图：** 曲线接近是否可证明所有种子或训练任务结果统计等价？

<details><summary>核对答案与选图建议</summary>

§5.7 两系统相同seed给相同prompt顺序，100步平均reward 0.562和0.559；相同seed每step差的标准差0.033，veRL两seed差0.157。图为10-step window均值，不是全部原始点或置信区间；仅7B该任务和种子对照支持稀疏同步质量检查。不同seed虚线是第二次实际run，不是方差带。

**数据 → 画法：** 训练质量用step而非wall-time作横轴，说明平滑窗口并区分相同seed与seed敏感性；需额外重复才能证明更广泛统计等价。 对读 [机制图](design-specialized-continued.md#case-unison)。

</details>

<a id="lutram-f5"></a>
## 原图卡：LUTRAM F5：每输出元素的资源开销和周期消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左LUT DSP FF资源利用百分比除以输出数量，右每输出平均cycles阶段柱](../experimental/assets/arxiv-2026-lutram-F5.png)](../experimental/assets/arxiv-2026-lutram-F5.png)

**F5，物理 p4，arXiv 2612.33878v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lutram.md#lutram-f5) · [原文](https://arxiv.org/pdf/2612.33878v1#page=4)。

**先看图：** 图5右侧baseline写16.48；能据此直接得到最终对baseline 5.74倍吞吐提升吗？

<details><summary>核对答案与选图建议</summary>

不能。§V与Table I：8×8 baseline 279 cycles/64 outputs≈4.36；32×32末级2091–2943/1024≈2.04–2.87，正文称1.5–2.1×效率改善；同尺寸最终8×8为170–226 cycles。F5右图baseline却写16.48，与Table I及正文冲突，且caption说Moutputs/s折线/右轴，图内实际只有cycles柱，不能补造曲线或选16.48作基线。左图为各类FPGA资源百分比/输出元素，不是总资源占用同分母相加。均是Vitis HLS 2023.2综合/估算，AMD KV260目标300MHz，16-bit；并非本文展示的真实业务端到端测量。

**数据 → 画法：** 逐步消融须在图、表、正文一致地写输出元素数及最坏/最好周期。资源百分比与资源百分比每output分别标记，发现冲突直接指出而不自行修图。 对读 [机制图](design-specialized-continued.md#case-lutram)。

</details>

<a id="blackwellstudy-f2"></a>
## 原图卡：Blackwell F2：TMEM单warp与SM带宽层次

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双分面：每warp每wait在途字节对B/cycle、warp数对SM聚合B/cycle，load/store多width点](../experimental/assets/arxiv-2026-blackwell-study-F2.png)](../experimental/assets/arxiv-2026-blackwell-study-F2.png)

**F2，物理 p5，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f2) · [原文](https://arxiv.org/pdf/2612.19167v1#page=5)。

**先看图：** 单warp趋近256 B/cycle是否代表一个SM的总上限只有256？

<details><summary>核对答案与选图建议</summary>

Fig2/§3 B200一CTA/SM×148 SM，名义时钟换算，3或5次进程restart中位。单warp符合bytes/(11+bytes/256)，固定约11 cycles每wait；右每个sub-partition约250，四个合计近1 KiB/cycle/SM；每象限第二warp趋于饱和，窄.x4×8受issue限。灰圈为其它3款，1–8 warp格各在B200 0.8%以内。左单位per warp、右aggregate per SM，不能直接视同。

**数据 → 画法：** 先画占用量扫描，再画并行度扫描验证层级上限；实虚线load/store、灰参考模型与实测点明确区分，写单位及warp/SM分母。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f3"></a>
## 原图卡：Blackwell F3：热缓存偏差、flush方法与匹配工作集

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板：循环权重reuse set的时间热基线比；flush差分与大工作集平台；匹配site的BF16加速](../experimental/assets/arxiv-2026-blackwell-study-F3.png)](../experimental/assets/arxiv-2026-blackwell-study-F3.png)

**F3，物理 p10，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f3) · [原文](https://arxiv.org/pdf/2612.19167v1#page=10)。

**先看图：** 一次flush再扣除flush-only时间，能等价真实的大权重复用集合吗？

<details><summary>核对答案与选图建议</summary>

§5和Appendix D：B200 M32，按每site/precision单权重hot=1，顶部横轴L2倍数（L2 126.5MiB），不同precision的单copy本已大小不同。b 512MiB读/写flush差分多高于≥1.2×L2的19个循环平台，例外为超L2 BF16 gate-up读flush。c matched site/working-set，白/空心点需按图例；BF16仅测量覆盖范围内插值，越界不提供ratio。重复5次中位数与min-max范围不是跨设备CI。

**数据 → 画法：** 三种证据分别分面并在轴上给物理MiB和L2比例，标出原始热基线及matched denominator，不将差分冷却等同实际负载。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f4"></a>
## 原图卡：Blackwell F4：局部GEMM比值和完整服务步骤的测量边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左每projection的isolated归一化点图；右GEMM-only三阶段与三种serving context速度比](../experimental/assets/arxiv-2026-blackwell-study-F4.png)](../experimental/assets/arxiv-2026-blackwell-study-F4.png)

**F4，物理 p12，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f4) · [原文](https://arxiv.org/pdf/2612.19167v1#page=12)。

**先看图：** 2.21×可否作为真实用户TPOT的加速比？

<details><summary>核对答案与选图建议</summary>

B200 Llama3.1-8B fixed concurrency，B32左每site相对该site孤立单权重复用时间，实心in-engine profiling，空心leave-one-site-out replay边际，24对中位差3.9%。右B32 NVFP4/BF16 3.19×孤立、2.30×128-GEMM序列、2.21×引擎内GEMM；蓝底后另有GEMM加quant work、profiled step kernel sum、unprofiled request TPOT等不同范围。没有通过图中差值归因；不能把2.21×作为TPOT。

**数据 → 画法：** 分区描绘从微基准到应用的不同计时范围，跨边界用背景/空隙隔开，不强行合成瀑布分解；对应绝对值见Appendix D。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f5"></a>
## 原图卡：Blackwell F5：精度阶梯的原生tensor-core峰值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![B200 GB200 B300 GB300对FP16 FP8 MXFP8 MXFP4 NVFP4原生吞吐的分组柱](../experimental/assets/arxiv-2026-blackwell-study-F5.png)](../experimental/assets/arxiv-2026-blackwell-study-F5.png)

**F5，物理 p22，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f5) · [原文](https://arxiv.org/pdf/2612.19167v1#page=22)。

**先看图：** 四bit峰值约两倍于八bit是否说明任意完整LLM推理也两倍？

<details><summary>核对答案与选图建议</summary>

Appendix B.3 M128 N256长依赖MMA microprobe，2MNK·iters·SMs/t。每prec halving约2倍，MXFP8匹配dense FP8、MXFP4/NVFP4匹配dense FP4；B200审计近公开dense峰值1%内。四BAR差异主要是SM数×clock，GB300较B200约8.7%，非每SM/每clock新MMA率变化。没有内存、epilogue和服务全部成本；不能据算力柱推完整模型加速。

**数据 → 画法：** 按精度与芯片并列绝对TFLOPS/TOPS，注明dense及native probe条件、每SM归一化另作比较，不把理论倍率与端到端吞吐混用。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f7"></a>
## 原图卡：Blackwell F7：L2与HBM共享层吞吐对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![H100对照四Blackwell型号全GPU L2/HBM绝对TB/s分组柱](../experimental/assets/arxiv-2026-blackwell-study-F7.png)](../experimental/assets/arxiv-2026-blackwell-study-F7.png)

**F7，物理 p26，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f7) · [原文](https://arxiv.org/pdf/2612.19167v1#page=26)。

**先看图：** L2和HBM的同单位柱能相加成为可用GPU内存带宽吗？

<details><summary>核对答案与选图建议</summary>

Appendix C：全GPU aggregate L2较H100增约2.3–2.6×，HBM约2.2–2.3×，per-SM L1/shared另一尺度不在图中；HBM受各型号配置影响。匹配32-bit probe下B200 L2随SM clock缩放，其他品种为次线性0.44–0.58指数，TB/s不能未经控制归因为die/host差异；标称时钟各设备区间有交叠。L2与HBM是不同访问层而非独立可加资源。

**数据 → 画法：** 并列绝对单位的层级带宽，跨代共享图例，注明时钟、访问层和跨设备误差；不可因柱高排序直接断言工艺原因。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>
