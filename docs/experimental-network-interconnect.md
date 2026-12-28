# 互连、通信与能耗取舍

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

比较互连不能只看能耗与延迟；首先确认传输了多少有效工作、统计分母以及调度和路由条件，再判断代价和收益。

<a id="mass-f6"></a>
## 原图卡：MASS · 随机映射与丢包优化的分组柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种SNN应用，50至250次Monte Carlo映射与MASS-SL的spike loss ratio对比](../experimental/assets/arxiv-2025-mass-ladder-F6.png)](../experimental/assets/arxiv-2025-mass-ladder-F6.png)

**F6，物理 p7，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f6) · [原文](https://arxiv.org/pdf/2506.11286v1#page=7)。

**先看图：** 降低10%丢包，是否说明采用新映射后各应用的丢包率均少10个百分点？

<details><summary>核对答案与选图建议</summary>

§4.1/§5.1：六应用有不同cluster数（12–96）、网络度和bus lanes（4–10）。F6按随机映射Monte Carlo 50/100/150/200/250次与以减小丢包为目标的MASS-SL（无调度、简单最短路）比较；正文称相对随机映射平均值平均降低10%，并低于Monte Carlo找到的最低丢包百分比。不是每应用同一绝对百分点，也不是随机重复的误差棒类型已确定（精确v1未明确区间统计定义）。纵轴称Spike Loss Ratio，不是精度；这是周期级网络模拟结果。

**数据 → 画法：** 随机方法与启发式比较时，报告样本数、相对或绝对差值并定义误差棒；横轴保留相同工作负载及配置。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f7"></a>
## 原图卡：MASS · 以能耗为目标的映射与随机搜索基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MC 50至250与MASS-DE六应用归一化互连能耗比较](../experimental/assets/arxiv-2025-mass-ladder-F7.png)](../experimental/assets/arxiv-2025-mass-ladder-F7.png)

**F7，物理 p7，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f7) · [原文](https://arxiv.org/pdf/2506.11286v1#page=7)。

**先看图：** 为什么随机搜索在mnist找到的最低能耗仍可能比MASS-DE低？是否能据低能耗直接认定映射更好？

<details><summary>核对答案与选图建议</summary>

§5.1：MASS-DE以动态能耗为目标且未加入调度；正文报告较Monte Carlo平均能耗降低13.5%，但mnist最低随机能耗仍更低。原因之一是其目标函数不含丢包，丢掉的脉冲不再消耗后续传输能量；少做有效工作可能让能耗表面下降。F7轴标Norm. Energy，但正文/图注未唯一写明归一化参照；不推断具体分母或误差棒统计量，也不直接与F6不同目标的最优结果拼接。

**数据 → 画法：** 低能耗需要与成功送达工作量对读；归一化柱应明确分母，随机搜索误差棒和最值应注明。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f8"></a>
## 原图卡：MASS · 调度和路由对脉冲接收比例的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MASS-SL/TXS/SPXS/SR四种配置的六应用Spike Received Ratio](../experimental/assets/arxiv-2025-mass-ladder-F8.png)](../experimental/assets/arxiv-2025-mass-ladder-F8.png)

**F8，物理 p7，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f8) · [原文](https://arxiv.org/pdf/2506.11286v1#page=7)。

**先看图：** MASS-SL与MASS-SR的柱高差异代表只改路由吗？

<details><summary>核对答案与选图建议</summary>

§4.2/§5.2：MASS-SL无调度+普通最短路径；TXS加入拓扑交叉检查调度；SPXS用最短路径交叉检查调度；SR基于TXS并使用自定义排序路由。F8为Spike Received Ratio，与丢失比互补（正文），不能把接收比例误作丢包或神经网络识别精度；文中报告SPXS/SR在这六种模拟应用条件下实现零丢包。SL→SR同时改变调度和路由，若要分隔路由贡献应看TXS→SR；不能推出任意输入都零丢包。

**数据 → 画法：** 比较连续机制时保持版本与基线标识，成功送达率与丢失率明确互补方向，并说明是否一次改变多个因素。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f9"></a>
## 原图卡：MASS · 调度延迟代价与接收率对读

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种调度路由配置在六应用归一化延迟的分组柱](../experimental/assets/arxiv-2025-mass-ladder-F9.png)](../experimental/assets/arxiv-2025-mass-ladder-F9.png)

**F9，物理 p7，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f9) · [原文](https://arxiv.org/pdf/2506.11286v1#page=7)。

**先看图：** 无调度MASS-SL的延迟柱往往最低，为什么不能据F9单独选择它？

<details><summary>核对答案与选图建议</summary>

§5.2：F8表明无调度时大量脉冲丢失，F9表明其延迟较低。通过调度把冲突通信分开可增加时延以换取较多有效送达；SR相对SPXS保持零丢包并降低延迟（作者报告）。F9纵轴Norm. Latency，图注和相应正文未明确归一化基线或丢弃脉冲是否进入延迟统计，故不将柱值解释成绝对时延或所有发送脉冲的完成时间；结合F8再判断。

**数据 → 画法：** 将有效送达率和时延并列，说明丢失样本的处理方式及归一化参照；单独平均延迟不足以比较服务质量。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f10"></a>
## 原图卡：MASS · 单脉冲归一化能耗与有效传输

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![无调度与三种调度/路由策略的Norm. Energy per Spike](../experimental/assets/arxiv-2025-mass-ladder-F10.png)](../experimental/assets/arxiv-2025-mass-ladder-F10.png)

