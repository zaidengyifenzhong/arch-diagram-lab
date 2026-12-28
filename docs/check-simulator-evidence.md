# 怎样判断模拟器的抽象经得住检验？

[返回问题导航](../README.md#从一个问题开始) · [并行模拟的拆分与时间](#parallel-simulation-time) · [gem5 内存配置核对](#gem5-ddr-configuration-evidence) · [三种模拟器证据对读](#simulator-evidence-three-questions)

先给证据链中的每幅图分配职责：它是在说明为什么需要某种抽象、检查一个部件，还是把最终输出与参考对照？一处接近不能替整条链作证。本练习只讨论这些验证环节；单位、分母和测量阶段的逐项检查见[跨图前先核对基线](check-baselines-across-figures.md)，不在这里重复。

<a id="simulator-figure-sequences"></a>

## 模拟器论文里，下一张图该补什么证据？

下一张图应补上当前结论尚未验证的一环。以下是三个已有导读中的选例，不是统一作图模板或文献频率判断；物理页沿用各自精确版本的既有核对记录，不表示本轮新增视觉审阅。实验图、表仅作原文链接。

| 已有图回答什么 | 下一步补什么证据 | 能支持到哪里 |
|---|---|---|
| **[TraceRTL](reading-tracertl-figures.md)**，15页 HPCA 2026版：[F7 p8](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=8)定位工作流，[F9 p10](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=10)把固定设计的性能与香山原 RTL 对照。 | [F16 p12](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=12)分别改变 BTB、FMA 数和 L2 Best-Offset 预取，检查预测变化是否跟随 RTL 参考。 | 原配置误差小不保证改设计后趋势一致；三项是独立改动，不能读成同时修改的一次实验。 |
| **[OmniSim](reading-omnisim-figures.md)**，arXiv:2508.19299v1：[F4例5 p4](https://arxiv.org/pdf/2508.19299v1#page=4)中 FIFO 深度影响非阻塞写与执行路径；[F7 p9](https://arxiv.org/pdf/2508.19299v1#page=9)说明功能线程如何向性能模拟器查询。 | [§7.2 p10](https://arxiv.org/pdf/2508.19299v1#page=10)与[表6 p12](https://arxiv.org/pdf/2508.19299v1#page=12)检查复用条件：从 (2,2) 改为 (2,100) 可复用图；改为 (100,2) 不能复用图，但可复用已编译产物。 | 要验证缓存的查询结果前提仍成立，而不只是“新容量更大”。图复用和编译复用是两层判断；F4 与 F7 不应强行拼成同一次执行。 |
| **[Virtuoso](reading-virtuoso-figures.md)**，arXiv:2403.04635v2：[F17 p14](https://arxiv.org/pdf/2403.04635v2#page=14)显示 BC 的前端地址转换延迟占比异常。 | 同页 F18 保留 BC 工作负载，改看 VMA 大小与数量分布；再读 §7.6.1 对覆盖和命中的解释。 | F18 补充异常工作负载的结构，不测命中率。覆盖是否有效与实际命中表现需结合正文，不能由大小分布单独证明因果。 |

**一句话选择题：** 想知道“改 FIFO 深度后能否沿用旧模拟图”，应补 A 原配置误差、B 改设计趋势、C 缓存前提、D 异常负载解释中的哪类证据？选 C；其余三类各有用途，不能替代复用条件检查。

<a id="workload-control-topology"></a>

## 可选预读：先分清工作图、运行控制与硬件拓扑

样本外链接式案例 GPU-Tile-Sim 的会议归属见 [MICRO 2026 官方程序](https://microarch.org/micro59/program/)。这里仅用 **arXiv:2607.11262v1** 的图号和物理 PDF 页；ArchSim 对照固定为 **arXiv:2607.12359v1**。只核对原文、图注和文本页定位，不据此声称重新完成视觉审核；二者不新增为固定100篇或原图库收录。

**问题：三图中的框和箭头分别装着什么含义？**

- [GPU-Tile-Sim F4（v1，p6）](https://arxiv.org/pdf/2607.11262v1#page=6)：节点表示分配给 warp 或协作 warp group 的 tile 操作，边规定数据依赖或发射顺序约束。读的是工作负载及其执行约束，不能把每个操作框当作一个硬件部件。
- [GPU-Tile-Sim F7（v1，p8）](https://arxiv.org/pdf/2607.11262v1#page=8)：把工作图交给模拟器的就绪跟踪、调度与状态更新，并分派至被建模的计算、访存和片上互联资源。结合 §5，issue 释放该节点的出向顺序边，completion 才释放出向数据边；后继须满足全部入边约束才就绪。图中连接要按调度、分派和完成反馈来读，不能全部当成物理导线。
- [ArchSim F3（v1，p6）](https://arxiv.org/pdf/2607.12359v1#page=6)：节点是目标硬件模型的组件实例，边是组件间类型化端口连接。它描述硬件拓扑配置，既不是 tile 工作负载，也不是模拟器运行控制流。

**自检：** 找一条需要数据完成的依赖，说明为什么“已发射”还不够；再找一条组件端口连接，说明它为何不随某个 tile 完成而被“释放”。先确定抽象对象，再进入下面的验证证据链；这些角色区分本身不是精度或性能验证。

下列页码分别针对 TraceRTL 的15页 HPCA 2026版、SimPhony 实验室8页 arXiv:2411.13715v1版、RHONE 的18页 USENIX ATC 2025正式版。沿用已有正文、图注和初读核对记录；本轮未重新下载文件，也未完成新视觉复核。不据文本推断配色或箭头位置，三例也不代表所有模拟器论文的验证规范。

| 证据链与改了什么 | 跟谁比 | 最多能支持什么 |
|---|---|---|
| **TraceRTL**：[F4 p5](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=5)用错路访存统计说明建模动机；[F8 p9](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=9)再对比有／无错路模拟。 | 时延／性能误差的参考是原执行驱动 XiangShan RTL。§VI-B 对 F8 单项子基准设有“w/o WPS 误差超过1%”的展示门槛，同时另列套件整体性能误差和 RMSE。 | 检查错路处理这一选择是否改善所测场景的误差；不能将经过筛选的单项子基准当作全部负载，也不能由动机统计直接推出模拟器整体可靠。 |
| **SimPhony v1**：[F6 p5](https://scopex-asu.github.io/files/publications/ONN_DAC2025_Gu_SimPhony.pdf#page=5)给出布局感知面积估计；[F10(a) p6](https://scopex-asu.github.io/files/publications/ONN_DAC2025_Gu_SimPhony.pdf#page=6)将它与仅求和器件面积的方式对照。 | 参照是该 TeMPO 设计的实际布局面积。F10(b) 换成 SCATTER 的数据相关能耗，不能接成同一面积验证。 | 支持在这一布局案例中检查面积估计方法；不是芯片性能实测，也不替周期、功率或能量模型完成验证。 |
| **RHONE**：[F8 p9](https://www.usenix.org/system/files/atc25-wang-liying.pdf#page=9)检查地面物理芯片表征与在轨物理芯片的关系；[F12／F13 p12](https://www.usenix.org/system/files/atc25-wang-liying.pdf#page=12)分别检查温度模型与模拟任务时延。 | F8 两端是物理芯片；F13 是 RHONE 输出对 BUPT-1 在轨参考，解释见 [§7.2.4 p13](https://www.usenix.org/system/files/atc25-wang-liying.pdf#page=13)。 | 分开检验输入表征的适用性、温度部件和最终时延；任一层接近均不能替代另外两层，也不能抹去任务长度与误差分母的差异。 |

## 练习：给一句结论找缺少的证据

打开三例的原页，分别挑一句过强结论，圈出它跳过的验证环节，再改成有边界的表述：

1. “F8 展示的子基准改善了，所以所有 TraceRTL 负载都改善了。”
2. “SimPhony 面积接近实际布局，所以芯片性能模型也得到实测验证。”
3. “RHONE 地面芯片表征接近在轨芯片，所以模拟任务时延已经准确。”

**参考答案：** 第一条跳过了样本选择与汇总口径；先区分门槛筛出的单项和套件汇总，再只谈所测设置中的证据。第二条把面积验证扩成性能验证；将结论收回到 F10(a) 的 TeMPO 布局案例，并另找周期或能量的独立验证。第三条跳过了模型部件和输出检查；F8 不能替代 F12 的温度验证或 F13 的任务时延对照。修正措辞后，还应问原图是否足以排除其他解释，而非把这三条答案当作正确性证明。

**自己出一道题（可选）：** 任选两幅图，写一句看似合理却证据不足的结论；标出能够质疑它的图号或原文节，再说明若要证明原结论，下一张图需要控制哪个变量、改变哪个变量。先自己作答，再核对原文或请同伴复核。

进一步阅读：[TraceRTL 整篇导读](reading-tracertl-figures.md) · [SimPhony 导读](reading-simphony-figures.md) · [RHONE 导读](reading-rhone-figures.md)。这些页面保留各自版本与核验限制；实验图仅作原文证据链接，不进入非实验原图库。本次不新增图片、数据表或 PDF，计数与许可不变。

<a id="lotus-design-evidence"></a>

## Lotus：从设计定位评估对照

仅用 [MIT 作者14页版](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf)的物理页；返回 [Lotus 导读](../catalog/README.md#reading-guide-isca-2026-lotus)。以下依据正文与图注，不推断版式或字体；评估图仅链接，不成为图库资产。

**核心练习：** 从 [F6 p6](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=6) 的分层 bitmap，结合 [F10 p8](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=8) 的编译流程，追到 [F17 p13](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=13)：实验究竟改了什么？分派器按 task ID 的优先次序选已就绪任务；F17 保留这一机制，比较编译器分配优先级与随机优先级。因此它支持所测负载上的优先级分配效果，缺少替换队列实现的对照，不能证明 bitmap 比其他队列硬件更快。

| 设计 → 评估原页 | 可以检查什么／不能外推什么 |
|---|---|
| [F4 p5](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=5)、[§III-D p6](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=6) → [F12 p10](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=10) | 对照选择性执行启用／禁用及执行模拟的 Lotus 核周期拆解；不是被模拟目标核的周期分布，少执行指令也不自动等于同比加速。 |
| [F11 p9](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=9) → [F15 p11](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=11)、[§VII-E p12](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=12) | 比较时间展开及其支持的任务合并与不展开。Multicore 未采用展开，因为跨周期合并会增大任务并增加指令；不能归纳所有负载都受益。 |
| [F2 p4](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=4)、[F10 p8](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=8) → [F16 p12](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=12) | 比较映射性能与通信字节在本 tile、同 FPGA 其他 tile、跨 FPGA 的比例。支持所测映射方案的局部性分析，不能据此宣称对任意拓扑最优。 |


<a id="ossim-time-axes"></a>

## Ossim：先确认时间属于谁

这是样本外的读图练习，[F1–F4 已收录原图](../gallery/papers/arxiv-2026-ossim.md)，固定使用 **arXiv:2611.29173v1 的14页扩展版**，不混用短版。依据[官方 HTML 正文及图注](https://arxiv.org/html/2611.29173v1)核对机制与指标，物理页深链沿用该版定位；F1–F4 已按精确PDF逐图审核；F6已按同一PDF收录实验轨原图，不据文字推断版式。

沿 [F1（物理p4）](https://arxiv.org/pdf/2611.29173v1#page=4) → [F2（p5）](https://arxiv.org/pdf/2611.29173v1#page=5) 读：VM 客体直接执行，软件组件建模设备或网络，宿主 OS 协调调度、客体可见时钟和资源。F2 的两个 VM 与 ns-3 例子同时涉及模拟时间和实际执行时间；skew bound 限制成员可独立前进的模拟时间差，不是规定宿主运行多久。例如，一个成员模拟进度领先过多时，即使宿主 CPU 有空，也可能暂不具备调度资格。

**问题：** [F6(b) 原图与读法](experimental-cost-continued.md#ossim-f6) 中，目标网络 RTT 与“每模拟一秒所花的宿主秒数”各回答什么？前者检查被模拟网络的往返时延，后者衡量执行模拟的成本；降低后者不能自动证明前者更准确。同源实验图已收录，见上述读图卡。

可对照 [Virtuoso F4/F5 导读](reading-virtuoso-figures.md)：问谁执行客体行为、谁为其建模时序，而不是只看是否写着“运行”。再回 [Bodega 练习](../catalog/README.md#reading-guide-osdi2026-bodega)，给机制等待条件、被测请求延迟、处理后的绘图轴分别命名；不要把三者压成同一条时钟。本练习复用已收录的F1–F4及F6，不重复计入原图覆盖，也不涉及 LLMServingSim 分析。

<a id="accelsim-gpower-events"></a>

<a id="accel-sim-gpower-model-inputs"></a>

## Accel-Sim 2.0 与 G-Power：访问路径怎样变成模型输入？

**问题：** 一次归属远端 HBM 的读，能否仅因“L2 命中”就断言没有互连流量？另一篇功耗论文里的 L2 读未命中次数，能否直接当功率？

**先查路径。** 固定使用 Accel-Sim 2.0 的 **arXiv:2608.22602v1**：从 [F1（物理 p2）](https://arxiv.org/pdf/2608.22602v1#page=2)区分 uGPU 组织与 warp 时序，再到 [F2（p4）](https://arxiv.org/pdf/2608.22602v1#page=4)的目标硬件 L2／HBM 拓扑，并读 [§II-C 的后半与 Table I（p5）](https://arxiv.org/pdf/2608.22602v1#page=5)。远端归属读先做本地 L2 标签检查 C：已有副本就不走跨 uGPU 互连；未命中才经过 D。远端 L2 的 E 命中免去 HBM 读取，却仍须经互连返回；远端缓存也未命中才访问远端 HBM。这是该文的建模条件，不是所有 GPU 的统一行为，也不是实测带宽。

**再查输入与标签。** G-Power 固定为 **arXiv:2608.06870v1**：[Table 1 与 Eq. (1)（p2）](https://arxiv.org/pdf/2608.06870v1#page=2)将 `L2Cache Read Miss` 列为架构事件，计数按执行时间归一化后作为 `e_i`，与模型系数相乘、和其他事件项及空闲功率相加；计数本身不是瓦数。[F2（p3）](https://arxiv.org/pdf/2608.06870v1#page=3)展示预训练、聚合与微调流程。[§4.1（p5）](https://arxiv.org/pdf/2608.06870v1#page=5)说明实验事件由 Nsight Compute 在实际 GPU 上采集，功耗标签由 NVML 测量；复用 65 个 AccelWattch 微基准不证明它与 Accel-Sim 2.0 存在数据管线。两篇分别帮助读者追踪“请求走了哪里”和“模型输入及标签从哪里来”，不能把某个标签检查直接等同于另一篇事件计数的完整口径。

早期练习仅核对固定版本正文、图注与文本页定位。现已核验 G-Power 精确 v1 PDF，并把 F3/F4 的[机制原图](../gallery/papers/dac-2026-gpower.md)与 F5–F8 的实验原图及许可分别收录于[独立实验轨](../experimental/credits-dac-2026-gpower.md)，Accel-Sim 2.0 仍仅保留原文链接，固定100篇覆盖不变。

**追问：Accel-Sim F8/F9：总量相关与时间序列。** 阅读同一版本的 [F8/F9（物理 p11）](https://arxiv.org/pdf/2608.22602v1#page=11)。F8 的 L2 访问散点即使贴近对角线，能否推出一次 decode 中每段时间的流量都吻合？F9 中标为 HW 的 L2 Chiplet 是直接读取互连计数器吗？

<details><summary>核对答案：先判定时间尺度，再查计数来源</summary>

F8 比较多 kernel 的聚合量（每点是模拟与实机的同类指标），不是每个执行阶段的时序校验；F9 针对 H100 上一个 FlashAttention-3 decode 工作负载给出目标执行周期上的动态对照，横轴不是宿主模拟器的运行时间。带宽以归一化数值展示，不能直接读出绝对链路字节率。核对 [§VI-B](https://arxiv.org/html/2608.22602v1#S6.SS2)：作者发现 Nsight Compute 的 inter-chiplet L2 计数不稳定，改用 GPUVision 采集实机总 L2 sectors，减去来自 L1 data cache 的 L2 sectors，以差量估计 chiplet accesses；这是基于实机计数的推导量，不是直接的物理互连字节计数。该对照也不能为所有 kernel 或架构的逐周期准确性背书。

**选图建议：** 聚合散点用于检验跨负载总量误差；单负载时间序列用于识别阶段、相位和局部不吻合。两者并列时写清硬件采集、计算差量、归一化基准及模拟目标时间。仅链接原图，不增加原图数或固定样本覆盖。

</details>

<a id="simthesizer-cxl-model-boundaries"></a>

## Simthesizer 与 CXL 推理模拟器：框架、执行层还是目标硬件？

**先读后答：两台主机共享权重时，[CAL 作者公开 PDF 的 F1（物理 p2）](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=2)和 [F2（p3）](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=3)各自能回答什么？若换成 prefill／decode 分离，传输依赖又该放在哪里？**

先用 **Simthesizer arXiv:2608.24650v2** 的[官方 HTML 正文与图注](https://arxiv.org/html/2608.24650v2)辨认三个层次：

- [F3／F4（PDF p4）](https://arxiv.org/pdf/2608.24650v2#page=4)：F3 是框架总览；F4 展开模拟器，控制层通过模块构建、修改图，执行层处理统一动态 DAG。计算、通信和逻辑节点共同表达服务流程，边约束执行先后，不是硬件连线。
- [§IV-B／Table I（p5）](https://arxiv.org/pdf/2608.24650v2#page=5)：当 decode 被分配到另一台机器，原有 prefill → decode 依赖需要插入 KV-cache 传输。`pop_edges` 分离原出边，再接入传输及后继；decode 要等传输完成，不能只把两个计算阶段画在不同主机就算完成建模。
- [F6（p7）](https://arxiv.org/pdf/2608.24650v2#page=7)：展示代理驱动的功能扩展，从需求说明到实现映射与开发验证；它不是被模拟硬件的架构图。

**参考答案：** IEEE CAL 论文 [A Simulator for LLM Inference Systems Exploiting CXL Memory Pools](https://doi.org/10.1109/LCA.2026.3691007) 的 F1 回答“数据放在哪里、主机如何访问”：AMX 服务器经交换机访问池中的共享只读权重，激活与 KV-cache 留在各自本机。F2 回答“这些访问怎样计时”：它直接扩展 LLMServingSim，交换机模型处理映射、路由和争用，Mess 为随流量变化的内存访问提供延迟模型。该文物理验证平台至多双主机；同页 F3 是实测与模拟的评估图，仅作原文证据，不入图库。这个对照区分目标系统与模拟器责任，不表示 Simthesizer 已模拟该 CXL 方案，也不替代用户自己的 LLMServingSim 分析。

**来源与未完成项：** 本轮指定 Simthesizer v2 PDF 的正常下载返回 403，未取得文件字节，因而没有 PDF SHA-256、单图权利审查或裁图验收，也未收录 F3／F4／F6 原图；未改取 HTML 图片。上面图号与机制用可读 HTML 核对，PDF 物理页深链沿用候选定位，未宣称重新目视核实。只标预印本身份，不断言 HPCA 正式版或接收状态。CAL 的四页作者公开文件仅作正文与页码对照，不复制 IEEE 图片。两篇均为样本外链接练习，原图与固定样本覆盖数字不变。

<a id="bandwidth-layer-evidence"></a>

## 三论文练习：带宽在哪一层，数字来自哪里？

接着上面的 CXL 模拟器例子，先为下列三行各填三栏：**带宽属于哪一层／是实测、仿真输入还是模拟输出／单位与比较分母是什么？** 再判断：单请求时延吻合，是否足以证明多跳并发争用也准确？下面均为指定 PDF 的物理页，只链接原文，不复制实验图或表，也不作跨论文性能排名。

| 回原文检查 | 先看什么 |
|---|---|
| Huang 等 IEEE CAL，4页作者公开版：[F3 p3](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=3) → [F4／F5 p4](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=4) | 内存路径验证、端到端验证与带宽扫描是否承担同一种证据角色？ |
| Xerxes，18页 FAST 2026 正式版：[F3 p6](https://www.usenix.org/system/files/fast26-an.pdf#page=6) → [F6–F8 p9](https://www.usenix.org/system/files/fast26-an.pdf#page=9) → [F9／F10 p10](https://www.usenix.org/system/files/fast26-an.pdf#page=10) | 模拟器、验证对象、目标拓扑与归一化输出怎样区分？ |
| Raptor，16页 ISCA 2026 作者公开版：[F4 p4](https://prashantnair.bitbucket.io/assets/pdf/nair2026raptor.pdf#page=4) → [F5／F6 p5](https://prashantnair.bitbucket.io/assets/pdf/nair2026raptor.pdf#page=5) → [F9 p6](https://prashantnair.bitbucket.io/assets/pdf/nair2026raptor.pdf#page=6) | 从堆叠到 slice、从 bank 到 flit，最后汇总的是哪一级带宽？ |

<details>
<summary>展开参考答案与一个后续验证建议</summary>

- **CAL：** F3 将单／双主机访问 CXL 内存路径的实测与模拟相对照；F4 在同一实体平台上检验端到端推理。F5 则把有效交换机带宽从 100 Gbps 扫到 64 Tbps，带宽是模拟输入、推理时延是模拟输出，输入／输出长度分别为 32／64 tokens。文中时延降幅以各模型自己的模拟 100 Gbps 端点作分母，不是光 CXL 硬件实测，也不是以另一模型为基线。
- **Xerxes：** F3 是仿真框架。F9 给出 chain、tree、ring、spine-leaf、fully-connected 五种目标拓扑；F10 的模拟聚合带宽除以单个交换机端口的最大带宽，不能将无量纲比值当作 GB/s。该实验有 N 个请求者与 N 个内存设备，系统规模记为 2N，请求者向全部设备发随机内存请求。F6／F7 包含真实 CXL 2.0 扩展器对照；F8 的 PBR 路由验证是单请求模拟时延对理论路径和，不能据此证明多跳并发争用；DMC 的反向失效开销是另一个验证对象。
- **Raptor：** F4 定位堆叠内的 slice；F5／F6 解释三 bank 各读 32 B 得到 96 B，怎样组成 128 B flit。F6(b) 缓存相邻 flit 的 32 B 片段，再与对应 96 B 主体拼接。F9(b) 是每卡本地 3D-DRAM 聚合带宽（TB/s），不是 CXL 网络吞吐或推理吞吐；“每卡”界定汇总范围，不是相对基线。图注虽称 measured，四 bank 曲线在图例与正文明确为 hypothetical，不能把整图都当实测；须逐条曲线判断来源。

**读者建议，非论文已报告实验：** 固定拓扑、路由、请求大小和读写比，以多个请求者逐级提高注入率；让共享链路与不共享链路的路径作对照，同时记录吞吐、排队时延和尾延迟，并与可用的独立参考比较。这样才有机会检验竞争出现后的模型行为；单请求路径和只检查无竞争时的一环。

</details>

本节核对正文、图注和文本页定位，不宣称新增完整视觉审核；三个选例不代表普遍频率，所有评估图只作原文证据，图库资产、许可和覆盖计数不变。

<a id="parallel-simulation-time"></a>
## 并行模拟器把什么拆开，代价算进哪种时间？

**先问：** 三例各拆开目标组件、模型精度还是记录的执行片段？同步等待影响的是宿主耗时还是目标时间？看到“更快”时，参照与计时边界是什么？先沿下表原文图号作答，再展开答案；这些样本外来源只作链接，不增加图库或固定样本覆盖。

| 精确版本与入口 | 先在图中找什么 |
|---|---|
| parti-gem5，出版社 vOR，[F4](https://link.springer.com/article/10.1007/s10766-026-00819-5/figures/4) → [F5](https://link.springer.com/article/10.1007/s10766-026-00819-5/figures/5) | 两个目标 CPU 的私有 EQ 与共享 EQ0，以及共享锁。 |
| SplitSim，CoNEXT 2025 作者版，[F3 p7](https://www.comp.nus.edu.sg/~lijl/papers/splitsim-conext25.pdf#page=7) → [F4 p8](https://www.comp.nus.edu.sg/~lijl/papers/splitsim-conext25.pdf#page=8) | 哪些详细模型被替换，哪些目标组件保留而转入不同宿主进程。 |
| GIPSim，arXiv:2611.32397v1，[F4 p5](https://arxiv.org/pdf/2611.32397v1#page=5) | 独立回放得到的片段时长，怎样沿依赖图合成为目标时间。 |

<details>
<summary>展开答案：拆分对象、时间与验证参照分别记账</summary>

**parti-gem5：拆事件域，也要检查目标时序扰动。** F4 有两个私有事件队列和共享 EQ0，共三个事件域；蓝／黑表示 Ruby／gem5 timing 协议，不表示宿主线程归属。F5(a) 的红虚线表示共享锁。[F1(b)](https://link.springer.com/article/10.1007/s10766-026-00819-5/figures/1)中跨域事件应在模拟 6 ns 到达、却到下次 8 ns 屏障才处理，增加的是 **2 个模拟 ns**，这是机制例子而非测量数据。宿主并行加速与目标时序误差须分别读 [F7](https://link.springer.com/article/10.1007/s10766-026-00819-5/figures/7)／[F8](https://link.springer.com/article/10.1007/s10766-026-00819-5/figures/8)；后者参照单线程 gem5，不是硅片实测。

**SplitSim：降低模型精度与拆分执行进程是两件事。** F3 以 ns-3 协议端替换客户端的详细 guest host 与 NIC 模型，保留详细服务器。只问服务器峰值吞吐时，可在协议、格式和流量充分的条件下简化；问端到端请求延迟时，测量端的细节可能仍须保留。F4 则保留图示 CPU/cache/memory 目标组件，加入适配器并拆到不同宿主进程；不能由结构图断言所有划分的数值结果相同。[F9／§4.3 p14](https://www.comp.nus.edu.sg/~lijl/papers/splitsim-conext25.pdf#page=14)用 64 个模拟主机、32 对 TCP，检查 10%／50% detailed 相对全 detailed 仿真的客户端吞吐偏差，是模型间对照，不是物理验证。

**GIPSim：拆记录的执行，重建目标时间。** F4 先独立回放片段，再以程序序和成功交接边组成依赖图，通过关键路径合成目标周期；失败的获取尝试不建立这种交接边。宿主 worker 不必按目标顺序回放。文中 **1,010 MIPS** 是 96 个宿主 worker、48 组工作负载／硬件组合的算术均值，包含初始化、回放和后处理，不含 trace 采集；采集与存储成本另见 [Table 5 p9](https://arxiv.org/pdf/2611.32397v1#page=9)。这不是目标 CPU 的执行速度，也不能直接拿来给三篇排名。

**自测：** “事件晚到 2 ns”“回放更快”“吞吐偏离全详细模型”分别填哪栏？依次是目标时序扰动、宿主成本、相对模型参考的输出误差。可接 [DICE／TraceRTL 的固定延迟练习](reading-dicephy-figures.md#fixed-latency-evidence)，继续判断是在检验近似还是探索新设计。

</details>

核验范围：parti-gem5 与 SplitSim 复用已核对记录，未声称本轮重新目视；本轮出版社图页正常获取返回 403，停止该原图路线，SplitSim 未重试已拒 PDF。GIPSim 核对可读正文、图注和物理页；未执行任何 artifact。F1 改编图及所有结果图、表仅链接，不复制或嵌入。

<a id="cxl-data-and-compute"></a>
## CXL 上搬什么，谁算，哪一步等返回？

**先问：** 对照 [CAL CXL-Sim F1（作者版物理 p2）](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=2)与 [LongSight F2(b)（MICRO 2025 作者版物理 p5）](https://derrickquinn.github.io/LongSight.pdf#page=5)，跨链的是权重还是 query／注意力结果？计算在哪里发生，哪一步必须等远端返回？

<details>
<summary>展开答案：共享权重与远端注意力计算的不同边界</summary>

CAL 的目标系统经 CXL 读取共享只读权重，激活与 KV 留在服务器本地，由本地 AMX 执行计算。LongSight 则由 GPU 保存近期 KV 并计算窗口内注意力，同时把 query 发给 DReX；DReX 返回 top-k 分数和对应 V，GPU 才能对本地与远端分数合并做 softmax，随后完成混合注意力。等待远端结果不表示全部本地计算都停下，也不表示两篇采用相同计算划分。

LongSight [§8.2（p11–12）](https://derrickquinn.github.io/LongSight.pdf#page=11)的端到端结果结合 DRAM／RTL 模型与 GPU 执行、传输、轮询等组件测量，不是集成 DReX 实机的整机测量；[F7（p12）](https://derrickquinn.github.io/LongSight.pdf#page=12)中超过 128K 的部分明确是 projections。只链接这些评估证据，不收入图库；F5 为前作图片，也不复制。本轮核对可读正文与图注，未新增逐图视觉审核或运行 artifact。

</details>

<a id="gem5-ddr-configuration-evidence"></a>
## 两分钟配置核对：教程中的内存框该标 DDR3 还是 DDR4？

**先判断：** [Learning gem5 的 cache/config 教程](https://www.gem5.org/documentation/learning_gem5/part1/cache_config/) 中的示例调用 `SingleChannelDDR4_2400()`，紧随其后的正文却称这是单通道 DDR3（2026-12-25 核查）。画被模拟硬件时该选哪个标签？如果还看到构造函数传入数字 64，能否直接标 64-bit 总线？

<details><summary>核对答案：配置意图与实际实例</summary>

- 对 [v25.0.0.1 的单通道构造函数](https://github.com/gem5/gem5/blob/v25.0.0.1/src/python/gem5/components/memory/single_channel.py#L59-L65) 核查，示例选择 DDR4-2400 DRAM 接口、1 个通道，而非 DDR3。教程正文与调用不一致。
- [ChanneledMemory 的签名](https://github.com/gem5/gem5/blob/v25.0.0.1/src/python/gem5/components/memory/memory.py#L70-L93) 表明 64 是地址交织粒度参数，而不是总线位宽字段；物理接口宽度需另查。
- 若要确认某一次模拟真正实例化的目标硬件，按 [gem5 输出文件官方说明](https://www.gem5.org/documentation/learning_gem5/part1/gem5_stats/) 查看该次运行生成的 `config.ini`，包括生效的默认参数与对象配置。示例代码并不能单独证明某个历史运行的内存类型和性能。

**画法：** 目标硬件图用已核实的对象配置标注通道、内存类型和资源数；工具流程图另画 Python 配置如何生成模拟对象。此例仅核对文档和版本化代码，不运行模拟器，不新增原图库条目。

</details>


<a id="simulator-evidence-three-questions"></a>

## 三种模拟器证据对读：功能、时间准确性、模拟效率

**先看三张已有原图，不读答案。** 假设论文声称新模拟器“准确且快”，哪张图可以支持哪部分？分别指出目标硬件的时间、宿主电脑花的时间、参考输入及参考输出。哪些结论还缺图？

| 原图 | 观察任务 |
|---|---|
| [<img src="../experimental/assets/ecoop-2025-pydrofoil-F13.png" alt="Pydrofoil F13：KIPS和Sail加速比" width="380">](experimental-cost-continued.md#pydrofoil-f13)<br>Pydrofoil F13 · ECOOP 2025 p22 · [署名](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f13) | 左右面板的单位不同；右图与左图是两份独立证据吗？ |
| [<img src="../experimental/assets/micro-2025-omnisim-F8.png" alt="OmniSim F8：目标周期与宿主秒数" width="380">](experimental-validation.md#omnisim-f8)<br>OmniSim F8 · arXiv:2508.19299v1 p11 · [署名](../experimental/credits-micro-2025-omnisim.md#omnisim-f8) | 哪个面板在验证模型输出，哪个面板测宿主时间？死锁怎样表示？ |
| [<img src="../gallery/assets/wcet-2023-processor-timing-F2-dfe0f9ae958876c2.png" alt="Processor Timing Validation F2：共享事件和提交轨迹" width="380">](design-data-paths.md#wcet-processor-timing-replay)<br>Processor Timing Validation F2 · WCET 2023 p4 · [署名](../gallery/papers/wcet-2023-processor-timing.md#f2) | 哪一条箭头是验证用的输入？哪两条是比较输出？共享输入还能验证什么？ |

<details><summary>核对原文与选图建议</summary>

- **Pydrofoil** 的 KIPS 是每秒执行的千条 guest 指令；F13 的 69.4× 由 1618.2/23.3 得出，用同一 Arm Sail 结果归一化，属于另一种表达而非独立证据。§4.4 只是 Arm Linux 至 init 初始化的宿主运行表现；不涉及目标周期。若换 F14 的 CHERIoT，基线和工作负载均变，不可直接以倍数比较两种物理 CPU。
- **OmniSim** F8(a) 比较目标周期，(b) 比较宿主端到端秒数，(c) 分解 OmniSim 宿主编译／核心执行时间；Table 3 的功能结果是另一个检查。F2 的 toy timer 即便功能代码可以运行，周期语义仍可能不同。F8 死锁项不能当零周期。注意部分图内设计标签与表3/4不一致，不能强行逐项对应。
- **Processor Timing Validation** F2 明确把参考 RTL 模拟器记录的 cache、division、branch 等事件作为模型回放输入，比较的是指令地址和提交周期；不是独立预测全部缓存行为，也不验证全部寄存器状态。工作流图证明了验证设计如何组织，但不是某个误差值或模拟速度结果。

**怎样安排自己的图？** 如果目标是功能 ISS，先交代输入程序和功能语义，给出参考输出比对，再以吞吐或宿主用时回答效率。如果主张周期准确模拟，则额外给出对照的目标周期、参考来源及误差定义；如从参考端回放输入，还应明确哪些事件由外部提供。随后才用分阶段宿主时间解释速度变化。第一张目标硬件结构图与这里的验证工作流程图承担不同职责，不建议把所有层次挤在一个大框中。若研究主张变了，图的组合也应该变；这不是三个必备面板的模板。

</details>

原文核对：Pydrofoil §4.4 [p21–22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=21)；OmniSim [p11 F8/Table 3](https://arxiv.org/pdf/2508.19299v1#page=11)；Processor Timing Validation §3 [p4–5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol114-wcet2023/OASIcs.WCET.2023.2/OASIcs.WCET.2023.2.pdf#page=4)。三份本地 PDF 的哈希与现有收录记录一致。复用已有原图及署名，不重新发表图片，不运行模拟器，不增加图库计数。

延伸阅读：[跨论文练习：OmniSim 与 Concorde 的加速计时边界](exercises.md#omnisim-concorde-speed-boundary)。


<a id="case-nvm-tutorial-target-vs-implementation"></a>

## NVM Tutorial：目标内存结构、技术参数与模拟器实现如何相互对应？

**先看图再答：** [F3（物理 p12）](https://arxiv.org/pdf/2502.10167v2#page=12) 的混合缓存框里黄蓝面积能否直接读作能耗比例？[F4（p13）](https://arxiv.org/pdf/2502.10167v2#page=13) 改变的是整个系统容量还是每个 set 中实现于 STT-RAM 的 cache line 数量？再读 [F7/F8/F9（p17）](https://arxiv.org/pdf/2502.10167v2#page=17) 和 [F10（p18）](https://arxiv.org/pdf/2502.10167v2#page=18)，找出哪些图是计算所在的目标硬件位置，哪张图是在修改 gem5 的软件类。

<details><summary>核对答案与两种实验读法</summary>

- §3.3/F3 选取 CPU → 混合 SRAM/STT-RAM cache → PCM 主存，颜色区分存储技术，不表示占用、性能或能耗比例；F4 固定4路 set，`nvBlockRatio` 扫描每个 set 中非易失 cache line 的比例（0/25/50/75/100%，对应0/1/2/3/4路）。两图抽象不同：F3 是系统包含什么，F4 是参数怎样具体改变结构。Table 2 用240MHz的 SRAM 2/2 cycles 和 STT-RAM 2/8 cycles 读/写延迟，以及每次读/写能耗为模型输入；不是该图直接测出的结果。F5/F6 分别对写密集排序、读密集卷积扫描该比例，纵轴为 CPU cycles 与动态 cache 能耗（nJ）；后者不是全系统总能耗。写密集情形能耗随非易失比例增加明显，而读密集图不呈同样单调上升；不证明普遍最佳比率。
- §3.4/F7 的简化x86处理器与LRDIMM展示 CiM 控制与DMA/芯片位置；F8 局部放大到 CiM chip 的 tile/subarray、SA、column select、logic、internal data bus；F9 用若干状态图表达一次 NAND 的数据步骤，不是实测延迟波形。F10 才展示 gem5 中 MemCtrl、MemInterface、AbstractMemory 与扩展 CimHandler、CimOperationInterface 等代码类的关系，线条表达调用/监视/扩展的软件责任，不是DRAM物理连线。读者可据 F7/F8 指定目标硬件配置，再由 F10 检查模型覆盖及抽象边界，但不能由类图直接认定物理实现正确或时间精确。

**怎样选图：** 一张跨层系统图定位CPU与内存技术；一张微观组织图把配置参数对应到可数的 cache way 或子阵列；一张软件依赖图说明模拟器如何实现；再用同尺度、同配置的输出曲线验证变化。避免用一个工具流程图取代被研究硬件。

</details>

**来源边界：** Yun-Chih Chen 等，*Modeling and Simulating Emerging Memory Technologies: A Tutorial*，arXiv:2502.10167v2（2025-03-10，28页，1,710,645字节，SHA-256 `9dd9dabefb799a1b2345b68e713c21de8774184f33e868a89b35169e2ff7f933`）。精确[摘要版本页](https://arxiv.org/abs/2502.10167v2)链接 CC BY 4.0，但精确PDF首页同时有 ACM 限制转载的声明；F1 标明由其他文献改编，F2 混有验证表。此处仅链接和解读，不复制原图、不计入原图覆盖，未运行教程实验；不将预印本模板 DOI 占位符当成正式发表记录。


<a id="case-iss-generation-host-baselines"></a>

## OpenVADL 与 Pydrofoil：指令模拟器生成阶段与实验基线如何配对？

**先看图：** [OpenVADL F3/F4](../gallery/papers/samos-2025-openvadl-qemu.md#f3) 与 [Pydrofoil F1/F4](../gallery/papers/ecoop-2025-pydrofoil.md#f1) 都涉及代码生成为何不能把两篇的箭头当同一条运行时流水线？[OpenVADL F6/F7/F8](../experimental/credits-samos-2025-openvadl-qemu.md#openvadl-qemu-f6) 和 [Pydrofoil F9/F10/F11](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f9) 谁在比较不同宿主、谁主要在比较替代的编译策略，又有哪些柱子共享分母？

<details><summary>核对答案：区分生成时、翻译时、执行时，以及消融分母</summary>

- OpenVADL 的 F4 是静态生成 QEMU guest frontend；客体程序是已经生成的 QEMU 的运行输入。F3 中只在运行翻译阶段把 guest 指令经 TCG IR 转为 host native 指令，之后执行并可能复用 Translation Block。Pydrofoil 的 F1/F4 是 Sail 生成 C ISS 与基于 RPython 的可选 tracing JIT ISS 对比，运行中的追踪和生成代码有反馈关系；不能拿其中一个箭头解释另一种翻译过程，也不是目标处理器流水线。参见两篇正文 §3–5 / §2–3。
- OpenVADL F6/F7 是 Embench 在不同宿主（x86-64/AArch64）运行的相对速度，各自以同宿主 upstream riscv64 frontend 为 1；该上游支持比生成版 RV64IM 更广的指令范围。F8 的 decoder 微基准另用缩减QEMU作一组对照；仍非相同范围的两种整机吞吐或目标周期验证。跳转槽优化与内建参数优化分别关闭的柱子属于相对共同上游基准的版本速度。
- Pydrofoil F9 左图绝对KIPS，右图相对Sail；F10 累积关闭优化用 full/variant 的减速比，F11 的混合组合关闭则补足AOT/JIT依赖。比如 F10 的 no-jit 已关闭内存 immutable tracking，F11 的 no-opt-with-jit 保留JIT却关闭静态优化。切勿把 OpenVADL 的1.77×与 Pydrofoil 的相对Sail的数百倍直接当作两个ISS之间的速度差：基线、客体负载、宿主与优化语义均不匹配。KIPS衡量宿主墙钟每秒执行千条客体指令，不是目标周期。

**选图建议：** 先画生成边界与真正运行入口，再画单独的运行时翻译和缓存过程。实验中绝对吞吐和相对基线要能互相核算；逐项关闭与累积关闭要分清，表中说明外推。若要比较两种模拟器自身，需匹配客体ISA及功能、工作负载和宿主设置，并单列对应目标硬件正确性/时序证据。

</details>

来源：两篇各自[精确OpenVADL 16页作者长稿](https://www.complang.tuwien.ac.at/vadl/papers/samos25Acknowledge.pdf)与[精确Pydrofoil 31页正式稿](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf)，不混用版本；复用两篇已收录的原图与署名，不重绘、不重测或增加统计覆盖。

<a id="mess-bandwidth-latency-boundary"></a>
## 两篇论文对同一模拟器有不同结论，先对齐带宽与延迟的测量边界

**原文对读（不重复上传其他论文原图）：** Esmaili-Dokht 等，MICRO 2024 [Mess F4，物理 p6](https://arxiv.org/pdf/2405.10170v4#page=6)、[F5，p7](https://arxiv.org/pdf/2405.10170v4#page=7)、[F6，p8](https://arxiv.org/pdf/2405.10170v4#page=8)（精确 arXiv:2405.10170v4，20页，SHA-256 `e6dc567e1f8066a83e466a9a6f8bca03508e6d0bc5ad6d017fd1cb8821597826`）。Bostancı 等，ISPASS 2026 扩展稿 [Cleaning up the Mess F1，p2](https://arxiv.org/pdf/2510.15744v4#page=2)、[F3，p5](https://arxiv.org/pdf/2510.15744v4#page=5)、[F5，p7](https://arxiv.org/pdf/2510.15744v4#page=7)、[F6，p11](https://arxiv.org/pdf/2510.15744v4#page=11)（精确 arXiv:2510.15744v4）。另读 Mess 团队 [公开技术回应](https://memory.bsc.es/ramulator-gate) 的带宽、纵轴、应用视图三个小节。

**先自己看图：**
1. F1 三个面板的纵轴最大刻度相同吗？哪些曲线报告实机，哪些报告仿真？
2. 292、126、281.1、281.2、307.2 GB/s各是何种值？是否都可以拿来算误差？
3. DAMOV中的内存控制器延迟随负载上升，是否等价于模拟CPU load-to-use延迟也随之上升？

<details><summary>核对答案：先分清双方共识，再区分证据边界</summary>

- **读图可见：** 2026扩展稿 F1(a)/(b)/(c) 的纵轴最大标刻度约500/600/200 ns；曲线高度和斜率外观不能直接比较；(a)/(b)分别转引2024原稿F6(a)仿真、F4(a)实机，(c)为再评估作者的独立仿真。先核对数值与统一坐标，再读结论。
- **带宽：** 2024原稿§IV-D报告126 GB/s trace-driven仿真与292 GB/s实机；2026扩展稿§3/4报16×32-bit DDR5-4800的理论307.2 GB/s、all-bank refresh推导281.2 GB/s、实测模拟点281.1 GB/s。后两者相近不是相对实机的端到端误差统计；2024作者在公开回应中同意8×64-bit实机系统需映射成16×32-bit模拟通道。两团队对映射约定是否清晰存在分歧。通道计数、位宽、数据速率应在图注和配置表同时写明。
- **延迟：** 2024原稿§IV-D明确 trace-driven曲线测控制器访问往返，作者预期低于实际load-to-use；2026扩展稿§4脚注8解释直接注入控制器，亦非完整CPU路径。F3验证了自身配置中的带宽与排队趋势；它不自动验证包含CPU、缓存或互连的端到端绝对延迟。
- **接口：** 2026扩展稿§5.3/5.5指出原DAMOV所用L1-D统计不代表DRAM自身完成延迟，F5提供内存端可变延迟；BSC公开回应认为仍须检查模拟CPU应用可见延迟。两类指标都值得报告。F6替换frontend后的独立DDR4模拟进一步显示带宽差，但不是固定所有其余变量的接口单因素消融。
- **画法建议：** 同一研究对象的性能比较尽量共享轴尺度；若必须使用不同尺度，显式注明。把物理/模拟配置、测量端点、流量构成、理论上限、刷新上限和实际观测分列；不能以曲线外形、一个峰值或学术奖项代替验证。要证明全系统准确性，应当在相同工作负载和配置下同时报告内存服务与CPU可见延迟。此处仅读原文和回应，未重新运行实验，不裁决两团队的争议。

[2026作者自产实验图卡](experimental-memory-arbitration.md#messreassess-f3) · [研究对象入口](../catalog/by-object.md#experimental-by-object)

**后续读法：** 已收录的 IISWC 2026 [Memory Integration F1 三层观察位置](../gallery/papers/iiswc-2026-memory-integration.md#f1)、[F2 同负载三种视图](experimental-system-performance.md#memory-integration-f2)、[F8 修正后的接口与应用耦合](experimental-system-performance.md#memory-integration-f8) 和 [F13 原 DAMOV 三视图](experimental-system-performance.md#memory-integration-f13) 从另一作者团队的实验具体说明为什么要区分这些统计。其硬件和配置（Skylake DDR4等）不同于上述Graviton DDR5，不作为相同配置的直接复现。F11的实机对照仍保留应用侧误差；三个来源共同提示，应明确验证目标与观察端点。

</details>
