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

<a id="gracemn5-f18"></a>
## 原图卡：Grace MN5 F18：Alya强扩展、反转与等核比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![8–32节点运行时间双log轴，两个各自8节点基准理想线](../experimental/assets/arxiv-2026-grace-mn5-F18.png)](../experimental/assets/arxiv-2026-grace-mn5-F18.png)

**F18，物理 p20，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f18) · [原文](https://arxiv.org/pdf/2612.39342v1#page=20)。

**先看图：** 8节点时NGP更快，32节点是否仍更快？理想线是否共用一个基准？

<details><summary>核对答案与选图建议</summary>

§3.5/4.2.1：Alya固定问题，从8而非1节点开始。各理想线基于各自8节点实测T8×8/n；8节点NGP快1.85倍，32节点自身加速NGP1.78、GPP4.08，故NGP反而慢约1.24倍。等节点数并非等核（144 vs112），21 NGP与27 GPP都3024核，NGP仍慢1.18倍；27节点NGP运行波动大。3次无仪器运行中位数、min–max。

**数据 → 画法：** 强扩展图同时画真实时间和各自基线理想趋势，标固定问题与起始资源，跨机器再补等核对照。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f19"></a>
## 原图卡：Grace MN5 F19：Alya强扩展的三种效率指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种效率颜色，实线NGP、虚线GPP，纵轴从.2起](../experimental/assets/arxiv-2026-grace-mn5-F19.png)](../experimental/assets/arxiv-2026-grace-mn5-F19.png)

**F19，物理 p20，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f19) · [原文](https://arxiv.org/pdf/2612.39342v1#page=20)。

**先看图：** 哪项解释F18反转？计算可扩展性大于1是否是错误？

<details><summary>核对答案与选图建议</summary>

§3.4/F1 与§4.2.1：LB和CompScal两平台走势近，计算可扩展性>1允许（总useful time下降，如缓存收益）。NGP通信效率.79→.32，GPP .92→.87（8→32节点）。Comm=max_p U_p/T，含通信与进程依赖；与F9/F10小消息特征一致但不单独证明网络瓶颈因果。这里是TALP另组运行，纵轴截断.2、线型表示平台，与F18虚线意义不同。

**数据 → 画法：** 同轴画定义相容的效率分量并标统一理想值1；从定义树解释>1及线型，别把每个指标当百分比时间份额。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f20"></a>
## 原图卡：Grace MN5 F20：Alya任务能量与能量延迟积

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![能量MJ线与EDP GJ·s柱双纵轴，8–32节点](../experimental/assets/arxiv-2026-grace-mn5-F20.png)](../experimental/assets/arxiv-2026-grace-mn5-F20.png)

**F20，物理 p21，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f20) · [原文](https://arxiv.org/pdf/2612.39342v1#page=21)。

**先看图：** 32节点NGP能量更低是否也有更低EDP？这个图能直接读出每节点W吗？

<details><summary>核对答案与选图建议</summary>

§3.3/3.5/4.2.1：左轴全作业energy to solution（MJ），右轴EDP=E×T（GJ·s）。32节点NGP能量仍低，EDP却1436 vs GPP1309，速度劣势抵消。正文另述536–562W vs875–918W并引用F20，但图本身不直接画节点W。27节点GPP异常波动与通信效率.59–.90相关；EDP由EAR作业配套T计算，不能把F18无仪器中位数直接乘此能量。

**数据 → 画法：** 异单位双轴用线/柱、轴标签明确编码；如果重点是比较两个指标的最优配置，可拆上下分面。记得报告对应作业时间。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f21"></a>
## 原图卡：Grace MN5 F21：GROMACS强扩展与单节点参考

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1–32节点两平台运行时间及各自理想线](../experimental/assets/arxiv-2026-grace-mn5-F21.png)](../experimental/assets/arxiv-2026-grace-mn5-F21.png)

**F21，物理 p22，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f21) · [原文](https://arxiv.org/pdf/2612.39342v1#page=22)。

**先看图：** 1节点两边接近是否表示32节点性能相等？

<details><summary>核对答案与选图建议</summary>

§4.2.2，GCC两平台，固定问题，32节点自身加速24.02（GPP）、12.95（NGP），分别75%、41%强扩展效率；GPP比NGP快1.88倍，等3024核时差2.10倍。4节点GPP波动SD约245s，图条仍是min–max不是SD。F30(b)说明单节点接近依赖GCC。

**数据 → 画法：** 从单节点绝对时间出发画各自理想参考，附自加速和跨平台绝对加速的不同分母。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f22"></a>
## 原图卡：Grace MN5 F22：GROMACS三种效率指标与局部波动

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![负载平衡、通信效率、计算可扩展性，实/虚线平台，轴从.5起](../experimental/assets/arxiv-2026-grace-mn5-F22.png)](../experimental/assets/arxiv-2026-grace-mn5-F22.png)