**F10，物理 p8，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f10) · [原文](https://arxiv.org/pdf/2506.11286v1#page=8)。

**先看图：** 为什么总互连能耗较低并不必然意味着每个脉冲的能耗低？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2：丢包会少消耗后续传输能量，却可能造成已消耗能量浪费。F10报告归一化energy per spike；调度策略总体更低，作者将其联系到F8更少丢包。F7是不同映射目标与随机方法下互连总能耗，F10是调度配置及单位脉冲能耗，不能据两图差值推断每次丢包的能耗。精确v1未在此段明确per spike按发送还是成功接收计数，也未唯一指明归一化基线；按原轴使用，不引入假定。

**数据 → 画法：** 效率图应注明有效工作分母（发送、送达或完成），与丢包率配对；不要将总量能耗和单位能耗视作同一个指标。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f11"></a>
## 原图卡：MASS · 四类互连的归一化能耗比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MeshNoC、ButterflyNoC、NeuSB与MASS-SR六应用归一化总能耗](../experimental/assets/arxiv-2025-mass-ladder-F11.png)](../experimental/assets/arxiv-2025-mass-ladder-F11.png)

**F11，物理 p8，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f11) · [原文](https://arxiv.org/pdf/2506.11286v1#page=8)。

**先看图：** MASS-SR每组柱都较低，能否说其物理芯片能耗和面积均实测更低？

<details><summary>核对答案与选图建议</summary>

§5.3：四类架构在同一SNN任务集合的周期级网络模拟，(F11)原图MeshNoC每组约1，符合以Mesh为比较基础（F13正文明确Mesh归一化，F11图注未单独明写其分母）。作者报告MASS-SR平均能耗相对于MeshNoC约低至1/3.48，相对于ButterflyNoC约1/5.47，能耗下降与路由开关数、无缓冲结构相关。F11不是芯片实际能耗或面积测量，且正文的面积讨论不能仅凭图中能耗推出；延迟应另看F12。

**数据 → 画法：** 多架构对比建议相同工作负载下并列归一化量，再明确每组基线；面积和能耗必须分别给出证据。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f12"></a>
## 原图卡：MASS · 四类互连的对数延迟比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MeshNoC、ButterflyNoC、NeuSB与MASS-SR在对数轴的归一化延迟](../experimental/assets/arxiv-2025-mass-ladder-F12.png)](../experimental/assets/arxiv-2025-mass-ladder-F12.png)

**F12，物理 p8，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f12) · [原文](https://arxiv.org/pdf/2506.11286v1#page=8)。

**先看图：** 柱高相差一截能否视为线性增加？MASS-SR能耗优势是否也意味着时延优势？

<details><summary>核对答案与选图建议</summary>

§5.3：F12纵轴Normalized Latency (log scale)，MeshNoC各应用约为1，不能用柱高差当线性差值。作者报告MASS-SR平均较MeshNoC延迟为1.24倍、最大约1.7倍，归因于脉冲流量调度；NeuSB延迟最低但需要更多专用线与面积（正文，非F12量化结果）。这些是目标互连模拟延迟，并非运行仿真器花费的时间，也不证明所有采样周期下均可接受。F11与F12优势方向不同。

**数据 → 画法：** 当量级差异大时标清对数轴、归一化参考和实际数值；若能耗和延迟取舍，分开报告，不由其中一个推断另一个。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-f13"></a>
## 原图卡：MASS · 能量延迟乘积与两单项指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四类互连在六应用归一化EDP对比](../experimental/assets/arxiv-2025-mass-ladder-F13.png)](../experimental/assets/arxiv-2025-mass-ladder-F13.png)

**F13，物理 p8，arXiv:2506.11286v1，样本外神经形态互连映射、调度与路由研究。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-mass-ladder.md#mass-f13) · [原文](https://arxiv.org/pdf/2506.11286v1#page=8)。

**先看图：** EDP较低是否说明能耗和延迟一定都更低？如何与F11/F12对读？

<details><summary>核对答案与选图建议</summary>

§5.3明确F13以Mesh NoC归一化EDP（energy-delay product）。EDP综合能量和延迟的乘积；较低的EDP可以由能量明显下降而延迟小幅增加得到，F11/F12正展示这种取舍。NeuSB多数应用EDP低于MASS-SR，但正文指出需要较大面积，非本图面积实测；不能以EDP一个数直接宣称MASS-SR每项都最优。也不能将跨应用的平均归一化能耗与平均归一化延迟相乘当作原图每应用的EDP，须匹配同一观测与分母。

**数据 → 画法：** 综合指标说明定义、基线和聚合顺序，并保留两项原始指标；面积等不进入乘积的约束另列。 对读同源 [F3 软件流程](../gallery/papers/arxiv-2025-mass-ladder.md#f3)、[F4 路径交叉](../gallery/papers/arxiv-2025-mass-ladder.md#f4)、[F5 时间组](../gallery/papers/arxiv-2025-mass-ladder.md#f5)。

</details>

<a id="mass-terapool-edp"></a>
## 对读练习：同叫 EDP，为什么一篇画三张图，另一篇画双轴？

先打开 [MASS F11 能耗](#mass-f11)、[F12 延迟](#mass-f12)、[F13 EDP](#mass-f13) 与 [TeraPool F13 指令能量分解及 EDP](experimental-system-performance.md#terapool-f13)。在看正文之前，尝试回答：

- 两篇 EDP 的纵轴都可以直接互相比较吗？分别对什么对象统计？
- MASS-SR 的 EDP 优于传统 NoC，能否画成“能耗和延迟同时降低”的一张图？
- TeraPool 采用 9-cycle remote Group 访存配置，红色点能否直接替代后面的应用级性能评价？

<details><summary>展开：按图核对、回查原文，再决定怎么画</summary>

| 比较层次 | MASS | TeraPool |
|---|---|---|
| 横轴的实验对象 | 六个 SNN 应用；每个应用比较四类互连架构 | 不同访存位置或计算指令；每种比较 7/9/11-cycle remote Group 访问配置 |
| 能量与延迟的表示 | F11 与 F12 分图，F13 明示以 Mesh NoC 作 EDP 归一化参考 | F13 左轴按能量来源堆叠，右轴红菱是每种指令的 EDP（pJ·ns）；典型 0.80 V、25 °C |
| 可以支持的判断 | §5.3 指出 MASS-SR 延迟平均为 Mesh NoC 的 1.24 倍，仍可能凭较低能量获得较低 EDP；能否满足应用采样周期和面积约束是其他问题 | §6.3 指出 9-cycle、850 MHz 配置对多数操作给出较好的能量/延迟取舍；F14 才另外考察该配置的 kernel 性能、停顿及指令组成 |

**核对原文：** [MASS v1，物理第8页，§5.3](https://arxiv.org/pdf/2506.11286v1#page=8)；[TeraPool v1，物理第10页，§6.3](https://arxiv.org/pdf/2603.01629v1#page=10)。TeraPool 的指令能量来自实现设计分析，不是实测芯片功耗；MASS 是目标互连模拟比较。两者不是同一工作集或同一基准，不做跨论文 EDP 数值排名。

**数据 → 画法：** 如果同一工作负载的两项指标与乘积都重要，采用 MASS 的三幅对齐分图，保留各分母和图例；如果要说明不同能量组件以及同一个操作的综合取舍，采用 TeraPool 的堆叠柱配独立 EDP 点，标清双轴、工况与评价单位。如果原始能量和延迟并非同一次观测或对同一对象聚合，先解决指标定义，不能直接相乘构造对照图。原图已分别入库，本练习不新增或重绘图片。

</details>

<a id="naviq-f6"></a>
## 原图卡：Naviq · HBM NMU 位置与流数扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种DMA writer放置在1、2、4、8、16个流上的聚合Gb/s及端点值](../experimental/assets/arxiv-2026-naviq-F6.png)](../experimental/assets/arxiv-2026-naviq-F6.png)

**F6，物理 p6，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f6) · [原文](https://arxiv.org/pdf/2611.02023v1#page=6)。

**先看图：** 16流的1338 Gb/s是一个HBM端口速率，还是整体工作负载吞吐？

<details><summary>核对答案与选图建议</summary>

§5.2：每个独立flow 1MB，1–16 flow；AES RTL 400MHz、NoC 1GHz，模拟CPU先配置，计时从traffic generator释放到最后AXI4-MM write response，排除CPU setup。16流 HBM-local 1338 Gb/s、top/middle/bottom 863/600/554，vertical约191并在4流后平台期。聚合写吞吐不是单端口带宽或每流速度，16是此次测试的上限；不同配置的路由共享及放置会同时影响结果，不是所有拓扑同一最优。

**数据 → 画法：** 扩展曲线标明每流还是固定总工作量、聚合范围、终点和排除阶段；位置用系列保持其图例，与目标连接图对读。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="naviq-f7"></a>
## 原图卡：Naviq · 路由策略的时间平均缓冲占用热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bad Path、High Overlap、Diverse Path及Shortest Path的四幅占用空间热图](../experimental/assets/arxiv-2026-naviq-F7.png)](../experimental/assets/arxiv-2026-naviq-F7.png)

**F7，物理 p7，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f7) · [原文](https://arxiv.org/pdf/2611.02023v1#page=7)。

**先看图：** 亮色更集中是否直接给出每条路径的P99事务延迟？

<details><summary>核对答案与选图建议</summary>

§5.4：tornado流量；端点放置、源目的映射、生成器不变，比较四路由策略。每seed四源各5000读写，3个matched seeds，per-source/direction池化15000事务计算P99。F7是空间平滑的时间平均router buffer occupancy共享色标示意，图未显示定量色条，因此不能读精确占用数，也不是延迟分布。表3分别列最坏源读写P99与平均hop；diverse平均44.5 hops较shortest 43.0更长但P99较低，非所有流量的普遍因果。

**数据 → 画法：** 空间热图标明统计量、空间平滑、时间范围及共享色标，最好给完整数值刻度；延迟P99和资源占用不可互相替代。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="naviq-f8"></a>
## 原图卡：Naviq · 链路带宽时间序列与失败握手热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![700周期窗口的AXIS带宽与节点失败握手空间计数](../experimental/assets/arxiv-2026-naviq-F8.png)](../experimental/assets/arxiv-2026-naviq-F8.png)

**F8，物理 p7，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f8) · [原文](https://arxiv.org/pdf/2611.02023v1#page=7)。

**先看图：** 左图带宽下降和右图热点足以唯一定位故障吗？

<details><summary>核对答案与选图建议</summary>

§5.5：人为注入同步FIFO功能故障的调试案例。左为700 cycles窗口平均、模拟时间 µs、MB/s，若干链路约1.5µs后下降，右为空间失败握手计数（0–6k色标），不代表持续时间或丢包率；与F4配置交叉定位 M1.2/M2.2/M3.2，再查F9具体信号。两图缩小排查范围，但不能仅凭热点证明根因；原文用RTL检查确认。

**数据 → 画法：** 时间与空间诊断分面，写清窗口和计数口径，保存链路ID供与结构图、事件图对照。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="naviq-f9"></a>
## 原图卡：Naviq · AXI4 Stream ready/valid 的局部事件顺序

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![S6、S4、S2模拟信号状态随µs变化，四种颜色图例为Ready & Valid、Ready Only、Valid Only、Neither](../experimental/assets/arxiv-2026-naviq-F9.png)](../experimental/assets/arxiv-2026-naviq-F9.png)

**F9，物理 p7，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f9) · [原文](https://arxiv.org/pdf/2611.02023v1#page=7)。

**先看图：** S6较早停顿是否仅凭一张状态图便能证明其内部逻辑故障？

<details><summary>核对答案与选图建议</summary>

§5.5：F9 是模拟器输出的局部 ready/valid 状态图，S6先于S4/S2降低ready；黄色 Valid Only 段表示当前未握手，图仅展示选定时间窗口和三条链路。结合F8与F4定位附近问题，但先后顺序本身不是根因证明；作者另检查 RTL 后确认注入故障。不是硬件示波器实测波形，也不是全系统执行序列。

**数据 → 画法：** 事件泳道保留共同时间轴、状态图例与链路标识；时序缩略图配合完整连接图及独立验证，不能把关联直接当因果。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="naviq-f10"></a>
## 原图卡：Naviq · HBM 控制器队列和未完成写操作诊断

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![控制器0四端口队列占用及十个NMU链路AXIMM outstanding writes随模拟纳秒变化](../experimental/assets/arxiv-2026-naviq-F10.png)](../experimental/assets/arxiv-2026-naviq-F10.png)

**F10，物理 p8，arXiv:2611.02023v1，样本外 FPGA SoC 混合 C++／RTL 周期级模拟器。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-naviq.md#naviq-f10) · [原文](https://arxiv.org/pdf/2611.02023v1#page=8)。

**先看图：** 两图上限低是否说明整个HBM控制器只有两个队列槽或仅一个端口？

<details><summary>核对答案与选图建议</summary>

§5.6 比较的是所选 Controller 0 四个端口的 queue occupancy（上图）与所选 NMU links 的 outstanding write count（下图），不是模型配置容量或整个HBM并行能力。上图低占用，下图每生成器至多一个未完成写；作者另外查到配置的地址行局部性差与单 outstanding 限制，两条件共同减少内存级并行性。每条波形是目标模拟ns，不是宿主计时，也不能从图直接计算每端口吞吐。

**数据 → 画法：** 分别画队列和在途请求的绝对计数，共用时间单位并标观测范围；并行度上限、实际占用和吞吐另明示。 同源对读 [F2 模型总览](../gallery/papers/arxiv-2026-naviq.md#f2)、[F3 RTL接入](../gallery/papers/arxiv-2026-naviq.md#f3)、[F4 逻辑配置](../gallery/papers/arxiv-2026-naviq.md#f4)。

</details>

<a id="blackwellstudy-f8"></a>
## 原图卡：Blackwell F8：Grace C2C方向与NUMA距离对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GB300 local/remote socket H2D、D2H、bidirectional三种绝对copy带宽柱](../experimental/assets/arxiv-2026-blackwell-study-F8.png)](../experimental/assets/arxiv-2026-blackwell-study-F8.png)

**F8，物理 p47，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f8) · [原文](https://arxiv.org/pdf/2612.19167v1#page=47)。

**先看图：** 双向柱是否可以当成任一方向的单向链路峰值？

<details><summary>核对答案与选图建议</summary>

Appendix H.1 cudaMemcpy测量local约211/194 GB/s、remote约126/124（图读数），kernel-streaming对照211/194 vs126/122。双向是同时读写合成量，不能作为单向吞吐。local/remote约1.7×；随机cold-line load latency另在Table54相对于同probe HBM为2.2/3.0倍。C2C读211 GB/s约自身HBM 7TB/s的3%。

**数据 → 画法：** 按方向分组local/remote且明确双向聚合定义；延迟另用不同指标呈现，不以带宽像素推单请求延迟。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f9"></a>
## 原图卡：Blackwell F9：rack-scale总线与算法带宽对读

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GB200 NVL72 上busbw多种collective，下同一all-reduce的algbw；log2 GPU数](../experimental/assets/arxiv-2026-blackwell-study-F9.png)](../experimental/assets/arxiv-2026-blackwell-study-F9.png)

**F9，物理 p50，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f9) · [原文](https://arxiv.org/pdf/2612.19167v1#page=50)。

**先看图：** 上图all-reduce从681升至933 GB/s是否说明每GPU实际payload速率同步提高？

<details><summary>核对答案与选图建议</summary>

§H.2 17 nodes×4 GPU，32GiB消息，末点68（18节点中1 host故障）。all-reduce busbw=algbw×2(n−1)/n；同runs下图算法带宽454–488 GB/s近乎稳定，busbw增长主要归一化因子。上图all-gather/RS/A2A到64，末68波谷F12展开。虚线928.2是rack-acceptance参考，不是链路物理峰值。

**数据 → 画法：** 同一横轴上下分离换算前后的带宽，注明换算式、末端真实GPU数、不同collective数据缺失和参考线出处。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f10"></a>
## 原图卡：Blackwell F10：同节点NVLink与InfiniBand控制变量对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GB200同8GPU/2node各collective的NVLink与IB busbw成对柱和倍率](../experimental/assets/arxiv-2026-blackwell-study-F10.png)](../experimental/assets/arxiv-2026-blackwell-study-F10.png)

**F10，物理 p50，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f10) · [原文](https://arxiv.org/pdf/2612.19167v1#page=50)。

**先看图：** 3.5×/3.6×差距可否全部归于物理链路？

<details><summary>核对答案与选图建议</summary>

§H.2 同节点及binary，仅移除ComputeDomain使跨节点流量走4-rail IB；32GiB。all-reduce和A2A IB达到线速附近（algbw约193/200 GB/s、A2A约97% wire），对应2.5×与8.0×差距。AG/RS用层级调度未达wire，3.5×/3.6×混合fabric与软件影响。图用busbw，IB物理line rate是另一个口径，不能直接比较。

**数据 → 画法：** 控制变量图成对固定节点、程序、消息大小，倍率标同一操作内；给相同运行的wire利用率另作解释而不是把每项差异全归硬件。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f11"></a>
## 原图卡：Blackwell F11：无多节点NVLink域的扩展反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![x86 B200 NDR-400 IB 8GPU/node，NVLS/NVLSTree、CollNet SHARP及Ring的8–512 GPU busbw](../experimental/assets/arxiv-2026-blackwell-study-F11.png)](../experimental/assets/arxiv-2026-blackwell-study-F11.png)

**F11，物理 p51，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f11) · [原文](https://arxiv.org/pdf/2612.19167v1#page=51)。

**先看图：** 512 GPU点是否是作者这次从8到512全部复跑？

<details><summary>核对答案与选图建议</summary>

§H.2 同集群2026年5月64节点运维扫点导入（NCCL2.28.9、12 IB rails，Table9）；本研究仅用8/12 rails两节点复核两个点，不能称完整512GPU新实验。NVLS/NVLSTree超过2节点降至Ring约389GB/s；CollNet每点择优Direct/Chain，在≥4节点546–606（比Ring高40–56%），仍低于单节点in-switch与GB200 NVL72参考。跨部署、host、rail条件不同。

**数据 → 画法：** 扩展反例明确实测与导入来源、已复核点、固定消息32GiB和各点算法选择；将另一部署水平参照线标明非同配置。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f12"></a>
## 原图卡：Blackwell F12：节点规模的离散带宽平台与未解因果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![11–17节点all-gather/A2A按healthy/mild/deep背景三平台折线](../experimental/assets/arxiv-2026-blackwell-study-F12.png)](../experimental/assets/arxiv-2026-blackwell-study-F12.png)

**F12，物理 p52，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f12) · [原文](https://arxiv.org/pdf/2612.19167v1#page=52)。

**先看图：** 阴影三平台能否证明IB拓扑或prime-rank就是性能下降根因？

<details><summary>核对答案与选图建议</summary>

§H.2 相邻11≈12、13≈14，同一部署64等节点数非单调；channel layout诊断deep/healthy均32-channel最小跳环，作者排除单纯拓扑及prime-rank解释，但per-rank-count protocol/chunk tuning原因仍待查。all-reduce NVLS每点不受影响（12节点亦936 GB/s）。图纵轴busbw、4GPU/node，32GiB，不可单从分段颜色断定因果。

**数据 → 画法：** 非单调异常逐节点采样而非只画2的幂；颜色仅表示观察分组，把反例和待验证原因写清。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f13"></a>
## 原图卡：Blackwell F13：单个multicast对象的原语聚合带宽上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GB200 NVL72跨节点4到68 ranks的multimem.ld reduce aggregate曲线、746渐近线](../experimental/assets/arxiv-2026-blackwell-study-F13.png)](../experimental/assets/arxiv-2026-blackwell-study-F13.png)

**F13，物理 p52，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f13) · [原文](https://arxiv.org/pdf/2612.19167v1#page=52)。

**先看图：** 为什么上限约746GB/s，而F9 NCCL NVLS能高于900GB/s？

<details><summary>核对答案与选图建议</summary>

§H.2 单multicast object跨整个communicator，8 ranks约727，渐近746GB/s，接近单node B200 NVLS primitive725。F9 NCCL跨多个对象channel parallelism，68 ranks约926，且F9为collective busbw；并非同单对象原语的容量反例。log2 rank轴末点实际68。

**数据 → 画法：** 单原语扩展曲线标明对象数和聚合边界，以渐近参考表达饱和；和多channel框架比较时单独标单位和层级。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="blackwellstudy-f14"></a>
## 原图卡：Blackwell F14：同机架强制NCCL算法的两规模对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GB200 NVL72 8和68 GPU各Ring Tree NVLS all-reduce busbw，NVLS相对Ring增幅](../experimental/assets/arxiv-2026-blackwell-study-F14.png)](../experimental/assets/arxiv-2026-blackwell-study-F14.png)

**F14，物理 p53，arXiv 2612.19167v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-blackwell-study.md#blackwellstudy-f14) · [原文](https://arxiv.org/pdf/2612.19167v1#page=53)。

**先看图：** +21%和+33%是相对8GPU自身还是该规模同组Ring？

<details><summary>核对答案与选图建议</summary>

§H.2 32GiB强制NCCL_ALGO，Ring 696≈695GB/s、Tree 540/601，NVLS 841/925。+21%与+33%均为各规模NVLS相对Ring，非68相对8的扩展倍率。NCCL2.29.2 NVLSTree这几操作无法强制（ncclInvalidUsage），未画不代表零。限同NVL72 domain，不外推x86 IB；F11反例。

**数据 → 画法：** 比较算法的成对尺度用同组参考与绝对柱值，空缺解释为未能执行而非性能零，标代码版本与强制配置。 对读 [机制图](design-specialized-continued.md#case-blackwell-study)。

</details>

<a id="heterodiloco-f4"></a>
## 原图卡：HeteroDiLoCo F4：AMD同资源配置的收敛曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左右perplexity与loss随inner steps，三种拓扑及双组FP32/UINT8](../experimental/assets/arxiv-2026-heterogeneous-diloco-F4.png)](../experimental/assets/arxiv-2026-heterogeneous-diloco-F4.png)

**F4，物理 p7，arXiv 2612.39911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneous-diloco.md#heterodiloco-f4) · [原文](https://arxiv.org/pdf/2612.39911v1#page=7)。

**先看图：** 单组9.69比FSDP10.86低，能否认定实际训练更快？

<details><summary>核对答案与选图建议</summary>

§5/6.1：FSDP、单/双组DiLoCo配置见F2，终点同约88k inner training steps；终点困惑度10.86、9.69、双组FP32 9.94/UINT8 9.95；loss 2.39、2.27、双组2.30。横轴不是时间或token吞吐，不能从更低困惑度推出更少wall time、通信能耗或实际WAN无影响；未报重复种子方差。

**数据 → 画法：** 同配置做收敛曲线两面板，写明step含义和最终值；若目标是系统速度须另画time-to-quality及资源。 对读 [机制图](design-systems-continued.md#case-heterogeneous-diloco)。

</details>

<a id="heterodiloco-f5"></a>
## 原图卡：HeteroDiLoCo F5：跨vendor与全AMD收敛比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![AMD-Nvidia与AMD的困惑度和loss双面板](../experimental/assets/arxiv-2026-heterogeneous-diloco-F5.png)](../experimental/assets/arxiv-2026-heterogeneous-diloco-F5.png)

**F5，物理 p7，arXiv 2612.39911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneous-diloco.md#heterodiloco-f5) · [原文](https://arxiv.org/pdf/2612.39911v1#page=7)。

**先看图：** 两线接近是否说明两个vendor性能和速度相同？左曲线为何不是从0步开始可见？

<details><summary>核对答案与选图建议</summary>

§6.2/§5：跨组MI250/V100 vs 全AMD，终点loss均3.49、perplexity 33.24/33.10。左图y轴30–60，早期高出范围不能从图读出；两面板同为inner steps，早期loss可见。没有wall time/网络测量，也没有显著性检验，因此只支持该运行收敛接近，不代表异构GPU性能等同、组内混用或实际跨洲。

**数据 → 画法：** 图例写终点值，轴裁剪明确且对齐比较变量；收敛近似不等于性能相同。 对读 [机制图](design-systems-continued.md#case-heterogeneous-diloco)。

</details>

<a id="heterodiloco-f6"></a>
## 原图卡：HeteroDiLoCo F6：组大小比例和模型规模分面收敛

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![40M 8:1/8:2/8:4与150M 8:1，七种校正组合与仅8:1有baseline](../experimental/assets/arxiv-2026-heterogeneous-diloco-F6.png)](../experimental/assets/arxiv-2026-heterogeneous-diloco-F6.png)

**F6，物理 p9，arXiv 2612.39911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneous-diloco.md#heterodiloco-f6) · [原文](https://arxiv.org/pdf/2612.39911v1#page=9)。

**先看图：** 40M 8:4的最小值能否宣称比150M配置更强？所有面板有同global batch对照吗？

<details><summary>核对答案与选图建议</summary>

§6.3/Table1：equal-sized、same global batch基线只在40M 8:1（16.77），其余面板没有该基线。8:1各方法16.19–16.67；8:2 LR/GW+LR 16.14，8:4 GW+LR 15.96；150M各方法10.94–10.97且LR+ML未运行。正文称含LR的40M在15.96–16.27内，表支持但不表示所有组合差异显著。150M是不同模型与训练时长（面板横轴终点不同），不能直接把跨面板困惑度差归因于GPU规模或速度。

**数据 → 画法：** 按模型/资源比做分面，保持同指标，标基线缺失、每个配置终点与未运行方法，勿比较不同规模的视觉斜率。 对读 [机制图](design-systems-continued.md#case-heterogeneous-diloco)。

</details>

<a id="heterodiloco-f7"></a>
## 原图卡：HeteroDiLoCo F7：异步和FedProx两项负结果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左二150M异步/同步的困惑度与loss，右8:4 proximal loss对LR+GW](../experimental/assets/arxiv-2026-heterogeneous-diloco-F7.png)](../experimental/assets/arxiv-2026-heterogeneous-diloco-F7.png)

**F7，物理 p9，arXiv 2612.39911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneous-diloco.md#heterodiloco-f7) · [原文](https://arxiv.org/pdf/2612.39911v1#page=9)。

**先看图：** 左异步曲线平台能直接证明stale gradient是唯一原因？右面板是否是同一组异步实验？

<details><summary>核对答案与选图建议</summary>

§6.4–6.5：150M异步约30k steps后停滞，终点14.58 vs同步baseline9.87、ML9.76、GW9.49；作者归因stale pseudo-gradients，但§4.4异步使用HALoS和不同FSDP wrapper，未单独控制所有框架差异。右为同步8:4 FedProx近端项，loss4.43 vs LR+GW2.83，约高57%，并非左实验或仅比较墙钟时间；目标函数修改也应核实记录loss定义。负结果不证明所有异步/FedProx设计均失败。

**数据 → 画法：** 保留失败曲线，分面明确方法与实验范围；不要把推测机制、不同目标和测量结果混为一谈。 对读 [机制图](design-systems-continued.md#case-heterogeneous-diloco)。

</details>

<a id="heterodiloco-f8"></a>
## 原图卡：HeteroDiLoCo F8：与F6配对的训练loss

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同模型和集群比例四分面，方法曲线及终点loss](../experimental/assets/arxiv-2026-heterogeneous-diloco-F8.png)](../experimental/assets/arxiv-2026-heterogeneous-diloco-F8.png)

**F8，物理 p13，arXiv 2612.39911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-heterogeneous-diloco.md#heterodiloco-f8) · [原文](https://arxiv.org/pdf/2612.39911v1#page=13)。

**先看图：** F6与F8两图看起来趋势相同，能当成两次独立验证吗？

<details><summary>核对答案与选图建议</summary>

附录A明确对应F6的同批训练loss。常见困惑度是exp(cross entropy)（如8:1终点2.78对应约16.1；四舍五入、采样口径使不必精确等于表），是相关质量度量而非独立运行。150M多数终点2.39，分辨率不足以证明相同；同F6基线仅40M 8:1，LR+ML 150M未运行。F6/F8均按step，不说明时间/资源开销。

**数据 → 画法：** 配对指标重用分面顺序、图例与配置标签，正文解释数学/统计关系；若高度冗余可正文留主要指标、附录保留辅助曲线。 对读 [机制图](design-systems-continued.md#case-heterogeneous-diloco)。

</details>

<a id="coordflow-f3"></a>
## 原图卡：CoordFlow F3：A2A并发与三round P2P的端口实测带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NODE与PIX/PXB分面，4MB/32MB均匀及MoE均匀/偏斜，A2A/P2P组柱与实测链路率虚线](../experimental/assets/arxiv-2026-coordflow-F3.png)](../experimental/assets/arxiv-2026-coordflow-F3.png)

**F3，物理 p3，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f3) · [原文](https://arxiv.org/pdf/2612.33453v1#page=3)。

**先看图：** 顺序P2P带宽更高是否表示总数据量较小？虚线是否PCIe理论峰值？

<details><summary>核对答案与选图建议</summary>

§3.1：两种四GPU PCIe4.0系统用NCCL，对同一数据量比较全对并发与每GPU每轮收发一peer的三轮P2P，纵轴每GPU口聚合入向带宽；虚线为measured link rate非理论峰。NODE跨host bridge并发吞吐大降；PIX/PXB近链路率，小消息P2P固定启动开销。拓扑和路由分布各有条件，不能推所有PCIe拓扑下串行必胜。

**数据 → 画法：** 按拓扑分面、相同流量配对方式并用真实测得链路率作参照；明确每port、方向与聚合口径。 对读 [机制图](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f4"></a>
## 原图卡：CoordFlow F4：单流及并发下每端口带宽与饥饿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NODE和PIX/PXB；CPU→GPU、GPU→CPU分块；H2D/D2H及D2D组成柱、实测link虚线](../experimental/assets/arxiv-2026-coordflow-F4.png)](../experimental/assets/arxiv-2026-coordflow-F4.png)

**F4，物理 p3，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f4) · [原文](https://arxiv.org/pdf/2612.33453v1#page=3)。

**先看图：** 能否将H2D+D2D与D2H+D2D的柱子理解成完全同时完成的双向总速率？

<details><summary>核对答案与选图建议</summary>

§3.2及图注：四GPU同时开展各流，D2D是四GPU ring；NODE隔离H2D24.4和D2D24.8 GB/s/port，并发总18.6且H2D1.6，低于两单流。D2H优先期间D2D不前进，图注明确GPU→CPU仅统计D2H阶段，不把之后D2D纳入。交换拓扑H2D与D2D无总损失，host上行共享使全GPU host拷贝约为每GPU链路率1/4。纵轴per-port非所有GPU带宽和；两方向不是可相加同时结果。

**数据 → 画法：** 按端口方向分组、叠色显示不同流但同时说明观测窗口，尤其延后执行的流不可混入同期吞吐。 对读 [机制图](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f5"></a>
## 原图卡：CoordFlow F5：单GPU流对与D2D速率扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a第二流类型与两流带宽，b D2D push速率与总带宽、时间共享模型线和带宽损失阴影](../experimental/assets/arxiv-2026-coordflow-F5.png)](../experimental/assets/arxiv-2026-coordflow-F5.png)

**F5，物理 p4，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f5) · [原文](https://arxiv.org/pdf/2612.33453v1#page=4)。

**先看图：** 总带宽下降是否只是单流分到的份额减少？所有H2D同时并发都会出现collapse？

<details><summary>核对答案与选图建议</summary>

§3.2：在NODE固定GPU0 H2D，第二流为读取peer、写host或写peer。两个入向流共享入port仍保存总吞吐，host双向亦然；H2D入向+写peer出向则两个流都退化。b速率受控D2D push增加，聚合带宽近线性下降、偏离无损基线，而非仅重新分配固定容量；可能因为跨host桥出向阻塞H2D读请求，但该机制为解释而非直接测得内部因果。

**数据 → 画法：** 先用最小流对隔离竞争，再扫并发强度，绘制无损参考和实测偏离；把测量事实与猜测的微结构原因分开。 对读 [机制图](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f6"></a>
## 原图卡：CoordFlow F6：传输可提前完成的余量与重载时长

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a D2D/H2D完成到消费的slack频率，b 对数均值计算间隙与KV reload时间](../experimental/assets/arxiv-2026-coordflow-F6.png)](../experimental/assets/arxiv-2026-coordflow-F6.png)

**F6，物理 p4，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f6) · [原文](https://arxiv.org/pdf/2612.33453v1#page=4)。

**先看图：** 133 ms是否是TTFT？H2D余量大是否表示整个传输都能装进一次计算空隙？

<details><summary>核对答案与选图建议</summary>

§4.1：slack为当前传输完成到第一次使用之间的时间，D2D临界collective近零，预取H2D可有数十/百ms；b均值完整reload133ms vs collectives间计算gap1.9ms（约70×），不同时间量，均不是TTFT。a频率图按各流样本归一，样本数及完整设置在图注未提供，不能当普适分布。DMA描述符不能中途抢占故需要chunk边界。

**数据 → 画法：** 同文用分布表达不同任务紧迫性、用对数绝对值表达时间尺度差；明确两个时间的起止，勿把余量等同拷贝持续时间。 对读 [机制图](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f7"></a>
## 原图卡：CoordFlow F7：逐MoE层计算与通信重叠组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三策略水平堆叠，Compute only、Compute+link、Link only](../experimental/assets/arxiv-2026-coordflow-F7.png)](../experimental/assets/arxiv-2026-coordflow-F7.png)

**F7，物理 p5，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f7) · [原文](https://arxiv.org/pdf/2612.33453v1#page=5)。

**先看图：** Compute+link部分是否应分别算进两次总时延？零空闲是否等于通信耗时为零？

<details><summary>核对答案与选图建议</summary>

§4.1：分别比较仅隔离、仅重叠及zero-idle；横条以层wall latency分成纯计算、重叠、暴露链路三段，重叠只计一次。隔离去除竞争但无重叠，单纯重叠仅隐藏部分通信，细粒度round/pipeline提高重叠比例并填补空隙；图仍有暴露通信。图及邻近正文没有该小图独立具体负载/重复统计，不能按普适倍数或全请求TTFT解释。

**数据 → 画法：** 画互斥时间状态比直接相加compute time和transfer time更能解释整体延迟；要比较整个系统还需端到端图与完整配置。 对读 [机制图](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f14"></a>
## 原图卡：CoordFlow F14：专家卸载随负载的TTFT/TBT加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3硬件×2工作负载×2指标小多图，vLLM虚线1、FluxMoE与CoordFlow](../experimental/assets/arxiv-2026-coordflow-F14.png)](../experimental/assets/arxiv-2026-coordflow-F14.png)

**F14，物理 p9，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f14) · [原文](https://arxiv.org/pdf/2612.33453v1#page=9)。

**先看图：** 可否用同一像素高度比较各硬件的绝对TTFT？LooGLE横轴与LongBench是否相同？

<details><summary>核对答案与选图建议</summary>

§7.1–2：Qwen3-30B-A3B卸载12.5% experts，以vLLM layer-prefetch为每条件归一基准1；均值TTFT/TBT加速比越大越好，分面轴范围和负载点不同，不能比较绝对秒数或直接跨图求比。两NODE上高负载相对FluxMoE TTFT1.52–2.19×、TBT1.17–1.43×；PIX/PXB相对FluxMoE平均约1.02/1.01×，相对vLLM则2.16/1.33×，不是同一分母。平台CPU/拓扑亦不同，非只改一个link控制实验。

**数据 → 画法：** 同一指标分面按硬件与负载，保持基准线并标分母和各图轴范围；若跨机器绝对比较，应另外报告绝对latency。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f15"></a>
## 原图卡：CoordFlow F15：KV卸载随返回会话到达率的加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3硬件×2工作负载×TTFT/TBT，SGLang 1、Strata/CoordFlow](../experimental/assets/arxiv-2026-coordflow-F15.png)](../experimental/assets/arxiv-2026-coordflow-F15.png)

**F15，物理 p9，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f15) · [原文](https://arxiv.org/pdf/2612.33453v1#page=9)。

**先看图：** F15的turns/s等同F14的req/s吗？相同1.2×是否表示两种卸载节约相同毫秒？

<details><summary>核对答案与选图建议</summary>

§7.1–2：Qwen3-32B四路TP、返回会话触发KV reload；横轴turns/s，F14是专家卸载req/s；均值指标对同条件SGLang归一，不是F14的vLLM。NODE高负载相对Strata TTFT1.03–1.39×、TBT1.12–1.27×；PIX/PXB平均对SGLang TTFT1.17、TBT1.12×，LongBench TBT近Strata、LooGLE提升1.10–1.35×。论文归因于上下文/重载burst及拓扑，图不单独控制burst。

**数据 → 画法：** 保持组图视觉一致但明确归一基准及输入量定义改变；不要把不同workload和服务指标的speedup直接拼接比较。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f16"></a>
## 原图卡：CoordFlow F16：EPLB负载变化与阶段时延加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三硬件、LooGLE/LongBench、TTFT/TBT，以vLLM 1为虚线](../experimental/assets/arxiv-2026-coordflow-F16.png)](../experimental/assets/arxiv-2026-coordflow-F16.png)

**F16，物理 p10，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f16) · [原文](https://arxiv.org/pdf/2612.33453v1#page=10)。

**先看图：** 相对vLLM的增益是否都是避免CPU–GPU卸载竞争？曲线是否随负载单调上升？

<details><summary>核对答案与选图建议</summary>

§7.1–2：EPLB对Qwen3-30B-A3B每1500 steps专家再平衡，设备间migration与常规collective竞争，无host-device传输；对vLLM归一的TTFT平均改善1.21–1.8×、TBT1.21–1.48×跨三平台。组图中负载增大并非单调提升，部分点回落；不能用F14/15的host争用解释此图，也不能把TTFT和TBT当同一度量。

**数据 → 画法：** 对设备间争用使用与跨流实验相同的分面结构，独立描述触发周期和归一口径，保留非单调结果。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f17"></a>
## 原图卡：CoordFlow F17：上下文长度扫描的prefill速度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三硬件四DP+EP框架、不同token长度、以vLLM=1虚线](../experimental/assets/arxiv-2026-coordflow-F17.png)](../experimental/assets/arxiv-2026-coordflow-F17.png)

**F17，物理 p10，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f17) · [原文](https://arxiv.org/pdf/2612.33453v1#page=10)。

**先看图：** 1K/16K是上下文tokens还是请求数？prefill speedup等于整个生成阶段TBT吗？

<details><summary>核对答案与选图建议</summary>

§7.1–2：Qwen3-30B-A3B 4-way DP+EP，24请求batch，不同prompt长度；图为prefill TTFT speedup对vLLM，不是decode TBT或在线请求吞吐。PIX/PXB的1K点近vLLM，其他总体1.11–1.36×范围；VarioPath轮间barrier削弱增益，ThunderEP通过host DRAM转发在共享uplink受限（F18佐证带宽）。平台并非完全相同硬件。

**数据 → 画法：** 固定批量后按输入tokens扫描，对每种拓扑展示基准及不同传输方法；不把prefill指标泛化为端到端生成。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f18"></a>
## 原图卡：CoordFlow F18：D2D与Host链路效率独立对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NODE与PIX/PXB、GPU-GPU和CPU-GPU分组，各方法带宽相对CoordFlow](../experimental/assets/arxiv-2026-coordflow-F18.png)](../experimental/assets/arxiv-2026-coordflow-F18.png)

**F18，物理 p10，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f18) · [原文](https://arxiv.org/pdf/2612.33453v1#page=10)。

**先看图：** VarioPath在NODE的相对带宽约1是否说明端到端与CoordFlow相同？缺失柱是否代表零带宽？

<details><summary>核对答案与选图建议</summary>

§7.3：独立量化effective transfer bandwidth以同拓扑CoordFlow为1（注意F14–17以vLLM或SGLang为1）。GPU-GPU比较FluxMoE/Strata/ThunderEP/VarioPath，CPU-GPU仅前二，其他方法缺失非零值。NODE下VarioPath匹配链路率而F17仍慢，论文归因zero-idle重叠；PIX/PXB上ThunderEP走host聚合uplink效率低，offloaders相对CoordFlow在8%以内。无绝对GB/s比例跨硬件结论。

**数据 → 画法：** 单独画链路效率，与应用延迟对读能识别带宽和重叠贡献；明确分母变化及不适用类别。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f19"></a>
## 原图卡：CoordFlow F19：时间共享、优先抢占、zero-idle累加消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NODE两工作负载，1K–32K context、normalized batch time越低越好，累加策略组柱](../experimental/assets/arxiv-2026-coordflow-F19.png)](../experimental/assets/arxiv-2026-coordflow-F19.png)

**F19，物理 p10，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f19) · [原文](https://arxiv.org/pdf/2612.33453v1#page=10)。

**先看图：** +Zero Idle是独立策略还是前两项之上的组合？专家卸载组没有蓝条是否代表零耗时？

<details><summary>核对答案与选图建议</summary>

§7.4：以同条件vLLM batch time为1，越小越好，逐步加Time Sharing、Priority-Aware、Zero Idle，不是三种独立效果。Expert offload无反向dispatch-combine，zero-idle inactive，故蓝柱缺失非零；前两项分别改善5–23%与额外4–16%。EPLB无host copy、迁移为best-effort；长context计算占比上升使time-sharing边际收益下降，优先策略长context收益较大，短context可能有频繁抢占重启开销，zero-idle各长度进一步改善。

**数据 → 画法：** 累加消融以一致基准显示时延、注明不适用项；别将缺柱当0或累加百分比当相加独立贡献。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="coordflow-f20"></a>
## 原图卡：CoordFlow F20：卸载比例与专家再平衡周期的绝对TTFT

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![NODE两个参数扫描，TTFT(s)越小越好，6.25/12.5/25%专家和500/1500/3000 step周期](../experimental/assets/arxiv-2026-coordflow-F20.png)](../experimental/assets/arxiv-2026-coordflow-F20.png)

**F20，物理 p11，arXiv 2612.33453v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-coordflow.md#coordflow-f20) · [原文](https://arxiv.org/pdf/2612.33453v1#page=11)。

**先看图：** 两个横轴能否解释成同一个offloading压力变量？相同TTFT秒值是否为对应所有服务器均值？

<details><summary>核对答案与选图建议</summary>

§7.5：a扩大host DRAM experts比例，H2D与collective压力及vLLM阻塞增加；b缩短EPLB周期意味着更频繁设备间专家迁移，vLLM中断处理，CoordFlow近恒定；两个不同机制/workload，b仅列vLLM与CoordFlow（FluxMoE未列，不代表零），纵轴是NODE配置的平均绝对TTFT秒，不是所有平台归一化加速比。图注未给两个小图更细负载设置，不能用于跨工作负载效果比较。

**数据 → 画法：** 敏感性分面按各自参数含义和单位，绝对秒用于评估操作区间；注记不适用方法与固定的拓扑。 对读 [架构机制](design-systems-continued-2.md#case-coordflow)。

</details>

<a id="cxl-nic-f10"></a>
## 原图卡：CXL-NIC F10：请求组合与相对BF-3的median/p99

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两组8组合×64B/1500B柱，图底嵌入组合编号与请求映射表](../experimental/assets/micro-2025-cxlnic-F10.png)](../experimental/assets/micro-2025-cxlnic-F10.png)

**F10，物理 p10，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f10) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=10)。

**先看图：** Median和p99两组柱的100%是同一个绝对时间吗？为什么下面的表是图的一部分而不能裁掉？

<details><summary>核对答案与选图建议</summary>

§7.1/F10：Type-1 CXL-NIC，网络结构在host memory，比较8种CXL.cache请求组合下unloaded loopback。64B/1500B及median/p99各自对应BF-3基准，不共享绝对时间分母。组合0全部NC请求，64B/1500B的median降46%/32%、p99降49%/38%；组合4只改Rx为CO-write，相比组合0 median增15%/19%。原文关于Comb.2与Comb.1有歧义：表中两者同时区别TxD及Tx请求，不宜将其差分当成单一CO-read消融；若只比较TxD，可用0/2或1/3配对。同源F6展示轮询状态机制，F10展示延迟权衡，后续F11/F12吞吐另有分母。

**数据 → 画法：** 组合多时用编号与嵌入表减少横轴拥挤，保留映射及各面板基准；选择只变一个因素的配对比较，不用组合编号近邻替代消融。

</details>

<a id="cxl-nic-f11"></a>
## 原图卡：CXL-NIC F11：吞吐与理论上限归一化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Rx三种、Tx三种请求类型独立分组，纵轴理论吞吐比例](../experimental/assets/micro-2025-cxlnic-F11.png)](../experimental/assets/micro-2025-cxlnic-F11.png)

**F11，物理 p11，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f11) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11)。

**先看图：** F11中的100%是不是F12中100%的同一吞吐率？Rx 90%和Tx 62%能否相加为152%的带宽利用率？

<details><summary>核对答案与选图建议</summary>

§7.1/F11：400MHz FPGA单周期最多发一个64B CXL.cache request，理论吞吐约204Gbps（400M×64B×8=204.8Gbps，原文204）。连续1500B包、有持续可用descriptor、无host CPU瓶颈；Rx NC-write/NC-P达90%，CO-write73%；Tx NC-read62%，CO/CS48%。这是分别对相同理论请求速率上限归一化的Rx/Tx测试，不能相加成双向同时吞吐。F12则以各路径对应实测最大吞吐为100%，分母不同。文中归因涉及读写往返差别和TxD读取开销，结果没有独立测出两项的各自贡献。

**数据 → 画法：** 吞吐归一化明确注明理论上限公式、实际可达参考与方向；将不同分母的图并列时保留分母名称，避免误读100%。

</details>

<a id="cxl-nic-f12"></a>
## 原图卡：CXL-NIC F12：批大小扫描与各数据路径实测上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1500B包，batch 1/2/4/8/16/32，Rx/Tx相对最大吞吐](../experimental/assets/micro-2025-cxlnic-F12.png)](../experimental/assets/micro-2025-cxlnic-F12.png)

**F12，物理 p11，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f12) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11)。

