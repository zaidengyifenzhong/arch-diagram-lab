# 专用硬件、封装与系统性能

[实验图鉴首页](experimental-figures.md) · [继续浏览下一册](experimental-specialized-performance-continued.md) · [按数据选图](experimental-selection.md#choose-by-data)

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

**进阶读图：109 倍究竟是哪两根柱？** 不看摘要，先在 F8(a) 找模型、稀疏条件、基线和网速，再到 F8(b) 找同组完整步耗时；最后找一个同步更快但完整步反而更慢的反例。

<details><summary>展开柱值与因果边界</summary>

同一份 *Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool*（[arXiv:2612.18092v1 F8、§5.2，物理 p10](https://arxiv.org/pdf/2612.18092v1#page=10)），30B sparse 中 400 Gbps NeMo-DCR 54.5 s 对 Unison 0.50 s，54.5/0.50=109；不是相邻的200 Gbps 49.0 s。F8两处有断轴，使用印刷数值而不是柱高。相同条件完整 RL step 是 91.4/37.1≈2.46 倍。更接近的控制是 RDMA-Store+CS 同样把 change-set 检测移入 optimizer；400 Gbps 的同步优势较小（§5.3 基线约为 Unison 时间的 1.0–1.24 倍）。检测工作仍存在，不能把移出同步窗口等同于消除。

72B sparse 对 RDMA-Store+CS 400 Gbps 的完整步反转：Unison 207 s、基线157 s，约慢32%，尽管同步2.07 s 优于2.57 s。正文解释 trainer state 访问路径较慢；回看[机制 F6](https://arxiv.org/pdf/2612.18092v1#page=7)、[§5.2–5.3](https://arxiv.org/pdf/2612.18092v1#page=11)及[F9 trainer-only 消融](https://arxiv.org/pdf/2612.18092v1#page=12)，后者的百分比相对上一配置，非原始 FSDP2。这里是论文自身的解释与证据链，不是本图库重新归因或复现。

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

<a id="llmcodec-f1"></a>
## 原图卡：LLM-Codec F1：roofline与上下文长度的工作点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![log-log Roofline，H100 3.35 TB/s、989 TFLOP/s，decode和prefill工作点](../experimental/assets/arxiv-2026-llm-codec-F1.png)](../experimental/assets/arxiv-2026-llm-codec-F1.png)

**F1，物理 p1，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f1) · [原文](https://arxiv.org/pdf/2612.30101v1#page=1)。

**先看图：** 红色codec点沿屋顶向右移动就证明了3.23倍实测加速吗？

<details><summary>核对答案与选图建议</summary>

F1是分析模型：989 TFLOP/s除以3.35 TB/s得到约295 FLOP/Byte分界；decode各点仍在带宽斜线上，prefill位于计算上限附近；点按128到8K上下文标注。强度增加表示每字节运算量变化而非实际吞吐保证，在线转换开销、重叠与实现成本需要F8另证。

**数据 → 画法：** 用log-log roofline明确斜率、平台、拐点与工作点条件；区分理论可达值与真实测量点。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="llmcodec-f2"></a>
## 原图卡：LLM-Codec F2：从通信能耗到数值分布与K/V不对称

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分面：J/token随上下文的堆叠柱、对数概率密度、代表层头的K/V离群计数小表](../experimental/assets/arxiv-2026-llm-codec-F2.png)](../experimental/assets/arxiv-2026-llm-codec-F2.png)

**F2，物理 p2，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f2) · [原文](https://arxiv.org/pdf/2612.30101v1#page=2)。

**先看图：** 三个面板是否共享同一个分母，可以从(c)直接计算能耗节省？

<details><summary>核对答案与选图建议</summary>

§III：a上下文增长导致通信能耗占比扩大；b原向量、旋转、残差的概率密度比较采用对数纵轴；c是Qwen3.5代表性层头在|xi−μ|>4σ条件下的绝对计数（如L47-H0为543/157），不是所有层的离群率。三类数据口径不同；不能从计数直接推压缩率或能耗。

**数据 → 画法：** 按动机问题而非图形相似性分面：成本占比用绝对堆叠，尾部分布用对数密度，小样本精确计数用表并保留选择条件。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="llmcodec-f6"></a>
## 原图卡：LLM-Codec F6：旋转轮数与尾数位宽的面积误差权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左旋转面积柱加误差折线双轴，右归一化算术单元面积与尾数位宽](../experimental/assets/arxiv-2026-llm-codec-F6.png)](../experimental/assets/arxiv-2026-llm-codec-F6.png)

**F6，物理 p5，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f6) · [原文](https://arxiv.org/pdf/2612.30101v1#page=5)。

**先看图：** 左图柱和折线交点有共同物理单位吗？

<details><summary>核对答案与选图建议</summary>

§V-A/B：GF22nm 500MHz综合，左面积10³µm²与post-quantization error×10⁻³为不同轴；密集旋转317.1→三轮55.4（约82.5%减少），轮数增加后误差改善趋缓。图标签Dense FP16但正文称dense BF16 rotation，保留差异，不擅自统一。右图按七位宽归一化，正文乘法器11251→4275µm²约62%面积减少；单元与整个codec面积不同。

**数据 → 画法：** 以双轴注明量纲并避免把交点当最优点；位宽敏感性用同一组件归一化，保留绝对综合值作锚。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="llmcodec-f7"></a>
## 原图卡：LLM-Codec F7：误差预算下的Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![估计面积对95th-percentile向量NMSE散点，错误/面积预算和前沿](../experimental/assets/arxiv-2026-llm-codec-F7.png)](../experimental/assets/arxiv-2026-llm-codec-F7.png)

**F7，物理 p5，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f7) · [原文](https://arxiv.org/pdf/2612.30101v1#page=5)。

**先看图：** 右下角靠近零误差的点是否必然更优，应不应该全部保留？

<details><summary>核对答案与选图建议</summary>

§IV-A/V-C：固定向量维度的12005候选先用采样向量筛误差再综合；图横轴估计面积mm²、纵轴95百分位向量NMSE；误差阈值约0.04，面积预算约0.5（图读数），右侧虽误差低也可能超预算。支配定义为面积及误差均不增且一项严格减。论文选medium {5,2,4,2}趋近膝部，表I实际总面积0.6904mm²；图中估计面积与表中最终综合总面积的口径未对齐，不能把两者当同一约束。

**数据 → 画法：** 用预算线明确不可行区域与Pareto前沿，区分代理估计和最终综合值，避免只按最低误差选设计。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="llmcodec-f8"></a>
## 原图卡：LLM-Codec F8：同上下文长度的仿真时延分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![H100 BF16、GPU kernel fusion、codec的堆叠时延及TPU两方案并列](../experimental/assets/arxiv-2026-llm-codec-F8.png)](../experimental/assets/arxiv-2026-llm-codec-F8.png)

**F8，物理 p6，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f8) · [原文](https://arxiv.org/pdf/2612.30101v1#page=6)。

**先看图：** 8K时的3.23×来自真实H100测试还是NeuSim模拟？

<details><summary>核对答案与选图建议</summary>

§V-A/D使用RTL综合参数嵌入NeuSim，非部署实测。8K GPU 19.237/5.956≈3.23；kernel fusion 20.368/5.956≈3.42；TPU 26.5/10.8≈2.46。GPU前三面板0–25ms/token，TPU纵轴0–30；不同色块表达计算、量化和KV读写。不是每一上下文都同速比，图不能独立证明所有时间重叠。

**数据 → 画法：** 同任务同长度按绝对ms/token分面并给基线值；明确模型/硬件参数来源，标出不同纵轴尺度。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="llmcodec-f9"></a>
## 原图卡：LLM-Codec F9：系统总能量与微小codec代价放大

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![TPU/H100四配置的J/token堆叠柱与codec mJ/token插图](../experimental/assets/arxiv-2026-llm-codec-F9.png)](../experimental/assets/arxiv-2026-llm-codec-F9.png)

**F9，物理 p6，arXiv 2612.30101v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-llm-codec.md#llmcodec-f9) · [原文](https://arxiv.org/pdf/2612.30101v1#page=6)。

**先看图：** 中精度codec代价4.85/2.79mJ/token是否意味着整系统只耗这些能量？

<details><summary>核对答案与选图建议</summary>

