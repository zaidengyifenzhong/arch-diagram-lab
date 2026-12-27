# HPC 实机测量：性能、功率、能效与扩展性

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

对读同一台机器上的微基准和应用强扩展：节点配置、核心/线程数、ISA、频率、网络和功率计量是不同的控制变量。功率（W）、吞吐量（工作量/s）、能效（工作量/J）及任务能量（J）不能直接互换。


<a id="gracemn5-f2"></a>
## 原图卡：Grace MN5 F2：不同ISA与精度的整节点FMA吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六组双柱，NGP/ GPP对照各自标量与SIMD ISA、DP/SP，TFLOP/s及误差条](../experimental/assets/arxiv-2026-grace-mn5-F2.png)](../experimental/assets/arxiv-2026-grace-mn5-F2.png)

**F2，物理 p14，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f2) · [原文](https://arxiv.org/pdf/2612.39342v1#page=14)。

**先看图：** NEON和AVX2是否指相同向量宽度？整节点吞吐能直接等同单核？

<details><summary>核对答案与选图建议</summary>

§3.5.1、§4.1.1：无依赖FMA汇编微核，NGP144核、GPP112核，默认频率（GPP turbo）。NEON/SVE128位，AVX2 256位，AVX512有512位。Table5 DP SVE vs AVX512 单核52.2 vs79.6 GFlop/s，整节点7303.8 vs8795.0 GFlop/s；整节点比约1.2而单核约1.52。NGP NEON/SVE共享4条128位管线，AVX512有降频，不能只按位宽比例预测吞吐。5次重复中位数、min–max误差条，不是标准差。

**数据 → 画法：** x轴成对列实际指令集与精度，标核心数、频率及未测组合，峰值微核和应用表现分别展示。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f3"></a>
## 原图卡：Grace MN5 F3：FMA活跃核数与节点功率组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双平台每活跃核数堆叠CPU、DRAM、Other功率W，误差条](../experimental/assets/arxiv-2026-grace-mn5-F3.png)](../experimental/assets/arxiv-2026-grace-mn5-F3.png)

**F3，物理 p14，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f3) · [原文](https://arxiv.org/pdf/2612.39342v1#page=14)。

**先看图：** 每组的两根堆叠柱可以相加吗？绿色DRAM可以直接与蓝色DRAM比？

<details><summary>核对答案与选图建议</summary>

§3.3、§4.1.1：SVE/AVX512 DP FMA，节点整机功率153→489W（NGP 1→144核），GPP约393→738W（1→112核），不能相加为一台机器。CPU计量口径包含两个CPU；NGP的DRAM由EAR相减，多为regulator loss，GPP RAPL直接测DRAM，分项不严格可比。5次中位数与min–max；GPP FPU某些8–11s点仅约一个node-power采样。

**数据 → 画法：** 功率分解堆叠同时标平台颜色与组成颜色；突出传感器定义及差额估计，跨设备先匹配分项意义。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f4"></a>
## 原图卡：Grace MN5 F4：FMA能效随活跃核数变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![纵轴GFlop/(s·W)，双平台核数扫描中位数范围](../experimental/assets/arxiv-2026-grace-mn5-F4.png)](../experimental/assets/arxiv-2026-grace-mn5-F4.png)

**F4，物理 p14，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f4) · [原文](https://arxiv.org/pdf/2612.39342v1#page=14)。

**先看图：** 该图是否说明NGP整节点运算速度更快？纵轴是否为每次任务消耗的能量？

<details><summary>核对答案与选图建议</summary>

§4.1.1：能效=吞吐/整节点功率=GFlop/J，整节点NGP14.98 vs GPP11.73，约1.28倍。F2显示最快DP向量扩展下GPP整节点吞吐反而更高；两结果可同时成立。1到全节点活跃核数不同，不能把单位GFlop/J变成科学应用的energy to solution。

**数据 → 画法：** 性能功率比单独画，并与同配置吞吐和功率图交叉核对；逆指标J/GFlop方向相反，必须标向好方向。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f5"></a>
## 原图卡：Grace MN5 F5：访问跨度与工作集的缓存延迟扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个平台，log2尺寸及cycles，五种stride，L1/L2/L3分界虚线](../experimental/assets/arxiv-2026-grace-mn5-F5.png)](../experimental/assets/arxiv-2026-grace-mn5-F5.png)

**F5，物理 p15，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f5) · [原文](https://arxiv.org/pdf/2612.39342v1#page=15)。

**先看图：** 四个cycles是否就是Grace L3裸访问时延？相同cycle是否代表相同时长ns？

<details><summary>核对答案与选图建议</summary>

§3.5.1/4.1.2 lat_mem_rd依赖pointer-chase，数组512B–5MB、stride16–256B、各自默认核心频率，cycles不能直接等同ns。NGP小stride约4周期、较大stride也≤14周期，GPP 256B stride L3达61周期。正文将NGP平坦曲线解释为可能的NeoverseV2间接预取效果，非缓存裸延迟直接测量。分界按容量，非曲线必须台阶变化。

**数据 → 画法：** 工作集跨度大用log横轴，按stride分线和cache容量竖线。报告周期、频率与预取状态，避免把预取后的可观测访存延迟写成原始硬件latency。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f6"></a>
## 原图卡：Grace MN5 F6：主存带宽与线程数扫描对理论峰值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两节点类型STREAM Triad吞吐、线程log轴与理论带宽参考线](../experimental/assets/arxiv-2026-grace-mn5-F6.png)](../experimental/assets/arxiv-2026-grace-mn5-F6.png)

**F6，物理 p16，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f6) · [原文](https://arxiv.org/pdf/2612.39342v1#page=16)。

**先看图：** 882GB/s是否为理论峰值？16线程相近能推出全节点相近？

<details><summary>核对答案与选图建议</summary>

§3.5.1/4.1.2：STREAM Triad三数组超LLC，OMP_PROC_BIND=spread、OMP_PLACES=sockets，1线程/核。NGP全节点144线程882GB/s（约81%理论），GPP112线程404GB/s（约66%），约2.2倍；72线程填一Grace CPU后波动增大，标准差最高98.35GB/s，图条为min-max。每run内部多次kernel取best，再以5次独立run中位数画图，非峰值规格。

**数据 → 画法：** 带宽扫描画理论上界为虚线、实测为点线，标线程绑定、阵列尺寸和重复聚合；按满核比较和按等线程比较分开。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f7"></a>
## 原图卡：Grace MN5 F7：STREAM主存能效与线程规模

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双节点类型GB/(s·W)，带宽除整节点功率](../experimental/assets/arxiv-2026-grace-mn5-F7.png)](../experimental/assets/arxiv-2026-grace-mn5-F7.png)