**先看图：** 相同批大小下Rx和Tx的90%是否等于同样的Gbps？为什么不用F11的204Gbps做分母？

<details><summary>核对答案与选图建议</summary>

§7.1/F12：NC请求、1500B包，分别除以各自可达到的最大吞吐，不是理论204Gbps；Rx batch8达95%，Tx batch32达88%，较batch1约31%提升。批处理摊薄同步操作开销但图不报告单包排队/尾延迟，不能推出batch32在低负载也最优。F11给出饱和路径与理论限制，F12测逐批变化，两个图的百分比不可直接比较或相减。

**数据 → 画法：** 为批大小扫描画并列柱或线，注明两方向独立分母与负载；另测延迟才可评价批处理吞吐—时延权衡。

</details>

<a id="cxl-nic-f13"></a>
## 原图卡：CXL-NIC F13：四种packet buffer布局与分位数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![L1–L4在Median/p99中分别按64B/1500B归一化，纵轴从0.8开始](../experimental/assets/micro-2025-cxlnic-F13.png)](../experimental/assets/micro-2025-cxlnic-F13.png)

**F13，物理 p11，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f13) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=11)。

**先看图：** 纵轴从0.8起，L1等于1；如何解释L4柱高？L2/L3交换的是packet buffer还是descriptor ring？