**F22，物理 p22，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f22) · [原文](https://arxiv.org/pdf/2612.39342v1#page=22)。

**先看图：** 2、4节点GPP负载平衡较低是否说明NGP在全部规模扩展更好？

<details><summary>核对答案与选图建议</summary>

§4.2.2：NGP LB始终不低于GPP；16节点后通信效率NGP比GPP低.09–.21，解释整体扩展差距。GPP 2/4节点LB及2节点计算可扩展性偏低与运行波动相符，非稳定规律。TALP测量是另组作业；注意纵轴从.5起，与F19的.2不同。

**数据 → 画法：** 跨应用比较分量曲线应统一纵轴范围或明确不同起点；不能只按局部一项指标排名，结合总运行时间。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f23"></a>
## 原图卡：Grace MN5 F23：GROMACS能量与EDP的最优点不同

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![任务能量MJ折线和EDP GJ·s柱，1–32节点](../experimental/assets/arxiv-2026-grace-mn5-F23.png)](../experimental/assets/arxiv-2026-grace-mn5-F23.png)

**F23，物理 p23，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f23) · [原文](https://arxiv.org/pdf/2612.39342v1#page=23)。

**先看图：** 哪边能量较低？更低EDP的机器是否一定能量也最低？

<details><summary>核对答案与选图建议</summary>

§4.2.2：NGP任务能量整体较低，27节点几乎相等；GPP 8节点能量局部最低4.78MJ，8节点EDP 3.26 vs NGP4.93 GJ·s，从8节点起GPP EDP更好，最低在27节点。节点功率与任务能量不同，EDP使用同一EAR作业时间；论文正文报告EDP SD最大4.84 GJ·s，图带min–max。

**数据 → 画法：** 同图对齐节点数和两指标，标清各自单位和优化目标；一条曲线最低点不代表另一指标最低点。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f24"></a>
## 原图卡：Grace MN5 F24：OpenFOAM单节点优势与规模反转

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1–32节点时间和理想强扩展双log折线](../experimental/assets/arxiv-2026-grace-mn5-F24.png)](../experimental/assets/arxiv-2026-grace-mn5-F24.png)

**F24，物理 p23，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f24) · [原文](https://arxiv.org/pdf/2612.39342v1#page=23)。

**先看图：** 单节点2.10倍优势为何满规模反转？理想扩展可以超过吗？

<details><summary>核对答案与选图建议</summary>

§4.2.3：GCC运行，NGP单节点快2.10倍，32节点自身加速11.6，GPP32.84（略超理想32）所以GPP最终快1.34倍；21节点两平台接近。超线性不自动等于测量错误，可由计算可扩展性变化解释，见F25。

**数据 → 画法：** 画各平台各自理想线和实际曲线交点，强调这是同一问题的强扩展，不是倍增工作量的弱扩展。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f25"></a>
## 原图卡：Grace MN5 F25：OpenFOAM通信效率下降与超线性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个TALP效率随节点数变化，实线NGP、虚线GPP](../experimental/assets/arxiv-2026-grace-mn5-F25.png)](../experimental/assets/arxiv-2026-grace-mn5-F25.png)

**F25，物理 p23，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f25) · [原文](https://arxiv.org/pdf/2612.39342v1#page=23)。

**先看图：** 通信效率为.25是否表示恰有75%时间用于网络通信？

<details><summary>核对答案与选图建议</summary>

§3.4/4.2.3：NGP Comm .91→.25，GPP32节点.61；CompScal两边>1且GPP更高，可解释F24超线性。Comm=max(U)/T覆盖通信和依赖造成的等待，不是网络计时；LB与Comm相乘是并行效率，计算可扩展性另乘，不把三项相加。

**数据 → 画法：** 分量与总指标用图F1定义树配套，明确理想参考；一个效率因子不等于互斥时间占比。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f26"></a>
## 原图卡：Grace MN5 F26：OpenFOAM任务能量与延迟积的尺度取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一节点数，左轴能量MJ，右轴EDP GJ·s双编码](../experimental/assets/arxiv-2026-grace-mn5-F26.png)](../experimental/assets/arxiv-2026-grace-mn5-F26.png)

**F26，物理 p24，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f26) · [原文](https://arxiv.org/pdf/2612.39342v1#page=24)。

**先看图：** 32节点仍应选NGP吗？单节点优势的七倍指能量还是EDP？ 若漏算一部分节点功率，32节点的能量优势有多稳健？

<details><summary>核对答案与选图建议</summary>

§4.2.3：NGP节点功率约570W、GPP约930W；GPP近似理想扩展使总任务能量近乎不变，NGP能量随规模增长，32节点差距很小。单节点NGP约七倍更低的是EDP，结合更低功率与更短时间；32节点GPP EDP.24 vs NGP.32 GJ·s。指标上不同的最佳选择取决于用户强调时间还是能量。 **传感器边界反例：** [§5.1（物理 p28）](https://arxiv.org/pdf/2612.39342v1#page=28) NGP记录的node power实为Grace Superchip模块范围，遗漏网络适配器和机箱风扇；GPP为BMC节点读数。同用EAR并不等于同传感器边界（[§3.3 p7–8](https://arxiv.org/pdf/2612.39342v1#page=7)）。作者估计32节点OpenFOAM每个NGP节点仅需额外53W就抹平任务能量优势，这不是测得的修正量。[F17](#gracemn5-f17)的GB/J分母同样是报告的节点功率，非DRAM功率；EDP沿同一EAR作业时长而非独立无仪器时间中位数。

**数据 → 画法：** 绘制绝对任务能量与EDP时分别标优化方向，双轴颜色与平台一致但编码分开；不得用两根不同轴的高度比直接换算。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f27"></a>
## 原图卡：Grace MN5 F27：Quantum ESPRESSO扩展饱和与退化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两平台1–32节点执行时间和理想线，双log轴](../experimental/assets/arxiv-2026-grace-mn5-F27.png)](../experimental/assets/arxiv-2026-grace-mn5-F27.png)

**F27，物理 p24，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f27) · [原文](https://arxiv.org/pdf/2612.39342v1#page=24)。

**先看图：** 是否增加节点总能缩短时间？32节点比最快节点有何不同？

<details><summary>核对答案与选图建议</summary>

§4.2.4：NGP单节点快1.70倍；NGP最短时间在8节点、GPP在16节点，之后反而变慢；32节点自身加速2.42和4.46，GPP仅快1.08倍。不同于前三例，二者都扩展差，应把最快节点与最大资源点分开。

**数据 → 画法：** 扫描要保留饱和后退化点并标最小时间，而非止于单调增长区域；理想线仅参考。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f28"></a>
## 原图卡：Grace MN5 F28：Quantum ESPRESSO负载平衡成为主要限制

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种TALP效率随节点数变化，颜色分指标、线型分平台](../experimental/assets/arxiv-2026-grace-mn5-F28.png)](../experimental/assets/arxiv-2026-grace-mn5-F28.png)