**F7，物理 p16，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f7) · [原文](https://arxiv.org/pdf/2612.39342v1#page=16)。

**先看图：** 这条曲线是在报告DRAM单独能效还是整个节点？峰值是否在满节点？

<details><summary>核对答案与选图建议</summary>

§4.1.2：F6带宽除F8整节点功率，单位GB/J（非DRAM传感器单独计算）。NGP约80线程达2GB/J附近且各run波动，GPP满节点约0.43，NGP满节点超过GPP四倍；不是所有程序都省四倍能量。折线变化同时受带宽和总功率影响。

**数据 → 画法：** 将比值和原始分子、分母对读；不同线程最佳能效点与最大带宽点可能不同，不只展示满配值。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f8"></a>
## 原图卡：Grace MN5 F8：STREAM节点功率的测量边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按线程数双平台三项绝对功率堆叠，误差条](../experimental/assets/arxiv-2026-grace-mn5-F8.png)](../experimental/assets/arxiv-2026-grace-mn5-F8.png)

**F8，物理 p17，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f8) · [原文](https://arxiv.org/pdf/2612.39342v1#page=17)。

**先看图：** NGP浅色DRAM柱表示实际内存芯片功耗吗？为何GPP内存微基准功率更高？

<details><summary>核对答案与选图建议</summary>

§3.3/4.1.2：节点162→约450W（NGP）、551→944W（GPP），不同FMA微核的基线；GPP DRAM直接测6.5–19W。NGP未单独测DRAM，EAR相减值含调压损耗；按NVIDIA流量系数估计DRAM3–25W、调压损耗44–62W。柱的组成不能直接按颜色比较实际内存耗电；整节点计量可用于F7。

**数据 → 画法：** 保留原图但在解释中突出传感器口径差异，若重新设计实验图应将估算、实测和差额项明确标识，不用同色暗示同定义。 对读 [机制图](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f9"></a>
## 原图卡：Grace MN5 F9：点到点带宽随消息大小变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两平台osu_bw，消息KiB对数轴、GB/s与NDR200 25GB/s参考线](../experimental/assets/arxiv-2026-grace-mn5-F9.png)](../experimental/assets/arxiv-2026-grace-mn5-F9.png)

**F9，物理 p17，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f9) · [原文](https://arxiv.org/pdf/2612.39342v1#page=17)。

**先看图：** GPP超25GB/s的误差条是否说明单条NDR200超出物理峰值？

<details><summary>核对答案与选图建议</summary>

§3.5.1/4.1.3，两节点各一MPI进程，NGP与GPP同类NDR200，8KiB约7 vs14GB/s，到64KiB汇合；NGP约8KiB为eager→rendezvous。GPP五轮中三轮24.7、两轮29.8GB/s，正文指出与tray/rack/island放置有关，不能用此推断单条链路超峰值。图条为五次重复min–max。

**数据 → 画法：** 带宽曲线加物理链路参考、消息大小与拓扑/协议条件；出现超峰值时检查链路数、路由、测量聚合。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f10"></a>
## 原图卡：Grace MN5 F10：点到点时延与消息大小扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两平台osu_latency曲线，消息大小与微秒均为对数轴](../experimental/assets/arxiv-2026-grace-mn5-F10.png)](../experimental/assets/arxiv-2026-grace-mn5-F10.png)

**F10，物理 p17，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f10) · [原文](https://arxiv.org/pdf/2612.39342v1#page=17)。

**先看图：** 小消息延时差是否和F9峰值带宽同一原因？

<details><summary>核对答案与选图建议</summary>

§4.1.3：NGP小消息约2.6µs vs GPP1.5µs，约128KiB第二次协议转换前NGP更慢，大消息接近。F9是带宽微基准，F10是单独时延微基准，不用message size/峰值直接代替测得延时；变更协议解释来自正文而非折线形状独证。

**数据 → 画法：** 在相同大小点并读带宽与时延，按协议断点注明设置与单位，尤其避免将log轴等距误读为线性变化。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f11"></a>
## 原图卡：Grace MN5 F11：同一平台不同MPI库的带宽曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两平台和五种MPI实现，消息尺寸扫描与链路峰值参考](../experimental/assets/arxiv-2026-grace-mn5-F11.png)](../experimental/assets/arxiv-2026-grace-mn5-F11.png)

**F11，物理 p18，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f11) · [原文](https://arxiv.org/pdf/2612.39342v1#page=18)。

**先看图：** 中等消息MPICH差是否能证明NGP硬件链路带宽差？

<details><summary>核对答案与选图建议</summary>

§4.1.3：NGP Open MPI与NVIDIA HPC SDK几乎相同；MPICH 8–16KiB约7GB/s，其他约13.5。大消息均约24.7，GPP也有两库。改变MPI实现会改变所见吞吐，因此不能从中等消息单一曲线归因物理链路。对照F12时延。

**数据 → 画法：** 同平台比较库实现时采用同一轴、线型区分平台、颜色区分库，写精确版本和消息区间。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f12"></a>
## 原图卡：Grace MN5 F12：不同MPI协议路径的点到点时延

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种库/平台组合的消息尺寸—时延曲线，双log轴](../experimental/assets/arxiv-2026-grace-mn5-F12.png)](../experimental/assets/arxiv-2026-grace-mn5-F12.png)