<details><summary>核对答案与选图建议</summary>

§7.2/F13：Type-2 CXL-NIC，descriptor rings固定在host；L1 Rx/Tx buffer都host，L2 Rx NIC/Tx host，L3 Rx host/Tx NIC，L4都NIC。NC-write Rx completion、CO-read轮询，NIC-resident buffer使用host-bias D2D NC读写。各包长/分位数相对同条件L1；64B（1500B）Median L2高23%（38%）、L3高54%（35%）、L4高71%（74%）。柱轴0.8起，比较数字而非从截断基线量出的长度。F8是数据放置及请求机制图，F13在固定策略下检验位置；不能据此否定NIC memory所有优化，F14再看联合优化。

**数据 → 画法：** 布局对照采用图示编号与实验相同，注明固定descriptor位置和协议策略；归一化比例画1参考线，非零起点需明示，不用柱长作比率。

</details>

<a id="cxl-nic-f14"></a>
## 原图卡：CXL-NIC F14：联合优化布局与CC-NIC对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![64B至1500B包长两方案绝对延迟微秒柱](../experimental/assets/micro-2025-cxlnic-F14.png)](../experimental/assets/micro-2025-cxlnic-F14.png)

**F14，物理 p12，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f14) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=12)。

**先看图：** F13表明把buffer放NIC会变慢，F14为何仍能取得优势？这里的CC-NIC是原论文独立实机结果吗？