§V-E在Qwen3.5-27B 8K的仿真：TPU BF16 3.88→medium2.07 J/token（约46.6%），H100 2.51→1.13（约55%）；inset mJ/token仅codec，medium4.85/2.79，高精度8.31/4.75。低精度能耗更低但准确率条件不同，TableIII另查。纵轴单位相差1000倍；分子总量包括计算、通信、SRAM和codec，不应将小插图视为系统总量。

**数据 → 画法：** 绝对堆叠柱显示总能耗与构成，小分量单独放大并显式换单位；配合准确率/时延证据选配置。 对读 [机制图](design-specialized-continued.md#case-llm-codec)。

</details>

<a id="amxxmx-f2"></a>
## 原图卡：AMX/XMX F2：长点积均值相对误差与舍入参考增长趋势

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![fp16/bf16双log-log分面，三个GPU位精确模型与顺序FP32，kh及sqrt(k)h参考](../experimental/assets/arxiv-2026-amx-xmx-F2.png)](../experimental/assets/arxiv-2026-amx-xmx-F2.png)

**F2，物理 p8，arXiv 2612.37941v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-amx-xmx.md#amxxmx-f2) · [原文](https://arxiv.org/pdf/2612.37941v1#page=8)。

**先看图：** 曲线纵轴是bit mismatch probability吗？B200误差6×10⁻³代表实机的每个乘加结果都错0.6%？ [F1](design-specialized-continued.md#case-amx-xmx) 的双累加链能直接解释F2的Intel PVC曲线吗？

<details><summary>核对答案与选图建议</summary>

§VII：每长度k=10²…10⁶，用100组[0,1)非负输入并按fp16/bf16舍入，产品参考FP64补偿求和，比较各MATLAB模型按块FP32累加的mean absolute relative error。h=2⁻²⁴，灰线kh及sqrt(k)h为增长参照。k=10⁶ B200约6×10⁻³，PVC约6×10⁻⁴、MI300X约10⁻⁵；纵轴绝对值不提供符号，偏小结论来自正文的舍入分析。 **跨图反例：** F1是CPU Xeon AMX，F2仅含GPU模型（Intel PVC XMX、B200、MI300X）和顺序FP32累加，没有AMX曲线。[§IV-A / Algorithm 1](https://arxiv.org/pdf/2612.37941v1#page=4) 的XMX BF16/FP16 DPAS采用一链从c起、一链从0起，成对乘积对齐后向下舍入并累加；F1的AMX两链均从0开始并在合并后另加c。不能仅凭同为Intel或双链就从F1解释F2。若要以图支撑偏差方向，应补有符号相对误差的统计，不能把绝对值曲线当成负偏差。不是硬件随机mismatch验证：§VI是10⁶独立点积、零观察mismatch、uniform先验下99.9999% posterior置信的上界约1.38×10⁻⁵（限采样分布）。不是一个确定性证明，也不能推出任意符号/模型上的误差或吞吐。

**数据 → 画法：** 长度跨度大用log-log双精度面板，灰线注明模型参照而非测量；标参考精度、输入分布与均值绝对相对误差定义，分开报告位一致性统计。 对读 [机制图](design-specialized-continued.md#case-amx-xmx)。

</details>

<a id="heterogeneitydse-f2"></a>
## 原图卡：Heterogeneity DSE F2：搜索预算曲线与固定系统的逐负载取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左双硬件目录best-so-far搜索曲线及seed范围，右四种等功率配置六负载相对H100速度](../experimental/assets/arxiv-2026-heterogeneity-F2.png)](../experimental/assets/arxiv-2026-heterogeneity-F2.png)

**F2，物理 p8，arXiv 2612.39325v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneity.md#heterogeneitydse-f2) · [原文](https://arxiv.org/pdf/2612.39325v1#page=8)。

**先看图：** 左同一高度意味着每个负载都得到同等加速吗？右19.5%是设备数量比例吗？

<details><summary>核对答案与选图建议</summary>

§VI–VIII，1MW同功率相对H100+NVLink4+IB-NDR；六负载各独占系统，按.25/.30/.10/.10/.10/.15加权几何平均，不是并发混合吞吐。左横轴evaluation（拒绝也计），曲线为均值，阴影为跨seed范围（非CI），full含B200/NVLink5而same-generation剔除它们，保留2024–25非GPU设备。仅画前100次，full基线全部收敛到1.72的结论需TableV 1000次。右19.5%是WSE功率份额，不是设备数，coupled受益但其他负载损失GPU资源；右柱均以H100为1，正文2.4×是相对同构MI300X的加速而非右柱高度；1.36 vs1.34为舍入显示，原文以未舍入值报约1.3%。未校准全系统，不是实测提升。

**数据 → 画法：** 连用budget曲线、固定配置逐工作负载柱；标分母、目录、约束、聚合公式和随机带含义，避免从总分读出每项都提升。 对读 [机制图](design-systems-continued.md#case-heterogeneity-dse)。

</details>

<a id="heterogeneitydse-f3"></a>
## 原图卡：Heterogeneity DSE F3：固定异构方案的效率假设扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横轴wafer-scale compute efficiency，异构80.5/19.5曲线、同构MI300X基线、假设.30标线](../experimental/assets/arxiv-2026-heterogeneity-F3.png)](../experimental/assets/arxiv-2026-heterogeneity-F3.png)

**F3，物理 p8，arXiv 2612.39325v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneity.md#heterogeneitydse-f3) · [原文](https://arxiv.org/pdf/2612.39325v1#page=8)。

**先看图：** 横轴是在采购清单中替换不同代设备？.24交叉是测量误差界吗？

<details><summary>核对答案与选图建议</summary>

§VII固定1MW设计把80.5%功率给MI300X、19.5%给WSE，同用IB XDR。只扫wafer-scale计算效率µ，.30是假设值，约.24为与同构MI300X相交的模型预测；.60约提高10%。不是实测效率或置信界。多参数200次扰动是另一实验，80.5/19.5胜同构150/200，整个候选池最佳异构胜最佳同构64%，不可混为F3交点的置信度。

**数据 → 画法：** 参数不确定性用固定配置曲线＋基线交点，同时另报多参数扰动范围或样本分布，标实际假设值。 对读 [机制图](design-systems-continued.md#case-heterogeneity-dse)。

</details>

<a id="heterogeneitydse-f4"></a>
## 原图卡：Heterogeneity DSE F4：等评估次数的planner搜索结果与运行差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![8模型平均最佳得分、单次seed点与误差条、同构及random100参照](../experimental/assets/arxiv-2026-heterogeneity-F4.png)](../experimental/assets/arxiv-2026-heterogeneity-F4.png)

**F4，物理 p9，arXiv 2612.39325v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneity.md#heterogeneitydse-f4) · [原文](https://arxiv.org/pdf/2612.39325v1#page=9)。

**先看图：** 随机搜索参照和planner预算一致吗？均值高能推出更快找到设计？

<details><summary>核对答案与选图建议</summary>

§VI/VIII各planner约50次evaluation预算（可能提前停，TableVI部分均值52与标称50预算存在出入，原因未明确）；随机虚线是100 evaluations，同构线为1.34。柱为seed均值，点为单个run，F4图注未定义误差条统计量，不能默认为95%CI。多数3 seeds，muse六次；118个agent runs还包含其他消融，不是每根柱的样本数。Planner有设备约束和瓶颈反馈、基线只有标量，TableVI模型耗时3.3–108.7min；1000 BO约6s解析器，评价数非等wall-clock。

**数据 → 画法：** 均值柱与原始点同画，并注明目标预算、是否提前终止与参照采用不同预算；搜索效率应另报告时间/调用费用及信息可见性。 对读 [机制图](design-systems-continued.md#case-heterogeneity-dse)。

</details>

<a id="selfsamplinggvr-f7"></a>
## 原图卡：SelfSamplingGVR F7：B200算子基线几何均值及局部反例热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左各模型基线/GVR GM，右三个N×B性能格与圈标case loss](../experimental/assets/arxiv-2026-self-sampling-gvr-F7.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F7.png)

**F7，物理 p11，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f7) · [原文](https://arxiv.org/pdf/2612.38217v1#page=11)。

**先看图：** 右图所有格均≥1是否表示每一层都赢？左SGLang柱和右最快baseline是否同口径？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2/Table4：886 captured rows×11 B=9746 cases，GPU kernel time十次cold-call均值（eviction outside NVTX、排除host work），ratio baseline/GVR GM。左共同case/model，SGLang含plan、HPC-Ops缺V4Pro K1024；右每case fastest stateless（SGLang transform-only，排除temporal）再层均值GM，275 (N,B)格均≥1.03，但18格圈中有43单case loss（9746中9703赢，99.56%、GM1.49×）；radix全胜且GM5.57×是另一基线。SGLang条件精确且阈值bin overflow未重扫。不能用层均值代替逐case或端到端性能。

**数据 → 画法：** 同页总体几何均值+二维参数热图，并以圈标局部例外，注明基线集合差异、计时边界、缺失支持。 对读 [机制图](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="selfsamplinggvr-f8"></a>
## 原图卡：SelfSamplingGVR F8：边界bin占用CDF和首轮admission CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左log候选bin size的4CDF，右3K条件admitted/K分布](../experimental/assets/arxiv-2026-self-sampling-gvr-F8.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F8.png)

**F8，物理 p13，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f8) · [原文](https://arxiv.org/pdf/2612.38217v1#page=13)。

**先看图：** 左median11 vs94是否直接证明算子快8.5倍？右首轮失败是否表示最后top-K有错误？

<details><summary>核对答案与选图建议</summary>

§5.3/Table5：F8a同一2342 first-pass successes，560 distinct rows，固定candidate set和256bins，仅换upper edge从exact max到sample H使median94→11，P90=55，99.9%≤288 direct-ranking上限；实际该消融GM1.028×，非8.55×。F8b全2372 nonsplit streaming row-batch cases，values<1需重试，30/2372（1.26%）underfill来自10 distinct rows×3 batch sizes。分母不同，重试是保正确性的成本，不是错误答案；median admission=1.57K。

**数据 → 画法：** 并列CDF时明确样本筛选、分母、单位/对数轴、关键资格阈值，并用实际耗时核对局部规模改进。 对读 [机制图](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="selfsamplinggvr-f9"></a>
## 原图卡：SelfSamplingGVR F9：算子带宽roof占比与批大小延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![V4Pro B1024随N扫描rho、固定N262127随B扫描kernel µs及one-read roof](../experimental/assets/arxiv-2026-self-sampling-gvr-F9.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F9.png)

**F9，物理 p14，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f9) · [原文](https://arxiv.org/pdf/2612.38217v1#page=14)。

**先看图：** ρ接近66%是否说明Nsight DRAM利用率就是66%？小B时roof低但实际时间高意味着带宽不够吗？

<details><summary>核对答案与选图建议</summary>

§3.6 Eq(10–11)/§5.3：FP32 minimum traffic Qmin=4B(N+K)（单输入读+index写），ρ=Qmin/(7.17 TB/s×kernel time)，分母来自独立测得的B200 read bandwidth，不是峰值实际DRAM流量。N=262127,K=1024,B1024，Qmin约1.078GB、理想约150.3µs、实测228.2µs约1.52×roof，ρ≈65.9%。B1/64/1024实测9.2/22.1/228.2µs；小batch受dispatch、同步和SM并行度限制。Nsight三长行B1024实际peak DRAM利用67.6–84.0%，计入额外流量且不同分母。

**数据 → 画法：** 用归一化效率及绝对时间的双面板，同时标独立roof测量和最小字节假设；不要把实际硬件流量率与最小流量效率混用。 对读 [架构机制](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="selfsamplinggvr-f10"></a>
## 原图卡：SelfSamplingGVR F10：跨GPU实测速比和两种模型MAPE

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左相对B200四种B/N分组，右四GPU clock与active SM×clock MAPE](../experimental/assets/arxiv-2026-self-sampling-gvr-F10.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F10.png)

**F10，物理 p14，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f10) · [原文](https://arxiv.org/pdf/2612.38217v1#page=14)。

**先看图：** H20-3e最高同GPU radix加速6.10×，是否说明比B200更快？右侧配对点的线是误差条吗？

<details><summary>核对答案与选图建议</summary>

§5.4/Table6/Eq13：左TB200/Ttarget，small B≤32/large≥64、short≤64K/long≥128K；H20同GPU radix/GVR6.10×但GVR总体仅0.92×B200速度。右560 streaming inputs B1024相同样本，模型把最低传输权重w=Q/(BWB TB)截为≤1，再将剩余时间按clock或activeSM×clock预测；连线表示同GPU两规则的MAPE差，非误差条/置信区间。R100 die-local read参考下4.90% vs21.14%，另paired full-launch retest改变read参考16.887→13.959TB/s将差收窄16.1→2.2pp；不能把校准差解释为硬件本性。

**数据 → 画法：** 实测速比和预测误差分面，注明相对基线、聚合口径、独立硬件参考和配对连接线语义。 对读 [架构机制](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="selfsamplinggvr-f11"></a>
## 原图卡：SelfSamplingGVR F11：实测用户增益与投影服务frontier

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左81个匹配配置散点median +6.5%，右连续GPU分配投影每用户/每GPU吞吐](../experimental/assets/arxiv-2026-self-sampling-gvr-F11.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F11.png)

**F11，物理 p16，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f11) · [原文](https://arxiv.org/pdf/2612.38217v1#page=16)。

**先看图：** 右+10.6%是实际部署中第82个测量点吗？右边每GPU和每用户速率能否直接相除当并发数？

<details><summary>核对答案与选图建议</summary>

§5.5/Eq14/AppendixF：AgentX NVFP4 V4Pro GB300 context/generation分离；左81 valid generation pairs匹配拓扑、speculation depth、concurrency，median+6.5%，一generation及一context配置因不稳定排除。另21 valid context configs测得median throughput/GPU+2.7%、P90 TTFT−3.5%。右以各测得generation Q和context a（2.215/2.265 requests/s/GPU），输出长度L，Y=Q/[G+Q/(La)]连续GPU allocation投影；1000 output tok/s/GPU水平线处每user120.9→133.7（+10.6%），非直接测量、允许fractional GPU、不检验request-level latency SLO。

**数据 → 画法：** 配对实测散点与模型投影分面，明确排除、连续分配假设和可交付指标边界；不把frontier读成实测生产SLO。 对读 [架构机制](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="selfsamplinggvr-f12"></a>
## 原图卡：SelfSamplingGVR F12：两模型的roof效率和绝对时间配对

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![V4Flash K512与V3.2 K2048四面板，ρ及固定最长行batch扫描](../experimental/assets/arxiv-2026-self-sampling-gvr-F12.png)](../experimental/assets/arxiv-2026-self-sampling-gvr-F12.png)

**F12，物理 p23，arXiv 2612.38217v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-self-sampling-gvr.md#selfsamplinggvr-f12) · [原文](https://arxiv.org/pdf/2612.38217v1#page=23)。

**先看图：** 75.1%与63.7%可否直接比较两个模型实际DRAM吞吐？与F9 Pro的38.4%均值何异？

<details><summary>核对答案与选图建议</summary>

§5.3/Appendix C/F12/Table13：Flash和V3.2 B1024各模型跨行长度平均ρ40.6/42.2%、峰75.1/63.7%；F9 Pro均38.4%。ρ是Qmin/(7.17TB/s×t)非实际DRAM计数；不同K及最长N（Flash262127、V3.2 163775），左扫描固定B右固定N，右one-read dotted为最低参考，GPU kernel time对数。HPC-Ops仅支持K512/2048，故在F12可见而Pro1024 F9无对应。

**数据 → 画法：** 统一图形编码和独立roof基准，分面写K/N/B及不支持配置；同时展示均值、峰值与绝对延迟，避免跨模型“峰值”替代总体。 对读 [架构机制](design-specialized-continued.md#case-self-sampling-gvr)。

</details>

<a id="rootrtl-f3"></a>
## 原图卡：ROOTRTL F3：三阶段训练损失及目标切换

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Train Loss和Validation Loss全局epoch曲线，阶段边界虚线](../experimental/assets/arxiv-2026-root-rtl-F3.png)](../experimental/assets/arxiv-2026-root-rtl-F3.png)

**F3，物理 p7，arXiv 2612.36620v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-root-rtl.md#rootrtl-f3) · [原文](https://arxiv.org/pdf/2612.36620v1#page=7)。

**先看图：** 阶段2开始损失跳升是否等于训练失败？能否跨不同阶段直接比较总损失并推断综合QoR？

<details><summary>核对答案与选图建议</summary>

§III-E/IV：训练节点定位、规则专门化、轨迹refinement三阶段，不同优化目标，用前阶段best checkpoint继承。F3在边界变化负载目标，阶段内相对稳定；Table V报告各阶段best validation checkpoint和节点/规则准确率/Top-k/progress，阶段2规则准确47.99%但节点23.60%，阶段3规则34.93%、节点44.87%、progress40.23%，并非所有单指标同增。损失尺度不直接代表ADP或推理时间，综合结果由独立表格给出。

**数据 → 画法：** 在训练曲线标目标切换边界及不同阶段的绝对/条件指标；优化损失和硬件QoR分开，勿把全局epoch连线当同一个固定目标。 对读 [机制图](design-specialized-continued.md#case-root-rtl)。

</details>

<a id="rootrtl-f4"></a>
## 原图卡：ROOTRTL F4：学习轨迹中的规则选择频数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各表达式重写rule横向频数柱，部分带占比标签](../experimental/assets/arxiv-2026-root-rtl-F4.png)](../experimental/assets/arxiv-2026-root-rtl-F4.png)

**F4，物理 p8，arXiv 2612.36620v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-root-rtl.md#rootrtl-f4) · [原文](https://arxiv.org/pdf/2612.36620v1#page=8)。

**先看图：** 最常见规则是不是单独降低ADP最多？频数分母能否视为芯片数？

<details><summary>核对答案与选图建议</summary>

§IV trajectory analysis：横轴是学习优化轨迹中被选择的rewrite steps数量，常用结构性规则可为后续变换打开表达式空间；低频针对代数或实现级优化。精确PDF图中首条451旁百分比在原图边缘截断，保留原样，不补画。选择频数不是单独的ADP边际收益、独立设计计数或真实执行事件；同一轨迹多个step重复计。需单独对照综合QoR表及消融Table VI，不能把排序视为使用收益排名。

**数据 → 画法：** 规则频数用水平条容纳长标签并明确计数对象，将操作分布与单独因果收益/综合QoR区别展示。 对读 [机制图](design-specialized-continued.md#case-root-rtl)。

</details>

<a id="sffs-f2"></a>
## 原图卡：SFFS F2：量化阶梯与阈值省略分量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左数值扫shifted score与decoded P，右8K/32K 100%堆叠分解valid scores](../experimental/assets/arxiv-2026-sffs-F2.png)](../experimental/assets/arxiv-2026-sffs-F2.png)

**F2，物理 p4，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f2) · [原文](https://arxiv.org/pdf/2612.36450v1#page=4)。

**先看图：** 32K 92.60% bypass都表示改变原非零概率吗？单位scale和scale448为什么不同？

<details><summary>核对答案与选图建议</summary>

§3.2/§6.3：左Direct FP8、scale448无阈值、SFFS；本值scale448先乘再舍入再除，最小正解码2^-9/448而非2^-9。右32K在同4B scores下37.4%无阈值舍入已零，55.2%原非零却低于τ变零，7.4%保留；两左相加92.6% bypass，但仅中段改变非零code，不等于省略质量mass或实际提速。8K同理21.8+66.2≈88%。

**数据 → 画法：** 数值传递曲线与相同输入的组成比联合画，标固定scale、阈值、舍入顺序和百分比分母；分别解释已经零和人为丢弃。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="sffs-f3"></a>
## 原图卡：SFFS F3：不同模型与上下文的目标词召回

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4B/8B/27B三面板RULER CWE recall与K tokens，27B校准线仅短长度不同](../experimental/assets/arxiv-2026-sffs-F3.png)](../experimental/assets/arxiv-2026-sffs-F3.png)

**F3，物理 p6，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f3) · [原文](https://arxiv.org/pdf/2612.36450v1#page=6)。

**先看图：** 27B的校准线提高，是否是对同一数据选择阈值后又用它测？8B到32K就是方法不再支持更长上下文吗？

<details><summary>核对答案与选图建议</summary>

§5–6/Table2/Appendix A：8B原生32K且未扩展位置编码；4B、27B各自被测长度不同。27B所有线在阈值选择留出的IDs20–99，calibrated只在8K/16K用所选阈值，较default提高8.00、12.88个百分点（配对95%区间[0.50,15.25]、[5.50,21.13]）；F7为独立校准IDs0–19。Direct FP8 27B未画，Table7含full-set；不能用图中长短长度或模型间绝对召回推所有任务。

**数据 → 画法：** 多模型分面核对支持的上下文和hold-out分母，校准与测试分开；召回百分比差用百分点，保留未画基线的表格入口。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="sffs-f4"></a>
## 原图卡：SFFS F4：省EXP操作与可跳PV块的分母区别

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左8K/32K绝对十亿EXP计数且各自尺度，右eligible blocks全零比例 0–50%](../experimental/assets/arxiv-2026-sffs-F4.png)](../experimental/assets/arxiv-2026-sffs-F4.png)

**F4，物理 p7，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f4) · [原文](https://arxiv.org/pdf/2612.36450v1#page=7)。

**先看图：** 为何608.98和36.08 billion几乎同高？省92.6%指数能推理出PV乘法节省92.6%吗？

<details><summary>核对答案与选图建议</summary>

§6.3：左每长度独立尺度且明确数字，8K36.08→4.35 billion约88.0%、32K608.98→45.09 billion约92.6%；不是按柱高跨长度比成本。右同scores、scale448，8K纯舍入0.12%→阈值27.08%；32K2.34%→40.22%，差37.87pp（取未舍入值），eligible 16×32块需≥507有效未mask entries，排除partial edge。操作数量不同于实际执行时间。

**数据 → 画法：** 绝对数量跨度巨大可独立分面但必须明示尺度；元素与块的比例分别作图，注明块资格及配对基线。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="sffs-f5"></a>
## 原图卡：SFFS F5：元素省略、注意力质量与块空稀疏的层级关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![前三面板长度扫描，第四27B per query-head散点，纵轴1%以上对数](../experimental/assets/arxiv-2026-sffs-F5.png)](../experimental/assets/arxiv-2026-sffs-F5.png)

**F5，物理 p7，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f5) · [原文](https://arxiv.org/pdf/2612.36450v1#page=7)。

**先看图：** 92.60% EXP skipped是否意味着省去92.60%注意力质量？95个近全省EXP的head为什么多数不能跳大量block？

<details><summary>核对答案与选图建议</summary>

§6.3：4B/27B在32K省92.60/79.44%指数，但平均每行reference mass损失12.25/6.20%；eligible all-zero PV blocks约40.20/1.67%，128K仍53.42/5.02%。(d)每点为27B32K query head（384个）非prompt；95 heads省≥90% EXP中68个省块<5%；97.9% omitted exponentials in fully valid blocks仍需乘法。前两面板仅到32K，第三到各自长度；(d) y轴1%以上对数，不能用点高度估同一差值。

**数据 → 画法：** 同一机制用三种分母的独立曲线与细粒度散点展示非线性转化，保留混合尺度和模型/长度覆盖差异。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="sffs-f6"></a>
## 原图卡：SFFS F6：固定FP8方案下的稀疏执行对召回差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4B各K长度配对sparse-dense recall差，95% bootstrap横误差棒，0参考线](../experimental/assets/arxiv-2026-sffs-F6.png)](../experimental/assets/arxiv-2026-sffs-F6.png)

**F6，物理 p11，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f6) · [原文](https://arxiv.org/pdf/2612.36450v1#page=11)。

**先看图：** 4K/8K 误差为0是否能推出任何prompt稀疏kernel逐位相同？96K区间跨零意味着绝对等价吗？

<details><summary>核对答案与选图建议</summary>

Appendix B：100个4B CWE prompts/length，固定FP8 softmax仅改变是否启用块跳，点为paired mean recall difference(pp)，2,000 prompt-pair resamples的95% percentile区间。4K/8K观测召回全部相同；更长负差约0.1–0.2pp，区间宽且可能跨0，不证明数学位级等价或所有任务零误差。软件参考的有限精度累积顺序可影响最终指标，比较非独立两组。

**数据 → 画法：** 方法差异用配对差及零线，写明重采样单位和CI方法；零观测和区间跨零均不宣称严格等价。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="sffs-f7"></a>
## 原图卡：SFFS F7：校准阈值的召回与块稀疏权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两长度offset扫描，左召回最优点，右可跳块log百分比](../experimental/assets/arxiv-2026-sffs-F7.png)](../experimental/assets/arxiv-2026-sffs-F7.png)

**F7，物理 p15，arXiv 2612.36450v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sffs.md#sffs-f7) · [原文](https://arxiv.org/pdf/2612.36450v1#page=15)。

**先看图：** 为什么Δ更负意味着可跳块比例降低？左最高点能当测试集最终收益吗？

<details><summary>核对答案与选图建议</summary>

Appendix E/Fig7：27B校准set IDs0–19，offset仅改τ，P scale448和row-rescale固定；降低cutoff保留更多低分项可能提高recall但减少全零块，右轴对数百分比。8K最佳Δ−3(53.5%)对应τ−9.238，16K最佳Δ−3.76(61.5%)对应约−10；最优点基于选择数据，不是hold-out结果，F3/Table2另给IDs20–99。不同长度最优阈值不同，不能强行共用。

**数据 → 画法：** 画参数扫描的两个冲突目标，标选择点和固定参数、试验集与独立评估集；以log轴表示稀有可跳块。 对读 [机制图](design-specialized-continued.md#case-sffs)。

</details>

<a id="subcubicllm-f6"></a>
## 原图卡：SubCubicLLM F6：三种kernel融合配置的运行时间下降

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三模型，only matmul／SwiGLU quantization fusion／communication overlap三分面，B×512 tokens](../experimental/assets/arxiv-2026-subcubic-llm-F6.png)](../experimental/assets/arxiv-2026-subcubic-llm-F6.png)

**F6，物理 p10，arXiv 2612.40290v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-subcubic-llm.md#subcubicllm-f6) · [原文](https://arxiv.org/pdf/2612.40290v1#page=10)。

**先看图：** 图的26%是1.26×端到端加速吗？三面板能作为完全相同baseline的逐步消融吗？

<details><summary>核对答案与选图建议</summary>

§7.2.1：随机输入输出，对one MLP/MoE block、disaggregated prefill、每batch sequence512，MoE假定均衡token routing。权重input sums假设已缓存在GPU，可节省预计算，否则512 tokens最高5%开销。only matmul运行时间相对FlashInfer降约2–15%；融合面板至约23%、通信至约26%。纵轴是runtime reduction%，不是倍速；26%减少对应1/0.74≈1.35×该条件下的kernel倍率。FlashInfer不同模型和精度融合支持不同，不能将面板差值当独立可加加速，更非完整LLM TTFT。Table4另测P90。

**数据 → 画法：** 随批量变化的相对图明示工作量B×S、基线支持范围、缓存预热和单位；分开kernel百分比减少、速度倍数与端到端延迟。 对读 [机制图](design-specialized-continued.md#case-subcubic-llm)。

</details>

<a id="subcubicllm-f7"></a>
## 原图卡：SubCubicLLM F7：训练MLP与AllGather重叠的kernel性能

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Qwen2.5/3.5，batches=1–16，runtime reduction%相对PyTorchFSDP](../experimental/assets/arxiv-2026-subcubic-llm-F7.png)](../experimental/assets/arxiv-2026-subcubic-llm-F7.png)

**F7，物理 p10，arXiv 2612.40290v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-subcubic-llm.md#subcubicllm-f7) · [原文](https://arxiv.org/pdf/2612.40290v1#page=10)。

**先看图：** batch2附近约34%峰值能否代表整个epoch提升34%？两模型长batch下降是性能本身下降吗？

<details><summary>核对答案与选图建议</summary>

§7.3：LoRA训练场景的overlapped MLP sub-cubic kernels+AllGather相对PyTorchFSDP；峰值约34%缩时后趋于15%，指相对差，不说明绝对runtime随batch反而降低。作者认为专用通信warp相对PyTorch多stream重叠带来额外改善，不能从此图单独拆解通信与算术的独立因果增益。完整训练1 epoch另外Table6最高约12%快，不把kernel改善直接移植为训练整体。

**数据 → 画法：** 训练kernel扫batch时标明collective、分布策略基线与相对减少分母；峰值和稳定区分开，完整epoch另报。 对读 [机制图](design-specialized-continued.md#case-subcubic-llm)。

</details>

<a id="spikesneeded-f1"></a>
## 原图卡：SpikesNeeded F1：同合成burst输入下的激活稀疏率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同输入、每范式256units，CNN/LSTM/Transformer/SNN连续时空输出，非零比例](../experimental/assets/arxiv-2026-spikes-needed-F1.png)](../experimental/assets/arxiv-2026-spikes-needed-F1.png)

**F1，物理 p3，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f1) · [原文](https://arxiv.org/pdf/2612.40014v1#page=3)。

**先看图：** 0.8% active是否意味着总能耗为CNN的0.8%？四组的颜色深浅可直接比较输出幅值吗？

<details><summary>核对答案与选图建议</summary>

§3.1/F1：相同burst示例，每256units，active是(unit,timestep)输出非零占比；CNN53%、LSTM100%、TF54%、SNN LIF0.8%，分母不是所有硬件指令。连续输出及二值spike量纲不同，不等于直接能耗比或精度，后文F7实测含静态/动态边界。合成输入是机制示例的数值实验，不代表真实数据8.5%平均firing rate。

**数据 → 画法：** 多机制热图统一输入时轴及单元数，写非零判据和分母；连接到操作量与独立能耗验证，不从稀疏度直接推功率。

</details>

<a id="spikesneeded-f4"></a>
## 原图卡：SpikesNeeded F4：实波场到连续激活再到稀疏脉冲

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![FlatVel-A样本输入70receiver×125steps，conv stem 256通道、encoding LIF脉冲](../experimental/assets/arxiv-2026-spikes-needed-F4.png)](../experimental/assets/arxiv-2026-spikes-needed-F4.png)

**F4，物理 p6，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f4) · [原文](https://arxiv.org/pdf/2612.40014v1#page=6)。

**先看图：** 不同面板纵轴是同一个物理量吗？7.2%能算出所有样本平均能耗？

<details><summary>核对答案与选图建议</summary>

§4.1/4.2：OpenFWI FlatVel-A单例，原1000时间步8×pool至125，输入70 receiver；conv stem输出为连续激活channel，非零100%，encoding LIF二值spike 7.2%。纵轴由receiver变channel，不是相同传感器；不同样本/数据集firing rate为6.4–12.4%均8.5%，单例7.2不是总体。作者输出视觉诊断非原始硬件功耗。

**数据 → 画法：** 同样本的输入、中间状态和输出脉冲对齐时间原点，注明纵轴对象变化和阈值编码，示例与跨样本统计区分。

</details>

<a id="spikesneeded-f5"></a>
## 原图卡：SpikesNeeded F5：输入事件、spike数和运算数的关联

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三OpenFWI数据集各500测试样本，两行散点，Spearman系数与dense MAC参考](../experimental/assets/arxiv-2026-spikes-needed-F5.png)](../experimental/assets/arxiv-2026-spikes-needed-F5.png)

**F5，物理 p6，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f5) · [原文](https://arxiv.org/pdf/2612.40014v1#page=6)。

**先看图：** 横轴事件数是否就是总spike？相关系数正是否足以断言能耗斜率？

<details><summary>核对答案与选图建议</summary>

§4.2：每trace input event是幅值>30%、相距≥20 steps的peak；上排对L2 spike count，Spearman +0.71–0.87。下排total SNN spikes对每样本operation count，相关≥+0.95，每spike触发固定synops，虚线为dense CNN MAC预算。两排行为不同、每点一测试sample，synops和MAC物理能量不同，相关不提供实机耗电斜率、不是整体因果证明。

**数据 → 画法：** 机制链用独立散点连接输入稀疏、事件数与运算数量，标分子/参考量及样本，另用硬件测量闭环能效。

</details>

<a id="spikesneeded-f6"></a>
## 原图卡：SpikesNeeded F6：噪声下重建质量与膜电位轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左两数据集样本clean/20/10dB CNN/SNN重建SSIM，中上三数据集SSIM-SNR，右下代表L1通道轨迹](../experimental/assets/arxiv-2026-spikes-needed-F6.png)](../experimental/assets/arxiv-2026-spikes-needed-F6.png)

**F6，物理 p7，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f6) · [原文](https://arxiv.org/pdf/2612.40014v1#page=7)。

**先看图：** 单通道同七次阈值穿越是否保证所有噪声输入下SNN输出一样？clean与10dB是同一个评估条件吗？

<details><summary>核对答案与选图建议</summary>

§4.3：左每图具体sample SSIM，不是数据集均值；右上跨3代表数据集的SNR扫描，SNN实线/CNN虚线，噪声增大后相对优势；全10数据集clean CNN均领先、SNN质量平均保留94.1%，10dB SNN领先10/10。右下代表channel β0.94 θ1.08，两输入pre-reset轨迹于同7个时步穿阈，说明一个案例的膜级解释，不证明所有channel输入完全一样或未测SNR鲁棒。

**数据 → 画法：** 用同样本多条件的结果图、汇总曲线和中间机制trace配对，标每层统计对象与SNR，不把说明性个案当一般保证。

</details>

<a id="spikesneeded-f7"></a>
## 原图卡：SpikesNeeded F7：芯片动态能量与完整节点能量边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左receiver数对动态mJ (log y)，右8 receiver的Pi5与Loihi2整节点分解和chip boundary](../experimental/assets/arxiv-2026-spikes-needed-F7.png)](../experimental/assets/arxiv-2026-spikes-needed-F7.png)

**F7，物理 p8，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f7) · [原文](https://arxiv.org/pdf/2612.40014v1#page=8)。

**先看图：** 为什么17.7mJ与48.2mJ同时正确？31×和5.6×的能效比是同一个系统边界吗？

<details><summary>核对答案与选图建议</summary>

§4.4/Table4：8 receiver Pi5完整CNN node162.3mJ、动态约90mJ；Loihi2 spike-driven stages芯片17.65mJ（动态2.85mJ），9×总量/31×动态对比仅chip边界。加入host stem/readout、host-neurocore link，完整SNN node48.2mJ，约3.4×总量/5.6×动态；latency28.4ms芯片+8ms host，相比Pi27.3ms。右柱部件和芯片虚线不可混用。14 receiver需多板/预测，实测最多8，Table4续航投影Loihi2板不含host。

**数据 → 画法：** 能耗图按组件和静态/动态拆分、画明确边界线，匹配相同receiver需求；外推容量、续航和实机测量分开。

</details>

<a id="spikesneeded-f8"></a>
## 原图卡：SpikesNeeded F8：异构五节点逐步替换的质量变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五OpenFWI数据集，横轴SNN edge encoder占比，右标all-SNN相对all-CNN的SSIM百分点变化](../experimental/assets/arxiv-2026-spikes-needed-F8.png)](../experimental/assets/arxiv-2026-spikes-needed-F8.png)

**F8，物理 p8，arXiv 2612.40014v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spikes-needed.md#spikesneeded-f8) · [原文](https://arxiv.org/pdf/2612.40014v1#page=8)。

**先看图：** 20%是每个节点20%神经元被替换还是五节点中的一个？能据几乎平坦的质量曲线推实际能耗曲线也平坦？

<details><summary>核对答案与选图建议</summary>

§4.5：五节点每点替换一个CNN encoder为SNN，20%即1/5、100%即5/5，中心decoder相同。三易/中等场景变化小，两困难场景Style-B/CurveFault-B质量损失约11.9/11.2pp（见右标），不同输入难度有退化。该图只展示SSIM质量，不是测量整个异构阵列能耗，不能当每一种替换次序都同样表现。

**数据 → 画法：** 渐进部署扫描要标离散节点数、同decoder、场景难度与百分点变化；单一质量曲线不能代替能源及通信成本。

</details>

<a id="sisyphus-f1"></a>
## 原图卡：Sisyphus F1：四真实LLM provider下agent延迟和CPU时间份额

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两harness×四provider，E2E log秒和CPU百分比箱形图，红方为两agent中位均值](../experimental/assets/arxiv-2026-sisyphus-F1.png)](../experimental/assets/arxiv-2026-sisyphus-F1.png)