**F12，物理 p18，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f12) · [原文](https://arxiv.org/pdf/2612.39342v1#page=18)。

**先看图：** F11带宽最慢的MPICH是否所有消息的延时也最高？

<details><summary>核对答案与选图建议</summary>

§4.1.3：NGP MPICH在64–128KiB时延最低，没有另外两库的第二个协议断点；GPP Intel MPI所有尺寸低于Open MPI（小消息1.26 vs1.45µs）。带宽与时延受协议和测量模式影响，不是单一能力排名。

**数据 → 画法：** 同一数据问题对读F11/12，保留完整图例和实测范围，按消息大小比较，不只挑单一极值。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f13"></a>
## 原图卡：Grace MN5 F13：三种集合通信随节点数扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Alltoall、Alltoallv、Allreduce三个小图，五种平台/库组合，1MiB消息](../experimental/assets/arxiv-2026-grace-mn5-F13.png)](../experimental/assets/arxiv-2026-grace-mn5-F13.png)

**F13，物理 p18，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f13) · [原文](https://arxiv.org/pdf/2612.39342v1#page=18)。

**先看图：** 两个all-to-all的排名是否一定适用于Allreduce？非2次幂节点为何值得单列？

<details><summary>核对答案与选图建议</summary>

§4.1.3每节点一MPI进程，2–32节点，消息1MiB。32节点Alltoall GPP约2900µs、NGP约1470–1850；MPICH在NGP Alltoall最慢而Alltoallv最快。Allreduce Open MPI GPP最快，NVIDIA HPC SDK最慢；21和27节点跳升32下降，作者归因算法对非2次幂的行为，并非推断网络在21节点坏掉。三个面板纵轴范围不同。

**数据 → 画法：** 按集合操作分面且明确每进程消息大小/进程映射；保留非2次幂节点做反例，比较同一面板数值不比较不同轴的线高。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f14"></a>
## 原图卡：Grace MN5 F14：配置频率与实际持续频率的FMA吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整节点DP FMA吞吐 vs 配置GHz，点标注实测持续频率，虚线理想线性](../experimental/assets/arxiv-2026-grace-mn5-F14.png)](../experimental/assets/arxiv-2026-grace-mn5-F14.png)

**F14，物理 p19，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f14) · [原文](https://arxiv.org/pdf/2612.39342v1#page=19)。

**先看图：** 配置3.8GHz是否代表GPP每核实际运行3.8GHz？虚线是实测替代方案？

<details><summary>核对答案与选图建议</summary>

§4.1.4：NGP 3.42GHz设置下持续3.15；GPP设置2.5以上持续2.42–2.49，作者认为与AVX512全核turbo上限有关。虚线代表线性扩展假设，不是执行过的配置；两台整节点144/112核且执行不同SIMD。

**数据 → 画法：** 频率扫描显式区分设定值与实际观察值；标点注释可避免把请求频率当实机运行频率，附同轴理想趋势作为参照。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f15"></a>
## 原图卡：Grace MN5 F15：计算能效与配置频率的最优点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整节点FMA GFlop/J，频率扫描及实际持续频率标签](../experimental/assets/arxiv-2026-grace-mn5-F15.png)](../experimental/assets/arxiv-2026-grace-mn5-F15.png)

**F15，物理 p19，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f15) · [原文](https://arxiv.org/pdf/2612.39342v1#page=19)。

**先看图：** 最大吞吐配置是否就是能效最优？100MHz能耗最低是否一定效率最高？

<details><summary>核对答案与选图建议</summary>

§4.1.4：NGP 2GHz能效29.14 GFlop/J，近最高设置的两倍；100MHz仅4.31，GPP1.5GHz峰值12.02、此后10.23–12.02。低频固定基线功率降低吞吐，不能仅按W判断能效；F14显示GPP计算吞吐更高。

**数据 → 画法：** 同一频率轴并读性能和能效，保留两端非单调现象；若目标是deadline或任务能量，需要另外测应用。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f16"></a>
## 原图卡：Grace MN5 F16：配置频率对主存带宽的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整节点STREAM Triad，频率扫描、持续频率点标与理论带宽虚线](../experimental/assets/arxiv-2026-grace-mn5-F16.png)](../experimental/assets/arxiv-2026-grace-mn5-F16.png)

**F16，物理 p20，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f16) · [原文](https://arxiv.org/pdf/2612.39342v1#page=20)。

**先看图：** F14中的FMA吞吐随频率变化规律是否也适用于内存带宽？

<details><summary>核对答案与选图建议</summary>

§4.1.4：GPP约400GB/s平坦，作者指出uncore频率独立管理；STREAM负载频率不超过3.0GHz。NGP 0.1GHz已581.9GB/s（53%理论峰值），最高约900GB/s、实际3.29GHz高于FMA的3.15GHz，负载/功率上限不同。不能把FMA频率标签直接复制到STREAM。

**数据 → 画法：** 相同平台不同微基准频率扫描共享配置轴但标各自实测运行频率，理论峰值线注明是带宽而非计算吞吐。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f17"></a>
## 原图卡：Grace MN5 F17：内存能效随配置频率扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整节点STREAM GB/J，双平台曲线，实测持续频率标注](../experimental/assets/arxiv-2026-grace-mn5-F17.png)](../experimental/assets/arxiv-2026-grace-mn5-F17.png)

**F17，物理 p20，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f17) · [原文](https://arxiv.org/pdf/2612.39342v1#page=20)。

**先看图：** NGP低频内存能效最高能推出所有HPC应用都应降低频率吗？

<details><summary>核对答案与选图建议</summary>

§4.1.4：NGP低频约4GB/J、最高频约1.85，节点功率126→450W；GPP带宽近不变、功率747→960W，能效约.53→.43。只对STREAM带宽/节点功率，F15 FMA计算能效反而在2GHz峰值。混合负载、运行时间和通信会改变任务能量最优；不可用微基准结论直接设置所有应用频率。

**数据 → 画法：** 把计算密集与内存密集曲线分别展示，标成本函数是能效还是任务能量，后者需用实际应用数据。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>