<details><summary>核对答案与选图建议</summary>

§7.2/F14：优化方案联合选择位置与请求：Rx descriptor/Rx buffer/Tx buffer放NIC，Tx descriptor放host；Rx使用NC-P，Tx使用device-bias NC-read等。对照CC-NIC由作者在本评价中按其writer-homed descriptor、host packet buffers及CS-read/CO-write等策略实现，不是直接拿别篇论文数据或把UPI硬件实测与FPGA直接相比。作者报64–1500B平均median低37%；是综合优化对比，不仅一个缓冲布局的独立收益，不能把F13 L4与F14差分写成某条请求单因素效果。

**数据 → 画法：** 机制图、受控布局实验与完整优化对照分开；正文写明复现基线的实现条件、统计量及联合改动，避免把综合结果误作消融。

</details>

<a id="cxl-nic-f15"></a>
## 原图卡：CXL-NIC F15：KVS读写混合与median/p99对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两对重复Read-only/Write-intensive分组，CXL-NIC与SNIC绝对微秒柱](../experimental/assets/micro-2025-cxlnic-F15.png)](../experimental/assets/micro-2025-cxlnic-F15.png)

**F15，物理 p12，MICRO 2025, pp. 1809–1823, exact author-hosted ACM conference-formatted PDF (15 pages); not claimed byte-identical to publisher download，固定100篇样本；作者托管会议排版稿，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-micro-2025-cxlnic.md#cxl-nic-f15) · [原文](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=12)。