**F28，物理 p24，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f28) · [原文](https://arxiv.org/pdf/2612.39342v1#page=24)。

**先看图：** 从F19/F22/F25能直接得出所有HPC程序瓶颈都是通信吗？

<details><summary>核对答案与选图建议</summary>

§4.2.4/F28反例：两平台负载平衡32节点降至约.2，成为主要约束；通信效率也下降且NGP更明显，计算可扩展性随节点数波动。相比其他应用，本例网络不是唯一或主要共同限制。指标来源是TALP独立作业，不把低LB推成硬件有问题。

**数据 → 画法：** 相同定义的跨应用分面能显露反例；先看所有效率项再定位主导约束，并联系F27总时间。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f29"></a>
## 原图卡：Grace MN5 F29：Quantum ESPRESSO节点规模、任务能量与EDP

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双轴能源折线、EDP柱，显示超配时总能量上升](../experimental/assets/arxiv-2026-grace-mn5-F29.png)](../experimental/assets/arxiv-2026-grace-mn5-F29.png)

**F29，物理 p25，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f29) · [原文](https://arxiv.org/pdf/2612.39342v1#page=25)。

**先看图：** NGP平均节点功率下降是否意味着32节点任务总能量更小？

<details><summary>核对答案与选图建议</summary>

§4.2.4：NGP单节点455W降至32节点333W，GPP688–740W；低LB使等待核心功率降低，但节点数增加、总时间不按比例下降，两平台任务能量均增长。NGP每个节点数能源和EDP较低，NGP最低EDP在2节点、GPP在4节点，均早于最快执行节点（F27）。

**数据 → 画法：** 区分每节点功率、全作业能量、最短时间配置及EDP最优配置；给出不同目标的不同选择，别只报最大集群。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="gracemn5-f30"></a>
## 原图卡：Grace MN5 F30：同一应用跨编译器与规模对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四应用2×2分面，NGP4种、GPP2种编译器，不同平台和线型，双log轴](../experimental/assets/arxiv-2026-grace-mn5-F30.png)](../experimental/assets/arxiv-2026-grace-mn5-F30.png)

**F30，物理 p26，arXiv 2612.39342v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-grace-mn5.md#gracemn5-f30) · [原文](https://arxiv.org/pdf/2612.39342v1#page=26)。

**先看图：** F21单节点GROMACS相近是否对任意编译器都成立？QE缺两条线等于零性能吗？

<details><summary>核对答案与选图建议</summary>

§4.2.5：四应用的前面主结果均GCC，F30另比较ACfL/LLVM/NVIDIA及oneAPI。GROMACS GPP oneAPI单节点相对最快NGP LLVM快1.42倍，GCC单节点接近不再成立；NGP NVIDIA 32节点比GCC慢1.56倍。QE的ACfL/LLVM NGP构建失败，并非零或未知时间点补线。32节点GPP oneAPI比GCC快1.42倍，NGP NVIDIA比GCC慢1.40倍。四面板轴范围不同。

**数据 → 画法：** 同应用同输入的编译器对照按平台/编译器双编码，失败构建标为缺测，不把公平的统一编译器基准偷换成各平台最好成绩。 对读 [指标层级](design-specialized-continued.md#case-grace-mn5)。

</details>

<a id="epycpower-f2"></a>
## 原图卡：EPYC F2：每rank工作集与实测/预测CVOPTS的分面散点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1、2、4节点三面板，不同处理器颜色，圆点实测叉号预测](../experimental/assets/arxiv-2026-epyc-power-F2.png)](../experimental/assets/arxiv-2026-epyc-power-F2.png)

**F2，物理 p8，arXiv 2612.38911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-epyc-power.md#epycpower-f2) · [原文](https://arxiv.org/pdf/2612.38911v1#page=8)。

**先看图：** CVOPTS越高是否必然任务总时间越短？三个面板的同一横坐标值代表相同mesh吗？

<details><summary>核对答案与选图建议</summary>

§3.4/3.5/5：CVOPTS=(mesh cells/total MPI ranks)/(elapsed runtime/199)，单位cells/rank/s，run为200 iterations含启动与读写，常数199延续早期口径。相同cells/rank可由不同mesh与rank组合产生；总吞吐还需乘rank数。图2每配置实测dot与预测cross，三面板节点数不同、纵轴上限不同；14个处理器×节点可用组中模型选择CVOPTS最高配置10组正中实测最优，其他在13%内，不等于所有点预测误差≤13%。随机分层CV仍是在已见处理器上的验证，另见F3未见硬件。

**数据 → 画法：** 测量与预测在同一轴用不同marker，工作负载规模和资源配置分面；若排名目标是总时间，应另报elapsed runtime而非只用每rank效率。 对读 [机制图](design-specialized-continued.md#case-epyc-power)。

</details>

<a id="epycpower-f3"></a>
## 原图卡：EPYC F3：逐步适应未见处理器的误差与区间覆盖

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左k次补测后四模型runtime相对RMSE，右五处理器95%预测区间覆盖及标称线](../experimental/assets/arxiv-2026-epyc-power-F3.png)](../experimental/assets/arxiv-2026-epyc-power-F3.png)

**F3，物理 p10，arXiv 2612.38911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-epyc-power.md#epycpower-f3) · [原文](https://arxiv.org/pdf/2612.38911v1#page=10)。

**先看图：** 加入几次新测量是否保证误差单调下降？95%区间覆盖不是95%准确率吗？

<details><summary>核对答案与选图建议</summary>

§7.1–7.3/Table7/9：leave-one-processor-out，五子集/五seed分层sweep在新处理器逐步加入k=0,3,5,10,15,20次；左为相对RMSE（图示阴影定义未明确，不能默认95%CI），GP 0次约50.5%、3次约60%、20次19.5%，早期特征尺度变化可恶化外推；log-target trees初始29.6%、20次18.6。右为各处理器的真实观测落在95% runtime预测区间的覆盖比例，非点预测准确率；k20运行选择约95%最优与预测区间95%也是不同统计量。仅五处理器（部分同代），不是新一代保证。

**数据 → 画法：** 适应过程同时画点误差与区间覆盖，标名义覆盖线、k定义及留出边界；早期恶化也是信息，勿把曲线平滑成单调。 对读 [机制图](design-specialized-continued.md#case-epyc-power)。

</details>

<a id="epycpower-f4"></a>
## 原图卡：EPYC F4：运行时间和功率模型的置换敏感性热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按处理器列与特征行，左右runtime/power各自归一热图及数字](../experimental/assets/arxiv-2026-epyc-power-F4.png)](../experimental/assets/arxiv-2026-epyc-power-F4.png)

**F4，物理 p13，arXiv 2612.38911v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-epyc-power.md#epycpower-f4) · [原文](https://arxiv.org/pdf/2612.38911v1#page=13)。

**先看图：** 1.00是否为100%贡献，行和能否当作组成？某特征越敏感是否意味着改硬件会产生同等因果效果？

<details><summary>核对答案与选图建议</summary>

§9：随机split的每test fold打乱一个输入，测log-target误差增加，在各处理器内相对最强特征归一，故runtime cells/rank和power node count的1.00是相对最大值，不是可加百分比；两面板不同目标，列归一不能比较绝对误差。Genoa-X的L3/core .37与缓存条件一致，但五种处理器硬件描述共线，只表示模型依赖分配，不是控制变量的硬件因果。功率为AMD µProf socket package总和，排除内存、网卡、风扇、供电损耗，不应与整节点W直接比较。 §3.3–3.4 此文使用独立power run每秒采样的平均socket功率乘elapsed runtime（常来自另一timing run）；[Grace MN5 F26](#gracemn5-f26)的EAR能量和EDP使用对应EAR作业时长且传感边界不同，不能将两篇能效数字直接拼表。

**数据 → 画法：** 热图数值＋固定色标适合展示相对敏感性，标归一轴、置换协议、误差目标及非因果；跨设备功率先匹配传感边界。 对读 [机制图](design-specialized-continued.md#case-epyc-power)。

</details>

<a id="opsstencil-f3"></a>
## 原图卡：OPSStencil F3：在线探索与最优形状重放的执行序列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![TGV-SN kernel ID23三模式时间ms，横轴sample order，Mode1波动后稳定、Mode2重放最佳](../experimental/assets/arxiv-2026-ops-stencil-F3.png)](../experimental/assets/arxiv-2026-ops-stencil-F3.png)

**F3，物理 p10，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f3) · [原文](https://arxiv.org/pdf/2612.33690v1#page=10)。

**先看图：** Mode1在稳定期的4.63ms是否代表整个应用加速？图中最高点真是20ms？

<details><summary>核对答案与选图建议</summary>

§4/§5/F3：A100、400×300×225网格。Mode0默认32×4×1；Mode1依调用次序测试173形状直到挑16×1×8（4.63ms），Mode2直接重放；纵轴20ms截断，最慢candidate 74.9ms，尖峰并非真实最大值。横轴为kernel invocation采样顺序非秒，固定kernel时间不是整个应用wall time；重放刻意剔除在线探索成本。单GPU配置五次取wall-time中位；单次profile图无需据此判断所有阶段。

**数据 → 画法：** 用相同横纵轴三行画baseline、explore和replay，让探索开销及收敛可见；标候选数、截断/最大值，区分单kernel与端到端。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="opsstencil-f4"></a>
## 原图卡：OPSStencil F4：应用×GPU最佳重放speedup矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八应用五GPU，单元数值与渐变色，缺测--，最佳近27M cells](../experimental/assets/arxiv-2026-ops-stencil-F4.png)](../experimental/assets/arxiv-2026-ops-stencil-F4.png)

**F4，物理 p14，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f4) · [原文](https://arxiv.org/pdf/2612.33690v1#page=14)。

**先看图：** 2.20×是否是H100所有输入/程序的平均speedup？灰色--是否为0或不支持该应用？

<details><summary>核对答案与选图建议</summary>

§7.1/F4：每app/GPU pair从约27M cell的多个已评输入选最高观察到的Mode2/Mode0加速，SENGA2例外16.8M；加速比为Tdefault/Tprecomputed（重放wall time为分母），并非GPU间绝对性能、平均或同样input geometry。LAPL2D H100 2.20×，13/38 pair收益≤10%；全995 cases才有923改善、72退化，图不表达分布；灰--为缺少结果，不填0或推断硬件不支持。

**数据 → 画法：** 硬件×应用用热力矩阵，并在格内保留数值/缺值标记，明确是best/median还是分布、筛选输入规模与归一分母；另报告失败比例避免best-case bias。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="opsstencil-f5"></a>
## 原图卡：OPSStencil F5：三种MPI域划分几何与不同应用的加速

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个同样全局网格的划分8×5×4、4×40×1、5×8×4，每Local block子域size和三应用speedup/变化](../experimental/assets/arxiv-2026-ops-stencil-F5.png)](../experimental/assets/arxiv-2026-ops-stencil-F5.png)

**F5，物理 p17，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f5) · [原文](https://arxiv.org/pdf/2612.33690v1#page=17)。

**先看图：** 4×40×1是否表示40个GPU，为什么TGV-SN和CL3D的最佳划分不一样？+7%与1.37×用同一分母吗？

<details><summary>核对答案与选图建议</summary>

§7.5/F5：20 nodes、160 GCD、1440³ cells，三个划分factor product均160；local block分别180×288×360、360×36×1440、288×180×360。所有case用tuned block replay；底部1.37×等是相对默认域划分+默认block的baseline，+7%等是相对默认域划分但已调block的变化；默认列speedup只来自block tuning。CL3D偏向4×40×1，SENGA2/TGV-SN偏向5×8×4。此图是几何+实测混合整图，非真实硬件物理分布或scale-up等比例图；不从立方体体积推断速度。

**数据 → 画法：** 空间划分产生局部输入形状变化时，用同一全域画切分几何与local尺寸，在各列附实验结果并标两层分母；分类实验，不当纯架构示意。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="opsstencil-f6"></a>
## 原图卡：OPSStencil F6：规模与候选分解双分面性能矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左TGV-SN 2–40nodes，右20nodes三应用，格内Px×Py×Pz与speedup，四行默认和排序候选](../experimental/assets/arxiv-2026-ops-stencil-F6.png)](../experimental/assets/arxiv-2026-ops-stencil-F6.png)

**F6，物理 p17，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f6) · [原文](https://arxiv.org/pdf/2612.33690v1#page=17)。

**先看图：** Alternative #1是否是跨所有节点数同一划分？左20node和右TGV-SN可直接当同一测量？

<details><summary>核对答案与选图建议</summary>

§6/§7.5/F6：每格特定node/app candidate采用precomputed block，均相对该任务默认域+默认block的wall time；Alternative #1–3按各条件最快排序，不是全局同一方案。左2–40node全局网格由1008³增至2720³，右固定1440³；非固定问题strong scaling，左右20node输入不能仅凭相同节点数硬配对。用同列Alt1/default(tuned)可区分额外decomposition收益，文中3–13%（左）及7–10%（右）；缺项--不为0或失败结论。多GPU每次只运行1次，微小差别不解释。

**数据 → 画法：** 用两维矩阵同时标配置+指标，明确候选排名随列变化、规模协议及两层baseline；缺值透明，不能把每列最佳当一个可部署固定方案。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="opsstencil-f7"></a>
## 原图卡：OPSStencil F7：跨节点与节点内halo数据量及通信时间反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三个应用，按intra-node量排序的类别横轴，两色每rank GB，底部总量相对变化和halo时间](../experimental/assets/arxiv-2026-ops-stencil-F7.png)](../experimental/assets/arxiv-2026-ops-stencil-F7.png)

**F7，物理 p19，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f7) · [原文](https://arxiv.org/pdf/2612.33690v1#page=19)。

**先看图：** CL3D总halo量翻3倍是否应让通信时间同倍增长？两条线可直接当各自传输时间？

<details><summary>核对答案与选图建议</summary>

§5.1/§7.5/F7，LUMI20nodes/160 GCD、1440³ replay。字节是每rank send量的rank均值，GB=10^9 bytes；根据Cartesian邻居及每node8 rank placement分类，mixed方向的单一字节计数在两类均分为估计，不能同法分time（同一个MPI_Waitall）。CL3D 4×40×1总455 vs150 GB，节点内54→377、节点间96→78，halo time44.7 vs47.8s；SENGA2节点间近195–209但节点内膨胀使time增加。类别按节点内量排序，非连续参数轴；每配置单次，4×40×1未展示后两应用，不宣称适用所有系统。

**数据 → 画法：** 将通信量按实际路径分组，两条独立系列加标签显示总量相对变化，另列时间；明确映射与估计，保留不同应用反例，别把总字节当传输时长。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="opsstencil-f8"></a>
## 原图卡：OPSStencil F8：kernel柱与halo内部构成的并列分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每划分灰kernel time和相邻堆叠halo gather/scatter/MPI sendrecv，三个应用不同y轴，标签GB与百分比](../experimental/assets/arxiv-2026-ops-stencil-F8.png)](../experimental/assets/arxiv-2026-ops-stencil-F8.png)

**F8，物理 p20，arXiv 2612.33690v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ops-stencil.md#opsstencil-f8) · [原文](https://arxiv.org/pdf/2612.33690v1#page=20)。

**先看图：** 两柱相加能否当作完整wall time？F7和F8同位置是否一定同MPI划分？

<details><summary>核对答案与选图建议</summary>

§5.1/§7.5/F8：同20 nodes/160 GCD、1440³ replay，灰柱kernel单独、halo柱为每rank halo时间成分，标签还给每rank send GB；与F7按三因子标签配对而非位置（F7按intra量排序）。最佳划分SENGA2 5×8×4 kernel少23.0s、halo少4.9s；TGV-SN少2.9/2.3s；CL3D 4×40×1少7.0/3.1s，但wall-time总收益15.9s中5.8s在两计时器之外。MPI sendrecv不区分节点内外时间，相关性推断非直接测量；y轴范围各自不同，每decomp单次，1–2%差异勿解释。

**数据 → 画法：** 将单一kernel柱与halo堆叠紧贴，同列写配置、时间和字节单位；与前图按配置ID对读，并报告未计时wall-time成分，避免把局部计时器相加当总运行时间。 对读 [机制图](design-systems-continued-2.md#case-opsstencil)。

</details>

<a id="hepscore-f3"></a>
## 原图卡：HEPscore F3：相关散点、回归线与恒等线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横RAPL J、纵PZEM J，蓝散点、红回归、黑y=x，r=0.9997](../experimental/assets/arxiv-2026-hepscore-energy-F3.png)](../experimental/assets/arxiv-2026-hepscore-energy-F3.png)

**F3，物理 p12，arXiv 2612.30449v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hepscore-energy.md#hepscore-f3) · [原文](https://arxiv.org/pdf/2612.30449v1#page=12)。

**先看图：** r接近1是否意味着两种计量结果相差0.03%？

<details><summary>核对答案与选图建议</summary>

§2.5/§3.2–3.3：五种HEP负载，每种15次，测试为Intel i7-8565U+16GB DDR4。图示r=0.9997、回归PZEM=1.4266×RAPL−248.20，显著偏离y=x；表3给平均相对误差38.29%（文中解释为测量域差异、非传感器误差）。PZEM整机而RAPL为CPU/内存；p值显示0.00000000是格式化，不是精确零。相关支持此条件下相对变化强，不能把r当准确率，也不能无校准外推其他硬件。

**数据 → 画法：** 相关散点应同时画y=x和回归线，绝对单位/样本域明确；相关系数不能替代一致性或误差分布，用下一图补足。 对读 [机制图](design-systems-continued-2.md#case-hepscore-energy)。

</details>

<a id="hepscore-f4"></a>
## 原图卡：HEPscore F4：Bland–Altman均值—差值图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![横两方法平均J、纵PZEM−RAPL J，中央差值均值5211.26 J和上下界虚线](../experimental/assets/arxiv-2026-hepscore-energy-F4.png)](../experimental/assets/arxiv-2026-hepscore-energy-F4.png)

**F4，物理 p12，arXiv 2612.30449v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hepscore-energy.md#hepscore-f4) · [原文](https://arxiv.org/pdf/2612.30449v1#page=12)。

**先看图：** 散点大多落于一致性界限内，是否说明两计量方法可互换？

<details><summary>核对答案与选图建议</summary>

§3.2表3/§3.3：均值差5211.26 J，差值SD 2687.51 J，上下界10478.77及−56.25 J约均值±1.96SD。散点差随能量水平增大，且最高点略超上界；不是误差百分比，也不是回归置信区间。计量范围不同，不能凭多数点在界内判定等效；应根据用途给可接受误差、检查比例偏差及不同负载/硬件的重复验证。

**数据 → 画法：** 比较两测量方法是否一致时用均值—差值图与恒等线散点配对，明确差值符号、单位和界限计算，显示超界点而非只报相关。 对读 [机制图](design-systems-continued-2.md#case-hepscore-energy)。

</details>

<a id="hepscore-f5"></a>
## 原图卡：HEPscore F5：按负载的整机/组件能量比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五负载PZEM/RAPL比率柱，1虚线及小误差棒](../experimental/assets/arxiv-2026-hepscore-energy-F5.png)](../experimental/assets/arxiv-2026-hepscore-energy-F5.png)

**F5，物理 p13，arXiv 2612.30449v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hepscore-energy.md#hepscore-f5) · [原文](https://arxiv.org/pdf/2612.30449v1#page=13)。

**先看图：** 约1.4是否表示RAPL在所有系统低估整机40%，误差棒是否为95%置信区间？能从表2的两列能量直接算出F5的atlas-kv-bmk柱吗？

<details><summary>核对答案与选图建议</summary>

§2.5/§3.2表2与§3.3：atlas-kv约1.2702，其余约1.39–1.43；分母是RAPL能量，不是PZEM。论文以中位为主要统计并计算相对标准差，F5未明示误差棒具体口径，不能擅称95%CI。两套测量域不同；仅本测试平台及5负载，短atlas-kv也可能受首轮功耗状态影响。比例不是普适换算常数。

**图→表核对：** [F5及§3.3，物理p13](https://arxiv.org/pdf/2612.30449v1#page=13) 给出约1.27，[表2，物理p10](https://arxiv.org/pdf/2612.30449v1#page=10) 的比率列为1.2702；但同一行的能量2276.70 J ÷ 1809.52 J ≈ 1.2582。[§2.5，物理p8](https://arxiv.org/pdf/2612.30449v1#page=8) 说明每负载15次重复、主要统计用中位数，却未明确F5是先按次求比再汇总、先汇总两列再求比，还是其他口径。两列中位数之比不一定等于逐次比率的中位数；这是聚合口径待核对，不是已证实的错误。保留原图和论文报告值，不凭此改图。

**数据 → 画法：** 比率柱用1标等量参考，明确以哪种方法为分母，同时明确先求比还是先汇总，以及误差棒定义和重复次数；显示例外而非强行统一因子。 对读 [机制图](design-systems-continued-2.md#case-hepscore-energy)。

</details>

<a id="hepscore-f6"></a>
## 原图卡：HEPscore F6：重复测量的冷态首轮与差值轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![atlas-gen-bmk，measurement index 0–14，PZEM、RAPL、红虚线二者相减](../experimental/assets/arxiv-2026-hepscore-energy-F6.png)](../experimental/assets/arxiv-2026-hepscore-energy-F6.png)

**F6，物理 p13，arXiv 2612.30449v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hepscore-energy.md#hepscore-f6) · [原文](https://arxiv.org/pdf/2612.30449v1#page=13)。

**先看图：** 横轴是不是一次运行内每秒功率？首点高出为何不能直接删掉？

<details><summary>核对答案与选图建议</summary>

§2.5/§3.3/§4：横轴15次连续benchmark的运行序号，纵轴是每次总能量J，不是每秒采样或功率W。未专门预热；首轮冷态/功耗管理过渡使能耗约高4.7%（作者解释），后续趋稳。红差值不是第三种测量。中位减轻离群影响但不能消除系统偏差；标准预热或分开冷/热阶段的实验仍需补充，不能无协议删除首轮。

**数据 → 画法：** 重复实验保留序号、首轮状态、两方法差值与相同单位；必要时把冷/热阶段分区而不是把时间序列图当独立样本。 对读 [机制图](design-systems-continued-2.md#case-hepscore-energy)。

</details>

<a id="juqcs-50-f3"></a>
## 原图卡：JUQCS-50 F3：自适应字节编码的每门耗时弱扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![随36至50量子比特变化的计算时间与总时间双曲线，两次执行，顶部MPI进程与节点数、门操作数](../experimental/assets/arxiv-2026-juqcs50-F3.png)](../experimental/assets/arxiv-2026-juqcs50-F3.png)

**F3，物理 p9，arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-juqcs50.md#juqcs-50-f3) · [原文](https://arxiv.org/pdf/2511.03359v3#page=9)。

**先看图：** 量子比特增加时总时间近线性，是否意味着固定机器上的量子仿真复杂度已从指数变为线性？

<details><summary>核对答案与选图建议</summary>

§6.1–6.2、表A.6：量子比特每增加一位，状态向量元素翻倍，MPI规模相应翻倍（36 qubit 1 GPU至50 qubit 16384 GPU）。F3用自适应byte encoding，HBM3与LPDDR5存放向量，计算在GPU；纵轴不是全电路耗时而是每门。50 qubit一组339.96s/55≈6.18s/门，183.69s/55≈3.34s/门。两次数据分别独占机器与其他作业同运行；47 qubit起超过单个240节点Dragonfly组。计算时间包含作者指出的少量MPI相关开销；走势不能证明固定硬件上指数存储/计算复杂度消失。Hadamard基准的精度条件也不是任意量子电路的保证。

**数据 → 画法：** 展示弱扩展时同时标注问题规模、资源规模与归一化工作量；分总耗时和计算时间并标共享负载条件，避免只给一条速度曲线。

</details>

<a id="juqcs-50-f4"></a>
## 原图卡：JUQCS-50 F4：不使用LPDDR5的FP32存储弱扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![36至47量子比特每门总耗时与计算耗时，顶部8至8192 MPI刻度及节点/门数](../experimental/assets/arxiv-2026-juqcs50-F4.png)](../experimental/assets/arxiv-2026-juqcs50-F4.png)

**F4，物理 p10，arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-juqcs50.md#juqcs-50-f4) · [原文](https://arxiv.org/pdf/2511.03359v3#page=10)。

**先看图：** F4的曲线比F3低很多，是否证明FP32本身在同样硬件资源下更快？

<details><summary>核对答案与选图建议</summary>

§6.2、表A.7：F4系数存FP32、算术用FP64、不用LPDDR5扩展；同一qubit数使用的GPU数是F3的8倍，且纵轴范围不同（F4约0.25–2s，F3约2.5–6s每门）。47 qubit表A.7为103.19s/52≈1.98s/门，最大16384 GPU；图顶部只标出部分MPI刻度。多变量同时变化，不能归因到单独精度/内存或发布成固定资源加速比。

**数据 → 画法：** 并列不同配置的曲线时尽量统一坐标；若问题规模相同而资源、精度或内存配置不同，标出控制变量与设备总数，不能按曲线高度单因素排序。

</details>

<a id="juqcs-50-f5"></a>
## 原图卡：JUQCS-50 F5：MPI有效带宽与节点间互连限制

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每GPU MPI带宽随量子比特及MPI节点数变化，NVLink 300 GB/s和InfiniBand 50 GB/s水平参考](../experimental/assets/arxiv-2026-juqcs50-F5.png)](../experimental/assets/arxiv-2026-juqcs50-F5.png)

**F5，物理 p11，arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-juqcs50.md#juqcs-50-f5) · [原文](https://arxiv.org/pdf/2511.03359v3#page=11)。

**先看图：** 纵轴是整台超算的汇总吞吐吗？两个水平线是否与实测数据完全同单位、同端点？

<details><summary>核对答案与选图建议</summary>

§6.3及表A.6：MPI Data为每GPU收发数据量，除MPI时间得到有效带宽，包含缓冲编码/解码时间，不是总系统吞吐。50 qubit行2431 GiB/99.81 s≈24.36 GiB/s；图纵轴及两条互连参考线写GB/s，图注写GiB/s，保留其单位差异，不把理论额定与实测精确比值作为结论。38–40 qubit间陡降对应从节点内NVLink主导转向跨节点网络主导；F1宿主连接拓扑是解释参照，水平参考不是实测通信带宽。

**数据 → 画法：** 把实际有效吞吐与接口规格参考线同时画出时注明测量端点、汇总范围、数据大小及二进制/十进制单位；画出拓扑转变但不要将曲线相交当作独立因果证明。

</details>

<a id="juqcs-50-f6"></a>
## 原图卡：JUQCS-50 F6：固定40 qubit的强扩展并行效率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4至128节点，两条相对并行效率线，100%与50%水平参考](../experimental/assets/arxiv-2026-juqcs50-F6.png)](../experimental/assets/arxiv-2026-juqcs50-F6.png)

**F6，物理 p11，arXiv:2511.03359v3 (2026-05-20), exact 18-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-juqcs50.md#juqcs-50-f6) · [原文](https://arxiv.org/pdf/2511.03359v3#page=11)。

**先看图：** 128节点的总效率约44%，是不是运行时间仍为4节点的44%？

<details><summary>核对答案与选图建议</summary>

§6.4、表A.9：固定N=40和同一45门操作电路，以4节点16 MPI为基准；128节点为32倍资源。图中相对效率可由表A.9核验：总166.90/(32×11.90)≈43.8%，计算115.75/(32×4.57)≈79.2%。总运行时间实际11.90/166.90≈7.1%，总体加速约14倍。图注称relative time，但图轴和数字对应资源归一化并行效率；该结果是宿主模拟器扩展，不是量子芯片并行效率。

**数据 → 画法：** 强扩展固定工作负载，画速度或并行效率必须给基准资源和公式；分计算部分与端到端，可揭示网络竞争导致的扩展收益递减。

</details>