**F1，物理 p3，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f1) · [原文](https://arxiv.org/pdf/2612.31724v1#page=3)。

**先看图：** CPU份额从13.1%升到67.3%能证明同一任务CPU实际时间增加5倍吗？四provider是严格单变量latency实验吗？

<details><summary>核对答案与选图建议</summary>

§2：8随机任务、SWEA+GLM及OC+GLM，四真实provider按每LLM call测2.7/2.6/1.3/0.7s排。E2E分别473→82秒、142→44秒中位，CPU份额13.1→67.3%及26.2→50.3%。分母是E2E总wall-clock，CPU执行本文定义为harness/tool活跃wall-clock；份额上升不等于CPU时间同比上升。每provider执行自己生成的trajectory，图只显示趋势，非控制变量。箱Q1–Q3、whisker1.5倍IQR，红标两agent中位平均而非额外样本。

**数据 → 画法：** 延迟绝对量与占比放并列图、标各自分母与log轴；真实服务变化的非确定轨迹需注明不能当纯延迟操控。 对读 [机制图](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f3"></a>
## 原图卡：Sisyphus F3：live-replay和replay-replay的微架构重现验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2×5散点，106与103通过validity的trajectories，IPC和四类Top-Down share，容忍带](../experimental/assets/arxiv-2026-sisyphus-F3.png)](../experimental/assets/arxiv-2026-sisyphus-F3.png)

**F3，物理 p6，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f3) · [原文](https://arxiv.org/pdf/2612.31724v1#page=6)。

**先看图：** 灰带是95%置信区间吗？总108条trajectory为什么只有106/103样本？

<details><summary>核对答案与选图建议</summary>

§5.4/§6：36任务×3 agents=108，top R1对live只含106通过validity，bottom R2对R1只含两次都通过103。每点一trajectory，灰带预先定义IPC相对±3%、category share绝对±3pp，不是CI。IPC为全部active window instructions/cycles（100ms内退休≥百万指令），不包括LLM等待窗口；Top-Down按slots权重，非全wall-clock。验收先检查patch及结果，无法通过者不计图，不能把灰带内点当全部失败率或所有指令计数逐点相等。

**数据 → 画法：** 验证散点以identity line、明确绝对/相对误差带、同轨迹配对与过滤数量展示，区分输出正确性验收与性能复现误差。 对读 [机制图](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f4"></a>
## 原图卡：Sisyphus F4：IPC分布与Top-Down槽位分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五工作负载组violin IPC中位、100%堆叠四类slots均值](../experimental/assets/arxiv-2026-sisyphus-F4.png)](../experimental/assets/arxiv-2026-sisyphus-F4.png)

**F4，物理 p7，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f4) · [原文](https://arxiv.org/pdf/2612.31724v1#page=7)。

**先看图：** IPC violin中位可由右边retiring百分比直接推吗？右图30% frontend-bound代表总时间30%等待前端吗？

<details><summary>核对答案与选图建议</summary>

§6/7.1.1：IPC median SPEC26 2.44、Server1.62、SWEA+GLM1.65、OC+GLM1.24、OC+Opus1.15；violin最小–最大、内部Q1–Q3和中位。Top-Down为active 100ms window按微操作slots权重四类后统计均值，frontend-bound是空slots份额非wall-clock等待占比；IPC为指令/周期、slots为微操作容量且统计不同。frontend+bad speculation分别48.3/45.7/44.5% vs SPEC26 29.9%、Server29.0%。

**数据 → 画法：** 绝对指标分布与组成统计分开，标median/mean及微架构计数分母，不能把slots份额当elapsed time。 对读 [机制图](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f5"></a>
## 原图卡：Sisyphus F5：六种分支和取指诊断指标分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2列×3行 violin branch direction/BTB/L1I/micro-op cache MPKI及覆盖率，顶端median标签](../experimental/assets/arxiv-2026-sisyphus-F5.png)](../experimental/assets/arxiv-2026-sisyphus-F5.png)

**F5，物理 p8，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f5) · [原文](https://arxiv.org/pdf/2612.31724v1#page=8)。

**先看图：** BTB MPKI是命中率百分比吗？同图的micro-op cache coverage可跟MPKI直接相减？

<details><summary>核对答案与选图建议</summary>

§7.1.2：MPKI=每千retired instructions misses（各计数事件定义不同），branch direction是mispredict子类，micro-op cache coverage为微操作供给份额而非每千指令。三agent branch MPKI4.59/5.89/5.90，SPEC26 1.24、Server1.61；BTB1.38–1.77 vs SPEC26 .0184、Server .785；L1I 15.4–22.0 vs Server20.0。harness相同OC两模型各median差不超过1.1 MPKI或1.4pp。分面轴尺度不同，不能叠加百分比和计数。

**数据 → 画法：** 微架构诊断并列分布并直接标中位与计数单位，避免不同结构的事件数、覆盖百分比互相扣减；比较同harness/同模型组合。 对读 [机制图](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f6"></a>
## 原图卡：Sisyphus F6：LBR采样的分支容量和指令footprint

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BTB miss对unique branches、L1I miss对code footprint散点、indirect targets箱图及non-return branch热度CDF](../experimental/assets/arxiv-2026-sisyphus-F6.png)](../experimental/assets/arxiv-2026-sisyphus-F6.png)

**F6，物理 p8，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f6) · [原文](https://arxiv.org/pdf/2612.31724v1#page=8)。

**先看图：** CDF中12,288 entries覆盖约88%能直接推出BTB miss率12%吗？红线是实际部署的三种CPU测量？

<details><summary>核对答案与选图建议</summary>

§7.1.2/脚注7：LBR采样distinct taken branch按source address，footprint为执行过的distinct64B code lines；采样为下界（Server采样数更多），所以绝对值不等全部执行。红线为x86 Golden Cove及参考Lion Cove/Zen5容量，非三机器实测；CDF排除return且按热度排序，假设最热12,288 branches常驻覆盖87.1–88.6%（Server99.7%），不是实际miss率，BTB替换及进程切换改变。90%覆盖估需14.4–17.4K vs Server更少；L1I footprint与BTB容量均非充分瓶颈模型。

**数据 → 画法：** 容量参考线加散点和热度CDF明确采样下界、静态理想覆盖与实际miss的区别；真实硬件验证独立进行。 对读 [机制图](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f7"></a>
## 原图卡：Sisyphus F7：三级数据cache load-MPKI和DRAM带宽的分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2×2 violin五组工作负载，L1D/L2/LLC load-MPKI及DRAM read GB/s](../experimental/assets/arxiv-2026-sisyphus-F7.png)](../experimental/assets/arxiv-2026-sisyphus-F7.png)

**F7，物理 p9，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f7) · [原文](https://arxiv.org/pdf/2612.31724v1#page=9)。

**先看图：** 为何LLC miss更多却DRAM read bandwidth更低？这些MPKI可否按三级相加为总缺失率？

<details><summary>核对答案与选图建议</summary>

§7.1.3：x86三agent median L1D load-MPKI4.84–8.89，OC两组L2 3.61/3.76，SWEA .999，SPEC26 1.01/Server .616；LLC .392–.925 vs .124/.235。DRAM read bandwidth .288–.494 GB/s vs Server6.15，Server median忙6.3 CPUs、agent .5–.7；每busy CPU差缩到1.2–2.6×。不同层级load miss非互斥事件，不作简单相加，GB/s分母时间与MPKI每千指令不同；对数分面、顶部median标签。

**数据 → 画法：** 按层级保留同一工作负载组，区分每指令事件计数与时间单位资源消耗；报告并行利用率来解释看似矛盾的指标。 对读 [架构机制](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f8"></a>
## 原图卡：Sisyphus F8：地址转换缺失和page-walk进行周期份额

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![dTLB/iTLB MPKI、data/code page walk cycles share四分面](../experimental/assets/arxiv-2026-sisyphus-F8.png)](../experimental/assets/arxiv-2026-sisyphus-F8.png)

**F8，物理 p9，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f8) · [原文](https://arxiv.org/pdf/2612.31724v1#page=9)。

**先看图：** iTLB MPKI大约100倍，是否意味着100倍整体延迟？数据与代码page walk份额能当互斥总时延相加吗？

<details><summary>核对答案与选图建议</summary>

§7.1.3：4KB页，dTLB median 10.3–11.2近Server11.8；iTLB .184–.332 vs SPEC26 .00226、Server1.08，比例对不同baseline相反。data page-walk in-progress周期份额OC4.6–4.8%、SWEA1.9%、SPEC26 .9%、Server6.5%；code walk的进行中周期不等同stall周期，各事件可能重叠。MPKI与cycle share不同分母，均不是E2E时延直接损失。

**数据 → 画法：** 区分地址转换的数据/指令路径以及事件强度、周期占用两个口径，保留参照对象和非互斥状态。 对读 [架构机制](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f9"></a>
## 原图卡：Sisyphus F9：活跃CPU工作域和上下文切换粒度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![顶排三agent tool share/calls/duration；底排五组per CPU-second context switches和两切换间instructions](../experimental/assets/arxiv-2026-sisyphus-F9.png)](../experimental/assets/arxiv-2026-sisyphus-F9.png)

**F9，物理 p10，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f9) · [原文](https://arxiv.org/pdf/2612.31724v1#page=10)。

**先看图：** 同样工具调用次数是否意味着同样CPU tool share？底部per CPU-second可直接换算实际E2E每秒吗？

<details><summary>核对答案与选图建议</summary>

§7.2.1：a–c为live，d–e为replay；SWEA/OC+GLM/OC+Opus中位tool share78.6/33.9/53.8%，calls接近36.5–42.0，但每call中位时长234.6ms vs35–48ms，SWEA每工具shell，OC许多in-process被计入harness。CPU-second不是全wall-clock；context switch663–4747/CPU-s vs SPEC4.55、Server13049；两switch间中位975K–9.36M instructions，Server515K、SPEC2.60G。执行间隔和每CPU秒归一化不同，不能以中位互相倒数。

**数据 → 画法：** 在同一图清楚标live/replay证据来源、工具域定义、每CPU时间和事件间指令；调用计数、持续时间、份额分开。 对读 [架构机制](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f10"></a>
## 原图卡：Sisyphus F10：8C/4C/4C+SMT资源扫描及利用率解释

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![(a)相对8C E2E变化箱图，(b)busy窗口CPU数堆叠，(c)IPC/thread，(d)/(e)slots前端/后端](../experimental/assets/arxiv-2026-sisyphus-F10.png)](../experimental/assets/arxiv-2026-sisyphus-F10.png)

**F10，物理 p11，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f10) · [原文](https://arxiv.org/pdf/2612.31724v1#page=11)。

**先看图：** 4C和4C+SMT是否本质等同8物理核？总体E2E差小是否说明每个任务、每线程IPC都不变？

<details><summary>核对答案与选图建议</summary>

§7.2.2：同trajectory固定录制LLM response时延；8C=8物理核×1线程、4C=4×1、4C+SMT=4×2。相对8C E2E中位4C 0.1–0.3%（最大8.7%），4C+SMT 0.2–0.3%（最大19.9%），少数与replay波动相关；8C单CPU占busy time75.8–88.1%，>4仅2.9–3.6%，CPU忙只占E2E19.7–40.4%。busy窗口100ms中CPU至少忙2ms，不是整个wall-clock。SMT相对4C IPC/thread中位SWEA降2.7%，OC降10.4/12.3%，即使E2E变化小也不能宣称SMT不影响单线程。

**数据 → 画法：** 资源消融同时报端到端、利用率和微架构指标，标物理核/硬件线程、busy time分母及同输入回放约束；保留尾部异常。 对读 [架构机制](design-systems-continued.md#case-sisyphus)。

</details>

<a id="sisyphus-f11"></a>
## 原图卡：Sisyphus F11：x86和ARM上的相对微架构压力

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五工作负载组×两平台Top-Down分解，底部各agent相对同机Server指标的log ratio](../experimental/assets/arxiv-2026-sisyphus-F11.png)](../experimental/assets/arxiv-2026-sisyphus-F11.png)

**F11，物理 p12，arXiv 2612.31724v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-sisyphus.md#sisyphus-f11) · [原文](https://arxiv.org/pdf/2612.31724v1#page=12)。

**先看图：** ARM的MPKI与x86能否直接作绝对比？底图ratio 0.1是否是ARM比x86少90%？

<details><summary>核对答案与选图建议</summary>

§7.3：两平台同时改变ISA与微架构，Top-Down slots/cycle 10 vs6且指令不同，作者明确不直接比absolute IPC/MPKI；(a)各机内slot分解，(b)每agent/同机Server归一化，1是该机baseline不是x86。ARM前端+bad speculation33.3–38.0% vs SPEC27.7、Server26.7，比1.2–1.4×；x86比1.5–1.7×。ARM agent相对Server branch MPKI3.4–4.2× vs x862.8–3.7×（不是绝对跨机比），LLC和bandwidth参照亦同机。不能凭这张图隔离ISA本身的因果影响。

**数据 → 画法：** 跨平台先按本机基线归一化，列原硬件差异、不可比较指标及对数参考线；不要把归一化横比替代绝对硬件速度或单独ISA效应。 对读 [架构机制](design-systems-continued.md#case-sisyphus)。

</details>

<a id="topkvector-f4"></a>
## 原图卡：TopKVector F4：分数排列对召回理论预测的验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横轴 expected recall 纵轴 measured recall，三分数排列；绿区实测≥预测](../experimental/assets/arxiv-2026-topk-vector-F4.png)](../experimental/assets/arxiv-2026-topk-vector-F4.png)

**F4，物理 p5，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f4) · [原文](https://arxiv.org/pdf/2612.34744v1#page=5)。

**先看图：** 所有蓝点都在y=x上方能证明近似top-k永不丢元素吗？绿色区域是置信区间？

<details><summary>核对答案与选图建议</summary>

§IV-B：DeepSeek-V4-Flash indexer scores，N=4096–32768，K=512；96条chain中bit-reversal达到或超过预计recall。recall分母为真实top-K元素数，图比较期望与实测；绿色是y≥x区域，不是CI也不代表recall=1。理论假设原输入中true top-K位置近均匀、兄弟桶近独立；原始顺序聚集使recall下降，interlacing在深链重新聚合 survivors时失效。结果非所有分布的数学保证，实测与模型差别亦不能解释为时间收益。

**数据 → 画法：** 预测—实测图用identity line并按机制区分点形、颜色；明确取样范围和可接受一侧，说明随机性假设，不把单侧验证当普遍保证。 对读 [机制图](design-specialized-continued.md#case-topk-vector)。

</details>

<a id="topkvector-f7"></a>
## 原图卡：TopKVector F7：硬件成本优化器排序与有限随机预算对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左模型预测和RTL仿真speedup散点，正确排序区；右不同lane数相对12次随机采样最优speedup](../experimental/assets/arxiv-2026-topk-vector-F7.png)](../experimental/assets/arxiv-2026-topk-vector-F7.png)

**F7，物理 p7，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f7) · [原文](https://arxiv.org/pdf/2612.34744v1#page=7)。

**先看图：** 91%是绝对周期预测准确率吗？右图2.48×意味着比精确top-k快2.48×吗？

<details><summary>核对答案与选图建议</summary>

§VII-A/B：校准与独立held-out chain分开，408条验证chains绝对cycle预测中位误差12%；左图同(N,K)下两chain按速度排序，Ara2及Ocelot3各91%配对排名正确，误排差异RTL latency中位10%/14%。右图模型每dataflow选一个chain、取三个最优，与预算12次RTL随机样本的最佳相比；1×是随机预算baseline，非exact top-k。图中点为不同problem，标中位。RTL仿真而非真实Ara2芯片测量。

**数据 → 画法：** 优化器验证把绝对误差、候选相对排序与固定搜索预算下收益分开；明确比较对象、held-out口径、随机基准和仿真层级。 对读 [机制图](design-specialized-continued.md#case-topk-vector)。

</details>

<a id="topkvector-f8"></a>
## 原图卡：TopKVector F8：固定八 lane RTL 上的算法深度和召回扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种输入规模、四种K/N；exact、两阶段与多阶段；kCycles柱图、超轴数字](../experimental/assets/arxiv-2026-topk-vector-F8.png)](../experimental/assets/arxiv-2026-topk-vector-F8.png)

**F8，物理 p8，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f8) · [原文](https://arxiv.org/pdf/2612.34744v1#page=8)。

**先看图：** 四列K/N不变吗？E[recall]下降后green更快是不是同质量的无条件speedup？

<details><summary>核对答案与选图建议</summary>

§VII-C：N=16,384或262,144，K/N=1/128、1/64、1/32、1/16，固定8-lane Ara2 RTL；exact只在recall=1，近似配置在.99/.95/.90/.80目标比较。相同召回要求内可比，不能把.8与exact=1当等质量。最快exact配置相对multi-stage为2.4–30×，两阶段桶并行为1.1–6.1×较慢；26/32多级chain在K处结束免最终exact。举例N262144、K/N1/128、.90：两阶段改数据流1.3×，进一步多级融合3.9×；两个基准顺次而非同一倍数。超轴baseline数字应读标签，非截断柱高；周期来自RTL仿真、recall与footprint解析计算。

**数据 → 画法：** 问题大小和要求质量分面，区分算法与数据流baseline；极高baseline给确切标签并标断轴，写明仿真而非物理测量。 对读 [架构机制](design-specialized-continued.md#case-topk-vector)。

</details>

<a id="topkvector-f9"></a>
## 原图卡：TopKVector F9：固定时延与固定SRAM双约束Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种N/K，两列成对约束：左峰值SRAM、右RTL latency，expected recall纵轴](../experimental/assets/arxiv-2026-topk-vector-F9.png)](../experimental/assets/arxiv-2026-topk-vector-F9.png)

**F9，物理 p8，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f9) · [原文](https://arxiv.org/pdf/2612.34744v1#page=8)。

**先看图：** 左图和右图曲线是在同一横轴上吗？最右点的recall=0.99是否可解释为所有预算都达到？

<details><summary>核对答案与选图建议</summary>

§VII-D：每个N/K的左图固定100/100/10000 kCycles，比较峰值SRAM/batch element；右图固定8/8/128kB，比较 RTL latency，横轴不同。纵轴expected recall，高且左优；多级融合绿色各case前沿支配并达到.99，但仅是给定预算中的可行配置，不是任何预算.99。最后大规模case左边仅桶并行需1.4× SRAM；右边桶并行均不足.99，元素并行可达到，多级最高1.8×快于两阶段。footprint按峰值活跃池及spill，不含固定VRF；不是芯片面积或总设备内存。

**数据 → 画法：** 资源预算用成对前沿图，明确固定项、横轴单位和支配方向，区别峰值容量与交通量；不把离散前沿连线当所有中间点都可运行。 对读 [架构机制](design-specialized-continued.md#case-topk-vector)。

</details>

<a id="topkvector-f10"></a>
## 原图卡：TopKVector F10：应用质量误差与预期召回关系

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PG-19 perplexity相对变化点和95% book-bootstrap CI，baseline三次运行差异](../experimental/assets/arxiv-2026-topk-vector-F10.png)](../experimental/assets/arxiv-2026-topk-vector-F10.png)

**F10，物理 p9，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f10) · [原文](https://arxiv.org/pdf/2612.34744v1#page=9)。

**先看图：** 95%区间跨0能证明完全等价吗？recall逐个点是实测还是模型？

<details><summary>核对答案与选图建议</summary>

§VII-E：每个近似家族10条chain，模型预计recall .70–.99；对DeepSeek-V4-Flash全部稀疏注意力层替换exact top-512，PG-19测试100本/10.97M tokens、141 chunks至131k，前4096 tokens仍exact，后续teacher-forced perplexity。横轴expected recall而非每点实测，20配置实测均超过预期。误差棒为100本书2,000次重采样的95% CI；灰块是original exact三次运行差异。近似变化与重复baseline相当，但区间跨0不等统计等价或其他任务质量无损。

**数据 → 画法：** 下游质量用相对基线、明确重采样单位和置信区间；把模型recall与实际端任务验证分开，不把不显著误当等价证明。 对读 [架构机制](design-specialized-continued.md#case-topk-vector)。

</details>

<a id="topkvector-f11"></a>
## 原图卡：TopKVector F11：TPU实际kernel延迟及近似方案同recall比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![N两组×K四点，recall 0.90，exact bitonic超轴标注、两阶段/多阶段绿色倍数](../experimental/assets/arxiv-2026-topk-vector-F11.png)](../experimental/assets/arxiv-2026-topk-vector-F11.png)

**F11，物理 p9，arXiv 2612.34744v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-topk-vector.md#topkvector-f11) · [原文](https://arxiv.org/pdf/2612.34744v1#page=9)。

**先看图：** 绿色2.7–8.8×的分母是什么？能与F8 RTL cycle数直接换算吗？

<details><summary>核对答案与选图建议</summary>

§VII-F：TPU v6e Pallas kernel，输入已在VMEM（仿佛与前置矩阵积融合），device time不计固定调用开销；模型分别选择两阶段与多阶段，expected recall≥.90。相对exact bitonic 8.1–125×，相对两阶段2.7–8.8×，绿色标后一种；exact条断轴按数字读。同N262144 K4096硬件ALU utilization 76%且零cross-lane wait，exact32%、两阶段36%；不是整个LLM decode的加速，也非同一个Ara2 RTL参数模型的周期换算。

**数据 → 画法：** 真实设备移植验证用与模拟实验匹配的问题尺寸、相同近似质量与清楚的计时边界；倍数贴参考组，避免混同两种baseline与端到端结果。 对读 [架构机制](design-specialized-continued.md#case-topk-vector)。

</details>