**先看图：** 原图两组重复工作负载但未直接标Zipfian/Uniform，能不能只看图确定顺序？为何不能以F14包loopback代替KVS结果？

<details><summary>核对答案与选图建议</summary>

§7.2/F15：100% GET（read-only）、50% GET/50% PUT（write-intensive），分别使用Zipfian和uniform访问分布。图内没给两大组分布名称，正文说Zipfian read-only相对SNIC median低18%、p99低39%，转换uniform使CXL-NIC两种工作负载median平均增20%；据此与柱值对照，右半更符合Zipfian、左半更符合uniform，这是结合正文的推断，不是图内显式标签。该图以KVS请求为单位，F14是网络包往返。不应把两者延迟差当成纯网络开销；本文也未给本图每组绝对采样次数。

**数据 → 画法：** 多级分类必须在图中标完整工作负载及分布（月牙式括号或分面标题），为每组分别展示median和p99；如果图中省了变量名，读者应回正文核对，不靠颜色猜。

</details>

<a id="accio-f1"></a>
## 原图卡：Accio F1：RTT分布断轴与多进程复用代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六条RTT CDF曲线，横轴8–14与48–54微秒断开，DPDK单进程、1/8/32倍复用与TCP/UDP sockets](../experimental/assets/nines-2026-accio-F1.png)](../experimental/assets/nines-2026-accio-F1.png)

**F1，物理 p6，NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-accio.md#accio-f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=6)。

**先看图：** 图中两组曲线为何用断轴？DPDK 1x Multiplexing与Single Process是同一个实验吗？

<details><summary>核对答案与选图建议</summary>

§2.3/F1：两台FreeBSD服务器和Intel X710 NIC上的ping-pong，横轴RTT（µs），纵轴累计概率。DPDK单进程和加共享内存队列用于复用的1x、8x、32x是不同实现/进程组，不能把1x当作不复用；增加功能与复用会增加时延。TCP/UDP sockets曲线约50µs附近且接近；中间的14–48µs范围被省略，不能拿画面横向距离直接做比例。这里是传统路径的实机动机证据，不是后续Accio FPGA客户端处理时间，也不证明独立控制了复用与协议逻辑的所有变量。

**数据 → 画法：** 对明显分离的延迟分布可用断轴但必须画断点、保留单位和CDF完整纵轴；数值比值按真实刻度读，普通CDF和多进程扩展CDF的测量边界先核对。

</details>

<a id="accio-f5"></a>
## 原图卡：Accio F5：FPGA频率缩放估计与真实服务器对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三条平均包处理时间曲线，64至1024字节，真实服务器与FPGA 40x和200x缩放](../experimental/assets/nines-2026-accio-F5.png)](../experimental/assets/nines-2026-accio-F5.png)

**F5，物理 p16，NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-accio.md#accio-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=16)。

**先看图：** 三条曲线中哪条是服务器测量，哪两条来自同一FPGA观测？40×是从图4的标称2.6GHz推导的吗？

<details><summary>核对答案与选图建议</summary>

§8.1–8.2/F5：基准Linux socket ping-pong，10k UDP包，各平台启用内核调试条件一致，取客户端处理时间。FPGA网络接口硬件时间戳用于从软件RTT扣除网络等时间；50MHz对实际平均约2GHz服务器频率为40×，另取CoreMark性能差约200×，两条不是独立服务器测量，而是同一FPGA测量两种换算。40×调整结果比实机服务器略慢，200×更乐观，论文认为可给出估计范围；不能把这个估计当作所有CPU/NIC工作负载的形式上下界。图4架构频率2.6GHz是名义值。

**数据 → 画法：** 对原型到目标平台外推，用实测基线、两种换算口径和明确线型区分，注明尺度因子来源和同一输入测量，不能用两条估计曲线冒充重复实验。

</details>

<a id="accio-f6"></a>
## 原图卡：Accio F6：处理时间断轴与四方案延迟尺度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五条包大小对平均处理时间线，纵轴0–3.5与25–35µs断开，Accio 40x/200x与DPDK、Linux sockets、RDMA](../experimental/assets/nines-2026-accio-F6.png)](../experimental/assets/nines-2026-accio-F6.png)

**F6，物理 p17，NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-accio.md#accio-f6) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=17)。

**先看图：** 图上部为什么只有Linux sockets？图注描述顶部与底部两幅子图，原图是否真表示两套独立测量？

<details><summary>核对答案与选图建议</summary>

§8.3/F6：相同UDP echo对端，客户端为FPGA Accio或服务器上的三方案；横轴64–1024字节，纵轴客户端平均处理时间，不含对端处理。图内可见共享横轴和纵轴断点（上段25–35µs为Linux sockets，下段0–3.5µs主要为其他方案），与原图注top/bottom方案描述有出入；这里保留原图，按可见刻度和正文解释，不把两段当两个独立实验。Accio 40×和200×为缩放估计，非实测服务器产品；DPDK缺UDP TX NIC硬件时间戳，使用CPU库时间戳，对DPDK略有利。正文64B时Accio相对DPDK的改善是论文报告值，不能据图断轴识别整条RTT或独立PCIe开销。

**数据 → 画法：** 量级差异明显时断轴或局部放大要保证图注与实际布局一致；若对照方案时间戳测量范围不同，图例或正文明确边界，不能把均值当成尾延迟。

</details>

<a id="accio-f7"></a>
## 原图卡：Accio F7：人为减速与单核CPU占用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四方案单核CPU使用率，横轴测试服务器减速率0至40](../experimental/assets/nines-2026-accio-F7.png)](../experimental/assets/nines-2026-accio-F7.png)

**F7，物理 p18，NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-accio.md#accio-f7) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=18)。

**先看图：** Accio 40x标签意味着CPU使用率也除以40吗？横轴40代表64个线程还是对端响应减速？

<details><summary>核对答案与选图建议</summary>

§8.5/F7：在FPGA端发送10000个64B UDP包，实测CPU占用而非将CPU利用率按频率除以40。测试服务器人为延缓响应近似FPGA与服务器相同速度；横轴为对端减速率。40×时正文报告Accio 33%、Linux sockets 54%；DPDK/RDMA busy polling近满占用（图中点约94%与98%，正文将其概述为100%）。该纵轴为单核占用率而非功耗或所有核CPU时间，减速是本实验控制变量，不是网络带宽扩展。

**数据 → 画法：** CPU占用与等待条件联动时画参数扫描曲线；注明单核/全机口径、是否原始测量及对端条件。区分近似值与图中观测值，避免把占用降低直接等同节能。

</details>

<a id="accio-f8"></a>
## 原图卡：Accio F8：多连接CDF与核数边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种方案、T=1/4/64并发进程的九条客户端处理时延CDF](../experimental/assets/nines-2026-accio-F8.png)](../experimental/assets/nines-2026-accio-F8.png)

**F8，物理 p19，NINeS 2026, OASIcs 139, article 21, pp. 21:1–21:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-nines-2026-accio.md#accio-f8) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.21/OASIcs.NINeS.2026.21.pdf#page=19)。

**先看图：** T=1、4、64是不同包数、线程数还是并发连接处理进程？曲线重叠能否证明超过64个连接也无额外开销？

<details><summary>核对答案与选图建议</summary>

§8.6/F8：每个UDP客户端发送100k个64B包，T是并发进程数，使用不同进程/连接对；Accio 40×为缩放客户端处理时间结果。实际FPGA只有4核，1/4并发较接近，64并发有上下文切换开销；DPDK复用通过共享内存FIFO，若干曲线几乎重叠；RDMA利用多queue pairs，本实验未触及其硬件QP上限。CDF给出延迟分布而非系统吞吐率或任意并发上限。不同协议路径、计时边界和设备的结果应结合F4与§8.1解释。

**数据 → 画法：** 把系统方案设为颜色、并发级别设为标记，保持相同CDF横纵轴；注明硬件资源阈值、每组请求数和是否达到支持上限，重叠不代表任意扩展都不变。

</details>
